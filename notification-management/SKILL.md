---
name: notification-management
description: Prepare and track security alerts, delivery receipts, acknowledgement deadlines, fallback channels and escalation. Use for incident, overdue task and missing evidence notifications.
---
# 告警、回執與升級

載入 company-governance 與 references/automation.md，對照 records/communication-plan.yaml、當班表、事件分級與通報義務。僅在已有明確授權、核准對象和允許管道時發送，否則準備草稿並交有權者。法律、主管機關、客戶通知先交 legal-supplier-compliance 及 L4 決策。

1. 以事件 ID、對象及升級層級去重；同一事件更新原串，新增風險不可被抑制。選擇經核准且符合資料分類的管道。只提供最少資訊及受控查閱路徑，不傳原始日誌、個資、密鑰或可直接登入的 URL。
2. 草稿格式為「[等級] 事件 ID／受影響服務／已知影響及不確定事項／已採取措施／需誰在何時回覆／受控紀錄 ID」。期限依通報計畫，保留原法定時限。
3. 在 records/automation.yaml 的 notifications 追蹤 DRAFT、QUEUED、DELIVERED、ACKNOWLEDGED、FAILED 或 ESCALATED。平台入列、送達及接手確認分別留證。L2 的 NOTIFICATION_QUEUED 只證明入列。收到真實回覆才記錄接手者、時間、回執。
4. 送達失敗或逾時即經獨立備援通道升級，保留原事件與新通報引用。備援也失效時啟動事件持續程序；未獲授權時記錄需要人工通報的缺口。確認接手不等於事件解除。
5. 將回執交治理工作協調者，核實修復與複測後再依原通報計畫更新相關人員。保留演練和真實事件的區別。
