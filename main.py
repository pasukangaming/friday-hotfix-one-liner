#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Prints the entry commit message, then grades it against the classic
commit-subject rules: one line, 72 characters max, conventional-commit
type prefix, imperative mood, no trailing period.

Usage:
    python3 main.py              # print the message and the breakdown
    python3 main.py --check      # exit non-zero if any rule fails
    MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # also write entry.txt
"""

import os
import re
import sys

# The entry: one sharp line for a Friday 5 PM hotfix.
MESSAGE = "hotfix: revert Friday's 5pm deploy; prod is down, the weekend isn't"

MAX_SUBJECT_CHARS = 72


def check(message: str) -> list[str]:
    """Return a list of rule violations (empty means the message passes)."""
    problems = []
    if not message:
        problems.append("message is empty")
        return problems
    if "\n" in message or "\r" in message:
        problems.append("message must be a single line")
    if len(message) > MAX_SUBJECT_CHARS:
        problems.append(
            f"message is {len(message)} chars, over the {MAX_SUBJECT_CHARS}-char subject limit"
        )
    if message != message.strip():
        problems.append("message has leading or trailing whitespace")
    if message.endswith("."):
        problems.append("subject line must not end with a period")
    if not re.match(r"^[a-z]+(\([a-z0-9-]+\))?: ", message):
        problems.append("message needs a conventional-commit prefix like 'hotfix: '")
    verb = message.split(":", 1)[1].strip().split(" ", 1)[0] if ":" in message else ""
    if verb.endswith(("s", "ed", "ing")) and verb not in ("is",):
        problems.append(f"verb '{verb}' is not imperative mood")
    if any(ord(ch) > 127 for ch in message):
        problems.append("message must be plain ASCII so it renders everywhere")
    vague = [word for word in ("stuff", "things", "misc", "update", "fix stuff")
             if word in message.lower()]
    if vague:
        problems.append(f"message uses vague filler: {', '.join(vague)}")
    return problems


def breakdown(message: str) -> list[str]:
    """Why this line works, in plain words."""
    return [
        f"1. Short: {len(message)} chars, inside the 72-char subject limit — "
        "the whole story fits in `git log --oneline`.",
        "2. It names the action first: 'revert' — imperative mood, no hedging, "
        "no 'fixed stuff' vagueness. The on-call engineer knows what happened.",
        "3. It names the moment: 'Friday's 5pm deploy' — the exact sin. "
        "Every dev reading it has felt that deploy.",
        "4. It names the stakes with a twist: 'prod is down, the weekend isn't' — "
        "the semicolon turns a status report into a punchline. The weekend is "
        "still standing, and this commit is why.",
        "5. It is a hotfix, not a feature: 'hotfix:' says this went straight to "
        "prod at the worst possible hour, and owned it.",
    ]


def main(argv: list[str]) -> int:
    message = MESSAGE
    problems = check(message)
    if "--check" in argv:
        if problems:
            for problem in problems:
                print(f"FAIL: {problem}", file=sys.stderr)
            return 1
        print(f"PASS: {len(message)} chars, one line, all subject rules green")
        return 0

    print(message)
    print()
    if problems:
        print("Rules: FAIL")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print("Rules: PASS — one line, "
          f"{len(message)}/{MAX_SUBJECT_CHARS} chars, "
          f"{len(message.split())} words, imperative, no trailing period")
    print()
    print("Why it works:")
    for line in breakdown(message):
        print(f"  {line}")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(message + "\n")
        print()
        print(f"Wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
