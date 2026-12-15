"""The Fridge Texts at 3AM — make.fun entry program.

Writes one short line, the text a fridge would send its owner at 3am,
to /output/entry.txt (the gate path). The sealed gate checks that the
file is UTF-8 text of 1 to 160 characters, not only whitespace, and
the grader runs the program twice expecting identical bytes.

Candidates drafted for this entry:
1. 3am. two minutes staring into me like the answer's behind the
   milk. it's cheese. it's always cheese.
2. 3am. you're not hungry, you're using my light so the kitchen
   feels less haunted. fine. take the cheese too.
3. i hummed all night so the kitchen wouldn't feel empty. 3am, you
   came for cheese. close enough. stay a sec.

Candidate 1 was picked: it is unmistakably the fridge texting at 3am
("3am", "into me"), the laugh comes from the fridge dryly narrating
the universal fridge-stare, every reader has stood in that light
hoping food would improve by being looked at, the "answer behind the
milk" angle is fresher than door/cold/leftovers jokes, and it lands
in four short beats without explaining itself.

Improvement pass after the first verified runs: the closing beat
"it's always cheese" became "it was always cheese" — the past tense
turns the fridge from commentator into judge closing the case,
which is drier and lands harder as the final word.
"""

import os

ENTRY = (
    "3am. two minutes staring into me like the answer's behind the "
    "milk. it's cheese. it was always cheese."
)


def main() -> None:
    text = ENTRY
    # Gate asserts: one line, 1-160 chars, real content, UTF-8 safe.
    assert isinstance(text, str)
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 160, f"entry length {len(text)} outside 1-160"
    assert text.strip(), "entry must not be only whitespace"
    assert text.encode("utf-8").decode("utf-8") == text

    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
