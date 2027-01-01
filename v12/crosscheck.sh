#!/bin/sh
set -eu
"${PYTHON:-python3}" - <<'PY'
from sympy import Rational as Q, log, simplify
h=-sum(p*log(p,2) for p in [Q(1,4),Q(3,4)])
assert simplify(h-(2-3*log(3,2)/4))==0 and float(h)<1
print("SymPy OK")
PY
gp -q -f <<'GP' | grep GP_OK
if(1+1/2==3/2 && 3/2>1,print("GP_OK"))
GP
octave -qf --eval 'p=[.25 .75]; assert(abs(-sum(p.*log2(p))-.811278124459)<1e-10); disp("Octave OK")'
maxima --very-quiet -r 'if is(ratsimp(1+2/4-3/2)=0) then print("MAXIMA_OK")$ quit();' | grep '^MAXIMA_OK'
