"""One-off real page capture; no library writes, no audio or persistent storage."""
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import hashlib
import statistics
import re
import math
from PIL import ImageDraw
import io
from PIL import Image, ImageChops, ImageStat
from datetime import datetime,timezone
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright
from capture_web import public_network
from capture_quality import VIEWPORT, context_options, wait_ready, NoticeSession, probe, known_blocker
from designmemory import public_url
from dynamic_analysis import inspect, sample_frames

url="https://zenless.hoyoverse.com/ja-jp/main"
out=Path(sys.argv[1])
mode=sys.argv[2]
profile={"single":(1,720,0),"notched":(6,120,0.160),"continuous":(30,24,0.040)}
count,delta,interval=profile[mode]
out.mkdir(exist_ok=True)
report={"url":url,"device":"desktop","viewport":VIEWPORT["pc"],
        "method":"headed Chromium kiosk under Xvfb, FFmpeg x11grab; no audio",
        "actions":[],"scroll_samples":[],"capture_started":None,"errors":[],
        "mode":mode,"requested_input":{"count":count,"delta_px":delta,"interval_ms":round(interval*1000)}}
def save():
    (out/"capture.json").write_text(json.dumps(report,ensure_ascii=False,indent=2))
def stamp():
    return datetime.now(timezone.utc).isoformat()
