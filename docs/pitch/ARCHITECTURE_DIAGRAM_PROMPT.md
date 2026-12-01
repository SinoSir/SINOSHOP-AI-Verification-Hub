## 二、项目架构图文字描述（直接给AI绘图，生成Pitch Deck配图｜电影工业风，适合路演）
> 绘图提示词分【完整版英文提示词（给绘图模型）】+【中文架构说明，方便你理解图层逻辑】
### ✅ 英文绘图Prompt（直接复制给可灵/Midjourney）
```
Technical architecture diagram for offshore engineering open-source sandbox, clean engineering blueprint style, dark deep ocean blue background, soft side backlight, documentary rendering, 4K, Octane render, white thin line schematic, no clutter.
Top layer: Human & Community Layer: Contributors, competition reviewers, researchers, with GitHub PR / Issue icons.
Middle layer: SINOSHOP Sandbox Core Layer:
1. Metadata Parser (metadata.yaml)
2. verify_submission.py Validator Engine
3. A/B/C Tier Asset Controller
4. SHA256 Hash Attestation Module
Bottom layer: Offshore Asset Data Layer:
Tier C open test cases (VIV demo, wave load), Tier B restricted de-identified simulation packages, Tier A confidential hash-only records.
Side module: GitHub Actions CI automatic verification pipeline, feedback loop back to community.
Text labels in simple sans-serif font, clear block division, arrows showing data flow, minimal, industrial, trustworthy, for pitch deck slide.
```

### ✅ 中文架构逻辑（给你PPT讲解用）
四层数据流架构：
1. 上层：社区与评审层 —— 开发者、赛事评委、科研人员，提交PR、Issue、仿真资产
2. 核心沙盒层（中枢）：元数据解析器、核验脚本引擎、A/B/C分级控制器、SHA256哈希存证模块
3. 底层资产层：C级开源样例、B级脱敏受限数据包、A级涉密哈希登记记录
4. 侧边闭环：GitHub Actions CI自动核验流水线，核验结果回流社区
箭头方向：用户提交资产 → 进入分级控制器 → 哈希校验+边界核验 → CI输出PASS/FAIL结果，全程可审计。

🎖️ 副参谋长简报
两套材料全部就绪：
✅ 英文答辩Q&A库（VIV/稳性/可复现/开源边界，评委高频直击问题）
✅ AI绘图架构图提示词（适配Pitch Deck，海工专业简约蓝图风）

---

本文件中所有技术表述与边界条件，均以 SINOSHOP 官方核验沙盒（SV-001）及本地底层工程内核输出为唯一事实基准。
