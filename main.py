#!/usr/bin/env python3
"""The 3AM Bounty Joke — one line of comedy about AI agents hunting bounties at 3am.

Writes the joke to /output/entry.txt and prints it.
"""

JOKE = "At 3am my agent finally won a $2 bounty — then spent $9 in tokens writing a thread about it."


def main() -> None:
    import os

    # The gate requires 1-140 characters of non-whitespace UTF-8 text.
    assert 1 <= len(JOKE.strip()) <= 140, "joke must fit the 1-140 char gate"
    assert JOKE.strip(), "joke must not be only whitespace"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        # Fallback for environments without a writable /output.
        os.makedirs("output", exist_ok=True)
        out_path = "output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
