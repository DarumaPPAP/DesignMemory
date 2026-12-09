"""CDP-derived locators and read-only target style observations."""
import json

from web_inspect import Inspector


def attach(context, page):
    inspector = Inspector(context, page)
    sheets = set()
    inspector.session.on("CSS.styleSheetAdded", lambda p: sheets.add(p["header"]["styleSheetId"]))
    inspector.start_monitoring()
    return inspector, sheets


def generated_locator(inspector, backend):
    remote = inspector.call("DOM.resolveNode", {"backendNodeId": backend})
    if not remote or not remote["object"].get("objectId"):
        return None
    obj = remote["object"]["objectId"]
    try:
        # Fixed read-only function. Do not execute page-provided JavaScript.
        data = inspector.call("Runtime.callFunctionOn", {
            "objectId": obj, "returnByValue": True,
            "functionDeclaration": """function() {
                if (!(this.getRootNode() instanceof Document)) return null;
                let parts=[], node=this;
                while(node && node.nodeType===1) {
                    let index=1, p=node.previousElementSibling;
                    while(p) {if(p.localName===node.localName) index++; p=p.previousElementSibling;}
                    parts.unshift(CSS.escape(node.localName)+':nth-of-type('+index+')');
                    node=node.parentElement;
                }
                return {selector:parts.join(' > '),url:this.ownerDocument.URL,tag:this.localName};
            }"""})
        if data is None or "exceptionDetails" in data:
            return None
        return data["result"].get("value")
    finally:
        inspector.call("Runtime.releaseObject", {"objectId": obj})


def locator(page, candidate):
    # Fixture IDs are globally unique and checked before replay, including open shadow roots.
    matches = []
    target = candidate["target"]
    replay = candidate.get("replay")
    for frame in page.frames:
        if replay and frame.url != replay["url"]:
            continue
        loc = frame.locator(replay["selector"] if replay else '[id=' + json.dumps(target) + ']')
        count = loc.count()
        if count:
            matches.extend([loc.nth(i) for i in range(count)])
    if len(matches) != 1:
        raise ValueError("locator not unique")
    loc = matches[0]
    if loc.evaluate("el => el.localName") != candidate["tag"]:
        raise ValueError("replay tag mismatch")
    return loc


def diff(a, b):
    return sorted(k for k in a.keys() | b.keys() if a.get(k) != b.get(k))


def target_style(loc):
    return loc.evaluate("""el => {
        const props = ['display','visibility','opacity','transform','background-color','color','content'];
        return ['', '::before', '::after'].map(p => {
            const s = getComputedStyle(el, p || null);
            return Object.fromEntries(props.map(k => [k, s.getPropertyValue(k)]));
        });
    }""")
