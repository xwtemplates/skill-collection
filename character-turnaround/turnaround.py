#!/usr/bin/env python3
"""角色三视图提示词包: python3 turnaround.py spec.json
spec: {"name":..,"species":..,"colors":..,"prop":..,"style":..,"height_cm":..}
"""
import sys, json, pathlib, math
def build(s):
    base=f"{s['name']}, {s['species']}, {s['colors']}, signature prop: {s['prop']}, {s['style']}, consistent character design, plain light background, full body"
    views={"front":f"{base}, front view, standing straight, arms at sides",
           "side":f"{base}, exact side profile view, standing straight",
           "back":f"{base}, back view, prop visible from behind if wearable",
           "group_scale":f"{base}, standing next to a 170cm human silhouette for scale, character height {s.get('height_cm','?')}cm"}
    neg="different character, outfit change, extra limbs, deformed hands, text, watermark, busy background, style drift"
    out=[f"# {s['name']} 三视图提示词包","## 角色锁定段（每镜复用，勿改字）",base,"## 四视图提示词"]
    out+=[f"### {k}\n{v}\nNegative: {neg}" for k,v in views.items()]
    out+=["## 一致性核对清单","- [ ] 正/侧/背识别道具位置一致","- [ ] 主色与花纹位置三视图一致",
          "- [ ] 头身比三视图一致","- [ ] 关键帧生成时带三视图作参考图","- [ ] 漂移的图重生，不凑合交付"]
    return "\n".join(out)
if __name__=="__main__":
    if len(sys.argv)!=2:
        print("用法: python3 turnaround.py spec.json",file=sys.stderr); sys.exit(2)
    try:
        s=json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
    except (OSError,UnicodeDecodeError,json.JSONDecodeError) as e:
        print(f"错误: 读不了规格文件 {sys.argv[1]}: {e}",file=sys.stderr); sys.exit(2)
    if not isinstance(s,dict):
        print("错误: spec.json 顶层必须是对象 {name,species,colors,prop,style}",file=sys.stderr); sys.exit(2)
    missing=[k for k in ("name","species","colors","prop","style")
             if not (isinstance(s.get(k),str) and s[k].strip())]
    if missing:
        print("错误: 缺字段或非文本 "+"、".join(missing),file=sys.stderr); sys.exit(2)
    h=s.get("height_cm")
    if h is not None and not (isinstance(h,(int,float)) and not isinstance(h,bool)
                              and math.isfinite(h) and 0<h<=300):
        print("错误: height_cm 必须是0-300的正数(厘米),不填则同框比例图高度显示 ?",file=sys.stderr); sys.exit(2)
    print(build(s))
