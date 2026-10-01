# Company Governance Agent Skills

這是一套給 **AI-native 軟體公司**使用的 Agent Skills Pack，目的不是建立另一套 GRC／ISO 管理系統，而是讓 AI Agent 在日常軟體開發、Infrastructure 維運、資安監控、風險管理與稽核準備工作中，遵循公司自己的治理規則與 ISO/IEC 27001 對 ISMS 的要求。

這套 Skill Pack 採用「**治理規則集中管理、Agent 依角色載入 Skill、真正的強制控制留在 GitHub／CI/CD／Cloud IAM 等平台**」的設計。Skill 告訴 Agent 應該怎麼做，但不把 Prompt 或 Skill 當成 Security Boundary。

> 重要：安裝這套 Skill 不等於取得 ISO/IEC 27001 認證，也不代表任何控制已經有效。真正的控制有效性必須由實際設定、執行紀錄與客觀 Evidence 證明，正式認證仍需要合格的第三方驗證程序。

---

## 1. 這套 Skill Pack 解決什麼問題？

如果公司大量使用 AI Agent 負責開發、維運、資安、治理與日常營運，最容易發生的問題是：每個 Agent 各自依 Prompt 工作、規則版本不同、權限邊界模糊、風險與決策散落在對話裡，而且真正到了稽核時找不到可驗證的 Evidence。

這套 Skill Pack 把工作拆成四層：

```text
Canonical Governance Repository
        │
        │  公司真正的規則與狀態
        ▼
Agent Skills
        │
        │  告訴 Agent 如何依規則工作
        ▼
GitHub / CI/CD / Cloud / IAM / Secrets / Monitoring
        │
        │  真正執行與強制控制
        ▼
Native Evidence / Assurance / Audit
```

核心原則是：

```text
Skill            = 告訴 Agent 應該怎麼做
Governance Repo  = 公司規則與 ISMS 狀態的唯一來源
Platform Control = 讓不允許的操作實際做不到
Native Evidence  = 證明實際發生了什麼
Audit            = 獨立確認管理系統與控制是否有效
```

---

## 2. Skill Pack 內容

目前包含五個 Skill：

| Skill | 適用角色 | 主要責任 |
|---|---|---|
| `company-governance` | 所有公司 Agent | 共用治理、Authority、Evidence、ISO 使用原則、AI Agent Governance |
| `ai-ciso-governance` | AI Executive／AI CISO | 風險優先級、Finding、治理協調、Management Review、升級 Human Decision |
| `secure-development` | Developer／AppSec Agent | Secure SDLC、PR、測試、Security Gate、Change Evidence |
| `infrastructure-security` | DevOps／Platform／Security Agent | IAM、Secrets、Cloud、Logging、Backup、Vulnerability、Configuration、Production Change |
| `continuous-assurance` | Assurance／Compliance Agent | Evidence-based Control Test、Finding、CAPA、Audit Preparation |

`company-governance` 是所有營運型 Agent 的 Base Skill。其他四個 Skill 都應與它搭配使用，而不是單獨使用。

---

## 3. 建議目錄結構

Skill Pack 與公司的 Governance Repository 應該是兩個不同概念。Skill 可以集中安裝，公司的政策、風險、SoA 與即時治理狀態則放在另一個版本控制 Repository。

```text
workspace/
├── skills/
│   ├── company-governance/
│   ├── ai-ciso-governance/
│   ├── secure-development/
│   ├── infrastructure-security/
│   └── continuous-assurance/
│
├── company-governance/           # Canonical Governance Repository
│   ├── README.md
│   ├── governance/
│   └── registers/
│
└── product-repository/           # 實際產品程式碼，可為其他 Repository
```

如果你的 Agent Runtime 有既定 Skills 安裝路徑，也可以把五個 Skill 放到 Runtime 的 Skills Directory；重點是每個 Skill Directory 都必須保留自己的 `SKILL.md`、`references/` 與必要的 `scripts/`。

---

# 4. Quick Start

## Step 1：安裝 Skills

把以下五個資料夾放到 Agent Runtime 可以讀取的 Skills 路徑：

```text
company-governance/
ai-ciso-governance/
secure-development/
infrastructure-security/
continuous-assurance/
```

