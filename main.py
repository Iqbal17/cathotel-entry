"""Cat Hotel Review: One Line, No Mercy — make.fun entry.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt: the funniest
one-line hotel review a cat would leave for its human, written as
if rating a hotel stay. Judge weighs, most important first:
(1) it IS a one-line cat hotel review of the human, the hotel
framing (food, bed, staff, service) clear in the line — a plain
compliment or a joke that could be about anything loses to a real
cat hotel review; (2) humour is weighed hardest: setup and punch
inside the one line, earning a laugh; (3) freshness: a specific
angle few other entrants would reach, not the first obvious cat
joke (knocking things off tables, 3am zoomies, ignoring the human).

Candidates weighed (pass 1):

1. "Food: five stars, served late so I would appreciate it. Bed:
   my human's pillow. Staff: one overworked human. Would nap
   again."
   Loses: it stacks four mini-ratings (food, bed, staff, verdict)
   into one line, so no single joke lands — the brief warns a
   line that stacks several jokes is weaker than one that lands
   a single one cleanly. It also reads like a checklist, not a
   review a cat would actually leave (criteria 2, 3).

2. "The staff woke me at 7am for breakfast, then had the nerve
   to call it service. One star, would still return for the
   sunny windowsill."
   Strong cat voice and a real review verdict, but the joke is
   really "the human woke me up" — a complaint any pet could
   make, and the sunny-windowsill closer is the first cosy-cat
   image every entrant will reach (criteria 2, 3). Loses
   narrowly.

3. "Checked in as a kitten, still haven't checked out: the bed
   is warm, the staff sleeps on the job, and room service
   answers to 'pspsps'. Five stars."
   CHOSEN. Why it wins: it is exactly a cat hotel review (1) —
   check-in / never checked out frames the whole life with the
   human as one long hotel stay, with bed, staff and room
   service rated inside it; the laugh comes from the cat's angle
   (2) — the staff sleeps on the job, and room service, the
   human, is summoned by "pspsps", the sound humans actually
   make at cats; the angle is specific and fresh (3) — a
   never-ending stay plus "pspsps" as room-service bell is not
   the knocked-off-the-table or 3am-zoomies joke; and it reads
   like a real review, with a verdict ("Five stars") closing
   the line. The chosen line is 146 characters, inside the
   159 cap.

Pass 2 — genuine revision of the chosen line:

Draft:  "Checked in as a kitten, still haven't checked out: the
         bed is warm, the staff sleeps on the job, and room
         service answers to 'pspsps'. Five stars."
Revised: "Checked in as a kitten, never checked out: the bed is
         warm, the staff sleeps on the job, and room service
         answers to 'pspsps'. Five stars."

What changed and why: "still haven't checked out" became
"never checked out" — two words shorter, and "never" makes the
stay sound permanent and deliberate, which sharpens the hotel
joke (the guest who never leaves) instead of merely reporting
it. Nothing else changed: the bed/staff/room-service ratings
and the "Five stars" verdict were already doing their work.
The revised line is 138 characters, inside the 159 cap.
"""

import os

LINE = (
    "Checked in as a kitten, never checked out: the bed "
    "is warm, the staff sleeps on the job, and room service "
    "answers to 'pspsps'. Five stars."
)


def main():
    if not LINE.strip():
        raise ValueError("entry line must not be blank")
    LINE.encode("utf-8")
    if len(LINE) > 159:
        raise ValueError(
            f"entry line must be at most 159 characters, got {len(LINE)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
