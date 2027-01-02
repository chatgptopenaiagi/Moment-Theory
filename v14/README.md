# V14.0 · Adversarial Scientific Validation
Mihai-Bogdan Simion — Founder and Concept Originator

[English](../README.md) · [Română](../README.ro.md) · [Deutsch](../README.de.md) · [PDF](brief.pdf) · [Results and negative findings](RESULTS.md)

[Recovery](RECOVERY.md) → [protocol](PROTOCOL.md) → [method](METHOD.md) → [mathematics](MATH.md) → [precedents](PRIOR.md) → [licensing options](LICENSING.md)

## Reproduce / Reproducere / Reproduktion

Run from the repository root. Preserve the archived outputs. The commands below check records offline without model calls. Use Python 3.11+ standard library, Bash, GNU coreutils and Lean 4.14.0. See the [earlier tests](../REPRODUCIBILITY.md) for Mathlib. The public Git protocol hash proves byte identity and local commit order. There is no external timestamped registration. No amendments.

Din rădăcina depozitului, păstrați fișierele arhivate. Comenzile verifică datele fără apeluri neuronale. Folosiți Python 3.11+, Bash, GNU coreutils și Lean 4.14.0. Preînregistrarea este locală în Git, fără marcaj temporal extern.

Im Projektverzeichnis ausführen und Archivdateien erhalten. Die Befehle prüfen Daten ohne Modellaufrufe. Python 3.11+, Bash, GNU coreutils und Lean 4.14.0 verwenden. Lokale Git-Präregistrierung ohne externe Zeitbestätigung.

~~~bash
set -eo pipefail
git show 907b103:v14/PROTOCOL.md | cmp v14/PROTOCOL.md -
sha256sum -c v14/protocol.sha256
sha256sum -c v14/results.sha256
python3 -m unittest v14.test_lab
python3 -m v14.analyze | diff -u v14/summary.json -
lean v14/Windows.lean | diff -u v14/lean.txt -
python3 portal/check.py
~~~

The analyzer checks 2,970 ordered tuples and replays the accepted decisions without reusing recorded answers. It independently recomputes scores, truth and budget accounting. Timings, the assumption of no leakage and physical applicability cannot be certified by replay. Analysis uses Python assertions. Keep optimization disabled. Empirical quantiles use sorted entries 50 and 1950 (one-based). Check [summary](summary.json) for all 99 arm-mode aggregates, matched thresholds, signed contrasts, Pareto points and cumulative gain.

## Raw records
[jobs.jsonl](jobs.jsonl) contains one object per job. The ordered row fields are truth (J), prediction, queried index, value, correct, error, wrong carryover on flip, units, algorithm ns, evidence access ns, update ns, validation ns, total ns. Null prediction means abstention. An unfinished suffix is absent, never imputed as a prediction. Overrun time and discarded query are outside accepted rows. Recover public events and private worlds using task(seed) in [tasks.py](tasks.py). See [evaluator](evaluator.py), [policies](policy.py), [truth](truth.py), [validation](validate.py), [analysis](analyze.py). No hidden truth enters the strategy interface. Same-process separation is limited.

[neural.jsonl](neural.jsonl) preserves the 36 randomized prompts, order, output, token counts and timings. [neural.py](neural.py) contains exact prompt wrapping, grammar, fixed randomization and no-thinking request. Cache count was zero per response. The three semantic labels are evaluated by case independently of the recommendation.

## Fresh measurements in a disposable copy
Different scheduling and hardware can change time-limited scores. Save new results to new paths. If interrupted, retain the existing complete-line prefix, compare its digest with your checkpoint and resume with the same command. Reject damaged prefixes. Use the local model matching the [protocol digest](PROTOCOL.md) only. CPU llama-server 1.3.0 Android aarch64, build 0 commit unknown. Run one temporary server and stop it before measuring CPU policies. Socket directory must be private.

~~~bash
umask 077
run=$(mktemp -d)
echo "7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5  $MODEL" | sha256sum -c - || exit 1
llama-server -m "$MODEL" -ngl 0 --fit off -t 4 -c 2048 -np 1 -b 256 -ub 128 --no-webui --no-slots --no-cache-prompt -cram 0 --host "$run/local.sock" --no-warmup >"$run/server.log" 2>&1 &
pid=$!
trap 'kill "$pid" 2>/dev/null || true' EXIT
until curl -fs --unix-socket "$run/local.sock" http://localhost/health >/dev/null; do kill -0 "$pid" || exit 1; sleep 1; done
python3 -m v14.neural "$run/local.sock" "$run/neural.jsonl"
kill "$pid"
wait "$pid" || true
trap - EXIT
python3 -m v14.evaluator "$run/jobs.jsonl"
python3 -m v14.validate "$run/jobs.jsonl"
python3 -c 'from v14.analyze import *; import sys; p=Path(sys.argv[1]); print(json.dumps(report(checked(p/"jobs.jsonl"),neural(p/"neural.jsonl")),indent=2))' "$run" > "$run/summary.json"
~~~

Build the English PDF using python3 v14/brief.py with ReportLab 5.2.0. Invariant metadata dates are synthetic. Portal figures regenerate from preserved measurements with python3 portal/build.py. Do not replace V13 or V14 data with new draws. See [V15 directions](RESULTS.md#v15).
