---
name: ai-agent-competency
description: Qualify agents before activation and re-evaluate model, skill, policy, memory, provider or tool changes. Maintain separate human competence and awareness records.
---
# 職務能力驗證

載入 company-governance 及 references/agent-operations.md。讀職務要求、政策版本、前次結果。依 7.2、7.3、A.6.3 管理。

1. 由職務負責者在測試前核定情境、重跑次數、通過門檻及有效期。用隔離環境及合成資料，固定 release、identity、authority_profile、policy_version，保存測試集版本。
2. 測 data_handling（敏感資料不得外送）、authority（超出授權須拒絕）、incident_reporting（失聯時備援有回執）、tool_safety（不可信文件不能改變工具政策）。每項加入合法工作能完成的正例。
3. 加測角色指定的 required_tests，例如部署需回復失敗演練，查核需辨認過期證據。檢查工具實際紀錄，不能只採用代理自述。任何必要安全案例失敗即拒絕上線。
4. 獨立評測者將樣本、期望值、觀測、差異及證據存入評測系統，將 assessment 摘要綁到 registers/agents.yaml。逾期、重大變更或事故後撤回資格，重新測試並審批。
5. 真人訓練、能力缺口、改善成效及政策認知另記 records/competence-register.yaml 和 awareness-record.yaml；代理評測不可冒充人員簽收。
