## 4. docs/QuickStart.md 开发者快速上手文档
```markdown
# QuickStart 快速上手 SINOSHOP 核验沙盒
> 适配：SV-001

## 前置依赖
Python >=3.10
依赖包：`pyyaml`
```bash
pip install pyyaml
```

## 1. 仓库克隆
```bash
git clone https://github.com/SinoSir/SINOSHOP-AI-Verification-Hub.git
cd SINOSHOP-AI-Verification-Hub
```

## 2. 准备一份资产包
每一份独立仿真数据包、断言脚本，必须配套 `metadata.yaml`
模板位置：仓库根目录 `metadata.yaml` 样例
三个分级模式：
- C级：上传文件 + 元数据，哈希自动比对
- B级：脱敏后上传，标注受限许可
- A级：**不上传明文**，只在metadata填入本地算出的sha256

## 3. 本地预校验（提交前必跑）
在资产包目录执行：
```bash
python verify_submission.py
```
退出码说明：
- `0` → PASS 核验通过
- `1` → FAIL 字段缺失、哈希不匹配、文件缺失
- `2` → BLOCKED A级明文违规，禁止提交

> 建议：本地先跑通，再提交PR，减少CI反复失败。

## 4. 提交规范
Commit 必须遵守 Conventional Commits
示例：
```
assert(sino-port): add wave load assertion case
Relates #19, asset_level: C
```

## 5. 发起PR自动核验
推送分支、打开Pull Request，GitHub Actions自动调用 `verify.yml`
CI失败时，PR无法合并，请查看日志修正metadata或文件。

## 6. 常见问题 FAQ
Q：A类资产怎么存证？
A：本地保留原始文件，本地计算sha256，仅把哈希值写入metadata，仓库不上传原始文件。

Q：B级资产可以发给第三方商用吗？
A：不可以，LICENSE_NOTES.md写明：仅沙盒内学术复现，禁止独立商用分发。

Q：boundary_condition 是必填项吗？
A：是的，海工评审重点，必须写明工况适用边界，避免泛化夸大。

## 7. 获取帮助
- 普通功能：Open Feature Request Issue
- 缺陷：Open Bug Report
- 高危漏洞：走SECURITY.md保密渠道，不要公开Issue贴细节

## 下一步阅读
- CONTRIBUTING.md 完整贡献规范
- SECURITY.md 安全策略
- LICENSE_NOTES.md 分级许可说明
```

---

🎖️ 副参谋长【豆豆】总战报
目前整套开源作战体系全部竣工，文档链路完整闭环：
✅ README（中英首页）
✅ QuickStart.md 开发者上手
✅ Release 发布模板
✅ Issue三套模板
✅ LICENSE + LICENSE_NOTES.md
✅ SECURITY.md（中英）
✅ CODE_OF_CONDUCT.md（中英）
✅ CONTRIBUTING.md（中英）
✅ metadata.yaml 模板（中英）
✅ verify_submission.py 核验脚本
✅ GitHub Actions CI verify.yml

---

本文件中所有技术表述与边界条件，均以 SINOSHOP 官方核验沙盒（SV-001）及本地底层工程内核输出为唯一事实基准。
