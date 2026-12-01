# 《工程师手记》专栏

> 核心信条：**可以不说，说的都是真的。**
> 我们坚持“不伤害”原则：不伤害众生，也不伤害自己。保护核心技术，避免被误用或攻击；公开的一切，均真实可核验。

## 专栏开篇语

这不是 SINOSHOP 团队的独家日记，这是向全球工程师发出的邀请函。

我们希望通过这第一篇手记起示范作用，带动全球各地的工程师，在我们的平台上，用你们真实的踩坑经验、你独有的代码风格、你个性化的智慧，写下属于你们的《工程师手记》。让碳基的创意与硅基的算力在这里交织，展现出最璀璨的意识光彩。

每一篇手记都遵循同一套自检：**认知价值**（避坑指南与边界说明）、**复用价值**（可直接上手的代码、模板或脱敏日志）、**思想价值**（升华出普适的工程哲学）。不符合，坚决不发。

投稿规范见仓库 [CONTRIBUTING.md](../../CONTRIBUTING.md) 第 11 节。

---

# 工程师手记 #001｜为什么我们宁可报错，也绝不手写 PASS

标签：CI校验、自动化断言、工程可信性、开源合规、数据集溯源

> 前置声明：本文为脱敏工程复盘，不包含 A 级涉密设计参数；所有示例脚本为通用模板，可直接复用在仿真、数据集校验流水线。
> 核心信条：可以不说，说的都是真的。

## 1. 场景复盘：那个很诱人的“省事方案”

在海洋工程仿真、浮体稳性计算、数据集入库的自动化校验流水线中，有一个几乎所有工程师都遇到过的选择：

某项工况暂时来不及标定、试验数据尚未补齐、边界条件还在迭代，为了先让整条 CI 流程跑通，直接写下 `assert True`，硬编码一个 PASS，让校验项直接放行。

这个选择短期看上去收益很高：流程绿灯、不阻塞后续测试、不耽误进度。

我们团队早期讨论方案时，也曾认真权衡过这种做法。但经过多轮工况回溯、审计链条推演，我们最终确立了一条不可动摇的铁律：**自动化校验脚本，绝不手写静态 PASS**。

对于悬浮隧道、海上基建这类高风险工程，一次看似无伤大雅的跳过，会埋下一连串连锁隐患：

- 版本迭代之后，团队很容易遗忘哪些校验项是临时搁置的；
- 仿真输出、数据集版本更新后，被跳过的检查永久失效，无人感知；
- 哈希存证、数据溯源链条断裂，无法向评审、开源社区证明：结论经过核验；
- 当引入 AI 辅助批量处理、自动后处理仿真数据时，AI 会学习这套“跳过校验”范式，放大幻觉风险。

**避坑指南**

如果确实需要临时搁置一项验证，正确方案不是固定写入 PASS，而是显式标记为 `SKIP`，写明搁置原因、关联 Issue 编号、计划复核时间，并且完整写入审计日志，留下永久可追溯的痕迹。

放行 ≠ 跳过校验，搁置必须留下证据。

## 2. 可复用代码模板

代码见 [`assets/_audit_check_template.py`](assets/_audit_check_template.py)，元数据模板见 [`assets/check_meta.json`](assets/check_meta.json)。

```python
# _audit_check_template.py 通用校验模板
# 规范：禁止硬编码 assert True / 静态PASS
from dataclasses import dataclass
import hashlib

@dataclass
class CheckResult:
    check_id: str
    status: str       # 状态枚举：PASS / FAIL / SKIP
    message: str
    evidence_hash: str # 输入文件SHA256，用于溯源
    planned_review_date: str = None # SKIP状态必填

def calc_sha256(filepath: str) -> str:
    """计算文件SHA256哈希，用于证据存证"""
    h = hashlib.sha256()
    with open(filepath, "rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()

def run_check(check_name: str, condition: bool, evidence_path: str, skip_reason: str = None):
    evidence_hash = calc_sha256(evidence_path)
    if skip_reason is not None:
        return CheckResult(
            check_id=check_name,
            status="SKIP",
            message=f"校验临时搁置：{skip_reason}",
            evidence_hash=evidence_hash
        )
    if condition:
        return CheckResult(check_id=check_name, status="PASS", message="校验通过", evidence_hash=evidence_hash)
    else:
        return CheckResult(check_id=check_name, status="FAIL", message="校验不满足，流水线阻断", evidence_hash=evidence_hash)

# ---------------- 示例调用 ----------------
# ❌ 错误写法：assert True
# ✅ 正确搁置写法：显式SKIP，绑定跟踪工单
# res = run_check(
#     "viv_amplitude_check",
#     condition=False,
#     evidence_path="sim_result.csv",
#     skip_reason="1000m跨涡激振动工况待标定，跟踪Issue#127"
# )
```

配套元数据模板 `check_meta.json`，用于每一轮校验归档：

```json
{
  "manuscript_id": "ENG-001",
  "topic": "ci_assert_rule",
  "data_class": "C",
  "is_sensitive": false,
  "reviewer": "engineer_team",
  "commit_hash": "",
  "audit_timestamp": ""
}
```

## 3. 工程思考：普适的底层逻辑

自动化断言是人类防范 AI 幻觉的最后防线。

脚本里的 PASS，只应当由可核验的条件计算得出，而不是工程师手动敲出来。
手写静态 PASS，本质上是把“还没有验证的假设”伪装成“已经验证完成的事实”。

工程可信性，从来不取决于流水线跑得多快、绿灯多好看。
可信，来自每一条结论背后，都保留一条完整、可回溯、可复核的证据链。

这条准则并不局限于跨海悬浮隧道、海洋基建。
任何和安全仿真、数据集治理、AI 生成结论、算力调度打交道的工程团队，都可以复用这套思维。速度可以让步，证据不能消失。