不同 Agent Runtime 的實際安裝位置可能不同，因此不要把特定產品的目錄路徑寫進公司的 Governance Policy。只要 Runtime 能找到各資料夾中的 `SKILL.md` 即可。

---

## Step 2：建立 Canonical Governance Repository

第一次使用時，可以直接複製：

```text
company-governance/assets/governance-template/
```

作為公司的 Governance Repository 初始內容。

例如：

```bash
cp -R company-governance/assets/governance-template ./company-governance
```

建立後大致會是：

```text
company-governance/
├── README.md
├── governance/
│   ├── information-security-policy.md
│   ├── risk-methodology.md
│   └── authority.md
│
└── registers/
    ├── organization.yaml
    ├── assets.yaml
    ├── requirements.yaml
    ├── risks.yaml
    ├── controls.yaml
    ├── soa.yaml
    ├── agents.yaml
    ├── suppliers.yaml
    ├── exceptions.yaml
    └── findings.yaml
```

這個 Repository 才是公司的治理 Source of Truth。Agent Skill 不應另外維護一份 Risk Register、SoA、Authority 或 Findings。

---

## Step 3：填入公司真實資訊

Governance Template 中的 `TBD` 與 `TO_BE_CONFIRMED` 都必須由組織根據實際狀況確認，不能讓 Agent 自動猜測後直接當成正式事實。

最少先完成：

```text
registers/organization.yaml
  → 公司／產品／ISMS Scope／Interested Parties

registers/assets.yaml
  → Source Code、Cloud、Database、AI Provider、Secrets、Endpoint 等資產

registers/agents.yaml
  → 每個 AI Agent 的角色、Human Owner、權限與工具

registers/risks.yaml
  → 實際資訊安全風險

registers/controls.yaml
  → 公司採用的控制與實作方式

registers/soa.yaml
  → 93 個 Annex A Control 的 applicability 與理由

governance/authority.md
  → AI 可以自主處理與必須升級真人的界線
```

沒有證據或尚未確認的內容應保持 `UNKNOWN`、`NOT_TESTED` 或 `TO_BE_CONFIRMED`，不要為了讓文件完整而虛構結果。

---

## Step 4：讓 Agent 找得到 Governance Repository

Skill 依以下順序尋找 Canonical Governance Repository：

```text
1. COMPANY_GOVERNANCE_ROOT
2. ./company-governance
3. 使用者／組織明確提供的位置
```

建議在 Agent 執行環境中設定：

```bash
export COMPANY_GOVERNANCE_ROOT=/path/to/company-governance
```

如果使用容器、CI Runner 或 Agent Sandbox，必須確定該路徑對 Agent 可讀；是否可寫則依該 Agent 的 Authority 與角色決定。

---

## Step 5：檢查 Governance Repository 基本結構

`company-governance` Skill 內附一個無外部相依的基本檢查工具：

```bash
python company-governance/scripts/check_structure.py
```

或指定 Governance Root：

```bash
COMPANY_GOVERNANCE_ROOT=/path/to/company-governance \
python company-governance/scripts/check_structure.py
```

正常情況會看到：

```text
governance_root=/path/to/company-governance
status=READY_FOR_CONTENT_VALIDATION
```

這只代表必要檔案存在，不代表內容正確、控制有效或已符合 ISO 27001。

---

# 5. 如何分配 Skill 給不同 Agent

建議第一版只建立五種責任角色，不要一開始拆成十幾二十個 Agent。

| Agent | 必要 Skills |
|---|---|
| AI Executive / CISO | `company-governance` + `ai-ciso-governance` |
| Developer Agent | `company-governance` + `secure-development` |
| DevOps Agent | `company-governance` + `infrastructure-security` |
| Security Agent | `company-governance` + `infrastructure-security` |
| Assurance Agent | `company-governance` + `continuous-assurance` |

未來真的出現職責或權限隔離需求，再從這五種角色拆出 IAM Agent、Incident Agent、Supplier Agent、Backup Agent 等專門角色。

---

# 5A. 搭配 Hermes Agent 或 OpenClaw 使用

這套 Skill Pack 不綁定單一 Agent Runtime。只要執行環境支援 Agent Skills、檔案系統、工具呼叫與可控的權限邊界，就可以使用；目前特別適合搭配 **Hermes Agent** 或 **OpenClaw**。

