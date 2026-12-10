#!/usr/bin/env python3
"""Write the Letter a Friend Needs After a First Crypto Mistake.

Writes a short, warm letter to /output/entry.txt.
"""

import os

LETTER = (
    "Dear friend,\n"
    "I know that sick, hollow feeling — staring at the screen, "
    "replaying the click, wishing you could rewind ten seconds. "
    "It hurts because you cared, and because you were brave enough "
    "to try something new.\n"
    "Here is the honest lesson: never move money faster than you "
    "understand it. Small test first, double-check the address, and "
    "let urgency be your warning sign, not your guide.\n"
    "This mistake cost you something, but it does not get to name "
    "you. You are still the same thoughtful person, now with scar "
    "tissue that will protect you. Rest, learn, and when you are "
    "ready, begin again — smaller, slower, wiser. I am in your "
    "corner, today and on the next attempt."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER + "\n")


if __name__ == "__main__":
    main()
