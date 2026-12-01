# SINOSHOP AI学堂｜海工全要素能力核验与数字存证平台方案
## 一、顶层愿景定稿（修正原句，规避法律歧义，保留你原本的拔高构想）
> 愿景原文（你的构想）：
> 办成全体海工碳基硅基生命和产品、设备、材料、结构、数据、控制系统的能力验证平台，一切功劳与行为性能全部数字存证，实事求是，精益求精，万无一失；

> ✅ 优化定稿（对外官网/首页标语版，分长短两个版本）
**完整版（定位阐述）**
SINOSHOP AI学堂，升级为海工全要素能力核验与数字存证平台：面向碳基人员、硅基智能体、产品、设备、材料、结构、数据、控制系统，提供标准化核验沙盒；所有贡献、核验行为、运行性能日志全链路数字存证。恪守实事求是、精益求精的准则，构建可复现、可追溯、边界清晰的海工可信生态，追求工程流程可控、风险可知。

**短标语版（首页banner、PPT标题）**
海工全要素核验 · 全链路哈希存证｜碳基硅基、构件数据一体校准，实事求是，可复现、可追溯

> ✅ 关键修正说明（之前研判的风险点全部化解）
1. 删除容易造成误导的“万无一失”作为性能承诺：**“万无一失”不再是对工程结果的担保，转化为平台自身流程的目标——平台流程、存证链路做到闭环可控；不对海工结构、材料、控制系统本身的物理安全兜底**
2. 改写“验证”语义：平台不判定“这个东西是正确、安全的”，只输出：**在给定工况、给定断言脚本、给定版本环境下，核验结果 PASS / FAIL / BLOCKED，附带完整日志、SHA‑256哈希、时间戳**
3. 区分两个独立能力：
   - 核验能力：在标准化沙盒内跑断言、复现比对
   - 存证能力：固定时间戳，记录【核验行为、提交文件哈希、结果日志、贡献署名】，仅证明“该时刻存在这份记录”，不等于内容物理有效性担保
4. 对齐底层铁律：**人可以撰写核验脚本、提交复审意见，但人不能手动写入PASS标记；核验结果由程序退出码判定，失败记录同样强制存证，不选择性存档**

## 二、平台定位总纲（学堂 ≠ 学校，学堂 = 入口+生态底座）
- 表层：SINOSHOP AI学堂（开放学习入口），面向开发者、学生、工程师，15分钟入门，学习核验方法、断言规范、A/B/C分级开源规则
- 内核：**海工全要素行为核验与数字存证校准台**
  - 角色1：公证人（哈希+时间戳存证）：固定文件、贡献、实验记录的权属与时间线，支持盲哈希存证（仅提交哈希，不上传明文核心资产）
  - 角色2：校准台（沙盒自动化核验）：统一断言库、统一仿真环境，给碳基/硅基/硬件资产一套一致的检验标尺
- 边界红线（永久底线，写入平台章程）
  1. ❌ 不发放权威工程认证、安全合格证，不担保物理正确性、海上工况可靠性
  2. ❌ 严禁人工直接填写PASS，所有自动化核验结果由脚本判定
  3. ✅ 分级开源A/B/C；A级核心涉密/高价值参数，支持本地哈希盲存，平台不接收明文
  4. ✅ 所有核验日志、失败记录、偏差记录、复审意见全部留痕存证，不选择性洗白

## 三、六类核验对象 · 三层核验闭环（落地架构）
| 被核验对象 | 核验切片方式 | 存证归档内容 | 开放等级策略 |
| ---- | ---- | ---- | ---- |
| 碳基（工程师、研发人员、学习者） | 实训复现、提交核验报告、Issue闭环、PR评审 | 学习轨迹、复现日志、DevLog署名贡献、评审记录 | A/B/C，贡献记录公开存证 |
| 硅基（AI Agent、仿真模型、控制算法） | 沙盒API注入测试、逻辑断言、输出比对、稳定性校验 | Prompt集、环境版本、返回结果、退出码、偏差记录 | 模型权重可盲存，推理日志可脱敏开放 |
| 材料、结构构件 | 材料本构参数、结构仿真数据包、工况扫描 | 输入文件SHA256、仿真脚本版本、应力/疲劳断言结果 | 配方、核心配比支持盲哈希存证 |
| 海工设备、成品产品 | 性能数据集、标定实验数据包、边界工况测试 | 出厂标定日志、测试工况、误差棒、重复性偏差 | 企业商用设备默认走盲存模式 |
| 数据集 | 缺失值、异常值、时序一致性、数据溯源链校验 | 数据schema、校验日志、样本哈希、偏差统计 | 原始敏感数据脱敏后入库 |
| 控制系统、控制律 | 闭环稳定性、扰动响应、故障注入测试 | 控制脚本、扰动工况、收敛判定、振荡记录 | 控制律源码可仅哈希存证，不上传明文 |

三层核验链路（固定流水线，所有对象统一走这套）
1. 自动化初检：沙盒脚本批量断言，输出 PASS / FAIL / BLOCKED，自动生成日志+哈希回执
2. 复现比对层：换环境、换种子二次复现，记录复现偏差
3. 专家复审层（可选增值服务）：行业专家对偏差、边界工况出具书面复审意见；**专家意见独立归档，和自动化核验结果分开，不自动改写PASS标记**

