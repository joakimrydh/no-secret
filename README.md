# no-secret pre-commit hook

This repo contains a [pre-commit](https://github.com/pre-commit/pre-commit) hook to scan
files for secrets before commiting them.

It should help to stop you from mistakenly uploading secrets inside your code.
Not super advanced, do not rely on this fully.

## What is a secret

The best guess is that a secret is defined or saved in a constant or variable in some
way. Usually those variables are named so that one can tell that it is a password. Look
for variables whose names contain `pass`, `password` or `pwd` -  with any combination of
upper & lower case.

## Install

Install pre-commit

```shell
sudo apt install pipx
pipx install pre-commit
```

In your repo, add a file named `.pre-commit-config.yaml` with the contents

```yaml
repos:
-   repo: https://github.com/joakimrydh/no-secret
    rev: v0.0.2
    hooks:
    -   id: no-secret
        name: Check files for secrets
```

Install the hook with `pre-commit install` and trigger it to run on all files
with `pre-commit run --all-files`

## Output

If a match is found for any of the keywords, the hook will report failure to
`pre-commit` and print the offending filename and line where the problem is found.

Example output:

```shell
Check files for secrets..................................................Failed
- hook id: no-secret
- exit code: 1

my_file_with_passwords.py:1: Possible secret: pass = "SuperSecretPassword1!"
wifi.c:8: Possible secret: #define WIFI_PASSWORD       "1234"
Remove secrets or add a comment with "not-a-secret" where applicable.
```

## This is not a secret!

If the hook finds something that you know is not a secret, end the offending  line with
a comment containing `not-a-secret`.

> Note: There is intentionally no way to disable the secrets check for a whole file as
that would defeat the purpose of the hook.

## Improvements

It might be slow on large files, re-write in a quicker language.

Currently files with endings `.c`, `.cpp`, `.ino` and `.py` are searched. More to come as
the need arrises.
