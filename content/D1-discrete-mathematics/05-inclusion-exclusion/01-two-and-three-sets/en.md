---
title: Wet or Torn or Both
form: 2
quote: "Of the one hundred and seventy-five letters, one hundred and ninety are damaged."
by: "The night sorter, in his report on the storm"
---

The night sorter of the post knew everybody in the city, and he had never seen one of them. He came to work when the streets were empty and went home before they filled. But for thirty years he had read every envelope. He knew who pressed too hard with the pen, who had moved house in a hurry, and who had owed a certain aunt an answer since the spring. He spoke of them with affection, as other people speak of the persons in a novel.

Then came the night of the storm. The sea walked in under the door of the sorting room, the wind climbed in through the window, and the two of them went through the post together. The night sorter saved every letter. He numbered them, dried them on a string above the stove, wrote down on one list the numbers of those that were wet and on another the numbers of those that were torn, and sent them all off with the morning post. After that he wrote a report to the head office.

| Letters of that night | Number |
|---|---:|
| Wet | 102 |
| Torn | 88 |
| Damaged | 190 |
| All the letters in the room | 175 |

The head office sent the report back. In the margin somebody had drawn a question mark, not a large one, but very neat.

When Alice and Oliver came by, he was lying on the floor with a lamp and looking under the stove. They were the first people of the city he had ever met, and he told Oliver politely that from his handwriting he had imagined him taller.

"There are fifteen letters missing," he explained. "If a hundred and ninety are damaged, there must have been a hundred and ninety at least. I have found a hundred and seventy-five. The others cannot have gone far."

![Figure 1. The sorting room, three days after the storm. The string is empty: only the lists are left.](figs/01-en.svg)

## A small storm

The letters themselves could not be asked, for they were in people's pockets by now, all over the city. So Alice asked for twelve old envelopes and a watering can. Twelve envelopes you can see all at once.

They numbered the envelopes and laid them out on the floor. Oliver was the rain. Unfortunately Euclid was already asleep on the envelopes, and when the rain began he left, in a straight line, with all his claws. The storm was over sooner than planned, and they counted. Seven envelopes were wet. Six were torn. That made thirteen damaged envelopes out of twelve.

So there it was again, and this time it was small enough to look at. Before you read on, make a guess: where is the thirteenth envelope?

Alice laid a ring of string round the wet envelopes and a second ring round the torn ones. It could be done only in one way: the two rings had to overlap.

![Figure 2. The twelve envelopes after the small storm. Three of them lie in both rings, and two in neither.](figs/02-en.svg)

There is no thirteenth envelope. Numbers 5, 6 and 7 are wet and also torn. When we counted the wet ones, they were there. When we counted the torn ones, they were there again. The sum $7+6$ counts these three twice, and so it is $3$ too large.

::: {.verse}
**The Thirteenth Envelope**

| I had a dozen envelopes,
|     And seven had got wet,
| And six were torn, which makes thirteen.
|     I haven't solved it yet.
|
| I looked for number thirteen then
|     Beneath the stove and chair,
| And asked the cat, who looked at me
|     As if it might be there.
|
| But three were wet and torn at once,
|     And each of them, I fear,
| When I called "Wet!" and I called "Torn!"
|     Had twice responded "Here!"
:::

## Once each

Let us give the two rings short names. The set of the wet envelopes is $A$, and the set of the torn ones is $B$. A **set** is a collection of things, and $\lvert A\rvert$ is the number of things in it, so here $\lvert A\rvert=7$ and $\lvert B\rvert=6$.

The envelopes that lie in at least one of the rings form the **union** $A\cup B$. The envelopes that lie in both form the **intersection** $A\cap B$. In words, the union is "wet or torn", and here we must be careful with a small word. If somebody offers you tea or coffee, he will be surprised when you take both. In mathematics you may take both: "wet or torn" always includes "wet and torn".

Now the thirteen can be repaired:

$$\lvert A\cup B\rvert=\lvert A\rvert+\lvert B\rvert-\lvert A\cap B\rvert=7+6-3=10$$

Why is this right for any two sets, and not only for these twelve envelopes? Follow one envelope through the sum. If it is only wet, it is counted once with $A$ and never again. If it is only torn, it is counted once with $B$. If it is both, it is counted twice and taken away once, and that leaves once. And an envelope that is neither does not appear at all. In the end each damaged envelope counts exactly once.

![Figure 3. Seven wet and six torn, put end to end, take thirteen places, and 5, 6 and 7 stand there twice. Pushed over each other, they cover ten.](figs/03-en.svg)

This is the smallest case of the **principle of inclusion and exclusion**: we include too much, and then we exclude what came in too often.

The night sorter fetched the two real lists. He read out the wet numbers, Alice looked for each of them among the torn ones, and Oliver made a stroke whenever she found it. There were $60$ strokes. So