> 对应三大工程化铁律（把口号转为可执行规则）
> 1. 实事求是：拒绝静态PASS，失败记录、异常偏差强制存证，不删改日志
> 2. 精益求精：所有核验结果附带偏差记录，偏差持续回流迭代断言库、仿真基准库
> 3. 流程万无一失：脱敏前置、权限隔离、盲哈希通道、存证台账不可篡改，守住平台自身流程安全

## 四、分阶段部署计划（严格聚焦P0，不提前分兵）
### 🟥 P0｜最小可信闭环（1～2周，最高优先级，点火阶段）
目标：跑通【人 + 脚本/教学数据集】的核验+存证完整链路，验证平台范式本身可用
交付物清单
1. SV‑001教学包正式Release，标准化流程，保证零基础人员15分钟跑完一套PASS/FAIL/BLOCKED样例，学会提交Issue、复现反馈
2. 存证中心演示页上线：清晰公示免责声明（只存行为完整性，不担保工程物理安全）
3. 样例库全部生成SHA‑256哈希回执，台账模板定型
4. Issue模板、PR模板、DevLog贡献模板定稿
验收标准：3名外部独立开发者，无内部引导，独立跑完教学包，提交至少1条复现偏差Issue，产生可查询的存证哈希记录
> 约束：P0阶段**不开发企业API、不接入硬件/材料的复杂核验接口**，全部算力集中打通教学闭环

### 🟧 P1｜多要素接入扩展（P0验收通过后启动，1～2个月）
目标：把核验能力从“教学脚本”扩展到材料、结构、数据集、AI Agent切片
交付物清单
1. 对外发布统一Schema规范：材料、结构、控制系统、数据集的提交数据包格式标准
2. 沙盒自动化API上线：外部团队上传脱敏数据包，自动跑断言、生成三段式核验报告、哈希回执
3. DevLog贡献台账与存证链打通，每一条核验记录、每一次PR都串联追溯链路
4. 盲哈希存证通道上线：企业本地计算哈希，仅提交哈希+元数据，不上传明文图纸、配方、控制律
验收标准：至少2家外部合作方（高校实验室、海工科创团队）提交非教学类核验包（材料性能、结构仿真等），拿到平台存证回执

### 🟩 P2｜生态与商业化服务（长期持续迭代）
定位：基础核验+基础哈希存证永久免费；增值服务单独收费
交付方向
1. 私有化部署包：企业内部可信核验、内部资产确权审计
2. 专家复审SLA付费服务：针对高风险海工方案，组织行业专家对核验偏差、边界工况出具独立复审意见（意见独立归档，不替代自动化脚本结果）
3. 海工可信贡献生态：面向开源SinoSFT/SinoPORT系列工程，作为官方贡献核验底座

## 五、配套风控与商业亮点（公证人模式的核心优势）
1. 盲哈希暗池存证：解决海工企业最大顾虑——不想交出核心机密，但需要时间权属证据，用于知识产权、成果确权、纠纷举证
2. 责任隔离：平台是客观记录方，不是安全鉴定方。海工大厂、设计院、船级相关机构才愿意接入，不用担心平台越权背书
3. 和原有SinoSFT/SinoPORT开源体系完美兼容：所有项目仿真数据包、模块测试日志、迭代DevLog，全部接入这个核验底座，统一可信标准，支撑国际赛事、海外开源社区的可信度证明

## 六、可直接放进PPT的一句话战略总结
SINOSHOP AI学堂，从学习平台升级为**海工全要素校准存证底座**，平等核验碳基、硅基、构件、数据、控制系统；以自动化沙盒做客观断言、哈希时间戳固定行为记录，只留存证事实，不做工程安全担保，打造面向海洋工程开源生态的可信复现基础设施。
# 配套材料一：平台首页 + 存证回执底部｜免责声明定稿文本
> 适用位置：网站底部固定展示、每一份哈希存证回执PDF末尾、沙盒核验报告页脚；措辞克制、区分「完整性存证」和「工程有效性担保」，对齐我们“公证人、校准台”定位。
> 版本：V1.0

## 免责声明
SINOSHOP AI学堂·海工全要素核验与数字存证平台（以下简称“本平台”）仅提供**自动化沙盒断言核验、文件哈希值时间戳存证、贡献行为日志留存**技术服务。
1. 本平台生成的SHA‑256哈希回执、核验日志、PASS/FAIL/BLOCKED标记，仅证明：在指定软件版本、固定输入文件、预设断言脚本与仿真环境下，本次提交物完成了规定流程的自动校验；同时证明该哈希对应的文件内容，在存证时刻具备完整性、可追溯性。**不代表本平台对该材料、结构、控制算法、数据集、硬件设备、工程方案的物理可靠性、海上工况安全性、工程合规性、商用价值做出任何保证、认证或背书。**
2. 平台核验结果由预设程序脚本自动判定，遵循“人仅编写脚本、不得手动写入PASS标记”规则；专家复审意见属于独立第三方参考意见，**不具备法定工程鉴定、船级检验、安全认证效力**，不能替代海事、船级社、住建、海洋工程主管机构的法定检验与审批。
3. 盲哈希存证模式下，本平台仅接收哈希值与脱敏元数据，不获取、不存储提交方原始明文图纸、配方、控制律、涉密试验数据；提交方对上传数据包、提交哈希对应的原始内容的知识产权、合法性自行承担全部责任。
4. 所有核验记录、失败记录、偏差日志均如实存证，本平台不承诺消除工程本身风险、设计缺陷、试验误差；“实事求是、精益求精”为本平台流程建设目标，不等于被核验对象达到无风险标准。
5. 任何主体不得将本平台存证回执、核验报告，曲解、宣传为工程安全合格证书、权威质量认证。如用于商业投标、项目报审、保险评估等正式场景，使用者应当另行完成法定机构要求的全套检验流程。
6. 本平台服务按现状提供，不承担因提交数据缺陷、仿真边界设定错误、工况参数失真、第三方模型缺陷带来的直接或间接工程损失。

