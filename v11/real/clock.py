"""Reconstruct elapsed phases from recorded UTC times. Not human labor."""
from datetime import datetime, timezone, timedelta
import json
from pathlib import Path

ROOT = Path(__file__).parent
def timing():
    # stat output of raw/dependencies.txt was recorded separately before copy.
    t = lambda x: datetime.fromisoformat("2027-01-01T"+x+"+00:00")
    marks = [("collection", t("20:09:53")),
             ("initial_model_proxy", t("20:10:10.368296")),
             ("ranking_and_orchestration", t("20:10:26.420296")),
             ("intervention_download_extract_probe", t("20:10:33")),
             ("recovery_path", t("20:10:43")),
             ("validation_setup", t("20:10:49"))]
    priority = json.loads((ROOT/"raw/priority.json").read_text())
    runs = []
    for name in ("cpu-1","cpu-2","gpu4-2","gpu4-3","cpu-3","cpu-4","gpu4-4"):
        item = json.loads((ROOT/"raw"/(name+".json")).read_text())
        start = datetime.fromisoformat(item["start"])
        end = start+timedelta(seconds=item["elapsed"])
        if runs:
            marks.append(("recovery_pilot" if name=="cpu-2" else "between_"+name,runs[-1]))
        marks.append(("validation_"+name,start))
        runs.append(end)
    marks.append(("end",runs[-1]))
    parts = {k:(b-a).total_seconds() for (k,a),(_,b) in zip(marks,marks[1:])}
    if min(parts.values()) < 0:
        raise ValueError("overlapping phases")
    return dict(seconds=parts, wall_to_first_gpu=(runs[2]-marks[0][1]).total_seconds(),
                wall_to_series_end=(runs[-1]-marks[0][1]).total_seconds(),
                nested_in_ranking_seconds={k:priority[k]/1e9 for k in ("diagnostic_ns","optimization_ns")},
                traditional="NOT_RUN", G_T="UNKNOWN", G_C="UNKNOWN", G_E="UNKNOWN")

if __name__ == "__main__":
    print(json.dumps(timing(),indent=2))
