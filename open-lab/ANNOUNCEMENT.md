# 开放工程仿真断言｜面向全球工程师的数字孪生免费练兵场
# Open Engineering Simulation Assertions | A Free Digital Twin Sandbox for Global Engineers

---

## 中文

在生成式 AI 快速产出工程方案的当下，大量仿真结果缺少可复现、可核验的物理逻辑。我们认为：**学会验证，和学会生成同等重要。**

SINOSHOP 善乐生 AI 开放学堂，正式开放脱敏仿真断言沙盒，作为永久免费开源教学资源。

> 说明：512 组断言是我们长期建设目标，**本次首批上线 32 组独立断言脚本 + 配套脱敏样例**，配套核验脚本 `verify_submission.py`、一键批量测试 `run_all.py`。
> 高校师生、海洋工程研究者、开源开发者、AI 工程实践者，可以直接克隆仓库，本地运行，复现基础水动力、结构容差校验逻辑。

这是一个共建式数字孪生试验场：
大家调试、复现、比对仿真结果时，发现的工况偏差、逻辑漏洞，提交的 Issue 与优化 PR，都将持续反哺底座迭代。
参与者产出有效的算法优化、技术解读，我们将通过 UFIC 哈希时间戳存证体系，为贡献留存可信记录、提供公开署名，成果权属归贡献者本人。

### 开源边界与使用声明（置顶高亮）
1. 本次开放内容为**C 级教学脱敏代码**，全部使用归一化无量纲算例；项目 A 级核心控制策略、专属材料参数、原始海况真值严格隔离，不对外放出。
2. 本套代码定位为**教学推演、逻辑验证工具，等同于工程草稿**，**不构成工程设计依据，不提供实体工程安全担保**，请勿直接将仿真结果用于真实海上工程落地。
3. 所有外部提交的 PR，必须经过 `_audit_core_secrets.py` 自动化安全审计，只有审计通过（EXIT=0）才进入合并流程，防范机密逆向、恶意代码风险。

### 我们的愿景
很多技术平台把验证工具设置成付费门槛，而我们相信求真的工程能力应当普惠。
我们希望搭建一个开放包容的社区，让全球对海洋基建、数字孪生、AI 工程化感兴趣的伙伴，在这里练习、试错、交流、共同成长。
以开源共建的方式，一起探索碳硅共生、人海和谐的海洋家园。

👉 仓库入口：SinoSir/SINOSHOP-AI-Verification-Hub/open-lab
👉 学堂官网：[https://sinoshop-open.github.io/webpage/academy/](https://sinoshop-open.github.io/webpage/academy/)

---

## English

In the era of generative AI, many engineering outputs lack verifiable physics logic. We believe verification is just as essential as generation.

SINOSHOP AI Open Academy releases desensitized simulation assertion scripts as permanent free open-source teaching resources.

> Note: 512 assertions is our long-term roadmap target. **32 assertion scripts and desensitized test cases are released in this initial launch.**
> Developers, researchers and students can clone the repository, run `verify_submission.py` and `run_all.py` locally to reproduce basic hydrodynamic & structural tolerance checks.

This sandbox is also a co-creation digital twin lab. Community feedback and improvements will continuously strengthen our digital twin framework. Valid contributions will receive timestamp hash certification and public credit via our UFIC system, and all rights remain with contributors.

**Disclaimer**:
1. Only Class-C educational scripts and normalized non-dimensional cases are released. Core control logic and proprietary raw parameters remain protected.
2. This tool is for academic & logical training only, NOT for real-world engineering design. No safety warranty is provided.
3. All pull requests will be automatically audited via `_audit_core_secrets.py`. Only audit-passed submissions can be merged.

We aim to build an inclusive open community, where engineers worldwide learn, iterate and co-create toward the vision of harmonious ocean habitat.
