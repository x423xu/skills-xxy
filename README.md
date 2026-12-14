# skills-xxy

从 GitHub 安装的 Codex Skills。所有技能均支持**用户级安装**（跨项目使用）和**项目级安装**（只用于指定项目）。

| 技能 | 用途 | 调用 |
| --- | --- | --- |
| [critical-thinking-debug](skills/critical-thinking-debug/) | 针对已出现的软件故障，核对实际运行证据、验证从执行路径到症状的因果链，并排查竞争解释。 | `$critical-thinking-debug` |
| [paper-method-refiner](skills/paper-method-refiner/) | 分层解读论文方法、模型结构、公式和张量形状；需要时展示 PDF 原图子图。 | `$paper-method-refiner` |
| [serial-policy-optimize](skills/serial-policy-optimize/) | 对策略、算法或配置做串行优化：先约定目标和验收条件，再做基线、排序和实验。 | `$serial-policy-optimize` |
| [worktree-rule](skills/worktree-rule/) | 用 Git worktree 隔离 Agent 的工作，并规范提交、集成、验证和清理。 | `$worktree-rule` |

## 用户级安装

在 **Codex 对话**里任选一条（不是终端命令）：

```text
$skill-installer install https://github.com/x423xu/skills-xxy/tree/main/skills/critical-thinking-debug
$skill-installer install https://github.com/x423xu/skills-xxy/tree/main/skills/paper-method-refiner
$skill-installer install https://github.com/x423xu/skills-xxy/tree/main/skills/serial-policy-optimize
$skill-installer install https://github.com/x423xu/skills-xxy/tree/main/skills/worktree-rule
```

安装器的默认目标是 `$CODEX_HOME/skills/`（默认 `~/.codex/skills/`）。用表中的 `$技能名` 调用。Codex 也可发现手动放在 `~/.agents/skills/` 的用户级技能。若安装目标已有同名目录，安装器会拒绝覆盖；升级前请先处理旧副本。

## 项目级安装

从**目标项目根目录**打开 Codex，在对话里输入（将 URL 最后一段替换为上表的技能名）：

```text
$skill-installer 从 https://github.com/x423xu/skills-xxy/tree/main/skills/paper-method-refiner 安装到当前项目根目录的 .agents/skills/（把该目录的绝对路径传给 --dest，不使用默认用户目录）。
```

验证安装结果为 `<项目根目录>/.agents/skills/<技能名>/SKILL.md`。也可克隆本仓库，再把整个技能目录复制进去，保留其中的 `agents/`、`assets/`、`references/` 或 `scripts/`（如有）。同名技能在两个范围都装了时，以 Codex 实际加载的副本为准；不要假定项目级会自动覆盖用户级。

## 使用示例

### critical-thinking-debug

```text
$critical-thinking-debug 上次升级后，固定用例的输出和基线不同。请核对运行日志、实际执行的代码版本和生效配置，验证差异如何一步步导致这个现象，并排除其他解释。不要改代码。
```

适用于已有具体症状的故障，不用于常规代码审查或设计推演。尽量提供预期结果、实际结果、首次出现问题的版本，以及能对应到同一次运行的日志或产物。证据不足时区分已证实的发现和待验证的假设，不强行给出根因。

### paper-method-refiner

```text
$paper-method-refiner 解读这份 PDF 的模型架构；如果有对应原理图，请展示相关子图。
```

- 项目级安装只在需要落盘时创建项目根的 `.artifacts/.paper-method-refiner/`。从子目录调用也不改变产物位置；纯问答不创建目录。用户级使用临时目录，明确指定导出位置时按请求处理。
- PDF 裁图依赖本机渲染与裁剪能力（如 Poppler 和图片处理库）。不能内联时提供裁好的 PNG。建议忽略 `/.artifacts/.paper-method-refiner/`，不要误提交论文或截图。

### serial-policy-optimize

```text
$serial-policy-optimize 优化当前仓库的批处理配置：在输出一致的前提下，把固定用例的中位耗时降低 20%，最多用 90 分钟。
```

先明确同意目标和验收条件，再开始实验。未指定时限时默认 **4 小时**（含等待确认的时间）；普通对话不会在截止时自动唤醒。实验串行执行，记录基线、每轮结果和最佳已验证方案。实验记录按项目约定存放，不使用论文技能的专用目录。

### worktree-rule

```text
$worktree-rule 在独立 worktree 完成本次改动，验证后按约定集成，并清理这次创建的 worktree。
```

安装只让技能可被调用，不会自动修改项目文件。若希望固定采用该规则，可把 [AGENTS.md 片段](skills/worktree-rule/assets/AGENTS.md.snippet) 加到项目根目录的 `AGENTS.md`。供团队使用时，将项目级技能和指令一起纳入新 worktree 的基线；未提交的技能不会随新 worktree 自动复制，委派前须确认其他 Agent 能读取明确指定的技能副本。此技能需要 Git 仓库；未经授权不创建分支。

如果技能未显示，重新打开 Codex 并检查安装路径。参考：[Codex Skills](https://developers.openai.com/codex/skills)｜[Codex 官方安装器](https://github.com/openai/skills/tree/main/skills/.system/skill-installer)。
