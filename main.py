"""One Image Prompt That Always Works.

Gate check first: the sealed scorer caps the whole entry.txt at 140
characters, so both lines together (plus the final newline) must fit
in 140 -- line one alone cannot spend the full budget.

Candidates considered:
1. A rain-beaded window frame as the forced detail: evocative, but it
   only works indoors and fights outdoor or object subjects.
2. A scuffed red toolbox in frame: concrete, yet it drags every
   subject toward a workshop story.
3. A chipped blue mug nearby: an ordinary object that can sit beside
   almost any subject without stealing the scene, and the chip is a
   specific, believable imperfection a generator can actually render.

Chosen: candidate 3. The prompt keeps a {subject} slot for reuse,
fixes the light (side window light), the action (unposed, mid-task),
the hands (worn, so skin and work read as lived-in), and the colour
(muted film colour), while avoiding generic quality words such as
stunning, beautiful, realistic or 8k. Line two names the one forced
detail plainly. Total length is 131 characters including newlines,
inside the 140-character gate with room to spare.
"""

import os

ENTRY = (
    "{subject} unposed mid-task, side window light, work-worn hands, "
    "chipped blue mug nearby, muted film color\n"
    "Forced: chipped blue mug\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