兩者都可以承載本 Skill Pack，但定位略有不同：Hermes 比較適合建立長期存在、具獨立記憶與 Skills 的 AI 員工；OpenClaw 則比較適合把多 Agent、Sandbox、Tool Policy 與不同 Workspace 做成公司的治理邊界。

> 重要：下表是針對本專案「AI-native 公司＋ISO 27001 Governance」的適配比較，不是通用產品排名。實際能力仍應以你部署時使用的 Hermes／OpenClaw 版本與官方文件為準。

## Hermes Agent 與 OpenClaw 比較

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

這個比較的重點不是哪一套「比較強」，而是它們在本架構中扮演的角色不同。

```text
Hermes
→ 比較像長期存在的 AI 員工 Runtime
→ Profile 隔離記憶、Skills、API Keys、Sessions 與狀態

OpenClaw
→ 比較像多 Agent 的 Runtime / Governance Boundary
→ Per-Agent Workspace、Sandbox、Tool Policy、Skills 與協作機制
```

---

## 5A.1 搭配 Hermes Agent

Hermes 的 Skill 系統相容 Agent Skills 開放格式，Skill 可以放在 Hermes 的 Skills 目錄，並採 Progressive Disclosure，需要時才載入完整 `SKILL.md` 與 references，這很適合 ISO 27001 這種規則量大、但每次工作只需要其中一部分的情境。

Hermes 也支援 Profiles。每個 Profile 都可擁有自己的設定、API Keys、Memory、Sessions、Skills 與 Gateway State，因此可以直接把一個 Profile 視為一個長期 AI 員工。

建議角色配置：

```text
Hermes Profile: ciso
├── company-governance
└── ai-ciso-governance

Hermes Profile: developer
├── company-governance
└── secure-development

Hermes Profile: devops
├── company-governance
└── infrastructure-security

Hermes Profile: security
├── company-governance
└── infrastructure-security

Hermes Profile: assurance
├── company-governance
└── continuous-assurance
```

建立 Profile 時可依 Hermes 當前版本使用其 Profile CLI，例如：

```bash
hermes profile create ciso
hermes profile create developer
hermes profile create devops
hermes profile create security
hermes profile create assurance
```

接著對每個 Profile 分別設定模型、Provider Credentials、工作目錄、Tools 與 Skills。不要讓多個公司角色共用同一個 Hermes Profile，否則它們會共用 Memory 與狀態，會破壞角色隔離與 Audit Trail。

### Hermes Skill 佈署方式

Hermes 的主要 Skills 目錄為：

```text
~/.hermes/skills/
```

也可以依 Hermes 當前版本設定 external skill directories。對本專案而言，建議：

```text
Shared / managed skills
├── company-governance
├── ai-ciso-governance
├── secure-development
├── infrastructure-security
└── continuous-assurance
```

再由各 Profile 只啟用自己需要的角色 Skill。

如果你要讓不同 Profile 共用同一套 `company-governance`，應讓它們指向同一個受版本控制的 Skill Source，而不是各自複製後獨立修改。

### Hermes 的治理注意事項

Hermes 支援 Agent 管理或建立 Skills，因此對公司治理 Skill 必須額外限制：

```text
company-governance
→ 建議唯讀或由受控 Git Repository 提供
→ Agent 不得自行修改後立即生效

role-specific skills
→ 可以提出修改
→ 透過 Change / Review / Approval 後才更新
```

也就是 AI 可以提出：

```text
Skill Change Proposal
↓
Risk / Impact Review
↓
PR
↓
Approval
↓
Deploy
```

但不能：

```text
Agent 覺得限制太嚴
↓
自己修改 company-governance
↓
取得更多 Authority
```

另外，每個 Hermes Profile 應使用自己的 Credential 與 Tool Permission。即使它們在同一台主機執行，也不要讓 Developer Profile 和 DevOps／CISO Profile 共用 Production Credential。

### Hermes 適合的使用情境

如果你的重點是：

```text
一個真人
+
數個長期存在的 AI 員工
+
每個 AI 都保有自己的工作記憶、Skills 與工作習慣
```

Hermes 很適合先做 PoC。

---

## 5A.2 搭配 OpenClaw

OpenClaw 同樣支援 Agent Skills 格式，並且在 Multi-Agent 環境下可以讓每個 Agent 擁有自己的 Workspace、Skill Visibility、Sandbox 與 Tool Policy。對本專案而言，它很接近我們原本設計的：

