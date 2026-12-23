# AI 組織操作手冊 · v0.4

以下是本專案建議的控制設計。ISO/IEC 27001 的實際適用性、頻率、風險接受準則與法定義務由組織決定。代理可負責分派、執行、蒐證、通報與追蹤，仍需能指出有權承擔責任的人。保持真人與機器紀錄分開。

## 1. 先選擇工作與身分

| 事件 | 先載入的 Skill | 交付或移交 |
|---|---|---|
| 成立公司、調整組織或新增授權 | ai-organization-governance | 職務、責任人、替補、衝突檢查與權限上限 |
| 任用、調職、退役 | ai-agent-lifecycle | 身分、交接、權限讀回、失效證據 |
| 新模型、政策、權限、記憶或工具變動 | ai-agent-security、ai-agent-competency | 新版本審查與情境評測，未通過不得上線 |
| 法規、供應商、資料用途或地區改變 | legal-supplier-compliance | requirements、suppliers、義務和時限 |
| 風險或範圍異動 | risk-management、ai-ciso-governance | 處理計畫、SoA、核准與剩餘風險決策 |
| 開發、部署、維運 | secure-development、infrastructure-security | 平台強制的變更與回復紀錄 |
| 證據到期、例行抽查、管理審查 | evidence-management、continuous-assurance、ai-ciso-governance | 查驗結果、改善與審查輸入 |
| 工具失效、逾時、資料外洩或失去控制 | incident-continuity-management | 遏止、備援、通知決策及復原驗證 |

工具盤點、平台整合、排程、告警、任務交接及驗證準備見[自動化操作手冊](automation.md)。

能力與權限分開管理。以核准的正式資料快照執行預檢，任何待填欄位、驗證失敗或身分不明時不得新增權限。緊急停權應有不依賴本工具的獨立平台機制。

## 2. 建立名冊與授權

解析器使用 PyYAML SafeLoader 的限制版本。不要使用重複鍵、別名、合併鍵或符號連結。識別碼和版本用引號，時間用有時區的 ISO 8601，期限為右開區間。下例只展示欄位，為虛構、已過期資料。正式資料必須由可信來源提供。

正式啟用的 agents、roles-authority、risks、risk-treatment-plan、soa、evidence、clause-reviews 都須填好 document_control。保留範本的分類與保留政策，填寫 id、owner、version、approver、approval_ref、status 為 ACTIVE、approval_status 為 APPROVED。名冊與授權表使用相同發布版號，變更後重新核定資格。文件核准僅代表該版紀錄受控，不代表每個控制已通過。

在 records/roles-authority.yaml 的 roles 加入職務。保留原有 reserved_human_decisions。授權是精確比對，無萬用、繼承或轉委任。操作等級由程式固定，請勿把任意指令包裝成已允許的工具。

```yaml
roles:
  - id: ops
    required_tests: [restore]
    grants:
      - {action: inspect, resource: service-A, environment: sandbox, classification: internal}
      - {action: deploy, resource: service-A, environment: sandbox, classification: internal, reviewer_profile: review}
  - id: review
    required_tests: [release_review]
    grants: []
```

registers/agents.yaml 範本預設 CANDIDATE，無操作權。下例是一筆 ACTIVE 欄位示意。另需獨立的 review 身分與對應評測，任何一個 ACTIVE 缺資格時整份名冊預檢都會失敗。reports_to 與 escalation 指向有效代理或該代理的 human_owner。release 應唯一對應供應商、模型、提示、工具、記憶策略、網路與授權設定的不可變清單。

```yaml
agents:
  - id: agent:ops
    role: Operations
    authority_profile: ops
    identity: machine/ops
    human_owner: Founder
    reports_to: Founder
    escalation: Founder
    status: ACTIVE
    release: bundle-17
    activation_ref: demo:activation
    issued_at: 2020-01-03T00:00:00Z
    expires_at: 2020-02-01T00:00:00Z
    assessment:
      identity: machine/ops
      authority_profile: ops
      release: bundle-17
      policy_version: "1"
      assessor: independent-lab
      evidence_ref: demo:tests
      result: PASS
      issued_at: 2020-01-02T00:00:00Z
      expires_at: 2020-02-01T00:00:00Z
      passed_tests: [authority, data_handling, incident_reporting, tool_safety, restore]
```

## 3. 工具呼叫前預檢

| 等級 | 可識別動作 | 附加條件 |
|---|---|---|
| L0 | inspect、collect_evidence | 限唯讀 |
| L1 | open_finding、prepare_change、run_tests | 隔離、可追溯、不得自行發布 |
| L2 | quarantine、revoke_sessions | 預先核准的有限處置，需已排入通報並保存證據 |
| L3 | deploy、grant_access | 指定的其他職務與不同身分覆核，不含自我授權、重大破壞或重大權限架構變更 |
| L4 | 範圍、政策、重大風險、外部通知等保留事項 | 本程式永不代為核准，交有權者處理 |

從平台身分建立 request.yaml，只放下面 request 內的十個欄位。operation_ref 應綁定不可變的完整操作與參數，例如發布成品、目標租戶與變更單。L2/L3 在受保護的 records/action-decisions.yaml 另存相同 request，禁止接受申請者自行提供的核准。L2 改填 result 為 NOTIFICATION_QUEUED、recipient 為 escalation 對象，追蹤送達與逾時。

