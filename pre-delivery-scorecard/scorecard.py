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
        ev=c.get("evidence")
        ok=c.get("pass") is True and isinstance(ev,str) and bool(ev.strip())
        got+=ok; rows.append((c.get("item","?"),"PASS" if ok else "FAIL",ev if isinstance(ev,str) and ev.strip() else "无证据"))
    pct=got*100//len(checks) if checks else 0  # 向下取整:199/200=99%,不许四舍五入成100%
    verdict="可交付" if checks and got==len(checks) else ("修完FAIL项再交付" if pct>=70 else "不得交付,先补齐")
    return rows,pct,verdict
if __name__=="__main__":
    if len(sys.argv)!=2:
        print("用法: python3 scorecard.py checks.json",file=sys.stderr); sys.exit(2)
    try:
        checks=json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
    except (OSError,UnicodeDecodeError,json.JSONDecodeError) as e:
        print(f"错误: 读不了检查项文件 {sys.argv[1]}: {e}",file=sys.stderr); sys.exit(2)
    if not isinstance(checks,list):
        print("错误: checks.json 顶层必须是数组 [{item,pass,evidence}, ...]",file=sys.stderr); sys.exit(2)
    rows,pct,verdict=score(checks)
    for i,s,e in rows: print(f"[{s}] {i} | 证据:{e}")
    print(f"得分 {pct}% -> {verdict}")
    sys.exit(0 if verdict=="可交付" else 1)
