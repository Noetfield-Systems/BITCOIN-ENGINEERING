"""Bounded specialist reference instrument. Local explicit inputs only."""
import json
import sys
from pathlib import Path

def analyze(data):
    b=data["stripped_bytes"]; t=data["total_bytes"]; f=data["fee_sats"]
    if any(type(x) is not int for x in (b,t,f)) or b<=0 or t<b or f<0: raise ValueError("invalid serialized sizes or fee")
    w=3*b+t
    v=(w+3)//4
    return {"weight_units":w,"virtual_bytes":v,"fee_rate_sats_per_vbyte":{"numerator":f,"denominator":v},"scope":"BIP141 supplied sizes; no transaction or consensus validation"}

if __name__ == "__main__":
    if len(sys.argv)!=2: raise SystemExit("usage: python engine.py input.json")
    result=analyze(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    print(json.dumps(result,indent=2,sort_keys=True))
