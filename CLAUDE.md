# Obsidian Vault — AI 協作與卡片盒操作守則（2026/12/19 升級版）

當 Antigravity、Claude Code 或 Codex 在本 vault 內工作時，依以下規則執行。

---

## 一、實際 Vault 架構（6 大中文主區，禁止亂改既有目錄）

```text
00 Inbox 原始資料/   # 收件匣：手機閃念、Web Clipper 剪藏、未拆卡長文
10 Wiki 知識庫/      # 卡片盒金庫：300–500 字原子卡（一卡一觀點＋雙向連結）
20 Skills 方法庫/    # AI Skills、Templates 範本、教學法規範
30 Outputs 輸出/     # 課程研發（NLP 100h、蒲公英月課）、商業專案交付
40 Reviews 複盤/     # Daily 每日晨報／覆盤、Weekly 週報、Archives 封存
90 Index 索引/       # 總覽與主題 MOC 索引
```

> **鐵律**：`30 Outputs 輸出/課程/` 內的既有教材（含 `validate_nlp_unit.py` 驗證檔）**嚴禁擅自搬動或改名**；全庫檔案**只搬不刪**（不要的移入 `_待整理_YYYYMMDD/` 留給光光決定）。

---

## 二、標準 YAML Frontmatter（對齊 Obsidian 原生 Bases）

所有新增或整理後的筆記，頂部統一使用以下標準欄位，讓 `知識總控台.base` 可直接切換看板與表格：

```yaml
---
created: YYYY-MM-DD
domain: AI工具        # 限用 8 選 1：AI工具 / 商業策略 / 教學設計 / NLP心理 / 溝通表達 / 系統架構 / 個人成長 / 營運管理
type: atomic          # 限用：inbox / atomic / source / project / daily
status: evergreen     # 限用：inbox / drafting / evergreen / archived
source: ""            # 原文連結、對話日期、書名或課程來源
rating: 3             # 1–5 顆星（重要度）
tags: []
---
```

---

## 三、四類常見動作規範

### A. 「整理／清掃 Inbox（拆卡規則）」
1. 逐一讀取 `00 Inbox 原始資料/` 內尚未處理的檔案（**原檔只搬不刪**，處理完的原文可標 `status: archived` 或移至 `10 Wiki 知識庫/來源摘要/`）。
2. 擠乾水分，只提煉真正有洞察的觀點，拆成 **300–500 字、一卡一觀點** 的原子卡，寫入 `10 Wiki 知識庫/`。
3. **強制掛雙向連結**：寫入前先搜尋 `10 Wiki 知識庫/` 與 `30 Outputs 輸出/`，用 `[[檔名]]` 連回相關舊卡或課程，並在文末附註「與哪張舊卡互相印證／衝突」。

### B. 「幫我把 X 寫成筆記」
- 閃念／草稿預設放 `00 Inbox 原始資料/`（`type: inbox`, `status: inbox`）。
- 成熟單一觀點直接寫入 `10 Wiki 知識庫/`（`type: atomic`, `status: evergreen`）。
- 寫完直接回報檔案路徑與字數，不在對話裡貼全文。

### C. 「寫每日晨報／覆盤」
- 放在 `40 Reviews 複盤/Daily/YYYY-MM-DD.md`（`type: daily`），重要洞察加上 `[[雙向連結]]` 指向 `10 Wiki 知識庫/`。

### D. Git 同步
- 本 vault 為 git repo（`github.com/kkstudio1984-design/obsidian-vault`）。
- 大量新增或結構調整後，同步 commit 與 push 備份。
