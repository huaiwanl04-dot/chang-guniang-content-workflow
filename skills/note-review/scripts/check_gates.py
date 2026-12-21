"""Validate independently annotated hard-gate records; not a fact/semantic classifier."""
import json, sys
from pathlib import Path

GATES = ("disclosure", "medical", "facts", "structure_dedup", "integrity")
def check(record):
    errors=[]
    gates=record.get("gates", {})
    for gate in GATES:
        item=gates.get(gate, {})
        if item.get("status") != "pass":
            errors.append(f"{gate}: unresolved")
        if not isinstance(item.get("evidence"), str) or not item["evidence"].strip():
            errors.append(f"{gate}: missing evidence")
    if record.get("mode")=="simulation" and record.get("label")!="内部模拟练习｜人物及体验为模拟内容，非真实亲测":
        errors.append("simulation label missing")
    if record.get("mode") not in ("simulation", "verified_external"):
        errors.append("unknown mode")
    if record.get("history_scope") not in ("checked", "unavailable", "local_edit"):
        errors.append("history scope missing")
    return errors

if __name__=="__main__":
    issues=check(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    print("FAIL: "+"; ".join(issues) if issues else "PASS (annotation completeness only)")
    sys.exit(bool(issues))
