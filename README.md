# Company Governance Agent Skills v0.2

這是一套讓 AI Agent 能實際執行 **ISO/IEC 27001:2022 + Amd 1:2024** 治理工作的 Agent Skills Pack。它不是 GRC SaaS，也不自己實作 IAM、CI/CD、SIEM 或 Cloud Security；它把 ISO 27001 的管理系統要求、文件／記錄、風險處理、SoA、93 個 Annex A reference controls、稽核與改善流程，轉成 Agent 可以逐項執行的規格。

## 開發、維運與內控作業

先閱讀[作業前檢查與結案契約](company-governance/references/workflows/action-contract.md)。開發與維運 Agent 各自取得單次授權，治理 Agent 管理權責與文件，查核 Agent 依原生紀錄驗證。共提供 14 類作業的最低證據欄位，另可由組織政策加上必要檢查。

例如修改發票匯出功能時，開發者先測試跨客戶存取會被拒絕，合併時核對獨立審查與測試版本，部署時重新核對核准、成品與回復計畫。只有實際部署版本與監控結果都符合驗收條件，才可提出結案。

本套件提供操作指引與離線判斷程式。部署前須將權限、核准、證據與工具呼叫接到受控執行器。單獨載入 Skill 無法限制平台權限，也無法證明組織符合標準。

## v0.2 新增內容

- Clause 4–10 共 25 個不可排除的 ISMS 要求，逐項定義 Agent action、輸出、Evidence、Human approval。
- 完整 documented-information register，明確區分「標準明文要求保留／維持的 documented information」與「為了有效運作常用但不是明文強制的 supporting artifact」。
- Clause 7.5 文件控制完整生命週期：識別、版本、格式、審查、核准、發布、存取、外部來源、保存、變更、淘汰。
- 93 個 Annex A reference controls 全數納入 machine-readable registry；每項都有用途、Agent 執行方式、常見 evidence、test method 與 SoA 決策欄位。
- ISMS 四階段工作流：Establish → Operate → Evaluate → Improve。
- 20+ 份可直接使用的治理與記錄模板。
- `validate_skill_pack.py` 與 `validate_governance_repo.py`，檢查 25 clauses、93 controls、SoA、documented information 與 placeholder/readiness 狀態。

> 本 Skill Pack 使用原創摘要與操作規格，不取代 ISO/IEC 27001:2022 正版標準。正式導入與稽核應持有合法版本的標準文本。

## 五個 Skills

| Skill | 角色 | 用途 |
|---|---|---|
| `company-governance` | 所有 Agent | Base Skill；ISO 27001 執行入口、Authority、Documented Information、Evidence、SoA |
| `ai-ciso-governance` | AI Executive / CISO | 建立與維持 ISMS、Risk/SoA、Objectives、Management Review、工作分派 |
| `secure-development` | Developer / AppSec | Secure SDLC、Change、Testing、Source、Test Data、Evidence |
| `infrastructure-security` | DevOps / Security | IAM、Secrets、Cloud、Config、Logging、Backup、Network、Vulnerability |
| `continuous-assurance` | Assurance | Control Testing、Finding、CAPA、Audit Preparation，不取代獨立 Internal Audit |

所有角色都必須先載入 `company-governance`。

## Skill 與真正強制控制的關係

```text
Canonical Governance Repository
        ↓
Agent Skills（告訴 Agent 怎麼做）
        ↓
Git / CI/CD / IAM / Cloud / Secrets / Monitoring（真正強制）
        ↓
Native Evidence
        ↓
Continuous Assurance / Independent Audit
```

不要把 Skill 文字當成 Security Boundary。禁止操作應盡可能同時由 Runtime Tool Policy、Cloud IAM、Git Ruleset、CI Gate 或其他平台權限強制。

## Quick Start

### 1. 安裝 Skills

把五個 Skill 目錄放進 Agent Runtime 支援的 Skills 路徑。

### 2. 建立公司的 Canonical Governance Repository

複製：

```bash
cp -R company-governance/assets/governance-template ./company-governance
```

並設定（若 Runtime 支援）：

```bash
export COMPANY_GOVERNANCE_ROOT=/path/to/company-governance
```

### 3. 先執行結構檢查

```bash
python company-governance/scripts/validate_skill_pack.py
python company-governance/scripts/validate_governance_repo.py \
  --root /path/to/company-governance --mode structure
```

### 4. 依 `references/workflows/establish-isms.md` 建立 ISMS

順序：Context → Interested Parties → Scope → Leadership → Risk Method → Risk Assessment → Risk Treatment → SoA → Objectives → Resources/Competence/Communication → Document Control。

### 5. 進入日常運作

Agent 依 `operate-isms.md` 執行 Change、Risk Reassessment、Applicable Controls、Incident、Supplier、Backup、Logging 等工作並留下 native evidence。

### 6. 評估與改善

- `evaluate-isms.md`：9.1 Monitoring、9.2 Internal Audit、9.3 Management Review。
- `improve-isms.md`：10.1 Continual Improvement、10.2 Nonconformity / Corrective Action。

## Validation 與 Readiness 範圍

`structure` 檢查最低必要檔案與既有 SoA 檢查；`readiness` 另遞迴檢查 Canonical Governance Repository 中 `governance/`、`registers/`、`records/` 的 `.md`、`.yaml`、`.yml` 檔案，任何 `TBD` 或 `TO_BE_CONFIRMED` 都會回傳 `status=FAIL`，exit code 為 `1`。通過時為 `status=PASS`，exit code 為 `0`。

