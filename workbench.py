"""Local specialist evidence analysis."""
import json,sys
from pathlib import Path
def evaluate(d):
    rate=d["fee_rate_sats_per_vbyte"]
    if type(rate) is not int or rate<0: raise ValueError("nonnegative integer rate required")
    def measure(rows):
        if not rows: raise ValueError("nonempty transaction scenario")
        ids=set(); total=0; outputs=0
        for r in rows:
            if not isinstance(r["id"],str) or not r["id"] or r["id"] in ids: raise ValueError("unique transaction ID")
            ids.add(r["id"])
            b,t,o=r["stripped_bytes"],r["total_bytes"],r["payment_outputs"]
            if any(type(x) is not int for x in (b,t,o)) or b<=0 or t<b or o<=0: raise ValueError("invalid transaction observation")
            total+=(3*b+t+3)//4; outputs+=o
        return {"transactions":len(rows),"payment_outputs":outputs,"vbytes":total,"estimated_fee_sats":total*rate}
    a=measure(d["baseline"]); b=measure(d["candidate"])
    if a["payment_outputs"]!=b["payment_outputs"]: raise ValueError("noncomparable payment counts")
    return {"baseline":a,"candidate":b,"estimated_savings_sats":a["estimated_fee_sats"]-b["estimated_fee_sats"],"scope":"supplied sizes; payment equivalence and consensus not independently verified"}

if __name__=="__main__":
    print(json.dumps(evaluate(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
