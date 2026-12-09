"""Record navigation produced by a native, replayable document scroll."""
from urllib.parse import urlsplit

from web_graph_interaction import InteractionFailure, failure_kind
from web_graph_motion import event_window, swipe


def navigation_kind(source,destination,events,main_frame,allowed):
    src,dst=urlsplit(source),urlsplit(destination)
    if (src.scheme,src.netloc)!=(dst.scheme,dst.netloc):
        return "external_origin"
    if not allowed:
        return "outside_allowed_scope"
    if any(e["event"]=="Page.frameNavigated" and e.get("main_frame") for e in events):
        return "same_origin_document"
    same_document=[e for e in events if e["event"]=="Page.navigatedWithinDocument"
                   and e.get("frame_id")==main_frame]
    if any(e.get("navigation_type")=="historyApi" for e in same_document):
        return "history_api"
    if same_document and src.path==dst.path and src.query==dst.query and src.fragment!=dst.fragment:
        return "fragment"
    return "unconfirmed_navigation" if source!=destination else "none"


def run_scroll(page,inspector,action,device,policy):
    from web_state_graph import digest, safe_url
    report={"stage":"scroll_precondition","input_sent":False,"target":"document"}
    start=None
    try:
        source=page.url
        if source!=action["source_url"] or not safe_url(source,policy["hosts"],policy["allowed_urls"]):
            raise ValueError("scroll source outside scope or changed")
        report["position_before"]=page.evaluate("() => [scrollX,scrollY]")
        if report["position_before"]!=action["position_before"]:
            raise ValueError("scroll position changed before replay")
        tree=inspector.call("Page.getFrameTree")
        if not tree:
            raise ValueError("main frame identity unavailable")
        frame=tree["frameTree"]["frame"]["id"]
        idle_before=idle_after=None
        if policy.get("visual_motion"):
            from web_graph_visual import sample
            try:
                idle_before=sample(page)
                page.wait_for_timeout(180)
                idle_after=sample(page)
            except Exception as exc:
                report["visual_error"]=type(exc).__name__
        if device=="pc":
            viewport=page.viewport_size
            page.mouse.move(round(viewport["width"]*.9),round(viewport["height"]*.5))
        if page.url!=source:
            report["navigation_kind"]="unexpected_before_scroll_input"
            raise ValueError("navigation occurred during scroll preparation")
        start=len(inspector.events)
        report["scroll_steps"]=[]
        expected=action.get("expected_intermediate",[])
        for index in range(len(expected)+1):
            report["stage"]="input"
            step={"event_start_index":len(inspector.events),"input_sent":False}
            report["scroll_steps"].append(step)
            if device=="mobile":
                swipe(inspector,page)
            else:
                page.mouse.wheel(0,round(viewport["height"]*.8))
            report["input_sent"]=True
            step["input_sent"]=True
            page.wait_for_timeout(350 if expected else 700)
            if index<len(expected):
                report["stage"]="intermediate_scroll_verification"
                if page.url!=source:
                    raise ValueError("navigation preceded expected scroll step")
                from web_graph_scan import inventory,viewport_signature
                current=inventory(page)
                step["observed_key"]=digest(viewport_signature(current))
                step["observed_scroll_y"]=current["scroll_y"]
                if step["observed_key"]!=expected[index]:
                    raise ValueError("intermediate scroll state mismatch")
                page.wait_for_timeout(180)
        report["stage"]="navigation_observation"
        destination=page.url
        allowed=safe_url(destination,policy["hosts"],policy["allowed_urls"])
        kind=navigation_kind(source,destination,inspector.events[start:],frame,allowed)
        report.update({"navigation_kind":kind,"destination_allowed":allowed,
                       "destination_hash":digest(destination)})
        if kind in ("external_origin","outside_allowed_scope","unconfirmed_navigation"):
            raise ValueError("scroll navigation not verified within scope")
        if expected and (kind=="none" or digest(destination)!=action["observed_destination_hash"]):
            raise ValueError("observed scroll destination not reproduced")
        report["observed_destination"]=destination if kind!="none" else None
        report["position_after"]=page.evaluate("() => [scrollX,scrollY]")
        if idle_after is not None and kind=="none":
            from web_graph_visual import compare,sample
            try:
                report["visual_motion"]=compare(idle_before,idle_after,sample(page))
            except Exception as exc:
                report["visual_error"]=type(exc).__name__
        return report
    except Exception as exc:
        report["failure"]=failure_kind(exc)
        report["reason"]=str(exc).split("\n",1)[0][:180]
        raise InteractionFailure(report) from exc
    finally:
        if start is not None:
            report["event_window"]=event_window(inspector.events,start,len(inspector.events))
