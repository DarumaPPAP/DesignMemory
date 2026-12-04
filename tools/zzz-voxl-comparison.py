"""ZZZ real-site CPU affinity comparison, experimental only.
Voxl feasibility derived from #58 blob 358390eaa4aea025a33fcbf3b668336a03c8681db224b9f4e05f91b7146d2ae9. Original capture derived from tools/render-pacing.py blob 18c85eb73b94f2a19e8595b1745f3bde5637f8481ba24b9121a4e69d5249dc3b.
Run under taskset + Xvfb; no library writes, no audio or persistent storage.
"""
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
import secrets
import tempfile
import urllib.request
import urllib.error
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
assert codec in ("x11","voxl")
assert (fps==0)==(codec=="baseline")
condition=sys.argv[7]
assert condition in ("A","B")
assert measure==(condition!="E")
wide=sys.argv[6]=="wide"
W,H=(1920,946) if wide else (1440,900)
assert wide and (codec=="baseline")== (condition in ("B","H"))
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
env_case=os.environ["DM_ENV_CASE"]
tuning=os.environ["DM_RECORD_TUNING"]
# All three use the same fullscreen geometry and one encoder/conversion thread.
tunings={"EF":(1,1,[]),"V1":(1,1,[]),"V2":(1,1,[])}
assert (tuning=="EF")== (codec=="x11")
enc_threads,filter_threads,browser_flags=tunings[tuning]
assert env_case=="A2"
report["tuning"]={"id":tuning,"encoder_threads":enc_threads,
                  "filter_threads":filter_threads,"browser_flags":browser_flags}
filter_args=[] if filter_threads is None else ["-filter_threads",str(filter_threads)]
pool=sorted(os.sched_getaffinity(0))
configs={"B1":(1,0),"A1":(1,1),"B2":(2,0),"A2":(2,2),"S11":(1,1),
         "B4":(4,0),"A4":(4,4),"S31":(3,1),"S22":(2,2),"B8":(8,0),"A8":(8,8)}
n_browser,n_encoder=configs[env_case]
split=env_case.startswith("S")
required=n_browser+n_encoder if split else n_browser
assert len(pool)==required, (env_case,pool,required)
assert (n_encoder==0)==(condition=="B")
browser_cpus=pool[:n_browser]
encoder_cpus=pool[n_browser:] if split else pool[:n_encoder]
report["environment"]={"case":env_case,"pool":pool,"browser_cpus":browser_cpus,
                       "encoder_cpus":encoder_cpus,"xvfb_cpus":pool,"split":split}
def cpu_list(cpus):
    return ",".join(map(str,cpus))
report["host"]={"cpus":os.cpu_count(),"affinity":sorted(os.sched_getaffinity(0)),"cpu_model":next((x.split(":",1)[1].strip() for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("model name")),None)}
def host_snapshot():
    return {p:Path(p).read_text() for p in ("/proc/stat","/proc/pressure/cpu","/sys/fs/cgroup/cpu.stat","/sys/fs/cgroup/cpu.max") if Path(p).is_file()}
def save():
    (out/"capture.json").write_text(json.dumps(report,ensure_ascii=False,indent=2))
def stamp():
    return datetime.now(timezone.utc).isoformat()
rec=None
voxl=None
voxl_log=None
voxl_id=None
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
opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
password=secrets.token_urlsafe(24)
def voxl_request(path,method="GET",cap=MAX_BYTES,timeout=20):
    req=urllib.request.Request("http://127.0.0.1:16901"+path,method=method,
        headers={"Authorization":"Bearer "+password})
    with opener.open(req,timeout=timeout) as response:
        data=response.read(cap+1)
        if len(data)>cap:raise ValueError("response exceeds capture budget")
        return data
def proc_cpu(pid):
    fields=Path(f"/proc/{pid}/stat").read_text().rsplit(")",1)[1].split()
    return (int(fields[11])+int(fields[12]))/os.sysconf("SC_CLK_TCK")
