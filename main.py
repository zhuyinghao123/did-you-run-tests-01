"""The Funniest 'Did You Run the Tests?' Excuse: a program that writes one text to /output/entry.txt.

The competition's harness runs this program in a sandbox; it writes the
entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
and also prints it to stdout.
"""

import os

SENTENCE = "Define 'run' — I ran all 400 tests in my head, 399 passed, and the one that failed was the one that mattered."

# The gate allows 1 to 140 characters; fail loudly instead of shipping an
# entry the judge would list as invalid.
MAX_CHARS = 140


def emit(text: str, out_dir: str) -> str:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt and print it.

    One code path for both outputs, so the printed line and the judged
    file can never drift apart. Returns the path written.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    return path


def main() -> None:
    if not 1 <= len(SENTENCE) <= MAX_CHARS:
        raise ValueError(f"entry is {len(SENTENCE)} characters, gate allows 1-{MAX_CHARS}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    emit(SENTENCE, out_dir)


if __name__ == "__main__":
    main()