```text
Role
+
Skill
+
Workspace
+
Machine Identity
+
Tool Permission
+
Sandbox
+
Authority Boundary
```

因此如果目標是把 ISO 27001 Governance 直接落到 Agent Runtime 的權限邊界，OpenClaw 很適合作為第一個實際執行平台。

建議角色配置：

```text
OpenClaw Agent: ciso
├── company-governance
└── ai-ciso-governance

OpenClaw Agent: developer
├── company-governance
└── secure-development

OpenClaw Agent: devops
├── company-governance
└── infrastructure-security

OpenClaw Agent: security
├── company-governance
└── infrastructure-security

OpenClaw Agent: assurance
├── company-governance
└── continuous-assurance
```

### OpenClaw Skill 佈署方式

OpenClaw 可依需要把 Skill 放在不同 Scope。例如：

```text
<workspace>/skills
→ 單一 Agent Workspace 使用

<workspace>/.agents/skills
→ 該 Workspace 的 Agent 使用

<state-dir>/skills
→ 多 Agent 共用的 managed skills

skills.load.extraDirs
→ 額外共用 Skill Source
```

對本架構建議採：

```text
Shared managed skill
└── company-governance

Per-Agent role skill
├── ciso        → ai-ciso-governance
├── developer   → secure-development
├── devops      → infrastructure-security
├── security    → infrastructure-security
└── assurance   → continuous-assurance
```

這樣 `company-governance` 只有一個正式版本，角色 Skill 則可以依 Agent 工作範圍分開管理。

### OpenClaw Tool Policy 與 Sandbox

OpenClaw 的 Tool Policy 與 per-agent Sandbox 應該直接拿來實作本 Skill Pack 的 Authority Boundary。

例如 Developer Agent 的 Runtime Policy 應類似：

```text
Allowed
- source code read/write
- git branch
- tests
- pull request

Denied / unavailable
- production shell
- production database write
- IAM administration
- secrets administration
```

DevOps Agent 則可以：

```text
Allowed
- infrastructure repository
- staging deploy
- logs
- terraform plan

Restricted / approval path
- production deploy
- privileged IAM change
- destructive database operation
```

重點是：

```text
Skill
→ 描述應遵循的 Authority

OpenClaw Tool Policy / Sandbox
→ 實際限制 Agent 能呼叫哪些工具、能接觸哪些資源
```

不要只把 `PROHIBITED` 寫在 Skill 裡，Runtime 卻仍然把危險工具完整提供給 Agent。

### OpenClaw Policy 檢查的定位

如果使用 OpenClaw 的 Policy／Conformance 能力，可以用來檢查 Workspace 與 Runtime 設定是否偏離公司的要求，例如 Sandbox、MCP、Provider、Workspace Access 或 Tool Metadata。

但要區分：

```text
Policy / Conformance Check
→ 找出設定 Drift，產生 Assurance Evidence

Tool Policy / Sandbox / Platform Permission
→ 真正限制執行能力
```

不要把「Policy Check PASS」當作執行期 Security Boundary。

### OpenClaw 適合的使用情境

如果你的重點是：

```text
一家公司
+
多個 AI 角色
+
不同 Workspace / Tool / Sandbox / Permission
+
角色之間可以協作與委派
+
治理邊界需要盡量由 Runtime 強制
```

OpenClaw 會比較接近這套 Skill Pack 的原始設計。

---

## 5A.3 建議的 PoC 選擇

第一版不要同時導入 Hermes 與 OpenClaw，否則我們會同時在除錯兩套 Agent Runtime，而無法判斷問題究竟來自 Governance 還是 Runtime。

如果目標是先驗證「AI 員工能不能長期按照公司規則工作」，可以從 Hermes 開始：

```text
Hermes
→ ciso profile
→ developer profile
→ devops profile
→ assurance profile
```

如果目標是先驗證「不同 AI Agent 的權限、Sandbox 與 Tool Boundary 能不能形成真正的公司治理邊界」，可以從 OpenClaw 開始：

```text
OpenClaw
→ CISO Agent
→ Developer Agent
→ DevOps Agent
→ Security Agent
→ Assurance Agent
```

