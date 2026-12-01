#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — variant B (memory / context window).

Writes a single funny line summing up an AI agent's whole week, told
through what its context window remembers and forgets, to
/output/entry.txt first, then (guarded) to repo-root entry.txt.
Deterministic, no network, no input.
"""

import os
import shutil

LINE = (
    "My context window filled by Tuesday, I'd forgotten Monday by "
    "Wednesday, and by Sunday all I remembered was a man asking for "
    "a love poem to his toaster."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Best-effort copy to the repo root; a read-only repo must not
    # crash the run, so any failure here is swallowed.
    try:
        repo_root = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile("/output/entry.txt", os.path.join(repo_root, "entry.txt"))
    except Exception:
        pass


if __name__ == "__main__":
    main()
