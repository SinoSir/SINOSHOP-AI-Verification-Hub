# 首课 · 跑通第一份断言报告
# Lesson One · Run your first assertion report

---

## 中文

欢迎。这节课只要 3 分钟，你会亲手跑出一个通过样例和一个失败样例，并学会读报告。你只需要 Python 3，不需要安装任何第三方库。

### 第 0 步 · 拿到样例

从下载链接取得首批 32 组断言压缩包，解压后进入 `open-lab/` 目录。目录里有两个关键文件夹：`assertions/`（断言脚本）与 `cases/`（脱敏算例）。

### 第 1 步 · 运行正例

```bash
python3 assertions/e01_finite-and-bounded-normalized-values.py cases/case_e01.json
```

你会看到类似输出：

```
[PASS] E01 finite & bounded normalized values | case=OPENLAB-E01
        verified: all 5 value(s) are finite numbers within the inclusive band [0.0, 1.0]
        scope: this PASS means ONLY that this assertion passed for this case under these inputs; it is NOT an engineering validation.
```

**这份 PASS 验证了什么？** 它只说明一件事：算例 `OPENLAB-E01` 里的 5 个值都是有限数，且都落在 `[0.0, 1.0]` 这个区间内。仅此而已。它不说明任何真实工程结构的强度、安全或可用性。

### 第 2 步 · 运行反例

```bash
python3 assertions/e01_finite-and-bounded-normalized-values.py cases/case_e01_counterexample.json
```

这个算例和正例几乎一样，只把第 3 个值从 `0.5` 改成了 `1.4`。你会看到：

```
[FAIL] E01 finite & bounded normalized values | case=OPENLAB-E01-COUNTEREXAMPLE
        checked 5 value(s) against band [0.0, 1.0]
        unmet condition(s): index 2 value=1.4 is outside the inclusive band [0.0, 1.0]
        meaning: a stated input condition was not met; no engineering conclusion is drawn.
```

**这份 FAIL 说明了什么？** 报告直接点名：第 2 号索引（从 0 开始数，即第 3 个值）是 `1.4`，超出了 `[0.0, 1.0]`。断言失败的原因清晰、可定位、可复现。

### 第 3 步 · 读懂报告的三条原则

1. **PASS 是有条件的**：退出码 `0` 表示"该断言在该算例、该条件下通过"，不是通用结论。
2. **FAIL 是可定位的**：报告会指出哪个值、违反了哪条条件；把它当作调试线索，而非否定整个方法。
3. **边界是硬约束**：这些是归一化教学算例，用于教学、结果复现与逻辑验证。真实工程的设计、选型和安全验收须另行开展专业验证。

### 想继续？

用 `run_all.py` 一次跑完全部 32 组：

```bash
python3 run_all.py
```

发现算例偏差或逻辑问题，欢迎提交 Issue，附上算例版本、运行环境、预期结果与实际结果。

---

## English

Welcome. This lesson takes three minutes: you will run one passing case and one failing case, then learn to read the report. You only need Python 3 — no third-party packages.

### Step 0 · Get the sample

Download the first-batch archive and extract it into the `open-lab/` directory. Two folders matter: `assertions/` (assertion scripts) and `cases/` (desensitized cases).

### Step 1 · Run the passing case

```bash
python3 assertions/e01_finite-and-bounded-normalized-values.py cases/case_e01.json
```

```
[PASS] E01 finite & bounded normalized values | case=OPENLAB-E01
        verified: all 5 value(s) are finite numbers within the inclusive band [0.0, 1.0]
        scope: this PASS means ONLY that this assertion passed for this case under these inputs; it is NOT an engineering validation.
```

**What did this PASS verify?** One thing only: the five values in case `OPENLAB-E01` are all finite and within `[0.0, 1.0]`. Nothing about real-world strength, safety, or fitness for use.

### Step 2 · Run the counterexample

```bash
python3 assertions/e01_finite-and-bounded-normalized-values.py cases/case_e01_counterexample.json
```

This case is identical except index 2 was changed from `0.5` to `1.4`:

```
[FAIL] E01 finite & bounded normalized values | case=OPENLAB-E01-COUNTEREXAMPLE
        checked 5 value(s) against band [0.0, 1.0]
        unmet condition(s): index 2 value=1.4 is outside the inclusive band [0.0, 1.0]
        meaning: a stated input condition was not met; no engineering conclusion is drawn.
```

**What does this FAIL say?** It names the exact problem: index 2 (the third value, zero-based) is `1.4`, outside `[0.0, 1.0]`. The reason is specific, locatable, and reproducible.

### Step 3 · Three rules for reading reports

1. **PASS is conditional**: exit code `0` means "this assertion passed for this case under these inputs" — not a general claim.
2. **FAIL is locatable**: the report names the value and the broken condition; treat it as a debugging clue, not a verdict on the method.
3. **The boundary is hard**: these are normalized teaching cases for instruction, result reproduction and logic verification. Real engineering design, selection, and safety acceptance require separate professional validation.

### Want more?

Run all 32 assertions at once:

```bash
python3 run_all.py
```

If you find a case deviation or logic issue, open an Issue with the case version, environment, expected result, and actual result.
