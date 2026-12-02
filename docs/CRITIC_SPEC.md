# Critic specification: condition 4, its control 4b, and the positive control

Version 1, 2026-11-22, written before the code (review G5, section 6.5).
`src/pipeline/`, `src/baselines/self_consistency.py` and
`scripts/run_positive_control.py` implement it; a difference is a bug in the
code. Arbitrary choices are listed in section 8.

## 1. First pass

Condition 4 starts with condition 3, unchanged: the same retrieval (BM25,
query = question + student answer, k = 4, the row's own instructor-answer chunk
withheld), the same template (`taxonomy_fewshot_v1`), the same taxonomy text
and few-shot examples, temperature 0, the same seed, the same repair
round-trip, through the same functions. Its messages are byte-identical to
condition 3's, so the two share cache entries. The validated record it yields
is the **draft**. If the first pass fails validation the row goes to
`errors.jsonl` as in condition 3 and the Critic is not called.

## 2. The Critic

A separate call to the same base model, temperature 0, template `critic_v1`.

**Sees:** the question, the instructor's reference answer, the student answer,
every chunk shown so far (formatted as in the diagnosis prompt), the draft
record (label, evidence, confidence), and the catalogue entry or special-label
definition of the draft label, so that the label id can be read.
**Does not see:** the rest of the taxonomy, the few-shot examples, the
diagnoser's reasoning, its own earlier verdicts, or any grade.

**Returns** one JSON object: `{"sufficient": bool, "missing": string,
"query": string}`. `missing` names the specific information needed; `query` is
a search query for it. When `sufficient` is false both must be non-empty.
Invalid output gets the same repair round-trip as a diagnosis.

The Critic never changes the label. It can only cause more material to be
shown to the diagnoser.

## 3. What "insufficient" means

The shown material (reference answer plus chunks) is **insufficient** only if

1. it does not let a grader decide between the draft label and one specific
   alternative, which the Critic must name together with the fact that would
   decide; or
2. the draft, or a claim it cites, rests on course-specific information (a
   convention, a definition, which answers the course accepts as equivalent,
   which case a formula belongs to) that is not in the shown material.

It is **not** insufficient when

- the student answer itself is vague, short, garbled or blank. That is the
  `insufficient_evidence` label; no course material changes what the student
  wrote, so it must not trigger retrieval;
- the Critic would merely have chosen another label from the same material;
- the missing item is general computer-science knowledge, or is already shown;
- more material would be welcome but could not change the label.

## 4. The loop

A **refinement round** is: Critic verdict "insufficient", re-query,
re-diagnosis. At most `max_rounds` = 2 per row.

- **Re-query.** The Critic's `query` string, alone, goes to the same retriever
  with the same k. Excluded: every chunk id already shown for the row, the
  row's own instructor-answer chunk, and chunks excluded for the whole run.
  Fewer than k new chunks is accepted.
- **Re-diagnosis.** Condition 3's template and code again, at temperature 0,
  with the retrieved block holding all accumulated chunks in the order shown
  (first pass, then round 1, then round 2). Nothing else is added: not the old
  draft, not the Critic's verdict. The new record replaces the draft entirely.

**Stop rules.** The loop ends at the first of these; the draft at that moment
is the row's output.

| `stop_reason` | When |
|---|---|
| `round_limit` | `max_rounds` refinement rounds are done. The Critic is not called on the last draft (with `max_rounds` 0 it is never called and condition 4 equals condition 3). |
| `sufficient` | The Critic returns `sufficient: true`. |
| `no_new_chunks` | The re-query returns no chunk that was not already shown. No re-diagnosis is made; its prompt would be unchanged. |
| `critic_error` | The Critic's output is still invalid after repair. Treated as a stop, not as "insufficient". |
| `rediagnosis_error` | A re-diagnosis is still invalid after repair. The previous valid draft is kept. |

Most calls per row: 1 + `max_rounds` diagnoses and `max_rounds` Critic calls
(5 at the default), each plus at most one repair.

## 5. What is logged

Each prediction is the usual validated record plus `trace`: `max_rounds`, `k`,
`stop_reason`, `n_refinements` (re-diagnoses that gave a valid draft),
`n_calls`, `tokens`, `first_pass_label`, and one entry per round (round 0 is
the first pass) with the query and its source (row or Critic), the new chunk
ids with scores, the cumulative chunk ids shown, the draft label and
confidence, the Critic's verdict on that draft (null if it was not called), and
the round's tokens and calls. A re-query that returns nothing is logged as a
round with no new chunks and no diagnosis. `trace.calls` lists every model call
(round, role, attempt, prompt and completion tokens, cache hit).

## 6. Tokens

A row's tokens are prompt plus completion tokens, as reported by the server,
summed over **every** model call made for it: first pass, Critic calls,
re-diagnoses, and every repair round-trip of any of them. Completion tokens
include hidden reasoning. A call served from the disk cache counts at its
recorded usage, so a re-run reports what a cold run costs. Retrieval costs no
model tokens. Rows in `errors.jsonl` count. The manifest gives total tokens and
number of calls for every row.