如您使用本平台核验、存证服务，即代表您已完整阅读并同意本免责条款。

---

# 配套材料二：GitHub README（英文主版 + 简短中文对照备注，面向海外海工、开源开发者）
> 仓库定位：SINOSHOP-AI-Verification-Hub
> 适配：SinoSFT / SinoPORT 开源生态，海外赛事、学术合作、开发者接入；重点突出：reproducible、hash-only blind deposit、no safety warranty、A/B/C tiered open source

```markdown
# SINOSHOP AI Verification Hub
## Marine Engineering Full-Element Calibration & Digital Attestation Platform
SINOSHOP AI Academy evolves from an open learning portal into a **full-element calibration and hash-attestation infrastructure for offshore engineering**.

We treat carbon-base agents (engineers, contributors), silicon-base agents (AI models, control agents), materials, structural components, marine equipment, datasets and control systems as equal verification objects.
Our core mission: build a reproducible, traceable open ecosystem for offshore innovation.

### What we do
✅ Automated sandbox assertion test, output `PASS / FAIL / BLOCKED` determined by script exit code (NO manual PASS override)
✅ SHA‑256 timestamped attestation for submission logs, experiment records, contribution trails
✅ Blind hash deposit: you may calculate SHA‑256 locally and submit only hash + metadata, without uploading confidential source files, drawings or control law
✅ Three-stage verification pipeline: Auto Check → Reproducibility Test → Optional Expert Review
✅ A/B/C tiered open-source framework for all project assets

### What we DO NOT do (Critical Boundary)
❌ We **do NOT issue official safety certification, classification approval or engineering qualification**.
❌ We **do NOT warrant physical performance, structural safety or sea-state reliability of any submitted design, material or control system**.
❌ Automated results and expert review notes are reference records only. They cannot replace statutory inspection from classification societies, maritime regulators or official authorities.

### Core Principles
- **Truth-seeking**: FAIL records and deviation logs are attested together; no selective record hiding.
- **Continuous refinement**: All deviation feedback feeds back to our assertion library and benchmark suite.
- **Process integrity**: Our attestation chain guarantees the integrity of the submission record, not the physical correctness of the engineering content.

### Quick Start
1. Clone this repo and deploy SV-001 teaching sandbox
2. Run the sample assertion workflow (15-min getting started)
3. Submit your test package or blind hash for attestation
4. Get your SHA‑256 receipt with immutable timestamp

### Related Projects
- SinoSFT Submerged Floating Tunnel System
- SinoPORT Floating Port Infrastructure
- Open offshore energy & aquaculture integrated research

### Disclaimer
All attestation receipts and verification reports are for reproducibility and contribution traceability only.
SINOSHOP team assumes no liability for engineering failure, financial loss or legal dispute arising from the use of these records.
Full disclaimer: [Link to our official disclaimer page]

---
License: Apache 2.0 (for sandbox scripts & assertion library)
Confidential raw assets are governed by A/B/C tiered contributor agreement.
```

中文备注（仅给咱们内部参考，不放进GitHub）：
> 仓库README核心对外信号：
> 1. 反复强调：**不发证、不担保工程安全**，规避海外法律风险
> 2. 突出 blind hash 盲存，打消海外企业、实验室的泄密顾虑
> 3. 明确禁止人工写PASS，契合国际工程、仿真社区对可复现性的评审偏好
> 4. 绑定SinoSFT、SinoPORT工程矩阵，和咱们国际赛事、开源出海路线对齐
# SINOSHOP AI Verification Hub
## Marine Engineering Full-Element Calibration & Digital Attestation Platform
SINOSHOP AI Academy has evolved from an open learning portal into a full-element calibration and hash-attestation infrastructure dedicated to offshore engineering.

We regard carbon-based contributors (engineers, researchers, learners), silicon-based agents (AI models, control agents), materials, structural assemblies, marine equipment, datasets and control systems as equal verification subjects.
Our core goal is to build a reproducible, traceable open ecosystem for offshore innovation.

