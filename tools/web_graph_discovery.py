"""Produce candidate records from observed graph evidence; no formal analysis."""
import json
from hashlib import sha256
from pathlib import Path


def key(value):
    return sha256(json.dumps(value,sort_keys=True,ensure_ascii=False).encode()).hexdigest()


def collect(graph):
    result={}
    nodes={n["id"]:n for n in graph["nodes"]}
    device=graph["device"]
    def record(kind,node,target,engineering,observed,ref,unknown,detail=None):
        identity=key([device,node,kind,target])
        if identity not in result:
            result[identity]={"id":"discovery-"+identity,"device":device,"state":node,
              "phenomenon":kind,"target":target,"engineering":engineering,
              "discovery":"candidate" if observed else "undetermined",
              "disposition":"pending_plan_review","evidence":[],"unknown":unknown,
              "design_value":"unassessed hypothesis; human/agent review required",
              "capture_requirement":"candidate; verify with real materials before formal analysis"}
        entry=result[identity]
        if engineering=="issue":entry["engineering"]="issue"
        if observed:entry["discovery"]="candidate"
        entry["evidence"].append({"ref":ref,"detail":detail})
    root=graph.get("root")
    if root and graph.get("initial_motion",{}).get("animation_event_indexes"):
        record("initial_animation_event",root,"document","undetermined",True,
               "graph.json#/initial_motion",["visual appearance","trigger","continuous duration"])
    # Group observations by state and canonicalized target; the raw variant
    # hash stays distinct even if the replay signature is identical.
    variants={}
    def variant(node,entries,ref):
        for i,n in enumerate(entries or []):
            k=(node,n.get("id"),n.get("canonical_hash"))
            if not all(k):continue
            variants.setdefault(k,[]).append((n.get("href_hash"),ref+"/"+str(i)))
    for i,n in enumerate(graph["nodes"]):
        variant(n["id"],n.get("normalizations"),"graph.json#/nodes/"+str(i)+"/normalizations")
    for i,e in enumerate(graph["edges"]):
        base="graph.json#/edges/"+str(i)
        n=e["from"]
        action=e["action"]
        interaction=e.get("interaction") or {}
        if e.get("to") and interaction.get("effect_verified") and action["action"]=="ui_activate":
            record("verified_ui_effect",n,action["target"],"undetermined",True,base,
                   ["visual appearance","continuous timing","capture suitability"],
                   {"to":e["to"],"input_kind":interaction["kind"],"replay_steps":len(e["replay_steps"])})
        if e.get("to") and interaction.get("observed_destination") and action["action"]=="scroll_navigation":
            record("scroll_navigation",n,action["target"],"undetermined",True,base,
                   ["visual transition","complete route coverage"],
                   {"to":e["to"],"navigation_kind":interaction["navigation_kind"]})
        visual=interaction.get("visual_motion")
        if visual and visual["pixel_counts"]["outside_idle"]>0:
            record("viewport_pixel_difference",n,action["target"],"undetermined",True,base+"/interaction/visual_motion",
                   ["cause","timing","continuous motion"])
        variant(n,e.get("source_normalizations"),base+"/source_normalizations")
        if e.get("to"):variant(e["to"],e.get("destination_normalizations"),base+"/destination_normalizations")
        if e.get("motion",{}).get("animation_event_indexes"):
            record("action_window_animation_event",n,e["action"]["target"],
                   "issue" if e["status"]=="unverified" else "undetermined",True,
                   base+"/motion",["causality","visual effect","timing in real recording"],
                   {"edge_status":e["status"]})
        difference=e.get("state_difference")
        if difference:
            # Difference alone is not an intentional design feature.
            record("state_replay_difference",n,"document","issue",False,base+"/state_difference",
                   ["cause","whether design-related","visual appearance"])
    for (n,target,canonical),observations in variants.items():
        unique={v for v,_ in observations if v}
        if len(unique)>1:
            for v,ref in observations:
                record("normalized_link_variant",n,target,"undetermined",True,ref,
                       ["actual visual variant","selection algorithm","probability","author intent"],
                       {"href_hash":v,"canonical_hash":canonical})
    for i,p in enumerate(graph.get("motion_probes",[])):
        if p.get("state_difference"):
            record("state_replay_difference",p["from"],"document","issue",False,
                   "graph.json#/motion_probes/"+str(i)+"/state_difference",
                   ["cause","whether design-related","visual appearance"])
        if p["status"]=="observed":
            record("sampled_"+p["action"]["action"],p["from"],p["action"]["target"],"undetermined",True,
                   "graph.json#/motion_probes/"+str(i),
                   ["causality","continuous motion","capture suitability"])
    scan=graph.get("expanded_scan") or {}
    if scan.get("state_difference"):
        record("state_replay_difference",scan["from"],"document","issue",False,
               "graph.json#/expanded_scan/state_difference",["cause","visual appearance"])
    for i,p in enumerate(scan.get("hover_probes",[])):
        if p["status"]=="observed":
            record("expanded_hover_observation",scan["from"],str(p["candidate_index"]),"undetermined",True,
                   "graph.json#/expanded_scan/hover_probes/"+str(i),
                   ["causality","visual appearance","continuous motion"],
                   {"newly_visible_count":len(p.get("newly_visible_candidates",[]))})
    for i,p in enumerate(scan.get("nested_hover_probes",[])):
        if p["status"]=="observed":
            record("nested_hover_observation",scan["from"],p["target"]["identity_hash"],"undetermined",True,
                   "graph.json#/expanded_scan/nested_hover_probes/"+str(i),
                   ["causality","visual appearance","independent replay"],
                   {"path":p["path"],"newly_visible_count":len(p.get("newly_visible_candidates",[]))})
    for i,p in enumerate(scan.get("fixed_viewport_probes",[])):
        if p.get("post_input_structural_change"):
            record("fixed_viewport_input_change",scan["from"],"document","undetermined",True,
                   "graph.json#/expanded_scan/fixed_viewport_probes/"+str(i),
                   ["causality","independent replay","visual appearance"],
                   {"before_index":p["before_index"],"after_index":p["after_index"],
                    "idle_structural_change":p["idle_structural_change"]})
    for i,viewport in enumerate(scan.get("viewports",[])):
        for j,animation in enumerate(viewport.get("animations") or []):
            if animation["play_state"]=="running" and animation["progress"] is not None:
                target=key([animation["selector"],animation.get("pseudo")])
                record("viewport_animation_sample",scan["from"],target,"undetermined",True,
                       f"graph.json#/expanded_scan/viewports/{i}/animations/{j}",
                       ["trigger","visual appearance","continuous duration"])
    return list(result.values())


