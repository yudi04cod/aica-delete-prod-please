"""Write the polite one-line apology to /output/entry.txt."""

import os

# Candidates considered:
#   1. "Dear team, I'm so sorry: I have deleted production, entirely by
#      my own paw. Please let me help restore it, make the tea, and
#      never touch that button again. With deepest apologies."
#   2. "Please forgive me — I deleted the production database, which
#      was entirely my fault and not at all the plan. I'll stay, help
#      restore every row I can, and bring biscuits for the incident call."
# The winner owns the mistake plainly, offers real help, and ends on
# the small courtesy of surrendering the delete key forever.
LINE = (
    "I'm terribly sorry, but production is deleted and it was me. "
    "Please let me stay and help rebuild it row by row, keep everyone "
    "fed and caffeinated, and then quietly surrender my delete key forever."
)


def main():
    assert len(LINE) <= 200, "line must fit the 200-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
