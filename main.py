"""Write the late excuse to entry.txt.

The excuse is one line in an employee voice, said to the
boss on arrival. The neighbor's cat slept on the warm
bonnet, and its owner stood guard over the car, so the
commute waited on a sleeping cat that nobody was allowed
to wake.
"""

import os

ENTRY = (
    "Sorry I'm late — the neighbor's cat slept on my "
    "bonnet, and its owner stood guard: waking it "
    "would be cruelty."
)
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 159


def check_gate(text):
    # The contest gate: UTF-8 text of 1 to 159 characters,
    # not only white space, on one line. Fail loudly here
    # rather than write an entry the judge would never see.
    assert 1 <= len(text) <= MAX_CHARS, "entry outside 1-159 gate"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text, "entry must stay on one line"
    text.encode("utf-8")


def write_entry():
    check_gate(ENTRY)
    # The harness runs this program twice and compares the
    # bytes, so the line above is a fixed constant: no
    # clock, no random choice, no input, no network.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_NAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


def main():
    write_entry()


if __name__ == "__main__":
    main()
