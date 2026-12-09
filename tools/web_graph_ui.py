"""Observe and replay structurally identifiable, reversible public UI controls."""
import time
from urllib.parse import urlsplit

from playwright.sync_api import Error as BrowserError

# Read descriptors only. IDs, label text and href are kept in memory.
INSPECT = r"""(target) => {
  const denied=/\b(login|log in|sign in|sign up|subscribe|checkout|purchase|payment|delete|submit|consent|accept|agree|cookie|download|register|share)\b|購入|登録|削除|送信|同意|決済|ログイン|年齢確認|クッキー/i;
  const scope='form,dialog,[role="dialog"],[role="alertdialog"],[aria-modal="true"],[contenteditable],a[href]';
  function address(el) {
    const pieces=[];
    while(el) {
      const parts=[];
      for(let n=el;n;n=n.parentElement) {
        let i=1; for(let s=n.previousElementSibling;s;s=s.previousElementSibling)
          if(s.localName===n.localName)i++;
        parts.unshift(CSS.escape(n.localName)+':nth-of-type('+i+')');
      }
      pieces.unshift(parts.join(' > '));
      el=el.getRootNode().host || null;
    }
    return pieces;
  }
  function visible(el) {
    return !!el && el.checkVisibility({checkOpacity:true,checkVisibilityCSS:true}) &&
      el.getBoundingClientRect().width>0 && el.getBoundingClientRect().height>0;
  }
  function inspect(el) {
    const label=(el.getAttribute('aria-label')||el.innerText||el.title||'').trim();
    const role=el.getAttribute('role')||'';
    const root=el.getRootNode();
    const id=el.getAttribute('aria-controls')||el.getAttribute('aria-describedby')||'';
    const matches=id && !/\s/.test(id) ? root.querySelectorAll('#'+CSS.escape(id)) : [];
    const panel=matches.length===1 ? matches[0] : null;
    const parent=el.parentElement;
    const selected=el.getAttribute('aria-selected');
    const expanded=el.getAttribute('aria-expanded');
    const control=el.localName==='button'||role==='button'||role==='tab';
    const details=el.localName==='summary' && parent?.localName==='details' &&
      [...parent.children].find(x=>x.localName==='summary')===el ? parent : null;
    let kind=null, state=null, related=null;
    if(details) {
      kind='native_disclosure'; state=[details.open]; related=details;
    } else if(role==='tab' && el.closest('[role="tablist"]') &&
              panel?.getAttribute('role')==='tabpanel' && ['true','false'].includes(selected)) {
      kind='tab'; state=[selected,visible(panel)]; related=panel;
    } else if(control && panel && !panel.contains(el) && ['true','false'].includes(expanded) && !panel.matches(scope)) {
      kind='controlled_disclosure'; state=[expanded,visible(panel)]; related=panel;
    } else if(control && panel?.closest('[aria-roledescription="carousel"]') &&
              /^(previous|next)( slide)?$/i.test(label)) {
      kind='carousel_navigation'; related=panel;
      state=[panel.scrollLeft,panel.scrollTop,
             [...panel.querySelectorAll('[aria-current]')].map(n=>n.getAttribute('aria-current'))];
    } else if(panel?.getAttribute('role')==='tooltip' && el.getAttribute('aria-describedby')===id) {
      kind='tooltip'; related=panel; state=[visible(panel)];
    }
    let protectedAncestor=false;
    for(let n=el;n;n=n.parentElement||n.getRootNode().host)
      if(n.matches(scope)||n.hasAttribute('inert'))protectedAncestor=true;
    const unsafe=protectedAncestor || denied.test(label) ||
      el.matches(':disabled,[aria-disabled="true"],[download],[formaction],input,select,textarea') ||
      el.hasAttribute('aria-haspopup') && !['false','menu'].includes(el.getAttribute('aria-haspopup')) ||
      (related && (related.querySelector(scope.replace(',a[href]','')+',input,select,textarea') ||
                   denied.test(related.getAttribute('aria-label')||''))) ||
      (details && el.querySelector('a,button,input,select,textarea,[role="button"]'));
    return {kind, state, label, role, tag:el.localName, visible:visible(el), unsafe:!!unsafe,
            address:address(el), related:related ? address(related) : null,
            related_id:related?.id||'',scroll:[scrollX,scrollY]};
  }
  if(target)return inspect(target);
  const items=[];
  function visit(root) {
    for(const el of root.querySelectorAll('*')) {
      if(el.matches('summary,button,input,[role="button"],[role="tab"],[aria-expanded],[aria-controls],[aria-describedby]'))
        items.push(inspect(el));
      if(el.shadowRoot)visit(el.shadowRoot);
    }
  }
  visit(document);
  return items;
}"""
FRAME_ADDRESS = r"""el => {
  const pieces=[];
  while(el) {
    const parts=[];
    for(let n=el;n;n=n.parentElement) {
      let i=1; for(let s=n.previousElementSibling;s;s=s.previousElementSibling)
        if(s.localName===n.localName)i++;
      parts.unshift(CSS.escape(n.localName)+':nth-of-type('+i+')');
    }
    pieces.unshift(parts.join(' > '));
    el=el.getRootNode().host || null;
  }
  return pieces;
}"""


