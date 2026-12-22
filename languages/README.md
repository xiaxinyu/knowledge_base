# 语言

自然语言的字形、语法与学习方法。品牌跨文化译介在 [品牌文化译介](../management/brand-cultural-translation.md)；大语言模型编年在 [大语言模型](../ai/foundations/large-language-models.md)。

学习顺序见 [英语学习路线](../maps/english-learning.md)。旧编号见 [路径表](../maps/paths.md)。

## 教材出版标准

目标：读起来像同一套已过出版社编校的英语教学专论。与下表冲突时，以本表为准。

### 1. 文首脊柱

```text
# 标题（结果导向，初学者一眼懂）
> 题记（1–3 句：张力 / 承诺）
![封面](../assets/<cover-file>)
**图 1 · 〈概念〉：〈读完应能做什么〉**
> **直接答案：** 〈一句可执行口径〉
〈可选一行：口径 / 术语 / 合读〉
## 摘要
**关键词：** …
---
## 目录
---
## 1. …
```

YAML 元数据可以放在标题之前，不打断这条阅读脊柱。默认不加 `## 学习目标`。文首不放公众号链接、账号宣传或放置理由。

配图仍集中在 [assets](./assets/)。文章在子目录中时，图片链接使用相对路径，例如 `../assets/<cover-file>`。

### 2. 两种正文体

| 体 | 适用 | 节内结构 |
|----|------|----------|
| **A · 连续专论** | 字母、介词、句子、时态、动词、日历、词块 | `## N` → 可选 `**本节学什么：**` → 论述 / 表 / 图 |
| **B · 课卡** | *of*、信息包装 | `## N` → `**本节学什么：**` → `#### 讲解` → `#### 核对` |

### 3. 标题与引用

大纲用阿拉伯数字。一篇只有一个 `#`。交叉引用用 `§N`。目录用有序列表。

### 4. 图、例、出处

每张图有连续图注。中英对照用 `英文 — 中文`。英文词条用斜体。出处只放在文末「来源与边界」。

### 5. 校对底线

用法以 Cambridge Grammar、British Council、Oxford Learner's 为准。语源教学钩、字形学和词根史不要混成一句定谳。论述与例句原则上不删。

## 文稿

| 旧编号 | 文章 | 体 |
|--------|------|----|
| 60 | [拉丁字母](./writing-systems/latin-alphabet.md) | A |
| 62 | [希腊字母](./writing-systems/greek-alphabet.md) | A |
| 63 | [句子成分](./grammar/english-sentence-elements.md) | A |
| 67 | [母语动词思维](./grammar/english-native-verb-thinking.md) | A |
| 65 | [非谓语与分词](./grammar/english-nonfinite-participle.md) | A |
| 66 | [十六种时态](./grammar/english-sixteen-tenses.md) | A |
| 61 | [介词](./grammar/english-prepositions.md) | A |
| 68 | [*of* 的关系网络](./grammar/english-of-relation-network.md) | B |
| 69 | [信息包装](./grammar/english-information-packaging.md) | B |
| 64 | [形容词语源](./vocabulary-speaking/english-adjective-etymology.md) | A |
| 70 | [日历名称](./vocabulary-speaking/english-calendar-names.md) | A |
| 71 | [口语词块](./vocabulary-speaking/english-lexical-chunks.md) | A |

## 待写专题

待写专题只保留阅读序，不预先占文件名。

| 阅读序 | 专论 | 先挂哪里 |
|--------|------|----------|
| A | 冠词 / 限定词 | 句子成分、信息包装 |
| B | 主谓一致 | 句子成分 |
| C | 定语从句 | 句子成分 |
| D | 可数 / 不可数与量词 | *of* |
| E | 情态动词 | 句子成分 |
| F | 条件句 | 时态 |
| G | 转述引语 | 时态、动词 |
| H | 标点与口语节奏 | 动词 |
