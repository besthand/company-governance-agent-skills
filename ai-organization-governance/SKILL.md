---
name: ai-organization-governance
description: Assign reporting, delegation, independent review and escalation for an AI-operated organization. Use before changing roles, tool grants, supervisors or decision rights.
---
# 組織與委任

先載入 company-governance 及其 references/agent-operations.md。讀正式組織範圍、風險、records/roles-authority.yaml 和 registers/agents.yaml。依 5.3、A.5.2–5.4、A.5.15–18 處理。

1. 按職能列出負責者、操作身分、替補、覆核者、通報對象。高階管理設定方向和資源，營運代理分派任務，AI CISO 協調風險，職能代理執行，唯讀查核者取得原生證據。
2. 從工作需要反推最小權限。逐筆限定 action、resource、environment、classification。查核者不可修改被查系統；開發者不可核准自己的部署。查包含共用憑證、群組、父子代理及記憶在內的有效權限。
3. 記錄授權版本、期限、核准人與不可轉委任事項。委任不明、角色衝突、主管鏈循環或新增保留決策時先停止，交最高責任者處理。不得由申請者發布自己的授權。
4. 由平台管理者套用政策，重跑適任評估與允許、拒絕案例。以唯讀匯出比對正式權限。通知受影響者並保留確認紀錄。
5. 權限漂移、主管失聯或例外到期時限制相關操作，交替補處理。把未消除的衝突登錄為 finding，安排補償控制及複測。
