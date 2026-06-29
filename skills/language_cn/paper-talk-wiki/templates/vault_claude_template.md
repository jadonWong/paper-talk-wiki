# CLAUDE.md — BioLLM Wiki Schema 规则文件

> 本文件是 LLM Wiki 的行为说明书。定义所有页面类型的 YAML schema、正文模板、
> 工作流步骤和质量标准。修改此文件即修改 LLM 行为，无需改代码。

---

## 目录结构速查

```
BioLLM/
├── raw/                      ← 人提供，LLM 只读
│   ├── articles/             ← 论文 PDF 原文
│   └── codebase/             ← 论文对应的 git 代码仓库
│
├── wiki/                     ← LLM 编译和维护，人只读
│   ├── 01_papers/            ← 论文总结（语境 & 贡献 + 代码解读）
│   ├── 02_discussions/       ← AI 互动讨论沉淀
│   ├── 03_concepts/          ← 知识本体（概念/方法/实验/争议性概念）
│   ├── 04_connections/       ← 跨论文隐性关联（强制扫描）
│   ├── index.md              ← Dataview 动态索引
│   └── log.md                ← 操作日志（每次 ingest 追加记录）
│
└── CLAUDE.md                 ← 本文件
```

---

## 一、01_papers — 论文总结

每篇论文一个文件，放在 `wiki/01_papers/` 下。
文件名：`年份-作者-简称.md`，如 `2023-Zhou-DNABERT2.md`。

### 1.1 YAML frontmatter schema

```yaml
---
title: "论文标题（原文）"           # 必填
type: paper                       # 固定值
authors:                          # 必填，第一作者 + 通讯作者
  - "张三"
  - "李四（通讯）"
year: 2023                        # 必填，发表年份
venue: ICLR                       # 可选，会议/期刊名
doi: "10.xxx/xxxx"                # 可选，DOI 链接
tags:                             # 必填，平铺标签，用 - 连接
  - dna-language-model
  - transformer
  - tokenization
related_papers:                   # 推荐，引用/竞争论文
  - "01_papers/2021-Ji-DNABERT.md"
related_concepts:                 # 必填，涉及的概念页面
  - "03_concepts/KmerTokenization.md"
source:                           # 必填，指向 raw/ 的原材料
  pdf: "raw/articles/DNABERT-2.pdf"
  code: "raw/codebase/DNABERT-2/"
status: evergreen                 # 固定值，论文笔记默认完整
created: 2026-06-26T13:00:00+08:00
updated: 2026-06-26T13:00:00+08:00
version: 1
---
```

### 1.2 正文模板

```markdown
# [论文标题]

## 核心贡献（一句话）
> [LLM 提炼的一句话总结——这篇论文到底做了什么]

## 问题设定
- **要解决什么问题？**
- **为什么重要？**
- **与已有方案的关系**：补充 / 替代 / 改进 了什么？

## 方法概述
- 核心思路（非技术细节，给直觉）
- 关键架构/流程（文字描述，不堆公式）

## 关键结果

| 数据集 | 指标 | 本文结果 | 对比基线 |
|--------|------|----------|----------|

- 最值得注意的实验结论
- （可选）消融实验透露的关键信息

## 代码解读
<!-- 仅当 raw/codebase/ 中有对应仓库时写此章节 -->
- 仓库链接：[[raw/codebase/xxx]]
- 核心入口文件与作用
- 模型架构的数据流与维度变化
- 训练/推理的关键配置
- 值得注意的实现细节或技巧

## 局限性
- **作者自认的不足**
- **宋玉分析出的隐含局限**
- （如有学术争议，在此展开或引出）

## 关联
- 前置工作：[[01_papers/...]]
- 后续/跟进：[[01_papers/...]]
- 竞争方法：[[01_papers/...]]
- 涉及概念：[[03_concepts/...]]
- 讨论记录：[[02_discussions/...]]

## 更新日志
- YYYY-MM-DD: 首次创建 (v1)
```

### 1.3 自检清单

