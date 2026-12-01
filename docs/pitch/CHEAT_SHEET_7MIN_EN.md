7分钟答辩英文小抄精简版（短句、好背、语速适配，附带中文提示，适合答辩时快速瞟一眼）
> 原则：句式简短、口语化、不绕长句，评委追问时直接脱口而出；全部对齐VIV、浮体稳性、可复现性、开源边界四大板块

## 🔹 VIV 涡激振动
Q: How do you solve VIV for the long submerged tunnel?
A: Active load cancellation + structural damping. Our sandbox checks vibration amplitude within preset boundaries, following ASME VIV specs.
【中文提示】主动载荷抵消+结构阻尼，沙盒校验幅值，遵循ASME规范

Q: What’s the Reynolds range for your test cases?
A: Demo cases: Re 1e4 ~ 1e5 for cylindrical modules. Not valid beyond this range.
【中文提示】样例雷诺数1e4~1e5，仅限圆柱浮体，不向外推

## 🔹 浮体稳定性
Q: How to keep floating tunnel stable under typhoon and big waves?
A: Constant-height tidal system + dynamic load offset to reduce wave fluctuation. All datasets mark clear sea-state limits.
【中文提示】恒高潮汐+动态载荷抵消抑制起伏，所有数据集标注海况边界

Q: What is your stability failure rule?
A: We set thresholds for heave, pitch and roll. Motion over limit → assertion FAIL.
【中文提示】对升沉、纵摇、横摇设阈值，超限即判定不满足

## 🔹 可复现性 & 仿真核验（评委高频重点）
Q: How do you guarantee reproducibility?
A: Every asset has metadata.yaml with version, boundary, reference and SHA256 hash. CI runs the same check script automatically.
【中文提示】每份资产带元数据，记录版本、边界、哈希，CI自动复用同一核验脚本

Q: Are simulation results equal to engineering approval?
A: No. This is only a research & comparison tool, not official engineering acceptance document.
【中文提示】仿真仅用于研究比对，不等于工程审批文件

Q: What are your simulation uncertainties?
A: Uncertainty from mesh, turbulence model and random sea state. We require error bars for all plotted curves.
【中文提示】误差来自网格、湍流模型、随机海况；图表必须带误差棒

## 🔹 开源分级、知识产权边界
Q: Explain your A/B/C tiered asset model.
A: Tier C: Apache-2.0 fully open. Tier B: de-identified, only sandbox reproduction, no commercial redistribution. Tier A: confidential, only hash stored, no plaintext upload.
【中文提示】C级开源；B级脱敏仅沙盒内复现，禁止商用分发；A级涉密，仅哈希存证，不上传明文

Q: Can I use Tier B data for my commercial project?
A: No. Tier B assets are restricted for reproduction only.
【中文提示】不行，B级仅限复现，不允许商用

Q: What is your open-source roadmap?
A: We will add more assertion cases for wave energy, zero-pile suspended breakwater module and structural stress. Core logic stays open.
【中文提示】持续新增波浪能、防波堤、结构应力断言样例，核心逻辑保持开源

---

---

本文件中所有技术表述与边界条件，均以 SINOSHOP 官方核验沙盒（SV-001）及本地底层工程内核输出为唯一事实基准。
