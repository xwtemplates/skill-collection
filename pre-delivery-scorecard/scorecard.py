#!/usr/bin/env python3
"""交付前防误报记分卡: python3 scorecard.py checks.json
checks: [{"item":..,"pass":true/false,"evidence":"实际证据,空=不通过"}]
"""
import sys, json, pathlib
def score(checks):
    rows=[]; got=0
    for c in checks:
        ok=bool(c.get("pass")) and bool(str(c.get("evidence","")).strip())
        got+=ok; rows.append((c.get("item","?"),"PASS" if ok else "FAIL",c.get("evidence","") or "无证据"))
    pct=round(got/len(checks)*100) if checks else 0
    verdict="可交付" if pct==100 else ("修完FAIL项再交付" if pct>=70 else "不得交付,先补齐")
    return rows,pct,verdict
if __name__=="__main__":
    checks=json.loads(pathlib.Path(sys.argv[1]).read_text())
    rows,pct,verdict=score(checks)
    for i,s,e in rows: print(f"[{s}] {i} | 证据:{e}")
    print(f"得分 {pct}% -> {verdict}")
    sys.exit(0 if pct==100 else 1)
