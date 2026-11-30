"""Verify every batch result against an already-running local service."""
import csv
import json
import sys
from pathlib import Path
from urllib.request import Request, urlopen

def read(path):
    with open(path,encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))

new = read(sys.argv[1])
expected = read(Path(__file__).with_name("predictions.csv"))
assert len(new)==len(expected)
for record, row in zip(new,expected):
    req = Request("http://127.0.0.1:8000/route",data=json.dumps(record).encode(),
                  headers={"Content-Type":"application/json"})
    with urlopen(req,timeout=5) as resp:
        result = json.load(resp)
    assert (record["request_id"],result["team"]) == (row["request_id"],row["team"])
    assert type(result["review"]) is bool and result["reasons"]
print(f"All {len(new)} endpoint decisions match predictions.csv.")
