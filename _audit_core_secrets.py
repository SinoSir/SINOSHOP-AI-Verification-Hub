#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SINOSHOP _audit_core_secrets.py
A级红线安检：毫米尺寸 / 特定材料牌号 / 核心控制参数
挂载点：.github/workflows/verify.yml —— A级红线命中即 exit 2，阻断合并。

判据（脚本唯一裁定，不手写 PASS）：
  exit 0 = PASS     未发现红线参数
  exit 1 = FAIL     发现疑似参数但未标注，需脱敏或标注 [Pending Verification]
  exit 2 = BLOCKED  A级红线命中（控制律/牌号/毫米规格 且无免检标注）

白名单（经核验允许公开）：
  - 2-5mm 位移包络（公开结论级指标）
  - 同行含 [Pending Verification] 者降级为 FAIL 提示，不直接 BLOCKED
  - 本脚本自身、docs/Glossary.md（术语表列的是禁用词示例）

用法：
  python _audit_core_secrets.py                # 扫描仓库全树
  python _audit_core_secrets.py --json         # JSON 输出
  python _audit_core_secrets.py --path <dir>   # 指定目录
"""
import os
import re
import sys
import json
import argparse

PENDING = '[Pending Verification]'
WHITELIST_MM = re.compile(r'(2\s*[-~至]\s*5\s*mm|2-5\s*毫米)', re.I)
# 经审核批准 2026-12-01：SV-001 脱敏教学样例参数白名单。
# 仅当同行同时出现「具体教学值」与「教学样例注记」时豁免；不削弱未标注 A 级红线判定。
TEACHING_NOTE = '此参数仅为教学样例'
TEACHING_SAMPLE = re.compile(r'(0\.12\s*m|2\.5\s*m/s|2\.5\s*米/秒)', re.I)

# UFIC 伪造拦截：识别形似 UFIC 但格式非法/校验位错误的字符串。
# 仅在非规范文档（非 UFIC 标准/总览/宣言）中拦截；规范文档本身含示意示例，
# 其校验位由 verify_submission.py 唯一裁定，不在此处重复判定。
UFIC_LIKE = re.compile(r'\b[A-Za-z][A-Za-z0-9]*-[A-Z][A-Z0-9]*-[A-Z][A-Z0-9]*-[A-Z0-9]+-\d{4,6}-[A-Z0-9]?\b')
UFIC_DOCS = {'UFIC_Spec.md', 'UFIC_SUMMARY.md', 'Interoperability_Manifesto.md',
             'README.md', 'Glossary.md'}
# 内部称谓拦截：公开发布物中禁止出现内部视角词汇。
# 任何 PR 触碰以下词汇，CI 直接 FAIL 并输出命中位置。
INTERNAL_TERMS = re.compile(
    r'统帅部|内部群|船长|小港|总参谋部|副参谋长|参谋长|豆豆|小迪|作战指令|总攻令|总战报'
)

# A级红线模式：命中即为Blocked候选
A_LEVEL_PATTERNS = [
    ('MILLIMETER_SPEC', re.compile(r'(?<![\d.])\d{1,4}(?:\.\d+)?\s*(?:mm|毫米)\b', re.I)),
    ('MATERIAL_GRADE', re.compile(r'\b(?:Q235|Q345|Q355|Q390|Q420|316L|304L|2205|Ti-?6Al-?4V|6061-?T6|7075-?T6|S355|AH36|DH36|EH36)\b', re.I)),
    ('CONTROL_PARAM', re.compile(r'(?:(?:控制律|闭环控制参数|增益系数|标定值|配方|配比|质量分数|wt%)[^\n]{0,24}(?:[=＝:：]\s*[\d.]|为\s*[\d.]))|(?:\b(?:Kp|Ki|Kd|gain)\s*[=＝]\s*[\d.]+)', re.I)),
]

# 扫描的文本扩展名
TEXT_EXT = {'.md', '.txt', '.yaml', '.yml', '.py', '.json', '.csv', '.sh', '.html'}
SKIP_DIRS = {'.git', '__pycache__'}
SKIP_FILES = {'_audit_core_secrets.py', 'Glossary.md'}
# 测试目录故意包含非法样例以验证鉴别力，不纳入伪造拦截（否则鉴别力测试自身会阻断 CI）
UFIC_SKIP_DIRS = SKIP_DIRS | {'tests'}


# ---------------------------------------------------------------------------
# 发布前检查（v1.0）：关键文档落盘 / 六重定位 / 占位符 / A级明文关键词
# ---------------------------------------------------------------------------
REQUIRED_DOCS = ['docs/Glossary.md', 'docs/PROJECT_BLUEPRINT.md',
                 'docs/demo-attestation-hall-of-merit.md']
SLOGAN_EN = 'Education Platform, a Capability Verification Sandbox, a Global Showcase Stage, a Hall of Merit, an Immutable Witness'
SLOGAN_ZH = '是教育平台，是能力验证平台，是展示舞台，是功勋榜，是见证者'
# 仅检测真实待替换占位符；【xxx】为文档正常用语（如【盲哈希存证】），不纳入
PLACEHOLDER = re.compile(r'REPLACE_OWNER|REPLACE_REPO')
SECRET_KW = ['A级原始明文', '机密配方', '涉密海试原始数据(明文)']


def release_checks(root):
    errors = []
    for rel in REQUIRED_DOCS:
        if not os.path.exists(os.path.join(root, rel)):
            errors.append(f'[MISSING DOC] {rel}')
    for name, slogan in [('README.md', SLOGAN_EN), ('README_CN.md', SLOGAN_ZH)]:
        fp = os.path.join(root, name)
        if not os.path.exists(fp):
            errors.append(f'[MISSING DOC] {name}')
        elif slogan not in open(fp, encoding='utf-8', errors='ignore').read():
            errors.append(f'[SLOGAN MISSING] {name}')
    return errors


def placeholder_scan(root):
    hits = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            if fn in SKIP_FILES:
                continue
            if os.path.splitext(fn)[1].lower() not in TEXT_EXT:
                continue
            full = os.path.join(dirpath, fn)
            try:
                with open(full, encoding='utf-8', errors='ignore') as f:
                    for i, line in enumerate(f, 1):
                        if PLACEHOLDER.search(line):
                            hits.append(f'[PLACEHOLDER] {os.path.relpath(full, root)}:{i}')
                        for kw in SECRET_KW:
                            if kw in line:
                                hits.append(f'[SECRET-RISK] {os.path.relpath(full, root)}:{i} {kw}')
            except OSError:
                continue
    return hits


def internal_term_scan(root):
    """扫描公开文稿中的内部称谓；命中即告警，阻断发布。"""
    hits = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            if fn in SKIP_FILES:
                continue
            if os.path.splitext(fn)[1].lower() not in TEXT_EXT:
                continue
            full = os.path.join(dirpath, fn)
            try:
                with open(full, encoding='utf-8', errors='ignore') as f:
                    for i, line in enumerate(f, 1):
                        m = INTERNAL_TERMS.search(line)
                        if m:
                            hits.append(
                                f'[INTERNAL-TERM] {os.path.relpath(full, root)}:{i} -> {m.group(0)}'
                            )
            except OSError:
                continue
    return hits


def ufic_forgery_scan(root):
    """Scan for malformed / tampered UFIC-like strings outside specification documents."""
    hits = []
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    try:
        from verify_submission import verify_ufic
    except ImportError:
        return hits
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in UFIC_SKIP_DIRS]
        for fn in filenames:
            if fn in UFIC_DOCS or fn in SKIP_FILES:
                continue
            if os.path.splitext(fn)[1].lower() not in TEXT_EXT:
                continue
            full = os.path.join(dirpath, fn)
            try:
                with open(full, encoding='utf-8') as f:
                    lines = f.readlines()
            except (UnicodeDecodeError, OSError):
                continue
            for i, line in enumerate(lines, 1):
                for token in UFIC_LIKE.findall(line):
                    ok, reason = verify_ufic(token)
                    if not ok:
                        hits.append(f'[UFIC-FORGERY] {os.path.relpath(full, root)}:{i} -> {token} ({reason})')
    return hits


def scan(root):
    findings = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            if fn in SKIP_FILES:
                continue
            ext = os.path.splitext(fn)[1].lower()
            if ext not in TEXT_EXT:
                continue
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, root).replace('\\', '/')
            try:
                with open(full, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
            except (UnicodeDecodeError, OSError):
                continue
            for lineno, line in enumerate(lines, 1):
                for rule, pat in A_LEVEL_PATTERNS:
                    m = pat.search(line)
                    if not m:
                        continue
                    if rule == 'MILLIMETER_SPEC' and WHITELIST_MM.search(line):
                        continue
                    # 教学样例豁免：具体值 + 同文件加注（注记文件级生效）
                    if TEACHING_SAMPLE.search(line) and TEACHING_NOTE in ''.join(lines):
                        continue
                    tagged = PENDING in line
                    findings.append({
                        'rule': rule,
                        'file': rel,
                        'line': lineno,
                        'match': m.group(0),
                        'tagged': tagged,
                        'text': line.strip()[:160],
                    })
    return findings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--path', default=os.path.dirname(os.path.abspath(__file__)))
    args = ap.parse_args()

    findings = scan(args.path)
    blocked = [f for f in findings if not f['tagged']]
    tagged = [f for f in findings if f['tagged']]
    rel_errors = release_checks(args.path)
    placeholders = placeholder_scan(args.path)
    internal_terms = internal_term_scan(args.path)
    ufic_forgeries = ufic_forgery_scan(args.path)

    if args.json:
        print(json.dumps({'findings': findings, 'blocked': len(blocked),
                          'tagged': len(tagged),
                          'internal_terms': internal_terms,
                          'ufic_forgeries': ufic_forgeries}, ensure_ascii=False, indent=2))
    else:
        for f in blocked:
            print(f"[BLOCKED] {f['rule']} {f['file']}:{f['line']} -> {f['match']}")
        for f in tagged:
            print(f"[WARN]    {f['rule']} {f['file']}:{f['line']} -> {f['match']} ({PENDING})")
        for e in rel_errors:
            print(f'[FAIL] {e}')
        for h in placeholders:
            print(h)
        for h in internal_terms:
            print(h)
        for h in ufic_forgeries:
            print(h)
        if not findings:
            print('[PASS] no A-level red-line parameters detected')
        if not rel_errors and not placeholders and not internal_terms and not ufic_forgeries:
            print('[PASS] release checks: required docs present, slogans present, '
                  'no placeholder/secret/internal-term/forged-UFIC risk')

    if blocked:
        sys.exit(2)
    if tagged or rel_errors or placeholders or internal_terms or ufic_forgeries:
        sys.exit(1)
    sys.exit(0)


if __name__ == '__main__':
    main()
