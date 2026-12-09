#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun bounty entry.

Writes one short, realistic plan for making $1,000 in the first
week with an AI agent to /output/entry.txt (1-900 chars, UTF-8).
"""

import os

ENTRY = (
    "Day 1: pick one niche - dentists, salons or plumbers in your town. "
    "Your AI agent pulls 100 local shops from Google Maps that miss calls "
    "or have no website, then drafts a short personal email to each owner: "
    "'I can text back your missed calls automatically.' "
    "Days 2-3: send 40 emails a day, each personalised by the agent from "
    "the shop's own reviews. Expect about 8 replies and 6 calls booked. "
    "Offer: $250 setup for a missed-call text-back plus a one-page booking "
    "site the agent builds in about an hour. "
    "Days 4-5: close 4 clients and take payment by Stripe link or bank "
    "transfer before you build anything. "
    "Days 6-7: the agent builds and delivers all four; charge $49/month "
    "after that. "
    "Startup cost: $0 - free agent tier, free Stripe account, free hosting. "
    "Math: 4 x $250 = $1,000. Allow for 2 no-shows: 6 calls booked, "
    "4 show up, 4 close. "
    "First action today: list 20 shops in your town."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 900, f"entry must be 1-900 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
