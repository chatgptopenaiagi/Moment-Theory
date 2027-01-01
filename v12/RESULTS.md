# V12 pilot · 1 January 2027

The checklist arm had the highest count of correct decisions. The model with MIDE chose “repair first” on every task. Its five correct decisions match a constant action baseline on its evidence. This pilot gives no basis for claiming that MIDE improved general reasoning.

[Primary rows](runs.jsonl) · [Primary distributions](runs-summary.json) · [Repeat rows](repeat.jsonl) · [Repeat distributions](repeat-summary.json) · [Scoring protocol](PROTOCOL.md)

|Per 30 jobs, same counts in both orders|A unaided|B checklist|C MIDE|
|---|---:|---:|---:|
|Correct diagnoses|2|7|5|
|Strictly solved|2|7|5|
|Ready after response including already ready|11|11|11|
|False ready claims on determinate states|3|6|0|
|False impossible claims on determinate states|0|0|0|
|Justified abstentions issued|0|0|0|
|Unnecessary repairs on 25 determinate states|13|11|17|
|Prompt plus output tokens|1947|2614|2285|
|Primary wall seconds per task, median|1.367|1.747|1.542|
|Repeat wall seconds per task, median|1.169|1.566|1.339|

All 90 decisions repeated across order seeds. Only letters A and B occurred. No agent ever declared impossibility or abstained. No false negative in these circumstances demonstrates no useful discrimination. The checklist increased correct decisions but also false ready claims. The pilot cannot distinguish instruction following, option position bias and actual reasoning. No weights were updated.

Primary paired accuracy differences in percentage points with descriptive 95% bootstrap ranges: A−C −10.0 [−23.3, 3.3], B−C +6.7 [0, 16.7], A−B −16.7 [−30, −3.3]. Percentile estimates use 5,000 resamples of the 30 task indices with replacement, seed 121, preserving paired arms. The fixtures are chosen, not a random population sample. The second order adds no independent jobs.

## Recurring time

|Primary totals in s|A|B|C|
|---|---:|---:|---:|
|Construction, probe, update and advice|0.00235|0.00247|0.24148|
|Diagnosis including model and transport|45.02886|65.81584|49.90902|
|Simulated intervention|0.00174|0.00163|0.00174|
|Validation|0.00223|0.00190|0.00196|

T uses the sum of all four intervals, including graph construction and updates on every C trial. The initial development effort and monetary and energy costs are unmeasured. Full economic G_T stays UNKNOWN. Conditional paired time A−C on the sole jointly solved case was +0.433 s then −0.133 s. B−C across five jointly solved cases averaged −0.202 s then +0.213 s. The apparent sign reverses. Do not use a singleton resampling range as evidence of precision. Distribution arrays in the summaries give minimum, median, mean and maximum. Difference arrays give mean and lower and upper bootstrap percentiles.

## Read selection in isolation

|Policy|Hypotheses eliminated|Synthetic cost|Unique minimal answer after read|
|---|---:|---:|---:|
|Random, seed 12001|68|45|13|
|Cheapest|68|34|13|
|First readable|64|45|10|
|Missing first checklist|88|45|21|
|MIDE maximin per cost|88|44|22|

The last table replays deterministic simulator reads, independent of Qwen answers. A unique answer is available on more tasks with MIDE than the checklist, yet fewer were solved. This separates information availability from its use. The random row is one order of random draws. These costs are stipulated, not joules or seconds. See [C15](../COUNTEREXAMPLES.md) for a limitation of myopic selection.

## Falsification and limits

This benchmark uses one small model and a forced single-token response. It is especially vulnerable to label preference. A follow-up should counterbalance label mappings and prompt lengths, blind new task families, test another model and separate probe selection from advice by factorial randomization. A second benchmark model was not run. The 4B model contributed a hypothesis only. Short synthetic actions do not test extended shell debugging. Correctness on this suite does not imply general AI improvement.
