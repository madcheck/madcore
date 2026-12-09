#!/usr/bin/env python3
"""Reproduce the Harmonic grade from his own doors. Stdlib only.
Claim: proof covers every input; 265 checks recomputed; Touchstone 7/7.
Read: 265 = finite seeded/random/grid methods. Touchstone 7/7 = own
pricing/burn/publish rules, 0 side-by-side decisions counted since 27 Nov.
"""
import hashlib, http.client, json, urllib.request
def get(url):
    import subprocess
    return subprocess.run(["curl","-sL","-m","30",url],capture_output=True,check=True).stdout
proofs=json.loads(get("https://harmonicagent.solutions/api/proofs"))
methods=[r["method"].lower() for r in proofs["results"]]
print(f"bank: engine={proofs['engine']} proved={proofs['proved']} failed={len(proofs['failed'])} at {proofs['provedAt']}")
for kw in ("seeded","random","grid","every combination"):
    print(f"  methods containing '{kw}': {sum(kw in m for m in methods)}")
cp=json.loads(get("https://harmonicagent.solutions/api/code-proofs"))
k=[x for x in cp["kernels"] if x["desk"]=="touchstone"][0]
src=get("https://harmonicagent.solutions"+k["files"]["agent/kernels/touchstone/touchstone.rs"]["url"])
print(f"touchstone: {k['verified']}/{k['total']} verified {k['checkedAt']} current={k['current']}")
print("  properties:", ", ".join(p["id"] for p in k["properties"]))
print("  file sha256 match:", hashlib.sha256(src).hexdigest()==k["files"]["agent/kernels/touchstone/touchstone.rs"]["sha256"])
print("  deciding:", json.dumps(cp["deciding"]["touchstone"]["decisions"]),
      "since", cp["deciding"]["touchstone"]["countingSince"])
print("VERDICT PARTIAL: Aristotle proof binds the Rust pricing/burn/publish rules.")
print("265 bank checks are finite methods. 0 decisions = side-by-side never counted.")
print("Equivalence to any deployed Solidity contract: not in the record.")
