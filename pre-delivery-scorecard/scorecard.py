#!/usr/bin/env python3
"""交付前防误报记分卡: python3 scorecard.py checks.json
checks: [{"item":..,"pass":true/false,"evidence":"实际证据,空=不通过"}]
pass 必须是 JSON 布尔值 true;字符串 "false"/数字 1 等一律按未通过处理。
"""
import sys, json, pathlib
def score(checks):
    rows=[]; got=0
    for c in checks:
        if not isinstance(c,dict):
            rows.append((str(c),"FAIL","检查项不是对象")); continue
        ok=c.get("pass") is True and bool(str(c.get("evidence","")).strip())
        got+=ok; rows.append((c.get("item","?"),"PASS" if ok else "FAIL",c.get("evidence","") or "无证据"))
    pct=round(got/len(checks)*100) if checks else 0
    verdict="可交付" if pct==100 else ("修完FAIL项再交付" if pct>=70 else "不得交付,先补齐")
    return rows,pct,verdict
if __name__=="__main__":
    if len(sys.argv)!=2:
        print("用法: python3 scorecard.py checks.json",file=sys.stderr); sys.exit(2)
    try:
        checks=json.loads(pathlib.Path(sys.argv[1]).read_text())
    except (OSError,json.JSONDecodeError) as e:
        print(f"错误: 读不了检查项文件 {sys.argv[1]}: {e}",file=sys.stderr); sys.exit(2)
    if not isinstance(checks,list):
        print("错误: checks.json 顶层必须是数组 [{item,pass,evidence}, ...]",file=sys.stderr); sys.exit(2)
    rows,pct,verdict=score(checks)
    for i,s,e in rows: print(f"[{s}] {i} | 证据:{e}")
    print(f"得分 {pct}% -> {verdict}")
    sys.exit(0 if pct==100 else 1)