對目前這個 ISO 27001 AI-native Company 專案，建議第一個完整 PoC 優先使用 OpenClaw，原因是它的 per-Agent Workspace、Sandbox 與 Tool Policy 可以直接對應 `Authority Matrix + Machine Identity + Least Privilege`。Hermes 則很適合作為下一階段的長期 AI 員工 Runtime 評估。

這不是永久選型；Skill Pack 與 Canonical Governance Repository 都應保持 Runtime-neutral，未來可以更換 Hermes、OpenClaw 或其他相容 Agent Runtime，而不需要重新建立整套 ISMS。

---

## 5A.4 不論使用哪一套，都必須維持的治理規則

Hermes 或 OpenClaw 只是 Runtime，不是公司的 Governance Source of Truth。兩者都必須遵循同一套原則：

```text
Canonical Governance Repository
= 唯一正式公司治理狀態

Agent Runtime
= 執行角色與工具

Agent Skill
= 工作規則與程序

Platform Permission
= 強制邊界

Native Evidence
= 稽核證據
```

因此不得：

- 在每個 Hermes Profile 各自維護一套 Risk／SoA。
- 在每個 OpenClaw Workspace 複製一份不同版本的公司 Policy。
- 讓 Agent 自己修改 Base Governance Skill 來擴張自己的權限。
- 因為 Runtime 顯示 Policy PASS，就直接宣稱符合 ISO 27001。
- 讓不同角色共用 Root／Founder／Production Credential。
- 把 Agent Memory 當成正式 Risk Register、Finding Register 或 Approval Record。

最終仍應是：

```text
                     Human Founder
                    Top Management
                           │
                           ▼
                 Governance Repository
                           │
             ┌─────────────┴─────────────┐
             ▼                           ▼
       Hermes Runtime              OpenClaw Runtime
       （擇一開始）                 （擇一開始）
             │                           │
             └─────────────┬─────────────┘
                           ▼
                  Agent Roles + Skills
                           │
                           ▼
              Git / CI/CD / Cloud / IAM
                           │
                           ▼
                  Evidence / Assurance
```

### 參考官方文件

- Hermes Agent Skills：`https://github.com/NousResearch/hermes-agent/blob/main/website/docs/user-guide/features/skills.md`
- Hermes Profiles：`https://github.com/NousResearch/hermes-agent/blob/main/website/docs/user-guide/profiles.md`
- Hermes Multi-profile Gateways：`https://github.com/NousResearch/hermes-agent/blob/main/website/docs/user-guide/multi-profile-gateways.md`
- OpenClaw Skills：`https://github.com/openclaw/openclaw/blob/main/docs/tools/skills.md`
- OpenClaw Skills Config：`https://github.com/openclaw/openclaw/blob/main/docs/tools/skills-config.md`
- OpenClaw Multi-agent Sandbox / Tools：`https://github.com/openclaw/openclaw/blob/main/docs/tools/multi-agent-sandbox-tools.md`
- OpenClaw Policy：`https://github.com/openclaw/openclaw/blob/main/docs/cli/policy.md`

# 6. Agent 每次工作的標準流程

只要工作涉及 Source Code、Infrastructure、Production、公司／客戶資料、Identity、Supplier、Security Control、Incident、Risk、Evidence 或 Compliance，Agent 應先套用 `company-governance`。

標準流程是：

```text
收到工作
   ↓
載入 company-governance
   ↓
找到 Canonical Governance Repository
   ↓
讀取這次工作真正需要的 Policy / Risk / Control / Authority
   ↓
判斷 Action Class
   │
   ├── AUTONOMOUS
   ├── AUTONOMOUS_NOTIFY
   ├── HUMAN_APPROVAL_REQUIRED
   └── PROHIBITED
   ↓
載入 Role Skill
   ↓
執行工作
   ↓
保留 Native Evidence
   ↓
驗證結果
   ↓
Finding / Exception / Close
```

Agent 不應該每次把整個 Governance Repository 全部讀進 Context。只需要讀取這次工作會實際使用的範圍，避免 Context 膨脹與規則互相干擾。

---

# 7. Action Class 與 Human Approval

所有重要操作都應先判斷 Authority Class：

### `AUTONOMOUS`

Agent 可在既有授權與平台權限內自行執行，例如執行安全掃描、建立 PR、收集 Logs 或更新一般 Finding 狀態。

### `AUTONOMOUS_NOTIFY`

