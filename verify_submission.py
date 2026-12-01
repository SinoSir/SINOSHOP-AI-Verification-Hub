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