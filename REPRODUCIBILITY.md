# V13.0 · Reproduction / Reproducere / Reproduktion

From the repository root, use Bash, Git, GNU coreutils, diff and Python 3.11+ (standard library). Record the commit. Stop on a digest mismatch. These checks require no inference server.

Din rădăcina depozitului, folosiți Bash, Git, GNU coreutils, diff și Python 3.11+ (biblioteca standard). Notați commitul. Opriți verificarea dacă diferă sumele de control. Nu este necesar un server de inferență.

Im Projektverzeichnis Bash, Git, GNU coreutils, diff und Python 3.11+ (Standardbibliothek) verwenden. Commit festhalten. Bei abweichenden Prüfsummen abbrechen. Kein Inferenzserver erforderlich.

~~~bash
set -eo pipefail
git rev-parse HEAD
sha256sum -c v13/recovered.sha256
python3 -IS v13/validate.py
python3 -m unittest discover -s 10-Simulations
python3 -m unittest discover -s 06-Time-and-Space
python3 -m unittest mide.test_mide v11.test_v11 v12.test_evidence v13.test_temporal
python3 10-Simulations/moment.py | diff -u 13-Experiments/results.json -
~~~

Expected / Așteptat / Erwartet · 9 + 6 + 52 = 67 tests, empty diff / fără diferențe / keine Abweichungen.

## Lean 4.14.0

Point MATHLIB_DIR to a separate Mathlib v4.14.0 checkout. Cache retrieval needs network access on first use. Compare all 26 axiom reports with the preserved log.

Setați MATHLIB_DIR către o copie separată Mathlib v4.14.0. Prima descărcare necesită rețea. Comparați cele 26 de rapoarte de axiome cu jurnalul păstrat.

MATHLIB_DIR auf eine separate Mathlib-Kopie v4.14.0 setzen. Für den ersten Cache-Abruf wird Netzwerkzugriff benötigt. Alle 26 Axiomberichte mit dem gespeicherten Protokoll vergleichen.

~~~bash
set -eo pipefail
root="$PWD"
test "$(git -C "$MATHLIB_DIR" rev-parse HEAD)" = 4bbdccd9c5f862bf90ff12f0a9e2c8be032b9a84
(cd "$MATHLIB_DIR" && lake exe cache get Mathlib/Logic/Basic.lean)
(cd "$MATHLIB_DIR" && lake env bash -c '
  set -e
  for f in "$1"/11-Formal-Proofs/*.lean; do
    echo "${f#"$1"/}"
    lean "$f"
  done' _ "$root") | diff -u v13/lean-check.txt -
~~~

[Formal scope](11-Formal-Proofs/README.md) · [Predeclared rules](v13/PROTOCOL.md) · [Raw data and seeds](v13/README.md) · [Literature](v13/LITERATURE.md)

## Portal

Edit portal/build.py, portal/art.py and portal/figures.py for shared content and artwork. Regenerate Markdown, HTML and SVGs with Python. Only the social PNG requires librsvg. Check on a clean checkout.

Modificați sursele din portal pentru toate limbile. Regenerați fișierele într-o copie curată. Doar imaginea PNG necesită librsvg.

Gemeinsame Quellen in portal bearbeiten. In einer sauberen Kopie neu erzeugen. Nur das PNG benötigt librsvg.

~~~bash
python3 portal/build.py
rsvg-convert docs/assets/social.svg -o docs/assets/social.png
python3 portal/check.py
git diff --exit-code -- README.md README.ro.md README.de.md docs
~~~

## V14.0 · [Offline reproduction and independent analysis](v14/README.md)
The preceding 67 tests and 26 declarations describe V13. V14 adds eleven Python tests and eight Lean proof checks separately.

## V15 · [V14 gate](gate14/README.md) · [MICRO](micro/README.md) · [Economic lab](v15/README.md)
