"""python build.py PRIVATE_EXPORT_DIRECTORY"""
import csv
import json
import sys
from pathlib import Path
from datetime import datetime, timedelta
from collections import Counter
from sklearn.feature_extraction import DictVectorizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from router import ALIASES, PATH, TEAMS, features, route

ROOT = Path(__file__).resolve().parent
DATA = Path(sys.argv[1])
def read(name):
    paths = [p for p in DATA.glob("*"+name) if p.name == name or p.name.endswith("-"+name)]
    if len(paths) != 1:
        raise ValueError(f"Expected one {name} in {DATA}")
    with paths[0].open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def canonical(t):
    return ALIASES.get(t,t)

def fit(rows):
    vec = DictVectorizer()
    X = vec.fit_transform([dict.fromkeys(features(r)[0], 1) for r in rows])
    clf = LogisticRegression(C=2,max_iter=500).fit(X,[r["target"] for r in rows])
    assert list(clf.classes_) == TEAMS
    return {"bias": clf.intercept_.tolist(),"weights": {str(k):clf.coef_[:,v].tolist() for k,v in vec.vocabulary_.items()}}

def period(rows, start, end):
    cutoff = datetime.fromisoformat(start)
    return ([r for r in rows if r["created_at_ist"] < start and r["closed"] < cutoff],
            [r for r in rows if start <= r["created_at_ist"] < end])

def main():
    rows = read("train.csv")
    logs = read("resolution_log.csv")
    by_id = {r["request_id"]:r for r in logs}
    assert len(by_id)==len(logs)==len(rows)==len({r["request_id"] for r in rows})
    for r in rows:
        event = by_id[r["request_id"]]
        r["closed"] = datetime.fromisoformat(event["resolved_at"]) + timedelta(minutes=330 if r["source"]=="legacy_zoho" else 0)
        r["target"] = canonical(event["final_team"])
        r["bot"] = canonical(r["team_label"])
        assert r["bot"] == canonical(event["first_team"]) and r["target"] in TEAMS
    result = {}
    for start,end in [("2026-01-01","2026-04-01"),("2026-04-01","2026-07-01")]:
        train,test = period(rows,start,end)
        m = fit(train)
        def correct(pred):
            return sum(t == r["target"] for t,r in zip(pred,test))
        metrics = {"train_n":len(train),"n":len(test),"bot":correct([r["bot"] for r in test])}
        for label in ["bot","target"]:
            baseline = make_pipeline(TfidfVectorizer(ngram_range=(1,2),min_df=3),LogisticRegression(max_iter=500))
            baseline.fit([r["request_text"] for r in train],[r[label] for r in train])
            pred = baseline.predict([r["request_text"] for r in test])
            metrics["text_"+label] = correct(pred)
            if label=="bot":
                metrics["imitation_agreement"] = sum(t==r["bot"] for t,r in zip(pred,test))
        pred = [route(r,m) for r in test]
        counts = Counter()
        confusion = Counter()
        for p,r in zip(pred,test):
            group = "review" if p["review"] else "direct"
            ok = p["team"]==r["target"]
            counts[group]+=1
            counts[group+"_ok"]+=int(ok)
            counts["correct"]+=int(ok)
            counts["both_correct"]+=int(ok and r["bot"]==r["target"])
            counts["transfers"]+=int(by_id[r["request_id"]]["transfers"])
            confusion[(r["target"],p["team"])]+=1
        metrics.update(counts)
        metrics["queues"]={t:{"closed":sum(r["target"]==t for r in test),"assigned":sum(r["bot"]==t for r in test),"correct":confusion[t,t]} for t in TEAMS}
        metrics["top_errors"]=[[*pair,n] for pair,n in confusion.most_common() if pair[0]!=pair[1]][:5]
        result[start]=metrics
    new = read("test_unlabelled.csv")
    sample = read("sample_submission.csv")
    cutoff = datetime.fromisoformat(min(r["created_at_ist"] for r in new))
    eligible = [r for r in rows if r["closed"] < cutoff and datetime.fromisoformat(r["created_at_ist"]) < cutoff]
    model = fit(eligible)
    PATH.write_text(json.dumps(model,sort_keys=True))
    ids=[r["request_id"] for r in new]
    assert ids == [r["request_id"] for r in sample] and len(set(ids))==len(ids) and set(ids).isdisjoint(by_id)
    assert list(sample[0])==["request_id","team"]
    outputs=[route(r,model) for r in new]
    with (ROOT/"predictions.csv").open("w",newline="") as f:
        writer=csv.writer(f);writer.writerow(["request_id","team"])
        writer.writerows((key,o["team"]) for key,o in zip(ids,outputs))
    result["production"]={"train":len(eligible),"test":len(ids),"review":sum(o["review"] for o in outputs)}
    (ROOT/"metrics.json").write_text(json.dumps(result,indent=2))
if __name__=="__main__":
    main()