## 7. Condition 4b and the positive control

**4b (compute-matched self-consistency).** Condition 3's exact prompt, sampled
N times at temperature 0.7 with seeds `seed`, `seed + 1`, ...; each sample is
validated and repaired as in condition 3. An invalid sample is dropped from the
vote; its tokens count. The label is the plurality vote; a tie goes to the
label with the higher mean confidence, then to the label whose first sample
came earliest. Evidence and confidence are those of the highest-confidence
sample that voted for the winner (the earliest on a tie).

N comes from a named condition 4 run: **N = max(3, ceil(T4 / T3))**. T4 is that
run's mean total tokens per row; T3 is the mean tokens of one condition 3 call
on the same rows (the first attempt of that run's first pass). The 4b manifest
records N, T4, T3, the planned budget ratio N·T3 / T4 and the measured one (4b's
mean tokens per row / T4). Because of the rounding up, and above all the floor
of 3, **4b can receive more tokens than condition 4**: when the Critic rarely
triggers, T4 / T3 is below 2 and the floor applies. That favours the baseline.
It is the safe direction for the claim, and it must be stated next to any 4
versus 4b comparison.

**Positive control.** `configs/controls/critic_positive_control_v1.yaml` holds
authored cases, none from the eval sheet or Mohler: per in-scope question, at
least one *dependent* answer whose judgement turns on a course-specific fact
held in named chunks, paired with a *non-dependent* answer on the same
question. A dependent case is run twice (first pass, then one Critic call):
with its supporting chunks withheld from the first retrieval only, and with
them forced into the first-pass k. A non-dependent case is run once with
ordinary retrieval. "Triggered" means `sufficient: false`. Reported: the
trigger rate in each of the three arms and, for triggered withheld arms,
whether the re-query's k chunks contain a withheld chunk. This tests the
Critic's judgement on constructed cases. It says nothing about the claim.

## 8. Arbitrary choices that could be varied

- `max_rounds` = 2; re-query k = first-pass k (4); chunks accumulate and are
  never dropped or re-ranked; the re-query is the Critic's string alone.
- The Critic sees one catalogue entry, not the taxonomy; keeps no memory across
  rounds; is not called after the last round; cannot relabel; and a broken
  Critic output stops the loop instead of counting as "insufficient".
- The re-diagnosis sees neither the old draft nor the Critic's `missing`.
- Critic temperature 0 and the diagnoser's output-token limit.
- 4b: temperature 0.7, consecutive seeds, the floor of 3, rounding N up, the
  tie-break order, and taking T3 from the condition 4 run's own first pass.
- Positive control: 16 cases; forcing replaces the lowest-ranked chunks; one
  Critic call per arm.

## 9. Critic template version 2 (2026-12-01)

Sections 1 to 8 are unchanged. This section was written before `critic_v2`
produced any output.

**Why.** With `critic_v1` the positive control never triggered: 0 of 21 judged
arms in run `pc_gpt-oss-20b_20261122-025526`. In two dependent cases,
withholding the supporting chunk changed the draft label and the Critic still
returned `sufficient: true`. Three features of the v1 prompt push that way. It
names "sufficient" as the default ("in every other situation the material IS
sufficient"). Four of its five instructions say when not to ask. And
`sufficient` is the first field of the reply, so the verdict is given before
anything about the draft has been written down. Output length was not the
cause: 2 of the 21 Critic calls reached the output-token limit.

**What changed.** The definition of "insufficient" in section 3 is the same.
`critic_v2` changes how the Critic is asked to apply it.

1. Four steps in place of one judgement: name the fact about the course that
   the draft depends on and the label that would be right otherwise; check
   whether course material is needed at all (the three exemptions of section
   3: the answer matches the reference answer, the answer is too vague, or
   general knowledge settles it); look for a sentence in the shown material
   that states the fact; give the verdict that follows. The material is
   sufficient only if such a sentence can be copied.
2. Four fields come before the verdict in the reply: `deciding_question`,
   `alternative_label`, `stated_in`, `quote`. They are logged under
   `analysis` and have no effect: the loop still reads `sufficient` and
   `query` only, and no code checks the quote.
3. Nothing else changes: the same inputs, model, temperature, output-token
   limit, loop, re-query and stop rules. `critic_v1` stays the default
   template; runs that use v2 pass `--critic-prompt critic_v2` and record its
   SHA-256.

**How it was developed.** Only on the authored control cases, with this split,
fixed before any v2 output existed: the first four pairs of
`critic_positive_control_v1.yaml` (pc01 to pc04, `--limit-pairs 4`) are the
development set, and the last four (pc05 to pc08) are held out. The two sets
share no exam question. The prompt holds no example and no text from a
control case or an eval row. No eval row is run with v2 until v2 is frozen. At
most three drafts of v2 may be tried on the development pairs; every draft and
its result is listed below.

**Which draft is frozen (added after draft 2 was run, before draft 3 was run).**
The draft with the largest value of withheld triggers minus present triggers
minus natural triggers on the development pairs becomes `critic_v2`. On a tie
the later draft is taken. The other drafts are kept beside it as `critic_v2_dev<n>.txt`.

**Pass rule, set before the runs.** v2 passes the control if, on the held-out
pairs, it triggers on at least 2 of the 4 withheld arms and on more withheld
arms than present arms and than natural arms. All 24 arms are reported either
way.

**One revision.** v2 is the only revision of the prompt. If it fails the
control, that is reported, and the trigger is not changed again without a
recorded decision.

### Development record (2026-12-01)

Three drafts were tried on the development pairs pc01 to pc04, 12 arms each.
"Score" is withheld minus present minus natural triggers.

| Draft | File now | SHA-256 (first 12) | Run | Withheld | Present | Natural | Score |
|---|---|---|---|---|---|---|---|
| 1 | `critic_v2_dev1.txt` | `4e3234e93565` | `pc_gpt-oss-20b_v2dev1_20261201-180656` | 0 of 4 | 0 of 4 | 0 of 4 | +0 |
| 2 | `critic_v2.txt` | `007eb1db2274` | `pc_gpt-oss-20b_v2dev2_20261201-181230` | 1 of 4 | 0 of 4 | 0 of 4 | +1 |
| 3 | `critic_v2_dev3.txt` | `a1bff0ed096d` | `pc_gpt-oss-20b_v2dev3_20261201-181801` | 1 of 4 | 2 of 4 | 0 of 4 | -1 |

- Draft 1 is the four-step prompt described above. The Critic named a
  sensible deciding question in most arms but then accepted a quote that did
  not answer it.
- Draft 2 adds the field `quote_answers` ("yes", "no" or "does not say": what
  the copied sentence alone answers), asks for a deciding question that names
  the student's specific deviation, and adds a fourth exemption: how complete
  an answer must be is a grading rule that no excerpt can settle. Its one
  trigger came from a deciding question that confused the exam question with
  another question quoted in an excerpt.
- Draft 3 adds that the copied sentence must mention the student's own number,
  condition, term or claim, and a reminder about which question is being
  graded. It triggered on pc03d withheld for the intended reason and
  recovered the withheld chunk, but it also triggered in two present arms.

**Frozen.** By the rule above, draft 2 is `critic_v2`. Its text was not
changed after the development runs.

Two development cases turned out weaker than intended. In pc02d the fact is
also stated in `rec.iteration-differences`, which is not among the withheld
chunks. In pc04d the reference answer in the prompt already says "1 (or 2)".
In both, a verdict of "sufficient" in the withheld arm is defensible.

### Control result (2026-12-01)

Both templates were run on all 24 arms with the same first-pass drafts
(taxonomy 0.2, the same cache entries). No arm failed in either run.

| Critic | Run | Withheld | Present | Natural |
|---|---|---|---|---|
| `critic_v1`, all 8 pairs | `pc_gpt-oss-20b_20261201-175648` | 0 of 8 | 0 of 8 | 0 of 8 |
| `critic_v2`, all 8 pairs | `pc_gpt-oss-20b_20261201-182357` | 2 of 8 | 0 of 8 | 1 of 8 |
| `critic_v2`, development pairs | `pc_gpt-oss-20b_20261201-182357` | 1 of 4 | 0 of 4 | 0 of 4 |
| `critic_v2`, held-out pairs | `pc_gpt-oss-20b_20261201-182357` | 1 of 4 | 0 of 4 | 1 of 4 |

**`critic_v2` does not pass the rule set above.** On the held-out pairs it
triggered on 1 of 4 withheld arms, where the rule asks for at least 2, and on
as many natural arms as withheld ones.

What it does show, over all 8 pairs: v2 triggers where v1 never did, it
triggered in no present arm, and in both withheld arms that triggered the
re-query brought back a withheld chunk (2 of 2).

- pc08d, held out, is the intended behaviour: with the chunk withheld the
  Critic asked whether the course counts splitting a program into functions
  and classes as divide and conquer, and its query retrieved
  `rec.divide-and-conquer`; with the chunk present it quoted the sentence
  that settles the question and did not trigger.
- pc08i, held out, is a false trigger on a vague answer: the Critic asked
  whether the course requires the three steps to be named, which is the
  completeness question the prompt tells it not to look up.
- In pc05d the draft was `BOsearchLinearScan` in both arms, so the supporting
  chunk did not change the diagnosis even when shown, and the Critic judged
  the material sufficient both times.
- In the six withheld arms that did not trigger, the Critic copied a sentence
  from another chunk or from the reference answer and judged that it settled
  the question. For pc04d and pc07d the reference answer or a remaining chunk
  does speak to the fact, so the withholding removed less than the control
  intended. For pc01d, pc03d, pc05d and pc06d the copied sentence gives the
  expected answer and does not address the student's version, which is the
  error draft 3 was written to remove.

Condition 4 is run with `critic_v2` as frozen. The control's verdict stands
next to any condition 4 result: the Critic engages, but it does not separate
withheld from non-dependent cases well enough to pass.
