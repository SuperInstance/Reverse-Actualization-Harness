"""Check a ledger written by ledger.py, and compare it with the cloud's.

  python3 check_ledger.py ledger.json [cloud-ledger.json]

Exit 0 only if: the ledger ran its tests, has at least one row, no locked suite
failed its hash check, and every row marked simulated has a passing run behind
it. Rows whose state differs from the cloud's are written to DIFF.md as
findings; a difference does not fail the check (a mismatch is a finding to
report, not something to tune away).
"""
import json, sys
from pathlib import Path

doc = json.loads(Path(sys.argv[1]).read_text())
faults = []
if not doc.get("ran_tests"):
    faults.append("ledger was written without --run")
if not doc.get("rows"):
    faults.append("no claim rows found: is ~/fleet-handoff/work/gettysburg unpacked?")
if doc.get("locks_failed"):
    faults.append(f"locked suites failed their hash check: {doc['locks_failed']}")
for r in doc.get("rows", []):
    if r["state"] == "simulated" and not (r["runs"] and all(x.get("exit") == 0 for x in r["runs"])):
        faults.append(f"simulated without a passing run: {r['packet']}: {r['claim'][:60]}")
    if r["state"] in ("shadowed", "real"):
        faults.append(f"state {r['state']} cannot be set by this tool: {r['claim'][:60]}")
diff = []
if len(sys.argv) > 2:
    cloud = {(r["packet"], r["claim"]): r for r in json.loads(Path(sys.argv[2]).read_text())["rows"]}
    here = {(r["packet"], r["claim"]): r for r in doc.get("rows", [])}
    for k in sorted(set(cloud) | set(here)):
        c, h = cloud.get(k), here.get(k)
        cs, hs = (c or {}).get("state", "absent"), (h or {}).get("state", "absent")
        if cs != hs:
            why = "; ".join(f"{x['test']}: {x.get('summary', '')}" for x in (h or {}).get("runs", [])) or "no run here"
            diff.append(f"- {k[0]}: {k[1][:90]}: cloud {cs}, here {hs} ({why})")
Path("DIFF.md").write_text("# Ledger here against the cloud's\n\n" + ("\n".join(diff) or "No differences.") + "\n")
print(Path("DIFF.md").read_text())
print("\n".join(faults) or "LEDGER CHECK PASS")
sys.exit(1 if faults else 0)
