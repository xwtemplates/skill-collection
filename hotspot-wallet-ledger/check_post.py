#!/usr/bin/env python3
"""热点钱包账本稿体检: python3 check_post.py 草稿.txt
禁用词前紧跟否定字(不/未/无/非)的免责说法不算违规,如「不保证收益」「不代办」。
"""
import sys, pathlib, re
BANNED=["保证收益","稳赚","最低价","赶紧","别错过","扣1","抽奖","代办","代抢","100%原创"]
# 必填项须是「标签:内容」式,光堆关键词不算(防一串词蒙混PASS)
REQUIRED=[("来源",r"来源\s*[：:]"),("核查日期",r"核查日期\s*[：:]"),
          ("失效",r"失效\s*[：:]"),("示例",r"示例[^：:\n]{0,4}[：:]"),
          ("AI标识",r"AI\s*标识\s*[：:]")]
def check(text):
    fails=[]
    for b in BANNED:
        for m in re.finditer(re.escape(b),text):
            # 否定免责不违规,但「不得不保证收益」是肯定语气,不许借否定字绕过
            if m.start()>0 and text[m.start()-1] in "不未无非" \
               and not text[:m.start()].endswith(("不得不","无不","非不")):
                continue
            fails.append(f"含禁用词:{b}"); break
    fails+=[f"缺必填项:{name}(须写成「{name}:...」)" for name,pat in REQUIRED
            if not re.search(pat,text)]
    if "差为0" not in text and "为负" not in text and "不划算" not in text:
        fails.append("缺负例(差为0/为负/不划算情形)")
    return fails
if __name__=="__main__":
    if len(sys.argv)!=2:
        print("用法: python3 check_post.py 草稿.txt",file=sys.stderr); sys.exit(2)
    try:
        t=pathlib.Path(sys.argv[1]).read_text(encoding="utf-8-sig")
    except (OSError,UnicodeDecodeError) as e:
        print(f"错误: 读不了草稿 {sys.argv[1]}: {e}",file=sys.stderr); sys.exit(2)
    f=check(t)
    print("PASS 体检通过" if not f else "FAIL\n"+"\n".join("- "+x for x in f))
    sys.exit(0 if not f else 1)
