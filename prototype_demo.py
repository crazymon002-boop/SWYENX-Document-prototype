import csv
from pathlib import Path
from datetime import datetime
BASE=Path(__file__).resolve().parent
REQ=["sample_id","timestamp","sensor","value","threshold","status"]
SENSORS={"voltage","current","temperature"}
STATUSES={"open","pending","closed"}
def validate(row,n):
    e=[]
    for f in REQ:
        if f not in row or not str(row[f]).strip(): e.append(f"Line {n}: missing/empty {f}")
    if e:return e
    if row["sensor"].lower() not in SENSORS:e.append(f"Line {n}: unsupported sensor")
    if row["status"].lower() not in STATUSES:e.append(f"Line {n}: invalid status")
    try: datetime.fromisoformat(row["timestamp"].replace("Z","+00:00"))
    except ValueError:e.append(f"Line {n}: invalid ISO-8601 timestamp")
    try:
        if float(row["value"])<0 or float(row["threshold"])<0:e.append(f"Line {n}: negative value or threshold")
    except ValueError:e.append(f"Line {n}: value and threshold must be numeric")
    return e
def process(src=BASE/"practice-data.csv",dst=BASE/"prototype-output.csv"):
    if not src.exists() or src.stat().st_size==0: raise ValueError("Input file is missing or empty.")
    with src.open(newline="",encoding="utf-8") as f:
        r=csv.DictReader(f)
        if r.fieldnames!=REQ: raise ValueError("Input headers do not match required fields.")
        rows=list(r)
    if not rows: raise ValueError("Input contains headers only; no sample records found.")
    out=[]
    for n,row in enumerate(rows,2):
        errors=validate(row,n)
        if errors: raise ValueError("; ".join(errors))
        x=dict(row); x["firmware_state"]="ALERT" if float(row["value"])>float(row["threshold"]) else "NORMAL"
        x["threshold_exceeded"]=str(x["firmware_state"]=="ALERT").lower(); out.append(x)
    with dst.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=REQ+["firmware_state","threshold_exceeded"]);w.writeheader();w.writerows(out)
    a=sum(x["firmware_state"]=="ALERT" for x in out)
    print(f"Records read: {len(rows)}\nValid records: {len(out)}\nInvalid records: 0\nALERT records: {a}\nNORMAL records: {len(out)-a}\nOutput: {dst.name}")
if __name__=="__main__":process()