def frame_key(frame, entry):
    # Recheck every parent. Routes still enforce the exact allowed public paths.
    from web_state_graph import digest
    source=urlsplit(entry)
    chain=[]
    while frame.parent_frame:
        actual=urlsplit(frame.url)
        if (actual.scheme,actual.netloc)!=(source.scheme,source.netloc):
            return None
        element=frame.frame_element()
        chain.insert(0,[digest(frame.url),element.evaluate(FRAME_ADDRESS)])
        frame=frame.parent_frame
    return chain


def identity(row,*,include_label=True):
    from web_state_graph import digest
    if include_label:
        return digest([row[k] for k in ("kind","label","tag","role","address","related")])
    return digest([row[k] for k in ("kind","tag","role","address","related","related_id")])


def observe(page):
    """Discovery records eligibility inputs, never page text or labels."""
    from web_state_graph import digest
    rows=[]
    omissions=[]
    for frame in page.frames:
        try:
            chain=frame_key(frame,page.url)
            if chain is None:
                omissions.append("cross_origin_or_opaque_frame")
                continue
            for row in frame.evaluate(INSPECT):
                if not row["visible"]:
                    continue
                status=("protected_control" if row["unsafe"] else
                        "unclassified_intent" if row["kind"] is None else "classified")
                if (status=="classified" and row["kind"]=="controlled_disclosure"
                        and (row["state"][0]=="true")!=row["state"][1]):
                    status="inconsistent_ui_state"
                rows.append({"frame":chain,"selector":row["address"],"identity":identity(row),
                             "kind":row["kind"],"state":row["state"],"status":status,
                             "panel_id_hash":digest(row["related_id"]) if row["related_id"] else None})
        except Exception as exc:
            omissions.append(type(exc).__name__)
    return rows,omissions


def ui_actions(page,rows,device):
    return [{"action":"ui_activate","target":row["identity"],"id":"","tag":"",
             "destination":None,"source_url":page.url,"ui":row}
            for row in rows if row["status"]=="classified" and
            (row["kind"]!="tab" or row["state"]!=["true",True]) and
            (row["kind"]!="tooltip" or (device=="pc" and not row["state"][0]))]


def resolve(page,spec):
    frames=[f for f in page.frames if frame_key(f,page.url)==spec["frame"]]
    if len(frames)!=1:
        raise ValueError("UI frame ambiguous or unavailable")
    locator=frames[0].locator(" >> ".join("css="+x for x in spec["selector"]))
    if locator.count()!=1:
        raise ValueError("UI control ambiguous or unavailable")
    return locator


def run_ui(page,action,device,policy):
    from web_graph_interaction import InteractionFailure, failure_kind
    spec=action["ui"]
    report={"stage":"ui_permission","input_sent":False,"kind":spec["kind"]}
    source_element=None
    try:
        if page.url!=action["source_url"] or not policy.get("ui_network_guard"):
            raise ValueError("UI source changed or network guard absent")
        loc=resolve(page,spec)
        def verify_source():
            row=loc.evaluate(INSPECT)
            if row["unsafe"] or not row["visible"] or identity(row)!=spec["identity"] or row["state"]!=spec["state"]:
                raise ValueError("UI prerequisites changed")
            return row
        before=verify_source()
        report["source_scroll"]=before["scroll"]
        report["source_ui_state"]=before["state"]
        report["stage"]="actionability"
        execute=loc.hover if spec["kind"]=="tooltip" else loc.tap if device=="mobile" else loc.click
        policy["ui_network_guard"](page)
        # A hover trial can scroll the target under the current pointer and
        # reveal its tooltip. Use the action's own checks for this input.
        if spec["kind"]!="tooltip":
            execute(trial=True,timeout=3500)
        verify_source()
        if spec["kind"]=="controlled_disclosure":
            source_element=loc.element_handle()
            verify_source()
        report["stage"]="input"
        report["input_attempted"]=True
        execute(timeout=3500)
        report["input_sent"]=True
        report["stage"]="effect_observation"
        end=time.monotonic()+2
        while time.monotonic()<end:
            if page.url!=action["source_url"]:
                raise ValueError("unexpected UI navigation")
            observed=resolve(page,spec)
            after=observed.evaluate(INSPECT)
            label_changed=after["label"]!=before["label"]
            same_identity=identity(after)==spec["identity"]
            if (label_changed and source_element is not None and not after["unsafe"]
                    and identity(after,include_label=False)==identity(before,include_label=False)):
                # Disclosures often exchange Show/Hide text on the same button.
                # Only accept that change on the original element and panel.
                same_identity=observed.evaluate("(element, source) => element === source",source_element)
            if after["unsafe"] or not same_identity:
                raise ValueError("UI identity changed after input")
            report["observed_ui_state"]=after["state"]
            report["result_scroll"]=after["scroll"]
            changed=after["state"]!=before["state"]
            if spec["kind"]=="tab":
                changed=changed and after["state"]==["true",True]
            elif spec["kind"]=="controlled_disclosure":
                changed=changed and (after["state"][0]=="true")==after["state"][1]
            elif spec["kind"]=="tooltip":
                changed=changed and after["state"]==[True]
            if changed:
                report["effect_verified"]=True
                report["label_changed"]=label_changed
                return report
            page.wait_for_timeout(100)
        raise ValueError("expected UI effect was not observed")
    except Exception as exc:
        report["failure"]=failure_kind(exc)
        report["reason"]=str(exc).split("\n",1)[0][:180]
        raise InteractionFailure(report) from exc
    finally:
        if source_element is not None:
            try:
                source_element.dispose()
            except BrowserError:
                pass  # The browsing context may already have been replaced.
