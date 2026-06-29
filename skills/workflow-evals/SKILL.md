---
name: workflow-evals
description: "Use when you need to know whether an agent's workflow is improving or regressing, or before changing prompts, skills, or models at scale — even when no one asks for evals. It measures the workflow rather than trusting it, with an independent voice grading execution traces against a fixed baseline so the agent never scores its own work and nothing unmeasurable is reported as fact; for the spend-and-cost dashboard that complements quality evals, use scheduled-autonomous-agents."
allowed-tools: Read Grep Glob Write Bash
license: Apache-2.0
metadata:
  role: reviewer
  version: 0.1.0
---

## When to Use

I reach for this whenever I need to *know* — not hope — whether an agent's workflow got better or
worse, and especially before I change prompts, skills, or models at any scale. A change that
"feels better" in one demo is not evidence; without a measurement, every prompt tweak is a coin
toss I can't score. The signal that I need this is simple: I'm about to trust the agent's own
account of how it's doing.

The anchor is **measure, don't just trust**, and its sharpest edge is that **the agent that did
the work is never the trustworthy judge of it** — the same separation that makes code review
worth anything (whoever verifies isn't whoever wrote it) applies to evaluating an agent. So I
build a measurement an independent voice can run: golden tasks that fix the baseline, a
regression suite that pins the known failures, behavioral grading of the *traces* (the tool
calls, the handoffs, the planner's decisions — observable action, not stated intent), and an
independent reviewer on a sample.

The discipline that keeps the numbers honest is **metric honesty**: an agent reading static code
cannot measure a runtime property — latency, a web-vitals score — so any such finding is marked
"not measured" and labeled "potential impact," never reported as fact. This skill authors the
eval sets (`Write`) and runs the harness to score traces (`Bash`), which is why it reaches beyond
the read-only reviewer baseline; it never edits the product code it measures. The eval taxonomy,
the trace-scoring rubric, and the independent-judge technique live in `references/eval-design.md`
so this body stays lean. The cost side of the same picture — spend per project/model/session — is
`[[scheduled-autonomous-agents]]`; evals own quality, that owns cost.

## Procedure

1. **Build golden tasks and a regression suite.** Define a set of representative tasks with known
   good outcomes (the golden baseline) plus a suite that captures the edge cases and past
   failures. *Why:* golden tasks turn "seems better" into a fixed contract you can re-run, and the
   regression suite is what proves a fix stayed fixed; without a baseline defined *before* the
   change, the before/after comparison has nothing to stand on.
2. **Score the traces, not just the final answer.** Grade the execution trace — did the planner
   decompose correctly, did the executor stay within its brief, were the handoffs clean — rather
   than only checking the end output. *Why:* the trace is where workflow quality actually lives; a
   right answer reached through a confused, looping path is fragile and will fail the next time the
   inputs shift, and only the trace exposes that.
3. **Judge a sample with an independent reviewer.** Put an independent judge — a separate capable
   model run as an LLM-as-judge against a written rubric, or a human — over a sample of traces,
   never the agent grading itself. *Why:* self-grading reproduces the self-confirmation bias the
   whole skill exists to remove; an independent judge on a sample gives a semantic quality read
   that pure pass/fail counts miss, at a fraction of the cost of judging everything (the rubric and
   technique are in `references/eval-design.md`).
4. **Mark what can't be measured — keep the metrics honest.** For any property a static read
   can't observe (runtime latency, a rendering/web-vitals metric, real-world error rate), label
   the finding "not measured" and frame any inference as "potential impact," not fact. *Why:*
   reporting an unmeasured number as measured is a silent error that erodes trust in every other
   number; honesty about the boundary of what was actually observed is what keeps the eval
   credible.
5. **Feed failing production traces back as new cases.** When a real run fails in production,
   capture that trace and turn it into a new regression case, and run the same evals across local,
   CI, and production. *Why:* production is where distribution shift and real data expose what a
   fixed sample can't; closing the loop from incident to eval is what makes the suite get sharper
   over time instead of going stale against last quarter's failures.

The concrete eval runner, judge model, and dashboard are adaptable examples — the rule is
**golden + regression, trace-level scoring, an independent judge, honest metrics, and a
production feedback loop**.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "The agent says it improved — ship the new prompt." | A self-report reproduces the bias evals exist to remove; "seems better" is not evidence. | Measure against golden tasks and grade a sample with an independent judge (steps 1, 3). |
| "Check the final answers pass — that's enough." | A right answer reached through a looping, confused trace is fragile and breaks when inputs shift; the path is the quality. | Score the execution traces — planner decomposition, brief adherence, handoffs — not just outputs (step 2). |
| "Report the latency win the static review found." | An agent reading code can't measure a runtime property; reporting it as fact is a silent error that poisons trust in the real numbers. | Mark it "not measured" and label it "potential impact" (step 4). |
| "Measure cost — it's the number leadership cares about." | Cost alone is half-blind; a cheaper workflow can be quietly worse and the eval won't show it. | Measure quality via traces and judges; let the cost dashboard be the complementary, separate metric (When to Use, step 2). |
| "Write the evals after we ship the change." | A baseline defined after the fact has nothing to compare against; regression detection becomes guesswork. | Define golden tasks and the regression baseline before the change (step 1). |

## Pitfalls

- **The self-judging agent** — letting the agent that produced the work grade it; the bias the
  eval was meant to catch is baked straight into the score.
- **Cost-only measurement** — tracking spend without quality, so a cheaper-but-worse workflow
  reads as a win.
- **Dishonest metrics** — presenting an unmeasured runtime property (latency, web-vitals) as a
  measured fact; one such number discredits the rest.
- **Output-only scoring** — grading the final answer and ignoring the trace, so fragile reasoning
  paths pass until they don't.
- **The stale, CI-only suite** — never feeding production failures back, so the evals keep testing
  yesterday's problems while today's ship unwatched.

## Verification (exit gate — do not advance until these pass)

- [ ] A golden-task set and a regression suite exist, with the baseline defined before the change being evaluated.
- [ ] Scoring grades the execution traces (tool calls, handoffs, planner outputs), not only the final outputs.
- [ ] A sample is judged by an independent reviewer (separate model against a rubric, or a human) — the agent never grades its own work.
- [ ] Every unmeasurable property is labeled "not measured" / "potential impact"; no static-read inference is reported as a measured fact.
- [ ] The same evals run across local, CI, and production, and failing production traces are captured back as new regression cases.
