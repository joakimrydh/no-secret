"""CLI for no-secret."""

from __future__ import annotations

import argparse
import re
from typing import Sequence

SECRETS_REGEX = re.compile(
    r".*(pass|password|pwd)\s*=?\s*[\"'].+[\"'](?!\s*(?#|//).*not-a-secret.*)",
    flags=re.IGNORECASE
)

def has_secret(filename: str) -> bool:
    """Checks file for secrets or passwords - ish"""

    with open(filename, 'r') as f:
        lines = [l.rstrip() for l in f]

    secret_found = False
    for i, line in enumerate(lines, start = 1):
        if (m := SECRETS_REGEX.search(line)) is not None:
            print(f'{filename}:{i}: Possible secret: {m.group(0)}')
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

    # This needs to be a list comprehension as we want to test all files.
    # Otherwise any() will lazily stop on the first hit.
    has_secrets = [has_secret(f) for f in args.files]
    if any(has_secrets):
        print('Remove secrets or add a comment with "not-a-secret" where applicable.')
        return 1

    return 0


if __name__ == '__main__':
    raise SystemExit(main())
