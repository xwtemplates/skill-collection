#!/usr/bin/env python3
"""角色三视图提示词包: python3 turnaround.py spec.json
spec: {"name":..,"species":..,"colors":..,"prop":..,"style":..,"height_cm":..}
"""
import sys, json, pathlib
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
    s=json.loads(pathlib.Path(sys.argv[1]).read_text())
    for k in ("name","species","colors","prop","style"):
        assert s.get(k), f"缺字段 {k}"
    print(build(s))