rec=None
try:
    public_network(url)
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=False,args=["--kiosk","--window-position=0,0","--window-size=1448,985","--mute-audio"])
        ctx=browser.new_context(**context_options(p,"pc"))
        allowed={}
        def route(route):
            try:
                host=urlsplit(route.request.url).netloc
                if host not in allowed:
                    allowed[host]=public_network(route.request.url)
                route.continue_()
            except Exception:
                route.abort()
        ctx.route("http://**/*",route)
        ctx.route("https://**/*",route)
        page=ctx.new_page()
        response=page.goto(url,wait_until="domcontentloaded",timeout=30000)
        assert response and response.ok
        notice=NoticeSession("auto")
        wait_ready(page,VIEWPORT["pc"],url,public_url,initial=True,notices=notice,timeout=30)
        assert public_url(page.url)==url
        report["cookie_operation"]=notice.cookie
        report["promotion_dismissed"]=notice.promotion
        report["initial_geometry"]=probe(page)["geometry"]
        report["browser_version"]=browser.version
        # Browser must occupy screen and viewport; no other desktop content.
        report["window"]=page.evaluate("() => ({innerWidth,innerHeight,outerWidth,outerHeight,screenX,screenY,screenWidth:screen.width,screenHeight:screen.height})")
        page.screenshot(path=out/"before.png",scale="css")
        # The browser may retain its own chrome even with kiosk requested under Xvfb.
        # Match the actual CSS viewport to a real desktop frame and record only that
        # rectangle at the input, never crop or edit the saved original video.
        root_png=subprocess.check_output(["ffmpeg","-v","error","-f","x11grab",
                                         "-video_size","1600x1100","-draw_mouse","0",
                                         "-i",os.environ["DISPLAY"]+"+0,0","-frames:v","1",
                                         "-c:v","png","-threads","1","-f","image2pipe","-"])
        screen=Image.open(io.BytesIO(root_png)).convert("RGB")
        reference=Image.open(out/"before.png").convert("RGB")
        assert screen.size==(1600,1100) and reference.size==(1440,900)
        points=[(x,y,reference.getpixel((x,y))) for x in range(21,1420,47)
                for y in (12,27,45,75,150,290,440,590,740,880)]
        def score(x,y):
            return sum(sum(abs(a-b) for a,b in zip(screen.getpixel((x+px,y+py)),rgb))
                       for px,py,rgb in points)/(3*len(points))
        coarse=sorted((score(x,y),x,y) for x in range(0,161,4) for y in range(0,201,4))[:6]
        candidates={(x,y) for _,cx,cy in coarse for x in range(max(0,cx-4),min(160,cx+4)+1)
                    for y in range(max(0,cy-4),min(200,cy+4)+1)}
        def compare(a,b,box):
            aa=a.crop(box).resize((240,80),Image.Resampling.BOX)
            bb=b.crop(box).resize((240,80),Image.Resampling.BOX)
            return sum(ImageStat.Stat(ImageChops.difference(aa,bb)).mean)/3
        top=sorted((score(x,y),x,y) for x,y in candidates)[:20]
        best=[]
        for _,x,y in top:
            crop=screen.crop((x,y,x+1440,y+900))
            header=compare(reference,crop,(0,0,1440,55))
            full=compare(reference,crop,(0,0,1440,900))
            best.append((header+full,header,full,x,y))
        _,header,full,x,y=min(best)
        assert header<10 and full<15,(header,full,x,y)
        report["capture_rect"]={"x":x,"y":y,"width":1440,"height":900,
                                "reference_header_mae":header,"reference_full_mae":full}
        report["method"]="headed Chromium under Xvfb, FFmpeg x11grab actual matched viewport rectangle; no audio"
        display=os.environ["DISPLAY"]+f"+{x},{y}"
        report["ffmpeg"]=subprocess.check_output(["ffmpeg","-version"],text=True).splitlines()[0]
        report["ffprobe"]=subprocess.check_output(["ffprobe","-version"],text=True).splitlines()[0]
        # Capture real displayed frames directly into the original WebM.
        # PTS is FFmpeg video time; wall clock action log is NOT frame-synchronised.
        clip=out/"recording.webm"
        page.mouse.move(720,450)
        report["capture_started"]=stamp()
        epoch0=time.time_ns()
        t0=time.monotonic_ns()
        def clock():
            return (time.monotonic_ns()-t0)/1e6
        def sample(phase):
            before=clock()
            v=page.evaluate("() => ({y:window.scrollY, browser_ms:performance.now()})")
            after=clock()
            report["scroll_samples"].append({"phase":phase,"ms":round((before+after)/2,3),
                "read_ms":round(after-before,3),"y":v["y"],"browser_ms":v["browser_ms"]})
        def until(ms,phase):
            while clock()<ms:
                sample(phase)
                remaining=ms-clock()
                if remaining>0:
                    page.wait_for_timeout(max(1,min(20,remaining)))
        def wheel(label,direction,scheduled):
            until(scheduled,label+"-pre")
            start=clock()
            begin=page.evaluate("scrollY")
            events=[]
            for i in range(count):
                if i:
                    until(last_sent+interval*1000,label)
                before=clock()
                page.mouse.wheel(0,direction*delta)
                after=clock()
                events.append({"start_ms":round(before,3),"end_ms":round(after,3),
                               "delta_y":direction*delta})
                last_sent=before
                sample(label)
            until(start+2500,label)
            end=page.evaluate("scrollY")
            report["actions"].append({"id":label,"begin_ms":start,
                "start_y":begin,"end_y":end,"events":events,"end_ms":clock()})
            save()
        report["epoch_at_launch_us"]=epoch0//1000
        with (out/"ffmpeg.log").open("w") as log:
            rec=subprocess.Popen(["ffmpeg","-hide_banner","-loglevel","info","-debug_ts","-y","-f","x11grab",
                                  "-framerate","25","-video_size","1440x900","-draw_mouse","0",
                                  "-i",display,"-an","-c:v","libvpx-vp9",
                                  "-deadline","realtime","-cpu-used","6","-crf","30","-b:v","0",
                                  "-pix_fmt","yuv420p","-threads","4","-t","10",str(clip)],
                                 stdin=subprocess.DEVNULL,stdout=log,stderr=log)
            wheel("down",1,1500)
            wheel("up",-1,5200)
            until(9250,"final")
            report["end_url"]=public_url(page.url)
            report["final_geometry"]=probe(page)["geometry"]
            assert report["end_url"]==url
            assert not known_blocker(probe(page))
            # Keep processing browser events while the fixed ten-second capture finishes.
            while rec.poll() is None and clock()<18000:
                page.wait_for_timeout(200)
            assert rec.poll()==0,"recording did not exit successfully"
        ctx.close()
        browser.close()
    info=inspect(clip)
    report["sha256"]=hashlib.sha256(clip.read_bytes()).hexdigest()
    report["bytes"]=clip.stat().st_size
    report["media"]={k:v for k,v in info.items() if k!="times_ms"}
    # Use dense samples around actual interaction intervals for review only.
    # The final run chooses at most 12 samples after visual inspection.
    times=info["times_ms"]
    wanted=[0,1480,1640,1800,2040,2360,2720,3200,4400,5240,6000,7600]
    indices=sorted({min(range(len(times)),key=lambda i:abs(times[i]-ms)) for ms in wanted})
    frames=[]
    sheet=Image.new("RGB",(360*4, (225+24)*3),"#202020")
    draw=ImageDraw.Draw(sheet)
    decoded=sample_frames(clip,indices,info)
    for i,(n,data) in enumerate(decoded.items()):
        im=Image.open(io.BytesIO(data)).convert("RGB")
        if i==0:
            report["recorded_header_mae"]=compare(reference,im,(0,0,1440,55))
            report["recorded_full_mae"]=compare(reference,im,(0,0,1440,900))
        x=(i%4)*360
        y=(i//4)*249
        sheet.paste(im.resize((360,225),Image.Resampling.LANCZOS),(x,y+24))
        draw.text((x+5,y+5),f"{mode} | {times[n]} ms | frame {n}",fill="white")
        frames.append({"frame":n,"ms":times[n]})
    sheet.save(out/"contact.jpg",quality=90)
    report["samples"]=frames
    assert report["recorded_header_mae"]<15 and report["recorded_full_mae"]<20,"recording viewport mismatch"
    # Read-only CSS scroll position measurements, separate from video PTS.
    metrics=[]
    for action in report["actions"]:
        label=action["id"]
        points=[p for p in report["scroll_samples"] if p["phase"]==label]
        sign=1 if label=="down" else -1
        y0=action["start_y"]
        actual=sign*(action["end_y"]-y0)
        travel=[(p["ms"],sign*(p["y"]-y0)) for p in points]
        threshold=lambda q:next((round(t-action["events"][0]["start_ms"],3) for t,y in travel if y>=720*q),None)
        jumps=[abs(b[1]-a[1]) for a,b in zip([(action["events"][0]["start_ms"],0)]+travel,travel)]
        # Above zip compares the previous sample (or initial state) with current sample.
        gaps=[b[0]-a[0] for a,b in zip(travel,travel[1:])]
        event_gaps=[b["start_ms"]-a["start_ms"] for a,b in zip(action["events"],action["events"][1:])]
        t10,t90,t95=threshold(.1),threshold(.9),threshold(.95)
        metrics.append({"direction":label,"actual_travel_px":actual,
            "t10_ms":t10,"t90_ms":t90,"t95_ms":t95,
            "t10_to_90_ms":None if t10 is None or t90 is None else round(t90-t10,3),
            "max_observed_step_px":max(jumps,default=0),
            "distinct_intermediate_y":len({round(y,2) for _,y in travel if 0<y<720}),
            "position_samples":len(travel),
            "median_sample_gap_ms":round(statistics.median(gaps),3) if gaps else None,
            "max_sample_gap_ms":round(max(gaps),3) if gaps else None,
            "median_input_gap_ms":round(statistics.median(event_gaps),3) if event_gaps else None,
            "max_input_gap_ms":round(max(event_gaps),3) if event_gaps else None,
            "first_to_last_input_ms":round(action["events"][-1]["start_ms"]-action["events"][0]["start_ms"],3)})
    report["metrics"]=metrics
    # Optional clock-origin diagnostic; raw demuxer timestamp, not a proven
    # mapping of individual browser events to CFR output frames.
    raw=(out/"ffmpeg.log").read_text(errors="replace")
    match=re.search(r"demuxer ->[^\n]*?pkt_pts:(\d+)",raw)
    report["first_demux_pts_raw"]=int(match.group(1)) if match else None
    if match and abs(int(match.group(1))-report["epoch_at_launch_us"])<5000000:
        report["demux_origin_minus_launch_ms"]=(int(match.group(1))-report["epoch_at_launch_us"])/1000
    else:
        report["demux_origin_minus_launch_ms"]=None
    # Keep summary compact; full raw samples are in the artifact JSON.
    save()
    print(json.dumps({k:v for k,v in report.items() if k not in ("scroll_samples","actions")},ensure_ascii=False,indent=2),flush=True)
except Exception as exc:
    report["errors"].append(str(exc))
    save()
    raise
finally:
    if rec is not None and rec.poll() is None:
        rec.terminate()
        rec.wait(timeout=10)
