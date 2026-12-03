"""Experimental offline reconstruction, not a real-time recording.
Use native virtual time rather than replacing page JavaScript APIs.
No library writes. Calibration failure blocks external-site capture.
"""
import base64, hashlib, io, json, math, statistics, subprocess, sys, time, faulthandler
from pathlib import Path
from urllib.parse import urlsplit
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
from capture_web import public_network
from capture_quality import (VIEWPORT, context_options, wait_ready, NoticeSession, probe, known_blocker,
    choose_button, REJECT_LABELS, NECESSARY_LABELS, ACCEPT_LABELS, DISMISS_LABELS, ACCEPT_GRACE_SECONDS)
from designmemory import public_url
from dynamic_analysis import inspect, sample_frames

FPS=int(sys.argv[1]); assert FPS in (60,120)
OUT=Path(sys.argv[2]);OUT.mkdir(parents=True,exist_ok=True)
URL="https://zenless.hoyoverse.com/ja-jp/main"
FLAGS=["--deterministic-mode","--enable-begin-frame-control","--disable-new-content-rendering-timeout",
       "--run-all-compositor-stages-before-draw","--disable-threaded-animation","--disable-threaded-scrolling",
       "--disable-checker-imaging","--disable-image-animation-resync","--enable-surface-synchronization"]
R={"fps":FPS,"source":"offline simulated time, not wall-clock video","fixture":{},"site":{}}
def save():
    (OUT/"report.json").write_text(json.dumps(R,ensure_ascii=False,indent=2))
def checkpoint(stage,**fields):
    R["site"].update({"stage":stage,**fields})
    save()
    print("SITE",stage,fields,flush=True)

def percentile(xs,q):
    return sorted(xs)[min(len(xs)-1,math.ceil(len(xs)*q)-1)] if xs else None

class Clock:
    def __init__(self,page,cdp):
        self.page=page; self.cdp=cdp; self.dt=1000/FPS; self.elapsed=0
        self.events=0
        cdp.on("Emulation.virtualTimeBudgetExpired",self.on_expired)
        self.base=cdp.send("Emulation.setVirtualTimePolicy",{"policy":"pause"})["virtualTimeTicksBase"]
    def on_expired(self,_): self.events+=1
    def draw(self):
        result=self.cdp.send("HeadlessExperimental.beginFrame",{"frameTimeTicks":self.base+self.elapsed,
              "interval":self.dt,"noDisplayUpdates":False,"screenshot":{"format":"png"}})
        if not result.get("screenshotData"):
            raise RuntimeError("beginFrame returned no screenshot; no fabricated replacement")
        return base64.b64decode(result["screenshotData"],validate=True)
    def advance(self):
        expected=self.events+1
        self.cdp.send("Emulation.setVirtualTimePolicy",{"policy":"advance","budget":self.dt,"maxVirtualTimeTaskStarvationCount":1000})
        limit=time.monotonic()+3
        while self.events<expected and time.monotonic()<limit:self.page.wait_for_timeout(5)
        if self.events<expected:raise RuntimeError("virtual time budget event timeout")
        self.elapsed+=self.dt
    def close(self):
        self.cdp.send("Emulation.setVirtualTimePolicy",{"policy":"advance"})

class Writer:
    def __init__(self,dest):
        self.dest=dest;self.hashes=[];self.latencies=[]
        self.proc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-framerate",str(FPS),
            "-c:v","png","-i","pipe:0","-an","-c:v","libx264","-preset","ultrafast","-crf","18","-bf","0",
            "-pix_fmt","yuv420p","-threads","2","-movflags","+faststart",str(dest)],stdin=subprocess.PIPE)
        self.start=time.monotonic()
    def write(self,data):
        self.hashes.append(hashlib.sha256(data).hexdigest())
        self.proc.stdin.write(data)
    def close(self):
        self.proc.stdin.close()
        assert self.proc.wait(timeout=90)==0,"ffmpeg failed"
        info=inspect(self.dest)
        assert info["frame_count"]==len(self.hashes)
        assert self.dest.stat().st_size<=20*1024*1024
        return {"frame_count":len(self.hashes),"different_png_hashes":len(set(self.hashes)),
                "adjacent_identical_png":sum(a==b for a,b in zip(self.hashes,self.hashes[1:])),
                "duration_ms":info["duration_ms"],"bytes":self.dest.stat().st_size,
                "sha256":hashlib.sha256(self.dest.read_bytes()).hexdigest(),"generation_wall_seconds":time.monotonic()-self.start,
                "inspect":"PASS","frame_hashes":self.hashes}
    def abort(self):
        if self.proc.poll() is None:self.proc.kill();self.proc.wait()

