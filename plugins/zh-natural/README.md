# zh-natural

让 Claude Code 的中文回复更自然。

## 装上有什么变化

- **主循环**：每轮回复都受一份中文文风规则约束 —— 破折号限一处、分号不连用、加粗不超过两处、不挂「风险：无」那种尾巴、中文黑话换正常说法。
- **子 agent**：Task / Workflow 起的子 agent 同样收到这份规则（靠 SubagentStart hook 补齐，output style 的正文只发主循环）。

## 组成

| 文件 | 作用 |
| --- | --- |
| `output-styles/zh-natural.md` | 文风规则正文。4 个好句子做正例，10 条硬规则，一道发出去前的自查 |
| `hooks/hooks.json` | SubagentStart hook，把同一份规则喂给子 agent |
| `scripts/inject_style.py` | 读规则正文并以 `additionalContext` 形式输出。纯本地文本，不调模型 |

规则正文覆盖的毛病来自对 193 条真实中文回复的归类：破折号当语气词（44%）、过度结构化（64%）、中文黑话（26%）、分号连用（24%）、固定尾巴（17%）、半角标点（17%）。

## 安装

```bash
claude plugin marketplace add lidaye910416/prompt-polish
claude plugin install zh-natural@jasonlee-plugins
```

再在 `~/.claude/settings.json` 里启用：

```json
{
  "outputStyle": "zh-natural:zh-natural",
  "language": "简体中文"
}
```

## 已知边界

- `outputStyle` 只影响主循环。子 agent 靠 hook 补，但 hook 只在子 agent 启动那一刻注入一次。
- `--bare` 模式下 output style 不加载，规则完全失效。
- 规则是软约束。同一类毛病在同一个会话里仍可能出现，要看整体分布而不是单条。
- 规则只管「我跟你说的话」。commit message、代码注释、命令行、文件内容不受影响。

## 改规则

编辑 `output-styles/zh-natural.md` 即可，改完重启 Claude Code。
