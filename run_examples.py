#!/usr/bin/env python3
"""一键验证本仓 4 个带脚本 skill 的示例是否真能跑通(算账图卡在独立仓,不在此列)。

用法: python3 run_examples.py
逐个实跑各子目录示例并核对预期退出码与关键输出;全部符合才 exit 0。
注意 pre-delivery-scorecard 示例预期 exit 1(75% 拦截生效),那是设计,不是故障。
纯标准库,离线,不写文件。
"""
import pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent
CASES = [
    # (名称, 命令, 预期exit, 输出须含)
    ("character-turnaround 三视图提示词包",
     ["character-turnaround/turnaround.py", "character-turnaround/示例-spec.json"],
     0, ["角色锁定段", "front", "一致性核对清单"]),
    ("hotspot-wallet-ledger 草稿体检",
     ["hotspot-wallet-ledger/check_post.py", "hotspot-wallet-ledger/示例草稿.txt"],
     0, ["PASS 体检通过"]),
    ("sticker-set-planner 整套企划体检",
     ["sticker-set-planner/plan_check.py", "sticker-set-planner/示例-plan.json"],
     0, ["PASS 整套企划体检通过"]),
    ("pre-delivery-scorecard 记分卡(75%拦截为预期)",
     ["pre-delivery-scorecard/scorecard.py", "pre-delivery-scorecard/示例-checks.json"],
     1, ["得分 75%", "修完FAIL项再交付"]),
]

def main():
    failed = 0
    for name, cmd, want_exit, needles in CASES:
        r = subprocess.run([sys.executable, *cmd], cwd=ROOT,
                           capture_output=True, text=True)
        out = r.stdout + r.stderr
        missing = [n for n in needles if n not in out]
        ok = r.returncode == want_exit and not missing
        print(f"[{'OK' if ok else 'FAIL'}] {name}: exit={r.returncode}"
              f"(预期 {want_exit})" + (f" 缺输出:{missing}" if missing else ""))
        if not ok:
            failed += 1
            print("  --- 实际输出 ---\n" + "\n".join("  " + ln for ln in out.splitlines()[:12]))
    print(f"结果: {len(CASES) - failed}/{len(CASES)} 符合预期")
    return 0 if failed == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
