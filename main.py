import os

ENTRY = (
    "I watched you send Mum $300 'for groceries' at 8:04; by 8:19 Dad had "
    "a karaoke mic, I'm down to $2.31, and he's still rehearsing love "
    "songs through our wall."
)
MAX_CHARS = 200


def validate_entry(text):
    if not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds 200 characters")
    return text


def entry_stats(text):
    return {"chars": len(text), "bytes": len(text.encode("utf-8"))}


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def main():
    text = validate_entry(ENTRY)
    stats = entry_stats(text)
    assert stats["chars"] <= MAX_CHARS and stats["bytes"] >= stats["chars"]
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
