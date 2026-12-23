---
name: incident-continuity-management
description: Triage incidents, contain agent failures, coordinate continuity and validate restoration when models, tools, identity, scheduling or evidence services fail.
---
# 事件與營運持續

載入 company-governance。依 A.5.24–30、A.8.13–16 讀事件分級、值班名單、復原目標及保留決策。記錄 UTC 時間線與事件 ID。

1. 收到告警、逾時或失聯訊號，確認範圍、影響及通報時限。先保護原始證據，依授權遏止。不得把受影響模型當成唯一的停機或告警途徑。
2. 身分異常時由獨立管理通道停權並驗證；模型中斷時停止高風險寫入，僅切換到已核准且通過職務測試的備援。查核系統失效時標 UNKNOWN，保留待補資料。
3. 主要通道無回執則按時升級到替補與最高責任者。交 legal-supplier-compliance 核對外部期限，保留對外通知決策。
4. 隔離還原並檢查資料一致、權限、日誌、未完成工作及重送去重。比對核定 RTO/RPO，逐步復機，失敗即回復隔離。
5. 將根因、相似風險、改善與複測記入 nonconformity-capa，更新演練及管理審查。以獨立監控定期演練調度器和模型同時離線。