def write_log(graph,output,plan=None):
    """Write observed candidate records; the draft plan contains proposed dispositions."""
    items=graph.get("discoveries",[])
    proposed={item["id"]:item for item in (plan or {}).get("discoveries",[])}
    graph_hash=sha256((Path(output)/"graph.json").read_bytes()).hexdigest()
    lines=["# Design Discovery Log", "",
           "探索候補。正式分析・知識化・Capture Plan承認ではない。",
           "",f"Device: {graph['device']}", "",
           "Evidence: graph.json (JSON Pointer references below).",
           "SHA-256: "+graph_hash,
           "", "## 観測範囲と引継ぎ", ""]
    if graph.get("initial_error"):
        lines.append("- 探索開始を確認できなかった。停止理由は `graph.json#/initial_error`。")
    else:
        scope=graph.get("expanded_scan") or {}
        failed=sum(edge.get("status")=="unverified" for edge in graph.get("edges",[]))
        pending=sum(row["remaining"] for row in graph.get("unexpanded",[]))
        not_attemptable=sum(row["status"]!="classified" for node in graph.get("nodes",[])
                            for row in node.get("ui_observations",[]))
        omissions=sum(len(node.get("ui_observation_omissions",[])) for node in graph.get("nodes",[]))
        lines.extend([
            f"- 確定State {len(graph.get('nodes',[]))}件、未確定操作 {failed}件。経路と結果は `graph.json#/nodes` と `graph.json#/edges`。",
            f"- 期限による未実行操作 {pending}件。明細は `graph.json#/unexpanded`。",
            f"- 保護・未分類・状態不一致の候補 {not_attemptable}件、フレーム等の観測省略 {omissions}件。明細は各Stateの `ui_observations` と `ui_observation_omissions`。",
            "- サイト全体のカバレッジは未判定。",
        ])
        if scope:
            lines.append("- Scroll・Hover・Surfaceの観測範囲と未探索領域は `graph.json#/expanded_scan`。")
        if graph.get("active_motion"):
            lines.append("- Motionの実測と未実行範囲は `graph.json#/motion_probes` と `graph.json#/unexpanded_motion`。")
    lines.extend(["", "## Discovery一覧", ""])
    if not items:lines.append("観測に基づく候補なし（未探索・未確認を否定しない）。")
    for item in items:
        lines.extend(["", "## "+item["id"], "", 
                      "- Phenomenon: "+item["phenomenon"],
                      "- State: "+item["state"],
                      "- Engineering: "+item["engineering"],
                      "- Discovery: "+item["discovery"],
                      "- Disposition (draft): "+proposed.get(item["id"],item)["disposition"],
                      "- Proposed tasks: "+", ".join(proposed.get(item["id"],{}).get("task_ids",[])),
                      "- Proposal reason: "+proposed.get(item["id"],{}).get("reason","not generated"),
                      "- Design value: "+item["design_value"],
                      "- Unknown: "+", ".join(item["unknown"]),
                      "- Capture requirement: "+item["capture_requirement"],
                      "", "Evidence:"])
        for evidence in item["evidence"]:
            lines.append("- "+evidence["ref"])
    (Path(output)/"design-discovery-log.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
