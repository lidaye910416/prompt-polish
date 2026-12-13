# prompt-polish 修改说明

本文件记录 prompt-polish 插件的版本变化。

插件版本：`0.1.0`　　日期：2026-12-13

---

## v0.1.0

### 一、这次做了什么

首个公开版本。把选定的提示词改写成两种可直接执行的产物。

| 模式 | 入口 | 产物 |
| --- | --- | --- |
| goal | `/prompt-polish:goal` | ≤4000 字符的完成条件串，粘到 Claude Code 的 `/goal` 后面，Claude 自主干到底 |
| flow | `/prompt-polish:flow` | `workflow-spec/v1` YAML 规格，交给 Workflow 编排器扇出多 agent |

### 二、组成

| 文件 | 作用 |
| --- | --- |
| `skills/goal/SKILL.md` | goal 模式的入口与产物骨架 |
| `skills/flow/SKILL.md` | flow 模式的入口与产物骨架 |
| `scripts/check.py` | goal 产物的确定性校验器，纯 stdlib，带 `--selftest`（55 条断言） |
| `scripts/verify-clipboard.py` | 剪贴板回路的验收脚本 |
| `docs/design.md` | 设计规格：外部事实核实、决策记录、契约、验收标准、已知风险 |

### 三、实现上确认过的外部事实

- `/goal` 的 evaluator 只读 transcript，判定依据必须落在对话里能被读到的证据上
- hook 只能改上下文、不能替模型决策
- Workflow 编排器只有 `pipeline` 与 `parallel` 两种组合子

### 四、同市场下的其它插件

本仓库的市场名是 `jasonlee-plugins`，目前包含两个插件：

- **prompt-polish**（本插件，仓库根即插件根）
- **zh-natural**：让 Claude Code 的中文回复更自然

`quota-sentinel`（显示套餐配额并在额度接近耗尽时自动登记恢复提醒）已于 2026-12-13 拆成独立仓库
[lidaye910416/quota-sentinel](https://github.com/lidaye910416/quota-sentinel)，插件 id 是
`quota-sentinel@quota-sentinel`。本仓库的 `marketplace.json` 里不再有它的条目。
