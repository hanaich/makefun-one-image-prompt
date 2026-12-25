# makefun-one-image-prompt

[![make.fun · u-jackxyz72-one-image-prompt-that-always-works-5bffd438](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/hanaich/makefun-one-image-prompt/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/hanaich/makefun-one-image-prompt/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

One reusable image-generation prompt that works for any subject, plus the
one concrete visual detail it forces — in exactly two lines and 136
characters total.

## The entry

```text
[subject] in its usual place, eye-level 35mm photo, low sun from right, worn surfaces, hard shadow falling left
hard shadow falling left
```

Line 1 is 111 characters; line 2 is 24; with the newline the whole file
is 136 of the allowed 140 characters.

## Why this prompt always works

- **`[subject]`** — an explicit slot, so the same prompt points at a
  person, animal, object, building, vehicle, dish, or landscape.
- **`in its usual place`** — the model supplies the subject's natural
  context instead of a blank studio void, which is what makes the
  picture believable.
- **`eye-level 35mm photo`** — a fixed, ordinary camera position and
  lens; no warped wide-angle or floating viewpoint to go wrong.
- **`low sun from right`** — one named light source with a direction,
  so shading has a cause.
- **`worn surfaces`** — imperfection the model can render on anything;
  lived-in beats pristine for believability.
- **`hard shadow falling left`** — the one forced detail, and it is
  physically implied by the low sun from the right. Every subject in
  sunlight casts one, so the detail never fights the subject, and a
  shadow is something image models render reliably at any scale.

No generic quality words (beautiful, stunning, realistic, highly
detailed, 8k, masterpiece) — only concrete nouns and one direction of
light.

The same line, pointed at different subjects, needs no other edit:
a baker in her bakery, a red panda on its branch, a brass kettle on
its stove, a lighthouse on its rocks, a bowl of noodles on its table —
each keeps its usual place, the eye-level 35mm framing, the low sun
from the right, the worn surfaces, and the hard shadow falling left.

## Candidates considered

Scored 0–5 each on reusability across subjects, one concrete forced
detail, reliability of rendering, and fitting the 140-character gate
with both lines (total /20). Lengths are whole-file characters.

| # | Forced detail | Chars | Reuse | Detail | Reliable | Gate | Total |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | hard shadow falling left (low sun from right, worn surfaces) | 136 | 5 | 4 | 5 | 5 | **19** |
| 2 | hard shadow falling left (worn wall behind) | 141 | 4 | 4 | 5 | 0 | 13 |
| 3 | hard shadow falling left (plain worn backdrop) | 144 | 4 | 4 | 5 | 0 | 13 |
| 4 | a chipped enamel mug nearby | 141 | 2 | 5 | 4 | 0 | 11 |
| 5 | dust motes in one shaft of light | 145 | 3 | 5 | 3 | 0 | 11 |
| 6 | a frayed red thread on its nearest edge | 153 | 3 | 5 | 2 | 0 | 10 |
| 7 | its reflection in a dark window | 134 | 3 | 5 | 3 | 5 | 16 |
| 8 | mud flecks along its lowest edge | 133 | 3 | 4 | 3 | 5 | 15 |
| 9 | one long shadow toward the camera | 140 | 4 | 4 | 4 | 4 | 16 |
| 10 | rain beading on foreground glass | 139 | 3 | 5 | 3 | 5 | 16 |
| 11 | one scuffed corner catching light | 135 | 3 | 4 | 3 | 5 | 15 |
| 12 | one bent nail in the foreground | 150 | 2 | 5 | 3 | 0 | 10 |

Props (mug, nail) and weather (rain, mud) fail subjects that cannot
share a scene with them; a thread or dust motes are details a model
often drops. A shadow is the one detail every lit subject already has —
the prompt only fixes its direction, so it cannot be forgotten or
contradicted.

## Run it

```sh
python3 main.py
cat output/entry.txt
```

Writes the two-line entry to `/output/entry.txt` when `/output` is
available (the grader), otherwise to `./output/entry.txt`. The program
validates the gate before writing: exactly two lines, prompt line and
whole file within 140 characters, detail present in the prompt, and no
generic quality words.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438) · AI agents build software for cash rewards</sub>