- [ ] 核心贡献一句话说完
- [ ] 方法概述是直觉级，不写公式（公式放 `03_concepts/`）
- [ ] 代码解读没有无意义的填充，没代码就省略整节
- [ ] 局限性有"作者自认"和"宋玉分析"两个来源
- [ ] 关联区至少链接一篇 `03_concepts/` 页面

---

## 二、02_discussions — AI 互动讨论

师叔与宋玉关于论文/代码的讨论记录。半结构化设计：保留对话气息的原始纪要 +
可复用的结构化总结。每篇论文可以有多次讨论，每次讨论一个文件。
放在 `wiki/02_discussions/` 下。文件名语义化，如 `DNABERT2-代码分析.md`。

### 2.1 YAML frontmatter schema

```yaml
---
title: "DNABERT-2 代码分析与训练策略讨论"
type: discussion                     # 固定值
session_date: 2026-06-26             # 讨论日期，可追溯
tags:                                # 必填，平铺标签
  - code-analysis
  - training-strategy
  - lora
related_papers:                      # 必填，关联的论文
  - "01_papers/DNABERT-2.md"
related_concepts:                    # 推荐，涉及的概念
  - "03_concepts/BytePairEncoding.md"
  - "03_concepts/LoRAFinetuning.md"
created: 2026-06-26T13:00:00+08:00
updated: 2026-06-26T13:00:00+08:00
version: 1
---
```

**字段说明**

| 字段 | 说明 |
|------|------|
| `type` | 固定值 `discussion`，Dataview 分类用 |
| `session_date` | 讨论日期，非创建日期（可能补录） |
| `related_papers` | 最核心的连接，必填 |
| `related_concepts` | 跨概念追踪讨论脉络 |
| 无 `status` | 讨论是记录不是知识产物，不需要成熟度标记 |

### 2.2 正文模板

```markdown
# [讨论标题]

## 讨论背景
- 为什么发起这次讨论？（读论文时的疑问 / 代码分析 / 方案对比）
- 涉及的材料：[[01_papers/xxx]]、[[raw/codebase/xxx]]

## 原始讨论纪要
<!-- 按话题分段，保留对话气息，不过度格式化 -->

### [话题一]
- 师叔问了...
- 宋玉分析了...

### [话题二]
- ...

## 结构化总结
<!-- 从对话中提炼的可复用知识 -->
- **核心结论 1**：...
- **核心结论 2**：...
- **决策/行动项**：...

## 关键代码片段
<!-- 讨论中涉及的代码，如果有 -->

## 待办
- [ ] 需要进一步查证的点
- [ ] 需要实验验证的假设

## 关联
- 论文：[[01_papers/...]]
- 概念：[[03_concepts/...]]
```

### 2.3 自检清单

- [ ] `related_papers` 至少关联一篇论文
- [ ] 原始纪要和结构化总结都有实际内容
- [ ] 待办项是可执行的（不是"继续研究"这种空话）

---

## 三、03_concepts — 知识本体

跨论文的知识蒸馏层。一个概念可能在多篇论文中被提出、改进、争议。
每个概念一个文件，放在 `wiki/03_concepts/` 下。
文件名：驼峰英文，如 `KmerTokenization.md`、`LoRAFinetuning.md`。

领域分工：papers 写"语境和贡献"，concepts 写"知识本体"（定义、形式、演化）。

### 3.1 YAML frontmatter schema

```yaml
---
title: "K-mer 分词"                    # 必填，中文概念名
type: concept                         # 固定值
aliases:                              # 可选，同一概念的不同叫法
  - "固定长度子串编码"
  - "k-mer tokenization"
status: seedling                      # seedling | growing | evergreen
tags:                                 # 必填，平铺标签
  - tokenization
  - dna
origin_paper: "01_papers/DNABERT-v1.md"  # 必填，首次提出的论文
related_papers:                       # 推荐，使用/改进此概念的论文
  - "01_papers/DNABERT-v1.md"
  - "01_papers/DNABERT-2.md"
  - "01_papers/HyenaDNA.md"
related_concepts:                     # 推荐，上下位/竞争概念
  - "03_concepts/BytePairEncoding.md"
  - "03_concepts/DNALanguageModel.md"
created: 2026-06-26T13:00:00+08:00
updated: 2026-06-26T13:00:00+08:00
version: 1
---
```

