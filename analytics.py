"""Aggregate synthetic workforce records without employee-level identifiers."""
import csv,json,html
from collections import defaultdict
from pathlib import Path
from datetime import date
ROOT=Path(__file__).parent
FIELDS=["opening_headcount","hires","exits","scheduled_days","absence_days"]
def load(path):
    result=[];seen=set()
    with open(path,encoding="utf-8",newline="") as file:
        for row in csv.DictReader(file):
            period=date.fromisoformat(row["period"]+"-01").strftime("%Y-%m")
            dep=row["department"].strip();key=(period,dep)
            values={k:int(row[k]) for k in FIELDS}
            if not dep or key in seen or any(v<0 for v in values.values()) or values["exits"]>values["opening_headcount"]+values["hires"] or values["absence_days"]>values["scheduled_days"]:
                raise ValueError(f"Invalid workforce aggregate: {key}")
            seen.add(key);result.append({"period":period,"department":dep,**values})
    return result
def metrics(rows):
    totals={k:sum(r[k] for r in rows) for k in FIELDS}
    closing=totals["opening_headcount"]+totals["hires"]-totals["exits"]
    avg=(totals["opening_headcount"]+closing)/2
    def rate(num,den):return round(100*num/den,2) if den else None
    return {**totals,"closing_headcount":closing,"turnover_pct":rate(totals["exits"],avg),"absence_pct":rate(totals["absence_days"],totals["scheduled_days"])}
def report(rows):
    by=defaultdict(list)
    for r in rows:by[r["period"]].append(r)
    return [{"period":period,"overall":metrics(group),"departments":[{"department":r["department"],**metrics([r])} for r in sorted(group,key=lambda r:r["department"])]} for period,group in sorted(by.items())]
def write_dashboard(rows,path):
    content=[]
    for m in rows:
        k=m["overall"];body="".join(f'<tr><td>{html.escape(d["department"])}</td><td>{d["closing_headcount"]}</td><td>{d["hires"]}</td><td>{d["exits"]}</td><td>{d["turnover_pct"] if d["turnover_pct"] is not None else "—"}%</td><td>{d["absence_pct"] if d["absence_pct"] is not None else "—"}%</td></tr>' for d in m["departments"])
        content.append(f'<section><h2>{m["period"]}</h2><p class="kpi">{k["closing_headcount"]} closing headcount · {k["turnover_pct"]}% turnover · {k["absence_pct"]}% absence</p><div class="scroll"><table><thead><tr><th>Department</th><th>Headcount</th><th>Hires</th><th>Exits</th><th>Turnover</th><th>Absence</th></tr></thead><tbody>{body}</tbody></table></div></section>')
    path.write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>People Analytics</title><style>*{box-sizing:border-box}body{font:15px system-ui;background:#f7f3ef;color:#283532;margin:0}main{max-width:1000px;margin:auto;padding:32px 18px}h1{font-size:36px;margin:4px 0}p{color:#51635b}section{border:1px solid #d9e0db;background:white;border-radius:16px;padding:20px;margin-top:20px}h2{margin:0}.kpi{font-weight:700;color:#265f53}.scroll{overflow-x:auto}table{width:100%;border-collapse:collapse;text-align:left;white-space:nowrap}td,th{padding:12px;border-bottom:1px solid #e6ece8}th{font-size:13px;color:#526b61}</style><main><h1>People Analytics</h1><p>Workforce trends · fictional departmental aggregates</p>'+''.join(content)+'<p>Monthly turnover = exits / average of opening and closing headcount. Absence = absence days / scheduled days. Do not infer individual performance or make employment decisions from these illustrative aggregates.</p></main></html>')
if __name__=="__main__":
    rows=report(load(ROOT/"data/workforce.csv"));out=ROOT/"docs";out.mkdir(exist_ok=True)
    (out/"report.json").write_text(json.dumps(rows,indent=2)+"\n");write_dashboard(rows,out/"index.html")
    print("Generated",len(rows),"monthly summaries")
