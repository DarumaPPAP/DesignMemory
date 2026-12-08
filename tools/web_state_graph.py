"""State-flow graph PoC. No registration, recording or production plan.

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
    discovered=[]
    total=0
    # Main document only in this graph experiment. Frame exploration is separate.
    doc=raw["documents"][0]
    n,l=doc["nodes"],doc["layout"]
    clickable=set(n.get("isClickable",{}).get("index",[]))
    for i,idx in enumerate(l["nodeIndex"]):
        bounds=l["bounds"][i]
        if bounds[2]<=0 or bounds[3]<=0:
            continue
        total+=1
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
        signals=[]
        if semantic:
            signals.append("semantic")
        if idx in clickable:
            signals.append("cdp_is_clickable")
        if any(k in attrs for k in ("aria-haspopup","aria-controls","aria-expanded","aria-selected")):
            signals.append("aria_relationship")
        if tag in ("canvas","iframe"):
            signals.append("surface")
        if signals:
            discovered.append({"tag":tag,"role_hash":digest(role),"id_hash":digest(attrs.get("id","")),
                               "backend":n["backendNodeId"][idx],"bounds":bounds,"signals":signals,
                               "disabled":"disabled" in attrs or attrs.get("aria-disabled")=="true",
                               "pointer_events":styles[2]})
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
    return {"key":digest([inspector.page.url,key]),"rows":records,"discovered":discovered,"layout_count":total,
            "truncated":False,"document_count":len(raw["documents"])}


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


class StateUnstable(ValueError):
    def __init__(self, samples):
        super().__init__("unstable or truncated state")
        self.samples=samples


def stable(inspector,policy=None,*,timeout=8):
    """Require two consecutive matching observations; allow normal settling."""
    policy=policy or {}
    deadline=time.monotonic()+timeout
    samples=[]
    previous=None
    while True:
        url=inspector.page.url
        current=state_identity(snapshot(inspector),url,policy)
        if policy.get("safe_ui"):
            from web_graph_ui import observe
            ui,omissions=observe(inspector.page)
            current["ui_observations"]=ui
            current["ui_omissions"]=omissions
            # Animation progress and scroll offsets are evidence, separate from
            # the persistent selection/disclosure state used to verify replay.
            selected=[[r["frame"],r["identity"],r["state"][2:] if r["kind"]=="carousel_navigation" else r["state"]]
                      for r in ui if r["status"]=="classified" and r["kind"]!="tooltip"]
            current["key"]=digest([current["key"],selected])
            current["evidence_key"]=digest([current["evidence_key"],ui])
        same_url=inspector.page.url==url
        samples.append({"key":current["key"],"evidence_key":current["evidence_key"],
                        "layout_count":current["layout_count"],"same_url":same_url,
                        "truncated":current["truncated"]})
        if (previous is not None and same_url and not current["truncated"]
                and previous["key"]==current["key"]):
            current["previous_evidence_key"]=previous["evidence_key"]
            current["stability_samples"]=samples
            return current
        previous=current if same_url and not current["truncated"] else None
        if time.monotonic()>=deadline:
            raise StateUnstable(samples)
        inspector.page.wait_for_timeout(180)


def state_difference(expected, actual, url, policy):
    """Full multiset difference of the selected identity fields, plus order signal.

    Hash attributes rather than persist raw arbitrary href or text. The strict
    replay decision is NOT changed by this diagnostic.
    """
    def fields(row):
        return [row["tag"],row["id"],row["role"],row["href"],row["aria"],
                row["disabled"],row.get("pointer"),row.get("type")]
    def token(row):
        return json.dumps(fields(row),ensure_ascii=False,separators=(",",":"))
    def describe(value,count):
        tag,ident,role,href,aria,disabled,pointer,kind=json.loads(value)
        try:
            p=urlsplit(urljoin(url,href))
            href_kind=("empty" if not href else "fragment" if href.startswith("#")
                       else "allowed" if safe_url(p.geturl(),policy.get("hosts",()),policy.get("paths",()))
                       else "same_origin_outside" if p.netloc==urlsplit(url).netloc else "other")
        except ValueError:
            href_kind="invalid"
        return {"tag":tag,"id_hash":digest(ident),"id":ident if ident=="footer_link" else None,
                "role_hash":digest(role),"href_hash":digest(href),"href_kind":href_kind,
                "aria_hash":digest(aria),"disabled":disabled,"pointer":pointer,
                "type_hash":digest(kind),"row_hash":digest(value),"count":count}
    a,b=[Counter(token(row) for row in state["rows"]) for state in (expected,actual)]
    return {"expected_key":expected["key"],"actual_key":actual["key"],
            "expected_evidence_key":expected["evidence_key"],"actual_evidence_key":actual["evidence_key"],
            "expected_layout_count":expected["layout_count"],"actual_layout_count":actual["layout_count"],
            "same_raw_multiset":a==b,"added":[describe(k,v) for k,v in (b-a).items()],
            "removed":[describe(k,v) for k,v in (a-b).items()],
            "expected_normalizations":expected["normalizations"],"actual_normalizations":actual["normalizations"]}


def navigation_race(exc):
    message=str(exc).lower()
    return ("execution context was destroyed" in message
            or "cannot find context with specified id" in message)


def destination_matches(actual,expected,policy):
    """Recognize only explicitly reviewed exact destination aliases."""
    aliases=policy.get("destination_aliases",{})
    return aliases.get(actual,actual).rstrip("/")==aliases.get(expected,expected).rstrip("/")


def ready_state(page, inspector, ready, policy, destination=None):
    """Wait for the actual target, then observe; retry reads, never replay input."""
    deadline=time.monotonic()+15
    retries=[]
    while True:
        try:
            if destination is not None:
                remaining=max(1,int((deadline-time.monotonic())*1000))
                page.wait_for_url(lambda actual: destination_matches(actual,destination,policy),
                                  wait_until="domcontentloaded",timeout=remaining)
                page.wait_for_load_state("domcontentloaded",timeout=remaining)
                if not safe_url(page.url,policy["hosts"],policy["paths"]):
                    raise ValueError("destination outside allowed scope")
            ready(page)
            current=stable(inspector,policy)
            if destination is not None and not destination_matches(page.url,destination,policy):
                raise ValueError("expected destination not reached")
            current["readiness_retries"]=retries
            return current
        except Exception as exc:
            if destination is None or not navigation_race(exc) or time.monotonic()>=deadline:
                raise
            retries.append({"kind":"navigation_context_replaced"})
            # No forced interaction. Wait for the new document and repeat observation.
            page.wait_for_timeout(100)


def safe_url(url, hosts, paths):
    p=urlsplit(url)
    path=p.path.rstrip("/")
    # The base document AND exact fragment must both be explicitly authorized.
    # Never broaden permissions to arbitrary query strings or hash routes.
    return (p.scheme=="https" and p.hostname in hosts and p.netloc==p.hostname
            and not p.username and not p.password and not p.query
            and path in paths and (not p.fragment or path+"#"+p.fragment in paths))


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
            if destination_matches(inspector.page.url,href,policy):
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
    if policy.get("interaction_gate") and not policy["fixture"]:
        # One path per destination first; all alternatives retain distinct edge identity.
        first,extra,covered=[],[],set()
        for item in result:
            key=item["destination"].rstrip("/")
            (extra if key in covered else first).append(item)
            covered.add(key)
        result=first+extra
    return result,{"locator_or_budget_omissions_upper_bound":omitted,
                   "policy_filtered":filtered,"duplicate_destination_paths":duplicate}


def apply(page, action, device, policy, inspector=None):
    if action["action"]=="scroll_navigation":
        from web_graph_scroll_transition import run_scroll
        return run_scroll(page,inspector,action,device,policy)
    if action["action"]=="ui_activate":
        from web_graph_ui import run_ui
        return run_ui(page,action,device,policy)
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
              max_seconds=None,active_motion=False,expanded_scan=False):
    started=time.monotonic()
    graph={"device":device,"root":None,"nodes":[],"edges":[],"unexpanded":[],
           "coverage":"until frontier exhausted","limits":{"depth":None,"states":None,"edges":None,"seconds":max_seconds},
           "state_identity":"scoped semantic signature + separate evidence hash" if policy.get("semantic_replay") else
                            "URL plus ordered visible semantic/id/region attributes; no pixels or arbitrary JS state",
           "frame_scope":"reviewed same-origin UI frames with strict replay" if policy.get("safe_ui")
                         else "main document only","initial_error":None}
    from web_graph_motion import candidates as motion_candidates, event_window, probe as motion_probe
    from web_graph_discovery import collect
    graph["motion_probes"]=[]
    graph["unexpanded_motion"]=[]
    graph["active_motion"]=active_motion
    graph["expanded_scan_enabled"]=expanded_scan
    graph["expanded_scan"]=None
    keys={}
    states={}
    queue=deque()
    motion_queue=deque()

    def preserve(attempt,inspector,context):
        # Capture on every exit path, including a failure inside open_path.
        if inspector is not None:
            attempt["evidence"]=inspector.report()
            attempt["evidence_status"]="captured"
        else:
            attempt["evidence_status"]="not_started"
        if context is not None:
            try:
                context.close()
            except Exception as exc:
                attempt["cleanup_error"]=type(exc).__name__

    def open_path(path,attempt):
        context=None
        inspector=None
        attempt["stage"]="context_creation"
        attempt["replay_steps"]=[]
        try:
            options=context_options(playwright,device)
            if "viewport" in policy:
                options.update(viewport=policy["viewport"],screen=policy["viewport"])
            context=browser.new_context(**options,accept_downloads=False)
            configure(context)
            page=context.new_page()
            page.set_default_timeout(3500)
            attempt["stage"]="inspector_attach"
            inspector,_=attach(context,page)
            attempt["stage"]="root_navigation"
            response=page.goto(url,wait_until="domcontentloaded",timeout=15000)
            if response is None or not response.ok:
                raise ValueError("root navigation unsuccessful")
            attempt["stage"]="root_readiness"
            current=ready_state(page,inspector,ready,policy)
            attempt["root_observation"]={"key":current["key"],"evidence_key":current["evidence_key"],
                                         "samples":current["stability_samples"]}
            if path and graph["root"] is not None:
                root=graph["nodes"][0]
                if current["key"]!=root["key"]:
                    attempt["stage"]="root_replay_verification"
                    attempt["state_difference"]=state_difference(states[root["key"]],current,page.url,policy)
                    raise ValueError("root replay state mismatch")
            for action,expected in path:
                step={"action":action,"expected_key":expected}
                attempt["replay_steps"].append(step)
                attempt["stage"]="replay_interaction"
                step["interaction"]=apply(page,action,device,policy,inspector)
                attempt["stage"]="replay_transition"
                current=ready_state(page,inspector,ready,policy,
                                    step["interaction"].get("observed_destination") if action["action"]=="scroll_navigation"
                                    else action.get("destination"))
                step.update({"actual_key":current["key"],"evidence_key":current["evidence_key"],
                             "readiness_retries":current["readiness_retries"],
                             "stability_samples":current["stability_samples"]})
                if current["key"]!=expected:
                    attempt["state_difference"]=state_difference(states[expected],current,page.url,policy)
                    raise ValueError("replay state mismatch")
            return context,page,inspector,current
        except Exception as exc:
            if hasattr(exc,"samples"):
                attempt["stability_samples"]=exc.samples
            preserve(attempt,inspector,context)
            raise

    def add_node(page,inspector,current,path):
        node_id="s"+str(len(graph["nodes"]))
        actions,stats=candidates(inspector,current,policy)
        if policy.get("safe_ui"):
            from web_graph_ui import ui_actions
            actions=ui_actions(page,current["ui_observations"],device)+actions
        if policy.get("scroll_navigation"):
            actions.append({"target":"@document","id":"","tag":"document","action":"scroll_navigation",
                            "destination":None,"source_url":page.url,
                            "position_before":page.evaluate("() => [scrollX,scrollY]")})
        # Store no raw DOM, content text, cookies or network payloads.
        node={"id":node_id,"key":current["key"],"evidence_key":current["evidence_key"],
              "normalizations":current["normalizations"],"url":page.url,"depth":len(path),
              "layout_count":current["layout_count"],"document_count":current["document_count"],
              "candidate_count":len(actions),"candidate_stats":stats,
              "candidate_observations":current["discovered"],
              "ui_observations":current.get("ui_observations",[]),
              "ui_observation_omissions":current.get("ui_omissions",[]),
              "path":[{"action":a,"expected_key":k} for a,k in path],
              "candidate_ids":[a["id"] for a in actions] if policy["fixture"] else None}
        keys[current["key"]]=node_id
        states[current["key"]]=current
        graph["nodes"].append(node)
        queue.append((node,path,actions))
        if active_motion:
            try:
                motions=motion_candidates(page,actions,device)
                node["motion_candidate_count"]=len(motions)
                motion_queue.append((node,path,motions))
            except Exception as exc:
                node["motion_discovery_error"]=type(exc).__name__
        return node_id

    def run_initial_scan(context,page,inspector,attempt):
        from web_graph_scan import scan
        try:
            if page.url!=graph["nodes"][0]["url"]:
                raise ValueError("root URL changed before expanded scan")
            if policy.get("scan_after_graph") and stable(inspector,policy)["key"]!=attempt["source_key"]:
                raise ValueError("root changed while graph had priority")
            attempt["event_start_index"]=len(inspector.events)
            attempt.update(scan(page,inspector,device,policy,
                                deadline=started+max_seconds if max_seconds is not None else None))
        except Exception as exc:
            attempt["reason"]=type(exc).__name__+": "+str(exc).split("\n",1)[0][:180]
        finally:
            preserve(attempt,inspector,context)

    initial={}
    pending_scan=None
    graph["initial_attempt"]=initial
    try:
        context,page,inspector,current=open_path([],initial)
        attempt=None
        try:
            initial["stage"]="candidate_discovery"
            graph["root"]=add_node(page,inspector,current,[])
            initial["stage"]="complete"
            # Freeze the verified root evidence before any exploratory input.
            # The observational scan cannot alter graph nodes or edge replay
            # contexts; each graph edge still starts from a disposable context.
            if expanded_scan:
                preserve(initial,inspector,None)
                attempt={"from":graph["root"],"status":"unverified",
                         "source":"verified_initial_context",
                         "source_key":current["key"],
                         "event_start_index":initial["evidence"]["event_count"],
                         "stage":"expanded_scan"}
                graph["expanded_scan"]=attempt
                if policy.get("scan_after_graph"):
                    pending_scan=(context,page,inspector,attempt)
                else:
                    run_initial_scan(context,page,inspector,attempt)
        finally:
            if attempt is None:
                preserve(initial,inspector,context)
    except Exception as exc:
        graph["initial_error"]=type(exc).__name__+": "+str(exc).split("\n",1)[0][:180]
        graph["elapsed_seconds"]=round(time.monotonic()-started,3)
        graph["frontier_exhausted"]=False
        if "evidence" in initial:
            graph["initial_evidence"]=initial.pop("evidence")
            graph["initial_events"]=graph["initial_evidence"]["event_counts"]
        return graph
    graph["initial_evidence"]=initial.pop("evidence")
    graph["initial_events"]=graph["initial_evidence"]["event_counts"]
    graph["initial_motion"]=event_window(graph["initial_evidence"]["events"],0,
                                         graph["initial_evidence"]["event_count"])
    if policy.get("scroll_navigation") and graph["expanded_scan"] and not pending_scan:
        from web_graph_scan import viewport_signature
        scan_report=graph["expanded_scan"]
        probes=scan_report.get("fixed_viewport_probes",[])
        navigation=scan_report.get("navigation_observations",[])
        if (len(probes)>1 and navigation and navigation[-1]["allowed_destination"]
                and probes[-1].get("window") and all("after_index" in p for p in probes[:-1])):
            root_node,_,actions=queue[0]
            original=next(a for a in actions if a["action"]=="scroll_navigation")
            actions.append({**original,"target":"@document:observed-scroll-sequence",
                            "expected_intermediate":[digest(viewport_signature(scan_report["viewports"][p["after_index"]]))
                                                     for p in probes[:-1]],
                            "observed_destination_hash":navigation[-1]["to_url_hash"]})
            root_node["candidate_count"]=len(actions)

    while queue:
        node,path,actions=queue.popleft()
        for i,action in enumerate(actions):
            if max_seconds is not None and time.monotonic()-started>=max_seconds:
                graph["unexpanded"].append({"node":node["id"],"remaining":len(actions)-i,
                                           "reason":"explicit test-run deadline"})
                break
            edge={"from":node["id"],"action":action,"to":None,"status":"unverified"}
            context=None
            try:
                context,page,inspector,before=open_path(path,edge)
                edge["stage"]="state_verification"
                edge["source_evidence_equal"]=before["evidence_key"]==node["evidence_key"]
                edge["source_semantic_equal"]=before["key"]==node["key"]
                edge["source_normalizations"]=before["normalizations"]
                if before["key"]!=node["key"]:
                    edge["state_difference"]=state_difference(states[node["key"]],before,page.url,policy)
                    raise ValueError("source replay mismatch")
                event_start=len(inspector.events)
                edge["event_start_index"]=event_start
                edge["stage"]="interaction"
                edge["interaction"]=apply(page,action,device,policy,inspector)
                edge["stage"]="transition_verification"
                after=ready_state(page,inspector,ready,policy,
                                  edge["interaction"].get("observed_destination") if action["action"]=="scroll_navigation"
                                  else action.get("destination"))
                edge["readiness_retries"]=after["readiness_retries"]
                edge["stability_samples"]=after["stability_samples"]
                edge["destination_evidence_key"]=after["evidence_key"]
                edge["destination_normalizations"]=after["normalizations"]
                if (not policy["fixture"] and action.get("destination") is not None
                        and not destination_matches(page.url,action["destination"],policy)):
                    raise ValueError("expected destination not reached")
                edge["animation_events"]=sum(e["event"]=="Animation.animationStarted" for e in inspector.events[event_start:])
                edge["protocol_errors"]=[dict(e) for e in inspector.errors]
                edge["dropped_events"]=inspector.dropped_events
                if inspector.errors or inspector.dropped_events:
                    raise ValueError("incomplete CDP evidence")
                if after["key"] in keys:
                    edge["to"]=keys[after["key"]]
                    edge["status"]="same_state" if edge["to"]==node["id"] else "existing_state"
                else:
                    edge["to"]=add_node(page,inspector,after,path+[(action,after["key"])])
                    edge["status"]="new_state"
            except Exception as exc:
                if hasattr(exc,"samples"):
                    edge["stability_samples"]=exc.samples
                if hasattr(exc,"report"):
                    edge["interaction"]=exc.report
                    edge["interaction_failure_stage"]=exc.report["stage"]
                    if edge.get("stage")=="interaction":
                        edge["stage"]=exc.report["stage"]
                edge["reason"]=type(exc).__name__+": "+str(exc).split("\n",1)[0][:180]
            finally:
                if context is not None:
                    preserve(edge,inspector,context)
            if "event_start_index" in edge and edge.get("evidence_status")=="captured":
                events=edge["evidence"]["events"]
                edge["motion"]=event_window(events,edge["event_start_index"],len(events))
            graph["edges"].append(edge)
    if pending_scan:
        run_initial_scan(*pending_scan)
    # Motion is intentionally a separate observation frontier, not a new
    # persistent state for each transient style or scroll offset.
    while motion_queue:
        node,path,actions=motion_queue.popleft()
        for i,action in enumerate(actions):
            if max_seconds is not None and time.monotonic()-started>=max_seconds:
                graph["unexpanded_motion"].append({"node":node["id"],"remaining":len(actions)-i,
                                                   "reason":"explicit test-run deadline"})
                break
            observation={"from":node["id"],"action":action,"status":"unverified"}
            context=None
            try:
                context,page,inspector,before=open_path(path,observation)
                observation["stage"]="state_verification"
                if before["key"]!=node["key"]:
                    observation["state_difference"]=state_difference(states[node["key"]],before,page.url,policy)
                    raise ValueError("motion source replay mismatch")
                observation["stage"]="motion_observation"
                data=motion_probe(page,inspector,action,device,policy)
                if inspector.errors or inspector.dropped_events:
                    observation["partial_observation"]=data
                    raise ValueError("incomplete CDP evidence")
                observation.update(data)
            except Exception as exc:
                observation["reason"]=type(exc).__name__+": "+str(exc).split("\n",1)[0][:180]
                if hasattr(exc,"samples"):observation["stability_samples"]=exc.samples
            finally:
                if context is not None:
                    preserve(observation,inspector,context)
            graph["motion_probes"].append(observation)
    graph["discoveries"]=collect(graph)
    graph["motion_frontier_exhausted"]=(not graph["unexpanded_motion"] and not any(
        n.get("motion_discovery_error") for n in graph["nodes"])) if active_motion else None
    graph["frontier_exhausted"]=not graph["unexpanded"]
    graph["unclassified_ui_observations"]=sum(
        row["status"]=="unclassified_intent" for node in graph["nodes"] for row in node["ui_observations"])
    graph["elapsed_seconds"]=round(time.monotonic()-started,3)
    return graph
