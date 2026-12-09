"""Read-only discovery of viewport candidates and natural scroll/hover.

Main document only. No arbitrary activation, DOM mutation or source export.
A scroll scan is not an exhaustive site crawl or a formal capture.
"""
import time
from web_graph_motion import swipe, event_window, target_fingerprint, target_changes

# Inspect actual rendered elements; read accessible CSSOM, not raw JS/source.
# Only simple hover subjects are recognized; inaccessible/complex rules counted.
INVENTORY=r"""() => {
  const selectors=new Set(), css={readable:0,unreadable:0,complex_hover:0};
  function rules(list) {
    for(const rule of list) {
      if(rule.selectorText && rule.selectorText.includes(':hover')) {
        // Match a simple tag/class/id immediately before :hover; do not pretend
        // to parse arbitrary CSS selectors, combinators or selector lists.
        const m=rule.selectorText.match(/^([a-zA-Z][\w-]*|[.#][\w-]+):hover(?:\s*::(?:before|after))?$/);
        if(m)selectors.add(m[1]);else css.complex_hover++;
      }
      if(rule.cssRules)rules(rule.cssRules);
    }
  }
  for(const sheet of document.styleSheets) {
    try {rules(sheet.cssRules);css.readable++;}catch(_){css.unreadable++;}
  }
  function path(el) {
    let parts=[];
    while(el&&el.nodeType===1){
      let i=1,p=el.previousElementSibling;
      while(p){if(p.localName===el.localName)i++;p=p.previousElementSibling;}
      parts.unshift(CSS.escape(el.localName)+':nth-of-type('+i+')');el=el.parentElement;
    }
    return parts.join(' > ');
  }
  const candidates=[], visible=[], scrollables=[], boundaryCandidates=[];
  function collectBoundary(root, chain) {
    for(const el of root.querySelectorAll('*')) {
      const r=el.getBoundingClientRect();
      if(r.width<=0||r.height<=0||
         (el.checkVisibility&&!el.checkVisibility({checkOpacity:true,checkVisibilityCSS:true})))continue;
      const selector=path(el), role=el.getAttribute('role')||'';
      if(el.matches('a[href],button,summary,canvas,[role="tab"],[role="button"],[role="menuitem"]'))
        boundaryCandidates.push({chain,selector,tag:el.localName,role,id:el.id||''});
      if(el.shadowRoot)collectBoundary(el.shadowRoot,[...chain,{kind:'open_shadow',selector}]);
      if(el.matches('iframe,frame')&&el.contentDocument?.readyState==='complete')
        collectBoundary(el.contentDocument,[...chain,{kind:'same_origin_frame',selector}]);
    }
  }
  for(const el of document.querySelectorAll('*')) {
    if(el.closest('form,input,textarea,select,option,[contenteditable],dialog,[role="dialog"],[role="alertdialog"]'))continue;
    const r=el.getBoundingClientRect();
    if(r.width<=0||r.height<=0||r.right<=0||r.bottom<=0||r.left>=innerWidth||r.top>=innerHeight)continue;
    const s=getComputedStyle(el);
    if(s.visibility!=='visible'||s.display==='none'||s.pointerEvents==='none'||Number(s.opacity)===0)continue;
    const x=(Math.max(0,r.left)+Math.min(innerWidth,r.right))/2;
    const y=(Math.max(0,r.top)+Math.min(innerHeight,r.bottom))/2;
    const hit=document.elementFromPoint(x,y);
    if(!hit||!(el===hit||el.contains(hit)))continue;
    const tag=el.localName, role=el.getAttribute('role')||'';
    const sig=[];
    if(['a','button','summary','canvas'].includes(tag)||['button','link','tab','menuitem','menuitemradio','menuitemcheckbox','option','switch','treeitem'].includes(role))sig.push('semantic');
    if(['onclick','onpointerdown','onmousedown','ontouchstart'].some(name=>el.hasAttribute(name) || typeof el[name]==='function'))
      sig.push('direct_handler');
    if(s.cursor==='pointer')sig.push('pointer_cursor');
    if(s.transitionDuration.split(',').some(v=>parseFloat(v)>0))sig.push('transition');
    if(Array.from(selectors).some(sel=>el.matches(sel)))sig.push('simple_css_hover');
    const ident={tag,id:el.id||'',role,href:el.getAttribute('href')||'',classes:typeof el.className==='string'?el.className:''};
    const item={selector:path(el),identity:ident,signals:sig,rect:[r.x,r.y,r.width,r.height].map(Math.round)};
    visible.push(item);
    if(sig.length)candidates.push(item);
    if(el.shadowRoot)collectBoundary(el.shadowRoot,[{kind:'open_shadow',selector:item.selector}]);
    if(el.matches('iframe,frame')&&el.contentDocument?.readyState==='complete')
      collectBoundary(el.contentDocument,[{kind:'same_origin_frame',selector:item.selector}]);
    if(el===document.scrollingElement || el===document.body)continue;
    const bounds=[Math.max(0,r.left+el.clientLeft),Math.max(0,r.top+el.clientTop),
                  Math.min(innerWidth,r.left+el.clientLeft+el.clientWidth),
                  Math.min(innerHeight,r.top+el.clientTop+el.clientHeight)];
    for(const [axis,offset,extent,overflow,direction] of [
      ['x',el.scrollLeft,el.scrollWidth-el.clientWidth,s.overflowX,s.direction==='rtl'?-1:1],
      ['y',el.scrollTop,el.scrollHeight-el.clientHeight,s.overflowY,1]]) {
      if(extent>1 && /^(auto|scroll|overlay)$/.test(overflow))
        scrollables.push({selector:item.selector,identity:item.identity,axis,offset,extent,direction,bounds});
    }
  }
  const se=document.scrollingElement;
  const frames=[...document.querySelectorAll('iframe,frame')];
  const accessibleFrames=frames.filter(frame=>frame.contentDocument).length;
  const surfaces={same_origin_frame:accessibleFrames,opaque_or_unavailable_frame:frames.length-accessibleFrames,
                  canvas:document.querySelectorAll('canvas').length,
                  open_shadow:Array.from(document.querySelectorAll('*')).filter(el=>el.shadowRoot).length};
  const animations=document.getAnimations?.().flatMap(animation=>{
    const effect=animation.effect, target=effect?.target;
    if(!(target instanceof Element) || target.getRootNode()!==document)return [];
    const r=target.getBoundingClientRect();
    if(r.width<=0||r.height<=0||r.right<=0||r.bottom<=0||r.left>=innerWidth||r.top>=innerHeight)return [];
    const time=animation.currentTime;
    return [{selector:path(target),pseudo:effect.pseudoElement||null,
             play_state:animation.playState,
             progress:effect.getComputedTiming().progress,
             current_time:typeof time==='number'?{value:time,unit:'ms'}:
                          typeof time?.value==='number'?{value:time.value,unit:time.unit}:null}];
  })??null;
  return {scroll_y:scrollY,height:se.scrollHeight,viewport:innerHeight,css,candidates,visible,scrollables,surfaces,animations,
          boundary_candidates:boundaryCandidates};
}"""
IDENTITY=r"""el=>({tag:el.localName,id:el.id||'',role:el.getAttribute('role')||'',href:el.getAttribute('href')||'',classes:typeof el.className==='string'?el.className:''})"""


