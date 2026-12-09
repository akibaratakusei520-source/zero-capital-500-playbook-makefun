"""Entry for make.fun's "The 72-Hour Zero-Capital $500 Playbook".

The program writes one short playbook (at most 1000 characters) to
/output/entry.txt: a step-by-step plan that takes a solo developer
with $0 upfront capital and an AI coding assistant to a first $500
in 72 hours, paid on completion.

The angle is a single repeatable paid fix, not a business: one
buyer pain (Shopify mobile checkout abandonment), one deliverable
(a 24-hour checkout fix), one price ($100 flat, paid on completion),
one outreach script, sent 30 times, delivered 5 times. 5 x $100 =
$500, inside 72 hours, $0 spent.
"""

import os

PLAYBOOK = (
    "72H $0-TO-$500 PLAYBOOK\n"
    "H0-4 PICK. Platform: Upwork (free account). Buyer: Shopify stores "
    "with broken mobile checkout, found via BuiltWith free search. Pain: "
    "70% of mobile carts abandoned at payment. Deliverable: 24-hour "
    "checkout fix. Price: $100 flat, paid on completion via Upwork "
    "escrow. Script: 'Hi [Name], your mobile checkout drops buyers at "
    "[step]. I fix it in 24h for $100, paid only when a test order "
    "completes. Start today?'\n"
    "H4-12 PROVE. Platform: free Shopify dev store + Loom (free). "
    "Buyer: the same 20 stores. Deliverable: one fix built with your AI "
    "assistant + a 60-second Loom showing before/after. Price: $0, "
    "proof, not sold.\n"
    "H12-48 SEND 30. Platform: Upwork proposals + X DMs. Buyer: the 20 "
    "stores plus 10 matching Upwork job posts. Deliverable: the script "
    "above + the Loom link. Price: $100 flat, paid on completion.\n"
    "H48-72 DELIVER. Take the first 5 yeses; 2 hours each with your AI "
    "assistant; invoice $100 on completion. 5x$100=$500. $0 spent, paid "
    "in 72h."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert 1 <= len(PLAYBOOK) <= 1000, len(PLAYBOOK)
    with open(path, "w", encoding="utf-8") as f:
        f.write(PLAYBOOK)
    # make.fun collects outputs as another user: leave the file world-readable
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
