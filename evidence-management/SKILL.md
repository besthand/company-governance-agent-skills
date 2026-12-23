---
name: evidence-management
description: Collect, verify, expire and retain attributable evidence for clause reviews, control tests and remediation. Use before asserting a result.
---
# 證據管理

載入 company-governance 與 references/agent-operations.md。以 7.5、9.1、A.5.28、A.5.33 為起點。

1. 先固定 target、criteria、範圍、期間、樣本母體、抽樣規則及預期值。區分要求、觀測與判斷。
2. 從原生平台唯讀取得版本化事件或報告，記錄擷取者、時間、查詢條件與來源 ID。限制存取並保護原始紀錄，治理庫只留必要引用。
3. 另一身分讀回來源並核實完整性、時間、適用範圍、樣本及判準。在 records/evidence.yaml 新增唯一紀錄，連到 clause-reviews 或 SoA。不得更改舊結果以表示重測。
4. 未執行標 NOT_TESTED；取不到、過期、來源不可信或樣本不足標 UNKNOWN；觀測明確違反判準標 FAIL；全部判準有足夠現行證據才標 PASS。
5. 將失敗與未知交 continuous-assurance 開案，設定到期前重驗與漏跑告警。到期依文件登錄表執行留存、法定保全或處置並記錄結果。
