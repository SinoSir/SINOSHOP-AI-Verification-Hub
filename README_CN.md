[ English ](README.md)
<!-- OFFICIAL DOMAINS:BEGIN -->
<table align="center">
<tr>
<td><b>🌊 官方域名 / Official domains</b></td>
<td>权威主域 / Root domain: sinoshop.org</td>
<td><a href="https://open.sinoshop.org">技术开源站 / Open site</a></td>
<td><a href="https://ou.sinoshop.org">善乐生 AI 开放学堂 / AI Open University</a></td>
<td><a href="https://www.sinosft.com">历史品牌入口 / Legacy brand entry</a> → <a href="https://open.sinoshop.org">open.sinoshop.org</a></td>
</tr>
<tr>
<td colspan="5"><b>本仓库 / This repository:</b> <code>open.sinoshop.org · ou.sinoshop.org</code> · 代码仓入口 / Repo entries: <a href="https://sft.sinoshop.org">sft</a> · <a href="https://port.sinoshop.org">port</a> · <a href="https://ship.sinoshop.org">ship</a></td>
</tr>
</table>
<!-- OFFICIAL DOMAINS:END -->



[![GitHub Workflow Status](https://img.shields.io/github/actions/workflow/status/SinoSir/SINOSHOP-AI-Verification-Hub/verify.yml?branch=main&label=CI-Verify)]

![Repo Status](https://img.shields.io/badge/asset-tiered-A/B/C-orange)



> **SINOSHOP AI 学堂，是教育平台，是能力验证平台，是展示舞台，是功勋榜，是见证者，是全体海工及 AIGC 创作者与 AI 智能体的共同家园。**

# SINOSHOP AI 核验沙盒
海工全要素校准与哈希存证平台
> 面向 SinoSFT 悬浮隧道、SinoPORT 悬浮港海洋工程

> **UFIC 万物功能唯一码**：一物一码，码载功能，码存证据，码驱互联。面向海洋基础设施构件的开源物-数身份标准，绑定元数据、性能证据与密码哈希台账。[规范](docs/standards/UFIC_Spec.md) · [英文摘要](docs/standards/UFIC_SUMMARY.md)

## 项目概述
SINOSHOP 是面向极端海洋浮式基础设施的开源仿真核验沙盒。
提供标准化、可审计的仿真数据集、断言校验脚本、工况边界核验、SHA‑256哈希存证体系。

核心特色：**A/B/C三级资产分级治理**
- A级：核心涉密资产，仓库禁止明文上传，仅支持SHA256盲哈希存证溯源
- B级：受限可复现资产，仅允许沙盒内部学术复现，禁止剥离商用分发
- C级：完全开源资产，遵循 Apache-2.0，包含断言脚本、测试样例、模板、流水线配置

本项目用于悬浮隧道、悬浮防波堤、波浪能、海上绿色能源基建的协同验证、学术研究、国际赛事技术展示。

## 核心仓库构件
- `verify_submission.py`：提交核验入口，校验元数据、哈希、分级规则拦截
- `metadata.yaml`：所有资产包配套的标准化元数据模板
- CI流水线：每次推送、PR自动执行核验
- 文档集：贡献规范、安全策略、快速上手、社区行为准则
- Issue模板：缺陷反馈 / 功能建议 / 安全上报

## 当前沙盒版本
支持沙盒版本：**SV-001**

## 文档导航
- 📖 快速上手：[docs/QuickStart.md](docs/QuickStart.md)
- 📝 贡献指南：[CONTRIBUTING.md](CONTRIBUTING.md)
- 🛡️ 安全策略：[SECURITY.md](SECURITY.md)
- 🤝 社区准则：[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- 📜 许可补充说明：[LICENSE_NOTES.md](LICENSE_NOTES.md)
- 📓 工程师手记 #001｜为什么我们宁可报错，也绝不手写 PASS：[manuscripts/001/README.md](manuscripts/001/README.md)

## 开放练习场 — 免费数字孪生教材
- 🧪 [open-lab/README_CN.md](open-lab/README_CN.md) — 首批开放 32 个可运行断言练习，长期建设目标 512 组。Clone 后本地核验，欢迎提交优化 PR；经采纳的贡献可公开署名，并记录提交版本、哈希和登记时间。
- 📣 [open-lab/ANNOUNCEMENT.md](open-lab/ANNOUNCEMENT.md) — 《善乐生开放工程仿真验证沙盒｜首批 32 组可复现断言 / SINOSHOP Open Engineering Simulation Sandbox | First 32 Reproducible Assertions》中英双语对外公告。
- ▶️ [open-lab/FIRST_LESSON.md](open-lab/FIRST_LESSON.md) — 首课：一个正例、一个反例，以及报告读法。
- 📦 [下载首批 32 组断言](https://github.com/SINOSHOP-OPEN/sinosft/releases/download/open-lab-first-32-v1.0/sinoshop-open-lab-first-32.zip) — 含 32 断言、脱敏算例与首课的压缩包。落地页：`https://ou.sinoshop.org/`
- ⚠️ **边界：仅用于教学演练与逻辑校验，不提供工程担保。请勿将结果直接用于真实工程设计。**

## 贡献流程
1. Fork 仓库
2. 准备资产包，配套填写 `metadata.yaml`
3. 本地预校验：`python verify_submission.py`
4. 提交 Commit 遵循 Conventional Commits 规范
5. 发起 Pull Request，CI自动执行核验

> ⚠️ 重要提醒：A类资产禁止上传明文，仅填入本地计算的SHA256哈希用于存证。

## 引用说明
如在论文、赛事中使用本沙盒，请标注：
SINOSHOP AI 核验沙盒，SinoSFT悬浮隧道工程团队

## 免责声明
仿真输出仅用于研究、比对核验，不直接作为正式工程设计审批依据。

---

本文件中所有技术表述与边界条件，均以 SINOSHOP 官方核验沙盒（SV-001）及工程师团队实测输出为唯一事实基准。
