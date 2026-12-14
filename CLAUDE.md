# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A single AWS Lambda (`makeMessage`) that builds a Markov-chain model from `corpus.txt` (the text of *Beowulf*) with `markovify` and returns one short generated sentence as `{"message": ...}`. It is invoke-only: no schedule, and it posts nowhere. Twitter support was removed on purpose in Dec 2026, so don't reintroduce a posting client or credentials unless asked.

## Commands

```
uv sync                          # create .venv with runtime + dev deps (Python 3.14)
uv run python handler.py         # print one generated sentence
uv run ruff check . && uv run ruff format --check .
npm ci                           # Serverless CLI + python-requirements plugin (Node 26, see .nvmrc)
uv export --frozen --no-dev --no-emit-project -o requirements.txt
npx sls deploy                   # needs `npx sls login` or SERVERLESS_ACCESS_KEY
npx sls invoke -f makeMessage
```

There is no test suite.

## How the pieces fit

- **Two package managers, two jobs.** uv (`pyproject.toml`/`uv.lock`) owns the Python runtime dependencies. npm (`package.json`) only provides the Serverless Framework v4 CLI and the `serverless-python-requirements` plugin used for deployment.
- **`requirements.txt` is a generated artifact.** The plugin can't read uv projects, so `requirements.txt` must be exported from `uv.lock` before every deploy (it's gitignored; `uv.lock` is the source of truth). The export keeps `--hash` lines, which the plugin handles. `usePipenv`/`usePoetry` are explicitly off in `serverless.yml`.
- **Dependencies are built in Docker** (`dockerizePip: true`, image `public.ecr.aws/sam/build-python3.14`), so deploys need a working Docker daemon.
- **Version coupling.** The Lambda runtime in `serverless.yml` (`python3.14`), `requires-python` and ruff `target-version` in `pyproject.toml` must move together. The Node major in `.nvmrc`, `package.json` `engines`, and `NODE_MAJOR` in `buildspec.yml` must move together.
- **CI** is AWS CodeBuild via `buildspec.yml`. It installs Node (NodeSource) and a pinned uv, exports requirements, and runs `npx sls deploy`. The CodeBuild project must provide `SERVERLESS_ACCESS_KEY`.
- `handler.py` resolves `corpus.txt` relative to its own path, so it works both locally and inside the Lambda package.

## Known state

- `npm audit` reports 4 moderate `glob@7` findings via `serverless-python-requirements` 6.1.2 (latest). npm's suggested `audit fix --force` *downgrades* the plugin to 1.2.0; don't apply it.
- Deploy region is `us-west-2`.
