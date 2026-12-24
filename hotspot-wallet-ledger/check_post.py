#!/usr/bin/env python3
"""热点钱包账本稿体检: python3 check_post.py 草稿.txt"""
import sys, pathlib
BANNED=["保证收益","稳赚","最低价","赶紧","别错过","扣1","抽奖","代办","代抢","100%原创"]
REQUIRED=["来源","核查日期","失效","示例","AI"]
def check(text):
    fails=[f"含禁用词:{b}" for b in BANNED if b in text]
    fails+=[f"缺必填项:{r}" for r in REQUIRED if r not in text]
    if "差为0" not in text and "为负" not in text and "不划算" not in text:
        fails.append("缺负例(差为0/为负/不划算情形)")
    return fails
if __name__=="__main__":
    t=pathlib.Path(sys.argv[1]).read_text()
    f=check(t)
    print("PASS 体检通过" if not f else "FAIL\n"+"\n".join("- "+x for x in f))
    sys.exit(0 if not f else 1)
