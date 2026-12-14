# prompt-polish

把选定的提示词改写成可直接执行的产物。

| 模式 | 入口 | 产物 |
|---|---|---|
| goal | `/prompt-polish:goal` | ≤4000 字符的完成条件串，粘到 `/goal` 后面，Claude 自主干到底 |
| flow | `/prompt-polish:flow` | `workflow-spec/v1` YAML 规格，交给 Workflow 编排器扇出多 agent |

## 安装

```bash
claude plugin marketplace add lidaye910416/prompt-polish
claude plugin install prompt-polish@jasonlee-plugins
```

会话内一条命令（Claude Code 2.1.275+）：

```
/plugin install prompt-polish --marketplace lidaye910416/prompt-polish
```

> macOS only：读写剪贴板用 `pbcopy` / `pbpaste`。

## 同一作者的其他插件

另外两个插件已拆成独立仓库，各有各的市场：

| 插件 | 作用 | 装法 |
|---|---|---|
| **quota-sentinel** | 显示大模型套餐的 5 小时与一周限额，额度接近耗尽时自动登记恢复提醒 | `claude plugin marketplace add lidaye910416/quota-sentinel` 后 `claude plugin install quota-sentinel@quota-sentinel` |
| **zh-natural** | 让 Claude Code 的中文回复更自然 | `claude plugin marketplace add lidaye910416/zh-natural` 后 `claude plugin install zh-natural@zh-natural` |

它们跟本插件没有代码关系，只是作者相同，所以放同一页方便找。

## 用法

复制提示词，然后：

```
/prompt-polish:goal
```

回复「已复制 N 字到剪贴板」后，敲 `/goal` 再 Cmd+V。

也支持带参数和文件：

```
/prompt-polish:goal 把博客的图片都压缩一下
/prompt-polish:goal @~/notes/prompt.md
```

产物进剪贴板，不进对话正文。

## 设计要点

`/goal` 的 evaluator 只能读对话 transcript，不跑命令也不读文件，证据不足时返回 `insufficient evidence in transcript`。所以 goal 模式优化的不是措辞：

1. 每条判据写成 evaluator 能引用来判「没做到」的具体对象
2. 强制主模型把验收命令的原始输出逐字贴进对话
3. 写死轮次上限

flow 模式同理，规格只用线性 `stages`：Workflow 只有 `pipeline`（无 barrier）和 `parallel`（barrier），带 fan-in 的 DAG 不可表达，写了会被静默线性化。

完整设计依据：[`docs/design.md`](docs/design.md)。

## 开发

`check.py` 是唯一有真正逻辑的部分，纯 stdlib：

```bash
python3 scripts/check.py --selftest
```

产物流向验收：

```bash
python3 scripts/verify-clipboard.py goal   # flow 模式换成 flow
```

`PASS` = 剪贴板里是合法产物。goal：幂等标记、六段齐全、≤4000 字符、有轮次上限和 `exit=` 证据 token。flow：幂等标记、核心字段齐、扇出形态二选一到位、`effort` 在枚举内、正文无反引号 / `${` / 反斜杠（flow 产物是裸 YAML，不带围栏）。

本地开发：克隆本仓库后直接改，改完提交并推送，再更新已装的插件：

```bash
git push
claude plugin update prompt-polish@jasonlee-plugins   # 需要重启 Claude Code 才生效
```

装的时候用的是 GitHub 源，所以本机跑的版本就是远端那份。改代码想立刻看到效果，
可以先在本地跑 `scripts/check.py --selftest` 验证产物格式，不必每次都装。

## 参与开发

分支模型是 `main` + `develop`：

```
feature/xxx  --PR-->  develop  --release PR-->  main
```

`main` 是已发布版本，只接受来自 `develop` 的 PR，禁止直推。详细的提交规范、验证命令、
以及改 SKILL.md 时要注意的同步点，看 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可

[MIT](LICENSE)
