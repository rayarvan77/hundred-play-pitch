#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes a four-line pitch for an original game to entry.txt and enforces
the brief's gate with asserts: exactly four lines, at most 120 words and
at most 800 characters, plain UTF-8 text.

Stdlib only, deterministic, no network.
"""

import os

PITCH = (
    "Name: The Morning Physics Quit\n"
    "Hook: Every morning one law of physics breaks in your small town, and you are the only repair technician who can fix it before sunset.\n"
    "Core loop: In the first 30 seconds you read today's broken law on your work order, grab the one tool that still works, and sprint across a tilting street to stop a runaway piano.\n"
    "Why replay: Each run breaks a different law - gravity, friction, time, sound - so the same streets play like a new game, and your best fix-time becomes the score to beat.\n"
)


def main() -> None:
    text = PITCH
    lines = text.splitlines()
    assert len(lines) == 4, f"expected exactly 4 lines, got {len(lines)}"
    assert all(line.strip() for line in lines), "no line may be blank"
    labels = ["Name:", "Hook:", "Core loop:", "Why replay:"]
    for line, label in zip(lines, labels):
        assert line.startswith(label), f"line should start with {label!r}: {line!r}"
    # The hook must be one sentence: exactly one sentence-ending mark.
    hook = lines[1][len("Hook:"):].strip()
    assert sum(hook.count(m) for m in ".!?") == 1, "hook must be one sentence"
    assert text.strip(), "entry must not be only whitespace"
    words = text.split()
    assert len(words) <= 120, f"too many words: {len(words)}"
    assert len(text) <= 800, f"too many characters: {len(text)}"
    assert text.endswith("\n"), "entry should end with a newline"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {path}: {len(lines)} lines, {len(words)} words, {len(text)} chars")


if __name__ == "__main__":
    main()