FIXTURE="""<!doctype html><style>html,body{margin:0;background:#101010}#css,#js,#timer{position:absolute;width:24px;height:24px;left:0}#css{top:20px;background:red}#js{top:60px;background:lime}#timer{top:100px;background:#444}#css.go{animation:slide 1s linear forwards}@keyframes slide{from{transform:translateX(0px)}to{transform:translateX(240px)}}</style>
<div id=css></div><div id=js></div><div id=timer></div><script>
window.samples=[];window.timerAt=null;window.go=()=>{window.origin=performance.now();document.querySelector('#css').classList.add('go');
setTimeout(()=>{window.timerAt=performance.now()-origin;document.querySelector('#timer').style.background='blue'},500);
function frame(t){const elapsed=performance.now()-origin;document.querySelector('#js').style.transform='translateX('+Math.min(240,Math.max(0,elapsed)*0.24)+'px)';samples.push([t,elapsed]);requestAnimationFrame(frame)}
requestAnimationFrame(frame)};</script>"""
def pixels(data):
    with Image.open(io.BytesIO(data)) as im:
        im=im.convert("RGB")
        assert im.size==(1440,900),im.size
        red=[x for x in range(300) if (lambda p:p[0]>160 and p[1]<90 and p[2]<90)(im.getpixel((x,30)))]
        green=[x for x in range(300) if (lambda p:p[1]>160 and p[0]<90 and p[2]<90)(im.getpixel((x,70)))]
        t=im.getpixel((10,110))
        return (min(red) if red else None,min(green) if green else None,t[2]>150 and t[0]<100)

def fixture(browser,p):
    ctx=browser.new_context(viewport={"width":1440,"height":900},device_scale_factor=1)
    page=ctx.new_page();errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.set_content(FIXTURE,wait_until="domcontentloaded")
    cdp=ctx.new_cdp_session(page)
    clock=Clock(page,cdp);w=None;rows=[]
    try:
        first=clock.draw()
        assert pixels(first)[:2]==(0,0),"fixture initial pixels missing"
        page.evaluate("go()")
        w=Writer(OUT/"fixture.mp4")
        for n in range(FPS+1):
            if n:clock.advance()
            data=clock.draw()
            x,y,timer=pixels(data)
            row=page.evaluate("""() => ({elapsed:performance.now()-origin,css:document.querySelector('#css').getBoundingClientRect().x,js:document.querySelector('#js').getBoundingClientRect().x,timer:timerAt,callbacks:samples.length})""")
            rows.append(dict(frame=n,virtual_ms=n*1000/FPS,pixel_css=x,pixel_js=y,pixel_timer=timer,**row))
            w.write(data)
        meta=w.close()
        R["fixture"]={"rows":rows,"media":meta,"page_errors":errors}
        # CSS may start on the first compositor frame after go(), so allow two frame intervals.
        error_css=max(abs(x["pixel_css"]-min(240,x["virtual_ms"]*.24)) for x in rows if x["pixel_css"] is not None)
        error_js=max(abs(x["pixel_js"]-min(240,x["virtual_ms"]*.24)) for x in rows if x["pixel_js"] is not None)
        elapsed_error=max(abs(x["elapsed"]-x["virtual_ms"]) for x in rows)
        R["fixture"].update({"max_css_pixel_error":error_css,"max_js_pixel_error":error_js,"max_clock_error_ms":elapsed_error})
        assert not errors and all(x["pixel_css"] is not None and x["pixel_js"] is not None for x in rows)
        assert error_css<=2*240/FPS+2 and error_js<=2*240/FPS+2,"animation pixel error"
        assert elapsed_error<=2*1000/FPS,"clock mismatch"
        assert rows[-1]["callbacks"]>=FPS-2,"rAF callbacks missing"
        assert rows[-1]["pixel_timer"] and abs(rows[-1]["timer"]-500)<=2*1000/FPS,"timer mismatch"
        assert not any(x["pixel_timer"] for x in rows if x["virtual_ms"]<500-2*1000/FPS)
        R["fixture"]["gate"]="PASS"
    except Exception:
        R["fixture"].setdefault("rows",rows)
        R["fixture"]["gate"]="FAIL"
        if w:w.abort()
        raise
    finally:
        try:clock.close()
        except Exception:pass
        ctx.close()

