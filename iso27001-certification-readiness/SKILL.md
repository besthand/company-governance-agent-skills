---
name: iso27001-certification-readiness
description: Prepare ISO/IEC 27001 Stage 1 and Stage 2 evidence indexes, run mock audits, track gaps and prepare surveillance reviews. Use before certification, audit requests or corrective-action follow-up.
---
# 驗證準備與模擬稽核

載入 company-governance、references/automation.md、references/agent-operations.md 和 iso27001 的條款、文件及控制登錄表。先記錄受驗法人、服務、邊界、期間、版本、驗證機構需求與資料揭露限制。

1. **第一階段**。查組織情境及氣候相關性、範圍、利害關係人、政策、權責、風險評估與處理、SoA、目標、必要文件、內稽與管理審查安排及準備狀態。逐項核對有效版本及核准。追查自訂控制和排除理由，不要求一律實施 93 項。
2. **第二階段**。按風險、期間、場地及重要變更抽樣。由風險追到處理計畫、必要控制、部署、原生操作及獨立測試，再從真實事件反查授權與證據。選取失敗、退役、漏跑和復原案例。訪談有權者、必要時安排現場核驗。
3. **模擬稽核**。逐項記準則、樣本母體、期間、觀測、證據、結論與限制。區分未測、未知及已驗證缺失。這些結果供獨立稽核人員參考，禁止代簽、補造歷史、冒充內稽或預先承諾取得證書。
4. **追蹤**。對照 findings、nonconformity-capa 及管理決議。每項缺口指派負責者、期限、原因和有效性複測，由 governance-task-orchestration 跟進。驗證機構的正式判定另行保存。
5. **資料交付**。用 company-governance/scripts/automation_review.py 產生內部索引草稿。核對九區清單，按查驗要求另備獲准的去識別副本或限時唯讀存取。逐檔審查敏感資訊、收件人、有效期與揭露依據；需明確授權才可外送。登入資訊不進包。
6. **持續維護**。依實際驗證方案安排追蹤、監督與再驗證，交 governance-automation 監控到期日。公司範圍、模型、供應商或關鍵流程變更後重新評估。