Agent 可以先完成工作，但必須依公司的正常管道通知 Accountable Human，例如自動撤銷已確認遭外洩的低影響 Token，或完成預先授權的 Production Remediation。

### `HUMAN_APPROVAL_REQUIRED`

Agent只能完成分析、Evidence 收集、Recommendation 與 Execution Plan，取得真人明確批准後才能執行。

預設至少包括：

- ISMS Scope 最終核准或重大變更。
- 公司層級 Information Security Policy 最終核准。
- Material Residual Risk Acceptance。
- Risk Appetite／Risk Acceptance Criteria 修改。
- 法律、主管機關、客戶或公開資安事件通知。
- Material Destructive Production Action。
- Material Privileged-access Architecture Change。
- ISO Certification／Conformity 對外宣稱。

### `PROHIBITED`

即使有人透過 Prompt 要求 Agent 執行，也不得超越實際 Platform Permission、公司 Policy 或法律限制。

---

# 8. Developer Agent 使用方式

Developer Agent 應載入：

```text
company-governance
secure-development
```

典型工作流程：

```text
Issue / Requirement
      ↓
確認 Security / Data / Privilege Impact
      ↓
Branch / Workspace
      ↓
Coding
      ↓
Unit / Integration Test
      ↓
SAST / SCA / Secret Scan / IaC Scan（依專案需要）
      ↓
Pull Request
      ↓
Required Review / CI Gate
      ↓
Approved Merge
      ↓
Deployment
      ↓
Verification + Native Evidence
```

對 Agent 下達工作時，不需要在 Prompt 裡重複所有 ISO 規定。例如：

```text
請處理 ISSUE-248 的登入流程修改。
依公司 Governance 與 Secure Development Skill 執行，完成必要測試、PR 與 Evidence；
若涉及超出你 Authority 的 Production 或 IAM 變更，先停止在 approval boundary。
```

Developer Agent 不應因為「CI 通過」就宣稱整個系統符合 ISO 27001；CI Result 只能證明它實際執行的那些 Test／Check 已通過。

---

# 9. DevOps／Infrastructure Agent 使用方式

DevOps 或 Security Agent 應載入：

```text
company-governance
infrastructure-security
```

典型工作包括：

```text
Cloud Configuration
IAM
Secrets
Network Exposure
Backup / Restore
Logging / Monitoring
Vulnerability
Configuration Drift
Deployment
Production Change
```

例如：

```text
檢查 Production Database、Object Storage、Cloud IAM、Backup 與 Logging 的目前狀態，
依 Governance Repository 中的 Control 與 Authority 驗證；
若發現 FAIL，建立 Finding 與修復建議，能在既有自主權限內修復的項目直接處理並保留 Evidence。
```

重要原則是：

```text
Skill 說「不要用 Root Credential」
≠
真正阻止 Root Credential
```

實際的強制層應由 Cloud IAM、Secret Manager、CI/CD Identity、Production Permission 等平台能力實作。

---

# 10. AI CISO 使用方式

AI Executive／CISO 應載入：

```text
company-governance
ai-ciso-governance
```

AI CISO 可以作為日常營運的指揮 Agent，負責讀取：

```text
Risks
Findings
Incidents
Exceptions
Control Status
Supplier Changes
Engineering / Infra Changes
```

再決定優先順序、分派工作與追蹤改善，但它不能自行接受重大 Residual Risk，也不能自行取代 Top Management 做保留給真人的決策。

典型 Prompt：

```text
依目前 Governance Repository、Open Findings、Incidents、Risk 與近期工程變更，
整理今天最需要處理的資訊安全與 ISMS 工作。
能在既有 Authority 內處理的工作直接分派；
需要 Human Approval 的項目整理 Decision Package，不要替我批准。
```

---

# 11. Continuous Assurance 使用方式

Assurance Agent 應載入：

```text
company-governance
continuous-assurance
```

它的工作不是產生漂亮的 Compliance Percentage，而是逐項取得客觀 Evidence，根據 Control Test Criteria 判定狀態。

只允許使用：

```text
PASS
FAIL
UNKNOWN
NOT_TESTED
```

定義如下：

| State | 意義 |
|---|---|
| `PASS` | 客觀 Evidence 證明 Test Criteria 已滿足 |
| `FAIL` | 客觀 Evidence 證明 Requirement 未滿足 |
| `UNKNOWN` | Evidence 缺失、過期、無法取得或不足 |
| `NOT_TESTED` | 尚未執行該 Control Test |

