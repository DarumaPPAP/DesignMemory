"""Controlled actionability and locator identity tests, no network."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from capture_quality import context_options
from web_graph_interaction import anchor_identity, resolve_anchor, run_interaction, InteractionFailure
from cdp_graph_real import close_observed_gakuen_promotion

URL="https://interaction-fixture.invalid/"
PATH="html > body > header > a:nth-of-type(1)"
HTML="""<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{margin:0}header,footer{padding:20px}a{display:inline-block;padding:12px}#cover{position:fixed;inset:0;z-index:100;background:#ccc}</style>
<header><a href="/next">Next</a></header><footer><a href="/next">Next</a></footer><div id="cover"></div>"""
DEST="<!doctype html><h1>Destination</h1>"

def run(device):
    checks={}
    evidence={}
    with sync_playwright() as p:
        b=p.chromium.launch()
        try:
            c=b.new_context(**context_options(p,device))
            try:
                c.route("**/*",lambda r:r.fulfill(status=200,content_type="text/html",
                    body=HTML if r.request.url==URL else DEST) if r.request.url in (URL,URL+"next") else r.abort())
                page=c.new_page()
                page.goto(URL)
                action={"target":"@path:"+URL+":"+PATH,"tag":"a","replay":{"url":URL,"selector":PATH,"tag":"a"},
                        "action":"activate","destination":URL+"next","identity":anchor_identity(page.locator("header a"))}
                policy={"fixture":False,"hosts":{"interaction-fixture.invalid"},"paths":{"","/next"}}
                # A permanent overlay must prevent input and be recorded.
                try:
                    run_interaction(page,action,device,policy)
                    checks["permanent_overlay_rejected"]=False
                except InteractionFailure as exc:
                    evidence["permanent"]=exc.report
                    checks["permanent_overlay_rejected"]=(not exc.report["input_sent"] and page.url==URL
                         and exc.report["stage"]=="actionability" and exc.report["failure"]=="pointer_intercepted")
                # Synthetic fixture only: simulate normal site timer removing overlay.
                page.evaluate("setTimeout(()=>document.querySelector('#cover').remove(),600)")
                moved={**action,"replay":{**action["replay"],"selector":"html > body > header > a:nth-of-type(2)"}}
                loc,method=resolve_anchor(page,moved)
                checks["scoped_fallback"]=method=="verified_scoped_href" and loc.count()==1
                result=run_interaction(page,moved,device,policy)
                evidence["transient"]=result
                checks["natural_overlay_completion"]=result["input_sent"] and page.url==URL+"next"
                page.goto(URL)
                # Same landmark and same name/href: ambiguous fallback must reject.
                page.evaluate("document.querySelector('header').append(document.querySelector('header a').cloneNode(true))")
                missing={**action,"replay":{**action["replay"],"selector":"header a:nth-of-type(3)"}}
                try:
                    resolve_anchor(page,missing)
                    checks["ambiguous_rejected"]=False
                except ValueError:
                    checks["ambiguous_rejected"]=True
                # Synthetic HTML only: known ordinary close vs unclassified modal.
                page.set_content("""<div class="modal__inner js-show">
                  <div id="modal_box"><a class="modal__img"><img
                   src="https://gakuen.idolmaster-official.jp/assets/img/top/modal/test.png"
                   alt="キャラクター プロデュース開始！"></a></div>
                  <a href="#" class="modal__close js-modal-close"
                   onclick="event.preventDefault();this.parentElement.classList.remove('js-show')">CLOSE</a></div>""")
                checks["known_promotion_close"]=close_observed_gakuen_promotion(page)
                page.set_content("""<div class="modal__inner js-show">
                  <div id="modal_box"><a class="modal__img"><img
                   src="https://gakuen.idolmaster-official.jp/assets/img/top/modal/test.png"
                   alt="年齢確認"></a></div>
                  <a href="#" class="modal__close js-modal-close">CLOSE</a></div>""")
                try:
                    close_observed_gakuen_promotion(page)
                    checks["unknown_modal_rejected"]=False
                except ValueError:
                    checks["unknown_modal_rejected"]=page.locator(".modal__inner.js-show").is_visible()
            finally:c.close()
        finally:b.close()
    return {"device":device,"checks":checks,"status":"PASS" if all(checks.values()) else "FAIL","evidence":evidence}

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--device",choices=("pc","mobile"),required=True);p.add_argument("--output",type=Path,required=True)
    a=p.parse_args();result=run(a.device);a.output.mkdir(parents=True,exist_ok=False)
    (a.output/"interaction.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
    print(json.dumps({"device":a.device,"checks":result["checks"],"status":result["status"]}))
    raise SystemExit(0 if result["status"]=="PASS" else 1)
