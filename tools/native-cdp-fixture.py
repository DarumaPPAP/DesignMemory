"""Independent frame ID fixture: no external network, no site mutation."""
import base64, json, subprocess, sys, time, hashlib, statistics
from pathlib import Path
from playwright.sync_api import sync_playwright
from dynamic_analysis import inspect
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
fps=int(sys.argv[2]);dest=out/"recording.mp4";report={"target_fps":fps}
try:
    with sync_playwright() as p:
        b=p.chromium.launch(headless=False)
        page=b.new_page(viewport={"width":1440,"height":900},device_scale_factor=1)
        page.set_content("""<style>body{margin:0;background:black}</style><canvas width=1440 height=900></canvas><script>
        const c=document.querySelector('canvas'),g=c.getContext('2d');let n=0;window.ids=[];
        function tick(t){n++;g.fillStyle='#303030';g.fillRect(0,0,1440,900);
        for(let i=0;i<16;i++){g.fillStyle=(n>>i)&1?'white':'black';g.fillRect(i*36,0,36,36)}
        g.fillStyle='red';g.fillRect((n*8)%1300,80,80,780);ids.push([n,t]);requestAnimationFrame(tick)}
        requestAnimationFrame(tick)</script>""")
        cdp=page.context.new_cdp_session(page);report["browser"]=b.version
        page.wait_for_timeout(200)
        cdp.send("Page.startScreenRecording",{"audio":False,"frameRate":fps,"maxWidth":1440,"maxHeight":900})
        page.wait_for_timeout(2000)
        h=cdp.send("Page.stopScreenRecording")["stream"]
        try:
            with dest.open("wb") as f:
                while True:
                    v=cdp.send("IO.read",{"handle":h,"size":262144})
                    f.write(base64.b64decode(v["data"]) if v.get("base64Encoded") else v["data"].encode())
                    if f.tell()>20*1024*1024:raise ValueError("budget")
                    if v.get("eof"):break
        finally:cdp.send("IO.close",{"handle":h})
        report["raf"]=page.evaluate("ids")
        b.close()
    info=inspect(dest)
    raw=subprocess.check_output(["ffmpeg","-v","error","-threads","2","-i",str(dest),"-vf","crop=576:36:0:0,scale=16:1:flags=area","-pix_fmt","gray","-fps_mode","passthrough","-f","rawvideo","-"],timeout=60)
    assert len(raw)%16==0
    ids=[sum((v>128)<<j for j,v in enumerate(raw[i:i+16])) for i in range(0,len(raw),16)]
    assert len(ids)==len(info["times_ms"])
    ts=info["times_ms"]
    report.update({"frames":len(ids),"unique_ids":len(set(ids)),"nonincreasing_ids":sum(b<=a for a,b in zip(ids,ids[1:])),"effective_fps":(len(ids)-1)*1000/(ts[-1]-ts[0]),"unique_fps":(len(set(ids))-1)*1000/(ts[-1]-ts[0]),"ids":ids,"pts_ms":ts,"sha256":hashlib.sha256(dest.read_bytes()).hexdigest(),"bytes":dest.stat().st_size})
except Exception as exc:
    report["error"]=str(exc)
    raise
finally:
    (out/"fixture.json").write_text(json.dumps(report,indent=2))
    print(json.dumps({k:v for k,v in report.items() if k not in ("ids","raf","pts_ms")}),flush=True)