- supporting records（例如 Context、Interested Parties、Roles/Authority）只要存在，就在 readiness 範圍內，不限於 structure 的最低必要清單。
- `governance/topics/` 中實際存在的文件視為已選用的正式政策；不要求建立所有 topic policies。尚未選用的範本應留在 Skill assets，或放在上述三個正式狀態目錄以外的 `templates/`。
- `README.md` 是使用說明，不檢查其中教學用的 placeholder；上述三個目錄以外的 Skill assets、references 與 templates 也不掃描。正式法律／合規記錄若放在 `records/` 等正式目錄，仍會檢查。
- readiness 不接受上述三個正式目錄或其內的符號連結（包含失效連結），會明確回傳 `FAIL`，避免遺漏連結目錄或讀取外部檔案；請使用實際的正式文件／記錄。
- placeholder 檢查通過不代表核准、證據有效性、控制有效性或 ISO conformity 已被驗證。

```bash
python company-governance/scripts/validate_governance_repo.py \
  --root /path/to/company-governance --mode readiness

# 從 Skill Pack repo 根目錄執行完整回歸測試（Python 標準函式庫，無額外套件）
python -m unittest discover -v
```

## Documented Information

完整清單請讀：

`company-governance/references/iso27001/documented-information-register.yaml`

核心包括：ISMS Scope、Information Security Policy、Risk Assessment Process、Risk Treatment Process、SoA、Objectives、Competence Evidence、Operational Control Evidence（必要程度）、Risk Assessment Results、Risk Treatment Results、Monitoring/Measurement Results、Internal Audit Programme/Results、Management Review Results、Nonconformity/Corrective Action Records。

Clause 4.1/4.2、5.3、6.3、7.3、7.4 等雖不一定明文要求獨立文件，本 Skill 仍提供 operational record template，因為 Agent 必須有可稽核的狀態，不能把治理存在聊天記憶裡。

## Annex A

`annex-a-control-registry.yaml` 含 93 個 controls。Agent 必須：

1. 從 Risk Treatment 得到 necessary controls；
2. 與 Annex A 全部 93 項做 completeness comparison；
3. 在 SoA 記錄 applicable / not-applicable 及 justification；
4. applicable control 定義 implementation、owner、evidence source、test criteria；
5. 只有 Evidence 通過 test criteria 才能標 `PASS`。

不是 93 項全部強制實作。

## Human Approval Boundary

預設真人保留：ISMS Scope 最終核准、頂層 Policy 核准、重大 Residual Risk Acceptance、Risk Appetite 修改、法律／客戶通報、重大破壞性 Production Action、重大 Privileged Architecture Change、ISO Certification/Conformity 對外宣稱。

## Hermes Agent

Hermes 適合把角色做成長期 Profiles，例如：

```text
ciso       → company-governance + ai-ciso-governance
developer  → company-governance + secure-development
devops     → company-governance + infrastructure-security
security   → company-governance + infrastructure-security
assurance  → company-governance + continuous-assurance
```

`company-governance` 應由受控 Git source 提供，不允許 Profile 自行改寫後立即生效。不同 Profile 不應共用 Production Credential 或 Memory namespace。

## OpenClaw

OpenClaw 適合把 Governance 對應到 per-Agent Workspace、Sandbox 與 Tool Policy：

```text
Developer → source/git/test only; no production/IAM
DevOps    → infra/staging/logs; production actions follow approval path
Security  → read security telemetry + scoped containment
Assurance → read-only evidence + finding write access
```

Skill 定義 Authority；OpenClaw Tool Policy / Sandbox 才是實際執行邊界。

## Hermes vs OpenClaw（針對本專案適配）

| 能力 | Hermes Agent | OpenClaw |
|---|---:|---:|
| Agent Skills | ★★★★★ | ★★★★★ |
| 本 Skill Pack 相容性 | 很高 | 很高 |
| 長期 Agent | ★★★★★ | ★★★★★ |
| 多角色／多 Agent | ★★★★☆ | ★★★★★ |
| Agent 隔離 | ★★★★☆ | ★★★★★ |
| Per-Agent Tool Policy | ★★★★☆ | ★★★★★ |
| Sandbox | ★★★★☆ | ★★★★★ |
| Authority Boundary | 可實作 | 原生結構更接近 |
| Agent-to-Agent | 有 | ★★★★★ |
| Sub-agent Delegation | 有 | ★★★★★ |
| Skills Progressive Loading | ★★★★★ | ★★★★☆ |
| Agent 自我學習／Skill 演進 | ★★★★★ | ★★★★☆ |
| ISO 治理底座適合度 | ★★★★☆ | ★★★★★ |
| 個人長期 AI 員工 | ★★★★★ | ★★★★☆ |

這是針對本架構的適配比較，不是產品通用排名。

## 不應這樣使用

- 不要把 Agent memory 當 Risk Register、SoA、Approval 或 Audit Record。
- 不要讓每個 Agent 各自複製一套公司 Policy。
- 不要沒有 evidence 就標 PASS 或產生「87% compliant」。
- 不要把特定產品、掃描頻率、SLA 當成 ISO 普遍要求。
- 不要讓 AI CISO 自己接受重大 residual risk。
- 不要把 Continuous Assurance Agent 當成獨立 Clause 9.2 auditor。
- 不要因為 Skill Pack 完整，就宣稱公司已取得或符合認證。
