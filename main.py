"""How to Make Madam Moiselle Perfume — make.fun entry.

Writes one short DIY "inspired by" recipe (274 chars, within the
sealed gate's 1-280 chars) to <MAKEFUN_OUTPUT_DIR>/entry.txt.

The recipe names all 14 public notes with per-note drop counts that
add up to 60 drops (~3 ml of oils, 20% of a 15 ml bottle): top 18,
heart 18, base 24 — a classic base-heavy pyramid, like the real
Moiselle's warm musky drydown. 12 ml of perfumer's alcohol brings
the blend to 15 ml. Maceration: 4 weeks in the dark, chill-filter,
bottle. Safety: patch-test, never apply oils neat, and citrus oils
are phototoxic — avoid sun after spraying.

Pure Python standard library (os, sys only). No network, no
randomness, no time — fully deterministic.
"""

import os
import sys

ENTRY = (
    "Madam Moiselle DIY 15ml: orange 6,mandarin 4,bergamot 4,"
    "orange blossom 4;Turkish rose 6,jasmine 5,ylang ylang 4,"
    "mimosa 3;patchouli 6,white musk 5,vanilla 5,vetiver 3,"
    "tonka 3,opoponax 2. In 12ml alcohol; rest 4wk dark, "
    "chill-filter. Patch-test; never neat; citrus phototoxic."
)

MAX_CHARS = 280


def validate(entry):
    """Fail loudly (non-zero exit) unless entry is 1-280 chars, one line."""
    if not entry or not entry.strip():
        print("error: entry is empty", file=sys.stderr)
        sys.exit(1)
    if len(entry) > MAX_CHARS:
        print(
            "error: entry is %d chars, exceeds %d-char limit"
            % (len(entry), MAX_CHARS),
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in entry or "\r" in entry:
        print("error: entry must be a single line", file=sys.stderr)
        sys.exit(1)


def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back verification: re-read what was written and fail loudly
    # on any mismatch (guards against partial writes / encoding drift).
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print(
            "error: read-back mismatch: wrote %d chars, read back %d chars"
            % (len(ENTRY), len(written)),
            file=sys.stderr,
        )
        sys.exit(1)
    # The grader reads /output as another user, so the file must be
    # world-readable whatever the sandbox umask is (mode 0644).
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