def prepare_site(page,cdp):
    # BeginFrame control stalls Playwright's automatic two-rAF stability check.
    # Keep the existing scoped notice/label selection policy; perform a genuine
    # mouse click only after two rendered frames and hit-testing the same button.
    def pump():
        cdp.send("HeadlessExperimental.beginFrame",{"interval":1000/60})
        page.wait_for_timeout(60)
    def snapshot(loc):
        return loc.evaluate("""e => {const r=e.getBoundingClientRect(),x=r.x+r.width/2,y=r.y+r.height/2,h=document.elementFromPoint(x,y);
        return {x,y,w:r.width,h:r.height,hit:!!h&&(h===e||e.contains(h))}}""")
    def click_scoped(loc):
        a=snapshot(loc);pump();b=snapshot(loc)
        if not a["hit"] or not b["hit"] or not loc.is_visible() or not loc.is_enabled():return False
        if max(abs(a[k]-b[k]) for k in ("x","y","w","h"))>.5:return False
        page.mouse.click(b["x"],b["y"])
        pump()
        return True
    notice=NoticeSession("auto")
    deadline=time.monotonic()+30
    while time.monotonic()<deadline:
        pump()
        state=probe(page)
        assert public_url(page.url)==URL
        if state["cookie"] and state["ready"]:
            if notice.cookie is not None:continue
            if notice.cookie_seen is None:notice.cookie_seen=time.monotonic()
            for labels,result in ((REJECT_LABELS,"rejected"),(NECESSARY_LABELS,"necessary-only"),(ACCEPT_LABELS,"accepted")):
                if result=="accepted" and time.monotonic()-notice.cookie_seen<ACCEPT_GRACE_SECONDS:break
                if not any(label in state["controls"] for label in labels):continue
                candidates=choose_button(page,labels,"cookie",state["controls"])
                if len(candidates)==1 and click_scoped(candidates[0]):notice.cookie=result
                break
            continue
        if state.get("promotion") and state["ready"] and not notice.promotion:
            candidates=choose_button(page,DISMISS_LABELS,"promotion",state["promotionControls"])
            if len(candidates)==1 and click_scoped(candidates[0]):notice.promotion=True
            continue
        if not known_blocker(state) and state["ready"] and state["fonts"] and state["hasBody"] and not state["loader"] and not state["pendingImages"]:
            break
    # Preserve the existing gate; do not click unknown notices, terms or login.
    wait_ready(page,VIEWPORT["pc"],URL,public_url,initial=True,notices=NoticeSession("manual"),timeout=15)
    return notice

