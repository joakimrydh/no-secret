"""CLI for no-secret."""

from __future__ import annotations

import argparse
import re
from typing import Sequence

SECRETS_REGEX = re.compile(
    r"(pass|password|pwd|secret|key)\s*?=?\s*?[\"'].+?[\"']\s*[#|//]?(?!.*not-a-secret.*)",
    flags=re.IGNORECASE
)
password = "password123"

def has_secret(filename: str) -> bool:
    """Checks file for secrets or passwords - ish"""

    with open(filename, 'r') as f:
        lines = [l.rstrip() for l in f]

    secret_found = False
    for i, line in enumerate(lines, start = 1):
        if (m := SECRETS_REGEX.search(line)) is not None:
            print(f'Possible secret ({m.group(0)}) found in {filename}:{i}')
            secret_found = True

    return secret_found

def main(argv: Sequence[str] | None = None) -> int:
    """Script for checking if files might contain a secret or password."""

    parser = argparse.ArgumentParser()
    parser.add_argument(
        'files',
        nargs='*',
        help='Files to process.',
    )

    args = parser.parse_args(argv)

    print(args.files)

    return int(any(has_secret(f) for f in args.files))


if __name__ == '__main__':
    raise SystemExit(main())