$$102+88-60=130$$

letters were damaged, and $175-130=45$ were sound.

The night sorter was relieved, but he was also a precise man. If $60$ letters had been counted twice, why were there only $15$ too many? Because his report had compared the $190$ with all the letters, and $45$ of these were sound. The number $190$ is $60$ more than the $130$ damaged letters, but only $60-45=15$ more than all $175$.

The number $60$ did not come out of $102$ and $88$ by any calculation. Somebody had to compare the lists.

## Every fourth and every sixth

Sometimes "both" can be found without a list, if you think about what it means. In the sorting room there was a wall with $100$ pigeonholes, numbered from $1$ to $100$. The storm had been strangely orderly there. In every fourth hole there was water, and every sixth hole had lost its door. How many holes must the carpenter visit?

Every fourth hole is wet, so there are $100/4=25$ of them. For every sixth we divide $100$ by $6$ and drop the remainder, because after $96$ there is no complete step of six left. That gives $16$. For "both", Oliver said without hesitation: every fourth and every sixth, so every twenty-fourth. Those are $24$, $48$, $72$ and $96$, and the carpenter must visit $25+16-4=37$ holes.

The night sorter put his hand into hole $12$. It was wet, and it had no door, and it is not a multiple of $24$.

A hole has both faults when its number is a multiple of $4$ and also of $6$. The first such number is not $4\cdot6=24$. The two numbers share a factor $2$, so half of $24$ is enough, and that is $12$. After $12$ they come at every twelfth step, and nowhere between. For if we divide such a number by $12$, we only take away twelves, and $12$ is itself a multiple of $4$ and of $6$. So the remainder is again a multiple of both. It is smaller than $12$, and therefore it can only be $0$. Up to $100$ there are $8$ multiples of $12$:

$$25+16-8=33$$

The carpenter visits $33$ holes, and $67$ are in order.

![Figure 4. The wall of pigeonholes. Every fourth is wet, every sixth has no door, and the eight with both faults are the multiples of 12.](figs/04-en.svg)

## The third list

The second report went off, and it came back too. The head office asked whether anything was known about the paw prints.

A good deal was known about them. On the night of the storm Euclid had disapproved of the wet floor, and he had crossed the room on the post. The night sorter had a list of that as well, with $50$ letters on it, but he had not liked to mention it. Now there were three sets: $A$ wet, $B$ torn and $C$ with paw prints. They compared the lists two at a time.

| On both lists | Letters |
|---|---:|
| Wet and torn | 60 |
| Wet and paw prints | 32 |
| Torn and paw prints | 28 |
| Together | 120 |

By now Oliver knew how it was done. Add up the lists, and take away what is on two of them: $102+88+50=240$, and $240-120=120$. He wrote down $120$ and underlined it.

Alice looked at the line for some time. Wet or torn had been $130$ letters, and here stood $120$. A cat had walked over the post, and that had repaired ten of them.

It is impossible, of course. With one more kind of damage there can be more damaged letters, or just as many, but never fewer. So back to the twelve envelopes, and Euclid, whose paws were still wet, was kind enough to walk across once more. He stepped on numbers 4, 7, 10 and 11. Now $7+6+4=17$, and the pairs of rings share $3$, $2$ and $2$ envelopes, which makes $7$. Then $17-7=10$, and yet $11$ of the envelopes lie in a ring. Which one has been lost?

![Figure 5. Three rings. Only envelope 12 is still sound.](figs/05-en.svg)

It is number 7, in the very middle. It is wet, torn and stepped on, so it was counted three times. But it also belongs to all three pairs, so it was taken away three times. The most damaged envelope in the whole room was missing from the count of the damaged ones. We must give it back, once.

| Faults of the envelope | Counted in the lists | Taken away in the pairs | Given back | At the end |
|---|---:|---:|---:|---:|
| One | 1 | 0 | 0 | 1 |
| Two | 2 | 1 | 0 | 1 |
| Three | 3 | 3 | 1 | 1 |

![Figure 6. Three envelopes on their way through the sum. A full mark counts it, an empty mark takes it away.](figs/06-en.svg)

The table has a line for every kind of damaged envelope, so it proves the rule for any three sets, large or small. The set of the things that lie in all three is $A\cap B\cap C$:

$$\begin{aligned}\lvert A\cup B\cup C\rvert={}&\lvert A\rvert+\lvert B\rvert+\lvert C\rvert\\&-\lvert A\cap B\rvert-\lvert A\cap C\rvert-\lvert B\cap C\rvert\\&+\lvert A\cap B\cap C\rvert\end{aligned}$$

For the twelve envelopes this is $17-7+1=11$, as it should be. For the post they went through all three lists together and found $20$ letters that stood on every one of them. So $240-120+20=140$ letters were damaged, and $175-140=35$ were sound.