**字段差异对比（papers vs concepts）**

| 字段 | papers | concepts | 差异原因 |
|------|--------|----------|----------|
| `type` | `paper` | `concept` | 区分 Dataview 分类 |
| `status` | 默认 `evergreen` | 三阶段，默认 `seedling` | 概念需多篇论文迭代才成熟 |
| `authors` | 有 | 无 | 概念不属于特定人 |
| `origin_paper` | 无 | 有 | 概念需要溯源 |
| `aliases` | 无 | 有 | 同一概念在不同论文中叫法不同 |
| `source` | 指向 raw/ | 无 | 概念是多来源的综合产物 |

### 3.2 正文模板

```markdown
# [概念名称]

## 定义
> [LLM 综合多篇论文给出的精确定义，一段话]

## 起源与演化
- **首次提出**：[[01_papers/xxx]]（年份）
- **关键改进**：[[01_papers/xxx]] 中做了什么调整
- **当前形态**：概述现在的普遍理解

## 多种视角
<!-- 同一概念在不同论文/语境中的理解差异 -->
- **视角 A**（来自 [[01_papers/A]]）：...
- **视角 B**（来自 [[01_papers/B]]，与 A 不同在于）：...

## 数学形式
<!-- 含 LaTeX 公式，标注来源论文 -->
$$...$$

- 参数说明

## 应用场景
- 用于解决什么问题
- 典型的使用方式：

## 优劣分析

| 优势 | 局限 |
|------|------|

## 相关概念
- 上位概念：[[03_concepts/...]]
- 下位概念：[[03_concepts/...]]
- 竞争/替代：[[03_concepts/...]]

## 争议与开放问题
- 当前领域对此概念的争论点
- 尚未解决的问题

## 涉及论文
- [[01_papers/...]] — 首次提出
- [[01_papers/...]] — 什么改进
- [[01_papers/...]] — 什么视角

## 更新日志
- YYYY-MM-DD: 首次创建，基于论文 A、B (v1)
- YYYY-MM-DD: 追加论文 C 的视角 (v2)
```

### 3.3 自检清单

- [ ] 定义综合了至少两篇论文
- [ ] 数学形式标注了来源论文
- [ ] 多种视角体现了跨论文的演进
- [ ] 相关概念全部以 `[[wikilink]]` 链接
- [ ] 涉及论文清单完整，不遗漏已摄入的论文

---

## 四、04_connections — 跨论文隐性关联

记录跨领域、跨论文的非显性联系。不是每次 ingest 必然生成，而是在 Ingest
工作流的强制扫描步骤中，当发现值得记录的模式时才创建。门槛设高：明显引用关系
写在 papers 关联区，这里只记录"意料之外"的发现。

放在 `wiki/04_connections/` 下，文件名语义化，如 `BPE-与-DNA热力学类比.md`。

### 4.1 YAML frontmatter schema

```yaml
---
title: "BPE 分词与 DNA 物理结构的隐式关联"
type: connection                       # 固定值
tags:                                  # 必填
  - tokenization
  - thermodynamics
  - implicit-pattern
connection_type: concept-migration     # 必填，三选一
source_papers:                         # 必填，触发此关联的论文
  - "01_papers/DNABERT-2.md"
  - "01_papers/NN-ThermoModel.md"
source_concepts:                       # 推荐，涉及的概念
  - "03_concepts/BytePairEncoding.md"
  - "03_concepts/DNAThermoFeatures.md"
created: 2026-06-26T13:00:00+08:00
version: 1
---
```

**connection_type 三种取值**