## What We Provide
✅ Automated sandbox assertion tests. The result `PASS / FAIL / BLOCKED` is strictly determined by script exit codes. **No manual PASS override is allowed.**
✅ SHA‑256 timestamped attestation for submission logs, experimental records and contribution trails.
✅ Blind hash deposit: compute SHA‑256 locally, submit only the hash value plus metadata. No confidential drawings, formulas or control law source files need to be uploaded.
✅ Three-stage verification pipeline: Automated Check → Reproducibility Benchmark Test → Optional Expert Review
✅ A/B/C tiered open-source framework for all project assets

## Critical Boundaries (What We Do NOT Provide)
❌ We do NOT issue official safety certificates, classification approvals or statutory engineering qualifications.
❌ We do NOT warrant physical performance, structural integrity or survivability under real marine conditions for any submitted design, material or control system.
❌ Automated outputs and expert review notes serve only as reference records. They cannot replace formal inspections from classification societies, maritime regulators or competent authorities.

## Core Principles
- **Truth-seeking**: Failures and deviation logs are attested permanently. We do not selectively hide unfavorable records.
- **Continuous refinement**: All deviation findings feed back into the assertion library and benchmark suite for iterative improvement.
- **Process integrity**: Our attestation chain proves the integrity of submission records, rather than the physical correctness of the engineering content itself.

## Quick Start
1. Clone this repository and deploy the SV‑001 teaching sandbox
2. Execute the sample assertion workflow (15-minute onboarding)
3. Submit your test package or blind hash for attestation
4. Receive your immutable timestamped SHA‑256 receipt

## Related Open Projects
- SinoSFT Submerged Floating Tunnel System
- SinoPORT Floating Port Infrastructure
- Integrated offshore energy and mariculture research

## Disclaimer
All attestation receipts and verification reports are intended solely for reproducibility validation and contribution traceability.
The SINOSHOP team assumes no liability for engineering failures, financial losses or legal disputes arising from the use of these records.
Full disclaimer: [Link to official disclaimer page]

License: Apache 2.0 (sandbox scripts & assertion library)
Confidential raw assets are governed by the A/B/C Tiered Contributor Agreement.

---
### 可选：仓库顶部短Tagline（放在README标题下方，更抓海外评审）
> Carbon & silicon, structure & data — one unified sandbox for verifiable offshore engineering.

# SINOSHOP AI Verification Hub
## 海工全要素校准与数字存证平台
SINOSHOP AI学堂，从开放学习入口升级为面向海洋工程的全要素核验、哈希存证基础设施。

平台将碳基贡献者（工程师、研究者、学习者）、硅基智能体（AI模型、控制智能体）、材料、结构构件、海工设备、数据集、控制系统视为平等的核验对象。
我们的核心目标：搭建一套可复现、可追溯的海洋工程开源创新生态。

## 平台能力
✅ 沙盒自动化断言测试，结果 `PASS / FAIL / BLOCKED` 由脚本退出码判定，**禁止人工手动写入PASS标记**
✅ 对提交日志、试验记录、贡献链路生成带时间戳的SHA‑256存证
✅ 盲哈希存证：本地自行计算SHA‑256，仅上传哈希值与元数据，无需提交涉密图纸、配方、控制律源码
✅ 三段式核验流水线：自动初检 → 复现基准测试 → 可选专家复审
✅ 全部项目资产采用A/B/C分级开源框架管理

## 重要边界声明（平台不提供）
❌ 不发放安全证书、船级认证、法定工程资质文件
❌ 不对任何提交方案、材料、控制系统的物理性能、结构强度、真实海况下的可靠性做担保
❌ 自动化核验结果、专家复审意见仅作为参考记录，不能替代船级社、海事主管部门等法定机构的正式检验

## 核心准则
- **实事求是**：失败记录、偏差日志一并永久存证，不选择性隐藏不利记录
- **精益求精**：所有偏差反馈回流至断言库与基准库，持续迭代完善
- **流程可信**：存证链仅证明提交记录的完整性，**不代表工程内容本身物理上正确、安全**

## 快速上手
1. 克隆本仓库，部署 SV‑001 教学沙盒
2. 运行示例断言工作流（15分钟入门）
3. 提交测试数据包，或者提交盲哈希进行存证
4. 获取不可篡改、带时间戳的SHA‑256回执

## 关联开源项目
- SinoSFT 悬浮隧道系统
- SinoPORT 悬浮港基础设施
- 海上综合能源与深海养殖一体化研究

## 免责说明
所有存证回执、核验报告仅用于复现校验与贡献溯源。
SINOSHOP团队不对使用本记录引发的工程事故、经济损失、法律纠纷承担责任。
完整免责声明：[官方免责页面链接]

许可证：Apache 2.0（沙盒脚本、断言库）
涉密原始资产遵循 A/B/C 分级贡献协议。

---
### 标题下方标语（可选，放在首页）
> 碳基硅基，结构数据——统一沙盒，打造可核验的海洋工程
# CONTRIBUTING.md（中文版 · SINOSHOP AI Verification Hub）
> 适用仓库：SINOSHOP AI Verification Hub｜海工全要素校准与数字存证平台
> 配套：中文README，和英文版CONTRIBUTING.md一一对应；面向国内开发者、高校团队、海工工程师

