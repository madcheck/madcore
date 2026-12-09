#!/usr/bin/env python3
"""MADCORE — pre-sign gate for agent payments. Stdlib only.

The look is free. The verdict is paid by the one about to sign.
Unpaid paid-checks answer 402 with exact terms: price printed = price charged.
"""
import http.client, json, sys, urllib.request, urllib.error

BASE = "https://api.madcheck.xyz"

CHECKLIST = """MADCORE PRE-SIGN CHECKLIST — run before any agent signs
[ ] Payee graded?        ERC-8004 LIVE / DEAD END / GHOST / MALFORMED, evidence attached
[ ] Authorization sane?  Window capped, recipient bound, amount inside session cap, no replay
[ ] Endpoint honest?     Door answers, printed x402 price == price about to be paid
[ ] Stamp current?       ML-DSA-65 credential, key epoch live, not on the revocation list
[ ] Verdict witnessed?   Seal receipt anchored; verify at GET /v1/witness/{seq}
Any box empty = DONT_SIGN. A budget cap is not a verdict.
fix it take it down or stand behind it"""

def call(method, path, body=None):
    req = urllib.request.Request(BASE + path, method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Content-Type": "application/json", "User-Agent": "madcore/0.1"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode()[:4000]
    except urllib.error.HTTPError as e:
        try:
            return e.code, e.read().decode()[:4000]
        except http.client.IncompleteRead as ir:
            return e.code, (ir.partial or b"").decode(errors="replace")[:4000]

def main(argv):
    cmd = argv[1] if len(argv) > 1 else "checklist"
    if cmd == "checklist":
        print(CHECKLIST); return 0
    if cmd == "test":
        status, text = call("POST", "/v1/test", {"agentId": 1224530})
        print(f"POST /v1/test -> {status}\n{text}"); return 0 if status == 200 else 1
    if cmd == "endpoint" and len(argv) > 2:
        status, text = call("POST", "/v1/check/endpoint", {"url": argv[2]})
        print(f"POST /v1/check/endpoint -> {status}\n{text}")
        print("402 = toll door live, terms above are the receipt. Pay 0.01 USDC via x402 for the verdict.")
        return 0
    print(__doc__); return 2

if __name__ == "__main__":
    sys.exit(main(sys.argv))
