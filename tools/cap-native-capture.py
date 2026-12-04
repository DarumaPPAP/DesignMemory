"""One-off real page capture; no library writes, no audio or persistent storage."""
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import hashlib
import base64
import statistics
import math
import re
import tempfile, shutil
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
assert mode=="gesture" and fps in (0,30)
codec=sys.argv[5]
assert codec in ("x11","cap")
assert (fps==0)==(codec=="baseline")
condition=sys.argv[7]
assert condition in ("A","P")
assert measure
wide=sys.argv[6]=="wide"
W,H=(1920,946) if wide else (1440,900)
assert wide and (codec=="baseline")== (condition=="B")
# Prior 1920px trial: y=755, panel edge y=757; human target y=406.
DIST=1106
SW,SH=W,H
SPEED=4320
VIEWPORT["pc"]={"width":W,"height":H}
out.mkdir(exist_ok=True)
report={"url":url,"device":"desktop","viewport":VIEWPORT["pc"],
        "method":"headed Chromium kiosk under Xvfb, FFmpeg x11grab; no audio",
        "actions":[],"capture_started":None,"errors":[], "mode":mode,"fps_requested":fps,"measure":measure,"codec":codec,"target_seconds":7,"speed_px_s":SPEED,"distance_px":DIST,"wide":wide}
report["condition"]=condition
report["profile"]="isolated persistent context, same extension loaded in all conditions, existing service_workers=block"
profile=tempfile.TemporaryDirectory(prefix="dm-profile-")
extension=Path(__file__).with_name("backend-extension").resolve()
report["host"]={"cpus":os.cpu_count(),"affinity":sorted(os.sched_getaffinity(0)),"cpu_model":next((x.split(":",1)[1].strip() for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("model name")),None)}
def host_snapshot():
    return {p:Path(p).read_text() for p in ("/proc/stat","/proc/pressure/cpu","/sys/fs/cgroup/cpu.stat","/sys/fs/cgroup/cpu.max") if Path(p).is_file()}
def save():
    (out/"capture.json").write_text(json.dumps(report,ensure_ascii=False,indent=2))
def stamp():
    return datetime.now(timezone.utc).isoformat()
rec=None
native_active=False
cdp=None
MAX_BYTES=20*1024*1024
def start_native(cdp,fps):
    return cdp.send("Page.startScreenRecording",{"audio":False,"maxWidth":W,"maxHeight":H,"frameRate":fps,"captureArea":"target"})
def stop_native(cdp,dest):
    t=time.monotonic()
    handle=cdp.send("Page.stopScreenRecording")["stream"]
    finalize=(time.monotonic()-t)*1000
    count=0
    tmp=dest.with_suffix(".partial")
    try:
        with tmp.open("xb") as f:
            while True:
                chunk=cdp.send("IO.read",{"handle":handle,"size":262144})
                data=base64.b64decode(chunk["data"],validate=True) if chunk.get("base64Encoded") else chunk["data"].encode("utf8")
                count+=len(data)
                if count>MAX_BYTES:raise ValueError("recording exceeds existing 20 MiB budget")
                f.write(data)
                if chunk.get("eof"):break
                if not data:raise ValueError("empty non-EOF stream chunk")
        assert count>0
        tmp.rename(dest)
    finally:
        cdp.send("IO.close",{"handle":handle})
        if tmp.exists():tmp.unlink()
    return {"finalize_ms":finalize,"drain_ms":(time.monotonic()-t)*1000-finalize,"bytes":count}
