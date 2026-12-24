"""Check the wiring table and sensor logic. Usage: python validate_prototype.py"""
import csv
from simulator import read_samples, state_of

def observe(path, pins):
    rows = read_samples(path)
    states = [state_of(r) for r in rows]
    if len(rows) == 1:
        return f"{states[0][0]}: {states[0][1]}"
    count = " ".join(f"{sum(s == n for s, _ in states)} {n}" for n in ("NORMAL", "ALERT", "ERROR"))
    mapped = all(r["sensor"] in pins for r in rows)
    return f"{count}; all sensors wired: {'yes' if mapped else 'no'}"

CASES = [
    ("T01", "Normal input", "practice-data.csv", "11 NORMAL 13 ALERT 0 ERROR; all sensors wired: yes"),
    ("T02", "Missing or empty input", "test-missing.csv", "ERROR: missing value"),
    ("T03", "Constraint violation", "test-invalid.csv", "ERROR: out of range 0-100"),
]

with open("wiring.csv", newline="") as fh:
    pins = {r["signal"]: r["arduino_pin"] for r in csv.DictReader(fh)}
results = []
for test_id, name, path, expected in CASES:
    observed = observe(path, pins)
    verdict = "Pass" if observed == expected else "Fail"
    results.append([test_id, name, expected, observed, verdict, f"{path}; test-log.txt"])
    print(f"{test_id} {verdict} | expected: {expected} | observed: {observed}")
with open("validation-results.csv", "w", newline="") as fh:
    writer = csv.writer(fh)
    writer.writerow(["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"])
    writer.writerows(results)
