"""Diagnostic PoC: compare strict state signatures and probe live navigation.

Do not relax graph identity or claim replay success from a newly discovered path.
Only current-document public allowlisted anchors, within the existing network gate.
"""
import json
import time
import re
from collections import Counter
from urllib.parse import urljoin, urlsplit

from capture_quality import context_options
from web_state_graph import stable, snapshot, safe_url, digest
from web_explore import attach, generated_locator, locator


def row_key(row):
    return [row["tag"],row["id"],row["role"],row["href"],row["aria"],row["disabled"]]


def row_token(row):
    return json.dumps(row_key(row),ensure_ascii=False,separators=(",",":"))


def safe_row(token,policy):
    tag,ident,role,href,aria,disabled=json.loads(token)
    # Store only diagnostic identifiers of public UI, not raw href/query, text or attribute dumps.
    # IDs with token-like values or long opaque strings are represented by hash only.
    good_id=bool(re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_-]{0,47}",ident or "")) and not re.search(r"[a-f0-9]{12,}",ident,re.I)
    u=urljoin(policy["url"],href) if href else ""
    return {"tag":tag,"id":ident if good_id else None,"id_hash":digest(ident)[:16] if ident else None,
            "role":role if re.fullmatch(r"[a-z-]{0,32}",role or "") else None,
            "href":u if u and safe_url(u,policy["hosts"],policy["paths"]) else None,
            "href_hash":digest(href)[:16] if href else None,
            "aria":[x if x in ("","true","false","page","step","location","date","time","mixed") else "<other>" for x in aria],
            "disabled":disabled,"row_hash":digest(token)[:16]}


def compare_states(reference,current,policy):
    a,b=[Counter(row_token(row) for row in s["rows"]) for s in (reference,current)]
    added,removed=b-a,a-b
    return {"strict_equal":reference["key"]==current["key"],
            "multiset_equal":a==b,"reference_layout":reference["layout_count"],"current_layout":current["layout_count"],
            "added_count":sum(added.values()),"removed_count":sum(removed.values()),
            "added":[{**safe_row(k,policy),"count":v} for k,v in added.most_common(12)],
            "removed":[{**safe_row(k,policy),"count":v} for k,v in removed.most_common(12)],
            "diff_rows_omitted":max(0,len(added)-12)+max(0,len(removed)-12)}


def live_candidates(page,inspector,state,policy):
    groups={}
    for row in state["rows"]:
        if row["tag"]!="a" or row["disabled"] or row["pointer"]=="none" or not row["href"]:
            continue
        dest=urljoin(page.url,row["href"])
        if not safe_url(dest,policy["hosts"],policy["paths"]) or dest.rstrip("/")==page.url.rstrip("/"):
            continue
        replay=generated_locator(inspector,row["backend"])
        if not replay:
            continue
        groups.setdefault(dest.rstrip("/"),[]).append({"target":"@path:"+replay["url"]+":"+replay["selector"],
            "tag":"a","replay":replay,"action":"activate","destination":dest})
    return groups


def describe(loc,page):
    return loc.evaluate("""el => {
      const r=el.getBoundingClientRect(), s=getComputedStyle(el);
      const x=r.left+r.width/2,y=r.top+r.height/2;
      const inView=x>=0 && y>=0 && x<innerWidth && y<innerHeight;
      const hit=inView?document.elementFromPoint(x,y):null;
      const h=hit?{tag:hit.localName,id:hit.id.slice(0,80)}:null;
      return {rect:[r.x,r.y,r.width,r.height].map(n=>Math.round(n)),
              pointerEvents:s.pointerEvents,visibility:s.visibility,opacity:s.opacity,
              inView,hitWithin:!!hit&&(el===hit||el.contains(hit)),hit:h,
              href:el.getAttribute('href'),target:el.getAttribute('target'),
              download:el.hasAttribute('download')};
    }""")


def classify_error(exc):
    message=str(exc).lower()
    if "intercepts pointer events" in message: return "pointer_intercepted"
    if "not visible" in message: return "not_visible"
    if "not stable" in message: return "not_stable"
    if "outside of the viewport" in message: return "outside_viewport"
    if "timeout" in message: return "timeout"
    if "locator not unique" in message: return "locator_not_unique"
    return type(exc).__name__


