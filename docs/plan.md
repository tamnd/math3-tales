# The plan

This page gives the order of the work, the size of each stage and the rules for releases. The state of the work is in the [tracking issues](https://github.com/tamnd/math3-tales/issues?q=label%3Akind%2Fplan), not on this page.

## The size

The tales follow release v0.1.78 of the Math 3.0 handbook. It has 109 volumes, 1,310 chapters and 9,390 sections. One section becomes one tale, so the full work has 9,390 tales. Nobody finishes that soon. For this reason each chapter must be a complete adventure and each volume a complete book. The work can stop after any volume and still leave a shelf that is worth reading.

## The order

The first year of university comes first. A reader who is afraid of mathematics usually lost the thread there or shortly before, and the other volumes stand on these nine. Then the school volumes, and then the later years.

| Stage | Milestones | Volumes, in the order of the work | Chapters | Tales |
| --- | --- | --- | --- | --- |
| Foundation | v0.1.0 | One tale each from A1, G1 and S1 | | 3 |
| Pilot | v0.2.0 | A1 Chapter 8 and G1 Chapter 5 | 2 | 14 |
| Year one | v0.3.0 to v0.11.0 | A1, F1, N1, T1, D1, A2, N2, P1, D11 | 126 | 833 |
| School | v0.12.0 to v0.14.0 | S1 to S24 | 272 | 1,280 |
| Year two | v0.15.0 | A3, N3, A4, G1, F4, N5, D3, N4, G3, F2, D12, F3, C1, D2, P2, G2 | 191 | 1,339 |
| Year three | v0.16.0 | N6, A6, G4, A5, F6, G5, N10, C4, F5, C3, F7, N7, P3, T4, A8, C5, D4 | 213 | 1,517 |
| Year four | v0.17.0 | N8, A7, A9, G6, P4, C8, D5, C9, N9, G7, T2, C6 | 139 | 1,134 |
| Graduate | v0.18.0 | The 31 graduate volumes in the handbook | 369 | 3,287 |

The tales of the first two stages are also counted in the stages of their volumes.

The order inside a stage follows the tracks of the [atlas](atlas.md): a volume comes after the volumes that it needs. The order can change when the handbook changes. Change this page and the milestone in the same week.

The research volumes come when the handbook releases them.

## The work on one volume

1. Read the volume in the handbook. Write one line for each chapter: the trouble, and what the chapter gives to the next one.
2. Write the big question of the volume and choose the thing that the travellers look for from the first chapter to the last. Put this into the `plan.md` of the volume, with the first and the last scene of each chapter. Then several writers can work on the chapters at the same time.
3. For each chapter, write `plan.md` as [the adventure](adventure.md) says. Merge the plan before the tales.
4. Write the tales of the chapter in the order of reading. One pull request has one to four tales.
5. Read the whole chapter in one sitting, in each language. Repair the joints.
6. Make a patch release. Look at the pages of the new chapter in the PDF and in the EPUB.
7. After the last chapter, read the first tale again. It must promise what the volume gives.

## The idea that comes back

Some ideas come back at each level. The reader meets them first as a game and later as a theorem. A writer who uses such an idea must know the steps below it and the steps above it.

Here is one ladder. The question is always the same: what stays still when everything moves?

| Station | What the reader sees | What it is |
| --- | --- | --- |
| S7 | A star biscuit is turned by a fifth of a turn and looks the same | Symmetry |
| S12 | A map lies on the table and is turned about one pin | The center of a rotation |
| A1 | One arrow keeps its road when the machine pulls the sheet | An eigenvector |
| S24, N3 | A person presses the cosine key again and again, and the display stops near 0.739085 | A fixed point |
| N12 | A machine multiplies each sound by its own height, and no sound keeps its road | An operator without an eigenvector |

Four other questions make ladders of the same kind.

- When are two things the same? It starts with a pair of socks in S1 and goes through A1, G1 and G4.
- How near is near enough? It starts with a ruler in the school volumes and goes through N1, N3 and G1.
- What can we know when we cannot look at all of it? It starts with a bag of beads and goes through P1, G1 Chapter 5 and P2.
- Which way is the shortest? It starts with a walk to school and goes through D1, N2 and G3.

The writer of a volume adds the ladder of the volume to its plan, and checks each step against the handbook.

## Releases

- A patch release, for example v0.2.3, comes after some merged tales. The workflow also makes one each Monday if a tale changed.
- A minor release, for example v0.3.0, comes when all lines of a milestone are ticked or moved to a later milestone with a reason.
- Each release has a PDF and an EPUB of each volume in each language, and the web edition with the plays.
- The notes of the release say what nobody has checked.

## When the handbook moves

The file `EDITION` names the release of the handbook that the tales follow. To go to a later release:

1. Change the tag in `EDITION` and run `uv run tools/tales.py handbook <checkout>`.
2. Run `uv run tools/tales.py atlas`. If a volume is new, give it a place in `world/places.tsv`.
3. Run `scripts/ci.sh`. It names each tale whose section moved.
4. Read the changed sections again and correct the tales.

## What can go wrong

| Fault | How you see it | What to do |
| --- | --- | --- |
| All tales sound the same | A reader of ten tales can tell how the eleventh ends | Change the shape: a letter, a trial, a tale where Oliver is right |
| A tale teaches something false | A reader tells the bend in the story as a fact | Repair the story first, and the section "Where the story is not quite true" second |
| The tale is nice and empty | A reader names a moral and not a rule | Go back to the idea card |
| The textbook comes back | The people stop to speak and the professor explains | Give the discovery to Alice, Oliver or an ordinary person |
| A hard section gets a foggy tale | The tale says that everything is connected | Take one phenomenon only, or leave the section open with a written reason |
| The tales fall behind the handbook | `scripts/ci.sh` reports a section that moved | Repair these tales before new ones |
| The Vietnamese sounds translated | A reader hears the English under it | Close the English file and tell the tale again |
| The later volumes are worse than the first | The scores in [quality.md](quality.md) fall | Stop and read. Fewer good tales are better |
