# 善乐生开放工程仿真验证沙盒｜首批 32 组可复现断言
# SINOSHOP Open Engineering Simulation Sandbox | First 32 Reproducible Assertions

> 【▶️ 运行第一个样例】见下方首课入口 · 【📦 下载首批 32 组断言】见下方下载入口

---

## 中文

**学会验证，和学会生成同等重要。**

一份仿真结果，别人能否用同样的输入重新跑出来？结果出现偏差时，能否定位到具体的检查项？

SINOSHOP 善乐生 AI 开放学堂**首批开放 32 组工程仿真断言及配套脱敏算例**，覆盖基础水动力与结构容差校验。**长期建设目标为 512 组。** 你可以在本地运行单个样例，也可以用 `run_all.py` 批量检查。

> 口径说明：首批公开 32 组，长期建设目标 512 组。「512」为规划目标，当前可下载、可运行的是首批 32 组。术语统一以仓库实际统计「组」为准。

**第一次来，先跑一个样例。** 查看预期结果，改动一项输入，再看核验报告指出了什么变化。首课提供一个正例和一个有意改动的反例，让你看到哪条断言通过、哪条失败，以及如何读报告。如果发现结果偏差，欢迎提交 Issue，附上算例版本、运行环境、预期结果与实际结果。

### 首课 · 两个直达入口

- 【▶️ 运行第一个样例】→ 首课指南（正例 + 反例 + 报告读法）：[open-lab/FIRST_LESSON.md](FIRST_LESSON.md)，学堂入口 `https://ou.sinoshop.org/`
- 【📦 下载首批 32 组断言】→ SFT 仓库 Release 压缩包（含 32 断言 + 脱敏算例 + 首课）：`https://github.com/SINOSHOP-OPEN/sinosft/releases/download/open-lab-first-32-v1.0/sinoshop-open-lab-first-32.zip`（仓库入口：`https://sft.sinoshop.org`）

### 开源边界与使用声明（置顶高亮）

1. 本批资源免费开放，适用仓库公布的 [许可与贡献规则](../LICENSE_NOTES.md)（CC BY 4.0）。
2. 本套代码**用于教学、结果复现与逻辑验证。脚本通过仅表示所运行的断言在指定样例和条件下通过。真实工程的设计、选型和安全验收须另行开展专业验证。**
3. 本次开放内容为**C 级教学脱敏代码**，全部使用归一化无量纲算例；项目核心控制策略、专属材料参数、原始海况真值严格隔离，不对外放出。
4. 外部 PR 须经自动化检查和维护者审阅后方可合并；自动检查通过仅说明该次检查通过。
5. 经采纳的贡献可公开署名，并记录提交版本、哈希和登记时间。贡献授权与成果使用按仓库公布的许可及贡献规则执行。

### 我们的愿景

很多技术平台把验证工具设置成付费门槛，而我们相信求真的工程能力应当普惠。「数字孪生」是我们长期的共建愿景；今天先交付一套能跑、能验、能复现的断言脚本。

我们希望搭建一个开放包容的社区，让全球对海洋基建、仿真验证、AI 工程化感兴趣的伙伴，在这里练习、试错、交流、共同成长。

👉 学堂官网：`https://ou.sinoshop.org/`（Open Lab 公告落点）
👉 开放练习场仓库：`https://github.com/SinoSir/SINOSHOP-AI-Verification-Hub/tree/main/open-lab`

---

## English

**Learning to verify matters as much as learning to generate.**

Can a simulation result be reproduced by someone else with the same input? When a deviation appears, can you locate the specific check that caused it?

SINOSHOP AI Open Academy releases **32 engineering simulation assertions with desensitized cases in this first batch**, covering basic hydrodynamics and structural tolerance checks. **The long-term target is 512 assertions.** Run a single case locally, or check all of them with `run_all.py`.

> Scope note: 32 released now, 512 as the long-term target. "512" is a roadmap goal; what is downloadable and runnable today is the first 32. Counting unit follows the repository's actual statistic: "assertions".

**First time here? Run one case.** See the expected result, change one input, then read what the verification report says changed. Lesson One provides one passing example and one intentionally modified counterexample, so you can see which assertion passes, which fails, and how to read the report. If you find a deviation, open an Issue with the case version, environment, expected result, and actual result.

### Lesson One · two direct entries

- 【Run the first sample】→ Lesson guide (passing + counterexample + how to read the report): [open-lab/FIRST_LESSON.md](FIRST_LESSON.md), academy entry `https://ou.sinoshop.org/`
- 【Download the first 32 assertions】→ SFT repository Release archive (32 assertions + cases + lesson): `https://github.com/SINOSHOP-OPEN/sinosft/releases/download/open-lab-first-32-v1.0/sinoshop-open-lab-first-32.zip` (repo entry: `https://sft.sinoshop.org`)

### Boundary and usage statement (pinned)

1. This batch is free to use under the repository's published [licence and contribution rules](../LICENSE_NOTES.md) (CC BY 4.0).
2. This code is **for teaching, result reproduction and logic verification. A script passing means ONLY that the assertion passed for the specified case and conditions. Real engineering design, selection, and safety acceptance require separate professional validation.**
3. Only Class-C teaching code is released, all normalized non-dimensional cases; core control logic, proprietary material parameters, and raw sea-state truth are isolated and withheld.
4. External PRs must pass automated checks and maintainer review before merge; an automated check passing means only that that check passed.
5. Accepted contributions may be publicly credited, with submitted version, hash, and registration time recorded. Contribution licensing and use follow the repository's published licence and contribution rules.

### Our vision

Many platforms put verification behind a paywall. We believe the ability to verify should be open to all. "Digital twin" is our long-term co-creation vision; today we deliver a set of assertions you can run, verify, and reproduce.

We aim to build an inclusive open community where engineers worldwide interested in ocean infrastructure, simulation verification, and AI engineering can practice, iterate, and co-create.

👉 Academy: `https://ou.sinoshop.org/` (Open Lab announcement landing point)
👉 Open Lab repository: `https://github.com/SinoSir/SINOSHOP-AI-Verification-Hub/tree/main/open-lab`
