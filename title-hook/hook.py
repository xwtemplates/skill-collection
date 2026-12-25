#!/usr/bin/env python3
"""爆款标题钩子工坊：输入主题，输出10种结构的标题并做合规拦截。
用法: python3 hook.py --topic "京东年终奖" --audience 打工人
     python3 hook.py --check "保证涨粉10万的标题"
"""
import argparse, re, sys

BANNED = ["保证", "稳赚", "必爆", "包过", "躺赚", "一夜暴富", "刷量", "买粉", "互赞",
          "震惊", "不看后悔", "删前速看", "内幕", "百分百", "绝对"]
# 模板只用疑问/核对式表述，不预设未经核实的事实（无窗口期、隐藏条款、坑数、金额差等断言）；
# 标题里的具体数字/日期/规则必须在正文回原文核实后才可加入，脚本不替使用者编前提。
STRUCTURES = [
    ("数字账", "{topic}：先核对原文里的关键数字"),
    ("疑问钩", "{topic}和{audience}有关吗？先看原文怎么说"),
    ("对比钩", "同样面对{topic}，不同人群的影响可能差在哪"),
    ("时间钩", "{topic}有没有截止时间？先查官方日期再安排"),
    ("避坑钩", "{topic}办理前，先核对容易漏的事项"),
    ("人群钩", "{audience}看{topic}：先确认是否与你有关"),
    ("反常识", "{topic}的规则原文怎么说？逐条核对"),
    ("清单钩", "{topic}怎么办？先查官方要求，再整理清单"),
    ("结果钩", "{topic}落地后可能影响哪些支出？按原文测算"),
    ("原文钩", "{topic}公告原文重点在这几条"),
]
# 未核实事实前提：断言隐藏信息/窗口/坑数/金额差/人群差异的说法，--check 直接拦截，核实后改中性表述
FALSE_PREMISE = ["没明说", "藏着一句", "藏着", "错过要等", "窗口就这几天", "就这几天",
                 "别急着高兴", "这3个坑", "三个坑", "每月能差", "有人多有人少",
                 "规则里藏", "公告里没", "不为人知", "内部消息"]

def check(title):
    hits = [w for w in BANNED if w in title]
    hits += [f"未核实事实前提:{w}" for w in FALSE_PREMISE if w in title]
    if re.search(r"\d+\s*万粉|涨粉\s*\d+", title): hits.append("涨粉数字承诺")
    if len(title) > 38: hits.append(f"超长({len(title)}字>38)")
    return hits

def main():
    p = argparse.ArgumentParser(description="爆款标题钩子工坊")
    p.add_argument("--topic", default="", help="主题，如 京东年终奖")
    p.add_argument("--audience", default="普通人", help="目标人群")
    p.add_argument("--check", default="", help="只检查一条标题是否合规")
    a = p.parse_args()
    if a.check:
        hits = check(a.check)
        print(f"检查：{a.check}\n结果：{'拦截 ' + str(hits) if hits else 'PASS 合规'}")
        sys.exit(2 if hits else 0)
    if not a.topic:
        p.error("需要 --topic 或 --check")
    hits = check(a.topic)
    if hits:
        print(f"合规拦截：主题含禁用词 {hits}"); sys.exit(2)
    print(f"# 标题工坊：{a.topic}（人群：{a.audience}）\n")
    for i, (name, tpl) in enumerate(STRUCTURES, 1):
        t = tpl.format(topic=a.topic, audience=a.audience)
        bad = check(t)
        print(f"{i:2d}. [{name}] {t}  {'⚠'+str(bad) if bad else '✓'}")
    print("\nA/B用法：同一选题发两版（结构不同），48小时比打开率，留赢家结构进模板库。")
    print("合规：模板不预设事实前提；数字/日期/规则回原文核实后才可写进标题；不夸大、不承诺收益/涨粉、AI标识按平台要求。")

if __name__ == "__main__":
    main()
