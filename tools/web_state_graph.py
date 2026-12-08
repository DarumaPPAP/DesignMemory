"""Bounded state-flow graph PoC. No registration, recording or production plan.

CDP DOMSnapshot provides state and candidate evidence. Playwright executes
explicitly permitted actions. Each edge is tested from a freshly replayed path.
"""
import hashlib
import json
import re
import time
from collections import Counter, deque
from urllib.parse import urlsplit, urljoin, urlunsplit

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


def semantic_signature(state, url, policy):
    """Scoped replay identity; never general design equivalence."""
    ids=Counter(row["id"] for row in state["rows"] if row["id"])
    normalized=[]
    rows=[]
    for row in state["rows"]:
        href=row["href"]
        if (row["tag"]=="a" and row["id"] in policy.get("volatile_href_ids",())
                and ids[row["id"]]==1 and href):
            try:
                p=urlsplit(urljoin(url,href))
                # A specifically authorized, out-of-scope external HTTPS anchor only.
                # Keep scheme, host, port and path; no blanket external URL exclusion.
                if (p.scheme=="https" and p.hostname not in policy.get("hosts",())
                        and p.hostname and p.username is None and p.password is None
                        and p.port in (None,443) and (p.query or p.fragment)):
                    canonical=urlunsplit((p.scheme,p.netloc,p.path,"",""))
                    normalized.append({"id":row["id"],"href_hash":digest(href),
                                       "canonical_hash":digest(canonical)})
                    href=canonical
            except ValueError:
                pass
        # Gakuen's observed rotating footer character card is not in this smoke scope.
        # Preserve the original href in the evidence hash; canonicalize ONLY its
        # known character detail family, never an allowed navigation destination.
        if (policy.get("gakuen_rotating_footer") and row["tag"]=="a"
                and row["id"]=="footer_link" and ids[row["id"]]==1 and href):
            try:
                p=urlsplit(urljoin(url,href))
                if (p.scheme=="https" and p.netloc=="gakuen.idolmaster-official.jp"
                        and not p.query and not p.fragment
                        and re.fullmatch(r"/idol/[a-z0-9_-]+/?",p.path)
                        and not safe_url(p.geturl(),policy["hosts"],policy["paths"])):
                    canonical="https://gakuen.idolmaster-official.jp/idol/<character>/"
                    normalized.append({"id":row["id"],"rule":"out_of_scope_rotating_character",
                                       "href_hash":digest(href),"canonical_hash":digest(canonical)})
                    href=canonical
            except ValueError:
                pass
        rows.append([row["tag"],row["id"],row["role"],href,row["aria"],row["disabled"],
                     row.get("pointer"),row.get("type")])
    return digest([url,rows]),normalized


def state_identity(state,url,policy):
    state["evidence_key"]=state["key"]
    state["normalizations"]=[]
    if policy.get("semantic_replay"):
        state["key"],state["normalizations"]=semantic_signature(state,url,policy)
    return state


def stable(inspector,policy=None):
    policy=policy or {}
    first=state_identity(snapshot(inspector),inspector.page.url,policy)
    inspector.page.wait_for_timeout(180)
    second=state_identity(snapshot(inspector),inspector.page.url,policy)
    second["previous_evidence_key"]=first["evidence_key"]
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
            if dest in seen and not policy.get("interaction_gate"):
                duplicate+=1
                continue
            seen.add(dest)
        else:
            href=None
        replay=generated_locator(inspector,row["backend"])
        if not replay:
            omitted+=1
            continue
        candidate={"target":"@path:"+replay["url"]+":"+replay["selector"],
                   "tag":row["tag"],"replay":replay,"action":"activate",
                   "id":row["id"] if policy["fixture"] else "","destination":href}
        if not policy["fixture"] and policy.get("interaction_gate"):
            from web_graph_interaction import anchor_identity
            try:
                candidate["identity"]=anchor_identity(locator(inspector.page,candidate))
            except Exception:
                omitted+=1
                continue
        result.append(candidate)
        if len(result)>=MAX_CANDIDATES:
            omitted+=sum(1 for x in state["rows"] if x["semantic"])
            break
    if policy.get("interaction_gate") and not policy["fixture"]:
        # One path per destination first; alternatives retain distinct edge identity.
        first,extra,covered=[],[],set()
        for item in result:
            key=item["destination"].rstrip("/")
            (extra if key in covered else first).append(item)
            covered.add(key)
        result=first+extra
    return result,{"locator_or_budget_omissions_upper_bound":omitted,
                   "policy_filtered":filtered,"duplicate_destination_paths":duplicate}


def apply(page, action, device, policy):
    if policy.get("interaction_gate"):
        from web_graph_interaction import run_interaction
        return run_interaction(page,action,device,policy)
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
           "state_identity":"scoped semantic signature + separate evidence hash" if policy.get("semantic_replay") else
                            "URL plus ordered visible semantic/id/region attributes; no pixels or arbitrary JS state",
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
            current=stable(inspector,policy)
            for action,expected in path:
                apply(page,action,device,policy)
                ready(page)
                current=stable(inspector,policy)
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
        node={"id":node_id,"key":current["key"],"evidence_key":current["evidence_key"],
              "normalizations":current["normalizations"],"url":page.url,"depth":len(path),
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
                edge["stage"]="state_verification"
                edge["source_evidence_equal"]=before["evidence_key"]==node["evidence_key"]
                edge["source_semantic_equal"]=before["key"]==node["key"]
                edge["source_normalizations"]=before["normalizations"]
                if before["key"]!=node["key"]:
                    raise ValueError("source replay mismatch")
                event_start=len(inspector.events)
                edge["stage"]="interaction"
                edge["interaction"]=apply(page,action,device,policy)
                edge["stage"]="transition_verification"
                ready(page)
                after=stable(inspector,policy)
                edge["destination_evidence_key"]=after["evidence_key"]
                edge["destination_normalizations"]=after["normalizations"]
                if not policy["fixture"] and policy.get("interaction_gate") and page.url.rstrip("/")!=action["destination"].rstrip("/"):
                    raise ValueError("expected destination not reached")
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
                if hasattr(exc,"report"):
                    edge["interaction"]=exc.report
                    edge["stage"]=exc.report["stage"]
                edge["reason"]=type(exc).__name__+": "+str(exc).split("\n",1)[0][:180]
            finally:
                if context is not None:
                    context.close()
            graph["edges"].append(edge)
    graph["elapsed_seconds"]=round(time.monotonic()-started,3)
    return graph
