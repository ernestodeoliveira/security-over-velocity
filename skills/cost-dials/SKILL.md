---
name: cost-dials
description: "Use when a long session or a fleet of agents makes cost balloon, or when spend has simply become a problem — without cheapening the part that verifies. It controls spend with three dials: the capable/cheap model split, a context budget that keeps the working window lean so each turn carries fewer resident tokens, and token compression that cuts filler and verbose schemas — never trading review quality for a smaller bill; for the model split it reuses, use orchestrator-executor, and for the session cadence behind the context budget, use clean-session-cadence."
allowed-tools: Read Bash
license: Apache-2.0
metadata:
  role: operator
  version: 0.1.0
---

## When to Use

I reach for this when cost stops being background noise and becomes a number I have to manage —
a session that ran long and expensive, a fleet of agents whose combined bill is climbing, or the
plain observation that "spend became a problem." The trap I'm avoiding is the panic move: making
everything cheaper, including the review, and quietly trading away quality for a smaller invoice.

The anchor is **cost is a knob, not a verdict** — there are specific dials to turn, and turning
them well lowers spend while quality holds. There are three. **Model split:** the most capable
model plans and reviews, the cheaper one implements — this skill *reuses* that split but does not
redefine it; the canonical home is `[[orchestrator-executor]]`. **Context budget:** keep the
working window lean and re-base onto a fresh session off a compact plan when one gets heavy, so
each turn carries fewer resident tokens; the cadence behind it is `[[clean-session-cadence]]`.
**Token compression:** cut filler and trim verbose tool schemas so each turn carries less.

The one dial I never turn down is the verifier. The model split only pays off when a good plan
meets a verifiable check; cheapen the reviewer and the whole saving inverts into rework. Cost is
a control surface layered on top of disciplined planning — it amplifies a good plan into a cheap
one and a bad plan into cheap garbage, so it's never a substitute for the plan.

## Procedure

1. **Run planning and review on the capable tier, implementation on the cheap one.** Apply the
   model split — the strong model thinks and verifies, the cheaper model types — drawing the
   split itself from its canonical home rather than re-deriving it here. *Why:* most
   implementation against a clear, checked brief doesn't need a frontier tier, so this is the
   largest cost lever; but the saving comes from the plan being good, not from the tier being
   cheap, which is why the split lives in `[[orchestrator-executor]]` and this skill only tunes
   how hard to lean on it.
2. **Cap the context budget — re-base onto a lean session off the persisted plan.** Keep the
   working window lean and, once a session has accumulated a large resident context, start a fresh
   one re-based on the compact plan rather than pushing the bloated one further. A useful
   **calibration heuristic, not a measured threshold**, is to keep context around 40–60% and reset
   early. *Why:* every resident token is billed on every turn, so a session that keeps growing
   costs more and more per turn; re-basing onto a lean plan pays a one-time cost to re-establish
   the smaller context and then makes every following turn cheaper. Where a provider caches a
   stable prefix (an adaptable example), a steady window also lets that cache be reused cheaply —
   so the gain is both fewer resident tokens and less cache churn.
3. **Trim the tokens each turn carries.** Cut filler and noise, and prune verbose tool schemas
   down to what the task actually uses. Treat the reduction as a qualitative win (a meaningful
   fraction off a long, verbose session), not a fixed percentage to claim. *Why:* every resident
   token is paid for on every turn, so trimming the always-present material compounds across a
   long session; the gain depends entirely on how bloated the baseline was, so it's a direction
   to push, not a number to promise.
4. **Keep the verifier on the capable tier — never cheapen the review.** Hold the review on the
   strong model even while the implementer runs cheap. *Why:* the verifier is the safety net the
   whole split rests on; a cheap reviewer rubber-stamps cheap work, the independent-review benefit
   evaporates, and the cost "saving" returns as rework — this is the one dial that breaks the math
   if you turn it down.
5. **Watch spend per project, model, and session.** Make cost observable at that granularity so a
   leak is visible before it bleeds — and pair it with quality signals, since cost alone is a
   half-blind metric. *Why:* you can't tune a dial you can't see; per-project/model/session
   visibility is what turns "the bill is high" into "this session on this model is the leak," and
   watching only cost (not quality) optimizes for a cheaper workflow that may be quietly worse.

The concrete caching mechanism, the compression hooks, and the cost dashboard are adaptable
examples — the rule is the **three dials plus the protected verifier**.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "Spend is high — make everything cheaper, review included." | Cheapening the verifier removes the safety net; cheap review rubber-stamps cheap work and the saving returns as rework. | Cheapen the implementer, never the verifier; keep review on the capable tier (the protected dial). |
| "Just let the long session keep running — re-priming a fresh one costs more." | A session that keeps growing is billed for an ever-larger resident context on every turn; the re-prime is a one-time cost the leaner turns repay. | Re-base onto a lean session off the persisted plan once the window gets heavy (step 2). |
| "Cost is the metric — drive it down and we're winning." | Cost alone is half-blind; a cheaper workflow can be quietly worse, and you won't see it. | Watch spend *and* quality together, per project/model/session (step 4). |
| "Compress hard — strip the context down to the bone." | Over-compression can drop the plan and decisions the verifier needs, turning a fake saving into repeated work. | Trim filler and verbose schemas, but preserve the plan/decisions (step 3, trim). |
| "Re-define the model split right here so it's all in one place." | Duplicating the split invites it to drift from its canonical statement and contradict it later. | Reuse the split from `[[orchestrator-executor]]`; this skill only tunes how hard to lean on it (step 1). |

## Pitfalls

- **Cheapening the verifier** — the one dial that breaks the split's math; a cheap reviewer
  reintroduces exactly the self-confirmation bias the split removed.
- **Letting the session sprawl** — paying for an ever-larger resident context on every turn
  instead of re-basing onto a lean session off the persisted plan.
- **Cost-only optimization** — measuring spend without quality, so a cheaper-but-worse workflow
  looks like a win.
- **Over-compression** — trimming so aggressively that the plan or decisions the verifier relies
  on are lost, and the saving is paid back as rework.
- **Duplicating the split** — re-defining the model split here instead of reusing its canonical
  home, so the two definitions drift apart.

## Verification (exit gate — do not advance until these pass)

- [ ] The model split keeps planning and review on the capable tier and implementation on the cheaper one, reused from `[[orchestrator-executor]]` rather than redefined.
- [ ] The verifier stayed on the capable model — the review was not cheapened.
- [ ] Context was kept lean and a bloated session was re-based onto a fresh one off the persisted plan (the ~40–60% figure used as a calibration heuristic, not a measured threshold).
- [ ] Token compression trimmed filler and verbose schemas without dropping the plan or decisions.
- [ ] Spend is observable per project/model/session and is read alongside quality signals, not on its own.
