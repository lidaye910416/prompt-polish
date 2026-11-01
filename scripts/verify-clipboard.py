#!/usr/bin/env python3
"""Assert the clipboard currently holds a valid prompt-polish artifact.

This is the acceptance test for the plugin's output contract: after
/prompt-polish:goal (or :flow) finishes, the polished string — not the reply,
not the raw input — must be sitting in the macOS clipboard, ready to paste.

    /reload-plugins  →  Cmd+C 原文  →  /prompt-polish:goal  →  然后跑这个

    python3 scripts/verify-clipboard.py [goal|flow]

Exit 0 = pass, 1 = fail. Reads the clipboard; never writes it.
"""
import re
import subprocess
import sys

import check  # 同目录；goal 契约只有 check.py 一份真相，这里不抄第二份正则

MODE_MARKERS = {"goal": "mode=goal", "flow": "mode=flow"}

FLOW_FIELDS = ["# workflow-spec/v1", "goal:", "shared_brief:", "stages:", "stop_conditions:"]
EFFORTS = {"low", "medium", "high", "xhigh", "max"}


def clipboard():
    out = subprocess.run(["pbpaste"], capture_output=True, text=True)
    return out.stdout


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "goal"
    if mode not in MODE_MARKERS:
        print(f"用法: {sys.argv[0]} [goal|flow]", file=sys.stderr)
        return 1

    text = clipboard()
    print(f"剪贴板 {len(text)} 字符\n" + "-" * 60)

    failures = []

    marker = MODE_MARKERS[mode]
    if marker not in text:
        failures.append(f"没找到幂等标记「{marker}」——剪贴板里不是润色产物")

    if mode == "goal":
        result = check.check(check.canonicalize(text))
        if result is not None:
            failures.append(result[1])
    else:
        missing = [f for f in FLOW_FIELDS if f not in text]
        if missing:
            failures.append(f"缺字段 {missing}")
        # 扇出形态是 items / items_from 二选一，至少要有一个
        if "items:" not in text and "items_from:" not in text:
            failures.append("缺 items / items_from——没有扇出形态")
        bad = sorted({e for e in re.findall(r"(?m)^\s*effort:\s*(\S+)", text) if e not in EFFORTS})
        if bad:
            failures.append(f"effort 取值不在枚举内：{bad}，只能是 {sorted(EFFORTS)}")
        # 与 SKILL.md §7 的禁令逐字一致：反引号、${、反斜杠。产物是裸 YAML，没有围栏，
        # 所以这里扫全文就是扫正文。
        hits = re.findall(r"`|\$\{|\\", text)
        if hits:
            failures.append(f"产物正文出现禁用字符 {len(hits)} 处（反引号 / ${{ / 反斜杠）——拼进模板字面量会断串或静默变转义")

    if failures:
        print("FAIL")
        for f in failures:
            print(f"  ✗ {f}")
        print("\n剪贴板前 200 字：\n" + text[:200])
        return 1

    print(f"PASS — 剪贴板里是一份合法的 mode={mode} 产物\n")
    print("下一步：敲 /goal（或让 Claude 照规格编译 Workflow 脚本）然后 Cmd+V")
    return 0


if __name__ == "__main__":
    sys.exit(main())