def inventory(page):
    from web_state_graph import digest
    raw=page.evaluate(INVENTORY)
    def clean(row):
        ident=row["identity"]
        return {"selector":row["selector"],"tag":ident["tag"],"id_hash":digest(ident["id"]),
                "identity_hash":digest(ident),"signals":row["signals"],"rect":row["rect"]}
    return {**{k:v for k,v in raw.items() if k not in ("candidates","visible","scrollables","boundary_candidates")},
            "candidates":[{**clean(x),"replay_identity":hover_identity(x["identity"])} for x in raw["candidates"]],
            "visible":[clean(x) for x in raw["visible"]],
            "boundary_candidates":[{**{k:v for k,v in x.items() if k not in ("id","role")},
                                    "id_hash":digest(x["id"]),"role_hash":digest(x["role"])}
                                   for x in raw["boundary_candidates"]],
            "scrollables":[{**{k:v for k,v in x.items() if k!="identity"},
                            "identity_hash":digest(x["identity"])} for x in raw["scrollables"]]}


def hover_identity(row):
    from web_state_graph import digest
    return digest([row[k] for k in ("tag","id","role","href")]) if row["id"] else None


def resolve_root_hover(page,target):
    from web_state_graph import digest
    loc=page.locator(target["selector"])
    if loc.count()==1 and digest(loc.evaluate(IDENTITY))==target["identity_hash"]:
        return loc,target["selector"],"verified_dom_path"
    if target.get("replay_identity"):
        # Do not substitute a similar unlabeled div or a duplicate ID. The
        # second resolution is limited to a currently visible equivalent ID.
        matches=[r for r in inventory(page)["candidates"]
                 if r.get("replay_identity")==target["replay_identity"]]
        if len(matches)==1:
            loc=page.locator(matches[0]["selector"])
            if (loc.count()==1 and hover_identity(loc.evaluate(IDENTITY))==target["replay_identity"]
                    and loc.evaluate("e=>Array.from(document.querySelectorAll('[id]')).filter(x=>x.id===e.id).length===1")):
                return loc,matches[0]["selector"],"unique_live_id"
    raise ValueError("hover target changed or ambiguous")


