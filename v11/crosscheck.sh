#!/bin/sh
set -eu
"${PYTHON:-python3}" - <<'PY'
from sympy import symbols, solve, Rational
n = symbols("n")
assert solve(n-72-n*Rational(1,4),n) == [96]
print("SymPy OK")
PY
gp -q -f <<'GP' | grep GP_OK
if(floor(72/(1-1/4))+1==97, print("GP_OK"))
GP
octave -qf --eval 'n=1:120; assert(find(n>72+n/4,1)==97); assert(all(-2+cumsum([4 -7])==[2 -5])); disp("Octave OK")'
maxima --very-quiet -r 'if is(rhs(first(solve(n=72+n/4,n)))=96) then print("MAXIMA_OK")$ quit();' | grep '^MAXIMA_OK'
