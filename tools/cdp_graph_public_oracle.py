"""Score named published examples after exploration. Never imported by the explorer."""
import argparse
import json
from pathlib import Path
from web_state_graph import digest

ORACLES={
    "apg-tabs":("tab",["tabpanel-1","tabpanel-2","tabpanel-3","tabpanel-4"],False),
    "apg-disclosure":("controlled_disclosure",
                      ["details-symphonic-structure","details-folk-futures","details-playful-dissonance"],True),
    "uswds-accordion":("controlled_disclosure",["a1","a2","a3","a4","a5"],False),
    "govuk-accordion":("controlled_disclosure",
                       ["accordion-default-content-"+str(i) for i in range(1,5)],False),
}


def score(graph,site):
    kind,panels,protected=ORACLES[site]
    results={}
    for panel in panels:
        panel_hash=digest(panel)
        observations=[r for n in graph["nodes"] for r in n.get("ui_observations",[])
                      if r["kind"]==kind and r["panel_id_hash"]==panel_hash]
        edges=[e for e in graph["edges"] if (e["action"].get("ui") or {}).get("panel_id_hash")==panel_hash]
        confirmed=[e for e in edges if e.get("to") and (e.get("interaction") or {}).get("effect_verified")]
        results[panel]={"observed":bool(observations),"expected_protected":protected,
                        "protected":bool(observations) and all(r["status"]=="protected_control" for r in observations),
                        "attempts":len(edges),"confirmed":len(confirmed),
                        "confirmed_after_replay":sum(bool(e["replay_steps"]) for e in confirmed)}
    return {"graph_status":graph["status"],"root_error":graph.get("initial_error"),
            "panels":results,"graph_frontier_exhausted":graph.get("frontier_exhausted")}


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--site",choices=tuple(ORACLES),required=True)
    parser.add_argument("--root",type=Path,required=True)
    args=parser.parse_args()
    results={variant:score(json.loads((args.root/variant/"graph.json").read_text()),args.site)
             for variant in ("before","after")}
    (args.root/"oracle.json").write_text(json.dumps(results,indent=2),encoding="utf-8")
