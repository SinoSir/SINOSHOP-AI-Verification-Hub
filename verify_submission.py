#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SINOSHOP verify_submission.py
资产提交核验入口脚本
校验：metadata.yaml完整性、A类明文拦截、SHA256哈希、必填字段检查、UFIC 格式与校验位
Exit code:
0 = PASS
1 = FAIL
2 = BLOCKED (A类明文禁止上传 / 非法 UFIC)

UFIC format: [System-Code]-[Component-Class]-[Functional-Tier]-[Physical-Size]-[Serial-No]-[Check-Digit]
Check digit: uppercase letter derived from the sum of alphanumeric values of the first five fields mod 26.
"""
import yaml
import hashlib
import os
import re
import sys
import glob

# System code preserves the canonical mixed-case brand form (e.g. SinoSFT);
# remaining fields are uppercase. Check digit is always uppercase.
UFIC_RE = re.compile(
    r'^[A-Za-z][A-Za-z0-9]*-[A-Z][A-Z0-9]*-[A-Z][A-Z0-9]*-[A-Z0-9]+-\d{5}-[A-Z]$'
)


def ufic_check_digit(prefix: str) -> str:
    """Deterministic check digit: sum of ord(char) over the first five fields, mod 26."""
    total = sum(ord(c) for c in prefix if c.isalnum())
    return chr(ord('A') + total % 26)


def verify_ufic(code: str):
    """Return (ok, reason). Structural and check-digit validation only; no engineering claim."""
    if not isinstance(code, str) or not code.strip():
        return False, 'missing UFIC'
    code = code.strip()
    if not UFIC_RE.match(code):
        return False, 'malformed UFIC (format/charset/field length)'
    prefix, given = code.rsplit('-', 1)
    expected = ufic_check_digit(prefix)
    if given != expected:
        return False, f'check digit mismatch (expected {expected})'
    return True, 'valid'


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
    # UFIC 接口校验钩子：第三方提交必须携带合法 UFIC；内部受控 SKIP 仅用于平台内部构件。
    # 由 --ufic 显式触发，避免影响既有 metadata 全仓扫描路径。
    if '--ufic' in sys.argv:
        idx = sys.argv.index('--ufic')
        code = sys.argv[idx + 1] if len(sys.argv) > idx + 1 else ''
        third_party = '--third-party' in sys.argv
        skip = '--skip' in sys.argv
        if skip and third_party:
            print('[FAIL] SKIP is not permitted for third-party devices')
            sys.exit(1)
        if skip:
            print('[SKIP] platform-internal controlled case; UFIC validation waived by explicit flag')
            sys.exit(0)
        ok, reason = verify_ufic(code)
        if not ok:
            print(f'[FAIL] {reason}: {code}')
            sys.exit(1)
        expected = ufic_check_digit(code.rsplit('-', 1)[0])
        print(f'[PASS] UFIC valid: {code} (check digit {expected})')
        sys.exit(0)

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
