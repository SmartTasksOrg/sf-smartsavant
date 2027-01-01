# sf-smartsavant — a model-agnostic design council — structured stakeholder review of any idea

**Run an idea past a roster of stakeholder perspectives and get structured, auditable views back — not one blind take.**

```
pip install sf-smartsavant        # one command · imports out of the box
```

Keywords: design review · stakeholder analysis · decision council · red-team an idea · blind spots · structured critique · devil's advocate · model-agnostic review.

🏛 **Maps to:** NIST AI RMF MAP/GOVERN · ISO 42001 — supporting technical controls + audit evidence, **not** a compliance product (see COMPLIANCE-CROSSWALK.md; not legal advice).

---

<!-- smarttasks-stackmap -->
## ðŸ§± Where this fits in the stack

Position of **sf-smartsavant** in the SmartTasks / IAIso dependency graph, derived from the repos' own manifests. Full map: [dependency & link matrix](https://github.com/SmartTasksOrg/IAISO/blob/main/IAIso/DEPENDENCY_MATRIX.md).

**Supporting repos it depends on (upstream):** none declared â€” this repo stands alone at the base of its chain.

**Dependent repos that build on it (downstream):** none declared yet.

```mermaid
flowchart TD
  sf_smartsavant([sf-smartsavant]):::self
  fam([SmartTasks / IAIso family]) -.composes with.- sf_smartsavant
  classDef self fill:#0b6,stroke:#073,color:#fff;
```
<!-- /smarttasks-stackmap -->

## 🔎 Symptoms you may be seeing

- Decisions get made from **one perspective** and the blind spot surfaces later.
- Reviews are **unstructured** — whoever is loudest wins.
- You want **multiple stakeholder lenses** (security, UX, ops, customer) on an idea, on demand.
- There's **no auditable record** of the views that shaped a decision.

## 👥 Who this is for

Anyone making a design or product decision who wants structured, multi-perspective review before committing.

## ⚠️  The problem

A single reviewer has a single blind spot. A council of stakeholder lenses surfaces the objection you didn't think of — and records who raised it — before the decision is locked.

## 🔥  The risk

| if this happens … | area | unchecked |
|---|---|:--:|
| one-perspective decision | blind spots | ✕ surprise later |
| loudest-voice review | rigor | ✕ unstructured |
| no record of views | audit | ✕ none |

## ✅  The solution

```python
from sf_smartsavant import Council, StubAdapter
result = Council("Should we ship feature X?", StubAdapter()).run()
# result.locked_decisions / result.flags / result.rounds / result.decision_tree
```

## 🔌  Snaps into your stack

| you have | the one line |
|---|---|
| an idea + an adapter | `Council(idea, adapter).run()` |
| your model backend | any `LLMAdapter` (or `StubAdapter` / `ReplayAdapter`) |
| a custom roster/phases | `Council(..., roster=…, phases=…)` |
| an audit record | `result.locked_decisions`, `audit_result(...)` |

## ▶  Reproduce *your* symptom in 60 seconds

```
python -m pytest tests/test_symptoms.py -q
python tests/test_symptoms.py
```

## 🔬  Proof

```
 ✓ imports out of the box
 ✓ runs a multi-perspective council with a pluggable model backend
 ✓ symptom tests pass — a council run returns structured, recorded views
```

## 🧩 The rest of the stack — this is one control; the family is the moat

| the gap this package doesn't close alone | the sibling that does |
|---|---|
| lint the prompt first | **sf-smartprompt** |
| check the output | **sf-smartcheck** |
| record decisions as policy | **sf-smartpolicytranslator** |

Closure is a property of the **stack** (24 installable packages + `iaiso-layer0-governor`, the out-of-process Layer-0 enforcer) plus the infra you run (egress proxy, the hypervisor/KVM host) — not of any single package.

Part of the IAIso / Smart family. Apache-2.0.

<!-- smarttasks-funding -->
## Supporting this work

Open-source work from **[SmartTasks.Cloud](https://smarttasks.cloud)**. We give back about 80% of
what we learn building SmartTasks - the vetted registry, [IAIso](https://github.com/SmartTasksOrg/IAISO)
and SmartFabric - as free, open tools, and we're for keeping a **human in the loop (HITL)**. Two ways
to keep it going:

- **[Fund the work](https://smarttasks.cloud/open-source)** - one-time or monthly, any amount helps
  keep these tools free. Already a monthly supporter? [Manage it here](https://smarttasks.cloud/open-source/manage).
- **[Rep the crew that keeps a human in the loop](https://smarttasks.cloud/shop)** - HITL merch
  (print-on-demand, U.S. shipping). The badge; the mission is the point.

Prefer not to spend anything? Sign up for updates on the same page - and share the work.
