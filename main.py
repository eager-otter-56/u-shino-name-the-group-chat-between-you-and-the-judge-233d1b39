#!/usr/bin/env python3
"""Write the group chat name entry for 'Name the Group Chat Between You and the Judge AI'.

The entry is one short group chat name for the chat between the author and
the make.fun judge AI. It is written to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output).
"""

import os

ENTRY = "Me, the Judge & My Rent Money"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 140, "gate: entry must be 1-140 characters"
    assert text.strip() == text and text.strip(), "gate: non-blank single line"
    assert "\n" not in text, "gate: single line only"
    # The name is a real group-chat title shape ("Me, X & Y") for the chat
    # with the scoring AI: the judge holds the rent money.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "readback mismatch"


if __name__ == "__main__":
    main()
