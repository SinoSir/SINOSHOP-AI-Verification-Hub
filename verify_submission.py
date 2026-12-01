#!/usr/bin/env python3
# -*- coding: utf-8 -*-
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
import glob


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
    # 批量模式：扫描所有子目录 metadata.yaml（兼容 CI 全仓校验）
    metas = sorted(glob.glob("metadata.yaml") + glob.glob("*/metadata.yaml") + glob.glob("*/*/metadata.yaml"))
    if not metas:
        print("[FAIL] 未找到任何 metadata.yaml")
        sys.exit(1)

    for meta_path in metas:
        base = os.path.dirname(meta_path) or "."
        print(f"[INFO] ===== Verifying {base} =====")
        meta = load_metadata(meta_path)
        required_fields = ["asset_level", "asset_name", "sandbox_version", "boundary_condition"]
        for field in required_fields:
            if field not in meta or not str(meta[field]).strip():
                print(f"[FAIL] 必填字段缺失：{field} @ {meta_path}")
                sys.exit(1)

        asset_level = str(meta["asset_level"]).strip().upper()
        print(f"[INFO] 资产分级：{asset_level}")

        if asset_level == "A":
            if not meta.get("asset_sha256"):
                print("[BLOCKED] Tier A 仅允许哈希存证，禁止明文上传，请在metadata填入本地计算好的SHA256")
                sys.exit(2)
            print("[PASS] Tier A 盲哈希登记核验通过，跳过文件上传")
            continue

        target_file = meta.get("asset_name")
        full_target = os.path.join(base, target_file) if target_file else ""
        if not target_file or not os.path.exists(full_target):
            print(f"[FAIL] 资产文件不存在: {full_target}")
            sys.exit(1)
        calc_hash = compute_sha256(full_target)
        print(f"[INFO] 本地计算SHA256: {calc_hash}")
        meta_hash = meta.get("asset_sha256", "")
        if meta_hash and meta_hash != calc_hash:
            print(f"[FAIL] 哈希不匹配！元数据内:{meta_hash} 实际:{calc_hash}")
            sys.exit(1)

        print("[PASS] 提交核验全部通过")

    sys.exit(0)


if __name__ == "__main__":
    main()
