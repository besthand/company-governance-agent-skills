---
name: governance-automation
description: Plan, register and monitor recurring or event-driven ISMS checks through an authorized scheduler. Use for missed runs, stale evidence, retries and independent heartbeat monitoring.
---
# 排程與漏跑偵測

載入 company-governance 及 references/automation.md。讀 records/monitoring-measurement.yaml、SoA、證據期限、復原需求與責任分工。以核准的風險與義務設定頻率，以下是設計範例。

| 工作 | 觸發 | 成功依據 |
|---|---|---|
| 權限回收 | 調職事件及週期對帳 | 身分平台讀回及舊會話失效 |
| 發布驗證 | 每次部署前後 | 受測版本與部署成品相符 |
| 備份控制 | 備份排程後及另訂的還原演練 | 分開保存備份與還原結果 |
| 證據更新 | 到期前預留補救時間 | 新查驗結果及獨立覆核 |

1. 向 capability-discovery 盤點現有 GitHub Actions、Cron、n8n 或原生排程。記錄時區、夏令時間、事件過濾、重試上限、逾時、接手人及獨立監控來源。先以測試資料驗證合法觸發、重送、漏跑及主排程中斷。
2. 產生排程草案，依 platform-integration 的授權流程部署。沒有部署權時交工作協調者，不得宣稱已啟用。從平台讀回 job ID、實際規則、啟用狀態、下次執行及告警測試。填 records/automation.yaml 的 schedules。
3. 每個執行視窗或事件建立唯一任務。事件重送先查紀錄。只對已證明可重入的暫時錯誤做有限退避重試。權限失敗、範圍變更或不明寫入結果停止重試並對帳。
4. 由不同故障域的監控者核對心跳、到期時間與預期執行清單。漏跑交 notification-management，控制證據不足標 UNKNOWN，勿自行推遲期限掩蓋漏跑。補跑後保存原失敗、複核結果再更新下一期限。
5. 退場時停用觸發器、取消未執行工作、撤銷權限並保留交接。排程器與模型同時離線依 incident-continuity-management 接手。