try:
    public_network(url)
    # The Playwright driver and all Chromium children inherit this affinity.
    os.sched_setaffinity(0,set(browser_cpus))
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=False,args=["--kiosk","--window-position=0,0",f"--window-size={W},{H}","--mute-audio"]+browser_flags)
        os.sched_setaffinity(0,set(pool))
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
        fullscreen=ctx.new_cdp_session(page)
        win=fullscreen.send("Browser.getWindowForTarget")
        fullscreen.send("Browser.setWindowBounds",{"windowId":win["windowId"],"bounds":{"windowState":"fullscreen"}})
        page.wait_for_timeout(1000)
        response=page.goto(url,wait_until="domcontentloaded",timeout=30000)
        assert response and response.ok
        notice=NoticeSession("auto")
        wait_ready(page,VIEWPORT["pc"],url,public_url,initial=True,notices=notice,timeout=30)
        assert public_url(page.url)==url
        report["cookie_operation"]=notice.cookie
        report["promotion_dismissed"]=notice.promotion
        report["initial_geometry"]=probe(page)["geometry"]
        report["browser_version"]=browser.version
        report["method"]="voxl H.264 VFR" if codec=="voxl" else "X11 H.264"
        report["browser_executable"]=p.chromium.executable_path
        bcdp=browser.new_browser_cdp_session()
        processes=bcdp.send("SystemInfo.getProcessInfo")["processInfo"]
        observed=[]
        for process in processes:
            pid=int(process["id"])
            try:
                affinity=sorted(os.sched_getaffinity(pid))
            except ProcessLookupError:
                continue
            observed.append({"pid":pid,"type":process["type"],"affinity":affinity})
            assert affinity==browser_cpus,(process,affinity,browser_cpus)
        assert any(p["type"]=="browser" for p in observed),observed
        report["environment"]["observed_browser_affinity"]=observed
        browser_pid=next(p["pid"] for p in observed if p["type"]=="browser")
        argv=Path(f"/proc/{browser_pid}/cmdline").read_bytes().decode().split(chr(0))
        report["tuning"]["observed_browser_flags"]=[a for a in argv if a in browser_flags]
        assert all(a in argv for a in browser_flags),argv[:6]
        try:
            gpu=bcdp.send("SystemInfo.getInfo")["gpu"]
            report["gpu"]={k:gpu.get(k) for k in ("devices","featureStatus")}
            aux=gpu.get("auxAttributes",{})
            report["gpu"]["aux"]={k:aux.get(k) for k in ("glRenderer","glVendor","softwareRendering","inProcessGpu","passthroughCmdDecoder")}
        except Exception as exc:report["gpu_error"]=str(exc)
        # Browser must occupy screen and viewport; no other desktop content.
        report["window"]=page.evaluate("() => ({innerWidth,innerHeight,outerWidth,outerHeight,screenX,screenY,screenWidth:screen.width,screenHeight:screen.height})")
        if condition=="F":
            # Bounded readiness of the currently visible content only, no scroll/preplay or hidden image decode.
            report["readiness"]=page.evaluate("""async () => {
              const t=performance.now(); const images=[...document.images].filter(i=>{const r=i.getBoundingClientRect();return r.width>0&&r.height>0&&r.bottom>0&&r.top<innerHeight&&r.right>0&&r.left<innerWidth});
              const snapshot=()=>({fontStatus:document.fonts.status,visible:images.length,complete:images.filter(i=>i.complete&&i.naturalWidth>0).length});
              const before=snapshot();let timeout=false;
              const ready=Promise.allSettled([document.fonts.ready,...images.filter(i=>i.complete&&i.naturalWidth>0).map(i=>i.decode())]);
              await Promise.race([ready,new Promise(r=>setTimeout(()=>{timeout=true;r()},2000))]);
              return {before,after:snapshot(),elapsed_ms:performance.now()-t,timeout};
            }""")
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
            assert (x,y)==(0,0), "voxl records the entire root; viewport must be full screen"
            report["method"]="headed Chromium under Xvfb, matched full root; "+codec+"; no audio"
            display=os.environ["DISPLAY"]+f"+{x},{y}"
            report["mit_shm"]="MIT-SHM" in subprocess.check_output(["xdpyinfo","-queryExtensions"],text=True)
        if codec=="voxl":
            binary=os.environ["DM_VOXL_BINARY"]
            env=dict(os.environ,VOXL_PASSWORD=password,RUST_LOG="info")
            if tuning=="V1":env["VOXL_NO_DIRECT_FB"]="1"
            else:env.pop("VOXL_NO_DIRECT_FB",None)
            voxl_log=tempfile.TemporaryFile(mode="w+b")
            args=[binary,"--addr=127.0.0.1","--port=16901","--read-only",
                  "--file-transfers=none","--enable-clipboard=false","--audio-enabled=false",
                  "--microphone-enabled=false","--enable-resize=false","--stripes=1",
                  "--framerate=30","--encoder-threads=1","--convert-threads=1",
                  "--adaptive-threads=false","--preset=ultrafast","--crf=23",
                  "--paintover-burst=0","--max-record-seconds=10"]
            report["voxl"]={"argv":args[1:],"version":subprocess.check_output([binary,"--version"],text=True).strip(),
                "sha256":hashlib.sha256(Path(binary).read_bytes()).hexdigest()}
            voxl=subprocess.Popen(args,env=env,stdin=subprocess.DEVNULL,stdout=voxl_log,stderr=voxl_log)
            deadline=time.monotonic()+12
            while True:
                assert voxl.poll() is None,"voxl exited before readiness"
                try:
                    voxl_request("/healthz",cap=65536,timeout=1)
                    break
                except (OSError,urllib.error.URLError):
                    if time.monotonic()>deadline:raise
                    time.sleep(.15)
            report["environment"]["observed_encoder_affinity"]=sorted(os.sched_getaffinity(voxl.pid))
            assert report["environment"]["observed_encoder_affinity"]==encoder_cpus
            shot=Image.open(io.BytesIO(voxl_request("/screenshot"))).convert("RGB")
            assert shot.size==(W,H)
            hm=compare(reference,shot,(0,0,W,55));fm=compare(reference,shot,(0,0,W,H))
            report["voxl"]["screenshot_mae"]={"header":hm,"full":fm}
            assert hm<10 and fm<15, (hm,fm)
            startup=os.pread(voxl_log.fileno(),min(os.fstat(voxl_log.fileno()).st_size,131072),0).decode(errors="replace")
            direct="capturing directly from the Xvfb framebuffer" in startup
            getimage="capturing via MIT-SHM GetImage" in startup
            report["voxl"]["direct_framebuffer"]=direct
            report["voxl"]["mit_shm_getimage"]=getimage
            assert ((direct and not getimage) if tuning=="V2" else (getimage and not direct)), "capture backend not verified"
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
        if condition in ("G","H"):
            page.evaluate("""() => {
              const rows=[];const supported=PerformanceObserver.supportedEntryTypes.includes('long-animation-frame');
              const obs=supported?new PerformanceObserver(l=>{for(const e of l.getEntries())if(rows.length<256)rows.push({start:e.startTime,duration:e.duration,renderStart:e.renderStart,styleAndLayoutStart:e.styleAndLayoutStart,blockingDuration:e.blockingDuration,scripts:e.scripts.length})}):null;
              if(obs)obs.observe({type:'long-animation-frame'});
              window.__dmLoaf={rows,supported,stop:()=>{if(obs)obs.disconnect()}};
            }""")
            trace_done=[]
            bcdp.on("Tracing.tracingComplete",lambda ev:trace_done.append(ev))
            bcdp.send("Tracing.start",{"transferMode":"ReturnAsStream","streamFormat":"json","traceConfig":{"recordMode":"recordUntilFull","traceBufferSizeInKb":16384,"includedCategories":["cc","cc,benchmark","viz","gpu","scheduler","blink","blink.image_decoding","devtools.timeline","benchmark","input"]}})
        report["host_before"]=host_snapshot()
        clip=out/"recording.mp4"
        report["capture_started"]=stamp()
        t0=time.monotonic()
        report["launch_epoch_us"]=time.time_ns()//1000
        log=(out/"ffmpeg.log").open("w")
        if codec=="voxl":
            voxl_cpu_start=proc_cpu(voxl.pid)
            voxl_id=int(json.loads(voxl_request("/record/start","POST",cap=65536))["id"])
        elif codec=="native":
            report["native_start"]=start_native(cdp,fps)
            native_active=True
        elif codec=="x11":
            rec=subprocess.Popen((["/usr/bin/time","-f","user=%U\\nsystem=%S\\nelapsed=%e\\nmaxrss_kb=%M\\nvoluntary_cs=%w\\ninvoluntary_cs=%c","-o",str(out/"encoder-time.txt")]+["taskset","-c",cpu_list(encoder_cpus),"ffmpeg","-hide_banner","-loglevel","warning","-n"]+filter_args+["-f","x11grab",
                                  "-framerate",str(fps),"-video_size",f"{W}x{H}","-draw_mouse","0",
                                  "-i",display,"-an","-c:v","libx264","-preset","ultrafast","-tune","zerolatency",
                                  "-crf","23","-bf","0","-pix_fmt","yuv420p","-threads",str(enc_threads),
                                  "-enc_time_base","1:1000","-fps_mode","passthrough","-t","7",str(clip)]),
                                 stdin=subprocess.DEVNULL,stdout=log,stderr=log)
        if rec:
            deadline=time.monotonic()+2
            actual=[]
            while time.monotonic()<deadline and rec.poll() is None:
                try:
                    children=Path(f"/proc/{rec.pid}/task/{rec.pid}/children").read_text().split()
                    for child in children:
                        if Path(f"/proc/{child}/comm").read_text().strip()=="ffmpeg":
                            actual=sorted(os.sched_getaffinity(int(child)))
                            break
                except (FileNotFoundError,ProcessLookupError):
                    pass
                if actual:break
                time.sleep(.01)
            assert actual==encoder_cpus,(actual,encoder_cpus)
            report["environment"]["observed_encoder_affinity"]=actual
            argv=Path(f"/proc/{child}/cmdline").read_bytes().decode().split(chr(0))
            assert argv[argv.index("-threads")+1]==str(enc_threads)
            if filter_threads is not None:
                assert argv[argv.index("-filter_threads")+1]==str(filter_threads)
            report["tuning"]["encoder_argv"]=argv
            report["tuning"]["encoder_threads_initial"]=len(list(Path(f"/proc/{child}/task").iterdir()))
        # Time origin is after the recorder starts; not synchronized with video PTS.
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
        if codec=="voxl":
            data=voxl_request(f"/record/stop?id={voxl_id}","POST")
            voxl_id=None
            assert data[4:8]==b"ftyp", "not an MP4 response"
            clip.write_bytes(data)
            report["voxl"]["record_interval_cpu_seconds"]=proc_cpu(voxl.pid)-voxl_cpu_start
            report["voxl"]["recording_bytes"]=len(data)
            voxl.terminate();voxl.wait(timeout=10)
        if native_active:
            report["native_stop"]=stop_native(cdp,clip)
            native_active=False
        if measure:
            report["raf"]=page.evaluate("() => {window.__dmBenchmark.stop();return window.__dmBenchmark.rows}")
        report["host_after"]=host_snapshot()
        if condition in ("G","H"):
            report["loaf"]=page.evaluate("() => {const s=window.__dmLoaf;s.stop();return {supported:s.supported,rows:s.rows}}")
            bcdp.send("Tracing.end")
            deadline=time.monotonic()+10
            while not trace_done and time.monotonic()<deadline:page.wait_for_timeout(50)
            report["trace"]={"status":"missing"}
            if trace_done:
                ev=trace_done[0]; handle=ev.get("stream"); report["trace"]={"status":"missing-stream","data_loss":ev.get("dataLossOccurred")}
                if handle:
                    try:
                        buf=bytearray()
                        while True:
                            chunk=bcdp.send("IO.read",{"handle":handle,"size":262144})
                            buf.extend(base64.b64decode(chunk["data"]) if chunk.get("base64Encoded") else chunk["data"].encode())
                            if len(buf)>24*1024*1024:raise ValueError("trace exceeds temporary 24MiB cap")
                            if chunk.get("eof"):break
                        obj=json.loads(buf)
                        # Do not keep raw trace or URLs; retain names, phases, thread ids and numeric durations only.
                        events=obj.get("traceEvents",[])
                        from collections import Counter,defaultdict
                        names=Counter(e.get("name","") for e in events)
                        interesting=re.compile(r"FrameSequence|FramePresented|PipelineReporter|DrawAndSwap|RasterTask|Decode|BeginMainFrame|Commit|Activate|EventLatency|WaitForSwap|SkipBeginImplFrame|Presentation")
                        counts={n:v for n,v in names.items() if interesting.search(n)}
                        spans=defaultdict(list); tracks=defaultdict(list); examples=[]
                        for e in events:
                            n=e.get("name",""); ph=e.get("ph")
                            if not interesting.search(n):continue
                            if ph=="X" and isinstance(e.get("dur"),(int,float)):spans[n].append(e["dur"]/1000)
                            if "FramePresented" in n and ph in ("b","B","X","i","I","n") and isinstance(e.get("ts"),(int,float)):
                                key=(n,e.get("pid"),e.get("tid"),str(e.get("id",e.get("id2",""))))
                                tracks[str(key)].append(e["ts"]/1000)
                            if ("FrameSequenceTracker" in n or "FramePresented" in n) and len(examples)<20:
                                args=e.get("args",{})
                                examples.append({"name":n,"ph":ph,"pid":e.get("pid"),"tid":e.get("tid"),"ts":e.get("ts"),"numeric_args":{k:v for k,v in args.items() if type(v) in (int,float,bool)}})
                        report["trace"].update({"status":"parsed","bytes":len(buf),"event_count":len(events),"counts":counts,"complete_span_ms":{n:{"count":len(v),"sum":sum(v),"max":max(v)} for n,v in spans.items()},"presented_tracks":[{"track":k,"count":len(v),"max_interval_ms":max((b-a for a,b in zip(sorted(set(v)),sorted(set(v))[1:])),default=None)} for k,v in tracks.items() if len(v)>1],"examples":examples})
                    except Exception as exc:report["trace"]["error"]=str(exc)
                    finally:bcdp.send("IO.close",{"handle":handle})
        report["end_url"]=public_url(page.url)
        report["final_geometry"]=probe(page)["geometry"]
        assert report["end_url"]==url
        assert not known_blocker(probe(page))
        if rec:
            while rec.poll() is None and time.monotonic()-t0<25:
                page.wait_for_timeout(100)
            assert rec.poll()==0,"recording did not exit successfully"
            report["encoder_time"]=(out/"encoder-time.txt").read_text()
        log.close()
        ctx.close()
        browser.close()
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
        assert (stream["width"],stream["height"])==(W,H),"viewport dimensions mismatch"
        report["bytes"]=clip.stat().st_size
        assert report["bytes"]<=MAX_BYTES,"video exceeds 20 MiB budget"
        raw_probe=json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0",
                 "-show_frames","-show_entries","frame=best_effort_timestamp_time","-of","json",str(clip)],timeout=60))
        times=[round(float(f["best_effort_timestamp_time"])*1000,3) for f in raw_probe["frames"]]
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
            if codec=="x11":assert info is not None,report.get("validation_error")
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
    if voxl is not None and voxl.poll() is None:
        voxl.terminate()
        voxl.wait(timeout=10)
    if voxl_log is not None:
        voxl_log.seek(0)
        content=voxl_log.read(262144).decode(errors="replace")
        keep=[l.replace(password,"[redacted]") for l in content.splitlines() if any(k in l for k in ("capturing directly","capturing via","framebuffer not found","capturing 1920","x264","error","ERROR")) and "token=" not in l]
        (out/"voxl-diagnostics.log").write_text("\n".join(keep))
        voxl_log.close()
    if rec is not None and rec.poll() is None:
        rec.terminate()
        rec.wait(timeout=10)