def viewport_signature(view):
    """Structural visible-state signature, excluding changing geometry."""
    return tuple((row["selector"],row["identity_hash"]) for row in view["visible"])


def scroll_target_key(target):
    return target["selector"],target["identity_hash"],target["axis"]


def scroll_surface_input(page,inspector,device,target):
    """Send input inside the visible scrollport after checking the actual hit."""
    x1,y1,x2,y2=target["bounds"]
    axis=target["axis"]
    x,y=(x1+x2)/2,(y1+y2)/2
    distance=(x2-x1 if axis=="x" else y2-y1)*.65
    if min(x2-x1,y2-y1)<=2:
        raise ValueError("scrollport has no visible input area")
    dx=distance*target["direction"] if axis=="x" else 0
    dy=distance*target["direction"] if axis=="y" else 0
    start=(x+dx/2,y+dy/2) if device=="mobile" else (x,y)
    hit=page.eval_on_selector_all(target["selector"], """(matches,[x,y])=>{
        if(matches.length!==1)return false;
        const hit=document.elementFromPoint(x,y);
        return !!hit && (hit===matches[0] || matches[0].contains(hit));
    }""",start)
    if not hit:
        raise ValueError("scrollport input point is obscured")
    if device=="mobile":
        swipe(inspector,page,(start,(x-dx/2,y-dy/2)))
    else:
        page.mouse.move(*start)
        page.mouse.wheel(round(dx),round(dy))
    page.wait_for_timeout(350)


