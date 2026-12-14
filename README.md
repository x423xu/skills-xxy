# skills-xxy

这个仓库提供从 GitHub 安装的 Codex Skills。

## paper-method-refiner

按 H / M / L 三层讲解论文方法、模型架构、公式和张量形状。用户提供的 PDF 有对应原理图时，裁切并展示相关子图，不用整页替代。

### 用户级安装（跨项目使用）

在 **Codex 对话**里输入（不是终端命令）：

```text
$skill-installer install https://github.com/x423xu/skills-xxy/tree/main/skills/paper-method-refiner
```

用 `$paper-method-refiner` 调用。默认由安装器写入 `$CODEX_HOME/skills/`（默认 `~/.codex/skills/`）。中间文件和供对话查看的截图保存在系统临时目录，不创建项目 `.artifacts`；若明确指定导出位置则按请求处理。

### 项目级安装（只在一个项目使用）

从目标项目根目录，在 **Codex 对话**里输入：

```text
$skill-installer 从 https://github.com/x423xu/skills-xxy/tree/main/skills/paper-method-refiner 安装到当前项目根目录的 .agents/skills/（请把该绝对目录传给安装器的 --dest，不要使用默认用户目录）。
```

安装结果应为 `<项目根目录>/.agents/skills/paper-method-refiner/SKILL.md`，同时包含 `references/`、`scripts/`。也可下载或克隆仓库后，把 `skills/paper-method-refiner/` 整个文件夹复制到项目的 `.agents/skills/`，无需改技能文件。

只在首次需要生成文件时创建 `<项目根目录>/.artifacts/.paper-method-refiner/`。本技能的临时渲染、裁图、提取文本和明确请求的归档都保存在其中的本次任务目录。从项目子目录调用也使用同一产物根；纯问答不创建目录。建议按项目需求忽略 `/.artifacts/.paper-method-refiner/`，避免误提交论文和截图。

### 调用与注意事项

```text
$paper-method-refiner 解读这份 PDF 的模型架构；如果论文里有对应原理图，请展示相关子图。
```

- 如果同时安装两个范围，以 Codex 实际加载的副本为准；Codex 不合并同名副本，不要假定项目级自动覆盖用户级。
- 如果技能未显示，重新打开 Codex 再检查。若仓库是私有的，安装方须先具备仓库读取权限。
- 基础讲解是指令型工作流；目录辅助脚本使用 Python 3 标准库。PDF 截图依赖宿主的 PDF 渲染和裁图能力（如已安装的 Poppler 和图片处理库）。如果客户端无法内联图片，会提供裁剪后的 PNG，不用整页或页码替代。
- 参考：[Codex Skills](https://developers.openai.com/codex/skills)、[Codex 官方安装器](https://github.com/openai/skills/tree/main/skills/.system/skill-installer)。
