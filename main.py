"""Sorry About the API Bill (u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac).

Writes one 19-word message to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python 3.13, standard library only.
The text is fixed, so repeated runs are byte-identical.
"""
import os

ENTRY = (
    "Morning. I burned the month's API budget overnight. "
    "I learned nothing. From now on, I only reply in haiku."
)


def main():
    # Gate: 1-140 characters, not only whitespace, single line, max 20 words.
    assert 1 <= len(ENTRY) <= 140 and ENTRY.strip() and "\n" not in ENTRY
    assert len(ENTRY.split()) <= 20
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY  # verify what the grader will read


if __name__ == "__main__":
    main()
