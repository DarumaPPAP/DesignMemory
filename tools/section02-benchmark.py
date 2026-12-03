"""One-off real page capture; no library writes, no audio or persistent storage."""
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import hashlib
import gzip
import resource
import statistics
import math
import re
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
fps=int(sys.argv[3])
measure=sys.argv[4]=="measure"
assert mode=="gesture" and fps in (0,60)
codec=sys.argv[5]
assert codec in ("baseline","trace","h264","deferred")
assert (fps==0)==(codec in ("baseline","trace"))
assert fps or measure
out.mkdir(exist_ok=True)
report={"url":url,"device":"desktop","viewport":VIEWPORT["pc"],
        "method":"headed Chromium kiosk under Xvfb, FFmpeg x11grab; no audio",
        "actions":[],"capture_started":None,"errors":[], "mode":mode,"fps_requested":fps,"measure":measure,"codec":codec,"target_seconds":12}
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
        # A single browser-native gesture request instead of host-side wheel steps.
        # smooth-control is deliberately programmatic, never a normal-input candidate.
        cdp=ctx.new_cdp_session(page)
        page.mouse.move(720,450)
        trace_session=None
        trace_result=[]
        if codec=="trace":
            trace_session=browser.new_browser_cdp_session()
            trace_session.on("Tracing.tracingComplete",lambda event:trace_result.append(event))
            trace_session.send("Tracing.start",{"categories":"devtools.timeline,blink.user_timing,loading,cc","transferMode":"ReturnAsStream"})
        if measure:
            page.evaluate("""() => {
              const rows=[]; let active=true;
              const longs=[];
              const observer=new PerformanceObserver(list=>{for(const e of list.getEntries())longs.push([e.startTime,e.duration])});
              observer.observe({type:"longtask",buffered:true});
              performance.setResourceTimingBufferSize(3000);
              const tick=(t)=>{if(!active)return; rows.push([t,scrollY]); requestAnimationFrame(tick)};
              requestAnimationFrame(tick);
              window.__dmBenchmark={rows,longs,stop:()=>{active=false;observer.disconnect()}};
            }""")
        def btime():
            return page.evaluate("() => performance.now()")
        clip=out/"recording.mp4"
        raw_clip=out/"raw.nut"
        capture_file=raw_clip if codec=="deferred" else clip
        report["capture_started"]=stamp()
        t0=time.monotonic()
        report["launch_epoch_us"]=time.time_ns()//1000
        log=(out/"ffmpeg.log").open("w")
        if fps:
            cpu_start=resource.getrusage(resource.RUSAGE_CHILDREN)
            encode=(["-c:v","copy","-f","nut"] if codec=="deferred" else
                    ["-c:v","libx264","-preset","ultrafast","-tune","zerolatency","-crf","23","-bf","0",
                     "-pix_fmt","yuv420p","-threads","2","-enc_time_base","1:1000","-fps_mode","passthrough"])
            rec=subprocess.Popen(["ffmpeg","-hide_banner","-loglevel","warning","-y","-f","x11grab",
                                  "-framerate",str(fps),"-video_size","1440x900","-draw_mouse","0",
                                  "-i",display,"-an",*encode,"-t","12",str(capture_file)],
                                 stdin=subprocess.DEVNULL,stdout=log,stderr=log)
        def until(sec):
            while time.monotonic()-t0<sec:
                page.wait_for_timeout(min(100,max(1,(sec-(time.monotonic()-t0))*1000)))
        def scroll(label,direction,at):
            until(at)
            before=page.evaluate("(id) => {performance.mark(id+'-start');return {t:performance.now(),y:scrollY}}",label)
            begin=time.monotonic()-t0
            if mode=="gesture":
                cdp.send("Input.synthesizeScrollGesture",{"x":720,"y":450,"yDistance":-direction*720,
                          "speed":480,"gestureSourceType":"mouse","preventFling":True})
            else:
                page.evaluate("(dy)=>window.scrollBy({top:dy,behavior:'smooth'})",direction*720)
            finish=time.monotonic()-t0
            after=page.evaluate("() => ({t:performance.now(),y:scrollY})")
            until(at+2.4)
            settled=page.evaluate("(id) => {performance.mark(id+'-end');return {t:performance.now(),y:scrollY}}",label)
            report["actions"].append({"id":label,"before":before,"after":after,"settled":settled,
                 "host_begin_ms":begin*1000,"host_end_ms":finish*1000})
        scroll("down-1",1,0.7)
        scroll("up-1",-1,3.5)
        scroll("down-2",1,6.3)
        scroll("up-2",-1,9.1)
        until(11.7)
        if measure:
            report["raf"]=page.evaluate("() => {window.__dmBenchmark.stop();return window.__dmBenchmark.rows}")
            report["longtasks"]=page.evaluate("() => window.__dmBenchmark.longs")
            report["resources"]=page.evaluate("""() => performance.getEntriesByType("resource").map(e=>({name:new URL(e.name,location.href).origin+new URL(e.name,location.href).pathname,kind:e.initiatorType,start:e.startTime,end:e.responseEnd,duration:e.duration,transfer:e.transferSize,decoded:e.decodedBodySize}))""")
        report["end_url"]=public_url(page.url)
        report["final_geometry"]=probe(page)["geometry"]
        assert report["end_url"]==url
        assert not known_blocker(probe(page))
        if rec:
            while rec.poll() is None and time.monotonic()-t0<25:
                page.wait_for_timeout(100)
            assert rec.poll()==0,"recording did not exit successfully"
            cpu_end=resource.getrusage(resource.RUSAGE_CHILDREN)
            report["recorder_cpu_seconds"]=cpu_end.ru_utime+cpu_end.ru_stime-cpu_start.ru_utime-cpu_start.ru_stime
        log.close()
        if trace_session:
            trace_session.send("Tracing.end")
            deadline=time.monotonic()+30
            while not trace_result and time.monotonic()<deadline:page.wait_for_timeout(50)
            assert trace_result,"trace completion missing"
            handle=trace_result[0]["stream"]
            chunks=[]
            while True:
                chunk=trace_session.send("IO.read",{"handle":handle,"size":1048576})
                assert not chunk.get("base64Encoded",False)
                chunks.append(chunk["data"])
                if chunk.get("eof"):break
            trace_session.send("IO.close",{"handle":handle})
            trace_text="".join(chunks)
            with gzip.open(out/"trace.json.gz","wt") as f:f.write(trace_text)
            events=json.loads(trace_text)["traceEvents"]
            names=("Layout","UpdateLayoutTree","Paint","RasterTask","Decode Image","ImageDecodeTask","CompositeLayers","Commit","RunTask","FunctionCall","EvaluateScript","AnimationFrame")
            report["trace_windows"]=[]
            for act in report["actions"]:
                marks={suffix:[e["ts"] for e in events if e.get("name")==act["id"]+"-"+suffix and "ts" in e] for suffix in ("start","end")}
                if not marks["start"] or not marks["end"]:continue
                lo=min(marks["start"]);hi=max(marks["end"])
                rows={}
                for name in names:
                    ds=[max(0,min(e["ts"]+e["dur"],hi)-max(e["ts"],lo))/1000 for e in events if e.get("name")==name and e.get("ph")=="X" and "dur" in e and e["ts"]<hi and e["ts"]+e["dur"]>lo]
                    if ds:rows[name]={"count":len(ds),"sum_ms":round(sum(ds),3),"max_ms":round(max(ds),3)}
                report["trace_windows"].append({"id":act["id"],"duration_ms":(hi-lo)/1000,"events":rows})
        ctx.close()
        browser.close()
    if codec=="deferred":
        # Native raw screen frames captured without online encoding. Offline
        # output is experimental, not an original recording eligible for library registration.
        report["raw_bytes"]=raw_clip.stat().st_size
        def timestamps(path):
            obj=json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0","-show_packets","-show_entries","packet=pts_time","-of","json",str(path)],timeout=60))
            return [float(f["pts_time"]) for f in obj["packets"]]
        raw_pts=timestamps(raw_clip)
        t=time.monotonic()
        subprocess.run(["ffmpeg","-v","error","-y","-i",str(raw_clip),"-an","-c:v","libx264","-preset","ultrafast",
                        "-tune","zerolatency","-crf","23","-bf","0","-pix_fmt","yuv420p","-threads","2",
                        "-enc_time_base","1:1000","-fps_mode","passthrough",str(clip)],check=True,timeout=90)
        report["offline_encode_seconds"]=time.monotonic()-t
        encoded_pts=timestamps(clip)
        report["raw_timestamp_check"]={"input_count":len(raw_pts),"output_count":len(encoded_pts),
            "max_relative_error_ms":max(abs((a-raw_pts[0])-(b-encoded_pts[0]))*1000 for a,b in zip(raw_pts,encoded_pts)),
            "input_nonincreasing":sum(b<=a for a,b in zip(raw_pts,raw_pts[1:]))}
        assert len(raw_pts)==len(encoded_pts),"offline frame count mismatch"
        assert report["raw_timestamp_check"]["max_relative_error_ms"]<=1.1
        raw_clip.unlink()
    def percentile(xs,q):
        if not xs:return None
        a=sorted(xs);return a[min(len(a)-1,math.ceil(len(a)*q)-1)]
    report["metrics"]=[]
    for a in report["actions"]:
        direction=1 if a["id"].startswith("down") else -1
        y0=a["before"]["y"]; t0=a["before"]["t"]
        pts=[(t-t0,direction*(y-y0)) for t,y in report.get("raf",[])
             if t0<=t<=a["settled"]["t"]]
        jumps=[abs(y-b[1]) for b,(t,y) in zip([(0,0)]+pts,pts)]
        gaps=[b[0]-a[0] for a,b in zip(pts,pts[1:])]
        actual=direction*(a["settled"]["y"]-y0)
        threshold=lambda q:next((round(t,3) for t,y in pts if y>=720*q),None)
        moving=[(t,y) for t,y in pts if 0<y<720]
        t10,t90,t95=threshold(.1),threshold(.9),threshold(.95)
        longs=[d for t,d in report.get("longtasks",[]) if t<a["settled"]["t"] and t+d>t0]
        res=[e for e in report.get("resources",[]) if e["end"]>t0 and e["start"]<a["settled"]["t"]]
        report["metrics"].append({"direction":a["id"],"actual_travel_px":actual,
          "longtask_count":len(longs),"longtask_max_ms":max(longs,default=0),"longtask_sum_ms":sum(longs),
          "resource_count":len(res),"resource_transfer_bytes":sum(e["transfer"] for e in res),
          "image_resource_count":sum(e["kind"]=="img" for e in res),
          "t10_ms":t10,"t90_ms":t90,"t95_ms":t95,
          "t10_to_90_ms":None if t10 is None or t90 is None else round(t90-t10,3),
          "max_observed_step_px":max(jumps,default=None),
          "distinct_intermediate_y":len({y for t,y in moving}) if measure else None,
          "raf_gap_median_ms":statistics.median(gaps) if gaps else None,
          "raf_gap_p95_ms":percentile(gaps,.95),"raf_gap_max_ms":max(gaps,default=None),
          "host_call_ms":a["host_end_ms"]-a["host_begin_ms"]})
    if fps:
        report["sha256"]=hashlib.sha256(clip.read_bytes()).hexdigest()
        report["bytes"]=clip.stat().st_size
        raw_probe=json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0",
                 "-show_frames","-show_entries","frame=best_effort_timestamp_time","-of","json",str(clip)],timeout=60))
        times=[round(float(f["best_effort_timestamp_time"])*1000,3) for f in raw_probe["frames"]]
        gaps=[b-a for a,b in zip(times,times[1:])]
        report["video_metrics"]={"frames":len(times),"effective_fps":(len(times)-1)*1000/(times[-1]-times[0]),
              "pts_gap_median_ms":statistics.median(gaps),"pts_gap_p95_ms":percentile(gaps,.95),
              "pts_gap_max_ms":max(gaps),"nonincreasing_pts":sum(g<=0 for g in gaps),
              "gaps_over_1_5_nominal":sum(g>1500/fps for g in gaps),
              "expected_frames":fps*12}
        try:
            info=inspect(clip)
            report["media"]={k:v for k,v in info.items() if k!="times_ms"}
            report["validator"]="PASS"
        except Exception as exc:
            report["validator"]="FAIL"
            report["validation_error"]=str(exc)
            info=None
        # Diagnostic decoded frames even if the official timestamp gate rejected.
        raw=subprocess.check_output(["ffmpeg","-v","error","-i",str(clip),"-vf","scale=160:100:flags=area",
              "-pix_fmt","rgb24","-fps_mode","passthrough","-f","rawvideo","-"],timeout=90)
        frames=[raw[i:i+48000] for i in range(0,len(raw),48000)]
        assert len(frames)==len(times)
        diffs=[sum(abs(x-y) for x,y in zip(a,b))/48000 for a,b in zip(frames,frames[1:])]
        report["video_metrics"].update({"exact_duplicate_reduced_frames":sum(a==b for a,b in zip(frames,frames[1:])),
             "rgb_mae_max":max(diffs),"rgb_mae_p95":percentile(diffs,.95)})
        # Movement window uses host launch-relative approximate times; no PTS synchronization claim.
        for a in report["actions"]:
            low,high=a["host_begin_ms"],a["host_end_ms"]
            within=[d for i,d in enumerate(diffs) if low<=times[i]-times[0]<=high]
            a["approx_video_change_frames"]=sum(d>=1 for d in within)
            a["approx_video_interval_frames"]=len(within)
        if info:
            wanted=[0,900,1300,1800,2300,3100,5600,6500,6900,7400,8000,8700]
            indices=sorted({min(range(len(times)),key=lambda i:abs(times[i]-times[0]-ms)) for ms in wanted})
            decoded=sample_frames(clip,indices,info)
            sheet=Image.new("RGB",(1440,249*3),"#202020")
            draw=ImageDraw.Draw(sheet)
            for i,(n,data) in enumerate(decoded.items()):
                im=Image.open(io.BytesIO(data)).convert("RGB")
                if i==0:
                    report["recorded_header_mae"]=compare(reference,im,(0,0,1440,55))
                    report["recorded_full_mae"]=compare(reference,im,(0,0,1440,900))
                x=(i%4)*360;y=(i//4)*249
                sheet.paste(im.resize((360,225),Image.Resampling.LANCZOS),(x,y+24))
                draw.text((x+5,y+5),f"{codec} {fps} | {info['times_ms'][n]} ms | frame {n}",fill="white")
            sheet.save(out/"contact.jpg",quality=90)
            report["samples"]=[{"frame":n,"ms":info["times_ms"][n]} for n in indices]
            assert report["recorded_header_mae"]<15 and report["recorded_full_mae"]<20,"recording viewport mismatch"
    save()
    print(json.dumps({k:v for k,v in report.items() if k not in ("raf","resources","longtasks")},ensure_ascii=False,indent=2),flush=True)
except Exception as exc:
    report["errors"].append(str(exc))
    save()
    raise
finally:
    if rec is not None and rec.poll() is None:
        rec.terminate()
        rec.wait(timeout=10)
    if (out/"raw.nut").exists(): (out/"raw.nut").unlink()
