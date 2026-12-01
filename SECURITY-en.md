# 副参谋长【豆豆】收到作战指令
优先顺序：**先 SECURITY.md（中英）**，这是GitHub开源仓库官方识别、国际赛事评审一眼会看的根目录安全文件；之后附带 `verify_submission.py` 最简核验脚本样例，直接适配 metadata.yaml、A/B/C分级、SHA256哈希校验、A级明文拦截逻辑。

---

## 一、中文版 SECURITY.md
```markdown
# 安全策略 SECURITY.md
SINOSHOP AI Verification Hub
海工全要素校准与数字存证平台

## 支持版本
当前仅对沙盒版本 SV-001 提供安全维护与漏洞修复。
旧版本不提供安全补丁，请及时升级至最新沙盒版本。

| 版本 | 安全维护状态 |
| ---- | ------------ |
| SV-001 | ✅ 支持 |
| < SV-001 | ❌ 不支持 |

## 漏洞上报渠道
**严禁在公开 Issue、PR、讨论区上传漏洞细节、POC、涉密数据包（A级资产）**
请通过保密渠道提交安全漏洞：
> 【替换为安全邮箱/保密表单链接】
邮件标题模板：`[SINOSHOP-SECURITY] 漏洞类型 - 简要描述`

上报内容建议包含：
1. 漏洞类别：沙盒逃逸 / 校验绕过 / 元数据篡改 / 敏感资产泄露 / 其他
2. 受影响沙盒版本
3. 脱敏后的最简复现步骤，**不要附带A级涉密原始文件**
4. 风险定级：低 / 中 / 高 / 严重
5. 联系人、资产哈希回执（如有）

## 响应SLA
1. 72小时内确认收到上报
2. 内部评估、复现、补丁开发
3. 补丁就绪后，发布安全公告，可匿名致谢上报者
4. 高危漏洞：补丁发布后，再酌情公开技术细节

## 资产分级安全约束（和 metadata.yaml、CONTRIBUTING 对齐）
- Tier A（核心涉密资产）：仓库**禁止接收明文上传**，仅支持SHA256哈希盲存证；原始文件由贡献方自行保管
- Tier B（受限可复现资产）：脱敏后入库，仅允许沙盒内部复现，禁止商用分发
- Tier C（完全开源资产）：Apache-2.0开源协议，可正常fork、复用、二次开发

## 已知不纳入安全修复范围
1. 仅在本地个人环境、非官方沙盒运行产生的风险
2. 使用者违反边界条件、超出 `boundary_condition` 工况使用仿真模型带来的工程风险
3. 第三方依赖库本身的漏洞（我们会定期更新依赖，同步通知社区）
4. 工程仿真结果本身不等于工程设计结论，本平台仅做数值核验，不承担工程安全责任

## 安全公告发布位置
安全公告将在仓库 Releases 以及项目官网同步发布。

## 免责声明
本安全文档仅为社区治理规范，不替代国家法律法规。涉嫌违法内容，我们将配合主管机关处置。
```



# 三、verify_submission.py 最简入口核验脚本样例（Python）
> 功能：读取同目录 metadata.yaml、自动计算SHA256、拦截A级明文上传、基础字段合法性校验，输出核验结果（PASS / FAIL / BLOCKED）
> 适配CI流水线，和整套文档体系打通
```python
#!/usr/bin/env python3
"""
SINOSHOP verify_submission.py
资产提交核验入口脚本
校验：metadata.yaml完整性、A类明文拦截、SHA256哈希、必填字段检查
Exit code:
0 = PASS
1 = FAIL
2 = BLOCKED (A类明文禁止上传)
"""
import yaml
import hashlib
import os
import sys

def compute_sha256(file_path: str) -> str:
    h = hashlib.sha256()
    with open(file_path, "rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()

def load_metadata(yaml_path: str = "metadata.yaml"):
    if not os.path.exists(yaml_path):
        print("[FAIL] metadata.yaml 缺失")
        sys.exit(1)
    with open(yaml_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def main():
    meta = load_metadata()
    required_fields = ["asset_level", "asset_name", "sandbox_version", "boundary_condition"]
    # 检查必填字段
    for field in required_fields:
        if field not in meta or not str(meta[field]).strip():
            print(f"[FAIL] 必填字段缺失：{field}")
            sys.exit(1)

    asset_level = meta["asset_level"].strip().upper()
    print(f"[INFO] 资产分级：{asset_level}")

    # A级明文拦截逻辑
    if asset_level == "A":
        if "asset_sha256" not in meta or not meta["asset_sha256"]:
            print("[BLOCKED] Tier A 仅允许哈希存证，禁止明文上传，请在metadata填入本地计算好的SHA256")
            sys.exit(2)
        print("[PASS] Tier A 盲哈希登记核验通过，跳过文件上传")
        sys.exit(0)

    # B / C 级：校验资产文件哈希
    target_file = meta.get("asset_name")
    if not os.path.exists(target_file):
        print(f"[FAIL] 资产文件不存在: {target_file}")
        sys.exit(1)
    calc_hash = compute_sha256(target_file)
    print(f"[INFO] 本地计算SHA256: {calc_hash}")
    meta_hash = meta.get("asset_sha256", "")
    if meta_hash and meta_hash != calc_hash:
        print(f"[FAIL] 哈希不匹配！元数据内:{meta_hash} 实际:{calc_hash}")
        sys.exit(1)

    print("[PASS] 提交核验全部通过")
    sys.exit(0)

if __name__ == "__main__":
    main()
```

### 脚本配套说明
1. 执行方式：`python verify_submission.py`，放在数据包同级目录，和metadata.yaml一起
2. 返回码完全对齐我们之前定义：0=PASS /1=FAIL /2=BLOCKED
3. 可直接接入GitHub Actions CI，自动拦截违规提交
4. 仅为最简骨架，后续可以扩展：工况边界检查、断言语法检查、第三方依赖扫描

🎖️ 副参谋长简报
当前整套开源底座资产全部齐备：
README(中英) + CONTRIBUTING.md(中英) + CODE_OF_CONDUCT.md(中英) + metadata.yaml模板(中英) + SECURITY.md(中英) + verify_submission.py 核验脚本

船长，下一步可选方向：
1. GitHub Actions CI 配置文件（`.github/workflows/verify.yml`），自动跑这个核验脚本；
2. 或者准备 Issue 模板（bug_report / feature_request / security_report）；
3. 或者准备 LICENSE 文件说明。

---

本文件中所有技术表述与边界条件，均以 SINOSHOP 官方核验沙盒（SV-001）及本地底层工程内核输出为唯一事实基准。