def scan(page,inspector,device,policy,deadline=None):
    from web_state_graph import digest,safe_url
    start=time.monotonic()
    url=page.url
    report={"status":"partial","viewports":[],"hover_probes":[],"candidates":[],
            "unexpanded_hover":[],"nested_hover_probes":[],"unexpanded_nested_hover":[],
            "scroll_status":"not_started","fixed_viewport_probes":[],"scroll_surfaces":[],
            "unexpanded_scroll_surfaces":[], "navigation_observations":[], "limitations":[
            "interactions in main document; same-origin frame/open shadow candidates are read-only",
            "center hit test only; simple CSS hover heuristic; inaccessible/complex selectors counted",
            "finite hover observations; same-context replay of hit-testable emerging targets only; no arbitrary clicks",
            "visible CSS scrollports and vertical document; reverse, RTL and scroll anchoring can reduce coverage"]}
    seen={}
    def expired():return deadline is not None and time.monotonic()>=deadline
    def scope():
        actual=page.url
        allowed=policy["fixture"] or safe_url(actual,policy["hosts"],policy["allowed_urls"])
        if actual!=url or not allowed:
            observation={"from_url_hash":digest(url),"to_url_hash":digest(actual),"allowed_destination":allowed}
            if not report["navigation_observations"] or report["navigation_observations"][-1]!=observation:
                report["navigation_observations"].append(observation)
            raise ValueError("scan document changed")
    def capture():
        scope()
        v=inventory(page)
        for x in v["candidates"]:
            k=(x["selector"],x["identity_hash"])
            if k not in seen:
                seen[k]={**x,"first_scroll_y":v["scroll_y"]}
        report["viewports"].append(v)
        return v
    def newly_visible(before,idle,after):
        # A changed class/href on an already visible path is not a new element.
        visible=lambda x:{a["selector"] for a in x["visible"]}
        old=visible(idle)|visible(before)
        return [a for a in after["candidates"] if a["selector"] not in old]

    def active(step):
        loc=page.locator(step["selector"])
        return (loc.count()==1 and digest(loc.evaluate(IDENTITY)) in step["hashes"]
                and loc.evaluate("e=>e.matches(':hover')"))

    def local_target(selector,hashes):
        loc=page.locator(selector)
        if loc.count()!=1 or digest(loc.evaluate(IDENTITY)) not in hashes:
            raise ValueError("hover identity changed or ambiguous")
        # Require a current viewport hit before ordinary Playwright input.
        if not loc.evaluate("""e=>{const r=e.getBoundingClientRect(),x=r.x+r.width/2,y=r.y+r.height/2;
            const h=document.elementFromPoint(x,y);return x>=0&&y>=0&&x<innerWidth&&y<innerHeight&&!!h&&(h===e||e.contains(h))}"""):
            raise ValueError("hover target not in current hit region")
        return loc

    def local_hover(loc):
        scope()
        # A portal that disappears, or a moved target, is unverified. Do not
        # force the event, click, or programmatically scroll to restore it.
        box=loc.bounding_box(timeout=3500)
        if not box:
            raise ValueError("hover has no bounds")
        loc.hover(position={"x":box["width"]/2,"y":box["height"]/2},timeout=3500)
        page.wait_for_timeout(180)
        scope()

    def restore_chain(chain,out):
        if active(chain[-1]):
            return
        for i,step in enumerate(chain):
            if expired():
                raise ValueError("explicit test-run deadline during hover replay")
            replay={"selector":step["selector"],"status":"unverified"}
            out.setdefault("same_context_replay",[]).append(replay)
            event_start=len(inspector.events)
            try:
                scope()
                loc=local_target(step["selector"],step["hashes"])
                local_hover(loc)
                if not active(step):
                    raise ValueError("hover replay identity or active target not reproduced")
                if i and step["relation"]=="descendant" and not active(chain[i-1]):
                    raise ValueError("descendant hover source lost during replay")
                replay["status"]="observed"
            finally:
                replay["window"]=event_window(inspector.events,event_start,len(inspector.events))

    def nested(targets,chain,visited):
        parent=chain[-1]
        for target in targets:
            k=(target["selector"],target["identity_hash"])
            if k in visited:
                continue
            visited.add(k)
            path=[step["selector"] for step in chain]+[target["selector"]]
            if expired():
                report["unexpanded_nested_hover"].append({"path":path,"reason":"explicit test-run deadline"})
                continue
            relation="descendant" if target["selector"].startswith(parent["selector"]+" > ") else "non_descendant"
            out={"path":path,"target":target,"status":"unverified","relation":relation}
            report["nested_hover_probes"].append(out)
            event_start=None
            try:
                scope()
                restore_chain(chain,out)
                if not active(parent):
                    raise ValueError("source hover precondition lost")
                loc=local_target(target["selector"],{target["identity_hash"]})
                before=inventory(page)
                baseline=target_fingerprint(loc)
                page.wait_for_timeout(100)
                idle=inventory(page)
                idle_style=target_fingerprint(loc)
                if not active(parent):
                    raise ValueError("source hover lost before input")
                loc=local_target(target["selector"],{target["identity_hash"]})
                event_start=len(inspector.events)
                local_hover(loc)
                after=inventory(page)
                if loc.count()!=1 or not loc.evaluate("e=>e.matches(':hover')"):
                    raise ValueError("emerging target did not remain active")
                parent_active=active(parent)
                out["source_hover_after"]=parent_active
                if relation=="descendant" and not parent_active:
                    raise ValueError("descendant hover chain did not persist")
                # For non-descendants, a natural transition may release the
                # source hover. It is not evidence of a simultaneous DOM chain.
                current=target_fingerprint(loc)
                step={"selector":target["selector"],"relation":relation,
                      "hashes":list({target["identity_hash"],digest(loc.evaluate(IDENTITY))})}
                new=newly_visible(before,idle,after)
                change=target_changes(idle_style,current)
                idle_change=target_changes(baseline,idle_style)
                window=event_window(inspector.events,event_start,len(inspector.events))
                out.update({"status":"observed" if new or set(change)-set(idle_change) or window["animation_event_indexes"] else "no_change_observed",
                            "style_changes":change,"idle_style_changes":idle_change,
                            "target_before":idle_style,"target_after":current,"window":window,
                            "newly_visible_candidates":new})
                nested(new,chain+[step],visited)
            except Exception as exc:
                out["reason"]=type(exc).__name__+": "+str(exc).split("\n",1)[0][:180]
                if event_start is not None and "window" not in out:
                    out["window"]=event_window(inspector.events,event_start,len(inspector.events))

    def gesture():
        if device=="pc":
            size=page.viewport_size
            page.mouse.move(round(size["width"]*.9),round(size["height"]*.5))
            page.mouse.wheel(0,round(size["height"]*.8))
        else:
            swipe(inspector,page)
        page.wait_for_timeout(350)

    def fixed_probe(v):
        # Revisit visible structural states to observe custom input cycles.
        # Unchanged DOM can still contain visual/motion changes.
        visited=set()
        while not expired():
            initial_index=len(report["viewports"])-1
            page.wait_for_timeout(180)
            idle=capture()
            before=viewport_signature(idle)
            visited.add(before)
            event_start=len(inspector.events)
            out={"initial_index":initial_index,"before_index":len(report["viewports"])-1,
                 "status":"unverified"}
            report["fixed_viewport_probes"].append(out)
            try:
                gesture()
                after=capture()
                signature=viewport_signature(after)
                out.update({"after_index":len(report["viewports"])-1,
                            "idle_structural_change":viewport_signature(v)!=before,
                            "post_input_structural_change":before!=signature,
                            "scroll_delta":after["scroll_y"]-idle["scroll_y"],
                            "status":"observed"})
            finally:
                out["window"]=event_window(inspector.events,event_start,len(inspector.events))
            if after["scroll_y"]>idle["scroll_y"]:
                return after,"progress"
            if signature in visited:
                out["stop_reason"]="no_visible_change" if signature==before else "visible_structure_revisited"
                return after,"fixed_viewport_unverified"
            v=after
        return v,"deadline"

    explored_surfaces=set()

    def explore_surfaces(view):
        pending={scroll_target_key(x):x for x in view["scrollables"]}
        while pending:
            key,target=pending.popitem()
            if key in explored_surfaces:
                continue
            if expired():
                report["unexpanded_scroll_surfaces"].extend([target,*pending.values()])
                return view
            explored_surfaces.add(key)
            out={"target":target,"status":"unverified","gestures":[]}
            report["scroll_surfaces"].append(out)
            current=next((x for x in view["scrollables"] if scroll_target_key(x)==key),None)
            if current is None:
                out["reason"]="scrollport not in the current viewport"
                continue
            out["starts_at_origin"]=abs(current["offset"])<=1
            offsets=set()
            while not expired():
                if current["offset"]*current["direction"]>=current["extent"]-1:
                    out["status"]="forward_boundary_reached"
                    break
                position=(current["offset"],current["extent"])
                if position in offsets:
                    out["status"]="offset_revisited"
                    break
                offsets.add(position)
                event_start=len(inspector.events)
                sample={"before":current["offset"],"before_index":len(report["viewports"])-1}
                out["gestures"].append(sample)
                try:
                    scroll_surface_input(page,inspector,device,current)
                    view=capture()
                    pending.update((scroll_target_key(x),x) for x in view["scrollables"]
                                   if scroll_target_key(x) not in explored_surfaces)
                    current=next((x for x in view["scrollables"] if scroll_target_key(x)==key),None)
                    sample["after_index"]=len(report["viewports"])-1
                    if current is None:
                        out["reason"]="scrollport disappeared after input"
                        break
                    sample["after"]=current["offset"]
                    if sample["after"]==sample["before"]:
                        out["status"]="no_progress"
                        break
                except Exception as exc:
                    out["reason"]=type(exc).__name__
                    break
                finally:
                    sample["window"]=event_window(inspector.events,event_start,len(inspector.events))
            else:
                out["status"]="deadline"
        return view

    try:
        v=capture()
        report["starts_at_top"]=v["scroll_y"]==0
        v=explore_surfaces(v)
        # Traverse naturally; no fixed viewport count. A no-progress gesture
        # is reported, not silently equated with reaching the end.
        while True:
            if v["scroll_y"]+v["viewport"]>=v["height"]-1:
                if policy.get("probe_fixed_viewport") and v["scroll_y"]==0:
                    v,status=fixed_probe(v)
                    if status=="progress":
                        continue
                    report["scroll_status"]=status
                else:
                    report["scroll_status"]="bottom_reached"
                break
            if expired():
                report["scroll_status"]="deadline"
                break
            previous=v["scroll_y"]
            gesture()
            v=explore_surfaces(capture())
            if v["scroll_y"]<=previous:
                report["scroll_status"]="no_progress"
                break
        report["candidates"]=list(seen.values())
        if device=="pc":
            for i,target in enumerate(report["candidates"]):
                if expired():
                    report["unexpanded_hover"]=list(range(i,len(report["candidates"])))
                    break
                out={"candidate_index":i,"status":"unverified"}
                report["hover_probes"].append(out)
                event_start=None
                try:
                    scope()
                    loc,live_selector,method=resolve_root_hover(page,target)
                    out["locator_method"]=method
                    live_hash=digest(loc.evaluate(IDENTITY))
                    page.mouse.move(0,0)
                    loc.scroll_into_view_if_needed(timeout=3500)
                    page.wait_for_timeout(100)
                    scope()
                    # Record idle and post-input separately; never claim causality.
                    before=inventory(page)
                    style=target_fingerprint(loc)
                    page.wait_for_timeout(100)
                    idle=inventory(page)
                    idle_style=target_fingerprint(loc)
                    if digest(loc.evaluate(IDENTITY))!=live_hash:
                        raise ValueError("hover target changed before input")
                    event_start=len(inspector.events)
                    loc.hover(timeout=3500)
                    page.wait_for_timeout(180)
                    scope()
                    after=inventory(page)
                    current=target_fingerprint(loc)
                    new=newly_visible(before,idle,after)
                    change=target_changes(idle_style,current)
                    idle_change=target_changes(style,idle_style)
                    window=event_window(inspector.events,event_start,len(inspector.events))
                    out.update({"status":"observed" if new or set(change)-set(idle_change) or window["animation_event_indexes"] else "no_change_observed",
                                "window":window,"style_changes":change,"idle_style_changes":idle_change,
                                "target_before":idle_style,"target_after":current,
                                "newly_visible_candidates":new,"scroll_y":after["scroll_y"]})
                    root_step={"selector":live_selector,"relation":"root",
                               "hashes":list({live_hash,digest(loc.evaluate(IDENTITY))})}
                    nested(new,[root_step],set())
                    page.mouse.move(0,0)
                except Exception as exc:
                    out["reason"]=type(exc).__name__+": "+str(exc).split("\n",1)[0][:180]
                    if event_start is not None and "window" not in out:
                        out["window"]=event_window(inspector.events,event_start,len(inspector.events))
        report["status"]="observed" if report["viewports"] else "partial"
    except Exception as exc:
        report["reason"]=type(exc).__name__+": "+str(exc).split("\n",1)[0][:180]
        if report["navigation_observations"]:
            report["scroll_status"]="interrupted_by_navigation"
    report["candidates"]=list(seen.values())
    report["document_scroll_complete"]=bool(report.get("starts_at_top") and report["scroll_status"]=="bottom_reached")
    report["unexplored_surface_types"]=sorted({kind for v in report["viewports"] for kind,count in v["surfaces"].items() if count})
    report["observed_scope_drained"]=bool(report["document_scroll_complete"]
         and not report["unexpanded_hover"] and not report["unexpanded_nested_hover"]
         and not report["unexpanded_scroll_surfaces"] and not report["unexplored_surface_types"]
         and all(s["status"]=="forward_boundary_reached" and s.get("starts_at_origin")
                 for s in report["scroll_surfaces"])
         and not any(p["status"]=="unverified" for p in report["hover_probes"]+report["nested_hover_probes"])
         and not inspector.errors and not inspector.dropped_events and "reason" not in report)
    # No independent ground truth is available to scan(), even if its
    # discovered scope drained. Callers must report the observed scope.
    report["coverage_complete"]=False
    report["elapsed_seconds"]=round(time.monotonic()-start,3)
    return report
