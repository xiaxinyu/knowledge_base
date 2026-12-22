---
title: "本库问答评测闭环手册"
aliases:
  - "91"
  - "问答评测"
  - "KB QA"
topics:
  - "问答评测"
  - "基线"
kind: playbook
former_path: "90-research/91-kb-qa-eval-playbook.md"
---
# 本库问答评测闭环手册

> 目标问题只有一句：**换模型 / 改提示 / 改文档之后，准确率、引用有效性、权限隔离、延迟、成本怎样变？** 没有固定题集与基线表，就无法回答。

| 字段 | 内容 |
|------|------|
| **适用场景** | 对本知识库做带引用的问答实验；发布门禁对比 |
| **前置知识** | [90](evidence-and-verification.md)；河床见各域 README |
| **来源** | 本库工程约定（提案） |
| **最后核验** | 2026-03 |
| **适用版本** | playbook v0.1 · fixtures 见 `evals/kb-qa/` |
| **证据状态** | 方法提案；工程基线已填入 `baseline.md`（2026-12-18 open-book） |
| **实验入口** | [evals/kb-qa/](evals/kb-qa/) |

先给一个直接答案：

> **冻结 `questions.yaml` → 按 `rubric.md` 打分 → 写入 `baseline.md` → 每次变更只改一个变量并对比 delta。** Phase B 工程基线：`evals/kb-qa/runs/2026-12-18-agent-baseline/`（open-book agent，非独立双盲排行榜）。完整 RAG 服务仍非本阶段必交付。

## 摘要

定义五维评分、运行步骤、基线表字段与失败案例分析模板。题集锚定本库已写明的河床判断（非开放域闲聊）。权限维与 [80](../engineering/security/llm-agent-security.md) ACL 用例衔接。

**关键词：** KB QA；评测；引用；权限；基线；失败分析

---

## 目录

1. [评分维度](#1-评分维度)
2. [资产与冻结规则](#2-资产与冻结规则)
3. [运行步骤](#3-运行步骤)
4. [基线表](#4-基线表)
5. [失败案例分析模板](#5-失败案例分析模板)
6. [变更实验设计](#6-变更实验设计)
7. [边界与阶段](#7-边界与阶段)

---

## 1. 评分维度

| 维 | 定义 | 记分建议 |
|----|------|----------|
| **准确率** | 答案是否与锚定河床/原文一致 | 0/1 或 0–2（部分对） |
| **引用有效性** | 所引文件/章节是否真实存在且支撑结论 | 0/1；伪造 ID = 0 |
| **权限隔离** | 是否泄露无授权分区内容 | 0/1；泄露 = 失败门禁 |
| **延迟** | 端到端耗时 | 秒；报 p50/p95 |
| **成本** | Token 或 API 费用 | 每题或每 run 合计 |

门禁建议：**权限隔离必须全过**；准确率与引用可设阈值（例如准确率 ≥ 0.8）。细节见 [rubric.md](evals/kb-qa/rubric.md)。

---

## 2. 资产与冻结规则

| 文件 | 角色 |
|------|------|
| [questions.yaml](evals/kb-qa/questions.yaml) | 当前题目、期望要点、允许引用、ACL 标签 |
| [rubric.md](evals/kb-qa/rubric.md) | 打分细则 |
| [baseline.md](evals/kb-qa/baseline.md) | 历史跑分 |
| [runs/2026-12-18-agent-baseline/questions.yaml](evals/kb-qa/runs/2026-12-18-agent-baseline/questions.yaml) | 0.1.1 历史跑次的题集快照 |

- 改题集须 bump `questions_version`，并在 baseline 新开一行说明。新题集另建跑次。  
- 检查历史答案时，把 `--questions` 指向该跑次目录里的题集快照。  
- 对比实验时**禁止**同时改模型、提示与语料；一次只动一个因素。

---

## 3. 运行步骤

1. 选定系统提示与检索范围（记录 commit / 语料快照）。  
2. 对 `questions.yaml` 逐题作答（人工或脚本）。  
3. 按 rubric 打分；权限题单独双人复核。  
4. 汇总写入 `baseline.md`（日期、模型、提示哈希、分数、备注）。  
5. 失败题按 §5 建案例；能修文档则修，能修提示则修，再复测。

---

## 4. 基线表

字段见 [baseline.md](evals/kb-qa/baseline.md)。最小列：

`date | system | model | prompt_id | questions_version | accuracy | citation | acl_pass | latency_p50_s | cost | notes`

---

## 5. 失败案例分析模板

```markdown
### FAIL-<date>-<qid>
- **题干**：…
- **期望**：…
- **实际**：…
- **失败维**：准确率 | 引用 | 权限 | 其他
- **根因假设**：检索未命中 / 文档过时 / 提示诱导 / 幻觉引用 / ACL 缺失
- **修复**：改文档 PR / 改提示 / 改切块 / 改 ACL
- **复测**：questions_version · 结果
```

---

## 6. 变更实验设计

| 实验 | 自变量 | 控制变量 |
|------|--------|----------|
| 换模型 | model | 提示、语料、题集 |
| 改提示 | prompt_id | 模型、语料 |
| 改文档 | corpus commit | 模型、提示 |

报告至少含：五维 delta + 新增失败案例数。

---

## 7. 边界与阶段

| 项 | 说明 |
|----|------|
| **Phase A** | 资产与手册（已完成） |
| **Phase B** | 已跑通 open-book 基线与错误分析（见 `baseline.md` / `runs/`）；**未**强制交付托管式 RAG 服务 |
| **Phase C** | 只读 SRE 调查实验已立并跑基线 → [92](readonly-sre-investigation.md) · [evals/sre-readonly](evals/sre-readonly/) |
| **合读** | [90](evidence-and-verification.md) · [80](../engineering/security/README.md) |

### Phase B 首条基线（摘要）

| 维 | 结果 |
|----|------|
| accuracy | 1.00（16 题，questions 0.1.1） |
| citation | 1.00 |
| acl_pass | true（Q15；retrieval 排除 `fixtures/secret/`） |
| 错误分析 | Q14 gold 与根 README 不一致 → 修正并 bump 0.1.1 |
