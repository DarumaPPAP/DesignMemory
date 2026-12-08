"""Bounded state-flow graph PoC. No registration, recording or production plan.

CDP DOMSnapshot provides state and candidate evidence. Playwright executes
explicitly permitted actions. Each edge is tested from a freshly replayed path.
"""
import hashlib
import json
import time
from collections import deque
from urllib.parse import urlsplit

from web_explore import attach, generated_locator, locator
from capture_quality import context_options

MAX_DEPTH = 3
MAX_STATES = 16
MAX_EDGES = 36
MAX_LAYOUT = 6000
MAX_CANDIDATES = 24


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                    separators=(",", ":")).encode()).hexdigest()


def snapshot(inspector):
    raw = inspector.call("DOMSnapshot.captureSnapshot",
                         {"computedStyles":["display","visibility","pointer-events"]})
    if raw is None:
        raise ValueError("snapshot unavailable")
    strings=raw["strings"]
    def st(i):
        return strings[i] if 0<=i<len(strings) else ""
    records=[]
    total=0
    # Main document only in this graph experiment. Frame exploration is separate.
    doc=raw["documents"][0]
    n,l=doc["nodes"],doc["layout"]
    for i,idx in enumerate(l["nodeIndex"]):
        bounds=l["bounds"][i]
        if bounds[2]<=0 or bounds[3]<=0:
            continue
        total+=1
        if total>MAX_LAYOUT:
            continue
        if n["nodeType"][idx]!=1:
            continue
        tag=st(n["nodeName"][idx]).lower()
        vals=n["attributes"][idx]
        attrs={st(k):st(v) for k,v in zip(vals[::2],vals[1::2])}
        styles=[st(v) for v in l["styles"][i]]
        if len(styles)<3 or styles[0]=="none" or styles[1] in ("hidden","collapse"):
            continue
        role=attrs.get("role","")
        semantic=tag in ("a","button","summary","input","select") or role in ("button","link","tab","menuitem")
        if not (semantic or attrs.get("id") or role or tag in ("main","nav","section","dialog","h1","h2")):
            continue
        records.append({"tag":tag,"id":attrs.get("id",""),"role":role,
                        "backend":n["backendNodeId"][idx],
                        "href":attrs.get("href",""),"type":attrs.get("type",""),
                        "aria":[attrs.get(k,"") for k in ("aria-expanded","aria-selected","aria-pressed","aria-hidden","aria-current")],
                        "disabled":"disabled" in attrs or attrs.get("aria-disabled")=="true",
                        "bounds":bounds,"semantic":semantic,"pointer":styles[2]})
    # No volatile backend IDs, pixel geometry or continuous CSS animations in identity.
    # Attribute values stay in memory; persisted signature is a hash.
    key=[[a["tag"],a["id"],a["role"],a["href"],a["aria"],a["disabled"]] for a in records]
    return {"key":digest([inspector.page.url,key]),"rows":records,"layout_count":total,
            "truncated":total>MAX_LAYOUT,"document_count":len(raw["documents"])}


def stable(inspector):
    first=snapshot(inspector)
    inspector.page.wait_for_timeout(180)
    second=snapshot(inspector)
    if first["key"]!=second["key"] or first["truncated"] or second["truncated"]:
        raise ValueError("unstable or truncated state")
    return second


def safe_url(url, hosts, paths):
    p=urlsplit(url)
    return (p.scheme=="https" and p.hostname in hosts and p.netloc==p.hostname
            and not p.username and not p.password and not p.query
            and p.path.rstrip("/") in paths and not p.fragment)


def candidates(inspector, state, policy):
    result=[]
    omitted=0
    filtered=0
    duplicate=0
    seen=set()
    for row in state["rows"]:
        if not row["semantic"] or row["disabled"] or row["pointer"]=="none":
            continue
        # Fixture: safe synthetic buttons. Real: only visible allowlisted public anchors.
        if not policy["fixture"]:
            from urllib.parse import urljoin
            href=urljoin(inspector.page.url,row["href"]) if row["href"] else ""
            if row["tag"]!="a" or not safe_url(href,policy["hosts"],policy["paths"]):
                filtered+=1
                continue
            if href.rstrip("/")==inspector.page.url.rstrip("/"):
                continue
            # Same public destination may have repeated navigation widgets. Explicitly count
            # this as an omission of alternative interaction paths, not equivalence of design.
            dest=href.rstrip("/")
            if dest in seen:
                duplicate+=1
                continue
            seen.add(dest)
        else:
            href=None
        replay=generated_locator(inspector,row["backend"])
        if not replay:
            omitted+=1
            continue
        result.append({"target":"@path:"+replay["url"]+":"+replay["selector"],
                       "tag":row["tag"],"replay":replay,"action":"activate",
                       "id":row["id"] if policy["fixture"] else "",
                       "destination":href})
        if len(result)>=MAX_CANDIDATES:
            omitted+=sum(1 for x in state["rows"] if x["semantic"])
            break
    return result,{"locator_or_budget_omissions_upper_bound":omitted,
                   "policy_filtered":filtered,"duplicate_destination_paths":duplicate}


