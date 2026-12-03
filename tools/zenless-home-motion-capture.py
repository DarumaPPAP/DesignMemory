"""One-off real page capture; no library writes, no audio or persistent storage."""
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import hashlib
from datetime import datetime,timezone
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright
from capture_web import public_network
from capture_quality import VIEWPORT, context_options, wait_ready, NoticeSession, probe, known_blocker
from designmemory import public_url
from dynamic_analysis import inspect, sample_frames

url="https://zenless.hoyoverse.com/ja-jp/main"
out=Path(sys.argv[1])
out.mkdir(exist_ok=True)
report={"url":url,"device":"desktop","viewport":VIEWPORT["pc"],
        "method":"headed Chromium kiosk under Xvfb, FFmpeg x11grab; no audio",
        "actions":[],"capture_started":None,"errors":[]}
def save():
    (out/"capture.json").write_text(json.dumps(report,ensure_ascii=False,indent=2))
def stamp():
    return datetime.now(timezone.utc).isoformat()
rec=None
try:
    public_network(url)
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=False,args=["--kiosk","--window-position=0,0","--window-size=1440,900","--mute-audio"])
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
        report["ffmpeg"]=subprocess.check_output(["ffmpeg","-version"],text=True).splitlines()[0]
        report["ffprobe"]=subprocess.check_output(["ffprobe","-version"],text=True).splitlines()[0]
        # Capture real displayed frames directly into the original WebM.
        # PTS is FFmpeg video time; wall clock action log is NOT frame-synchronised.
        clip=out/"recording.webm"
        report["capture_started"]=stamp()
        t0=time.monotonic()
        with (out/"ffmpeg.log").open("w") as log:
            rec=subprocess.Popen(["ffmpeg","-hide_banner","-loglevel","warning","-y","-f","x11grab",
                                  "-framerate","25","-video_size","1440x900","-draw_mouse","0",
                                  "-i",os.environ["DISPLAY"]+"+0,0","-an","-c:v","libvpx-vp9",
                                  "-deadline","realtime","-cpu-used","6","-crf","30","-b:v","0",
                                  "-pix_fmt","yuv420p","-threads","4","-t","10",str(clip)],
                                 stdin=subprocess.DEVNULL,stdout=log,stderr=log)
            page.wait_for_timeout(1500)
            def wheel(label,dy):
                before=page.evaluate("scrollY")
                action={"id":label,"wall_ms_from_launch":round((time.monotonic()-t0)*1000),
                        "delta_y":dy,"scroll_y_before":before}
                page.mouse.move(720,450)
                page.mouse.wheel(0,dy)
                page.wait_for_timeout(1200)
                action["scroll_y_after_1200ms"]=page.evaluate("scrollY")
                report["actions"].append(action)
                save()
            wheel("scroll-down",720)
            page.wait_for_timeout(1600)
            page.screenshot(path=out/"after-down.png",scale="css")
            wheel("scroll-up",-720)
            page.wait_for_timeout(1600)
            page.screenshot(path=out/"after-up.png",scale="css")
            report["end_url"]=public_url(page.url)
            report["final_geometry"]=probe(page)["geometry"]
            assert report["end_url"]==url
            assert not known_blocker(probe(page))
            # Keep processing browser events while the fixed ten-second capture finishes.
            while rec.poll() is None and time.monotonic()-t0<18:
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
    wanted=[0,1000,1450,1600,1800,2050,2400,3000,4100,4600,4900,5600,6300,7400,8500,9900]
    indices=sorted({min(range(len(times)),key=lambda i:abs(times[i]-ms)) for ms in wanted})
    frames=[]
    for k in range(0,len(indices),8):
        ns=indices[k:k+8]
        if len(ns)==1: ns=[ns[0]-1,ns[0]]
        for n,data in sample_frames(clip,ns,info).items():
            name=f"review-{n:04d}.png"
            (out/name).write_bytes(data)
            if not any(x["frame"]==n for x in frames):
                frames.append({"frame":n,"ms":times[n],"path":name})
    report["samples"]=sorted(frames,key=lambda x:x["frame"])
    save()
    print(json.dumps(report,ensure_ascii=False,indent=2),flush=True)
except Exception as exc:
    report["errors"].append(str(exc))
    save()
    raise
finally:
    if rec is not None and rec.poll() is None:
        rec.terminate()
        rec.wait(timeout=10)
