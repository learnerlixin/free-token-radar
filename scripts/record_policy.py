#!/usr/bin/env python3
"""Record a human-reviewed policy snapshot with an auditable official evidence URL."""
import argparse, json, re
from datetime import datetime, timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; DATA=ROOT/"data/policies.json"; HISTORY=ROOT/"data/history"
QUOTA_FIELDS=("rpm","tpm","rpd","tpd","monthly_tokens","credits")
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--id",required=True); p.add_argument("--status",choices=("verified","needs_review","unverified"),required=True)
    p.add_argument("--evidence-url",required=True); p.add_argument("--excerpt",required=True); p.add_argument("--verified-by",default="human-review")
    p.add_argument("--rpm",type=int); p.add_argument("--tpm",type=int); p.add_argument("--rpd",type=int); p.add_argument("--tpd",type=int); p.add_argument("--monthly-tokens",type=int); p.add_argument("--credits",type=float)
    p.add_argument("--currency"); p.add_argument("--credit-expiry"); p.add_argument("--model-scope"); p.add_argument("--region-scope"); p.add_argument("--account-requirements")
    a=p.parse_args();
    if not re.match(r"^https://",a.evidence_url): p.error("evidence URL must use HTTPS")
    if not a.excerpt.strip(): p.error("evidence excerpt cannot be empty")
    doc=json.loads(DATA.read_text(encoding="utf-8")); item=next((x for x in doc["policy"] if x["id"]==a.id),None)
    if item is None: p.error(f"unknown platform id: {a.id}")
    now=datetime.now(timezone.utc).isoformat();
    for field in QUOTA_FIELDS:
        value=getattr(a,field)
        if value is not None:
            if value<0: p.error(f"{field} cannot be negative")
            item["quota"][field]=value
    for arg,field in (("currency","currency"),("credit_expiry","credit_expiry"),("model_scope","model_scope"),("region_scope","region_scope"),("account_requirements","account_requirements")):
        value=getattr(a,arg)
        if value is not None: item["quota"][field]=value
    item["verification"]={"status":a.status,"verified_at":now if a.status=="verified" else None,"verified_by":a.verified_by if a.status=="verified" else None}
    item["evidence"]={"excerpt":a.excerpt.strip(),"checked_at":now,"source_url":a.evidence_url}
    doc["updated_at"]=now; DATA.write_text(json.dumps(doc,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    HISTORY.mkdir(parents=True,exist_ok=True)
    path=HISTORY/(now[:7]+".jsonl")
    manifest_path=HISTORY/"index.json"
    manifest=json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {"schema_version":1,"files":[]}
    month_file=path.name
    if month_file not in manifest["files"]:
        manifest["files"].append(month_file)
        manifest["files"].sort()
    manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    snapshot={"recorded_at":now,"platform_id":item["id"],"platform_name":item["name"],"verification":item["verification"],"quota":item["quota"],"evidence":item["evidence"]}
    with path.open("a",encoding="utf-8") as f: f.write(json.dumps(snapshot,ensure_ascii=False)+"\n")
    print(f"Recorded {item[chr(110)+chr(97)+chr(109)+chr(101)]}: {path.relative_to(ROOT)}")
if __name__=="__main__": main()
