---
name: ai-agent-lifecycle
description: Onboard, transfer, suspend, reinstate or retire machine identities and delegated jobs. Use for role changes, expired grants and offboarding.
---
# Agent 任用、調職與退役

載入 company-governance 及其 references/agent-operations.md。以平台事件 ID 去重，在 records/operational-control-record.yaml 留下每階段的前後狀態、時間與證據引用。

- **任用**。新增 CANDIDATE，指定 human_owner、主管、通報、職務及唯一工作身分。檢查供應商、模型、工具與資料邊界。呼叫 ai-agent-competency，經授權者批准才切換 ACTIVE。平台授權後另行讀回實際狀態。
- **異動**。先凍結舊工作與衍生授權。撤銷短期憑證、工作階段、排程、子代理、快取與記憶存取。驗證舊身分失效後記錄 revocation_ref，再依新職務走任用流程。禁止新舊權限疊加。
- **停權**。先在平台阻斷，記錄 SUSPENDED。若撤銷無法證實，仍應立即停權，保留未完成欄位、通報 incident-continuity-management，禁止恢復工作。不得因資料驗證失敗退回 ACTIVE。
- **復權**。先確認根因與改善有效，保留原紀錄，經 CANDIDATE 重新驗證、另行核准，使用新工作身分。
- **退役**。完成停權及資料、未結任務、值班交接，依保留規定處理記憶與證據，填 handover_ref 和 RETIRED。不得重新使用此 ID。

重送事件先查現況，已成功的授權不重做。每次核對平台與名冊差異；孤兒帳號、殘留存取或交接缺口要開案追蹤。真人離職義務另由適用程序處理。
