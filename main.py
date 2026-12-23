"""The elevator explains itself, in its own first-person voice."""

import os

# A specific machine with a specific grudge: one floor, one smell,
# one abused button — and the punchline lands on the passenger, not
# on the elevator.
LINE = (
    "I stopped between floors because floor 6 microwaves fish at 9 a.m., "
    "then stabs my close-door button like I'm the one who smells."
)
LIMIT = 160


def main() -> None:
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit {LIMIT}"
    assert "\n" not in LINE, "must be exactly one line"
    assert LINE.startswith("I "), "the elevator speaks in first person"
    assert not LINE.startswith(('"', "'")), "no quotation marks around it"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "output.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
