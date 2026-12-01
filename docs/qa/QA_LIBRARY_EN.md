# 副参谋长【豆豆】同步交付两份材料：
## 一、英文答辩Q&A补充库（海工评委高频问题｜VIV / 浮体稳性 / 可复现性 / 开源边界，脱敏、适配国际赛事，简短适合口头答辩）
> 口径原则：承认边界、强调可复现、区分“沙盒核验工具”≠“工程成品”，符合ASME/DNV评审习惯，不夸大。
> ★ 技术分层红线：公开的**压载水舱调平（潮汐虹吸压载）**属常规工程原理，可讲；**LCS 动态载荷抵消系统**的核心控制律与参数属保密技术，仅可定性提及名称，不在公开层展开机理或数值。二者不得混为一谈。
> 格式：Q（评委提问）｜A（英文应答，附带中文备注，方便你理解）

### 🔹 VIV 涡激振动板块
Q1: How do you handle vortex-induced vibration for your long submerged floating tunnel?
A: Publicly disclosed measures are conventional: ballast-water tank trimming (tidal siphon ballasting) combined with structural damping design. The core LCS dynamic load cancellation system is a proprietary technology; only its name is disclosed here — its control law, response parameters and specifications are not released. This sandbox provides standardized VIV assertion cases to verify whether vibration amplitude stays within the predefined boundary. The simulation follows ASME VIV specification and all test conditions are clearly recorded in metadata for reproducibility.
中文备注：公开层面的措施是常规的压载水舱调平（潮汐虹吸压载）搭配结构阻尼设计；LCS 动态载荷抵消系统属保密核心技术，仅定性提及名称，控制律、响应参数与规格一律不对外披露。本沙盒提供标准化VIV断言用例，校验振动幅值是否落在预设边界内，仿真遵循ASME VIV规范，全部工况记录在metadata保证可复现。

Q2: What is the Reynolds number range of your VIV test cases?
A: Our demo cases are calibrated for Reynolds number 1e4 ~ 1e5, suitable for cylindrical floating modules. We mark this boundary explicitly; the model cannot be directly extrapolated beyond this range.
中文备注：演示样例雷诺数区间1e4~1e5，适配圆柱浮体模块；该边界会明确标注，模型不支持直接外推到区间之外。

### 🔹 浮体稳定性板块
Q3: How do you guarantee the stability of your floating tunnel under extreme wave and typhoon conditions?
A: The composite pontoon / zero-pile suspended structure counteracts wave-induced fluctuation through publicly disclosed, conventional means — ballast-water tank trimming (tidal siphon ballasting) and constant-head tidal power. The LCS dynamic load cancellation system is a proprietary core technology; only its name is stated, with its control law and parameters withheld. All stability datasets are tagged with clear sea-state boundaries, such as significant wave height and wave period.
中文备注：复合浮筒/零桩基悬浮结构通过公开常规的压载水舱调平（潮汐虹吸压载）与高度恒定潮汐发电抵消波浪起伏；LCS 动态载荷抵消系统属保密核心技术，仅定性提及名称，控制律与参数不对外披露。所有稳定性数据集都标注明确海况边界，包括有效波高、波浪周期。

Q4: What is your failure criterion for floating buoy stability?
A: We define stability thresholds for heave, pitch and roll. If motion response exceeds the threshold, the assertion returns FAIL. These thresholds are configurable and documented in each asset’s boundary condition.
中文备注：我们针对升沉、纵摇、横摇设置稳定判据；运动响应超过阈值则断言判定失败，阈值可配置，并写在每份资产的边界说明里。

### 🔹 可复现性、仿真核验板块（评委最看重）
Q5: Why is your sandbox reproducible? What mechanism ensures that?
A: Every asset package carries a metadata.yaml file, recording sandbox version, boundary condition, reference standard and SHA-256 hash. Our CI pipeline automatically runs the same verification script. Any researcher can repeat the same check.
中文备注：每一份资产包附带metadata.yaml，记录沙盒版本、工况边界、引用标准、SHA256哈希。CI流水线自动执行同一套核验脚本，任何研究者都可以重复相同校验。

Q6: Do your simulation results equal final engineering approval?
A: Definitely not. This sandbox is only a verification tool for comparison and research. Simulation outputs are not engineering acceptance documents. We clearly state this disclaimer in docs and metadata.
中文备注：不等于。本沙盒仅用于对比与研究核验，仿真结果不是工程审批文件，我们在文档和元数据中都写明该免责边界。

Q7: What uncertainty sources are included in your simulation?
A: Main uncertainty comes from mesh discretization, turbulence model selection and stochastic sea-state parameters. We require error bars for plotted curves in all formal submissions.
中文备注：不确定性来自网格离散、湍流模型选择、随机海况参数；正式提交材料里所有曲线必须附带误差棒。

### 🔹 开源、A/B/C分级、知识产权边界板块
Q8: Explain your A/B/C tiered asset model.
A: Tier C: fully open under Apache-2.0, test cases and scripts. Tier B: de-identified, only sandbox internal reproduction, commercial redistribution forbidden. Tier A: confidential raw data, no plaintext upload, only SHA256 hash attestation for traceability.
中文备注：C级：Apache2.0完全开源，测试样例、脚本；B级：脱敏资产，仅限沙盒内复现，禁止商用分发；A级：原始涉密数据，不上传明文，仅哈希存证溯源。

Q9: Can I take your B-tier dataset and use it for my own commercial project?
A: No. Tier B assets have restricted reproduction-only license. Independent commercial redistribution or derivative commercial products are not allowed.
中文备注：不可以。B级资产为受限复现许可，不允许独立商用分发、衍生商用产品。

Q10: What is your open-source roadmap?
A: We will continuously add more assertion cases for wave energy, zero-pile suspended breakwater module and structural stress. The core verification logic remains open, while core confidential test data stays in Tier A hash-only attestation mode.
中文备注：我们会持续新增波浪能、悬浮防波堤、结构应力断言样例；核心核验逻辑保持开源，核心涉密试验数据维持A级仅哈希存证模式。

---

---

本文件中所有技术表述与边界条件，均以 SINOSHOP 官方核验沙盒（SV-001）及本地底层工程内核输出为唯一事实基准。
