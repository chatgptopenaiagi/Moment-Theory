# Economic Accessibility Engine · V15.0
Mihai-Bogdan Simion — Founder and Concept Originator. Mission 004 experimental implementation and analysis by Codex.

[Interactive lab](../docs/lab/index.html) · [Română](ro.md) · [Deutsch](de.md) · [Academic note](brief.pdf) · [Definitions](PROTOCOL.md) · [Accounting and simulation](METHOD.md) · [Preregistration](TRIALS.md) · [Literature](PRIOR.md)

**The expiry journal matched full MIDE at lower median latency.** This experiment advances a test harness. The earlier [MICRO no-go](../micro/README.md) and [V14 audit](../gate14/README.md) remain unchanged. Originality, market demand and human productivity gains are unknown.

## Economic interpretation
Net worth is liquid plus other assets less liabilities. With C0=10000 EUR, monthly end deposits 1500, annual effective rate 5% and zero friction, capital first exceeds one million at month 317. The prior month holds 998545.23 and month 317 holds 1004113.43 (485500 own capital, 518613.43 gross accumulation). At zero return the threshold takes 660 months. Income is net. Gross earnings, turnover, profit and enterprise value are not interchangeable. An opportunity can exist, become usable, be confirmed, be exercised and reach the target on separate dates. A plan's failure in a bounded search is not universal impossibility.

## V15.6 findings
Matched observations yield 360/360 for all eleven arms, including two negative controls. The table below separates optional acquisition and matched median per-job elapsed time in microseconds. [Raw decisions](jobs.jsonl) · [Summary with false signs, reads, query and verification times](summary.json).

|Method|Correct /360 optional|Reads|Matched µs|
|---|---:|---:|---:|
|Cash recurrence|360|360|73.9|
|Conditional Monte Carlo|360|360|984.1|
|Exhaustive scenarios|360|360|64.6|
|Graph traversal|360|360|62.8|
|Backward DP|360|360|55.3|
|Pareto|360|360|81.2|
|Expiry journal B|360|85|167.5|
|Full H|360|85|247.1|
|Lite I|360|85|186.9|
|No expiry A|327|4|166.5|
|Static first index|288|360|64.9|

* H15.1 and H15.2 supported as existential fixtures only. At 300 months the stable baseline misses and successful education hits in month 290. Its [1,13) enrollment window excludes the time-limited observer. No claim about future wages.
* H15.3 supported on constructed jobs. Expiry avoided eight repeated false positives following closure, 0.267 per job [0.133,0.433]. The intervention changes read usage. A made 18 false positives and 15 false negatives. The carry metric is a proxy, not a causal trace of a particular expired fact.
* H15.4 rejected by the registered rule. Paired H minus B matched difference 0 [0,0], H slower. Only one bit was hidden. Even simple current observation sufficed.
* H15.5 inconclusive. [Eight local cases](machine.jsonl) and [timings](machine.json). C exact 8/8, D Qwen3 4/8, E checked hybrid 8/8. D took about 129.60 seconds for 421 tokens including prompt processing. Validation added 0.266 ms. C took 0.125 ms total. No human trial, maintenance, actual sales or market data. Verification alone already solved the task.
* H15.6 supported only against static index zero, +2.4 correct/job [2.0,2.833]. Static abstained 72 times. B also adapted and tied H. This advantage cannot be attributed specifically to MIDE. Descriptive paired intervals from 30 jobs, no population inference.

[Profile and uncertainty results](paths.json). For H=360, simulated hitting months are 317 base, 271 favorable and 348 moderate. Adverse and crisis miss. In the synthetic base distribution 615/1000 hit, Wilson 95% interval 58.45–64.47%, zero observed shortfalls. Conditional final percentiles P10/50/90 are 518108 / 1001190 / 2050997 EUR. These are not personal forecasts. No estimate of model error. Paths use artificial terms, fixed unpriced human hours and limited action depth. No credible demand or opportunity is verified. No investments were placed.

## Reproduce from repository root
Local protocol commits 7cfcb3a and d899525 preceded scored runs. No external registration. Python 3.14.10 standard library, Node 26.15.1, Lean 4.14.0. V14 reuses Python code, not archived responses. No model required for checking the archive.

~~~bash
set -eo pipefail
sha256sum -c v15/protocol.sha256
sha256sum -c v15/trials.sha256
sha256sum -c v15/results.sha256
python3 -m unittest v15.test_bench v15.test_machine
python3 -m v15.verify
python3 -m v15.analysis | diff -u v15/summary.json -
node v15/test.cjs
node v15/paths.cjs | diff -q v15/paths.json -
lean v15/Economic.lean | diff -u v15/lean.txt -
python3 portal/check.py
~~~

For a fresh CPU trial use python3 -m v15.bench redirected to a new file. Pass its parsed records to v15.analysis.summarize. Times vary. For fresh model calls use the [V14 temporary server and digest](../v14/README.md) with python3 -m v15.productivity SOCKET NEW_FILE instead of the V14 runner. Never replace archived measurements. Build the PDF with ReportLab 5.2.0 via python3 v15/brief.py. Open docs/lab/index.html locally with its sibling files or use Pages. The UI does not store or send profile inputs. Six [Lean statements](Economic.lean) concern integer ledger identities, a constrained step, expiry, an illiquid counterexample, action-set inclusion and two-cost dominance. [Dependencies](lean.txt) do not prove floating-point code, market models or physical validity.

## Next research
Use held-out multi-bit tasks with genuinely stochastic completions, competing equal-information adaptive baselines, calibrated correlated shocks and replicated devices. Seek consent before any human time trial. Price implementation and maintenance before reconsidering adoption. No autonomous transactions or integration with other projects.

## Recovery and incomplete information
[Stage ledger and browser replay](RECOVERY.md) · [Finite experiment](frontier/README.md). With permission known true, adapting the second observation doubles the maximum certified outcomes from four to eight of sixteen. A conventional decision tree matches full MIDE across all nine slices. The original timing comparison stands.
