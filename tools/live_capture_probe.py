"""Experimental capture, not a registration or a semantic review.
Run only in an isolated browser profile. Artifacts stay outside library/.
CDP frame epoch clock and DOM event epoch clock are approximate; no calibrated
presentation latency or audio sync claim. A failed selector is not bypassed.
"""
import argparse
import base64
import hashlib
import json
import subprocess
import tempfile
import time
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

ORIGIN = "https://gakuen.idolmaster-official.jp"
SIZE = {"width": 960, "height": 540}
MAX_FRAMES = 600
MAX_BYTES = 20 * 1024 * 1024
INIT = """() => {
  document.addEventListener('click', e => {
    const t = e.target.closest('a,button,[role=button]') || e.target;
    window.dmClick({epoch_ms:performance.timeOrigin+performance.now(),
      url:location.href, tag:t.tagName, text:(t.innerText||'').trim().slice(0,100),
      x:e.clientX,y:e.clientY}).catch(()=>{});
  },true);
}"""
def probe(path):
    return json.loads(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)]))
def visible_one(locator):
    visible = [locator.nth(i) for i in range(min(locator.count(), 100)) if locator.nth(i).is_visible()]
    if len(visible) != 1:
        raise RuntimeError(f"Expected one visible target, got {len(visible)}")
    return visible[0]
def target(page, label):
    if label == "temari":
        return visible_one(page.locator('a[href="/idol/temari/"],a[href="https://gakuen.idolmaster-official.jp/idol/temari/"]'))
    return visible_one(page.get_by_text(label, exact=True))
