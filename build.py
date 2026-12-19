"""Reproduce the UTF-8 CSV from the public study and dated coverage notes."""
import csv
import io
import json
from pathlib import Path
import sys

root = Path(__file__).parent
study = json.loads((root / "disclosure-study.json").read_bytes())
checks = json.loads((root / "source-checks.json").read_bytes())
fields = ["billingTrigger", "reversalTreatment", "creditOrRemedy"]
rows = study["rows"]
assert study["denominator"] == len(rows) == len({r["slug"] for r in rows}) == 19
assert set(checks["rows"]) == {r["slug"] for r in rows}
out = io.StringIO(newline="")
writer = csv.writer(out, lineterminator="\n")
writer.writerow(["vendor", "product", "slug", "profile_url", "study_observed_through",
                 "last_verified_monitored_sections", "verified_source_count", "source_count",
                 *fields, "reversal_scope", "source_urls"])
totals = dict.fromkeys(fields, 0)
for row in rows:
    observations = {o["field"]: o for o in row["observations"]}
    assert set(fields) == observations.keys() and len(row["observations"]) == 3
    for field, observation in observations.items():
        assert (observation["state"] == "DOCUMENTED") == observation["documented"]
        totals[field] += observation["documented"]
    sources = {s["id"]: s["url"] for o in observations.values() for s in o["sources"]}
    status = checks["rows"][row["slug"]]
    matched = status["checkedSources"]
    missing = status["incompleteSources"]
    assert set(matched).isdisjoint(missing) and set(matched).union(missing) == sources.keys()
    assert status["lastVerified"] == (None if missing else min(matched.values()))
    data = [row["vendor"], row["product"], row["slug"], "https://outcometerms.com" + row["profile"],
            study["observedThrough"][:10], status["lastVerified"], len(matched), len(sources),
            *(observations[f]["state"] for f in fields), row["reversalScope"], " | ".join(sorted(set(sources.values())))]
    assert all(not str(value).lstrip().startswith(("=", "+", "-", "@")) for value in data)
    writer.writerow(data)
assert totals == study["totals"]
path = root / "vendors.csv"
if "--check" in sys.argv:
    assert path.read_bytes() == out.getvalue().encode("utf-8")
else:
    path.write_bytes(out.getvalue().encode("utf-8"))
print(len(rows), "products,", len(rows) * len(fields), "observations,", totals)
