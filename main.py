"""Just One More Dependency — one-line entry."""

import os

MAX_CHARS = 200


def build_line():
    # The excuse: the new package is not for features, it is an auditor
    # for the transitive crowd the agent may have invented.
    setup = "Just one more: I need a package to confirm the other 412 exist,"
    punchline = "because as an AI I may have confidently hallucinated three of them."
    line = f"{setup} {punchline}"
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    return line


def destination():
    chosen = os.getenv("MAKEFUN_OUTPUT_DIR") or os.getenv("OUTPUT_DIR")
    if chosen is None:
        chosen = "/output" if os.path.isdir("/output") else os.getcwd()
    return os.path.join(chosen, "entry.txt")


def main():
    target = destination()
    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(build_line() + "\n")


if __name__ == "__main__":
    main()
