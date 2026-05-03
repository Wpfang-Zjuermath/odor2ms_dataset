import json
from pathlib import Path


def load_jsonl(path: str):
    with Path(path).open("r", encoding="utf-8") as f:
        return [json.loads(line) for line in f]


if __name__ == "__main__":
    rows = load_jsonl("data/train.jsonl")
    print(f"loaded {len(rows)} rows")
    print(rows[0].keys())
