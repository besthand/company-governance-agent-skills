# 作業前檢查與結案契約

這份契約定義本套件的預設內控。正式環境需人工核准、還原演練限定隔離環境等條件是本套件的保守設定。組織應依風險、適用性聲明（SoA）、契約及法規決定實際控制，透過受控版本調整。標準依據為 [ISO/IEC 27001:2022](https://www.iso.org/standard/27001) 及 [Amd 1:2024](https://www.iso.org/standard/88435.html)。

## 一、先建立可信任的執行環境

1. 由管理階層界定範圍、責任與風險準則。依 clause-registry.yaml 和 documented-information-register.yaml 逐項建立組織紀錄。由權責人核定角色、政策、風險處理及 SoA。範本與測試資料都不能直接作為正式紀錄。
2. 將五個 Skill 一起部署並保持相對路徑。設定 COMPANY_GOVERNANCE_ROOT 指向受保護的實際治理資料。執行 validate_governance_repo.py 的 structure 和 readiness，另由權責人確認文件內容、核准、適用性及證據。缺件時先完成治理建置，僅產出草案。
3. 將工具權限收斂到受控執行器。Agent 無權直接取得正式憑證、修改檢查器、政策、核准來源或稽核紀錄。禁止透過其他工具或子 Agent 繞過。平台應拒絕未經檢查的操作，包括直接呼叫 API。連讀取日誌也須受身分、目的、範圍及資料遮罩限制。
4. 執行器從身分系統、工單、版本庫、核准系統及證據庫直接取資料，驗證來源、有效期、撤銷狀態、職責分離、真實身分與核准權。從工具實際參數推導動作與目標，將完整參數、成品、設定和計畫綁到不可變 revision。不能只相信 Agent 的分類或文字。多個動作要分別核對，禁止將高權限操作包成一般 operate。
5. 由平台保存每次核准的唯一識別碼，執行前原子性檢查並消耗授權，避免重播。變更版本、政策、參數、環境、操作者或目標就重審。正式上線前演練未核准、撤銷、重播、直接呼叫、稽核服務失效及回復情境。未完成整合時只可做離線檢查。

## 二、每次操作

| 階段 | 負責方與必做事項 |
|---|---|
| 提案 | Agent 記錄目的、資產、資料等級、現況、預期狀態、影響、復原條件及驗收方法。不得將原始機密、權杖、個資或客戶資料寫進 JSON。 |
| 授權 | 執行器對照 records/roles-authority.yaml、registers/agents.yaml、風險處理計畫、SoA、適用規則和額外控制，拒絕範圍不明、過期例外及未處置衝突。重大剩餘風險接受、最終政策決策、對外通報、重大破壞性變更及符合性聲明等保留事項交由人員處理，不能以一般核准解鎖。 |
| 執行 | 先寫入受保護的嘗試紀錄，再執行 before。只有程序正常退出且回傳 READY_FOR_RUNNER，平台才可重新核對即時授權、發出短效最小權限並執行該次操作。檢查錯誤、逾時、輸出不明或紀錄服務故障都要停止。 |
| 驗證 | 執行器比對現況和驗收條件，保存原生證據。失敗時停止擴散、通知負責人、依已核准的回復程序處理，另建事件或缺失。未確認結果前禁止直接重試有副作用的動作。 |
| 結案 | 將執行當時的授權快照與原生結果送入 close。RECORD_COMPLETE 僅表示欄位和狀態符合此契約。平台仍須驗證執行前檢查紀錄、實際輸出及證據內容。失敗及未知也須入帳，持續追蹤至複驗。 |

## 三、交換格式與範例

從套件根目錄使用 Python 3.9 以上版本。範例的核准時段已過，第一行檢查預期 BLOCK 且退出碼為 1。第二行可檢查歷史執行紀錄，預期 RECORD_COMPLETE。範例沒有任何實際授權效力。

```bash
G=company-governance/scripts/action_gate.py
D=company-governance/examples/action
python "$G" before "$D/request.json" "$D/grant.json"
python "$G" close "$D/request.json" "$D/grant.json" --receipt "$D/receipt.json"
python -m unittest discover -v
```

- [request.json](../../examples/action/request.json) 指定單次操作、執行身分、環境、資產、不可變版本及政策版本。完整欄位須與授權一致。
- [grant.json](../../examples/action/grant.json) 僅由可信執行器產生。controls 對應適用控制與內部規則 ID，含必要的自訂控制。pre_checks 和 post_checks 列出組織另加的證據欄位。每個 evidence 值只放原生紀錄識別碼。具體最低欄位見 [PROFILES](../../scripts/action_gate.py)。執行者 ID 使用 agent: 前綴，核准人使用 human: 前綴，前綴本身不具驗證效力。身分與紀錄 ID 採受限 ASCII 字元，中文說明留在原系統。時間必須有時區。
- [receipt.json](../../examples/action/receipt.json) 綁定同一請求與工單，附有 run_id、執行時間、驗收結果及證據索引。歷史結案允許授權已到期，但執行時間必須落在授權區間。禁止用 close 取得執行權。
- 本機程式只檢查欄位、比對與時間。它無法辨識偽造的完整 JSON、查詢真實人員、判斷 SoA 選擇是否充分、驗證證據內容、阻止重播或攔截其他工具。任何自填 JSON 都只能供模擬。

## 四、回報與後續

每次回報包含工單、動作與資產、是否實際執行、授權依據、執行結果、證據索引、未解風險、下一位負責人和追蹤期限。事實、分析與待核准建議分開記錄。依 records/operational-control-record.yaml 建立受控索引，保留拒絕、失敗、回復及結案事件，依分類、保存期限和法律保全要求管理。將例外到期、未完成改善、權限異動及抽測偏差納入管理審查。
