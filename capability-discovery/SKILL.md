---
name: capability-discovery
description: Discover existing Skills, MCP servers, connectors and approved APIs for an ISMS task. Use before selecting an integration, requesting access or treating a missing tool as a blocker.
---
# 盤點治理工具與權限

先載入 company-governance，讀其 references/automation.md。輸入為任務 ID、條款或控制、目標租戶、環境、資料分類、必要操作與預期證據。未確認正式範圍時只產出盤點草稿。

1. 將工作拆成讀取、變更、核實三種能力。例如 A.5.18 的「比對存取權」、「撤銷舊權限」、「獨立讀回」各有不同授權。
2. 列出本次 Runtime 實際提供的工具與 schema。先找既有 Skill 和可用的 MCP／Connector，再評估官方 API 或受管 CLI。確認來源、版本、維護者、租戶、傳輸與資料用途。Skill 能描述操作不代表平台已連線。
3. 依最小權限、資料邊界、原生日誌、可回復性選擇路徑。只以已授權的唯讀查詢或平台權限模擬器驗證身分、資源與範圍。不得為測試權限而寫入、安裝陌生套件、輸出憑證或擴大授權。成功讀取不證明可寫入。
4. 將結果寫入 records/automation.yaml 的 capabilities。一筆限一個身分、動作與範圍。VERIFIED 須有時效及相符檢查依據。缺權限記 BLOCKED，未測記 UNKNOWN，未提供工具記 UNAVAILABLE。記錄來源引用及替代方案。
5. 對缺口交 governance-task-orchestration 建立工作，列出缺少的操作、最小權限名稱、設定位置、責任人與重測條件；只要求在平台安全設定中綁定。同步完成可用的其他查核。版本、身分或授權改變後重新驗證。

輸出已驗證能力、限制、證據指標及待辦。只將可用路徑交 platform-integration。對依賴人工觀察的控制，改派現場查驗及獨立覆核。
