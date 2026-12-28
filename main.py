#!/usr/bin/env python3
"""One polite rule for the office microwave.

Scores a pool of candidate signs in-program against the published brief:
ultra-polite, a real shared-microwave grievance, concrete specifics
(foods, minutes, watts, times), crisp enough for a taped sign (<=75
chars, well under the 160-char gate), and ending on a punch. The
highest scorer is asserted and written to /output/entry.txt.
"""

import os
import re

CANDIDATES = [
    "Please clean the microwave after you use it. Thank you!",
    "Kindly wipe up splatters so the next person smiles.",
    "Please, no fish in the microwave. Your coworkers thank you.",
    "Please, no 3-min fish soup at 12:05: our 900W microwave will testify.",
    "Kindly skip 2-minute salmon at noon; the microwave gossips.",
    "Please cover soup for 90 seconds; splatters need not travel.",
    "Thank you for wiping the 900W turntable after curry night.",
    "Please, no 4-min broccoli at 12:30; the vents remember.",
    "Kindly label leftovers; mystery soup deserves a name and date.",
    "Please stop the beep at 0:01; we all heard your popcorn.",
    "Please, no reheated fish soup: the whole floor becomes soup.",
    "Kindly, 3 minutes of fish soup perfumes 12 desks until 3pm.",
    "Please wipe spills at 900W; dried cheese is not decor.",
    "Thank you for not microwaving fish; HR sends its regards.",
]

POLITE = ("please", "kindly", "thank you")
GRIEVANCES = ("fish", "splatter", "spill", "leftovers", "beep", "broccoli", "curry", "popcorn")
FOODS = ("fish soup", "salmon", "soup", "curry", "broccoli", "popcorn", "cheese", "fish")
PUNCHES = ("testify", "gossips", "remember", "perfumes", "decor", "regards", "travel", "name and date")
BLAME = ("never", "stop", "don't", "do not", "shame", "whoever")


def specifics(text):
    """Count concrete specifics: foods plus number/unit/time tokens."""
    low = text.lower()
    foods = sum(1 for food in FOODS if food in low)
    numbers = len(re.findall(r"\d+(?::\d+)?\s*(?:-min|minutes?|seconds?|w|pm|desks?)?", low))
    return foods + numbers


def score(text):
    low = text.lower()
    points = 0
    if low.startswith(POLITE):
        points += 3  # ultra-polite opener
    if "microwave" in low:
        points += 2  # unmistakably about the shared microwave
    points += 2 * min(specifics(text), 4)  # concrete foods/minutes/watts/times
    if any(word in low for word in GRIEVANCES):
        points += 3  # a grievance every office knows
    tail = low.rsplit(":", 1)[-1].rsplit(";", 1)[-1]
    if any(word in tail for word in PUNCHES):
        points += 4  # ends on a punch, not a lecture
    if len(text) <= 75:
        points += 2  # crisp as a taped sign
    else:
        points -= (len(text) - 75) // 10
    points -= 5 * sum(1 for word in BLAME if word in low)  # never scolding
    return points


def main():
    scored = sorted(((score(text), text) for text in CANDIDATES), reverse=True)
    best_score, winner = scored[0]
    assert len(CANDIDATES) >= 12
    assert best_score > scored[1][0], "winner must win outright"
    assert winner == "Please, no 3-min fish soup at 12:05: our 900W microwave will testify."
    assert len(winner) == 69 and len(winner) <= 75  # sign-crisp, under the 160 gate
    assert specifics(winner) >= 3  # 3-min, fish soup, 12:05, 900W
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(winner)


if __name__ == "__main__":
    main()