def probe_anchor(page, candidate, device, policy, *, perform):
    result={"path":candidate["replay"]["selector"],"destination":candidate["destination"],"status":"unverified"}
    try:
        loc=locator(page,candidate)
        description=describe(loc,page)
        actual=urljoin(page.url,description.pop("href") or "")
        if actual!=candidate["destination"] or not safe_url(actual,policy["hosts"],policy["paths"]):
            raise ValueError("destination mismatch")
        if description["target"] not in (None,"","_self") or description["download"]:
            raise ValueError("popup/download excluded")
        result["before"]=description
        # Exact href fallback is evaluated for identity only. Never choose first ambiguous match.
        href=loc.get_attribute("href")
        matches=page.locator("a[href="+json.dumps(href)+"]")
        count=matches.count()
        result["exact_href_count"]=count
        if count==1:
            result["exact_href_identity"]=matches.evaluate("""el=>{let p=[],n=el;while(n&&n.nodeType===1){
                let i=1,s=n.previousElementSibling;while(s){if(s.localName===n.localName)i++;s=s.previousElementSibling;}
                p.unshift(CSS.escape(n.localName)+':nth-of-type('+i+')');n=n.parentElement;}return p.join(' > ');}""")==candidate["replay"]["selector"]
        # Trial checks actionability but may scroll and move the pointer.
        loc.tap(timeout=2500,trial=True) if device=="mobile" else loc.click(timeout=2500,trial=True)
        result["trial"]="actionable"
        if not perform:
            result["status"]="trial_only"
            return result
        # Revalidate destination after actionability checks before actual input.
        if urljoin(page.url,loc.get_attribute("href") or "")!=actual:
            raise ValueError("href changed after trial")
        loc.tap(timeout=3500) if device=="mobile" else loc.click(timeout=3500)
        page.wait_for_timeout(350)
        result["status"]="input_sent"
    except Exception as exc:
        result["failure"]=classify_error(exc)
        result["reason"]=str(exc).split("\n",1)[0][:180]
    return result


def run_diagnostic(browser,playwright,device,url,policy,configure,ready):
    started=time.monotonic()
    policy={**policy,"url":url}
    report={"device":device,"root":url,"baseline":None,"comparisons":[],"destinations":[],
            "limitations":["strict state identity unchanged; live discovery is not a replay pass",
                           "main document, public allowlisted links only; trial can scroll/move pointer",
                           "maximum four destinations and two candidate paths per destination",
                           "no arbitrary menu clicks, no media, no design analysis"]}
    def open_root():
        ctx=browser.new_context(**context_options(playwright,device),accept_downloads=False)
        try:
            configure(ctx)
            page=ctx.new_page()
            page.set_default_timeout(3500)
            inspector,_=attach(ctx,page)
            response=page.goto(url,wait_until="domcontentloaded",timeout=15000)
            if response is None or not response.ok: raise ValueError("root navigation unsuccessful")
            ready(page)
            state=stable(inspector)
            return ctx,page,inspector,state
        except Exception:
            ctx.close()
            raise
    try:
        ctx,page,inspector,reference=open_root()
        try:
            groups=live_candidates(page,inspector,reference,policy)
            report["baseline"]={"key":reference["key"],"layout_count":reference["layout_count"],
                "destinations":{k:len(v) for k,v in groups.items()}}
            page.wait_for_timeout(700)
            report["comparisons"].append({"condition":"same_context_700ms",**compare_states(reference,stable(inspector),policy)})
        finally:
            ctx.close()
    except Exception as exc:
        report["initial_error"]=type(exc).__name__+": "+str(exc).split("\n",1)[0][:180]
        return report
    for dest in list(groups)[:4]:
        if time.monotonic()-started>105: break
        item={"destination":dest,"attempts":[]}
        report["destinations"].append(item)
        ctx=None
        try:
            ctx,page,inspector,current=open_root()
            comparison=compare_states(reference,current,policy)
            report["comparisons"].append({"condition":"fresh_context","destination":dest,**comparison})
            item["strict_replay_match"]=comparison["strict_equal"]
            # Read baseline locator on the freshly opened root, no input if it fails.
            try:
                old=locator(page,groups[dest][0])
                item["original_locator"]={"status":"resolved","same_destination":urljoin(page.url,old.get_attribute("href") or "").rstrip("/")==dest,
                                          "visible":old.is_visible()}
            except Exception as exc:
                item["original_locator"]={"status":"unverified","reason":classify_error(exc)}
            live=live_candidates(page,inspector,current,policy).get(dest,[])
            item["live_paths"]=len(live)
            for candidate in live[:2]:
                attempt=probe_anchor(page,candidate,device,policy,perform=True)
                item["attempts"].append(attempt)
                if attempt["status"]!="input_sent":
                    if page.url!=url: break
                    continue
                try:
                    ready(page)
                    after=stable(inspector)
                    if page.url.rstrip("/")!=dest or not safe_url(page.url,policy["hosts"],policy["paths"]):
                        raise ValueError("destination not reached")
                    if inspector.errors or inspector.dropped_events:
                        raise ValueError("incomplete CDP evidence")
                    attempt["status"]="observed_navigation"
                    attempt["destination_key"]=after["key"]
                    attempt["final_url"]=page.url
                except Exception as exc:
                    attempt["status"]="unverified_after_input"
                    attempt["reason"]=type(exc).__name__+": "+str(exc).split("\n",1)[0][:180]
                    attempt["final_url"]=page.url if safe_url(page.url,policy["hosts"],policy["paths"]) else None
                break
        except Exception as exc:
            item["error"]=type(exc).__name__+": "+str(exc).split("\n",1)[0][:180]
        finally:
            if ctx: ctx.close()
    report["elapsed_seconds"]=round(time.monotonic()-started,3)
    return report
