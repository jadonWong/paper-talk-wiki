---
name: paper-talk-wiki
description: Karpathy 风格的科研论文阅读 Wiki 系统。在 Obsidian 仓库中编译论文笔记、讨论记录、概念提取和跨论文隐性关联。
trigger:
  - mode: on_demand
    description: 师叔显式调用，如"用 paper-talk-wiki 处理这篇论文：xxx.pdf"或"paper-talk-wiki 整理讨论"
---

# paper-talk-wiki Skill

## 前置工具

`notesmd-cli.exe` 已安装于 `C:\Users\admin\.workbuddy\bin\notesmd-cli.exe`。

---

## 一、初始化（init）

### 触发

师叔说 "paper-talk-wiki init" 或 "初始化论文 wiki"。

### 流程

**Step 1: 获取仓库路径**
- 若师叔已指定路径 → 直接用
- 否则询问："请提供 Obsidian 仓库的本地路径"

**Step 2: 注册 vault**
```bash
notesmd-cli add-vault "<path>"
notesmd-cli set-default-vault "<vault-name>"
```
vault-name 取路径最后一段文件夹名。

**Step 3: 结构检测**
扫描目标 vault 根目录，判定规则：
- 存在 `wiki/01_papers/` 且存在 `wiki/03_concepts/` 且存在 `wiki/index.md` → **"已初始化"**
- 以上任一不存在 → **"空白或不完整"**
- 目录不为空但完全不符合 → **"非 wiki vault"**

**Step 4: 分支处理**

**【空白或不完整】**
1. 报告当前缺失项
2. 征得师叔确认后：
   - 创建完整目录结构（`raw/` 含 articles/codebase，`wiki/` 含 01~04 子目录）
   - 从 Skill 内置模板写入 `CLAUDE.md`
   - 写入 `wiki/index.md`（Dataview 查询骨架）
   - 写入 `wiki/log.md`（空日志起点）
3. 若 git 未初始化 → `git init` + `git add .` + `git commit -m "init: paper-talk-wiki 初始化"`
4. 报告初始化完成

**【已初始化】**
统计（仅列文件名，不读取内容）：
- `wiki/01_papers/` 下 .md 文件数 → 论文数
- `wiki/02_discussions/` 下 .md 文件数 → 讨论数
- `wiki/03_concepts/` 下 .md 文件数 → 概念数
- `wiki/04_connections/` 下 .md 文件数 → 关联数

向师叔报告统计结果。不读取任何文件的内容。

**【非 wiki vault】**
提示："该仓库不是 paper-talk-wiki 结构，无法初始化。请使用空白仓库或符合 wiki 结构的仓库。"
终止。

---

## 二、Ingest — 论文摄入

### 触发

师叔说 "用 paper-talk-wiki 处理这篇论文：<论文路径>"，可附加代码路径。
如："用 paper-talk-wiki 处理这篇论文：/path/to/xxx.pdf，代码在 /path/to/repo"

### 流程

**Step 0: 确认 vault 已初始化**
- 若未初始化 → 提示先执行 init，终止

**Step 1: 复制素材**
- 将论文 PDF copy 到 `raw/articles/`
- 若提供代码 → copy 代码目录到 `raw/codebase/<论文简称>/`

**Step 2: 读取规范**
- 从 vault 根目录读取 `CLAUDE.md`，获取所有 YAML schema 和正文模板

**Step 3: 深度阅读论文**
- 提取：元信息（标题、作者、年份、venue）
- 提取：核心贡献（一句话）
- 提取：问题设定与方法概述
- 提取：关键结果（表格化）
- 提取：局限性（作者自认 + 宋玉分析）

**Step 4: 创建论文页面**
- 文件命名：`年份-作者-简称.md`，放入 `wiki/01_papers/`
- 按 CLAUDE.md 1.1 schema + 1.2 模板生成
- 检查是否已存在 → 有则更新（不重复创建）
- 如有代码 → 撰写「代码解读」章节
- 填写 `related_concepts` 字段

**Step 5: 提取/更新概念页面**
- 论文中出现的每个核心概念 → 检查 `wiki/03_concepts/`
- 已有 → 追加新论文到「涉及论文」清单，更新论述（version+1）
- 没有 → 新建文件，驼峰英文命名，status=seedling，标记 origin_paper
- 回填论文页面的 `related_concepts` 字段

**Step 6: 跨论文关联强制扫描**
- 扫描 `wiki/04_connections/` 下所有已有关联条目
- 检查新论文是否触发新关联 → 有则创建 connection 页面
- 无则跳过（在 log 中记录"无新关联"）

**Step 7: 写入操作日志**
- 追加 `wiki/log.md`，记录：
  - 操作类型（ingest）、来源文件
  - 新建/更新页面清单及版本变化
  - connections 扫描结果

**重要**：所有文件读写操作的目标路径以 Obsidian vault（`<vault_root>/`）为基准，不关联当前项目目录。

---

## 三、Discuss — 讨论整理

### 触发

师叔说 "paper-talk-wiki 整理讨论" 或 "把这次讨论记录到 wiki"。

### 流程

**Step 1: 整理对话**
- 回顾本次对话内容
- 提取：讨论话题、关键结论、代码片段、待办项

**Step 2: 生成讨论页面**
- 文件命名：语义化，如 `DNABERT2-代码分析.md`
- 按 CLAUDE.md 2.1 schema + 2.2 模板生成
- 放入 `wiki/02_discussions/`

**Step 3: 建立连接**
- `related_papers` 指向已有论文页面
- `related_concepts` 指向相关概念页面
- 关联区写好 `[[wikilink]]`

**Step 4: 写入操作日志**
- 追加 `wiki/log.md`，记录操作类型（discuss）、新建页面

---

## 四、关键约定

- 所有路径操作以 vault 根目录为基准，使用绝对路径
- 论文 PDF 和代码使用 copy（保留原件）
- 文件命名遵循 CLAUDE.md 第八章规范
- 每次操作后检查是否需要 git commit（师叔确认后执行）
- 必填的 YAML frontmatter 字段不得缺失
