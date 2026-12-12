#!/usr/bin/env python3
"""SubagentStart hook：把 output style 的正文注入子 agent。

output style 的正文只发给主循环（Claude Code 内部对 agent 类型有门，
Task / Workflow 起的子 agent 拿不到正文）。子 agent 只能看到那句
「XX output style is active」的提醒，看不到规则本身，等于空指路。

这个脚本读插件自带的 output-styles/zh-natural.md，以 additionalContext
的形式交给子 agent。纯本地文本，不调模型。

Claude Code 2.1.337 的 SubagentStart 输出格式：
    {"hookSpecificOutput": {"hookEventName": "SubagentStart",
                            "additionalContext": "..."}}
"""
from __future__ import annotations

import json
import os
import re
import sys

STYLE = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "output-styles",
    "zh-natural.md",
)


def style_body() -> str:
    try:
        text = open(STYLE, encoding="utf-8").read()
    except OSError:
        return ""
    # 去掉 frontmatter，只留正文
    m = re.match(r"---\n.*?\n---\n", text, re.S)
    return (text[m.end():] if m else text).strip()


def main() -> None:
    body = style_body()
    if not body:
        return
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "SubagentStart",
            "additionalContext": body,
        }
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
