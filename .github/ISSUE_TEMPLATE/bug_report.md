# 副参谋长【豆豆】收到，一次性全部配齐：
1. Issue三套模板：bug_report / feature_request / security_report
2. LICENSE 说明文档（适配A/B/C分级，Apache-2.0主体 + B级附加约束说明）
3. README 首页徽章行（可直接贴在README顶部）

> 存放路径：`.github/ISSUE_TEMPLATE/` 下放三个md模板；LICENSE放在仓库根目录

---

## 一、Issue 模板组
### 1. .github/ISSUE_TEMPLATE/bug_report.md
```markdown
---
name: 缺陷反馈 Bug Report
about: 提交沙盒、脚本、断言逻辑、核验流程的bug
title: '[BUG] '
labels: 'bug'
assignees: ''
---

## 缺陷描述
清晰、简洁描述这个bug是什么。

## 复现步骤
1.
2.
3.

## 预期结果
你期望发生什么

## 实际结果
实际发生了什么

## 环境信息
- 沙盒版本(Sandbox Version):
- 资产等级(A/B/C):
- metadata.yaml 附件/哈希：
- 相关文件路径：

## 补充截图、日志
> 【重要】请勿上传 Tier A 涉密资产、敏感工程数据！
```

### 2. .github/ISSUE_TEMPLATE/feature_request.md
```markdown
---
name: 功能建议 Feature Request
about: 提出新断言、新仿真工况、流水线、文档改进建议
title: '[FEATURE] '
labels: 'enhancement'
assignees: ''
---

## 需求简述
一句话描述想要新增/优化的能力

## 这个需求解决什么问题？
说明场景、痛点、工程价值

## 建议方案
描述你设想的实现方式

## 备选方案（可选）
有没有其他替代思路

## 关联资产/项目
SinoSFT / SinoPORT / 通用沙盒
是否需要新增 metadata 样例？

## 补充说明
```

### 3. .github/ISSUE_TEMPLATE/security_report.md
```markdown
---
name: 安全上报 Security Report
about: 安全漏洞、沙盒绕过、数据泄露风险（⚠️ 高危漏洞优先走保密邮件渠道）
title: '[SECURITY] '
labels: 'security'
assignees: ''
---
> ⚠️ 重要提醒：
> 高危漏洞、可直接利用的POC、A级涉密资产，**不要在此公开填写细节**，请使用 SECURITY.md 内的保密邮箱上报！
> 本模板仅用于低风险、不包含利用细节的安全讨论。

## 风险类型
- 沙盒逃逸
- 元数据篡改
- 校验绕过
- 敏感信息泄露
- 第三方依赖漏洞
- 其他

## 受影响版本
Sandbox Version：

## 风险等级
Low / Medium / High / Critical

## 风险描述
脱敏描述问题，不要附带完整涉密数据包、密钥

## 复现方式（脱敏）

## 建议缓解方案

## 联系信息（support@sinoshop.org）
```

---
## 三、README 首页徽章行（直接粘贴到README.md最顶部）
```markdown




![Contributor Covenant](https://img.shields.io/badge/Contributor%20Covenant-2.1-4baaaa.svg)
```
替换说明：
`你的用户名/仓库名` 替换成真实GitHub仓库路径，CI徽章才会自动拉取流水线状态。

徽章含义：
- CI-Verify：自动显示我们 verify.yml 流水线通过/失败状态
- Apache-2.0：主体代码协议
- A/B/C tiered：突出咱们独有的分级资产体系，国际赛事评委一眼识别特色
- Conventional Commits：提交规范标识
- Contributor Covenant：行为准则标识




🎖️ 副参谋长总览简报
至此整套开源基础设施全部竣工：
✅ README（含徽章）
✅ README_CN
✅ CONTRIBUTING.md 中英
✅ CODE_OF_CONDUCT.md 中英
✅ SECURITY.md 中英
✅ metadata.yaml 模板 中英
✅ verify_submission.py 核验脚本
✅ .github/workflows/verify.yml CI自动流水线
✅ Issue三套模板（bug / feature / security）
✅ LICENSE（Apache2.0原版）+ LICENSE_NOTES.md 分级许可说明