try:
    public_network(url)
    with sync_playwright() as p:
        opts=context_options(p,"pc")
        ctx=p.chromium.launch_persistent_context(profile.name,headless=False,args=["--kiosk","--window-position=0,0",f"--window-size={W},{H}","--start-fullscreen","--mute-audio",f"--disable-extensions-except={extension}",f"--load-extension={extension}"],**opts)
        worker=next((w for w in ctx.service_workers if w.url.startswith("chrome-extension://")),None)
        if worker is None:worker=ctx.wait_for_event("serviceworker",timeout=15000)
        assert worker.url.startswith("chrome-extension://")
        report["commands"]=worker.evaluate("chrome.commands.getAll()")
        worker.evaluate("prepare()")
        browser=ctx.browser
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
        page=ctx.pages[0] if ctx.pages else ctx.new_page()
        response=page.goto(url,wait_until="domcontentloaded",timeout=30000)
        assert response and response.ok
        notice=NoticeSession("auto")
        wait_ready(page,VIEWPORT["pc"],url,public_url,initial=True,notices=notice,timeout=30)
        assert public_url(page.url)==url
        report["cookie_operation"]=notice.cookie
        report["promotion_dismissed"]=notice.promotion
        report["initial_geometry"]=probe(page)["geometry"]
        report["browser_version"]=ctx.new_cdp_session(page).send("Browser.getVersion")["product"]
        report["method"]="CDP compositor recording" if codec=="native" else "X11 H.264" if codec=="x11" else "no recording"
        report["browser_executable"]=p.chromium.executable_path
        try:
            bcdp=browser.new_browser_cdp_session() if browser else ctx.new_cdp_session(page)
            gpu=bcdp.send("SystemInfo.getInfo")["gpu"]
            report["gpu"]={k:gpu.get(k) for k in ("devices","featureStatus")}
            aux=gpu.get("auxAttributes",{})
            report["gpu"]["aux"]={k:aux.get(k) for k in ("glRenderer","glVendor","softwareRendering","inProcessGpu","passthroughCmdDecoder")}
        except Exception as exc:report["gpu_error"]=str(exc)
        # Browser must occupy screen and viewport; no other desktop content.
        report["window"]=page.evaluate("() => ({innerWidth,innerHeight,outerWidth,outerHeight,screenX,screenY,screenWidth:screen.width,screenHeight:screen.height})")
        page.bring_to_front()
        page.wait_for_timeout(250)
        page.screenshot(path=out/"before.png",scale="css")
        reference=Image.open(out/"before.png").convert("RGB")
        assert reference.size==(W,H)
        def compare(a,b,box):
            aa=a.crop(box).resize((240,80),Image.Resampling.BOX)
            bb=b.crop(box).resize((240,80),Image.Resampling.BOX)
            return sum(ImageStat.Stat(ImageChops.difference(aa,bb)).mean)/3
        if True:
            # The browser may retain its own chrome even with kiosk requested under Xvfb.
            # Match the actual CSS viewport to a real desktop frame and record only that
            # rectangle at the input, never crop or edit the saved original video.
            root_png=subprocess.check_output(["ffmpeg","-v","error","-f","x11grab",
                                             "-video_size",f"{SW}x{SH}","-draw_mouse","0",
                                             "-i",os.environ["DISPLAY"]+"+0,0","-frames:v","1",
                                             "-c:v","png","-threads","1","-f","image2pipe","-"])
            screen=Image.open(io.BytesIO(root_png)).convert("RGB")
            assert screen.size==(SW,SH) and reference.size==(W,H)
            points=[(x,y,reference.getpixel((x,y))) for x in range(21,W-20,47)
                    for y in (12,27,45,75,150,290,440,590,740,H-20)]
            def score(x,y):
                return sum(sum(abs(a-b) for a,b in zip(screen.getpixel((x+px,y+py)),rgb))
                           for px,py,rgb in points)/(3*len(points))
            coarse=sorted((score(x,y),x,y) for x in range(0,SW-W+1,4) for y in range(0,SH-H+1,4))[:6]
            candidates={(x,y) for _,cx,cy in coarse for x in range(max(0,cx-4),min(SW-W,cx+4)+1)
                        for y in range(max(0,cy-4),min(SH-H,cy+4)+1)}
            top=sorted((score(x,y),x,y) for x,y in candidates)[:20]
            best=[]
            for _,x,y in top:
                crop=screen.crop((x,y,x+W,y+H))
                header=compare(reference,crop,(0,0,W,55))
                full=compare(reference,crop,(0,0,W,H))
                best.append((header+full,header,full,x,y))
            _,header,full,x,y=min(best)
            assert header<10 and full<15,(header,full,x,y)
            report["capture_rect"]={"x":x,"y":y,"width":W,"height":H,
                                    "reference_header_mae":header,"reference_full_mae":full}
            report["method"]="headed Chromium under Xvfb, FFmpeg x11grab actual matched viewport rectangle; no audio"
            display=os.environ["DISPLAY"]+f"+{x},{y}"
            report["mit_shm"]="MIT-SHM" in subprocess.check_output(["xdpyinfo","-queryExtensions"],text=True)
        report["ffmpeg"]=subprocess.check_output(["ffmpeg","-version"],text=True).splitlines()[0]
        report["ffprobe"]=subprocess.check_output(["ffprobe","-version"],text=True).splitlines()[0]
        # A single browser-native gesture request instead of host-side wheel steps.
        # smooth-control is deliberately programmatic, never a normal-input candidate.
        cdp=ctx.new_cdp_session(page)
        page.mouse.move(W//2,H//2)
        if measure:
            page.evaluate("""() => {
              const rows=[]; let active=true;
              const tick=(t)=>{if(!active)return; rows.push([t,scrollY]); requestAnimationFrame(tick)};
              requestAnimationFrame(tick);
              window.__dmBenchmark={rows,stop:()=>{active=false}};
            }""")
        report["host_before"]=host_snapshot()
        clip=out/("recording.webm" if codec in ("mediarecorder","webcodecs") else "recording.mp4")
        report["capture_started"]=stamp()
        t0=time.monotonic()
        report["launch_epoch_us"]=time.time_ns()//1000
        log=(out/"ffmpeg.log").open("w")
        if codec=="native":
            report["native_start"]=start_native(cdp,fps)
            native_active=True
        elif codec=="x11":
            rec=subprocess.Popen((["/usr/bin/time","-f","user=%U\\nsystem=%S\\nelapsed=%e\\nmaxrss_kb=%M\\nvoluntary_cs=%w\\ninvoluntary_cs=%c","-o",str(out/"encoder-time.txt")]+[]+["ffmpeg","-hide_banner","-loglevel","warning","-n","-f","x11grab",
                                  "-framerate",str(fps),"-video_size",f"{W}x{H}","-draw_mouse","0",
                                  "-i",display,"-an","-c:v","libx264","-preset","ultrafast","-tune","zerolatency",
                                  "-crf","23","-bf","0","-pix_fmt","yuv420p","-threads","2",
                                  "-enc_time_base","1:1000","-fps_mode","passthrough","-t","7",str(clip)]),
                                 stdin=subprocess.DEVNULL,stdout=log,stderr=log)
        elif codec in ("mediarecorder","webcodecs"):
            worker.evaluate("(mode) => arm(mode)",codec)
            page.bring_to_front()
            ids=subprocess.check_output(["xdotool","search","--onlyvisible","--class","chromium|chrome"],text=True).splitlines()
            assert ids,"no visible browser window"
            subprocess.run(["xdotool","windowfocus","--sync",ids[-1]],check=True,timeout=5)
            subprocess.run(["xdotool","key","--clearmodifiers","ctrl+shift+y"],check=True,timeout=5)
            deadline=time.monotonic()+12
            while time.monotonic()<deadline:
                st=worker.evaluate("status()")
                if st.get("error"):raise RuntimeError(st["error"])
                if st.get("state")=="recording":break
                page.wait_for_timeout(50)
            else:raise RuntimeError("extension action failed to start capture; no permission bypass")
            report["tab_start"]=st
            assert (st["settings"]["width"],st["settings"]["height"])==(W,H),st
        elif codec=="cap":
            cli=os.environ["CAP_CLI"]
            def cmd(*args):
                r=subprocess.run([cli,*args,"--json"],capture_output=True,text=True,timeout=20)
                if r.returncode:raise RuntimeError(str(args)+": "+r.stderr[-1000:])
                return json.loads(r.stdout)
            report["cap_version"]=cmd("version")
            report["cap_doctor"]=cmd("doctor")
            assert report["cap_doctor"].get("ok") and report["cap_doctor"].get("captureReady"),report["cap_doctor"]
            rules=cmd("automations","list");report["cap_automations"]=rules
            assert isinstance(rules,dict) and rules.get("rules")==[],"automation state not empty"
            targets=cmd("targets","screens");report["cap_screens"]=targets
            candidates=[t for t in targets if t.get("physicalSize")=={"width":W,"height":H}]
            assert len(candidates)==1,"no unique dedicated exact viewport display"
            assert report["capture_rect"]["x"]==0 and report["capture_rect"]["y"]==0
            cp=out/"source.cap"
            assert not cp.exists()
            cap_log=(out/"cap-events.ndjson").open("w")
            cap_err=(out/"cap.log").open("w")
            rec=subprocess.Popen([cli,"record","start","--screen",str(candidates[0]["id"]),"--mode","studio","--fps","30","--path",str(cp.resolve()),"--duration","7","--json"],stdout=cap_log,stderr=cap_err,stdin=subprocess.DEVNULL)
            deadline=time.monotonic()+15
            while time.monotonic()<deadline:
                events=[]
                for line in (out/"cap-events.ndjson").read_text().splitlines():
                    try:events.append(json.loads(line))
                    except json.JSONDecodeError:pass
                if any(e.get("type")=="started" for e in events):break
                if rec.poll() is not None:raise RuntimeError("Cap start failed")
                page.wait_for_timeout(50)
            else:raise RuntimeError("Cap start event timeout")
            report["cap_start"]=events
        # Time origin is after recorder start response; not synchronized with video PTS.
        t0=time.monotonic()
        def until(sec):
            while time.monotonic()-t0<sec:
                page.wait_for_timeout(min(100,max(1,(sec-(time.monotonic()-t0))*1000)))
        def scroll(label,direction,at):
            until(at)
            before=page.evaluate("() => ({t:performance.now(),y:scrollY})")
            begin=time.monotonic()-t0
            if mode=="gesture":
                cdp.send("Input.synthesizeScrollGesture",{"x":W//2,"y":H//2,"yDistance":-direction*DIST,
                          "speed":SPEED,"gestureSourceType":"mouse","preventFling":True})
            else:
                page.evaluate("(dy)=>window.scrollBy({top:dy,behavior:'smooth'})",direction*DIST)
            finish=time.monotonic()-t0
            after=page.evaluate("() => ({t:performance.now(),y:scrollY})")
            until(at+2.4)
            settled=page.evaluate("() => ({t:performance.now(),y:scrollY})")
            assert abs(settled["y"]-(DIST if direction==1 else 0))<=2,settled
            report["actions"].append({"id":label,"before":before,"after":after,"settled":settled,
                 "host_begin_ms":begin*1000,"host_end_ms":finish*1000})
        scroll("down",1,0.8)
        scroll("up",-1,4.0)
        until(7.0)
        if native_active:
            report["native_stop"]=stop_native(cdp,clip)
            native_active=False
        if codec in ("mediarecorder","webcodecs"):
            st=worker.evaluate("stopCapture()");report["tab_stop"]=st
            assert st.get("state")=="stopped" and not st.get("error"),st
            size=st["bytes"];assert 0<size<=MAX_BYTES
            dest=clip if codec=="mediarecorder" else out/"encoded.ivf"
            with dest.open("xb") as fp:
                for pos in range(0,size,192*1024):
                    chunk=worker.evaluate("([o,n]) => readCapture(o,n)",[pos,min(192*1024,size-pos)])
                    fp.write(base64.b64decode(chunk,validate=True))
            assert dest.stat().st_size==size
            if codec=="webcodecs":
                subprocess.run(["ffmpeg","-v","error","-n","-f","ivf","-i",str(dest),"-map","0:v:0","-c","copy","-fps_mode","passthrough",str(clip)],check=True,timeout=20)
                report["initial_mux"]="original VP8 packets to WebM, no re-encode"
                report["ivf_sha256"]=hashlib.sha256(dest.read_bytes()).hexdigest()
        if measure:
            report["raf"]=page.evaluate("() => {window.__dmBenchmark.stop();return window.__dmBenchmark.rows}")
        report["host_after"]=host_snapshot()
        report["end_url"]=public_url(page.url)
        report["final_geometry"]=probe(page)["geometry"]
        assert report["end_url"]==url
        assert not known_blocker(probe(page))
        if rec:
            while rec.poll() is None and time.monotonic()-t0<25:
                page.wait_for_timeout(100)
            assert rec.poll()==0,"recording did not exit successfully"
            if codec=="x11":
                report["encoder_time"]=(out/"encoder-time.txt").read_text()
            else:
                cap_log.close();cap_err.close()
                report["cap_validate"]=cmd("project","validate",str(cp.resolve()))
                originals=[f for f in cp.rglob("*") if f.is_file() and f.suffix.lower() in (".mp4",".webm")]
                report["cap_originals"]=[str(f.relative_to(cp)) for f in originals]
                assert len(originals)==1,"multiple or no original containers; no export"
                assert originals[0].stat().st_size<=MAX_BYTES
                if originals[0].suffix.lower()==".webm":clip=out/"recording.webm"
                shutil.copyfile(originals[0],clip)
                report["cap_original_sha256"]=hashlib.sha256(originals[0].read_bytes()).hexdigest()
        log.close()
        ctx.close()
        # Persistent context owns browser lifetime.
    def percentile(xs,q):
        if not xs:return None
        a=sorted(xs);return a[min(len(a)-1,math.ceil(len(a)*q)-1)]
    report["metrics"]=[]
    for a in report["actions"]:
        direction=1 if a["id"]=="down" else -1
        y0=a["before"]["y"]; t0=a["before"]["t"]
        pts=[(t-t0,direction*(y-y0)) for t,y in report.get("raf",[])
             if t0<=t<=a["settled"]["t"]]
        jumps=[abs(y-b[1]) for b,(t,y) in zip([(0,0)]+pts,pts)]
        gaps=[b[0]-a[0] for a,b in zip(pts,pts[1:])]
        actual=direction*(a["settled"]["y"]-y0)
        threshold=lambda q:next((round(t,3) for t,y in pts if y>=DIST*q),None)
        moving=[(t,y) for t,y in pts if 0<y<DIST]
        t10,t90,t95=threshold(.1),threshold(.9),threshold(.95)
        report["metrics"].append({"direction":a["id"],"actual_travel_px":actual,
          "t10_ms":t10,"t90_ms":t90,"t95_ms":t95,
          "t10_to_90_ms":None if t10 is None or t90 is None else round(t90-t10,3),
          "max_observed_step_px":max(jumps,default=None),
          "distinct_intermediate_y":len({y for t,y in moving}) if measure else None,
          "raf_gap_median_ms":statistics.median(gaps) if gaps else None,
          "raf_gap_p95_ms":percentile(gaps,.95),"raf_gap_max_ms":max(gaps,default=None),
          "host_call_ms":a["host_end_ms"]-a["host_begin_ms"]})
    if fps:
        report["sha256"]=hashlib.sha256(clip.read_bytes()).hexdigest()
        report["stream_info"]=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format","-of","json",str(clip)]))
        stream=next(x for x in report["stream_info"]["streams"] if x["codec_type"]=="video")
        report["actual_dimensions"]=[stream["width"],stream["height"]]
        assert (stream["width"],stream["height"])==(W,H),"viewport dimensions mismatch (no crop)"
        report["bytes"]=clip.stat().st_size
        assert report["bytes"]<=MAX_BYTES
        raw_probe=json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0",
                 "-show_frames","-show_entries","frame=best_effort_timestamp_time","-of","json",str(clip)],timeout=60))
        times=[round(float(f["best_effort_timestamp_time"])*1000,3) for f in raw_probe["frames"]]
        if codec=="webcodecs":
            source=report["tab_stop"]["timestamps_us"]
            assert len(source)==len(times),"mux frame count mismatch"
            err=max(abs((a-source[0])/1000-(b-times[0])) for a,b in zip(source,times))
            report["mux_max_timestamp_error_ms"]=err
            assert err<=1.001,"mux changed timestamps"
        gaps=[b-a for a,b in zip(times,times[1:])]
        assert len(times)>1
        report["video_metrics"]={"frames":len(times),"effective_fps":(len(times)-1)*1000/(times[-1]-times[0]),
              "pts_gap_median_ms":statistics.median(gaps),"pts_gap_p95_ms":percentile(gaps,.95),
              "pts_gap_max_ms":max(gaps),"nonincreasing_pts":sum(g<=0 for g in gaps),
              "gaps_over_1_5_nominal":sum(g>1500/fps for g in gaps),
              "expected_frames":fps*7}
        try:
            info=inspect(clip)
            report["media"]={k:v for k,v in info.items() if k!="times_ms"}
            report["validator"]="PASS"
        except Exception as exc:
            report["validator"]="FAIL"
            report["validation_error"]=str(exc)
            info=None
        # Diagnostic decoded frames even if the official timestamp gate rejected.
        raw=subprocess.check_output(["ffmpeg","-v","error","-threads","2","-i",str(clip),"-vf","scale=160:100:flags=area",
              "-pix_fmt","rgb24","-fps_mode","passthrough","-f","rawvideo","-"],timeout=90)
        frames=[raw[i:i+48000] for i in range(0,len(raw),48000)]
        assert len(frames)==len(times)
        diffs=[sum(abs(x-y) for x,y in zip(a,b))/48000 for a,b in zip(frames,frames[1:])]
        report["video_metrics"].update({"exact_duplicate_reduced_frames":sum(a==b for a,b in zip(frames,frames[1:])),
             "rgb_mae_max":max(diffs),"rgb_mae_p95":percentile(diffs,.95)})
        # Pixel-based near-static interval aligned on the first large green region, not host event time.
        roi=[bytes(v for yy in range(15,88) for v in f[(yy*160+4)*3:(yy*160+150)*3]) for f in frames]
        rgaps=[sum(abs(x-y) for x,y in zip(a,b))/len(a) for a,b in zip(roi,roi[1:])]
        green=[sum(1 for i in range(0,len(f),3) if f[i]>150 and f[i+1]>180 and f[i+2]<85)/(len(f)//3) for f in roi]
        anchor=next((i for i,v in enumerate(green) if v>.10),None)
        if anchor is not None:
            longest=0; current=0
            for i,d in enumerate(rgaps):
                if times[anchor]-200<=times[i] and times[i+1]<=times[anchor]+1100 and d<=.25:
                    current+=times[i+1]-times[i];longest=max(longest,current)
                else:current=0
            report["video_metrics"]["near_static_roi_max_ms"]=longest
            report["video_metrics"]["green_anchor_ms"]=times[anchor]-times[0]
        # Movement window uses host launch-relative approximate times; no PTS synchronization claim.
        for a in report["actions"]:
            low,high=a["host_begin_ms"],a["host_end_ms"]
            within=[d for i,d in enumerate(diffs) if low<=times[i]-times[0]<=high]
            a["approx_video_change_frames"]=sum(d>=1 for d in within)
            a["approx_video_interval_frames"]=len(within)
        if len(times)>1:
            wanted=[0,850,1000,1150,1300,1450,1600,1800,2200,3000,3650,6000]
            indices=sorted({min(range(len(times)),key=lambda i:abs(times[i]-times[0]-ms)) for ms in wanted})
            # Diagnostic extraction even for timestamps rejected by inspect; no video mutation.
            decoded={}
            import tempfile
            with tempfile.TemporaryDirectory() as tmp:
                select="select="+"+".join("eq(n\\,"+str(n)+")" for n in indices)
                subprocess.run(["ffmpeg","-v","error","-threads","2","-i",str(clip),"-vf",select,"-fps_mode","passthrough","-c:v","png","-threads","1",str(Path(tmp)/"frame-%03d.png")],check=True,timeout=60)
                files=sorted(Path(tmp).glob("frame-*.png"))
                assert len(files)==len(indices)
                decoded=dict(zip(indices,[p.read_bytes() for p in files]))
            sheet=Image.new("RGB",(1440,249*3),"#202020")
            draw=ImageDraw.Draw(sheet)
            for i,(n,data) in enumerate(decoded.items()):
                im=Image.open(io.BytesIO(data)).convert("RGB")
                if i==0:
                    report["recorded_header_mae"]=compare(reference,im,(0,0,W,55))
                    report["recorded_full_mae"]=compare(reference,im,(0,0,W,H))
                x=(i%4)*360;y=(i//4)*249
                sheet.paste(im.resize((360,round(360*H/W)),Image.Resampling.LANCZOS),(x,y+24))
                draw.text((x+5,y+5),f"{codec} {fps} | {times[n]-times[0]:.1f} ms | frame {n}",fill="white")
            sheet.save(out/"contact.jpg",quality=90)
            report["samples"]=[{"frame":n,"ms":times[n]-times[0]} for n in indices]
            n=min(indices,key=lambda n:abs(times[n]-times[0]-3650));(out/"settled.png").write_bytes(decoded[n])
            im=Image.open(out/"settled.png").convert("RGB")
            def edge(image):
                pix=image.load(); xs=range(round(W*.025),round(W*.12),4)
                good=set()
                for yy in range(100,H):
                    hits=sum(1 for xx in xs if (lambda p:p[0]>150 and p[1]>180 and p[2]<85)(pix[xx,yy]))
                    if hits/len(xs)>.8:good.add(yy)
                return next((y for y in sorted(good) if all(z in good for z in range(y,y+20))),None)
            y=edge(im);report["composition"]={"green_edge_y":y,"target_y":406,"abs_error_px":abs(y-406) if y is not None else None,"reference_viewport_inferred":True,"sample_ms":times[n]-times[0]}
            report["composition_gate"]=y is not None and abs(y-406)<=20
            assert report["recorded_header_mae"]<15 and report["recorded_full_mae"]<20,"recording viewport mismatch"
    save()
    print(json.dumps({k:v for k,v in report.items() if k!="raf"},ensure_ascii=False,indent=2),flush=True)
except Exception as exc:
    report["errors"].append(str(exc))
    save()
    raise
finally:
    if native_active and cdp is not None:
        try:
            h=cdp.send("Page.stopScreenRecording").get("stream")
            if h:cdp.send("IO.close",{"handle":h})
        except Exception:pass
    if rec is not None and rec.poll() is None:
        rec.terminate()
        rec.wait(timeout=10)

    profile.cleanup()
