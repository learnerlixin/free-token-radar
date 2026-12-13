#!/usr/bin/env python3
"""Daily source availability and content-change monitor; not a quota scraper."""
import hashlib, json, os, re, time
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
ROOT=Path(__file__).resolve().parents[1]
SOURCE_FILE=ROOT/"data/sources.json"; STATE_FILE=ROOT/"data/monitor-state.json"; REPORT_FILE=ROOT/"reports/latest.md"
class VisibleText(HTMLParser):
    def __init__(self): super().__init__(); self.parts=[]; self.skip=0
    def handle_starttag(self,tag,attrs):
        if tag.lower() in {"script","style","noscript","svg"}: self.skip+=1
    def handle_endtag(self,tag):
        if tag.lower() in {"script","style","noscript","svg"} and self.skip: self.skip-=1
    def handle_data(self,data):
        if not self.skip: self.parts.append(data)
def digest(body,ctype):
    raw=body.decode("utf-8",errors="replace")
    if "html" in ctype.lower():
        p=VisibleText()
        try: p.feed(raw); raw=" ".join(" ".join(p.parts).split())
        except Exception: raw=" ".join(raw.split())
    else: raw=" ".join(raw.split())
    return hashlib.sha256(raw.encode()).hexdigest()
def visible_text(body,ctype):
    raw=body.decode("utf-8",errors="replace")
    if "html" in ctype.lower():
        parser=VisibleText()
        try: parser.feed(raw); raw=" ".join(" ".join(parser.parts).split())
        except Exception: raw=" ".join(raw.split())
    return raw
def extract_candidates(body,ctype):
    text=visible_text(body,ctype)
    terms=re.compile(r"free tier|free quota|rate limit|requests? per minute|tokens? per minute|RPM|TPM|RPD|TPD|credits?|免费额度|免费层级|每分钟|每日请求|赠金",re.I)
    found=[]
    for sentence in re.split(r"(?<=[.!?。！？])\\s+|\\n+",text):
        sentence=" ".join(sentence.split())
        if terms.search(sentence) and 35<=len(sentence)<=360:
            found.append(sentence[:360])
        if len(found)>=5: break
    return found
def check(s):
    req=Request(s["url"],headers={"User-Agent":"FreeTokenRadar-PolicyMonitor/1.0","Accept":"text/html,application/xhtml+xml,application/json;q=0.9,*/*;q=0.8"})
    try:
        with urlopen(req,timeout=20) as r:
            body=r.read(2500001)[:2500000]; ctype=r.headers.get("Content-Type","")
            return {"http_status":r.status,"final_url":r.geturl(),"content_type":ctype,"sha256":digest(body,ctype),"candidate_evidence":extract_candidates(body,ctype),"checked_at":datetime.now(timezone.utc).isoformat()}
    except HTTPError as e: return {"http_status":e.code,"error":f"HTTP {e.code}","checked_at":datetime.now(timezone.utc).isoformat()}
    except (URLError,TimeoutError,OSError) as e: return {"http_status":None,"error":str(e)[:240],"checked_at":datetime.now(timezone.utc).isoformat()}
def main():
    cfg=json.loads(SOURCE_FILE.read_text(encoding="utf-8")); old=json.loads(STATE_FILE.read_text(encoding="utf-8")) if STATE_FILE.exists() else {"sources":{}}
    prev=old.get("sources",{}); state={}; changed=[]; failures=[]; baseline=[]
    for i,s in enumerate(cfg["sources"]):
        n=s["name"]; cur=check(s); before=prev.get(n,{})
        if cur.get("sha256") and before.get("sha256") and cur["sha256"]!=before["sha256"]: changed.append((n,s["url"],before["sha256"],cur["sha256"]))
        elif cur.get("sha256") and not before.get("sha256"): baseline.append(n)
        if not cur.get("sha256"): failures.append((n,s["url"],cur.get("http_status"),cur.get("error","Unknown error")))
        state[n]={**cur,"url":s["url"],"change_detected":bool(cur.get("sha256") and before.get("sha256") and cur["sha256"]!=before["sha256"])}
        if i<len(cfg["sources"])-1: time.sleep(0.8)
    now=datetime.now(timezone.utc).isoformat(); STATE_FILE.parent.mkdir(parents=True,exist_ok=True)
    STATE_FILE.write_text(json.dumps({"schema_version":1,"updated_at":now,"sources":state},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    lines=["# FreeToken Radar - Daily source check","",f"- Checked at (UTC): {now}",f"- Sources: {len(cfg[chr(115)+chr(111)+chr(117)+chr(114)+chr(99)+chr(101)+chr(115)])}",f"- Content changes: {len(changed)}",f"- Access failures: {len(failures)}",f"- New baselines: {len(baseline)}","","IMPORTANT: Content changes are not proof of quota changes. Human review is required. This workflow does not infer or update RPM/TPM/RPD/TPD values.",""]
    if changed:
        lines += ["## Changed sources - review required",""]
        for n,u,a,b in changed:\n            lines += [f"- **{n}** - {u}",f"  - Previous fingerprint: {a[:16]}...",f"  - Current fingerprint: {b[:16]}..."]\n            snippets=state.get(n,{}).get("candidate_evidence",[])\n            if snippets: lines += ["  - Candidate policy excerpts (machine-extracted; verify against source):"]+[f"    - {x}" for x in snippets]
        lines += [""]
    if failures:
        lines += ["## Unreachable sources",""]
        for n,u,status,error in failures: lines += [f"- **{n}** - {u} - HTTP {status or chr(78)+chr(47)+chr(65)} - {error}"]
        lines += [""]
    if baseline: lines += ["## Initial baseline created","",", ".join(baseline),""]
    if not changed and not failures: lines += ["## Result","","No content fingerprint changes or access failures detected. This does not prove all free-tier details are current.",""]
    REPORT_FILE.parent.mkdir(parents=True,exist_ok=True); REPORT_FILE.write_text("\n".join(lines),encoding="utf-8")
    summary={"changed":len(changed),"failures":len(failures),"baseline":len(baseline),"total":len(cfg["sources"])}
    out=os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out,"a",encoding="utf-8") as f:
            for k,v in summary.items(): f.write(f"{k}={v}\n")
    print(json.dumps(summary))
if __name__=="__main__": main()