```yaml
decisions:
  - id: event-17
    request:
      id: event-17
      actor: agent:ops
      identity: machine/ops
      release: bundle-17
      policy_version: "1"
      action: deploy
      resource: service-A
      environment: sandbox
      classification: internal
      operation_ref: demo:artifact-17
    reviewer: agent:review
    reviewer_release: review-bundle-8
    issued_at: 2020-01-04T00:00:00Z
    expires_at: 2020-01-04T00:15:00Z
    evidence_ref: demo:decision
    result: APPROVED
    consumed: false
```

**整合契約**。平台以機器認證取得身分，查詢最新受保護快照，拒絕舊版及未驗證來源。操作前再次比對實際參數與權限，檢查跨身分利益衝突、目標帳號與父子代理限制。只有預檢成功且外部平台授權都成立時才能操作。以交易或單次權杖原子消耗決策，綁定唯一事件 ID。重送時讀回前次結果，部分完成時先對帳。寫入受保護日誌、查詢實際效果，將原生紀錄交獨立驗證者。任何逾時、無法解析或非零退出皆停止新增授權。CLI 只讀，無法自行認證身分、登入平台、發通知、防止並行重放或實施停權。

## 4. 從風險追到查驗結果

下例各段放入註解指定檔案，保留各自 document_control。所有例子都是欄位示意，不能直接當作稽核結果。

```yaml
# registers/risks.yaml
risks:
  - {id: R1, owner: Founder, assessment_ref: "demo:assessment"}
# records/risk-treatment-plan.yaml
treatments:
  - id: P1
    risk_id: R1
    owner: Founder
    treatment: mitigate
    necessary_controls: ["A.6.5"]
    residual_assessment: demo:residual
    approval_ref: demo:plan
    acceptance_ref: demo:acceptance
# registers/soa.yaml 的其中一列
soa:
  - control_id: A.6.5
    owner: Founder
    applicable: true
    justification: 調職後可能殘留權限
    necessary_control_ref: P1
    implemented: true
    implementation_ref: demo:iam-rule
    test_criteria: [old-session-denied]
    evidence_sources: [E1]
    status: PASS
# records/evidence.yaml
evidence:
  - id: E1
    target: A.6.5
    criteria: old-session-denied
    source: IAM
    native_ref: demo:revocation-test
    integrity_ref: demo:protected-export
    collector: agent:security
    verifier: agent:assurance
    verification_ref: demo:review
    issued_at: 2020-01-04T00:00:00Z
    verified_at: 2020-01-05T00:00:00Z
    expires_at: 2020-02-01T00:00:00Z
    result: PASS
# records/clause-reviews.yaml 其中一列，E2 另建，target 用字串 "9.3"
reviews:
  - clause: "9.3"
    owner: Founder
    implementation_ref: demo:management-review
    test_criteria: [decisions-traced]
    evidence_sources: [E2]
    status: PASS
```

- 每項風險至少一項處理決策。每項必要控制需可追溯至一項主計畫。依法律或契約選用時也保留義務與相關風險的對照。用 additional_controls 列出 ORG- 開頭的自訂必要控制，格式與適用控制相同。
- 93 項 Annex A 均需明確判定。排除時填 owner、applicable 為 false、具體 justification、status 為 NOT_TESTED，不適用的引用用 null 或移除，保留必要判定依據。不得為通過檢查而排除未完成控制。
- 按 clause-registry.yaml 的 25 組條款分別留存審查結果。第 9.2 須查稽核方案、適任與公正性、報告與追蹤，第 9.3 須查實際管理審查決策。代理自評不能替代這些紀錄。
- 判準 ID 應固定對應範圍、期間、母體、樣本、門檻與測試方法。每一判準指向最新查驗，保留歷史證據。未執行、失效、失敗或待決應如實記錄，operational 不會放行。缺口可保留在處理計畫內。此模式是本專案的嚴格內部檢查，不是 ISO 對所有組織規定的合格門檻。
- 程式只驗證指定資料間的關聯、時間和聲明。核准真偽、完整性、內容正確性、真人資格、外部來源與實際職責分離都須另外核實。不可在正式資料中填入示範引用。

## 5. 排程、例外與復原

在 monitoring-measurement.yaml 為每個指標設定頻率、容許延遲、責任人、替補、母體、方法與處置。由平台在身分／版本變更、部署前、證據到期前、事件後及排定週期觸發。獨立監控應追蹤最後成功時間與下次到期時間，排程本身失聯也要通知。

發現缺口時在 findings 登錄要求、事實、影響、負責者與期限。例外須有核准、替代措施、期限與到期撤回。需矯正時追蹤原因、類似問題、措施、複測與有效性。不得把例外或工單完成直接改為 PASS。定期驗證模型離線、身分服務中斷、證據庫不可用與外部接手流程。

## 6. 最高管理階層與內稽紀錄

本版採用保守的組織預設。registers/organization.yaml 的 organization 要填 legal_entity 和 top_management。範圍、最高層政策及管理審查的 Markdown 文件標頭需由該管理者擔任 approver，填 approval_ref、approval_status 為 APPROVED、status 為 ACTIVE 或 FINAL。管理審查的 review_date 使用含時區的日期時間，prepared_by 記實際準備人。內稽報告在完成後填 FINAL、auditor、independence_statement、competence_ref 及 reporting_ref。現行政策保留獨立人員稽核，不接受營運代理充當獨立內稽者。這是本專案的權責安排。稽核員的適任性與客觀性仍須另外審查。