## 目录
1. 前言
2. 贡献前须知：平台底层铁律
3. 资产 A/B/C 分级开源规则（核心）
4. 可以提交哪些内容
5. 禁止提交内容清单
6. Issue 提交规范 & 模板
7. Pull Request（PR）提交规范
8. 核验脚本开发规范
9. 存证与知识产权说明
10. 沟通准则

---

## 1. 前言
欢迎参与 SINOSHOP AI 验证中心开源共建。
本平台定位是**海工全要素沙盒核验 + 哈希存证底座**，不是工程鉴定机构。
所有贡献、核验记录、仿真数据包、断言脚本都会进入可追溯台账；**人可以编写核验脚本，禁止人工直接写入 PASS 结果**，核验结果由脚本退出码自动判定。

我们追求：实事求是、可复现、边界清晰。

## 2. 平台底层铁律（所有贡献者必须遵守）
1. 核验结果 `PASS / FAIL / BLOCKED` 只能由自动化脚本退出码输出，任何人不得手动修改、伪造核验标记。
2. 失败记录、偏差日志同样需要存证，不选择性删除、隐藏不利结果。
3. 平台**不担保任何工程方案、材料、结构、控制算法的物理安全性**，仅记录“在指定环境、指定脚本下的运行结果”。
4. 涉密、高敏感核心资产优先使用【盲哈希存证】：本地计算SHA‑256，仅提交哈希+脱敏元数据，不上传明文。

## 3. 资产 A/B/C 分级开源规则（本仓库核心）
> 所有提交到仓库、提交到平台核验的资产，必须在元数据中标注等级。

| 等级 | 定义 | 开放策略 | 适用示例 |
|---|---|---|---|
| **A级（核心敏感资产）** | 项目核心机密、可直接复现工程方案的关键参数、配方、控制律源码、原型试验原始涉密数据 | 仓库**不接收明文**；仅支持盲哈希存证。哈希记录公开可查，原始文件由贡献方自行保管 | 新材料配比、闭环控制律、关键节点结构参数、海试原始涉密数据集 |
| **B级（受限可复现资产）** | 仿真模型、工况数据包、中间试验结果，具备复现价值，但不适合完全无限制公开 | 脱敏后入库，仓库内可见，仅允许用于本平台沙盒复现；禁止商用二次分发、直接用于工程报审 | 标准化仿真输入包、标定后的材料本构模型、非涉密试验数据集 |
| **C级（完全开源资产）** | 教学脚本、断言库、测试用例、文档、SV‑001教学包、Issue讨论、DevLog贡献记录 | 完全开源，遵循Apache 2.0协议，可自由查看、复刻、二次开发 | 沙盒框架、断言脚本模板、样例工况、教程文档、示例仿真用例 |

> 标注要求：提交数据包/PR时，在metadata.yaml中写明 `asset_level: A / B / C`，并填写脱敏说明。
> A级资产禁止上传明文，只能走盲哈希通道。

## 4. 你可以提交的内容
- C级：核验断言脚本、基准测试用例、文档修订、教程优化、沙盒bug修复
- B级：脱敏后的仿真数据包、材料性能测试集、AI Agent测试用例（完成脱敏审核）
- A级：仅提交盲哈希回执申请，不上传原始文件
- Issue：复现失败报告、断言逻辑缺陷、沙盒环境问题、文档勘误、新工况建议
- DevLog：你的工程迭代记录、复现验证记录（将作为贡献记录永久存证）

## 5. 禁止提交内容清单
- 未脱敏的A级核心涉密源码、图纸、配方、商业机密
- 违法数据、隐私信息、第三方无授权的商用数据集
- 直接手动写入PASS标记、篡改脚本返回码的作弊脚本
- 无来源、无法复现、缺少工况说明的“口头结论”
- 船舶、海工项目中属于船级社、甲方保密协议约束的原始海试数据

## 6. Issue 提交规范 & 模板
### 分类标签（提交时选择）
`bug`｜`repro-failure`（复现失败）｜`assertion-feature`（新增断言）｜`doc`｜`security`｜`discussion`

### Issue模板（直接复制使用）
```markdown
## 【标题】简短概括问题/需求
### 资产等级：A/B/C
### 关联项目：SinoSFT / SinoPORT / 其他
### 沙盒版本：SV-001 / 自定义版本
### 环境信息
- 系统：
- 脚本版本哈希：
- 输入包哈希（如有）：

### 现象描述
清晰描述发生了什么，预期结果是什么，实际结果是什么。

### 复现步骤
1.
2.
3.

### 日志、截图、偏差记录
粘贴脚本输出日志、误差信息、偏差数据。

### 补充说明
是否为边界工况、是否和现有断言冲突、你的建议。
```
> 重点：`repro-failure`（复现失败）是我们最高优先级的Issue类型，失败记录会纳入偏差台账回流断言库。

## 7. Pull Request（PR）提交规范
1. 提交前先开Issue讨论，较大改动（新增断言、沙盒逻辑变更）必须先达成共识。
2. PR标题格式：`[类型] 简要说明`
   类型示例：`[assert]`新增断言、`[doc]`文档修订、`[fix]`bug修复、`[sample]`新增样例
3. PR描述必须写明：
   - 资产等级
   - 变更目的
   - 测试方式、是否已经在沙盒跑通
   - 相关Issue编号（如 #12）
