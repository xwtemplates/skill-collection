#!/usr/bin/env python3
"""评论区互动涨粉：输入主题，输出真实互动问题、置顶评论与回复节奏，合规拦截。
用法: python3 comment.py --topic "京东年终奖" --count 10
     python3 comment.py --check "扣1抽奖送福利"
"""
import argparse, re, sys

BANNED = ["扣1", "扣一", "评论1", "回复1", "抽奖", "互赞", "互关", "刷量", "买粉", "关注我", "点关注", "私信领", "加微信", "引流"]
# 英文违规互动（大小写不敏感；含连字符/空格变体）
BANNED_EN = [
    ("giveaway", r"\bgiveaways?\b"),
    ("follow-for-follow", r"\bfollow[\s\-]*for[\s\-]*follow\b|\bf4f\b|\bfollow4follow\b"),
    ("like-for-like", r"\blike[\s\-]*for[\s\-]*like\b|\bl4l\b"),
    ("comment 1", r"\b(?:comment|type|drop|reply(?:\s+with)?)\s*[\"\'“”]?\s*1\b"),
    ("follow me/back", r"\bfollow\s+(?:me|back)\b|\bfollow\s+for\s+(?:a\s+)?follow\b"),
    ("free/buy followers", r"\b(?:free|buy|bought|fake)\s+followers?\b|\bbuy\s+(?:likes|views|engagement)\b"),
    ("win prize bait", r"\b(?:like|share|tag|subscribe|follow|comment)\b[^.\n]{0,30}\bto\s+win\b|\bwin\s+(?:a\s+)?prize\b|\bprize\s+draw\b"),
    ("DM bait", r"\b(?:dm|message)\s+me\s+(?:for|to)\b"),
]
QUESTIONS = [
    "你那边{topic}是什么情况？说说你的真实经历",
    "关于{topic}，你最想先弄清哪一件事？",
    "{topic}这件事，你觉得对普通人影响大吗？为什么",
    "你身边有人已经因为{topic}行动了吗？结果怎么样",
    "如果让你给{topic}提一条建议，你会说什么",
    "{topic}里哪个数字最让你意外？我先说我的看法",
    "你去年遇到类似{topic}的情况时是怎么处理的",
    "关于{topic}，你听到的说法和原文一致吗",
    "你觉得{topic}下一步会怎么走？押一个判断",
    "{topic}对你家今年的安排有影响吗？哪方面最明显",
    "你最担心{topic}的哪一点？我评论区逐条回",
    "有没有人把{topic}的账算过？把你的算法发出来对一下",
    "{topic}这事，你站支持还是观望？说说理由",
    "你第一次听说{topic}是什么时候？当时什么反应",
    "如果只能问{topic}一个问题，你会问什么",
    "你觉得媒体报道{topic}时漏了什么关键信息",
    "{topic}和你所在的城市/行业关系大吗",
    "你愿意为{topic}多花时间还是多花钱？为什么",
    "关于{topic}，老一辈和年轻人的看法差在哪",
    "把你的{topic}经验留在这条下面，帮后来的人避坑",
]

def check(text):
    hits = [w for w in BANNED if w in text]
    low = text.lower()
    hits += [label for label, pat in BANNED_EN if re.search(pat, low)]
    return hits

def main():
    p = argparse.ArgumentParser(description="评论区互动涨粉")
    p.add_argument("--topic", default="", help="主题，如 京东年终奖")
    p.add_argument("--count", type=int, default=10, help="问题数 1-20")
    p.add_argument("--check", default="", help="只检查一条互动文案")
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
    n = max(1, min(a.count, 20))
    print(f"# 评论互动：{a.topic}\n\n置顶评论（选1条）：")
    for q in QUESTIONS[:n]:
        print(f"- {q.format(topic=a.topic)}")
    print("\n回复节奏：发布后1小时回前20条（真实回复、追问细节）；"
          "把高质量评论顶上去并在正文补充；24小时汇总评论区新问题做下一条选题。")
    print("合规：禁扣1/comment 1、抽奖/giveaway、互赞互关/follow-for-follow、诱导关注/私信引流；不刷量；不承诺涨粉。")

if __name__ == "__main__":
    main()
