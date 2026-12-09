# no-secret pre-commit hook

This repo contains a [pre-commit](https://github.com/pre-commit/pre-commit) hook
to scan files for secrets before commiting them.

It should stop you from mistakenly uploading secrets inside your code.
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
  - repo: https://github.com/joakimrydh/no-secret
    rev: v0.0.1
    hooks:
    - id: no-secret
      name: Check files for secrets
      args: []
```

Install the hook with `pre-commit install` and trigger it to run on all files
with `pre-commit run --all-files`
