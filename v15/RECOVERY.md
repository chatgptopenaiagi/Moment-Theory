# Mission 004 • economic accessibility • recovery ledger

Mihai-Bogdan Simion — Founder and Concept Originator. Design assistance, implementation, proofs, experiments and recovery by Codex. The question is when a particular observer can reach a specified net worth under stated conditions. Separate feasibility, observer access, evidence, execution and first passage. No promise of success, real transactions or personal financial inputs.

On 2027-01-02 the original mission and final progress messages were recovered from local session records. Immediately before conservation, the lab, two-page note and browser checks existed. Portal integration and release audit were pending. The conservation turn committed integration at 249a793 and began the audit. On resumption the clean local history contained 15 commits missing from public main at a94543e. The recovery branch preserves those commits and the original tags. No rewriting of V14, MICRO or archived V15 trials. Use the branch or release tag for these files. The Pages lab path returned HTTP 404 during recovery.

|Stage and checkpoint|Architecture, evidence and limits|
|---|---|
|V14 and MICRO • f3fab1e, 0a1dbdf|[Matched-use audit](../gate14/README.md), [12 matched cases and NO-GO](../micro/README.md). No adoption decision reversed.|
|V15.1 • 7cfcb3a, 6c3cb75|[State and clocks](PROTOCOL.md), [six Lean statements](Economic.lean). Integer model, no proof of floating point or market behavior.|
|V15.2 • 047d444|[Local ledger and Monte Carlo](METHOD.md), seven independent threshold comparisons, five scenarios, 1000 synthetic paths.|
|V15.3 • 6290eea|[Graph and Pareto](paths.json) for ten observer types, two actions at most, earliest permitted starts, 40 draws per plan.|
|V15.4 • 02c928a|[16 synthetic offers](../docs/lab/routes.js), [independent expiry diagnostics](../docs/lab/evidence.js). The interactive browser uses a single-offer gate. Python calls V14 policies.|
|V15.5 • d899525, 916b733|[Machine records](machine.jsonl) checked from archive. No rerun of local inference. Human A/B missing.|
|V15.6 • 029761a, b070732|[Frozen contrasts](TRIALS.md), [raw jobs](jobs.jsonl), [statistical analysis](summary.json). The original tuple/list replay failure is recorded in METHOD.md.|
|V15.7 • 249a793|[Lab](../docs/lab/index.html), [academic note](brief.pdf), [prior art matrix](PRIOR.md), [findings and limits](README.md), [Romanian](ro.md), [German](de.md).|
|Follow-up • 73ee885, 8750699|[Exact comparison and four further Lean checks](frontier/README.md). Equal performance with conventional DP. Separate from preregistered H15.4.|
|Release • v15.7-recovery|Integrated comparison, browser replay, recovery ledger and checksums.|

## Resume safely
Check the working tree and compare remote references before work. Keep new measurements separate. If the branch advances use the immutable tag for exact reproduction. Open docs/lab/index.html from a downloaded copy, with siblings in place. The lab works offline. No compatible live Pages deployment has been verified.

Run the [V15 commands](README.md) and [finite replay](frontier/README.md) from the root, plus the following checks. Python 3.14.10, Node 26.15.1, Lean 4.14.0, Firefox 162.0.2, geckodriver 0.37.1 on Arch ARM. Browser replay needs the two executables on PATH and temporary loopback ports. Its JSON rows give language, width, dark theme, first hit, route table row count including header, stale detection, input error, two coverage vectors, clearing on edit and first hit after recalculation. The first run passed the assertions but showed a reader thread exception on shutdown. The updated runner waits for the reader before closing its stream.

~~~bash
set -eo pipefail
git status --short --branch
git ls-remote --refs origin refs/heads/research/v15-recovery refs/tags/v15.7-recovery
sha256sum -c v15/recovery.sha256
sha256sum --quiet -c v13/recovered.sha256
python3 -IS v13/validate.py
python3 -m v14.analyze | diff -q v14/summary.json -
python3 -m gate14.check | diff -q gate14/results.csv -
python3 -IS v15/frontier/export.py | diff -q docs/lab/counts.js -
python3 -IS v15/browser.py | diff -q v15/browser.jsonl -
~~~

## Open research
H15.5 needs consenting participants, paired tasks, acceptance tests and maintenance observations. No human or commercial outcome can be recovered from machine checks. Future work should test different route structures, asymmetric priors, correlated noisy reports and replicated costs on independent devices. Validate any economic calibration with separately authorized data. No claim of mathematical priority, integration with another laboratory or readiness for investment use.
