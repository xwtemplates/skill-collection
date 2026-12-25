#!/usr/bin/env python3
"""爆款标题钩子工坊：输入主题，输出10种结构的标题并做合规拦截。
用法: python3 hook.py --topic "京东年终奖" --audience 打工人
     python3 hook.py --check "保证涨粉10万的标题"
"""
import argparse, re, sys

BANNED = ["保证", "稳赚", "必爆", "包过", "躺赚", "一夜暴富", "刷量", "买粉", "互赞",
          "震惊", "不看后悔", "删前速看", "内幕", "百分百", "绝对"]
STRUCTURES = [
    ("数字账", "{topic}来了，普通人先算这3笔账"),
    ("疑问钩", "{topic}和{audience}有关吗？三个数字看清"),
    ("对比钩", "同样是{topic}，为什么有人多有人少"),
    ("时间钩", "{topic}窗口就这几天，错过要等一年"),
    ("避坑钩", "{topic}别急着高兴，这3个坑先避开"),
    ("人群钩", "{audience}注意：{topic}这条和你钱包有关"),
    ("反常识", "都说{topic}是好事，规则里藏着一句要看清"),
    ("清单钩", "{topic}怎么办？照这份清单一步步来"),
    ("结果钩", "{topic}落地后，{audience}每月能差多少"),
    ("悬念钩", "{topic}公告里没明说的那句话，原文在这"),
]

def check(title):
    hits = [w for w in BANNED if w in title]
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
    print("合规：不夸大、不承诺收益/涨粉、数字必须有原文出处、AI标识按平台要求。")

if __name__ == "__main__":
    main()
