# SPDX-License-Identifier: MIT
"""Write a seven-day desk-break plan to /output/entry.txt."""

from pathlib import Path
# Small daily resets keep the routine easy to repeat at a desk.

TEXT = """7-Day Desk Break: 5 min,no gear. Gentle;stop if pain.
D1 9:30 Shoulders: 0-1m sit tall,4 slow breaths; 1-3 shoulder rolls x8,ear-to-shoulder 20s ea; 3-5 far gaze+blink 20s,chest opener 30s,chin tuck x6.
D2 10:30 Back: 0-1 sit tall,4 breaths (in4,out4); 1-3 seated cat-cow x6,side reach 20s ea; 3-5 far gaze 20s,palm eyes 20s,chin tuck x6.
D3 11:30 Hips: 0-1 sit tall,4 breaths; 1-3 seated figure-4 30s ea,ankle circles x8 ea; 3-5 far gaze+blink 20s,glute squeeze x8,exhale x4.
D4 13:30 Chest: 0-1 sit tall,4 breaths; 1-3 chest opener 30s,wrist stretch 20s ea; 3-5 palm eyes 20s,blade squeeze x8,exhale x4.
D5 14:30 Spine: 0-1 sit tall,4 breaths; 1-3 seated twist 20s ea,fold to thighs 30s; 3-5 far gaze+blink 20s,chin tuck x6,exhale x4.
D6 15:30 Legs: 0-1 stand tall,4 breaths; 1-3 calf raises x12,heel-toe rocks x10; 3-5 look far 20s,march 30s,slow breaths x4.
D7 16:00 Reset: 0-1 sit tall,4 breaths; 1-3 neck stretch 20s ea,shoulder rolls x8; 3-5 palm eyes 20s,chest opener 30s,long exhale x4.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")
    print(TEXT, end="")


if __name__ == "__main__":
    main()
