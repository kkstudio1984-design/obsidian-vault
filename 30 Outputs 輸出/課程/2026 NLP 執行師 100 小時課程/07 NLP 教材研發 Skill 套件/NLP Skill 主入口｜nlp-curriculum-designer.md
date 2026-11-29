---
name: nlp-curriculum-designer
description: >-
  2026 年版 100 小時 NLP 執行師培訓課程專屬教材研發 Skill。依據七份課程總控母文件（MASTER-001～007）與 18 份配套 references/workflows/templates，執行單一 NLP 教學單元的 G-Layer 1–6 研發、12 章節講義、20 維度教案、三人輪替實操、跨視窗 Handoff 與 15 維度獨立 QA 審查。
created: 2026-11-28
updated: 2026-11-29
project: "2026 NLP 執行師 100 小時課程"
tags:
  - skills
  - agent-skill
  - NLP執行師
  - 100小時課程
---


# `nlp-curriculum-designer`｜2026 NLP 執行師 100 小時課程教材研發 Skill

> **唯一真相源（`00_課程總控中心/`）**：所有技術編號、標準譯名、時數預算、安全門檻與治理紅線一律以母文件為準，禁止跨視窗擅自改寫：
> - `MASTER-001`：[01_課程研發憲章.md](../../00_課程總控中心/01_課程研發憲章.md)
> - `MASTER-002`：[02_NLP全技術知識總表.md](../../00_課程總控中心/02_NLP全技術知識總表.md)
> - `MASTER-003`：[03_NLP中英文術語字典.md](../../00_課程總控中心/03_NLP中英文術語字典.md)
> - `MASTER-004`：[04_技術先備順序與100小時總課綱.md](../../00_課程總控中心/04_技術先備順序與100小時總課綱.md)
> - `MASTER-005`：[05_開班執行表與講師RunSheet.md](../../00_課程總控中心/05_開班執行表與講師RunSheet.md)
> - `MASTER-006`：[06_教材編寫與教育培訓評量規範.md](../../00_課程總控中心/06_教材編寫與教育培訓評量規範.md)
> - `MASTER-007`：[07_研發總控中心與版本決策紀錄.md](../../00_課程總控中心/07_研發總控中心與版本決策紀錄.md)
> - 待確認守門表：[08_待光光拍板確認清單.md](../../00_課程總控中心/08_待光光拍板確認清單.md)

---

## 一、套件配套索引（18 檔齊備）

### References（規範查閱）
- [curriculum-philosophy.md](references/curriculum-philosophy.md) — 頂層設計、五大原則、三套維度、七步循環
- [nlp-terminology.md](references/nlp-terminology.md) — 標準譯名規則與八大類禁止混用提醒
- [education-design.md](references/education-design.md) — 12 章節講義、20 維度教案 TD01–TD20、示範與故事規範
- [technical-standards.md](references/technical-standards.md) — SOP 五段外框、三人輪替制度、Level 1–5 督導評量
- [ethics-and-safety.md](references/ethics-and-safety.md) — G0–G6 心理安全門檻、禁止臨床介入、未確認項與 Ego Integrity 守門紅線

### Workflows（標準作業流）
1. [knowledge-research.md](workflows/knowledge-research.md) — G-Layer 1 知識研發與四分級來源追溯
2. [curriculum-design.md](workflows/curriculum-design.md) — 先備檢查、分鐘級節奏與超時縮時設計
3. [lesson-development.md](workflows/lesson-development.md) — G-Layer 2–3 SOP、12 章節講義與 20 維度教案生成
4. [practice-design.md](workflows/practice-design.md) — G-Layer 4–6 三人輪替、督導與生活遷移設計
5. [quality-assurance.md](workflows/quality-assurance.md) — 15 維度獨立 QA 審查（QA01–QA15）與四級問題處置
6. [context-handoff.md](workflows/context-handoff.md) — 跨視窗 Context Pack 啟動與 13 欄位 Handoff 交接

### Templates（標準空白模板）
- [unit-brief.md](templates/unit-brief.md)｜[student-handbook.md](templates/student-handbook.md)｜[trainer-guide.md](templates/trainer-guide.md)｜[technical-sop.md](templates/technical-sop.md)｜[practice-checklist.md](templates/practice-checklist.md)｜[assessment-rubric.md](templates/assessment-rubric.md)｜[handoff.md](templates/handoff.md)

### Validators（自動化驗證工具｜V1.1 標竿回寫新增）
- `validators/validate_nlp_unit.py` — 全自動檢查 YAML frontmatter、全庫唯一檔名、0 截斷、0 頁尾亂碼、0 斷裂 wikilink、12 章講義／20 TD／D06–D12／15 維 QA 完整性，以及分鐘級教案加總誤差 0。

### Golden Samples 標竿示範基準（Batch 0 已建置）
- 標竿總驗收、受控試教包與回寫報告：[[NLP GS-00｜Golden Samples 總驗收、受控試教包與系統回寫報告]]
- 動態進度總控與 Batch 1 藍圖：[[NLP 09｜研發進度動態總控表與 Batch 1 啟動藍圖]]
- 三類標竿範例：`M01-U01`（基礎知識型）、`M04-U01`（微技能技術群）、`M06-U02`（完整技術操作型）。

---

## 二、不可妥協的五大執行紅線
1. **來源四分級與零杜撰**：標明原始教材／一般學派／AI 建議／待查證，絕不編造起源或認證標準。
2. **未確認技術禁止自編 SOP**：`08_待光光拍板確認清單.md` 之 18 項與 `11.08 Ego Integrity` 未獲負責人書面核定前，一律維持 `［待確認］` 且嚴禁編寫完整操作 SOP。
3. **分鐘級精準對齊**：單元教案加總誤差必須為 0 分鐘，且必附超時縮時方案（絕不省略安全同意與狀態回正）。
4. **心理安全優先於進度**：嚴格遵守 G0–G6 門檻，一般課堂禁止創傷治療、記憶重建與臨床介入。
5. **獨立 QA 把關**：任何單元須通過 15 維度獨立 QA（零 Blocker）並附分離式 Handoff 方可標記定稿。


---

## Obsidian 配套筆記總覽
- 回到總覽：[[00 總覽｜2026 NLP 執行師 100 小時培訓課程]]
- References：[[NLP-Ref 01｜課程哲學與頂層研發原則]]｜[[NLP-Ref 02｜中英文術語與禁止混用守則]]｜[[NLP-Ref 03｜教育培訓與教材設計規範]]｜[[NLP-Ref 04｜技術SOP三人輪替與督導標準]]｜[[NLP-Ref 05｜心理安全門檻與未確認技術紅線]]
- Workflows：[[NLP-WF 01｜知識研發與來源查核流程]]｜[[NLP-WF 02｜課綱對齊與分鐘級節奏設計流程]]｜[[NLP-WF 03｜單元講義與教案產製流程]]｜[[NLP-WF 04｜實操練習與督導評量設計流程]]｜[[NLP-WF 05｜15維度獨立品質審查流程]]｜[[NLP-WF 06｜跨視窗啟動包與結束交接流程]]
- Templates：[[NLP-Tpl 01｜單元研發啟動包模板]]｜[[NLP-Tpl 02｜12章節學員正式講義模板]]｜[[NLP-Tpl 03｜20維度講師教案與分鐘表模板]]｜[[NLP-Tpl 04｜NLP技術SOP標準模板]]｜[[NLP-Tpl 05｜三人輪替與觀察者檢核卡模板]]｜[[NLP-Tpl 06｜Level1-5督導評量與15維QA表模板]]｜[[NLP-Tpl 07｜跨視窗Handoff13欄位模板]]