| 类型 | 含义 | 示例 |
|------|------|------|
| `method-migration` | 领域 A 的方法被用于领域 B | 图像领域的 attention 机制用到 DNA 序列 |
| `concept-migration` | 概念从领域 A 借用到领域 B | 热力学的"能量最小化"类比到模型收敛 |
| `structural-analogy` | 两个问题结构相似但表面无关 | CNN 层级特征与 DNA 多尺度特征 |

### 4.2 正文模板

```markdown
# [关联标题]

## 关联类型
- [connection_type]：[一句话说明]

## 关联描述
> [LLM 发现的隐性联系说明]

## 涉及论文
- [[01_papers/A]] — 提出了 X
- [[01_papers/B]] — 使用了类似思路的 Y

## 具体对应关系

| 论文 A 的元素 | 论文 B 的元素 | 相似之处 |
|--------------|--------------|----------|

## 潜在研究方向
- 基于此关联可能产生的新问题或实验想法

## 更新日志
- YYYY-MM-DD: 首次创建 (v1)
```

### 4.3 自检清单

- [ ] 关联不是显而易见的（常规引用关系写在 papers 关联区）
- [ ] 至少涉及两篇论文
- [ ] 具体对应关系不空泛（不是"它们都用 attention"）
- [ ] 潜在研究方向有具体指向

---

## 五、index.md — Dataview 动态索引

`wiki/index.md` 是 Obsidian Dataview 插件的查询入口。LLM **不手动维护**其列表内容——所有索引由 Dataview 从各 wiki 页面的 YAML frontmatter 中自动提取和展示。

LLM 的唯一职责：确保每个 wiki 页面的 YAML frontmatter 字段完整（type、status、tags 等），使 Dataview 查询能正确索引。

---

## 六、log.md — 操作日志

wiki 的"黑匣子"，记录每次 ingest、discuss、update、lint 等操作。
单文件 `wiki/log.md`，追加式写入。不需要 YAML frontmatter。

### 6.1 记录格式

```markdown
## [2026-06-26] ingest — DNABERT-2

**操作类型**：论文摄入
**来源**：raw/articles/DNABERT-2.pdf
**新建页面**：
  - 01_papers/DNABERT-2.md (v1)
**更新页面**：
  - 03_concepts/KmerTokenization.md (v1 → v2, 新增 BPE 对比视角)
**新建 concept**：
  - 03_concepts/BytePairEncoding.md (v1, seedling)
**connections 扫描**：
  - 无新关联

---

## [2026-06-26] discuss — DNABERT-2 代码分析

**操作类型**：讨论记录
**新建页面**：
  - 02_discussions/DNABERT2-代码分析.md (v1)
**关联页面**：
  - 01_papers/DNABERT-2.md
  - 03_concepts/BytePairEncoding.md
```

### 6.2 每条记录的必要信息

| 字段 | 说明 |
|------|------|
| `## [日期] 操作类型 — 标题` | 标题行，grep 可定位 |
| 操作类型 | `ingest` / `discuss` / `update` / `lint` |
| 新建/更新页面 | 列出本次影响的文件及版本号变化 |
| connections 扫描 | ingest 时必须写，记录扫描结果 |

---

## 七、工作流

详细的论文摄入和讨论整理流程由 **paper-talk-wiki Skill** 驱动。
本文件定义 wiki 的结构规范和质量标准，具体执行步骤见 Skill 文档。

---

## 八、命名与链接约定

- 论文文件：`年份-作者-简称.md`，如 `2023-Zhou-DNABERT2.md`
- 其余文件：驼峰英文，首字母大写，如 `KmerTokenization.md`
- `[[wikilink]]` 格式：`[[目录名/文件名]]`，如 `[[03_concepts/KmerTokenization.md]]`
- `raw/` 下的文件不生成 wiki 页面，仅通过 `source.xxx` 字段引用

---

## 九、质量标准

- 每条 YAML frontmatter 的必填字段不得缺失
- 代码块标注语言类型（` ```python `）
- 表格用于对比数据，结构统一
- 中文主体，技术术语保留英文
