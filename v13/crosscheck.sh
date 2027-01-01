#!/bin/sh
set -eu
"${PYTHON:-python3}" - <<'PY'
from sympy import symbols, simplify
r,a,k=symbols("r a k")
assert simplify((a-r)+(k-a)-(k-r))==0
print("SymPy OK")
PY
gp -q -f <<'GP' | grep GP_OK
if(sum(i=1,3,1/2^i)==7/8,print("GP_OK"))
GP
octave -qf --eval 'assert(all(-4+cumsum([7 7 7]-[2 2 2]-[1 0 11])==[0 5 -1])); disp("Octave OK")'
maxima --very-quiet -r 'if is(ratsimp((a-r)+(k-a)-(k-r))=0) then print("MAXIMA_OK")$ quit();' | grep '^MAXIMA_OK'
