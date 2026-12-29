# When a tale is done

A tale passes some gates or it fails them. After that it gets scores, and scores only compare tales. Readers correct both.

## The gates

One failure sends the tale back.

| Gate | Question |
| --- | --- |
| True | Is each statement right, in the story too and not only in the part with the formulas? |
| Engine | Does the plot break if the theorem is false? |
| Found | Do the children find the idea? The professor never gives the answer first |
| Blind | Can a reader who has not seen the idea card say what the idea is? |
| Honest | Does the part "Where the story is not quite true" name the most important false thing? |
| Real people | Is there no invented fact and no invented speech of a real person? |
| Alone | Can a reader start here, with only the block "The story so far"? |
| Card | Was the source of each card opened, and does the card belong to the idea of the tale? |
| Verse | Does it read well aloud, is each line true, and has somebody in the tale a reason to say it? |
| Chain | Does the end give a question or a thing to the next tale? |

The gate "True" is about the story. The formula of a tale can be right while the sentence beside it is wrong. Read each sentence as if it were a theorem.

## The scores

A person who did not write the tale gives 1, 3 or 5 points. The first three rows need 3 points or more, and one of them needs 5.

| Row | 1 | 3 | 5 |
| --- | --- | --- | --- |
| First page | A lesson begins | I read on | I read the first line to somebody |
| Turn | It was explained to me | I followed it | I saw it one line before the hero |
| Wrong guess | Nobody would try this | I see why they tried | I would have tried it |
| People | They can exchange their lines | One is alive | I would know them in another tale |
| Place | It could be anywhere | It has some objects of its own | It could be nowhere else |
| Language | Flat or sweet | Clean | I remember a sentence |
| Laugh | None | A smile | Aloud |
| End | A moral | It stops | I want the next tale |
| Verse | I skipped it | It scans | I can say it the next day |

## What the program checks

`scripts/ci.sh` finds these faults:

- a part, a block, a picture or a source that is missing;
- an English tale and a Vietnamese tale with different pictures, blocks, headings, formulas or tables;
- a line break inside a paragraph, a dash, or a word from [style/banned.yaml](../style/banned.yaml);
- a picture that is different from the one that its program draws;
- a card whose source line names Wikipedia;
- a play whose id is also the id of a heading of the tale;
- an English word in a Vietnamese tale that the check of the site refuses;
- a number that `sums.py` finds wrong;
- a folder whose name is not in the handbook.

With `--build` it also makes the web pages and opens each play in Chrome. In a pull request, CI builds the books only for the volumes that change. It builds all volumes if a file outside the volumes changes, on the branch `main`, and for a release.

The program cannot find a false sentence, a dull tale or an unclear picture. A person must look for these.

## Too much of the same

One tale can be good while ten tales in a row are the same. Before you write, read the last three tales of the volume and change something: who finds the idea, who is wrong, how it starts, how it ends. In a chapter:

- Alice and Oliver each find the idea about as often as the other;
- Oliver is right in at least one tale of four;
- at most a third of the tales have three tries;
- at least one tale ends with a loss.

## Readers

A test with readers has five people for each tale: two of the age for which the tale is written, two adults who say that they are bad at mathematics, and one mathematician. A child takes part only if a parent agrees, and we keep no names.

1. They mark the line where they would stop if nobody had asked them to read.
2. They say in their own words what happened and why.
3. On the next day they tell it again without the text.
4. They answer one question that changes the rule of the tale.

The tale passes if four of five can say on the next day why the first guess failed, and if three can answer the changed question. If two readers stopped at the same place, write that place again. Five readers are enough to find a bad page. They do not prove that a method of teaching works.

Report a reading with the [reading form](https://github.com/tamnd/math3-tales/issues/new?template=reading.yml).

## What the pilot taught

These faults came up while the 14 tales of the pilot chapters were written. The program cannot find the first two. Look for them in each new tale.

- **More on the card than in the source.** A card had the night of a test run, and another had the month of a paper. The sources did not give them. Read the finished card again with the source open beside it.
- **A label on top of a thing.** Letters covered a face, a number lay on a house, and an axis ran through the name of a room. Look at each picture, and look at each play in its first state, its last state and one state between.
- **Too long.** The first tale of each pilot chapter has about 2,300 words, and the last ones have 3,500 and 4,500. A longer tale is not a better tale. See the lengths in [writing.md](writing.md).

## State of the tales

All tales passed the program and the eyes of their writer. No other person has given them scores, and no reader has tested them. The release notes say this until it changes. The readings that we still need are in the issues with the label [kind/reading](https://github.com/tamnd/math3-tales/labels/kind%2Freading).
