"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction line to /output/entry.txt (or the path
given by ENTRY_OUTPUT / OUTPUT_DIR / MAKEFUN_OUTPUT_DIR).
Standard library only.
"""

import os

ENTRY = (
    "In 2027, AI agents will cause the first on-chain bank run: "
    "a swarm of agents will drain a DeFi lending pool in minutes "
    "after one model flags its collateral as worthless."
)


def resolve_output_path():
    """Resolve the output file path from the environment, else default."""
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


def validate_entry(text):
    """Gate check: UTF-8, 1-200 chars, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 200:
        raise ValueError("entry exceeds 200 characters: %d" % len(text))
    text.encode("utf-8")
    return text


def main():
    validate_entry(ENTRY)
    path = resolve_output_path()
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Fallback: write next to this script if the target dir is unusable.
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
