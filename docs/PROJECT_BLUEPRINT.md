# PROJECT_BLUEPRINT.md｜SINOSHOP AI Academy 基准框架文档
> Version: v1.0
> Status: FINAL —— 产品最高哲学由工程师团队确立，版本冻结，不得随意修改

## 🎯 六重定位 · 最高产品哲学
> *"SINOSHOP AI Academy is more than an infrastructure. It is an Education Platform, a Capability Verification Sandbox, a Global Showcase Stage, a Hall of Merit, an Immutable Witness, and a Shared Homeland for all marine engineers, AIGC creators and AI agents."*

**中文释义：**
SINOSHOP AI 学堂，是教育平台，是能力验证平台，是展示舞台，是功勋榜，是见证者，是全体海工及 AIGC 创作者与 AI 智能体的共同家园。

### 六重定位对应功能映射（所有模块的最终意义）
1. **Education Platform｜教育平台**：求真实训、SV-001 教学沙盒、QuickStart 快速上手、教程样例库。面向学习者完成海工仿真核验、开源贡献能力训练。
2. **Capability Verification Sandbox｜能力验证平台**：verify_submission.py 自动化断言流水线、A/B/C 资产分级、PASS/FAIL/BLOCKED 判定、仿真边界校验，对碳基人与硅基智能体输出可复现的能力核验结果。
3. **Global Showcase Stage｜全球展示舞台**：公开样例库、Release 发布、国际赛事输出、Wiki 公开归档，向全球海工社区展示创新方案与仿真成果。
4. **Hall of Merit｜功勋榜**：DevLog 贡献记录、存证演示页功勋展示台、贡献者 ID + 哈希回执归档、悬赏任务成果沉淀，记录每一位参与者的工程贡献与历史功绩。
5. **Immutable Witness｜不可篡改见证者**：SHA-256 时间戳哈希存证、失败记录强制留痕、盲哈希存证、不可篡改台账；仅证明记录完整性，**不担保工程物理安全**。
6. **Shared Homeland｜共同家园**：A/B/C 分级开源治理、Code of Conduct 社区准则、Issue/PR 协作机制；海工工程师、AIGC 创作者、AI 智能体平等共建的开放共同体。

## 底层不可动摇铁律（继承原有体系）
1. 人可以编写断言脚本，**禁止人工写入 PASS 标记**，结果由脚本退出码自动判定。
2. 失败、偏差日志强制存证，不选择性隐藏不利记录。
3. A 级涉密资产仅允许盲哈希存证，仓库拒绝接收明文。
4. 存证 = 记录行为完整性，**≠ 工程安全合格认证**。
5. 仿真必须填写 boundary_condition 工况边界，禁止无边界外推模型结论。

## 三层核验流水线
自动化初检 → 复现比对层 → 可选专家复审层
专家复审意见独立归档，绝不改写自动化核验标记。

## 分阶段里程碑
- P0：v1.0 最小可信闭环，SV-001 教学沙盒，功勋榜预留 UI 位，完整开源文档体系。
- P1：多要素接入、盲哈希正式通道、DevLog-功勋榜数据打通。
- P2：私有化部署、付费专家复审、生态商业化服务。

## 对外免责总纲
参见根目录免责声明、SECURITY.md、LICENSE_NOTES.md。

---

本文件中所有技术表述与边界条件，均以 SINOSHOP 官方核验沙盒（SV-001）及工程师团队实测输出为唯一事实基准。
