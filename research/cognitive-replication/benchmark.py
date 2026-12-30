#!/usr/bin/env python3
"""Offline prospective benchmark commitment and multiclass scoring."""
import argparse
import hashlib
import json
import math
from pathlib import Path

def validate_predictions(record):
    rows = record.get("scenarios")
    if not isinstance(rows,list) or not rows:
        raise ValueError("At least one scenario is required")
    if not isinstance(record.get("profile_version"),str):
        raise ValueError("Profile version is required")
    ids=set()
    for row in rows:
        sid=row.get("id")
        if not isinstance(sid,str) or not sid or sid in ids:
            raise ValueError("Unique scenario ID required")
        ids.add(sid)
        choices=row.get("choices")
        probs=row.get("probabilities")
        if not isinstance(row.get("prompt"),str) or not isinstance(choices,dict) or len(choices)<2 or not isinstance(probs,dict) or set(choices)!=set(probs):
            raise ValueError("Scenario choices and probabilities must align")
        if not all(isinstance(v,str) for v in choices.values()):
            raise ValueError("Choice descriptions must be strings")
        if not all(isinstance(x,(int,float)) and not isinstance(x,bool) and math.isfinite(x) and 0<=x<=1 for x in probs.values()):
            raise ValueError("Probabilities must be finite numbers from 0 to 1")
        if not math.isclose(sum(probs.values()),1.0,abs_tol=1e-9):
            raise ValueError("Probabilities must sum to one")
    return record

def digest(record):
    validate_predictions(record)
    encoded=json.dumps(record,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()

def score(record, answers, expected_digest):
    if digest(record)!=expected_digest:
        raise ValueError("Prediction commitment mismatch")
    if not isinstance(answers,dict):
        raise ValueError("Answers must map scenario IDs to choice labels or null")
    ids={r["id"] for r in record["scenarios"]}
    if set(answers)-ids:
        raise ValueError("Unknown answer scenario")
    results=[]
    for row in record["scenarios"]:
        ans=answers.get(row["id"])
        if ans is None:
            continue
        probs=row["probabilities"]
        if ans not in probs:
            raise ValueError("Invalid answer label for "+row["id"])
        chosen=max(sorted(probs),key=probs.get)
        brier=sum((p-(ans==choice))**2 for choice,p in probs.items())
        results.append({"id":row["id"],"predicted":chosen,"actual":ans,"correct":chosen==ans,
                        "brier":brier,"uniform_brier":1-1/len(probs),
                        "uniform_accuracy":1/len(probs)})
    n=len(results)
    mean=lambda key:sum(r[key] for r in results)/n if n else None
    return {"total":len(record["scenarios"]),"answered":n,"top1_accuracy":mean("correct"),
            "mean_multiclass_brier":mean("brier"),"uniform_brier":mean("uniform_brier"),
            "uniform_accuracy":mean("uniform_accuracy"),"results":results}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command",choices=["commit","score"])
    parser.add_argument("predictions",type=Path)
    parser.add_argument("--answers",type=Path)
    parser.add_argument("--digest")
    args=parser.parse_args()
    try:
        record=json.loads(args.predictions.read_text(encoding="utf-8"))
        if args.command=="commit":
            print(digest(record))
        elif args.answers and args.digest:
            answer=json.loads(args.answers.read_text(encoding="utf-8"))
            print(json.dumps(score(record,answer,args.digest),indent=2))
        else:
            raise ValueError("Score requires --answers and separately retained --digest")
    except (ValueError,OSError) as e:
        parser.exit(2,f"Error: {e}\n")
if __name__=="__main__":main()
