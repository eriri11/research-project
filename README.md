# Research Project · 科研项目初始化与重构

一个用于科研算法项目的 Codex Skill。用 `$research-project` 搭建新项目、整理旧实验，或在换会话后接着迁移代码。

如果项目里已经有十几个版本的训练脚本，却很难说清某个结果用了哪份数据、哪套权重，可以先从**只读检查**开始。

```text
$research-project 从最近一次可信的实验结果出发，找到对应的运行入口、配置、
数据和权重。列出哪些可以复用、哪些需要核验。只在对话中汇报，先不改文件。
```

## 安装

在 Linux 或 macOS 终端执行以下命令，将 Skill 安装到当前用户的 Codex 技能目录。

```bash
SKILL_DIR="${CODEX_HOME:-$HOME/.codex}/skills/research-project"
git clone https://github.com/eriri11/research-project.git "$SKILL_DIR"
```

在 Codex 中打开要处理的项目，输入 `$research-project` 和具体任务。如果技能列表尚未刷新，重新打开 Codex。

如果目标目录已有手动安装的副本，先保留本地修改并核对差异。通过上述命令克隆的副本可用以下命令更新。

```bash
git -C "${CODEX_HOME:-$HOME/.codex}/skills/research-project" pull --ff-only
```

## 常用任务

### 初始化新项目

```text
$research-project 在 ./image-seg 创建一个 PyTorch 图像分割项目。
把训练参数放进配置，用合成数据跑通一次前向推理和 Dice 指标测试。
```

### 重构旧项目

```text
$research-project 把当前项目中的分类任务拆到同级新目录，保留原项目。
先列出迁移方案，等我确认后再实施。优先复用已有特征，
用逐样本预测和汇总指标检查迁移前后的差异。
```

### 继续上次迁移

```text
$research-project 阅读项目规范、实验记录和现有测试，
确认上次验收到了哪一步。从尚未通过的环节继续，避免重复训练。
```

## 实验与版本怎么管理

源码按功能组织，参数放进配置，结果按实验编号记录。根据项目需要选择阶段。下面是一个使用冻结特征的分类项目示例。

```text
PREP-001  预处理数据
└── ENC-001  编码器权重
    └── FEAT-001  特征缓存
        ├── EXP-001  PCA + 线性 SVM
        └── EXP-002  PCA + 逻辑回归
```

两次实验只更换分类器，可以共用同一份特征。若更改了数据划分，需要重新核对训练名单及缓存来源。端到端训练也可以省略独立的特征版本。

- `AGENTS.md` 记录长期协作规则，`README.md` 说明环境和运行入口。
- `docs/experiments.md` 集中维护编号对照表、方法流程图、关键参数与主要结果。
- `scratch/` 存放临时分析，`outputs/` 存放本地运行结果。详细预测、真实数据、密钥和权重默认留在本地。

## 可选：单独运行 Python 脚手架

脚手架仅使用 Python 3 标准库。可先预览，再决定是否创建文件。

```bash
SKILL_DIR="${CODEX_HOME:-$HOME/.codex}/skills/research-project"

# 只预览
python3 "$SKILL_DIR/scripts/scaffold.py" ./image-seg --goal "比较图像分割方法"

# 写入新目录或空目录
python3 "$SKILL_DIR/scripts/scaffold.py" ./image-seg --goal "比较图像分割方法" --apply
```

目录名无法转换成合法 Python 包名时，可追加 `--package image_seg`。脚本会拒绝非空目录和作为目标的软链接。它只创建基础目录、Python 包和文档模板，模型与训练逻辑由 Codex 根据具体任务补充。

## 文件导航

| 文件 | 作用 |
| --- | --- |
| [SKILL.md](SKILL.md) | Codex 选择工作方式与执行步骤的依据 |
| [迁移指南](references/migration.md) | 追溯基线、划定迁移范围、分阶段验收 |
| [实验管理指南](references/experiments.md) | 版本依赖、缓存复用、数据隔离与指标口径 |
| [项目模板](assets/) | 新项目的协作规范、说明文档、实验记录与忽略规则 |
| [脚手架](scripts/scaffold.py) | 预览或创建 Python 项目骨架 |

默认由用户执行 Git 操作。重构时保留原项目，软链接仍能写入源文件，应按只读方式使用。公开仓库前请检查实际提交内容，尤其是配置、日志和示例中的敏感信息。
