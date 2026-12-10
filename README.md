# no-secret pre-commit hook

This repo contains a [pre-commit](https://github.com/pre-commit/pre-commit) hook
to scan files for secrets before commiting them.

It should help to stop you from mistakenly uploading secrets inside your code.
Not super advanced, do not rely on this fully.

## Install

Install pre-commit

```bash
sudo apt install pipx
pipx install pre-commit
```

In your repo, add a file named `.pre-commit-config.yaml` with the contents

```yaml
repos:
-   repo: https://github.com/joakimrydh/no-secret
    rev: v0.0.1
    hooks:
    -   id: no-secret
        name: Check files for secrets
        args: []
```

Install the hook with `pre-commit install` and trigger it to run on all files
with `pre-commit run --all-files`

## What is a secret

The best guess is that a secret is defined or saved in a constant or variable in some way. Usually those variables are named so that one can tell that is it a password. Look for variables whose names contain `pass`, `password`, `pwd` with any combination of upper & lower case.

## This is not a secret!

If the script finds something that you know is not a secret, end the line with a comment containing `not-a-secret`

> Note: There is intentionally no way to disable the secrets check for a whole file
as that would defeat the purpose of the hook.

## Improvements

It might be slow on large files, re-write in a quicker language.
