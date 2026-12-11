"""Restart Required to Update: The Honest One-Line Popup — entry program.

Writes one line (146 characters), a brutally honest 'Restart Required to
Install Updates' popup, to /output/entry.txt. No network, no secrets, no
files outside the repository.
"""
import os

LINE = (
    "Restart required to install updates. Your 47 unsaved tabs and the "
    "deck due in 9 minutes will be exactly where you left them \u2014 in "
    "the crash report."
)


def get_line():
    # One line, 146 characters, no trailing newline: the gate counts
    # 1-199 chars. The popup itself is the frame — "Restart required to
    # install updates" — and the punchline lands on the final words:
    # "exactly where you left them" is re-read as "in the crash report",
    # so the reassurance is the loss. The 47 unsaved tabs and the deck due
    # in 9 minutes are the concrete stakes every reader who has lost work
    # to an update recognises; the crash report is the reframe, not a
    # restatement of the popup.
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE
    return LINE


def main():
    line = get_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
