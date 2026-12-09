"""The First $1,000 Playbook entry.

Writes one short plan (1-900 chars) to /output/entry.txt:
how someone with no audience and no capital makes $1,000 in the
first week with an AI agent. Pure stdlib, no network, deterministic.
"""

import os

PLAN = (
    "Day 1: your agent lists 60 plumbers and electricians in one city from "
    "Google Maps, flags the ones with no after-hours reply, and drafts each "
    "a 3-line message naming a missed job from their own reviews. You send "
    "all 60 yourself - free, $0 start. Days 2-3: expect 8 replies, 5 say yes "
    "to a $250 one-off setup: a missed-call text-back that answers in 30 "
    "seconds and chases the quote next morning. The agent writes the reply "
    "scripts and the follow-up sequence; you test each on the owner's phone "
    "before they pay. Days 4-5: install all five, collect $250 each by bank "
    "transfer before switch-on. Maths: 5 x $250 = $1,250 gross; one client "
    "ghosts or pays late, so $1,000 lands. Day 6: chase the late payer once; "
    "if only 4 close, add a $50-a-month follow-up retainer to "
    "one and still clear $1,000. Fees $0 - no platform, no ads. "
    "First action today: pick your city and ask the agent for the 60-firm list."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
