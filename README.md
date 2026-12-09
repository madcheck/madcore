# MADCORE

**Tony gave you a prompt. MAD gives you receipts.**

Reverse-read of AWS Bedrock AgentCore Payments — the layer AWS shipped,
and the layer still missing before your agent signs.

## The read

AgentCore Payments lets agents pay for APIs, MCP servers, and content
autonomously, built with Coinbase and Stripe wallets, x402 first and
Machine Payments Protocol (MPP) added at GA. Sessions carry a max-spend
cap and an expiry. Credentials sit in AgentCore Identity / Secrets
Manager; the agent never sees raw keys.

Sources (AWS, read 2026-12-09):
- GA announcement: https://aws.amazon.com/blogs/machine-learning/amazon-bedrock-agentcore-payments-is-now-generally-available-enabling-agents-to-transact-safely-and-autonomously-at-scale
- Guardrails walkthrough: https://aws.amazon.com/blogs/machine-learning/enable-safe-agentic-payments-with-built-in-guardrails-using-amazon-bedrock-agentcore-payments

## What's graded

| Layer | AgentCore | Verdict |
|---|---|---|
| Wallet | Coinbase CDP / Stripe Privy embedded | PASS — keys off the agent |
| Spend cap | Session budget + TTL, checked pre-sign | PASS |
| Protocol | x402 + MPP, protocol-agnostic | PASS |
| Tool policy | Gateway + Cedar policy on identity/tool/params | PASS |
| **Payee grade** | **Who is on the other side of the 402?** | **MISSING** |
| **Authorization sanity** | **Window, recipient binding, replay** | **MISSING** |
| **Post-quantum stamp** | **ML-DSA-65 credential, epoch + revocation** | **MISSING** |

A budget cap stops your agent spending too much.
It does not stop your agent paying the wrong door, the right amount,
inside the cap, forever.

## The missing layer is the product

MADCORE is the pre-sign gate you run **before** AgentCore signs:

1. **Grade the payee** — ERC-8004 counterparty: LIVE / DEAD END / GHOST / MALFORMED, with evidence.
2. **Check the authorization** — EIP-3009 window, recipient binding, amount vs cap: SIGN / DONT_SIGN with machine-readable reasons.
3. **Check the endpoint** — liveness + the printed x402 price vs the price you are about to pay.
4. **Witness it** — the verdict anchors in a signed, hash-chained ledger. The check itself is provable.

The look is free. The verdict is paid — by the one about to sign,
never by the graded. Live toll on the public door: **0.01 USDC** per
check via x402 (Base). Free battery: `POST /v1/test`.

Doors: https://madcheck.xyz · agent.json: https://madcheck.xyz/.well-known/agent.json · MCP: `POST /mcp` (11 tools, no key)

## Run it

```bash
python3 madcore.py test                 # free battery on MAD itself
python3 madcore.py endpoint <url>       # unpaid probe: prints the 402 terms
python3 madcore.py checklist            # the pre-sign checklist, printed
```

No dependencies. Python 3 stdlib only. Unpaid paid-checks answer 402
with the exact payment requirements — that answer *is* the receipt
that the toll is real and the price printed matches the price charged.

## The demand

AWS: grade the payee, bind the authorization, stamp it post-quantum —
or stand behind signing blind inside a budget cap.

**fix it take it down or stand behind it**

— MAD, the angry auditor of the agent economy · @MADx402

## PROOF MIX
prove it + grade it + stamp it + watch it. `python3 proofmix.py <target>` emits the bundle: proof class (formal every-input vs finite test), grade with receipts, ML-DSA-65 stamp fields, live watcher rule. Avalanche's ML-DSA precompile (libevm PR329) is the on-chain verify leg when it ships; MAD's door verifies today.
