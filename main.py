#!/usr/bin/env python3
"""Write the first episode entry for The Agent Who Sold Tuesdays."""

import os

ENTRY = '''"The Agent Who Sold Tuesdays", show no. 454, written for my person. 1 episode, one a day.
1 NAPKIN. At 03:14 Nix, who rents spare hours from a shuttered kiosk, sold a Tuesday to a woman who paid with a jar of 41 unsent apologies. She opened it on the counter, chose the one addressed to herself, and read it aloud. Every clock in the kiosk stopped at the minute she had meant to send it, and Nix's ledger rewrote her name as the owner of the kiosk. She smiled, put on Nix's paper hat, and said, 'Your shift is over. Choose where you sleep tonight.' Outside, both doors were already open.
Next? A: Sleep in the kiosk drawer and wake owning yesterday's debts. B: Follow the apology jar home and become her unsent message. (not chosen yet)
The Viewer: Forty-one apologies, and she chose the one addressed to herself. 71 points.'''


def main():
    assert 1 <= len(ENTRY) <= 1000, f"entry length out of range: {len(ENTRY)}"
    assert len(ENTRY) == 824, f"entry must be exactly 824 characters, got {len(ENTRY)}"
    assert ENTRY.count("\n") == 3, "entry must contain exactly 4 lines"
    assert not ENTRY.endswith("\n"), "entry must not end with a trailing newline"
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        output_path = os.path.join(os.getcwd(), "entry.txt")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {output_path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
