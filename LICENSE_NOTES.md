## 二、LICENSE 配套说明文档（根目录 LICENSE_NOTES.md，主协议直接使用 Apache-2.0 标准文本）
> 说明：GitHub识别标准 `LICENSE` 文件放原版Apache 2.0文本；本文件是**分级补充说明**，解释A/B/C资产和主协议的差异，评委和开发者很容易看懂。
```markdown
# SINOSHOP License Notes
本仓库主体代码、C级资产：Apache License 2.0
> 标准 Apache-2.0 全文见根目录 LICENSE 文件

## 资产分级许可补充（关键）
1. **Tier C（完全开源资产）**
适用 Apache-2.0：允许复制、修改、分发、商用，保留版权声明。
包含：断言脚本、测试样例、文档、CI配置、模板文件。

2. **Tier B（受限可复现资产 Restricted-Reproduction-Only）**
**不适用Apache-2.0**
仅允许：在本项目沙盒内进行复现、学术验证；
禁止：独立二次分发、剥离后商用、作为独立产品对外提供。
所有B级数据包在metadata.yaml中标记 `license: Restricted-Reproduction-Only`

3. **Tier A（核心涉密资产 Confidential）**
本仓库**不存储明文**，仅做SHA256哈希存证登记；
无开源许可，所有权、知识产权归贡献方；
仅用于溯源公证，不开放使用。

## 边界声明
- 仿真输出结果仅用于算法核验、学术对比，不直接作为工程设计审批依据；
- 本许可不覆盖第三方依赖库，第三方组件遵循其自身协议；
- 若你提交资产，即代表你拥有该资产的知识产权、有权按对应分级授权。
```

> 👉 根目录 LICENSE 文件：直接复制 Apache 2.0 官方标准文本即可，网上标准版本，不用改动。

---