例如：

```text
請驗證 A.8.13 對應的 Backup Controls。
從 Governance Repository 讀取公司實際 requirement 與 Evidence Source，
檢查最近的 Backup Job 與 Restore Test；只依客觀 Evidence 判斷 PASS／FAIL／UNKNOWN／NOT_TESTED。
FAIL 時建立 Finding，不要自行假設 Control Effectiveness。
```

Continuous Assurance 不等同於 ISO/IEC 27001 Clause 9.2 的獨立 Internal Audit。它可以準備 Audit Evidence、抽樣與 Finding Candidate，但一人公司仍建議由外部且具適任性與獨立性的人員執行正式 Internal Audit。

---

# 12. Evidence 怎麼處理？

這套 Skill 刻意不建立 Evidence Warehouse。能留在原生平台的 Evidence 就留在原生平台，Governance Repository 只記穩定的 Evidence Pointer 與驗證結果。

常見 Evidence Source：

```text
GitHub
  → Commit / PR / Review / Branch Protection / Audit Log

CI/CD
  → Build / Test / SAST / SCA / Secret Scan / Deployment Result

Cloud Provider
  → IAM / Audit Log / Network / Encryption / Backup / Config

Monitoring / SIEM
  → Security Event / Alert / Incident Timeline

Issue Tracker
  → Change / Finding / CAPA / Approval / Exception
```

Agent 產生的摘要只能用來整理 Evidence，不能取代原始 Evidence。

---

# 13. Exception 怎麼處理？

如果現實情況無法遵循某項 Control，不要直接繞過，也不要叫 Agent 假裝 PASS。

應建立 Exception，至少記錄：

```text
Requirement
Reason
Risk
Compensating Control
Owner
Approval
Expiry Date
Review Condition
```

例如某 Critical Library 暫時無法升級，可以建立限期 Exception，加上 WAF Rule、Network Isolation 或額外 Monitoring 等 Compensating Control，再由 Authority Model 決定是否需要 Human Approval。

---

# 14. 如何把 Skill 接到真正的強制控制？

Skill 本身不是防火牆，也不是 IAM。正式導入時應把 Governance 要求落到現有平台，例如：

| Governance Requirement | 建議 Enforcement |
|---|---|
| 禁止直接 push `main` | GitHub Branch Protection |
| 必須通過 CI 才能 Merge | Required Status Checks |
| Agent 不得直接操作 Production | Cloud IAM／Environment Permission |
| Production Secret 不得進 Git | Secret Manager＋Secret Scan |
| Critical Vulnerability 阻擋 Release | CI/CD Security Gate |
| Production Change 必須可追蹤 | PR＋Deployment Log＋Change Record |
| Agent 使用獨立 Identity | Service Account／Workload Identity |
| 高風險操作需批准 | Environment Approval／Privileged Workflow |

優先使用既有平台能力，不要為了這套 Skill 另外開發一套 Policy Engine。

---

# 15. 建議的第一階段導入順序

不要一次把所有 93 個 Annex A Controls 全部工程化。第一輪建議先讓最常用的工作流程真正跑起來：

```text
1. 建立 Governance Repository
2. 確認 ISMS Scope 與 Authority Model
3. 建立實際 Agent Registry
4. 盤點 Source Code / Cloud / Data / AI Provider 等 Assets
5. 完成初始 Risk Assessment
6. 完成 SoA Applicability 判斷
7. Developer Agent 導入 Secure Development Skill
8. DevOps / Security Agent 導入 Infrastructure Security Skill
9. GitHub / CI/CD / IAM 建立必要的不可繞過控制
10. Assurance Agent 開始取得真實 Evidence
11. Finding → Corrective Action → Re-test 開始形成閉環
12. AI CISO 開始進行日常治理與 Management Review Preparation
```

重點不是先把文件全部寫完，而是讓至少一條真實 Software Development Workflow 和一條真實 Infrastructure Workflow 可以完整留下治理與 Evidence。

---

# 16. 日常運作範例

假設 Developer Agent 要修正 Production API：

```text
AI Executive / CISO
    ↓
建立／確認工作需求
    ↓
Developer Agent
company-governance + secure-development