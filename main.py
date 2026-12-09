"""One-line proof of humanity for make.fun's
"Funniest \"I'm Not a Robot\" Proof Wins" bounty.

Writes a single sentence (at most 25 words) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, stdlib only.
"""

import os

ENTRY = (
    "My robot vacuum swallowed a sock, choked, and I apologized to it "
    "for my socks on the floor while giving a machine the Heimlich."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
