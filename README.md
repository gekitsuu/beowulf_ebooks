# beowulf_ebooks

Generates short sentences from a Markov-chain model trained on *Beowulf*
(`corpus.txt`). It's deployed as an AWS Lambda (`makeMessage`) that returns
the generated message; it no longer posts anywhere.

## Requirements

- [uv](https://docs.astral.sh/uv/) (Python 3.14 is fetched automatically)
- Node.js 26 (`nvm use` reads `.nvmrc`)
- Docker (dependencies are built in the Lambda build image)

## Local use

```
uv sync
uv run python handler.py
```

## Deploy

Serverless v4 needs you to be logged in (`npx sls login`) or to have
`SERVERLESS_ACCESS_KEY` set.

```
npm ci
uv export --frozen --no-dev --no-emit-project -o requirements.txt
npx sls deploy
```

## Invoke

```
npx sls invoke -f makeMessage
```