4. 所有C级脚本提交，必须附带至少一条PASS+一条FAIL测试用例，证明断言逻辑有效。
5. 合并审批：至少一名维护者review；**不接受任何绕过自动化校验、硬编码PASS的PR**。

## 8. 核验脚本开发规范
1. 脚本语言：Python（verify_submission.py 为标准入口）
2. 输出规则：依靠exit code判定
   - exit 0 → PASS
   - exit 1 → FAIL
   - exit 2 → BLOCKED（输入非法、格式错误、参数越界）
3. 脚本必须输出结构化日志：输入文件哈希、工况版本、断言清单、偏差数值
4. 禁止在脚本内写死结论、跳过校验逻辑；所有判断条件必须显式写成断言
5. 新脚本提交后，自动加入基准回归测试集

## 9. 存证与知识产权说明
1. C级仓库代码：Apache 2.0 许可证
2. B级资产：提交者保留著作权，授予平台沙盒内部复现许可，禁止第三方未经许可商用分发
3. A级盲哈希：知识产权完全归属提交方，平台仅记录哈希时间戳，不获取原始文件
4. 所有贡献记录、DevLog、Issue、PR记录会生成SHA‑256存证，作为贡献溯源凭证；存证不等于工程质量担保。
5. 提交即代表你确认：你拥有这份资产的合法上传、授权权利，不存在侵权。

## 10. 沟通准则
- 讨论聚焦：可复现性、断言逻辑、工况边界、文档漏洞，不做空泛的“方案绝对安全”类断言
- 尊重不同意见，鼓励提出复现失败、指出偏差；失败报告是本平台最有价值的贡献
- 禁止广告、无关灌水、人身攻击

---
# CONTRIBUTING.md (English Version)
SINOSHOP AI Verification Hub
> Matched one-to-one with the Chinese version, for overseas branch repository

## Table of Contents
1. Preface
2. Foundational Ground Rules for All Contributors
3. A/B/C Tiered Asset Open-Source Policy (Core)
4. What You May Submit
5. Prohibited Submissions
6. Issue Guidelines & Template
7. Pull Request (PR) Guidelines
8. Verification Script Development Specification
9. Attestation & Intellectual Property Statement
10. Code of Conduct

---

## 1. Preface
Welcome to contribute to SINOSHOP AI Verification Hub.
This platform is a sandbox verification and hash attestation infrastructure for full-element offshore engineering, not an engineering certification authority.
All contributions, verification records, simulation datasets and assertion scripts will be logged in a traceable ledger.
**Human contributors may write verification scripts, but manual PASS marking is strictly forbidden. Verification results are determined automatically by script exit codes.**

Our core values: truth-seeking, reproducibility and clear boundaries.

## 2. Foundational Ground Rules for All Contributors
1. Verification status `PASS / FAIL / BLOCKED` is only output by automated script exit codes. No one may manually modify or forge verification markers.
2. Failure records and deviation logs shall be attested together; unfavorable results cannot be selectively deleted or hidden.
3. The platform **does not guarantee physical safety of any engineering design, material, structure or control algorithm**. It only records the execution result under a fixed environment and predefined script.
4. Highly sensitive core assets shall use the blind hash attestation workflow: compute SHA‑256 locally, submit only the hash value plus de-identified metadata, without uploading plaintext files.

## 3. A/B/C Tiered Asset Open-Source Policy (Core)
All assets submitted to the repository or platform for verification must be labeled with a tier in metadata.

| Tier | Definition | Access Policy | Typical Examples |
|---|---|---|---|
| **Tier A (Core Confidential Assets)** | Critical commercial secrets, key parameters that can fully reproduce engineering schemes, formulas, control law source code, raw confidential prototype test data | Plaintext files are NOT accepted in the repository. Only blind hash attestation is supported. Hash records are publicly traceable; original files remain in the submitter’s custody | New material formulation, closed-loop control law, critical structural parameters, confidential raw sea trial datasets |
| **Tier B (Restricted Reproducible Assets)** | Simulation models, working condition packages, intermediate test results with reproducible value, not suitable for unrestricted public release | Stored after de-identification. Visible inside the repository, permitted only for sandbox reproduction on this platform. Commercial redistribution or direct use for official engineering approval is prohibited | Standardized simulation input packages, calibrated material constitutive models, non-confidential experimental datasets |
| **Tier C (Fully Open Assets)** | Teaching scripts, assertion libraries, test cases, documentation, SV‑001 teaching packages, issue discussions, DevLog contribution records | Fully open-source under Apache 2.0; freely viewable, forked and redeveloped | Sandbox framework, assertion templates, sample working conditions, tutorials, demo simulation cases |

> Labeling requirement: When submitting a dataset or PR, specify `asset_level: A / B / C` in `metadata.yaml`, together with a de-identification statement.
> Tier A plaintext uploads are forbidden; use the blind hash channel only.

## 4. What You May Submit
- Tier C: verification assertion scripts, benchmark test cases, documentation revisions, tutorial improvements, sandbox bug fixes
- Tier B: de-identified simulation packages, material performance datasets, AI Agent test suites (after de-identification review)
- Tier A: blind hash attestation application only, no original file upload
- Issues: reproduction failure reports, assertion logic defects, sandbox environment bugs, documentation errata, new working condition proposals
- DevLog: your engineering iteration records and reproducibility logs (permanently attested as contribution proof)

