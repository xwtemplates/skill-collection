#!/usr/bin/env python3
"""表情包整套企划体检: python3 plan_check.py plan.json
plan: {"theme":..,"character":..,"items":[{"caption":..,"action":..,"emotion":..}]}
"""
import sys, json, pathlib, re
RISKY=["红领巾","国旗","党徽","军装","警服","品牌logo","商标","名人","二维码","广告"]
def text(v): return v.strip() if isinstance(v,str) else ""
def risky_in(s):
    # 风险词前紧跟否定字(不/未/无/非)视为声明不用,不算违规,如「无广告」
    return [r for r in RISKY if any(
        not (m.start()>0 and s[m.start()-1] in "不未无非")
        for m in re.finditer(re.escape(r),s))]
def check(p):
    f=[]; items=p.get("items",[])
    if not text(p.get("theme")): f.append("缺主题 theme")
    if not text(p.get("character")): f.append("缺角色 character")
    for label,key in (("主题","theme"),("角色","character")):
        for r in risky_in(text(p.get(key))): f.append(f"{label}含风险元素:{r}")
    if not isinstance(items,list): return f+["items 必须是数组"]
    if len(items) not in (8,16,24): f.append(f"张数{len(items)}不在8/16/24档")
    caps=[text(i.get("caption")) if isinstance(i,dict) else "" for i in items]
    filled=[c for c in caps if c]
    if len(set(filled))!=len(filled): f.append("配文重复")
    for i,it in enumerate(items,1):
        if not isinstance(it,dict): f.append(f"第{i}张不是对象"); continue
        if not caps[i-1]: f.append(f"第{i}张缺配文")
        if not text(it.get("action")) or not text(it.get("emotion")): f.append(f"第{i}张缺动作/情绪")
        if len(caps[i-1])>8: f.append(f"第{i}张配文超8字")
        for r in risky_in(" ".join(text(v) for v in it.values())):
            f.append(f"第{i}张含风险元素:{r}")
    return f
if __name__=="__main__":
    if len(sys.argv)!=2:
        print("用法: python3 plan_check.py plan.json",file=sys.stderr); sys.exit(2)
    try:
        p=json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
    except (OSError,UnicodeDecodeError,json.JSONDecodeError) as e:
        print(f"错误: 读不了企划文件 {sys.argv[1]}: {e}",file=sys.stderr); sys.exit(2)
    if not isinstance(p,dict):
        print("错误: plan.json 顶层必须是对象 {theme,character,items}",file=sys.stderr); sys.exit(2)
    f=check(p); print("PASS 整套企划体检通过" if not f else "FAIL\n"+"\n".join("- "+x for x in f))
    sys.exit(0 if not f else 1)
