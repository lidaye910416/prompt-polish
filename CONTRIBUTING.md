# 参与 prompt-polish 开发

## 分支模型

```
feature/xxx  --PR-->  develop  --release PR-->  main
```

| 分支 | 作用 | 谁能推 |
| --- | --- | --- |
| `main` | 已发布的稳定版 | 只能通过 PR（保护规则禁止直推） |
| `develop` | 集成分支，功能分支合到这里 | 可以直推 |
| `feature/*` | 单个功能的开发 | 可以直推 |

日常流程：

1. 从 `develop` 开一个功能分支：`git checkout develop && git checkout -b feature/xxx`
2. 在功能分支上开发、提交
3. 开 PR 合回 `develop`
4. 要发版时，从 `develop` 开 PR 合回 `main`，并打 tag

`main` 的保护规则要求走 PR，但 `required_approving_review_count` 是 0——单人维护时自己开 PR 自己合就行，
GitHub 不把作者自己的 review 计入审批数，要求 1 个审批会直接把仓库卡死。

## 提交信息

用中文写清楚「为什么」，不写「做了什么」——diff 本身已经说了做了什么。

```
fix(goal): 验收锚点改实跑确认 + 按真机制重写 /goal 推迟预警

两轮实测驱动的修正：
- 验收范例里的「输出含 0 failed」是潜伏缺陷：vitest/pytest 全绿都不打零计数字面
- 推迟预警的机制是误传：真机制是 turn 结束时有未退出的本会话后台进程才跳过该轮判定
```

前缀按改动类型选：`feat` / `fix` / `docs` / `chore` / `refactor`。

## 本地验证

改完必须实际跑一遍，不能只看代码：

```bash
# 校验器的自检（55 条断言）
python3 scripts/check.py --selftest

# 剪贴板回路验收（macOS only，依赖 pbcopy）
python3 scripts/verify-clipboard.py

# 插件清单合法性
claude plugin validate --strict .
```

行为级验证要真的跑一遍 `/prompt-polish:goal` 与 `/prompt-polish:flow`，把产物过一遍
`scripts/check.py` 与 `scripts/verify-clipboard.py`——这两步是验收的硬门槛，
产物格式对但跑不通不算数。

## 改 SKILL.md 时的注意事项

两个 SKILL.md 共享一段 15 行的公共约束（见 `docs/design.md` §5），
改其中一份必须同步另一份，否则两份产物会漂。

`docs/design.md` 是设计规格的**唯一真源**。改了 SKILL.md 的骨架或契约，要同步改 design.md，
不要让两份文档各说一套。

## 目录说明

本仓库的**根就是 prompt-polish 插件**——`.claude-plugin/plugin.json` 里写着 `"skills": ["./"]`，
所以 `skills/` 直接被当成本插件的技能目录。市场清单 `.claude-plugin/marketplace.json`
另有一份，声明这个市场里有哪些插件。

同作者的另外两个插件（quota-sentinel、zh-natural）已拆成独立仓库，跟本仓库没有代码关系。