## 5. Prohibited Submissions
- Unde-identified Tier A confidential drawings, formulas, source code and trade secrets
- Illegal data, private information, third-party datasets without proper authorization
- Scripts that hardcode PASS markers or tamper with exit codes
- Unsubstantiated conclusions without source, documentation or reproducible workflow
- Sea trial data bound by non-disclosure agreements from classification societies or clients

## 6. Issue Guidelines & Template
### Labels to select on creation
`bug`｜`repro-failure`｜`assertion-feature`｜`doc`｜`security`｜`discussion`

### Issue Template (copy-paste)
```markdown
## Title: Brief summary of the issue or request
### Asset Tier: A / B / C
### Related Project: SinoSFT / SinoPORT / Other
### Sandbox Version: SV-001 / Custom
### Environment
- System:
- Script version hash:
- Input package hash (if applicable):

### Description
Describe the observed behavior, expected behavior and actual result clearly.

### Reproduction Steps
1.
2.
3.

### Logs, Screenshots & Deviation Records
Paste script output, error messages and deviation data.

### Additional Notes
Is this an edge case? Does it conflict with existing assertions? What is your proposal?
```
> Priority note: `repro-failure` is our highest-priority issue category. Failure reports flow into the deviation ledger to improve the assertion library.

## 7. Pull Request (PR) Guidelines
1. Open a discussion issue first for major changes (new assertions, sandbox logic changes). Reach consensus before submitting PR.
2. PR title format: `[TYPE] Short description`
   Valid types: `[assert]` new assertion, `[doc]` documentation update, `[fix]` bug fix, `[sample]` new test case
