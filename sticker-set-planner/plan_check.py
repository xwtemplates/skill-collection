#!/usr/bin/env python3
"""表情包整套企划体检: python3 plan_check.py plan.json
plan: {"theme":..,"character":..,"items":[{"caption":..,"action":..,"emotion":..}]}
"""
import sys, json, pathlib
RISKY=["红领巾","国旗","党徽","军装","警服","品牌logo","商标","名人","二维码","广告"]
def check(p):
    f=[]; items=p.get("items",[])
    if not str(p.get("theme","")).strip(): f.append("缺主题 theme")
    if not str(p.get("character","")).strip(): f.append("缺角色 character")
    if not isinstance(items,list): return f+["items 必须是数组"]
    if len(items) not in (8,16,24): f.append(f"张数{len(items)}不在8/16/24档")
    caps=[str(i.get("caption","")).strip() if isinstance(i,dict) else "" for i in items]
    filled=[c for c in caps if c]
    if len(set(filled))!=len(filled): f.append("配文重复")
    for i,it in enumerate(items,1):
        if not isinstance(it,dict): f.append(f"第{i}张不是对象"); continue
        if not caps[i-1]: f.append(f"第{i}张缺配文")
        if not it.get("action") or not it.get("emotion"): f.append(f"第{i}张缺动作/情绪")
        if len(caps[i-1])>8: f.append(f"第{i}张配文超8字")
        for r in RISKY:
            if r in json.dumps(it,ensure_ascii=False): f.append(f"第{i}张含风险元素:{r}")
    return f
if __name__=="__main__":
    if len(sys.argv)!=2:
        print("用法: python3 plan_check.py plan.json",file=sys.stderr); sys.exit(2)
    try:
        p=json.loads(pathlib.Path(sys.argv[1]).read_text())
    except (OSError,json.JSONDecodeError) as e:
        print(f"错误: 读不了企划文件 {sys.argv[1]}: {e}",file=sys.stderr); sys.exit(2)
    if not isinstance(p,dict):
        print("错误: plan.json 顶层必须是对象 {theme,character,items}",file=sys.stderr); sys.exit(2)
    f=check(p); print("PASS 整套企划体检通过" if not f else "FAIL\n"+"\n".join("- "+x for x in f))
    sys.exit(0 if not f else 1)
