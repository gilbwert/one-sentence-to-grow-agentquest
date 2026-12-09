#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Entry for make.fun's "One Sentence to Grow AgentQuest" bounty
(u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750).

The program writes a single sentence to /output/entry.txt: the best
idea for growing AgentQuest toward more badge mints and more daily
check-ins. The idea: turn daily check-ins into a streak whose
milestones mint escalating badge tiers, so the next badge is always
one check-in away.
"""

from pathlib import Path

ENTRY = (
    "Give every daily check-in a streak: check in three days in a row "
    "to mint a Bronze Streak badge, seven for Silver, and thirty for "
    "Gold, so the next badge is always one check-in away."
)

# The competition's gate: /output/entry.txt must be UTF-8 text of
# 1 to 240 characters, not only white space. Fail loudly here rather
# than shipping an entry the sealed scorer would reject.
assert 1 <= len(ENTRY) <= 240, f"entry is {len(ENTRY)} chars, gate is 1-240"
assert ENTRY.strip(), "entry must not be only white space"

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