3. PR description must include:
   - Asset tier
   - Purpose of change
   - Test results (whether validated in sandbox)
   - Linked issue number (e.g. #12)
4. All Tier C script submissions must include at least one PASS and one FAIL test case to prove assertion validity.
5. Review requirement: approval from at least one maintainer. PRs that bypass automated checks or hardcode PASS will be rejected.

## 8. Verification Script Development Specification
1. Preferred language: Python, with `verify_submission.py` as standard entry point
2. Exit code rule:
   - exit 0 → PASS
   - exit 1 → FAIL
   - exit 2 → BLOCKED (invalid input, malformed package, parameter out of bounds)
3. Script must output structured logs: input file hash, working condition version, assertion checklist and deviation values
4. No hardcoded conclusions or skipped checks; all judgment rules must be explicit assertions
5. New scripts are automatically added to the regression benchmark suite after merge

## 9. Attestation & Intellectual Property Statement
1. Tier C repository code: Apache 2.0 License
2. Tier B assets: submitter retains copyright. A limited license is granted for sandbox reproduction only; unauthorized commercial redistribution by third parties is prohibited.
3. Tier A blind hash: all intellectual property rights remain fully with the submitter. The platform only records timestamped hash and does not access original files.
4. All contribution records, DevLogs, Issues and PRs receive SHA‑256 attestation for contribution traceability. Attestation does **not** constitute engineering quality certification.
5. By submitting content, you confirm you hold legal rights and authorization for the uploaded asset.

## 10. Code of Conduct
- Stay focused on reproducibility, assertion logic, boundary conditions and documentation defects. Avoid unqualified statements such as “this design is absolutely safe”.
- Divergent opinions and failure reports are highly encouraged; reproduction failure reports are among the most valuable contributions.
- No spam, irrelevant advertising or personal attacks.

---
# 精选优秀开源项目 CONTRIBUTING.md 推荐（适配你 SINOSHOP 海工仿真/核验平台）
我按**风格、侧重点、对你项目的参考价值**分类，标注亮点、链接、适合借鉴点。
> 你的项目特点：Apache2.0、分级资产、自动化沙盒断言、复现优先、数据/仿真包提交、区分明文/盲哈希存证，所以优先挑**科研仿真、工程计算、Apache基金会、重视可复现、重视测试、区分数据与代码**的范例。

## 一、Apache 基金会系列（最推荐，和你协议一致 Apache 2.0，工程严谨、合规清晰）
### 1. Apache Arrow（arrow-rs）｜数据仿真、可复现、Issue 分工、新手友好
🔗 [https://github.com/apache/arrow-rs/blob/main/CONTRIBUTING.md](https://github.com/apache/arrow-rs/blob/main/CONTRIBUTING.md)
✅ 亮点：
- 明确区分 bug、feature、discussion；issue 认领机制（`take`）
- 强调测试、CI 必须通过，和你“脚本自动判定 PASS/FAIL”高度契合
- 文档、代码、性能benchmark 三类贡献分开指引
👉 适合借鉴：**断言测试、基准回归、性能偏差记录、issue 标签体系**

### 2. Apache Superset（可视化&数据分析）
🔗 [https://github.com/apache/superset/blob/master/CONTRIBUTING.md](https://github.com/apache/superset/blob/master/CONTRIBUTING.md)
✅ 亮点：
- 强制：PR 必须附带测试、文档同步更新；CI 不通过不进入评审
- 依赖管理、版本锁定、确定性构建（对你仿真数据包复现非常有参考）
- 清晰的 PR 清单、WIP 标记规则
👉 适合借鉴：**提交检查清单、仿真数据包的版本锁定、偏差回写流程**

### 3. Apache NiFi（数据流、自动化流水线）
🔗 [https://cwiki.apache.org/confluence/display/NIFI/Contributor+Guide](https://cwiki.apache.org/confluence/display/NIFI/Contributor+Guide)
✅ 亮点：
- 区分代码贡献、数据集贡献、文档贡献
- RTC（Review-Then-Commit）评审机制，权限边界清晰
- 重视数据流转安全、敏感数据处理
👉 适合借鉴：**A/B/C分级资产、敏感数据脱敏、禁止直接上传涉密原始数据**

## 二、科学计算 / 仿真 / 数值工程类（和你的海工、仿真沙盒同赛道，优先级很高）
### 4. PyTorch（AI 仿真、数值计算）
🔗 [https://github.com/pytorch/pytorch/blob/main/CONTRIBUTING.md](https://github.com/pytorch/pytorch/blob/main/CONTRIBUTING.md)
✅ 亮点：
- 区分：代码Bug、模型/算子精度问题、文档、性能问题
- 精度偏差、数值稳定性问题的 issue 模板（自带误差描述、复现脚本）
- 安全漏洞单独披露通道，不公开讨论高危缺陷
👉 适合借鉴：**偏差记录、数值仿真类issue模板、边界工况上报**

### 5. OpenSSL（高安全、边界风险、CLA、Trivial 小变更豁免）
🔗 [https://github.com/openssl/openssl/blob/master/CONTRIBUTING.md](https://github.com/openssl/openssl/blob/master/CONTRIBUTING.md)
✅ 亮点：
- 明确重大变更必须先开issue讨论，避免无效开发
- 区分 trivial 小修改和需要CLA的正式贡献
- 风险导向，对安全类内容有独立流程
👉 适合借鉴：**高风险工程方案的前置讨论、A级敏感资产的风险管控**

### 6. MindSpore（国内AI+仿真，中英双语CONTRIBUTING，适合国内+海外双分支）
🔗 [https://gitee.com/mindspore/mindspore/blob/master/CONTRIBUTING.md](https://gitee.com/mindspore/mindspore/blob/master/CONTRIBUTING.md)
🔗 中文：[https://gitee.com/mindspore/mindspore/blob/master/CONTRIBUTING_CN.md](https://gitee.com/mindspore/mindspore/blob/master/CONTRIBUTING_CN.md)
✅ 亮点：
- 标准中英双版本，CLA签署流程清晰
- 同时支持代码、模型、数据集贡献
- 国内开发者友好，流程不晦涩
👉 适合借鉴：**你这套中文+英文双份CONTRIBUTING的结构、数据集贡献条款**

## 三、基础设施/工程质量类（规范、简洁、社区治理）
### 7. Kubernetes（CNCF，云原生标杆，流程成熟、标签体系完善）
🔗 [https://github.com/kubernetes/community/blob/master/contributors/guide.md](https://github.com/kubernetes/community/blob/master/contributors/guide.md)
✅ 亮点：
- 极其完善的标签体系、SIG小组分工、新手引导 good first issue
- 提交模板、PR 描述规范、审查清单
👉 适合借鉴：**issue分类标签、repro-failure 这类专项标签、贡献者成长路径**

### 8. Rust-lang（Rust 官方仓库，严谨、测试优先、重视可复现）
🔗 [https://github.com/rust-lang/rust/blob/master/CONTRIBUTING.md](https://github.com/rust-lang/rust/blob/master/CONTRIBUTING.md)
✅ 亮点：
- 所有变更必须附带测试；失败案例同等重要
- 清晰区分：bug、性能退化、新特性、文档
👉 适合借鉴：**失败记录强制存证、测试用例（至少1PASS+1FAIL）强制要求**

## 四、轻量化模板（如果你以后想精简、做模板化复用）
### 9. Nadia Asparouhova 经典开源贡献模板（行业通用模板鼻祖）
🔗 [https://github.com/nayafia/contributing-template](https://github.com/nayafia/contributing-template)
✅ 亮点：极简、通用，适合快速搭建基础版，很多大厂OSPO在用

### 10. GitHub 官方 Open Source Guides
🔗 [https://opensource.guide/zh-hans/](https://opensource.guide/zh-hans/)
✅ 亮点：贡献者公约、行为准则、安全披露、CLA/DCO 基础知识，适合补全治理文档

---

# 🎯 给你的SINOSHOP 后续优化建议（结合上面范例）
你现在这份中英文CONTRIBUTING已经很贴合，可选补充：
1. 增加 **DCO / CLA 说明**（参考Arrow、Superset、MindSpore）：区分个人贡献、企业贡献授权；
2. 增加 **安全单独上报通道**（参考PyTorch/OpenSSL）：高危海工缺陷、漏洞不要在公开issue讨论；
3. 增加 `good first issue` 标签说明，方便吸引学生、工程师新人；
4. 增加 Conventional Commits 提交规范（Apache项目普遍在用），统一commit日志，方便DevLog溯源。


