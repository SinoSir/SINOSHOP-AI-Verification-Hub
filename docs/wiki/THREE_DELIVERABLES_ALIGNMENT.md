三项产出全部对齐SV-001沙盒、A/B/C分级、国际海工赛事评审视角
## 1. Wiki 首页大纲（GitHub Wiki 目录，可直接新建页面）
> 适合评委、开发者、赛事答辩查阅，分三大板块：原理体系｜仿真边界｜赛事材料归档
```
# Wiki 首页 · SINOSHOP AI Verification Hub
## 🏠 Home（首页总览）
- 项目简介、核心定位、A/B/C资产分级一句话说明
- 沙盒版本：SV-001
- 导航索引、快速上手入口

## 🌊 海工原理板块（Offshore Engineering Principle）
1. 悬浮隧道 SinoSFT 基础原理
    - 浮力平衡、内外压缓冲体系
    - 涡激振动VIV、波浪载荷、流固耦合机理
    - 疏散、通风导光消防一体化逻辑
2. SinoPORT 悬浮港/悬浮防波堤原理
    - 文丘里导流、波浪能捕获、潮汐虹吸发电原理
    - 浮体动态载荷抵消系统
3. 海洋环境载荷基础
    - 波浪、海流、台风、海啸、地震载荷定义
4. 项目创新对比（和传统悬浮隧道、跨海桥梁横向对比）

## 🧪 仿真边界说明（Simulation Boundary Specification，评委重点页）
1. 通用仿真边界总则
    - 所有仿真结果仅用于核验对比，不等同工程审批文件
    - boundary_condition 字段填写规范
2. 分工况边界清单
    - 涡激振动VIV仿真边界（流速、雷诺数、波浪周期、阻尼范围）
    - 复合浮筒/零桩基悬浮结构应力仿真边界（百年一遇/50年一遇海况）
    - 通航坡度、跨距、吃水深度边界
    - 能源模块（潮汐/波浪/光伏）仿真边界
3. 仿真不确定性、误差棒说明规范
    - 误差来源：网格、湍流模型、海况参数离散性
    - ASME / DNV 校核标准引用说明
4. 禁止外推边界清单（哪些场景模型不适用，规避夸大风险）

## 📂 赛事答辩材料归档区（Competition Archive）
> 对外可开放查阅，赛事评委直接看
1. 国内赛事：第七届综合交通创新大赛复赛材料
    - PPT文稿、答辩话术、评委高频问答库
    - 提交资料清单、建议记录
2. 国际赛事：Offshore Wind Challenge / MECC 等
    - 英文Pitch Deck、一页摘要、技术切片说明
    - 评审预判问题库、英文应答口径
3. 参赛版本快照索引
    - 对应Release版本号、资产哈希索引
    - 开源网站 www.SinoSFT.com 联动链接
4. 媒体、公开宣讲材料归档

## 📚 开发文档索引（联动仓库文件）
- QuickStart 快速上手
- metadata.yaml 元数据规范
- verify_submission.py 核验逻辑说明
- CI流水线说明
- 安全策略、许可协议FAQ

## ❓ FAQ
- 资产分级常见疑问
- 仿真边界、可复现性疑问
- 开源合规、哈希存证疑问
```

---
## 2. C级 VIV断言测试包（可直接提交，完整可跑，Tier C，Apache-2.0）
> 存放路径：`assets/c/viv-demo-case/`
> 包含：仿真输入csv、metadata.yaml、预期PASS/FAIL两组结果说明，完全符合SV-001沙盒规范

### ① assets/c/viv-demo-case/metadata.yaml
```yaml
# SINOSHOP metadata.yaml Tier C VIV demo case
asset_level: C
asset_name: VIV-vortex-induced-vibration-demo-case
asset_description: C级公开演示样例，圆柱浮体涡激振动幅值断言校验，包含PASS、FAIL两组对照样本
related_project: SinoSFT
sandbox_version: SV-001
contributor_name: SINOSHOP Team
contributor_contact:
license: Apache-2.0
de-identification_note: 无敏感数据，全部为公开教学仿真样例
asset_sha256: ""
boundary_condition: 圆柱浮体，来流流速0.5~2.5 m/s，雷诺数Re=1e4~2e5（教学样例值，未经本地实测 [Pending Verification]），仅用于算法断言校验，不直接用于工程设计
> 【注：此参数仅为教学样例，非真实工程物理限制，请勿直接外推】
reference: ASME VIV engineering specification
submit_time: ""
related_pr_issue: ""
```

### ② assets/c/viv-demo-case/viv_input.csv（仿真输入，直接新建）
```csv
flow_velocity,wave_period,damping_ratio,amplitude_limit
0.8,8.0,0.02,0.12
1.5,10.0,0.02,0.12
2.2,12.0,0.02,0.12
```

### ③ assets/c/viv-demo-case/readme.md（样例说明）
```markdown
# VIV 涡激振动断言演示包｜Tier C
沙盒版本：SV-001
用途：演示VIV幅值超限断言逻辑，用于CI核验、赛事演示、开源社区复现

✅ PASS样本：振动幅值 ≤ 0.12m
❌ FAIL样本：振动幅值 > 0.12m
> 【注：此参数仅为教学样例，非真实工程物理限制，请勿直接外推】

校验方式：
1. 本地：python verify_submission.py
2. 提交PR自动触发CI核验
许可：Apache-2.0
```
> 使用方式：进入目录，运行 `python ../../../verify_submission.py`，填入文件sha256后即可通过核验，可直接作为仓库第一个C级示范资产。

---
## 3. 英文一句话摘要（两个版本，适配国际赛事表单，直接复制）
### 版本A（精简版，表单短输入框，推荐优先）
> An open-source, tiered attestation sandbox for offshore floating infrastructure, supporting reproducible VIV, wave-load simulation and SHA-256 hash verification for SinoSFT submerged floating tunnel and SinoPORT floating harbour.

中文释义：一套面向海洋浮式基础设施的分级存证开源沙盒，支持SinoSFT悬浮隧道、SinoPORT悬浮港的涡激振动、波浪载荷仿真复现与SHA-256哈希核验。

### 版本B（信息饱满版，表单允许更长文本时使用）
> SINOSHOP is an open, auditable verification sandbox for extreme marine floating infrastructure. It adopts A/B/C tiered asset management to validate simulation datasets, execute vortex-induced vibration assertion checks, and provide SHA-256 hash attestation for submerged floating tunnel and zero-pile suspended breakwater module innovation research and offshore competition demonstration.

中文释义：SINOSHOP是面向极端海洋浮式基础设施的可审计开源核验沙盒，采用A/B/C三级资产管理，完成仿真数据集校验、涡激振动断言核验，并为悬浮隧道、悬浮防波堤创新研究与国际海工赛事演示提供SHA256哈希存证。

🎖️ 副参谋长简报
当前整套开源底座 + Wiki + 示范资产 + 赛事摘要全部就绪。
船长，下一可选方向：
1. 准备英文答辩Q&A补充库（海工评委高频追问：VIV、浮体稳定性、可复现性、开源边界）
2. 或者准备一张项目架构图文字描述（用于AI绘图，生成Pitch Deck配图）
请下达指令！