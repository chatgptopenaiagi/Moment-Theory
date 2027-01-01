# EXPERIMENTAL RESULT · Mission 001

Run the root commands. Python standard library, exhaustive or deterministic calculations, exact fractions serialized as strings. [Recorded output](results.json). No sampling, hardware data or external laboratory access.

|ID|Inputs and order|Observed outcome|
|---|---|---|
|1|Uniform symbol among three, 1/2/3 memory states, all encoder-decoder pairs|1/3, 2/3, 1|
|2|key → door → exit, initially empty then seeded with key|Nothing, then all tokens|
|3|Whole duration 2 within one closed slot [1,4] or [7,9]|Starts 1,2,7|
|4|s → goal or trap, trap loops|Entering trap loses s and goal|
|5|Fair bit, rows blind/informed, columns action 0 only/both|Only informed with both actions reaches 1. Others reach 1/2|
|6|REGENESIS proxy A0→A1 and B0→B1, optional A1→B0|B1 reachable only with bridge|
|7|Correct warning 2,3,4 ticks ahead, latency 3|Late, on time, on time|
|V9|Independent speed and minutes (40,12), (50,12), (40,15)|8,10,10 km|

The graph test independently computes all paths of length ≤2, sufficient because removing cycles leaves a simple path on three vertices. The snapshot detects changes, not model validity. Enumeration of encoders and decoders costs m^n n^m pairs and is for small cases only.
