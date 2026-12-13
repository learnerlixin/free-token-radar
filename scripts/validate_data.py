#!/usr/bin/env python3
import json, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sources=json.loads((root/"data/sources.json").read_text(encoding="utf-8"))["sources"]
doc=json.loads((root/"data/policies.json").read_text(encoding="utf-8"))
errors=[]; ids=set(); names={x["name"] for x in sources}
for p in doc["policy"]:
    if p["id"] in ids: errors.append("duplicate id: "+p["id"])
    ids.add(p["id"])
    if p["name"] not in names: errors.append("policy has no official source: "+p["name"])
    if p["verification"]["status"] not in {"verified","needs_review","unverified"}: errors.append("bad status: "+p["id"])
    for k,v in p["quota"].items():
        if isinstance(v,(int,float)) and v<0: errors.append("negative quota: "+p["id"]+"/"+k)
    if p["verification"]["status"]=="verified" and (not p["evidence"]["source_url"] or not p["evidence"]["excerpt"] or not p["verification"]["verified_at"]): errors.append("verified record missing evidence: "+p["id"])
if len(doc["policy"])!=len(sources): errors.append("policy/source count mismatch")
if errors: print("\n".join(errors)); sys.exit(1)
print(f"Validated {len(doc[chr(112)+chr(111)+chr(108)+chr(105)+chr(99)+chr(121)])} policy records against {len(sources)} official sources.")
