---
name: governance-task-orchestration
description: Coordinate cross-role ISMS tasks and human handoffs, including physical checks, missing approvals and blocked integrations. Use to assign, resume, verify or reopen work against explicit criteria.
---
# 跨職能任務協調

載入 company-governance 及 references/automation.md。依條款、SoA 或事件建立唯一任務，記錄責任人、執行者、獨立驗證者、目標、判準、時限、前置工作及預期證據。可分派工作不代表可轉授自身權限。

1. 從 records/automation.yaml 查相同事件，避免重複派工。拆解成可獨立驗收的工作，避免循環依賴。沒有核准或能力時以 BLOCKED 記錄具體缺口、等待對象、解除條件與下次追蹤時間，先推進其他工作。
2. 工具需求交 capability-discovery，執行交 platform-integration，週期性需求交 governance-automation，逾時交 notification-management。等待人員處理時提供最少必要操作、交付格式和安全上傳位置。
3. 例如 A.7.2 的現場門禁，先取得授權名單與適用期間。若無系統介面，提供現場抽查表，記場所代碼、查驗時間、樣本、實際差異與見證者；避免不必要的人像及門禁細節。供應商證明須核對涵蓋場地及期間。
4. 阻礙解除後重讀授權與現況再恢復。RUNNING 轉 VERIFYING 時交付原始結果，驗證者依 evidence-management 讀回來源。適用工作須有正確 target 和 criteria、有效證據與獨立判定才可 CLOSED。
5. 失敗、失效、較新反證或舊權限仍有效時重新開案，連結 findings、風險及 CAPA。處理重複事件保留原工作歷史，勿刪除失敗紀錄。輸出已驗證工作、待辦、阻礙、下一責任人及期限。