Alice wanted to see it with her own eyes. She drew the three rings and filled them from the inside. In the middle go the $20$. Wet and torn are $60$, and $20$ of those are already in the middle, so $40$ belong beside it. When everything that is shared has found its place, the wet ring still needs $102-40-20-12=30$, and the others are filled in the same way.

![Figure 7. The 175 letters. Each stands in exactly one part, and the seven parts inside the rings add up to 140.](figs/07-en.svg)

The night sorter wrote his third report. It began with the sound letters this time. Then he looked under the stove once more, out of habit, and found Euclid.

## The road so far

![Figure 8. From two lists to three. What is counted too often is taken away, and what is taken away too often is given back.](figs/08-en.svg)

The kettle on the stove had something to say about it, and it took a long breath first:

::: {.verse}
**What the Kettle Sang**

| Three lists there are. We add them all,
| And get a sum that is too tall.
| For every pair we take away
| What stands on both. "And now," we say,
| "It must be right!" It is not so:
| The ones on all three lists now go
| As often as they first came in.
| So fetch them, once, out of the bin.
:::

The head office was satisfied for a whole day. Then it wrote that according to the regulations a letter without a stamp is damaged too, and the storm had floated off a good many stamps. The night sorter had noted those letters too, as he noted everything, and that makes a fourth list. Two lists needed one step back, and three needed a step back and a step forward. How long does this go on?

## The mathematical secret

> A **set** $A$ is a collection of things, and $\lvert A\rvert$ is the number of things in it. All sets here are finite.
>
> The **union** $A\cup B$ holds everything that is in at least one of the two sets. The **intersection** $A\cap B$ holds everything that is in both.
>
> **Two sets:** $\lvert A\cup B\rvert=\lvert A\rvert+\lvert B\rvert-\lvert A\cap B\rvert$.
>
> **Three sets:** add the three sizes, take away the sizes of the three intersections of two sets, and add the size of $A\cap B\cap C$.
>
> **What is left outside:** if there are $N$ things in all, then $N-\lvert A\cup B\rvert$ of them are in neither set.
>
> **Multiples:** to count the multiples of $d$ from $1$ to $N$, divide $N$ by $d$ and drop the remainder.

How to read the signs: $\lvert A\rvert$ is read "the size of $A$". The sign $\cup$ looks like a bowl, and everything goes in. The sign $\cap$ is the bowl turned over, and only what lies in both sets stays under it.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| "Or" means at least one | Two rings that overlap | Know what is being counted |
| Take away the pair once | Three envelopes that call "Here!" twice | Join two lists |
| Give back the middle | Envelope 7, counted three times and taken away three times | Join three lists |
| Common multiples | Pigeonhole 12, wet and without a door | Find "both" without a list |
| Fill the rings from the inside | 20 first, then 40 beside it | Check the answer in another way |

## Think about it

1. Suppose the lists were lost, and we knew only that $102$ of the $175$ letters were wet and $88$ were torn. What is the smallest possible number of letters that were both? What is the largest?
2. How many of the numbers from $1$ to $30$ can be divided by $2$, by $3$ or by $5$?
3. The three pairs of lists had $60$, $32$ and $28$ letters in common, together $120$. How many letters had exactly two kinds of damage?

::: {.answers}
**Answers.** 1. At least $15$ and at most $88$. The union cannot be larger than $175$, so $102+88$ minus the common part is at most $175$, and the common part is at least $15$. It cannot be larger than the smaller list, which has $88$. Both ends can happen: $15$ if no letter is sound, and $88$ if every torn letter is also wet. 2. There are $15+10+6=31$ multiples of $2$, $3$ and $5$. The multiples of $6$, $10$ and $15$ are taken away, $5+3+2=10$. The number $30$ is a multiple of all three and is given back. So $31-10+1=22$, and $8$ numbers are left. 3. There were $60$. Each of the $20$ letters with all three faults is in all three pairs, so it is among the $120$ three times. That leaves $120-3\cdot20=60$, which is $40+12+8$ in Figure 7.
:::

## History notes

**The hundred pensioners.** Lewis Carroll, who wrote about Alice in Wonderland, printed puzzles in the form of stories in a magazine and answered his readers there. One of them asks about a hundred old soldiers. Of these, 70 have lost an eye, 75 an ear, 80 an arm and 85 a leg. How many, at least, have lost all four? Nineteen answers came in. Carroll printed the solution of a reader called Polar Star and said that it was better than his own: there are $70+75+80+85=310$ wounds among $100$ men, so if each man has three, ten wounds are still left, and at least ten men have four. As in the first report of the night sorter, the sum of the lists is larger than the number of men, because one man stands on several lists.

*Source: Lewis Carroll, "A Tangled Tale", Knot X and the answers to it, Project Gutenberg.*
