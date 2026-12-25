#!/usr/bin/env python3
"""热点选题涨粉雷达：输入热点，输出可发布的选题角度、时机与48小时复盘表。
用法: python3 radar.py --hotspot "京东2026年终奖公告" --heat 919.6 --niche 职场 --platform 头条
     python3 radar.py --hotspot "东北寒潮全紫" --heat 780.9 --niche 生活 --format json
"""
import argparse, json, sys

BANNED = ["保证涨粉", "稳赚", "包过", "刷量", "互赞", "买粉", "必爆", "躺赚", "内幕消息", "独家爆料"]
ANGLES = [
    ("钱包账", "这件事让普通人多花/少花多少钱？把数字算给读者看", "算账型", ["钱","奖","工资","补贴","公积金","价格","收费","税","社保","房贷","油价","年终奖","收入","支出","费用"]),
    ("生活账", "对日常安排（上班/出行/取暖/过节）有什么直接影响", "实用型", ["寒潮","降温","天气","假期","交通","出行","取暖","过节","春节","春运","供暖"]),
    ("避坑账", "先核对容易漏的事项，逐项说清怎么避", "避坑型", ["政策","消费","办事","申请","缴费","保险","合同","退款","维权","诈骗"]),
    ("对比账", "和去年/和别人比，差在哪、为什么差", "对比型", ["工资","物价","福利","年终奖","补贴","价格","同比","去年"]),
    ("时间账", "先查官方日期/期限，核实后再写窗口期", "时效型", ["截止","确认","申报","试点","通知","公告","期限","到期","报名"]),
    ("人群账", "哪类人最受影响（打工人/灵活就业/有娃家庭/老人）", "人群型", ["灵活就业","打工人","家庭","老人","儿童","学生","退休","育儿","职场"]),
    ("反常识", "规则原文逐条核对，不预设反转结论", "认知型", ["规则","公告","通知","试点","政策","规定","办法","条例"]),
    ("清单账", "照着做就能办完的步骤清单，一步不落", "清单型", ["办事","申请","申报","确认","缴费","报名","办理","材料","流程","保暖","准备"]),
]
TIMING = {"头条": "当日07-09点或18-22点", "抖音": "当日12-13点或19-22点",
          "小红书": "当日20-23点", "公众号": "当日07-08点或21点", "快手": "当日19-22点"}

def check(text):
    return [w for w in BANNED if w in text]

def score(heat, niche, hotspot):
    s = min(heat / 10, 60)
    if any(k in hotspot for k in ["钱", "奖", "工资", "补贴", "公积金", "价格", "收费"]):
        s += 20
    if niche and niche in hotspot:
        s += 10
    if any(k in hotspot for k in ["通知", "公告", "试点", "截止"]):
        s += 10
    return round(min(s, 100), 1)

def main():
    p = argparse.ArgumentParser(description="热点选题涨粉雷达")
    p.add_argument("--hotspot", required=True, help="热点标题，如 京东2026年终奖公告")
    p.add_argument("--heat", type=float, default=100, help="热度值（万），默认100")
    p.add_argument("--niche", default="", help="账号定位，如 职场/生活/育儿")
    p.add_argument("--platform", default="头条", choices=list(TIMING))
    p.add_argument("--angles", type=int, default=5, help="输出角度数 1-8")
    p.add_argument("--format", default="md", choices=["md", "json"])
    a = p.parse_args()
    hits = check(a.hotspot)
    if hits:
        print(f"合规拦截：热点含禁用词 {hits}，请换表述后重试"); sys.exit(2)
    sc = score(a.heat, a.niche, a.hotspot)
    # 按热点/定位的真实信号给每个角度打分排序，不再固定取前N冒充"选角度"
    def angle_score(sig):
        hits = [k for k in sig if k in a.hotspot or (a.niche and k in a.niche)]
        return len(hits) * 10, hits
    scored = []
    for idx, (n, d, t, sig) in enumerate(ANGLES):
        sc_a, hits = angle_score(sig)
        scored.append((sc_a, -idx, n, d, t, hits))
    scored.sort(reverse=True)
    picked = scored[:max(1, min(a.angles, 8))]
    rows = [{"角度": n, "切入点": d, "类型": t, "匹配分": sc_a,
             "入选理由": ("命中信号:" + "/".join(hits)) if hits else "无直接信号，通用备选（靠后）"}
            for sc_a, _neg, n, d, t, hits in picked]
    result = {"热点": a.hotspot, "热度万": a.heat, "选题分": sc,
              "评级": "S 立刻做" if sc >= 80 else "A 今天做" if sc >= 60 else "B 备选" if sc >= 40 else "C 跳过",
              "发布时机": TIMING[a.platform], "角度": rows,
              "复盘48h": ["阅读/展现比（打开率）", "评论数与有效评论占比", "转粉数与转粉率", "哪条角度数据最好，下次同类热点复用"],
              "合规": ["热点事实回原文核实，不编数字", "不洗稿，只借结构", "AI生成内容按平台要求标识", "不承诺涨粉/收益"]}
    if a.format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2)); return
    print(f"# 选题雷达：{a.hotspot}\n热度 {a.heat}万 | 选题分 {sc} | {result['评级']} | 时机 {result['发布时机']}\n")
    print("| 角度 | 类型 | 匹配分 | 入选理由 | 切入点 |"); print("|---|---|---|---|---|")
    for r in rows: print(f"| {r['角度']} | {r['类型']} | {r['匹配分']} | {r['入选理由']} | {r['切入点']} |")
    print("\n48小时复盘："); [print(f"- {x}") for x in result["复盘48h"]]
    print("合规："); [print(f"- {x}") for x in result["合规"]]

if __name__ == "__main__":
    main()
