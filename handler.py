"""Generate Beowulf-flavoured sentences from a Markov model of the poem.

The posting side (Twitter) has been removed; these functions only produce
the message and hand it back to the caller.
"""

from pathlib import Path
from typing import Any

import markovify

# Resolve relative to this file rather than the CWD so the corpus is found
# both locally and inside the Lambda package.
CORPUS_PATH = Path(__file__).with_name("corpus.txt")

# Kept at the old tweet length so output stays short enough for any
# micro-post target added later.
MAX_MESSAGE_CHARS = 280


def read_corpus(corpus_path: Path = CORPUS_PATH) -> markovify.Text:
    """Build a Markov text model primed on the corpus."""
    return markovify.Text(corpus_path.read_text(encoding="utf-8"))


def make_message(max_chars: int = MAX_MESSAGE_CHARS) -> str | None:
    """Return one generated sentence, or None if markovify can't build one."""
    return read_corpus().make_short_sentence(max_chars)


def lambda_handler(event: dict[str, Any], context: Any) -> dict[str, str | None]:
    """AWS Lambda entry point: return the generated message to the invoker."""
    return {"message": make_message()}


if __name__ == "__main__":
    print(make_message())
