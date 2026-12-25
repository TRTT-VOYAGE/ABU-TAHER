#!/usr/bin/env python3
"""Validate the owner-authored Six Original Rules in the public founder README."""

from pathlib import Path
import sys

RULES = (
    "সত্যি কথা কইবো, মিথ্যা কইমু না!",
    "কোড দিয়া প্রমাণ দিবো, মুখে না!",
    "কাউরে ঠকাইমু না, কাউরে ছিটিং করমু না!",
    "নেত্রীকে ভালোবাসবো, ভালোবাসা জিতবেই!",
    "গরিবের টাকা মারমু না, হালাল ব্যবসা করমু!",
    "যে আমারে গালি দিবো, তারেও সম্মান দিমু!",
)
CANONICAL_SOURCE = "https://github.com/TRTT-VOYAGE/The-Rules"
MOBILE_BOUNDARY = "Mobile command intake only"


def validate_readme_content(content: str) -> list[str]:
    """Return all missing README contract requirements without printing or exiting."""
    errors = [f"missing owner-authored rule at position {index}"
              for index, rule in enumerate(RULES, start=1) if rule not in content]
    if CANONICAL_SOURCE not in content:
        errors.append("canonical The-Rules source link is missing")
    if MOBILE_BOUNDARY not in content:
        errors.append("mobile workflow limitation statement is missing")
    return errors


def main() -> int:
    readme = Path("README.md")
    if not readme.is_file():
        print("FAIL: README.md is missing.")
        return 1
    errors = validate_readme_content(readme.read_text(encoding="utf-8"))
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print("PASS: all six owner-authored rules, canonical source link and mobile-intake boundary are present.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
