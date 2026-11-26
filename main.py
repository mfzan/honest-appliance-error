"""Write the entry for make.fun: The Funniest Honest Appliance Error.

The entry is a single line (at most 200 characters): the funniest honest
error message an appliance could show. The program writes that line to
/output/entry.txt, then reads it back and validates it.
"""

import os
import re
import stat

# Twist (one sentence): the washing machine files a formal complaint about
# the human's usage, in deadpan error-code register -- the fault itself
# (a spin cycle that cannot run because the drum holds a phone charger
# among the laundry) is the joke, not a bolted-on pun.
# Appliance: washing machine (fresh -- not the vacuum-sock / toaster repeats).
# Line is 154 characters: error code + flat inventory of the load + the
# machine's formal objection, ending in a plain instruction.
ENTRY_LINE = (
    "ERROR E41: Spin cycle declined. Contents: one sock, four coins, "
    "one phone charger. I am a washing machine, not a lost-property "
    "office. Remove the charger."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)

    # Read back and validate: UTF-8, 1-200 chars, single line, not blank.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    assert text.endswith("\n") and not text.endswith("\n\n"), (
        "file must end with exactly one newline"
    )
    assert "\r" not in text, "file must use LF line endings only"
    lines = text.splitlines()
    assert len(lines) == 1, f"expected exactly one line, got {len(lines)}"
    line = lines[0]
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, must be 1-200"
    assert line.strip(), "line must not be only whitespace"
    assert line == line.strip(), "line must not have leading/trailing space"
    assert re.match(r"^ERROR E\d+: .+", line), (
        "line must match the error-code pattern 'ERROR E<digits>: ...'"
    )
    assert line.startswith("ERROR "), "line must open with an error code"
    assert all(ord(ch) >= 0x20 for ch in line), "line must hold no control chars"
    assert line == ENTRY_LINE, "written line differs from ENTRY_LINE"
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    assert mode == 0o644, f"output file mode is {oct(mode)}, must be 0644"
    print(f"wrote {OUTPUT_PATH}: {len(line)} chars")


if __name__ == "__main__":
    main()
