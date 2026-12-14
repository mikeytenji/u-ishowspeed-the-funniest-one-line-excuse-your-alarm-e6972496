import os
import sys

ENTRY = "New You set me for 7. Old You murders him with the snooze button daily. Today I skipped the funeral."


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if len(text) < 1 or len(text) > 200:
        raise ValueError("entry length " + str(len(text)) + " is outside 1 to 200 characters")
    if text.strip() == "":
        raise ValueError("entry must not be whitespace only")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    for ch in text:
        code = ord(ch)
        if code == 10 or code == 13:
            raise ValueError("entry must be a single line")
        if code < 32 or code == 127:
            raise ValueError("entry must not contain control characters")
    encoded = text.encode("utf-8")
    if len(encoded.decode("utf-8")) != len(text):
        raise ValueError("entry must round-trip as UTF-8")
    return text


def output_path():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isabs(raw):
        base = raw
    else:
        repo_dir = os.path.dirname(os.path.abspath(__file__))
        base = os.path.join(repo_dir, raw)
    return os.path.join(base, "entry.txt")


def main():
    line = validate(ENTRY)
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(line.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