def capture(browser, out, name, route, labels, size, expected_end=None):
    directory = out / name
    directory.mkdir()
    context = browser.new_context(viewport=size, device_scale_factor=1)
    events, frames, steps = [], [], []
    context.expose_binding("dmClick", lambda source, event: events.append(event))
    context.add_init_script("(" + INIT + ")()")
    page = context.new_page()
    result = {"scenario":name,"start_url":ORIGIN+route,"viewport":size,
              "review":"pending; not approved for registration","audio":"not captured",
              "clock":"CDP epoch and DOM performance epoch; approximate; no calibrated latency"}
    cdp = None
    err = None
    try:
        page.goto(ORIGIN+route, wait_until="domcontentloaded", timeout=20000)
        if urlparse(page.url).netloc != urlparse(ORIGIN).netloc:
            raise RuntimeError("Unexpected origin")
        page.wait_for_timeout(1800)
        # Do not accept arbitrary cookies or remove overlay DOM. A blocked click fails.
        first = target(page, labels[0])
        first.scroll_into_view_if_needed(timeout=5000)
        page.wait_for_timeout(500)
        page.screenshot(path=str(directory/"before.png"))
        cdp = context.new_cdp_session(page)
        def on_frame(e):
            cdp.send("Page.screencastFrameAck", {"sessionId":e["sessionId"]})
            stamp = e["metadata"].get("timestamp")
            if stamp is not None and len(frames) < MAX_FRAMES:
                frames.append((stamp * 1000, base64.b64decode(e["data"])))
        cdp.on("Page.screencastFrame", on_frame)
        cdp.send("Page.startScreencast", {"format":"png","everyNthFrame":1,
                 "maxWidth":size["width"],"maxHeight":size["height"]})
        page.wait_for_timeout(600)
        if not frames:
            raise RuntimeError("No initial frame")
        for label in labels:
            loc = target(page, label)
            before_url = page.url
            start = time.time()*1000
            loc.click(timeout=4000)
            page.wait_for_timeout(1600)
            if urlparse(page.url).netloc != urlparse(ORIGIN).netloc:
                raise RuntimeError("Unexpected navigation origin")
            steps.append({"target":label,"request_epoch_ms":start,"end_epoch_ms":time.time()*1000,
                          "before_url":before_url,"after_url":page.url})
        if expected_end is not None and urlparse(page.url).path != expected_end:
            raise RuntimeError("Expected destination not reached")
        page.screenshot(path=str(directory/"after.png"))
        result["status"] = "captured-pending-visual-review"
    except Exception as exc:
        err = str(exc)[:1500]
        result["status"] = "blocked"
        result["reason"] = err
    finally:
        end = time.time()*1000
        result["end_url"] = page.url
        if cdp is not None:
            try:
                cdp.send("Page.stopScreencast")
            except Exception:
                pass
        context.close()
    frames.sort(key=lambda x:x[0])
    # Remove duplicate/non-increasing timestamps; record the retained source times.
    frames = [(s,d) for i,(s,d) in enumerate(frames) if i == 0 or s > frames[i-1][0]]
    if len(frames)>=2:
        origin = frames[0][0]
        finish = min(end, origin+29000)
        frames = [(s,d) for s,d in frames if s < finish]
        if len(frames) >= 2:
            with tempfile.TemporaryDirectory() as tmp:
                work = Path(tmp)
                concat = []
                for i,(s,data) in enumerate(frames):
                    path = work / f"{i:04}.png"
                    path.write_bytes(data)
                    nxt = frames[i+1][0] if i+1<len(frames) else finish
                    concat.extend([f"file '{path}'",f"duration {max(0.001,(nxt-s)/1000):.6f}"])
                concat.append(f"file '{path}'")
                (work/"concat.txt").write_text("\n".join(concat)+"\n")
                video = directory/"recording.mp4"
                subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",
                    str(work/"concat.txt"),"-vf","fps=30,format=yuv420p","-c:v","libx264",
                    "-crf","24","-preset","fast",str(video)],check=True,timeout=60)
                result["source_frame_ms"] = [round(s-origin,3) for s,d in frames]
                result["events"] = [{**e,"recording_ms":round(e["epoch_ms"]-origin,3)}
                                    for e in events if origin<=e["epoch_ms"]<=finish]
                result["steps"] = steps
                result["media"] = probe(video)
                result["sha256"] = hashlib.sha256(video.read_bytes()).hexdigest()
                result["bytes"] = video.stat().st_size
                if result["bytes"] > MAX_BYTES:
                    video.unlink()
                    result["status"]="blocked"
                    result["reason"]="Recording exceeds limit"
                if len(result["events"]) < len(labels) or len(frames) >= MAX_FRAMES:
                    result["status"]="blocked"
                    result["reason"]="Missing click evidence or frame budget reached"
    else:
        result["status"]="blocked"
        result["reason"]=err or "Insufficient frames"
    (directory/"report.json").write_text(json.dumps(result,ensure_ascii=False,indent=2))
    print(json.dumps({"scenario":name,"status":result["status"],"reason":result.get("reason"),
                      "frames":len(frames),"events":len(result.get("events",[]))},ensure_ascii=False))
    return {"scenario":name,"status":result["status"],"reason":result.get("reason")}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,required=True)
    out=parser.parse_args().output.resolve()
    out.mkdir(parents=True,exist_ok=False)
    scenarios=[
        ("idol-switch","/idol/",["temari"],SIZE,"/idol/temari/"),
        ("road-accordion","/road-to-a-plus/",["SPレッスンは最優先で受けよう！"]*2,SIZE,None),
        ("menu-transition","/system/",["MENU","学園名簿"],{"width":390,"height":844},"/idol/"),
    ]
    with sync_playwright() as p:
        browser=p.chromium.launch()
        results=[]
        for name,route,labels,size,destination in scenarios:
            try:
                results.append(capture(browser,out,name,route,labels,size,destination))
            except Exception as exc:
                results.append({"scenario":name,"status":"blocked","reason":str(exc)[:1500]})
        browser.close()
    (out/"summary.json").write_text(json.dumps(results,ensure_ascii=False,indent=2))
    if any(r["status"]!="captured-pending-visual-review" for r in results):
        raise SystemExit(1)
if __name__=="__main__":
    main()