def site(browser,p):
    public_network(URL)
    ctx=browser.new_context(**context_options(p,"pc"))
    allowed={}
    def route_handler(route):
        try:
            host=urlsplit(route.request.url).netloc
            if host not in allowed:allowed[host]=public_network(route.request.url)
            route.continue_()
        except Exception:route.abort()
    ctx.route("http://**/*",route_handler);ctx.route("https://**/*",route_handler)
    page=ctx.new_page();errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    cdp=ctx.new_cdp_session(page)
    response=page.goto(URL,wait_until="domcontentloaded",timeout=30000)
    assert response and response.ok
    # Allow the page to initialize on its original clock, drive compositor frames
    # without taking screenshots until the normal static readiness gate passes.
    for _ in range(15):
        cdp.send("HeadlessExperimental.beginFrame",{"interval":1000/60})
        page.wait_for_timeout(100)
    notice=prepare_site(page,cdp)
    assert public_url(page.url)==URL
    R["site"].update({"cookie":notice.cookie,"geometry":probe(page)["geometry"],
                       "input":"programmatic smoothstep scroll path; not native human input"})
    checkpoint("ready")
    faulthandler.dump_traceback_later(40,repeat=True)
    # Establish a real composited reference before freezing the virtual clock.
    checkpoint("reference-beginFrame")
    reference=cdp.send("HeadlessExperimental.beginFrame",{"interval":1000/60,"screenshot":{"format":"png"}})
    assert reference.get("screenshotData"),"reference missing"
    (OUT/"site-ready.png").write_bytes(base64.b64decode(reference["screenshotData"],validate=True))
    checkpoint("reference-captured")
    clock=Clock(page,cdp);w=None;rows=[];wall=[]
    checkpoint("clock-paused")
    try:
        w=Writer(OUT/"site.mp4")
        previous_y=0
        for n in range(4*FPS):
            if n:
                if n<3:checkpoint("advance",frame=n)
                clock.advance()
            t=n/FPS
            u=max(0,min(1,(t-.5)/1.5))
            y=round(720*u*u*(3-2*u))
            # Do not patch site clock, CSS or assets. This deliberately simulates a
            # known trajectory rather than claiming a real wheel/touch gesture.
            if y!=previous_y:
                if n<3 or previous_y==0:checkpoint("scroll",frame=n,y=y)
                page.evaluate("(y)=>window.scrollTo({top:y,behavior:'instant'})",y)
                previous_y=y
            if n<3 or n%FPS==0:checkpoint("draw",frame=n)
            started=time.monotonic()
            data=clock.draw()
            if n<3 or n%FPS==0:checkpoint("draw-complete",frame=n)
            wall.append((time.monotonic()-started)*1000)
            state=page.evaluate("() => ({y:scrollY,t:performance.now()})")
            if n==0:
                (OUT/"site-first.png").write_bytes(data)
            if n==4*FPS-1:
                (OUT/"site-last.png").write_bytes(data)
            rows.append({"frame":n,"virtual_ms":t*1000,"intended_y":y,"actual_y":state["y"],"page_ms":state["t"]})
            w.write(data)
            if n<3 or n%FPS==0:checkpoint("frame-written",frame=n)
        meta=w.close()
        R["site"].update({"rows":rows,"media":meta,"draw_wall_p95_ms":percentile(wall,.95),
             "end_url":public_url(page.url),"end_geometry":probe(page)["geometry"],"page_errors":errors,
             "max_scroll_error_px":max(abs(x["intended_y"]-x["actual_y"]) for x in rows),
             "max_clock_error_ms":max(abs((x["page_ms"]-rows[0]["page_ms"])-x["virtual_ms"]) for x in rows)})
        assert public_url(page.url)==URL and not known_blocker(probe(page))
        assert rows[0]["actual_y"]==0 and abs(rows[-1]["actual_y"]-720)<=2
        assert R["site"]["max_scroll_error_px"]<=2
        assert R["site"]["max_clock_error_ms"]<=2*1000/FPS
        info=inspect(OUT/"site.mp4")
        indices=sorted({round((len(rows)-1)*i/11) for i in range(12)})
        frames=sample_frames(OUT/"site.mp4",indices,info)
        sheet=Image.new("RGB",(1440,750),"#202020");draw=ImageDraw.Draw(sheet)
        for i,(n,data) in enumerate(frames.items()):
            x=i%4*360;y=i//4*250
            sheet.paste(Image.open(io.BytesIO(data)).convert("RGB").resize((360,225)),(x,y+25))
            draw.text((x+5,y+4),f"{n/FPS:.3f}s | virtual frame {n}",fill="white")
        sheet.save(OUT/"site-contact.jpg",quality=90)
        R["site"]["gate"]="numeric PASS; visual/real-time fidelity not established"
        checkpoint("complete")
    except Exception:
        R["site"].setdefault("rows",rows);R["site"]["gate"]="FAIL"
        save()
        if w:w.abort()
        raise
    finally:
        faulthandler.cancel_dump_traceback_later()
        try:clock.close()
        except Exception:pass
        ctx.close()

try:
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=True,args=FLAGS,timeout=30000)
        R["browser_version"]=browser.version
        fixture(browser,p);save()
        site(browser,p);save()
        browser.close()
except Exception as exc:
    R["error"]=str(exc)
    raise
finally:
    save()
    print(json.dumps({k:v for k,v in R.items() if k not in ("fixture","site")},ensure_ascii=False))
