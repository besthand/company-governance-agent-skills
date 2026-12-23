# 從工具盤點到驗證準備

先讀 [Agent 操作手冊](agent-operations.md)。本流程在既有的職務、平台授權、風險及證據要求之上運作。執行前確認公司、受驗範圍、任務目的及可用的工具。無正式資料時只做規劃及隔離演練。

## 快速開始

從 Skill Pack 根目錄執行。使用已安裝 requirements.txt 的 Python 環境。

```bash
# 無需連線的隔離演練，不寫入正式資料
python -m unittest tests.test_automation -v

# 對已獲授權的正式快照執行唯讀檢查
python company-governance/scripts/automation_review.py --root "${COMPANY_GOVERNANCE_ROOT:?}"

# 可選。輸出到正式資料夾之外一個尚未存在的檔案
python company-governance/scripts/automation_review.py --root "${COMPANY_GOVERNANCE_ROOT:?}" --index-zip ../internal-review.zip
```

使用可信、不可變的快照。命令不連線、不安裝工具、不排程、不發送通知、不修改正式紀錄。仍須由平台執行授權、身分驗證、決策消耗及操作後讀回。將測試、草稿與正式證據分開，禁止以範例值代替核准。

## 跨 Skill 交接

| 事件 | Skill | 應交付 |
|---|---|---|
| 進入新租戶、工具或權限變更 | capability-discovery | 能力及限制，未獲授權工作的具體缺口 |
| 決定改動或查核平台 | platform-integration | 操作前授權、原生結果、實際讀回紀錄 |
| 週期工作或事件觸發 | governance-automation | 平台排程、獨立心跳及逾時處理 |
| 異常或待接手事項 | notification-management | 核准對象、通報、回執及備援事件 |
| 跨人員、代理或平台工作 | governance-task-orchestration | 任務、前置條件、責任與驗收結果 |
| 模擬稽核或驗證準備 | iso27001-certification-readiness | 內部核對索引、待辦、複測及揭露清單 |

舊版治理庫只需把範本的 records/automation.yaml 加入受控資料，按下列欄位擴充既有 operations 與 evidence，保留原歷史。原本 operational 檢查可獨立使用。新增的 automation_review.py 同時執行 operational 及自動化檢查。

## 紀錄範例

以下為虛構且過期的互相關聯片段。治理庫記錄當期快照，原始歷史保存在受控平台。records/automation.yaml 的 document_control 須按操作手冊完成核准。各集合均使用唯一字串 id，時間需含時區。至少要有一筆工作，純人工流程可保留空的 capabilities 和 schedules。無通知需求可保留空的 notifications。

```yaml
capabilities:
  - id: C1
    connector: managed-iam
    actor: agent:ops
    identity: machine/ops
    release: bundle-17
    action: inspect
    resource: service-A
    environment: sandbox
    classification: internal
    status: VERIFIED
    check_ref: demo:scope-check
    issued_at: 2020-01-03T00:00:00Z
    expires_at: 2020-02-01T00:00:00Z
schedules:
  - id: J1
    owner: Founder
    capability: C1
    trigger: role-change
    status: ENABLED
    job_ref: demo:job-1
    watchdog_ref: demo:independent-monitor
    next_due_at: 2020-01-06T00:00:00Z
    heartbeat_due_at: 2020-01-06T00:00:00Z
tasks:
  - id: T1
    event_ref: demo:transfer-1
    owner: Founder
    actor: agent:ops
    verifier: agent:assurance
    target: A.6.5
    criteria: old-session-denied
    mode: PLATFORM
    capability: C1
    schedule: J1
    notification_required: true
    operation_ref: O1
    evidence_ref: E1
    due_at: 2020-01-05T12:00:00Z
    closed_at: 2020-01-05T01:00:00Z
    status: CLOSED
notifications:
  - id: N1
    task: T1
    recipient: Founder
    channel: internal-alerts
    fallback: on-call
    status: ACKNOWLEDGED
    delivery_ref: demo:delivery
    ack_ref: demo:receipt
    ack_at: 2020-01-04T00:05:00Z
    ack_due_at: 2020-01-04T00:15:00Z
```

對應 records/operational-control-record.yaml 的 operations 項目。除了原來的工作欄位，確認以下資料來自平台讀回。O1 對應授權請求所指向的操作，event_ref 串起同一次異動。records/evidence.yaml 內原有的 E1 另加相同的 event_ref，核對 target、criteria、verifier、時效及原生來源。實際異動若涉及多個操作，分別記錄並驗收。

```yaml
operations:
  - id: O1
    event_ref: demo:transfer-1
    actor: agent:ops
    action: inspect
    resource: service-A
    environment: sandbox
    classification: internal
    native_ref: demo:platform-event
    result: VERIFIED
```

- **權限未就緒**。能力標 BLOCKED、UNKNOWN 或 UNAVAILABLE。任務標 BLOCKED 並填 blocker、resume_when、follow_up_at。期限與追蹤時間以先到者為準。修復後先重測再更新。
- **執行中**。待辦可用 OPEN、RUNNING、VERIFYING。各次事件或週期保留穩定的 event_ref。無排程的單次工作省略 schedule。事件型排程的 next_due_at 填下次應完成的例行對帳期限。心跳須由另一故障域觀測。
- **人工接手**。mode 為 MANUAL，填 handoff_ref 替代 capability、schedule、operation_ref。仍需有效證據及獨立驗證。不要用人工模式繞過平台授權。
- **告警**。通知逾時或失敗先升級。若事後才取得回執，在該筆通知補 escalation_ref。任務逾時結案也須另存 escalation_ref。L2 即使已入列仍須追蹤接手。實際對外發送遵守組織授權與 L4 邊界。
- **關閉**。此快照限條款與適用控制的查核工作。任務完成須有對應條款或 SoA 列出的當期 PASS 證據，驗證時間與必要回執都不可晚於結案時間。補跑後保留先前失敗，將當期快照指向最新結果。更新版本或過期後重新查核。另對照平台完整事件清單，避免漏登工作。

## 如何解讀結果

退出碼 0 表示指定紀錄檢查通過。1 表示缺口、未完成或資料不足，仍可產生明確標記 GAPS 的草稿。2 表示參數或輸出錯誤。所有非零狀態都需處理。資料讀取失敗時先修復第一個阻礙再重跑，不能據當次清單推定其他檔案完整。

ZIP 的 01–08 區列出組織、領導、風險、Agent、控制、營運、內稽與管理審查的固定參考路徑和檔案存在狀態。05 區 coverage.json 列出 SoA 與條款紀錄宣告的結果和證據 ID。09 區 review.json 列出檢查時間、operational 退出碼與缺口。路徑僅供查閱，實際適用性與內容由審查者確認。

索引不複製原始文件、憑證或原生日誌，不自動提供對外閱覽。ID、缺口與路徑本身也可能敏感，限授權內部審查。另依驗證機構要求篩選、遮罩並核准交付資料。檢查無法證明外部服務可用、監控獨立、所有事件均已登錄或證據真實，也不會簽發證書。
