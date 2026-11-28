---
title: "NLP-WF 03｜單元講義與教案產製流程"
created: 2026-11-28
updated: 2026-11-29
project: "2026 NLP 執行師 100 小時課程"
source: "整理自 MASTER-001～006"
version: "V1.0"
status: "ready"
tags:
  - skills
  - agent-skill
  - NLP執行師
  - nlp-skill/workflows
---

# Workflow 03｜單元講義與教案產製（Lesson Development · G-Layer 2 & 3）

## 觸發時機
在完成 G-Layer 1 知識底稿與課綱時數核對後，正式生成單一教學單元的「學員正式講義」、「技術 SOP」、「20 維度講師教案」與「示範腳本」。

## 執行步驟
1. **檢核守門條件**：若該單元包含 `［待確認］` 技術（特別是 `11.08 Ego Integrity`），**跳過 SOP 撰寫**並僅保留管理占位與待確認提示。
2. **撰寫技術 SOP（G-Layer 2）**：套用 `templates/technical-sop.md`，完整寫出前置安全同意、基線校準、編號步驟、標準引導語、異常分支處理、效果測試與安全收尾。
3. **撰寫 12 章節學員講義（G-Layer 3）**：套用 `templates/student-handbook.md`，確保 Chapter 01–12 齊全、白話轉譯清楚、區分核心必讀／課堂實操／延伸閱讀三層級。
4. **撰寫 20 維度講師教案與示範腳本**：套用 `templates/trainer-guide.md`，補齊 `TD01`～`TD20`、分鐘級時間表、七環節示範腳本與六段式教學故事。
5. **內部一致性自檢**：檢查講義步驟、SOP 編號、講師教案時間與術語字典 100% 一致，無矛盾譯名或超時漏算。
6. **產出交付**：存至對應模組夾 `02_十二大課程模組/Mxx_.../`，交由 Workflow 04 補完實操督導套件。
