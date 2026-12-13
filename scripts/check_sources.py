#!/usr/bin/env python3
"""Daily source availability and content-change monitor; not a quota scraper."""
import hashlib, json, os, re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
ROOT=Path(__file__).resolve().parents[1]
SOURCE_FILE=ROOT/"data/sources.json"
STATE_FILE=ROOT/"data/monitor-state.json"
REPORT_FILE=ROOT/"reports/latest.md"
class VisibleText(HTMLParser):
    def __init__(self): super().__init__(); self.parts=[]; self.skip=0
    def handle_starttag(self,tag,attrs):
        if tag.lower() in {"script","style","noscript","svg"}: self.skip+=1
    def handle_endtag(self,tag):
        if tag.lower() in {"script","style","noscript","svg"} and self.skip: self.skip-=1
    def handle_data(self,data):
        if not self.skip: self.parts.append(data)
def visible_text(body,ctype):
    raw=body.decode("utf-8",errors="replace")
    if "html" in ctype.lower():
        parser=VisibleText()
        try: parser.feed(raw); raw=" ".join(" ".join(parser.parts).split())
        except Exception: raw=" ".join(raw.split())
    return raw
def digest(body,ctype):
    return hashlib.sha256(" ".join(visible_text(body,ctype).split()).encode()).hexdigest()
def extract_candidates(body,ctype):
    text=visible_text(body,ctype)
    terms=re.compile(r"free tier|free quota|rate limit|requests? per minute|tokens? per minute|RPM|TPM|RPD|TPD|credits?|免费额度|免费层级|每分钟|每日请求|赠金",re.I)
    found=[]
    for sentence in re.split(r"(?<=[.!?。！？])\s+|\n+",text):
        sentence=" ".join(sentence.split())
        if terms.search(sentence) and 35<=len(sentence)<=360: found.append(sentence[:360])
        if len(found)>=5: break
    return found
def check(source):
    req=Request(source["url"],headers={"User-Agent":"FreeTokenRadar-PolicyMonitor/1.0","Accept":"text/html,application/xhtml+xml,application/json;q=0.9,*/*;q=0.8"})
    try:
        with urlopen(req,timeout=12) as response:
            body=response.read(2500001)[:2500000]; ctype=response.headers.get("Content-Type","")
            return {"http_status":response.status,"final_url":response.geturl(),"content_type":ctype,"sha256":digest(body,ctype),"candidate_evidence":extract_candidates(body,ctype),"checked_at":datetime.now(timezone.utc).isoformat()}
    except HTTPError as exc: return {"http_status":exc.code,"error":f"HTTP {exc.code}","checked_at":datetime.now(timezone.utc).isoformat()}
    except (URLError,TimeoutError,OSError) as exc: return {"http_status":None,"error":str(exc)[:240],"checked_at":datetime.now(timezone.utc).isoformat()}
def main():
    config=json.loads(SOURCE_FILE.read_text(encoding="utf-8"))
    old=json.loads(STATE_FILE.read_text(encoding="utf-8")) if STATE_FILE.exists() else {"sources":{}}
    previous=old.get("sources",{}); state={}; changed=[]; failures=[]; baseline=[]
    with ThreadPoolExecutor(max_workers=5) as pool:
        results=list(pool.map(check,config["sources"]))
    for source,current in zip(config["sources"],results):
        name=source["name"]; before=previous.get(name,{})
        has_change=bool(current.get("sha256") and before.get("sha256") and current["sha256"]!=before["sha256"])
        if has_change: changed.append((name,source["url"],before["sha256"],current["sha256"]))
        elif current.get("sha256") and not before.get("sha256"): baseline.append(name)
        if not current.get("sha256"): failures.append((name,source["url"],current.get("http_status"),current.get("error","Unknown error")))
        state[name]={**current,"url":source["url"],"change_detected":has_change}
    now=datetime.now(timezone.utc).isoformat()
    STATE_FILE.parent.mkdir(parents=True,exist_ok=True)
    STATE_FILE.write_text(json.dumps({"schema_version":1,"updated_at":now,"sources":state},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    lines=["# FreeToken Radar - Daily source check","",f"- Checked at (UTC): {now}",f"- Sources: {len(config['sources'])}",f"- Content changes: {len(changed)}",f"- Access failures: {len(failures)}",f"- New baselines: {len(baseline)}","","IMPORTANT: Content changes are not proof of quota changes. Human review is required. Candidate excerpts are machine-extracted clues only; never treat them as verified quota values.",""]
    if changed:
        lines += ["## Changed sources - review required",""]
        for name,url,before,after in changed:
            lines += [f"- **{name}** - {url}",f"  - Previous fingerprint: {before[:16]}...",f"  - Current fingerprint: {after[:16]}..."]
            snippets=state.get(name,{}).get("candidate_evidence",[])
            if snippets: lines += ["  - Candidate policy excerpts (verify against source):"]+[f"    - {item}" for item in snippets]
        lines += [""]
    candidates=[(name,item["candidate_evidence"]) for name,item in state.items() if item.get("candidate_evidence")]
    if candidates:
        lines += ["## Candidate policy excerpts (not verified)",""]
        for name,snippets in candidates: lines += [f"### {name}"]+[f"- {item}" for item in snippets]+[""]
    if failures:
        lines += ["## Unreachable sources",""]
        for name,url,status,error in failures: lines += [f"- **{name}** - {url} - HTTP {status or 'N/A'} - {error}"]
        lines += [""]
    if baseline: lines += ["## Initial baseline created","",", ".join(baseline),""]
    if not changed and not failures: lines += ["## Result","","No content fingerprint changes or access failures detected. This does not prove free-tier details are current.",""]
    REPORT_FILE.parent.mkdir(parents=True,exist_ok=True)
    REPORT_FILE.write_text("\n".join(lines),encoding="utf-8")
    summary={"changed":len(changed),"failures":len(failures),"baseline":len(baseline),"total":len(config["sources"])}
    output=os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output,"a",encoding="utf-8") as handle:
            for key,value in summary.items(): handle.write(f"{key}={value}\n")
    print(json.dumps(summary,ensure_ascii=False))
if __name__=="__main__": main()
