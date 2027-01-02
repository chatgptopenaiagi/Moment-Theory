# What does the second observation buy?
Mihai-Bogdan Simion — Founder and Concept Originator. Follow-up design, code, proofs and analysis by Codex. [Plan](PLAN.md) frozen at 73ee885 before scoring. [Cases](cases.jsonl) · [Paired counts](counts.json) · [Lean](Adapt.lean).

**A conditional second query can resolve more cases. A conventional decision tree matches full MIDE.** This is a finite coverage comparison. It leaves the original H15.4 rejection, H15.5 uncertainty and MICRO NO-GO intact.

Each cell gives certified decisions / total reads. The denominator for decisions is N. Each remaining outcome is an abstention. There were zero wrong signs. B, I and H use the V14 selectors and projections directly on clean current reports, without the temporal journal overhead. Fixed optimizes its list after disclosure. DP optimizes a conditional tree. Neither uses the true hidden values to select the first query.

|Hidden|Cap|N|B|I|H|Fixed|DP|
|---:|---:|---:|---:|---:|---:|---:|---:|
|1|1|160|160/38|160/38|160/38|160/38|160/38|
|2|1|320|228/152|276/152|276/152|276/152|276/152|
|2|2|320|320/244|320/196|320/196|320/196|320/196|
|3|1|320|152/224|208/224|216/224|216/224|216/224|
|3|2|320|212/392|292/336|292/328|292/328|292/328|
|4|1|160|32/144|80/144|80/144|80/144|80/144|
|4|2|160|68/272|112/224|120/224|116/224|120/224|
|5|1|32|0/32|16/32|16/32|16/32|16/32|
|5|2|32|0/64|16/48|16/48|16/48|16/48|

H and DP resolve the same 1496 of 1824 rows with 1386 reads each. H loses ten individual cases to B and two to Lite despite higher aggregate coverage. With five unknowns, doubling the cap helps none of the five selectors. On identical transcripts, B, I and H always agree. With one hidden bit a read fixes the last input, explaining the earlier ceiling without implying that one read is always needed.

## Why four extra cases?
Given permission, the remaining gate is (a AND b) OR (c AND d). A fixed pair from one route certifies success if both are true. A cross-route pair certifies failure if both are false. Each decides four worlds out of sixteen. Read a first. If true, read b and certify success when true. Otherwise read c and certify failure when false. The two disjoint certificates cover eight worlds. Lean checks the witness and upper bounds over all fixed pairs and all 64 deterministic two-read trees, including repeats. This is the only public disclosure where DP improves coverage over fixed in the study. Lean does not verify the Python implementation.

For a public state with n compatible worlds, unresolved cost is zero if decided and n if stuck. Otherwise DP minimizes the sum of child costs, breaking ties by total reads (n plus child reads) then index. Equal weights, no noisy reports, one gate formula and at most two queries limit transfer. No inference about general planning, CPU costs, commercial value or a real person's chances.

## Replay from the repository root
Use Python 3.14 and Lean 4.14. The verifier independently enumerates compatible assignments, checks query consistency and scores every depth-two tree. A first Lean draft used unavailable List do notation and failed elaboration. Explicit flatMap and map fixed enumeration before the successful checks. No scored cases changed.

~~~bash
set -eo pipefail
sha256sum -c v15/frontier/manifest.sha256
python3 -m v15.frontier.study | diff -q v15/frontier/cases.jsonl -
python3 -IS v15/frontier/check.py | diff -u v15/frontier/counts.json -
lean v15/frontier/Adapt.lean | diff -u v15/frontier/lean.txt -
~~~
