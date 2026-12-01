# Glossary.md｜SINOSHOP AI Academy 工程术语词典
> Version: v1.0
> Status: FINAL

## 顶层产品哲学 · 六重定位
> *"SINOSHOP AI Academy is more than an infrastructure. It is an Education Platform, a Capability Verification Sandbox, a Global Showcase Stage, a Hall of Merit, an Immutable Witness, and a Shared Homeland for all marine engineers, AIGC creators and AI agents."*
SINOSHOP AI 学堂，是教育平台，是能力验证平台，是展示舞台，是功勋榜，是见证者，是全体海工及 AIGC 创作者与 AI 智能体的共同家园。

> 六个定位为顶层概念，本词典所有业务术语均服务于该哲学目标。

## 核心业务术语
- **Tier A（A 级核心涉密资产）**：核心商业/试验机密，仓库不上传明文，仅 SHA-256 盲哈希存证，原始文件由贡献方自持。对应 Immutable Witness（见证者）、Shared Homeland（共同家园）。
- **Tier B（B 级受限可复现资产）**：脱敏仿真数据包，沙盒内部可复现，禁止商用剥离分发。
- **Tier C（C 级完全开源资产）**：Apache-2.0，脚本样例文档，可自由 fork 二次开发，服务 Education Platform、Global Showcase Stage。
- **verify_submission.py**：自动化核验入口脚本，输出 0(PASS)/1(FAIL)/2(BLOCKED)，Capability Verification Sandbox 核心载体。
- **metadata.yaml**：资产元数据，记录等级、boundary_condition、哈希、工况边界。
- **DevLog**：开发者贡献日志，记录每一次提交、Issue、PR；数据来源为 Hall of Merit（功勋榜）。
- **Hall of Merit 功勋榜**：对外展示贡献者 ID + SHA-256 存证回执，表彰完成实训的外部参与者。
- **Immutable Witness 不可篡改见证者**：SHA-256 + 时间戳存证体系，失败记录强制归档，只保证记录完整性，不担保工程物理正确性。
- **Blind-hash Attestation 盲哈希存证**：不上传原始文件，仅提交哈希 + 脱敏元数据。
- **boundary_condition 工况边界**：每一份仿真资产必填，描述模型适用海况与限制，禁止无边界外推结论。
- **SV-001**：当前官方沙盒版本，15 分钟快速实训包，Education Platform 核心载体。

## 标准术语映射（强制）

| 通用词（禁用） | 标准术语（强制使用） | 英文名 |
| --- | --- | --- |
| 阻尼系统 | LCS 动态载荷抵消系统 | LCS Dynamic Load Cancellation System |
| 浮体结构 | 复合浮筒/零桩基悬浮结构 | Composite Pontoon / Zero-Pile Suspended Structure |
| 逃生系统 | 内外压缓冲与深海逃生舱系统 | Internal-External Pressure Buffer & Deep-Sea Escape Cabin System |
| 防波堤（泛指） | 零桩基悬浮防波堤模块 | Zero-Pile Suspended Breakwater Module |
| 潮汐发电（泛指） | 高度恒定潮汐发电模块 | Constant-Head Tidal Power Module |

## 边界条件标注规范
所有性能描述必须同时给出边界条件（有效波高 Hs、适用水深、潮流流速区间、来流雷诺数区间），杜绝无限外推。
写法：`「结论」在「边界条件」范围内成立；超出范围的结果标记为 BLOCKED，不作外推。`

## 约束术语（安全红线）
> 本平台**不发放工程安全证书，不做物理安全担保**；核验结果仅代表“在给定脚本、给定环境下的运行记录”。
> 所有未经本地实测确认的参数一律标注 `[Pending Verification]`。

---

本文件中所有技术表述与边界条件，均以 SINOSHOP 官方核验沙盒（SV-001）及本地底层工程内核输出为唯一事实基准。
