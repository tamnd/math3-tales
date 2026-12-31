# When a tale is done

This page is about the new tales, with `form: 2`. The page [writing.md](writing.md) says how to write them.

## The gates

One failure sends the tale back.

| Gate | Question |
| --- | --- |
| Complete | Does the story teach each idea of the knowledge list? |
| True | Is each statement right, in the story too and not only in the part with the formulas? |
| Reason | Does the reader learn why it is true, and why each condition is there? |
| Understood | Can a cold reader explain each idea in their own words, after one reading? |
| Clear | Did the cold reader read each sentence only one time? |
| Alone | Can a reader start here? |
| Natural | Would an English reader say this? Would a Vietnamese teacher say it? |
| Seen | Does each picture agree with the text, in both languages? |
| Sourced | Was the source of each history note opened, and does the note say only what the source says? |

The formula of a tale can be right while the sentence beside it is wrong. Read each sentence as if it were a theorem.

## What the program checks

`scripts/ci.sh` finds these faults in a new tale:

- a fixed heading that is missing or in the wrong place;
- fewer than 6 or more than 12 pictures, or a picture in the wrong language;
- fewer than two tables before the mathematical secret;
- more than eight pieces of speech;
- no poem, or more than three;
- no source line in the history notes, or a source line that names Wikipedia;
- a workshop without a play;
- an English tale and a Vietnamese tale with different pictures, headings, formulas or tables;
- a line break inside a paragraph, a dash, or a word from [style/banned.yaml](../style/banned.yaml);
- a maths command that is not in [style/maths.txt](../style/maths.txt), because one unknown command stops the PDF of the whole book;
- a displayed formula that is probably too wide for the page, by the estimate in [tools/width.py](../tools/width.py);
- a large slash in a formula (`\big/` and its relatives), because it makes the EPUB invalid;
- a picture that is different from the one that its program draws;
- a number that `sums.py` finds wrong;
- a folder whose name is not in the handbook.

With `--build` it also makes the web pages and opens each play in Chrome.

The program cannot find a false sentence, a dull tale or an unclear picture. A person must look for these.

## What the first 390 tales taught

The first tales passed all the checks of that time, and they were hard to follow. These were the causes:

- The plot hid the idea. The reader had to remember a bet, a clock, a riddle and a cat before the concept got its name.
- One tale taught one trick, and the other ideas of the section came in a dense part at the end.
- The reader needed earlier tales.
- The sentences were short and clever, and they hinted.
- The checks counted blocks. No check asked what a reader understood.

So we ask that question first now.

## Readers

A test with readers has five people for each tale: two of the age for which the tale is written, two adults who say that they are bad at mathematics, and one mathematician. A child takes part only if a parent agrees, and we keep no names.

1. They mark the line where they would stop if nobody had asked them to read.
2. They say in their own words what the idea is and why it is true.
3. They answer the questions of "Think about it".
4. On the next day they tell it again without the text.

The tale passes if four of five can explain the idea on the next day. If two readers stopped at the same place, write that place again. Five readers are enough to find a bad page. They do not prove that a method of teaching works.

Report a reading with the [reading form](https://github.com/tamnd/math3-tales/issues/new?template=reading.yml).