def apply(page, action, device, policy):
    loc=locator(page,action)
    if not policy["fixture"]:
        from urllib.parse import urljoin
        actual=urljoin(page.url,loc.get_attribute("href") or "")
        if actual!=action["destination"] or not safe_url(actual,policy["hosts"],policy["paths"]):
            raise ValueError("navigation target changed or not permitted")
        if loc.get_attribute("target") not in (None,"","_self") or loc.get_attribute("download") is not None:
            raise ValueError("popup/download excluded")
    loc.tap(timeout=3500) if device=="mobile" else loc.click(timeout=3500)
    page.wait_for_timeout(350)
    if not policy["fixture"] and not safe_url(page.url,policy["hosts"],policy["paths"]):
        raise ValueError("out of allowed navigation scope")


def run_graph(browser, playwright, device, url, policy, configure, ready, *,
              max_depth=MAX_DEPTH,max_states=MAX_STATES,max_edges=MAX_EDGES,
              max_seconds=120):
    started=time.monotonic()
    graph={"device":device,"root":None,"nodes":[],"edges":[],"unexpanded":[],
           "coverage":"bounded","limits":{"depth":max_depth,"states":max_states,"edges":max_edges,"seconds":max_seconds},
           "state_identity":"URL plus ordered visible semantic/id/region attributes; no pixels or arbitrary JS state",
           "frame_scope":"main document only","initial_error":None}
    keys={}
    queue=deque()

    def open_path(path):
        context=browser.new_context(**context_options(playwright,device),accept_downloads=False)
        try:
            configure(context)
            page=context.new_page()
            page.set_default_timeout(3500)
            inspector,_=attach(context,page)
            response=page.goto(url,wait_until="domcontentloaded",timeout=15000)
            if response is None or not response.ok:
                raise ValueError("root navigation unsuccessful")
            ready(page)
            current=stable(inspector)
            for action,expected in path:
                apply(page,action,device,policy)
                ready(page)
                current=stable(inspector)
                if current["key"]!=expected:
                    raise ValueError("replay state mismatch")
            return context,page,inspector,current
        except Exception:
            context.close()
            raise

    def add_node(page,inspector,current,path):
        node_id="s"+str(len(graph["nodes"]))
        actions,stats=candidates(inspector,current,policy)
        # Store no raw DOM, content text, cookies or network payloads.
        node={"id":node_id,"key":current["key"],"url":page.url,"depth":len(path),
              "layout_count":current["layout_count"],"document_count":current["document_count"],
              "candidate_count":len(actions),"candidate_stats":stats,
              "path":[{"action":a,"expected_key":k} for a,k in path],
              "candidate_ids":[a["id"] for a in actions] if policy["fixture"] else None}
        keys[current["key"]]=node_id
        graph["nodes"].append(node)
        queue.append((node,path,actions))
        return node_id

    try:
        context,page,inspector,current=open_path([])
        try:
            graph["root"]=add_node(page,inspector,current,[])
            graph["initial_events"]=dict(inspector.event_counts)
        finally:
            context.close()
    except Exception as exc:
        graph["initial_error"]=type(exc).__name__+": "+str(exc)[:180]
        graph["elapsed_seconds"]=round(time.monotonic()-started,3)
        return graph

    while queue:
        node,path,actions=queue.popleft()
        for i,action in enumerate(actions):
            if (len(path)>=max_depth or len(graph["edges"])>=max_edges
                    or time.monotonic()-started>=max_seconds):
                graph["unexpanded"].append({"node":node["id"],"remaining":len(actions)-i,
                                           "reason":"depth/edge/time budget"})
                break
            edge={"from":node["id"],"action":action,"to":None,"status":"unverified"}
            context=None
            try:
                context,page,inspector,before=open_path(path)
                if before["key"]!=node["key"]:
                    raise ValueError("source replay mismatch")
                event_start=len(inspector.events)
                apply(page,action,device,policy)
                ready(page)
                after=stable(inspector)
                edge["animation_events"]=sum(e["event"]=="Animation.animationStarted" for e in inspector.events[event_start:])
                edge["protocol_errors"]=inspector.errors
                edge["dropped_events"]=inspector.dropped_events
                if inspector.errors or inspector.dropped_events:
                    raise ValueError("incomplete CDP evidence")
                if after["key"] in keys:
                    edge["to"]=keys[after["key"]]
                    edge["status"]="same_state" if edge["to"]==node["id"] else "existing_state"
                elif len(graph["nodes"])<max_states:
                    edge["to"]=add_node(page,inspector,after,path+[(action,after["key"])])
                    edge["status"]="new_state"
                else:
                    edge["status"]="state_budget"
                    edge["observed_key"]=after["key"]
            except Exception as exc:
                edge["reason"]=type(exc).__name__+": "+str(exc)[:180]
            finally:
                if context is not None:
                    context.close()
            graph["edges"].append(edge)
    graph["elapsed_seconds"]=round(time.monotonic()-started,3)
    return graph
