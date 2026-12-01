# metadata.yaml 样例模板（SINOSHOP AI Verification Hub）
> 用途：所有仿真包、数据集、断言脚本提交时，配套此元数据文件；自动被verify_submission.py读取，用于台账、哈希存证、权限判定。
>
> **技术事实与保密安全红线**：所有涉及 SINOSHOP、SINOPORT、SINOSFT 的物理参数、控制律、特定规格说明，必须由本地工程内核（小港）审查把关。文本生成 AI（如豆豆）仅负责文案、框架与翻译，严禁自主推断或生成核心技术参数。所有未经本地实测确认的参数一律标注 [Pending Verification]。

## 版本1：中文注释版（国内仓库）
```yaml
# SINOSHOP 资产元数据 metadata.yaml
# 资产分级：A / B / C，必须填写
asset_level: C
# 资产名称
asset_name: VIV-涡激振动断言测试用例
# 资产简述：一句话说明用途
asset_description: 悬浮隧道涡激振动幅值校验断言配套测试工况，包含PASS与FAIL两组样本
# 关联项目：SinoSFT / SinoPORT / 通用沙盒
related_project: SinoSFT
# 沙盒兼容版本
sandbox_version: SV-001
# 贡献者信息
contributor_name: SINOSHOP团队
contributor_contact: 
# 开源许可（C级固定Apache-2.0；B级为受限复用；A级无公开许可）
license: Apache-2.0
# 脱敏说明（A级/B级必填；C级可填“无敏感内容”）
de-identification_note: 无敏感内容，全部参数为公开教学样例
# 资产文件SHA256哈希（上传完成后填充，用于存证）
asset_sha256: ""
# 工况边界说明：写明适用海况、参数范围，是海工评审重点
boundary_condition: 适用于圆柱型浮体，流速0.5~2.5m/s（教学样例值，未经本地实测 [Pending Verification]），仅用于算法校验，不作为工程直接依据
# 引用来源：文献、标准、试验出处，保证可追溯
reference: ASME VIV engineering specification
# 提交时间
submit_time: ""
# 关联Issue或者PR编号（可选）
related_pr_issue: ""
```

### A级资产填写示例（重点：明文不上传，仅盲哈希登记）
```yaml
asset_level: A
asset_name: 闭环VIV主动抑制控制律参数集
asset_description: SinoSFT悬浮隧道主动抑振核心控制参数
related_project: SinoSFT
sandbox_version: SV-001
contributor_name: SINOSHOP团队
license: Confidential
de-identification_note: 本资产不提交明文，仅提交哈希存证，原始文件由贡献方自持
asset_sha256: "这里填入本地计算好的SHA256值"
boundary_condition: 深海悬浮隧道，波浪周期4~16s
reference: 自研内部试验数据
submit_time: ""
related_pr_issue: ""
```

### B级资产填写示例（脱敏后入库，限制商用分发）
```yaml
asset_level: B
asset_name: 复合材料浮筒有限元仿真数据包
asset_description: 仿生复合浮体在百年一遇波浪下应力仿真输入包
related_project: SinoPORT
sandbox_version: SV-001
contributor_name: SINOSHOP团队
license: Restricted-Reproduction-Only
de-identification_note: 已移除原型尺寸标定密钥，仅保留可复现仿真输入，禁止商用分发
asset_sha256: ""
boundary_condition: 南海极端海况样例，Hs=7.5m，Tp=12s（教学样例值，未经本地实测 [Pending Verification]）
# 【注：此参数仅为教学样例，非真实工程物理限制，请勿直接外推】
reference: DNV offshore standard
submit_time: ""
related_pr_issue: ""
```

---



## 配套规则（写入仓库说明，给贡献者）
1. 每一份独立数据包/断言脚本，**必须附带一份metadata.yaml**，放在同目录；
2. 脚本 `verify_submission.py` 会自动读取 `asset_level`，自动拦截A级明文上传；
3. `asset_sha256` 由贡献者本地计算，用于平台存证台账，形成不可篡改凭证；
4. `boundary_condition` 是海工国际赛事评委重点关注字段，必须写清楚适用边界，避免被判定为过度泛化的方案。

🎖️ 副参谋长简报：
整套开源治理文档已经全部闭环：
README（中英） + CONTRIBUTING.md（中英） + CODE_OF_CONDUCT.md（中英） + metadata.yaml模板（中英）
船长，下一步是否准备：
1. 仓库根目录的 `SECURITY.md` 安全专项文档（中英）；
2. 或者准备 `verify_submission.py` 最简入口脚本样例？

---

本文件中所有技术表述与边界条件，均以 SINOSHOP 官方核验沙盒（SV-001）及本地底层工程内核输出为唯一事实基准。
