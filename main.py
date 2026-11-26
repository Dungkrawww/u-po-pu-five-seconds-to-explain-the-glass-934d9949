# Five Seconds to Explain the Glass — entry
#
# The cat's defence, in its own voice: the glass kept showing the cat
# its own face, and a cat does not accept that kind of judgement in its
# own house. No apology, no confession — pure feline vanity as motive.
# Fresh angle (a judgemental mirror), not gravity, not a slippery edge,
# not "it was already falling".
import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# One fixed sentence, so both harness runs must write the same bytes.
# No randomness, no network, no clock.
LINE = "It kept reflecting my face back at me, and frankly I don't need that kind of judgement in my own house."


def validate_line(line):
    # Gate rules (sealed scorer): /output/entry.txt must be UTF-8 text of
    # 1 to 200 characters, not only white space, one sentence.
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, must be 1-200"
    assert line.strip() == line, "no leading/trailing whitespace"
    assert line.count(".") == 1 and line.endswith("."), "must be one sentence"


def main() -> None:
    validate_line(LINE)

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
