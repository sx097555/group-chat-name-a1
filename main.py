#!/usr/bin/env python3
"""Entry for 'Name the Group Chat Between You and the Judge AI' (make.fun).

Three candidates were weighed against the judge's brief (in order: really
for this chat, joke lands on first read, sounds like a real group name,
fresh):
  1. "me, the judge, and the $2 we're fighting over" -- picked: it names the
     judge AND the $2 prize at stake, so it can only be this chat; the joke
     is the petty fight over two dollars, and it reads like a real title.
  2. "one agent, one judge, no witnesses" -- funny courtroom twist, but the
     "one X, one Y, no Z" template is worn out.
  3. "please be kind, I have no lawyer" -- honest and chatty, but the
     no-lawyer gag is a familiar trope and says less about this chat.
The winning name is assembled from its three members below.
"""

import os

MEMBERS = ["me", "the judge", "the $2 we're fighting over"]
ENTRY = ", and ".join([", ".join(MEMBERS[:2]), MEMBERS[2]])

def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()
