# The plan

This page gives the order of the work, the size of each stage and the rules for releases. The state of the work is in the [tracking issues](https://github.com/tamnd/math3-tales/issues?q=label%3Akind%2Fplan), not on this page.

## The size

The tales follow release v0.1.78 of the Math 3.0 handbook. It has 109 volumes, 1,310 chapters and 9,390 sections. One section becomes one tale. Nobody finishes that soon, so each chapter must be complete and worth reading alone.

## The rewrite

The releases up to v0.3.1 have 390 tales in 10 volumes. They are hard to follow: many words, and little knowledge in them. The page [quality.md](quality.md) says why. So we write all of them again, in the form of [writing.md](writing.md), and start with A1.

An old tale stays in the books and on the site until the new chapter takes its place. Then no link breaks.

## The order

The first year of university comes first. A reader who is afraid of mathematics usually lost the thread there or shortly before. Then the school volumes, and then the later years.

| Milestone | Volumes | Chapters | Tales |
| --- | --- | --- | --- |
| v0.4.0 | A1 Linear algebra | 14 | 97 |
| v0.5.0 | G1 Topology | 12 | 65 |
| v0.6.0 | T1 Elementary number theory | 12 | 83 |
| v0.7.0 | N1 Calculus | 17 | 115 |
| v0.8.0 | F1 Proofs | 12 | 82 |
| v0.9.0 | D1 Discrete mathematics | 16 | 103 |
| v0.10.0 | P1 Probability | 13 | 91 |
| v0.11.0 | A2 Advanced linear algebra | 14 | 95 |
| v0.12.0 | N2 Multivariable calculus | 16 | 100 |
| v0.13.0 | D11 Olympiad combinatorics | 12 | 67 |
| v0.14.0 to v0.16.0 | S1 to S24, the school volumes | 272 | 1,280 |
| v0.17.0 | Year two: A3, N3, A4, F4, N5, D3, N4, G3, F2, D12, F3, C1, D2, P2, G2 | 179 | 1,274 |
| v0.18.0 | Year three: N6, A6, G4, A5, F6, G5, N10, C4, F5, C3, F7, N7, P3, T4, A8, C5, D4 | 213 | 1,517 |
| v0.19.0 | Year four: N8, A7, A9, G6, P4, C8, D5, C9, N9, G7, T2, C6 | 139 | 1,134 |
| v0.20.0 | The 31 graduate volumes in the handbook | 369 | 3,287 |

A volume comes after the volumes that it needs, as the tracks of the [atlas](atlas.md) show. G1 comes early because it has a draft by the author. It needs only sets and proofs, and a tale says again what it uses. The research volumes come when the handbook releases them.

## The work on one volume

1. Read the volume in the handbook, and the draft if there is one.
2. Write the `plan.md` of the volume: the place, the guest and the question of each chapter. Then several writers can work at the same time, one on each chapter.
3. Write each chapter as [chapter.md](chapter.md) says. One pull request has one chapter.
4. Make a patch release after some chapters.
5. After the last chapter, one person reads the whole volume in each language and repairs what does not fit. Then comes the minor release.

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

- A patch release, for example v0.3.2, comes after some new chapters. The workflow also makes one each Monday if a tale changed.
- A minor release, for example v0.4.0, comes when all lines of a milestone are ticked or moved to a later milestone with a reason.
- Each release has a PDF and an EPUB of each volume in each language, and the web edition.
- The notes of the release say what nobody has checked.
- A release by hand makes only the books whose content changed. The file `books.json` of each release has a checksum of all that a book is made of: the text, the pictures, the templates, the versions of the tools and the code that makes the book. If the checksum is the same, the new release gets the same file, and the table in the notes says in which release it changed. The page checks in Chrome use the same rule.
- The release on Monday makes all books again. To do this by hand, choose `full` when you start the workflow.

## When the handbook moves

The file `EDITION` names the release of the handbook that the tales follow. To go to a later release:

1. Change the tag in `EDITION` and run `uv run tools/tales.py handbook <checkout>`.
2. Run `uv run tools/tales.py atlas`. If a volume is new, give it a place in `world/places.tsv`.
3. Run `scripts/ci.sh`. It names each tale whose section moved.
4. Read the changed sections again and correct the tales.

## What can go wrong

| Fault | How you see it | What to do |
| --- | --- | --- |
| The plot hides the idea | A cold reader tells what the people did and not what the idea is | Take the plot out, and keep the scene that shows the idea |
| The tale is nice and empty | An idea of the knowledge list is missing | Go back to the list |
| The textbook comes back | A page has only formulas and no picture of anything | Go back to the scene |
| A tale teaches something false | A sentence of the story disagrees with the handbook | Repair the story, and not only the mathematical secret |
| All tales sound the same | A reader of ten tales can tell how the eleventh starts | Change the scene and the way in |
| The Vietnamese sounds translated | A reader hears the English under it | Close the English file and write the paragraph again |
| The tales fall behind the handbook | `scripts/ci.sh` reports a section that moved | Repair these tales before new ones |
