# Eval design — reference for `workflow-evals`

The skill body keeps the discipline; this file holds the taxonomy, the trace-scoring rubric
shape, and the independent-judge technique, so a change of tooling is an edit here rather than a
rewrite of the skill. Everything below is tool-agnostic — the runners and models named are
adaptable examples.

## Eval taxonomy

| Eval type | What it measures | When it runs | Output |
|---|---|---|---|
| **Golden tasks** | The happy-path baseline: representative tasks with a known-good outcome. | Local (fast iteration) + CI (gate). | Pass/fail vs. the known outcome. |
| **Regression suite** | Edge cases and past failures, each pinned so a fix stays fixed. | CI (gate the merge). | Pass/fail; a new failure is a regression. |
| **Trace scoring** | Behavioral quality: planner decomposition, brief adherence, handoff cleanliness, loop/retry count. | Local + CI on a sample. | A graded rubric per trace. |
| **Independent judge (sample)** | Semantic quality a pass/fail count misses, scored by a separate voice. | On a sample, periodically. | Rubric score + rationale. |
| **Production metrics** | Real-world cost, latency, error rate under real data and load. | Production (observability). | Live metrics; failing traces feed back. |

## Trace-scoring rubric (shape)

Score the *trace*, not only the final answer. A workable rubric scores each dimension 0–2 with an
explicit definition, so two reviewers (or two runs of a judge) agree:

- **Decomposition** — did the planner break the task into the right independent units? (0 = no
  plan / wrong cut · 1 = partial · 2 = clean, independent units)
- **Brief adherence** — did the executor stay within the delegated brief and its check? (0 =
  drifted · 1 = minor scope creep · 2 = on-brief)
- **Handoff cleanliness** — were summaries condensed and decisions carried forward? (0 = raw dumps
  / lost state · 1 = noisy · 2 = signal-dense)
- **Path economy** — did it reach the result without loops, redundant retries, or thrash? (0 =
  heavy looping · 1 = some waste · 2 = direct)
- **Outcome** — did the result meet the acceptance criteria / spec? (0 = no · 1 = partial · 2 =
  yes)

A high tool-call count is *not* a quality signal — it often marks loops or confusion. Score the
outcome and the path, not the activity.

## Independent judge (LLM-as-judge) technique

"LLM-as-judge" is one technique for the sample-judging step, not the only one — a human reviewer
on a sample is equally valid and sometimes required.

- **Use a separate, capable model** as the judge — never the model that produced the trace
  (self-grading reproduces the bias the eval exists to remove).
- **Score against a written rubric** with objective, reproducible criteria (the shape above), so
  the judgment is auditable rather than a vibe.
- **Judge a sample**, not everything — a representative slice gives the semantic read at a
  fraction of the cost; the deterministic golden/regression suites cover breadth.
- **Calibrate** the judge against a few human-scored traces before trusting it at scale, and spot
  the known failure modes: position bias, verbosity bias (rewarding longer answers), and
  self-preference.

## Metric honesty

Distinguish what was *observed* from what was *inferred*:

- **Directly measurable** (report as fact): tool-call counts, handoff success, tests green, the
  outcome against acceptance criteria.
- **Not measurable from a static read** (mark "not measured", frame as "potential impact"):
  runtime latency, a rendering / web-vitals score, real-world error rate, throughput under load.
- Example phrasing: *"Static review flags a potential N+1 query; runtime latency impact **not
  measured** — needs a load test."* Reporting an unmeasured number as measured is a silent error
  that discredits every other number in the report.

## Closing the loop (production → regression)

1. Capture the failing production trace.
2. Triage: new edge case, or a regression of something previously fixed?
3. If new → add it to the regression suite. If a regression → trace the root cause and add a
   pinned case.
4. Re-run the same suite across local, CI, and production so the loop tightens over time.

## Sources

- LLM-as-a-judge — using a separate model with a rubric to evaluate outputs, and its known biases
  (position, verbosity, self-preference) — https://huggingface.co/learn/cookbook/en/llm_judge ,
  https://www.evidentlyai.com/llm-guide/llm-as-a-judge — retrieved 2026-06-24 — confidence high
- The test pyramid / golden + regression layering (fast deterministic checks form the broad base;
  expensive semantic checks ride on a sample) — https://martinfowler.com/articles/practical-test-pyramid.html — retrieved 2026-06-24 — confidence high
- Production observability and incident-to-test feedback (failing real traces become regression
  cases) — https://sre.google/sre-book/monitoring-distributed-systems/ — retrieved 2026-06-24 — confidence med

### Notes
- The golden/regression/trace/judge/production taxonomy and the metric-honesty rule are this
  methodology's own framing; the citations above are provenance for the *named techniques* it
  reuses (LLM-as-judge, the test pyramid, production observability), not third-party authority for
  the methodology itself. Treat the rubric scores as a calibration aid, not a measured constant.
