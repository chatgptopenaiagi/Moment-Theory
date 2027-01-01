#!/bin/sh
# Independent checks for case 05 and scalar projection in 06.
set -eu
"${PYTHON:-python3}" - <<'PY'
from sympy import Interval, FiniteSet, symbols, simplify
x = symbols("x", positive=True)
assert Interval(1, 5).intersect(Interval(5, 10)) == FiniteSet(5)
assert simplify((10*x-x)/(10*x)*10-9) == 0
print("SymPy OK")
PY
gp -q -f <<'GP' | grep GP_OK
if((10*31557600000000-31557600000000)/(10*31557600000000)==9/10,print("GP_OK"))
GP
octave -qf --eval 'assert(min([8,2,12])==2); assert(all(abs((10*[.001 1 31557600000000]-[.001 1 31557600000000])./(10*[.001 1 31557600000000])-.9)<1e-12)); disp("Octave OK")'
maxima --very-quiet -r 'if is(ratsimp((10*x-x)/(10*x)-9/10)=0) then print("MAXIMA_OK")$ quit();' | grep '^MAXIMA_OK'
