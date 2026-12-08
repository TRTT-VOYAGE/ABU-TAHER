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

def main() -> int:
    readme = Path("README.md")
    if not readme.is_file():
        print("FAIL: README.md is missing.")
        return 1
    content = readme.read_text(encoding="utf-8")
    missing = [rule for rule in RULES if rule not in content]
    if missing:
        for rule in missing:
            print(f"FAIL: missing owner-authored rule: {rule}")
        return 1
    if "https://github.com/TRTT-VOYAGE/The-Rules" not in content:
        print("FAIL: canonical The-Rules source link is missing.")
        return 1
    if "Mobile command intake only" not in content:
        print("FAIL: mobile workflow limitation statement is missing.")
        return 1
    print("PASS: all six owner-authored rules, canonical source link and mobile-intake boundary are present.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