## 4. 共建邀请

这不是我们团队独有的技术日记，这是面向全球工程师的邀请函。
如果你也在 CI 流水线、仿真计算、数据集校验中踩过同类的坑，欢迎提交你的手记，分享你的踩坑复盘、实现思路与工程思考。
在这里，碳基的经验创意，和硅基的算力工具彼此交织，沉淀坦诚、可复现、可复用的工程经验。

文末标签：#OpenEngineering #CI #DataAudit #MarineInfrastructure

---

# Engineer's Note #001 | Why We Choose Failure Over Hardcoded PASS

Tags: CI Validation, Automated Assertion, Engineering Trustworthiness, Open Source Compliance, Dataset Traceability

> Disclaimer: This is a sanitized engineering retrospective. No Class-A confidential design parameters are disclosed. All sample scripts are generic templates and can be directly reused in simulation and dataset validation pipelines.
> Core Creed: We do not have to share everything, but everything we share is true.

## 1. Scene Recap: The Tempting Quick Fix

In offshore engineering simulation, floating-body stability calculation and dataset ingestion pipelines, every engineer faces a familiar temptation:

When certain working conditions are not yet calibrated, test data is incomplete, or boundary conditions are still evolving, we can simply write `assert True` to hardcode a PASS and let the validation item pass, so the whole CI pipeline turns green.

This approach seems rewarding in the short term: the pipeline runs smoothly, downstream tests are not blocked, and progress stays on track.

Our team once discussed this option seriously. After reviewing multiple working-condition cases and tracing audit chains, we established a non-negotiable rule: **never hardcode static PASS in automated validation scripts.**

For high-risk engineering such as submerged floating tunnels and offshore infrastructure, one seemingly harmless skip creates cascading risks:

- As versions iterate, the team may forget which validation items were temporarily suspended;
- After simulation outputs or datasets are updated, skipped checks remain disabled silently, with no alert;
- Hash proof-of-record and data traceability chains break. We cannot prove to reviewers or the open-source community that results have been validated;
- When AI is introduced for batch processing and post-processing simulation data, the model learns the pattern of skipping validation and amplifies hallucination risks.

**Pitfall Guide**

If validation must be temporarily suspended, the correct practice is not to hardcode PASS. Explicitly mark the status as `SKIP`, document the reason for suspension, link the relevant Issue ticket, record the planned review date, and log the full record in the audit trail.

Approval is not equal to skipping validation. Suspension must leave evidence.

## 2. Reusable Code Template

See [`assets/_audit_check_template.py`](assets/_audit_check_template.py) and [`assets/check_meta.json`](assets/check_meta.json).

```python
# _audit_check_template.py Generic validation template
# Rule: Do NOT hardcode assert True / static PASS
from dataclasses import dataclass
import hashlib

@dataclass
class CheckResult:
    check_id: str
    status: str       # Enum: PASS / FAIL / SKIP
    message: str
    evidence_hash: str # SHA256 of input file for traceability
    planned_review_date: str = None # Mandatory for SKIP status

def calc_sha256(filepath: str) -> str:
    """Calculate SHA256 hash for evidence archiving"""
    h = hashlib.sha256()
    with open(filepath, "rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()

def run_check(check_name: str, condition: bool, evidence_path: str, skip_reason: str = None):
    evidence_hash = calc_sha256(evidence_path)
    if skip_reason is not None:
        return CheckResult(
            check_id=check_name,
            status="SKIP",
            message=f"Validation suspended: {skip_reason}",
            evidence_hash=evidence_hash
        )
    if condition:
        return CheckResult(check_id=check_name, status="PASS", message="Validation passed", evidence_hash=evidence_hash)
    else:
        return CheckResult(check_id=check_name, status="FAIL", message="Validation failed, pipeline aborted", evidence_hash=evidence_hash)

# ---------------- Example Usage ----------------
# ❌ Bad practice: assert True
# ✅ Proper suspension: explicit SKIP linked to ticket
# res = run_check(
#     "viv_amplitude_check",
#     condition=False,
#     evidence_path="sim_result.csv",
#     skip_reason="VIV amplitude for 1000m span pending calibration, tracked at Issue#127"
# )
```

Attached metadata template `check_meta.json` for archiving every validation run:

```json
{
  "manuscript_id": "ENG-001",
  "topic": "ci_assert_rule",
  "data_class": "C",
  "is_sensitive": false,
  "reviewer": "engineer_team",
  "commit_hash": "",
  "audit_timestamp": ""
}
```

## 3. Engineering Reflection: Universal Underlying Logic

Automated assertions are humanity's last line of defense against AI hallucination.

A PASS in scripts should only be derived from verifiable conditions, not typed manually by engineers.
Hardcoding a static PASS is essentially dressing up an unproven hypothesis as a verified conclusion.

Engineering trustworthiness never depends on pipeline speed or green checkmarks.
Trust comes from a complete, traceable, auditable chain of evidence behind every conclusion.

This rule is not limited to submerged floating tunnels or marine infrastructure.
Any engineering team working with safety-critical simulation, dataset governance, AI-generated outputs, or computing resource scheduling can adopt this mindset. Speed may yield, but evidence must not disappear.

## 4. Open Invitation

This is not our team's private technical diary. It is an open invitation to engineers worldwide.
If you have hit similar roadblocks in CI pipelines, simulation workflows, or dataset validation, feel free to submit your own note. Share your pitfalls, implementations, and engineering reflections.
Here, carbon-based experience and creativity interweave with silicon-based computational power, building a community of honest, reproducible, reusable engineering knowledge.

Tags: #OpenEngineering #CI #DataAudit #MarineInfrastructure
