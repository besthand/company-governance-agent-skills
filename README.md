# Company Governance Agent Skills

用 AI Agent 管理公司的資訊安全工作。這套工具提供 19 個 Skills，協助團隊依照 **ISO/IEC 27001:2022（含 2024 年修訂）** 建立資訊安全管理系統（ISMS），從盤點風險、分派工作到查驗結果，逐步累積稽核所需的紀錄。

舉例來說，開發團隊把一個 Agent 調到新專案時，可以請 AI 比對異動前後的權限，找出應該撤銷的存取權，並安排另一位查驗者確認舊權限已失效。日後接受稽核時，團隊就能從工作紀錄查到誰核准了異動、平台做了哪些變更，以及查驗結果。

[快速開始](#快速開始) · [使用範例](#使用範例) · [ISO 27001 流程對照](#iso-27001-流程對照) · [依工作選擇 Skills](#依工作選擇-skills) · [檢查紀錄與準備稽核](#檢查紀錄與準備稽核)

## 快速開始

### 1. 讓 Agent 載入需要的 Skills

下載並解壓縮[完整專案](https://github.com/besthand/company-governance-agent-skills/archive/refs/heads/main.zip)，或使用 Git 取得檔案。

```bash
git clone https://github.com/besthand/company-governance-agent-skills.git
cd company-governance-agent-skills
```

將 [`company-governance`](company-governance/SKILL.md) 和需要的職務資料夾放進 Agent 平台指定的 Skills 目錄。請複製整個資料夾，保留裡面的腳本、範本與參考文件。每個 Agent 都要先載入 `company-governance`，再依任務選用其他 Skills。

第一次導入時，建議再載入 `ai-ciso-governance` 和 `risk-management`。這三個 Skills 就能協助你界定管理範圍、盤點風險並擬定處理計畫。

### 2. 建立公司專用的治理資料夾

將公司的政策、名冊和稽核紀錄放在獨立且有存取限制的位置。**請勿將公司資料提交到公開的 Skills 專案。**

第一次試用時，可在專案根目錄執行以下 Bash 指令。每次執行都會在專案旁建立一份新的草稿。若已有治理資料夾，請直接使用原本的路徑。

```bash
COMPANY_GOVERNANCE_ROOT="$(mktemp -d "$PWD/../isms-draft.XXXXXXXX")"
export COMPANY_GOVERNANCE_ROOT
cp -R company-governance/assets/governance-template/. "${COMPANY_GOVERNANCE_ROOT:?}/"
echo "$COMPANY_GOVERNANCE_ROOT"
```

在 Agent 平台將 `COMPANY_GOVERNANCE_ROOT` 設為上面輸出的路徑，並確認 Agent 能依職務讀寫該位置。若平台無法設定環境變數，可在任務中明確指定資料夾。日後請持續使用同一份資料。

| 資料夾 | 存放內容 |
|---|---|
| `governance/` | 資安政策、風險評估方法與作業程序 |
| `registers/` | 資產、Agent、供應商、風險清冊和適用性聲明書 |
| `records/` | 授權決策、查驗結果、證據索引、稽核與改善紀錄 |

### 3. 交給 AI 第一個任務

將下列範例改成公司的實際情況，貼給 Agent。初次盤點不需要正式系統的寫入權限。

> 我們經營一項雲端訂閱服務，使用 GitHub 管理程式碼，由 AI Agent 協助開發和部署。請先載入 company-governance、ai-ciso-governance 和 risk-management，讀取指定的治理資料夾。先列出需要我確認的業務範圍、資料類型、服務商及責任分工，再草擬 ISMS 範圍與第一版風險清冊。請標明哪些內容已有依據、哪些仍待確認，暫時不要修改任何平台設定。

拿到草稿後，先確認範圍、負責人和風險評估準則，再請 Agent 擬定處理計畫及適用性聲明書（SoA）。範本中的 Agent 預設為候選狀態，完成能力評測與授權後才能啟用。詳見 [Agent 任用與授權手冊](company-governance/references/agent-operations.md)。

## 使用範例

### 檢查 GitHub 權限

> 請用 capability-discovery 和 platform-integration 盤點目前可讀取的 GitHub 組織與儲存庫。比對核准名冊和實際權限，列出多餘權限、查不到的範圍、證據來源與建議處理人。這次只查詢，不變更權限。

### 安排定期查核與告警

> 請用 governance-automation 和 notification-management 規劃每週備份查核。分開列出備份成功與實際還原測試的證據。若排程漏跑或通知無人回覆，請指定備援管道與接手人。先提供排程草案，等我核准後再啟用。

### 準備 ISO 27001 驗證

> 請用 iso27001-certification-readiness 和 evidence-management 檢查最近一季的治理紀錄。分別列出第一階段要補的文件，以及第二階段可供抽查的營運證據。對缺少或已過期的證據，請列出負責人、期限與複查方式，先不要對外傳送資料。

實際查詢、變更、排程與通知需要平台提供相應的 Connector、MCP 工具或 API 及授權。缺少權限時，Agent 可以先整理缺口、準備操作指引並安排後續查驗。平台管理者仍須設定存取限制、核准流程和日誌保護。

## ISO 27001 流程對照

可從公司目前最需要的工作開始。若要建立完整的 ISMS，則需處理第 4 至 10 章的所有要求。

| 你要完成的工作 | 對應條款 | 可以請 Agent 整理的成果 |
|---|---|---|
| [界定管理範圍](company-governance/references/workflows/establish-isms.md) | 第 4 章　組織處境 | 服務與資料邊界、利害關係人需求、氣候變遷相關性判斷 |
| 分配決策與執行責任 | 第 5 章　領導 | 資安政策草案、職務權限表、須由管理階層決定的事項 |
| 評估風險並選擇控制措施 | 第 6 章　規劃 | 風險清冊、處理計畫、SoA、資安目標與變更計畫 |
| 準備資源與管理文件 | 第 7 章　支援 | 人員訓練紀錄、Agent 能力評測、溝通計畫、文件版本與保存期限 |
| [執行日常控管](company-governance/references/workflows/operate-isms.md) | 第 8 章　運作 | 權限查核、部署紀錄、供應商管理、風險重評與事件處置 |
| [評估成效](company-governance/references/workflows/evaluate-isms.md) | 第 9 章　績效評估 | 監測結果、內部稽核抽樣資料、管理審查議程與待決事項 |
| [追蹤改善](company-governance/references/workflows/improve-isms.md) | 第 10 章　改善 | 缺失原因、矯正措施、負責人、期限及成效複查 |

### 附錄 A 的 93 項控制措施怎麼用？

先依風險、法規與契約決定需要哪些控制措施，再與[附錄 A 控制清單](company-governance/references/iso27001/annex-a-control-registry.yaml)逐項比對。將納入與排除的理由、實施狀態及證據來源記在 [SoA](company-governance/assets/governance-template/registers/soa.yaml)。公司可以增加清單以外的必要控制，無須一律實施全部 93 項。

| 類別 | 常見工作 |
|---|---|
| A.5 組織控制（37 項） | 分離申請與核准職責、管理供應商、處理資安事件 |
| A.6 人員控制（8 項） | 管理人員任用、保密、訓練與離職；另為 Agent 設計資格評測、停權與退役程序 |
| A.7 實體控制（14 項） | 安排門禁抽查、追蹤設備保管、確認雲端服務商的查驗報告涵蓋哪些場地 |
| A.8 技術控制（34 項） | 管理特權、備份與還原、日誌、安全開發及部署 |

AI 可以協調人員與組織工作。真人的聘用、保密及訓練義務仍須依實際情況處理，並與 Agent 的評測紀錄分開保存。

## 依工作選擇 Skills

下表列出各 Skill 最常支援的流程。點選名稱即可查看操作說明。

| Skill | 適合交給它的工作 | 主要對應 |
|---|---|---|
| [company-governance](company-governance/SKILL.md) | 讀取公司政策、確認授權、追溯風險與證據 | 第 4–10 章 |
| [ai-ciso-governance](ai-ciso-governance/SKILL.md) | 統籌 ISMS、分派改善工作、準備管理審查 | 5、6、9.3、10 |
| [ai-organization-governance](ai-organization-governance/SKILL.md) | 設定職責、代理關係及獨立覆核 | 5.3、A.5.2–A.5.4 |
| [risk-management](risk-management/SKILL.md) | 評估風險、選擇控制措施、維護 SoA | 6.1、8.2–8.3 |
| [legal-supplier-compliance](legal-supplier-compliance/SKILL.md) | 追蹤法規、隱私、契約與供應商責任 | 4.2、A.5.19–A.5.23、A.5.31–A.5.34 |
| [ai-agent-lifecycle](ai-agent-lifecycle/SKILL.md) | 辦理 Agent 任用、調職、停權與退役 | A.5.16、A.5.18 |
| [ai-agent-competency](ai-agent-competency/SKILL.md) | 設計職務測試，追蹤人員與 Agent 各自的能力紀錄 | 7.2–7.3、A.6.3 |
| [ai-agent-security](ai-agent-security/SKILL.md) | 審查模型、工具、記憶及資料存取風險 | 8.1、A.5.21、A.8.3 |
| [secure-development](secure-development/SKILL.md) | 追蹤安全需求、程式碼審查、測試與發布 | A.8.25–A.8.33 |
| [infrastructure-security](infrastructure-security/SKILL.md) | 檢查雲端設定、弱點、備份及日誌 | A.8.8–A.8.9、A.8.13–A.8.16 |
| [incident-continuity-management](incident-continuity-management/SKILL.md) | 分級處理事件、安排備援與復原演練 | A.5.24–A.5.30 |
| [capability-discovery](capability-discovery/SKILL.md) | 盤點可用工具、授權範圍與缺口 | 7.1、8.1 |
| [platform-integration](platform-integration/SKILL.md) | 執行已授權的操作，向平台查證實際結果 | 8.1、A.8.32 |
| [governance-automation](governance-automation/SKILL.md) | 規劃週期查核、偵測漏跑、安排補查 | 8.1、9.1 |
| [notification-management](notification-management/SKILL.md) | 管理通報對象、回執與逾時升級 | 7.4、A.6.8 |
| [governance-task-orchestration](governance-task-orchestration/SKILL.md) | 協調跨角色任務、人工接手與複查 | 5.3、8.1、10.2 |
| [evidence-management](evidence-management/SKILL.md) | 查驗證據來源、有效期、完整性與保存方式 | 7.5、9.1、A.5.28 |
| [continuous-assurance](continuous-assurance/SKILL.md) | 定期查核控制成效，追蹤缺失與複測 | 9.1、10.2 |
| [iso27001-certification-readiness](iso27001-certification-readiness/SKILL.md) | 模擬稽核、整理證據索引及追蹤待補項目 | 9.2–9.3、10.2 |

## 檢查紀錄與準備稽核

若要使用離線檢查工具，請在專案根目錄準備 Python 3.12 環境，並在同一個終端機設定好 `COMPANY_GOVERNANCE_ROOT`。第一次使用時，先安裝相依套件，再檢查資料夾結構。

```bash
python -m pip install -r requirements.txt
python company-governance/scripts/validate_governance_repo.py \
  --root "${COMPANY_GOVERNANCE_ROOT:?}" --mode structure
```

剛複製的範本應能通過 `structure`。把指令最後的模式換成 `readiness`，可以找出仍含 `TBD` 或 `TO_BE_CONFIRMED` 的文件。等到有正式核准、營運與查驗紀錄後，再使用 `operational` 檢查風險、控制措施、條款與證據之間的關聯。

如需整理稽核資料，請依[自動化操作手冊](company-governance/references/automation.md)填好任務與通知紀錄，再指定一個位於治理資料夾外、尚未存在的 ZIP 檔名。

```bash
python company-governance/scripts/automation_review.py \
  --root "${COMPANY_GOVERNANCE_ROOT:?}" --index-zip ../internal-review.zip
```

ZIP 內含九個分類的**內部查核索引**，列出文件路徑、控制措施、證據編號與缺口。工具不會複製原始文件或日誌。看到 `GAPS` 時，請先查看第 09 區的 `review.json`，再請 Agent 分派補件或複查工作。

離線檢查只能核對已登錄的資料。最高管理階層仍須作成管理決策，內部稽核須維持客觀與公正。正式驗證由第三方驗證機構執行，通過工具檢查不代表已取得 ISO 27001 證書。
