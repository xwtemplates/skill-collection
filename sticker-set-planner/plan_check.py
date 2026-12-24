#!/usr/bin/env python3
"""表情包整套企划体检: python3 plan_check.py plan.json
plan: {"theme":..,"character":..,"items":[{"caption":..,"action":..,"emotion":..}]}
"""
import sys, json, pathlib
RISKY=["红领巾","国旗","党徽","军装","警服","品牌logo","商标","名人","二维码","广告"]
def check(p):
    f=[]; items=p.get("items",[])
    if len(items) not in (8,16,24): f.append(f"张数{len(items)}不在8/16/24档")
    caps=[i.get("caption","") for i in items]
    if len(set(caps))!=len(caps): f.append("配文重复")
    for i,it in enumerate(items,1):
        if not it.get("action") or not it.get("emotion"): f.append(f"第{i}张缺动作/情绪")
        if len(it.get("caption",""))>8: f.append(f"第{i}张配文超8字")
        for r in RISKY:
            if r in json.dumps(it,ensure_ascii=False): f.append(f"第{i}张含风险元素:{r}")
    return f
if __name__=="__main__":
    p=json.loads(pathlib.Path(sys.argv[1]).read_text())
    f=check(p); print("PASS 整套企划体检通过" if not f else "FAIL\n"+"\n".join("- "+x for x in f))
    sys.exit(0 if not f else 1)
