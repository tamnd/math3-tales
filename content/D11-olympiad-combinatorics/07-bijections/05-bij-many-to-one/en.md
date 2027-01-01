---
title: Side by Side
form: 2
quote: "We have stood side by side for forty years. Somebody has to hold the umbrella."
by: "A man with a hat, asked for the secret of a long marriage"
---

The couple with the hats wanted to see in the mirror how well they looked together. The couple with the gloves wanted to see how they looked with somebody else in between. So all four agreed to try every order in which four people can stand in a row, and to have a proper look each time.

The mirror cleaner was to keep the score on a slate. On the left side she would make a stroke for each row with no couple side by side, and on the right side a stroke for each row in which **at least one couple stands side by side**. Before they began, she wanted to draw the line between the two sides, and one side had to get more room than the other.

**On which side will there be more strokes? And is it the same side if three couples come, or ten?**

She did not ask for the numbers. She only wanted to know where to draw the line.

![Figure 1. H and h are the couple with the hats, G and g the couple with the gloves. The row on the left of the slate has no couple side by side. The row on the right has one.](figs/01-en.svg)

To stand side by side means that nobody stands in between. It does not matter who of the two is on the left. The front of a row is its left end. Write H, h, G, g on four slips of paper and lay out a few rows. What would you tell her?

## Half of the rows, and then a third

Oliver looked at the couple with the hats alone. They can take the places 1 and 2, or 2 and 3, or 3 and 4. They can stand as H h or as h H, and the other two can stand in two orders as well. That makes $3\cdot2\cdot2=12$ rows. All in all there are $4\cdot3\cdot2\cdot1=24$ rows. So in half of all rows the hats alone are enough, and the gloves can only add some more. H G g h, for example, belongs on the right side as well. So there are more rows with a couple than without.

That was quite right, and the line could have been drawn. But at this moment a third couple came in, in long scarves, and wanted to take part.

![Figure 2. How many of all rows have the hats side by side. With four people it is one half, with six people only one third.](figs/02-en.svg)

Six people can stand in $6\cdot5\cdot4\cdot3\cdot2\cdot1=720$ orders. The hats have five pairs of places now, two orders, and 24 orders of the other four: $5\cdot2\cdot24=240$. That is only a third. The gloves have a third too, and so have the scarves. Three thirds would be everything, but a row with two couples side by side has been counted twice, and a row with three couples even three times. So the right side has more than one third and less than the whole. Where is the half? Oliver's count could not say it, and with ten couples a single couple has only one tenth.

## The first one goes over

Alice did not look at the couples who stood together. She looked at a row in which nobody stood beside his or her partner: H G h g. At the front stood the man with the hat, and his wife was only two steps away. She felt sorry for him, and let him go over.

![Figure 3. The walk. The first person leaves the front and stands directly before his or her partner. Below it is the way back.](figs/03-en.svg)

From this she made a rule for all rows without a couple side by side: **the first person goes along the row and stands directly before his or her partner.** All others stay in their order. We call this rule *the walk*. What is new in the row after that? One has to look only at the places where the walk has changed something.

| Two neighbours | Are they a couple? |
|---|---|
| the walker and the one who was second | They are no longer neighbours |
| the walker and the partner | Yes |
| the walker and the one now in front of him or her | No, for everybody has only one partner |
| all other neighbours | No, for they were neighbours before, and there was no couple side by side |

So after the walk exactly one couple stands side by side. Each row from the left side of the slate has become a row that belongs on the right side.

::: {.verse}
**The Walk**

| The first in line looks down the row,
|     And there his partner stands.
| He leaves the front and walks along
|     Until they can hold hands.
|
| Who was it that has come this way?
|     Look for the pair you see,
| And send the left one to the front.
|     That's where he used to be.
:::

## Nobody shares a place

The mirror cleaner knew this kind of thing from Sunday mornings, when the children come. She never counts them. She lets every child sit down on a chair of its own, and if a chair is free in the end, there are more chairs than children.

But each child needs its own chair. So can two different rows become the same row after the walk? They cannot, because the walk can be undone. In the new row there is exactly one couple side by side. The left one of the two is the one who walked, and the place where the walk began is always the front. So one knows the old row from the new one.

![Figure 4. All eight rows without a couple side by side, and the eight rows that they become. Below are the rows that nobody reaches.](figs/04-en.svg)

This says: there are at least as many rows with a couple side by side as without. But the cleaner wanted to know which side has **more**. For that one free chair is needed. It is easy to find: H h G g. Here two couples stand side by side, and after the walk there is always only one. So no row ever becomes this one.

Now look at what was used. In the old row the partner does not stand at the second place, each person has one partner only, and somewhere there is a row with two couples side by side. All this is true for three couples and for ten. In a row such as H S G h s g, where S and s are the scarves, H goes over to h, and it becomes S G H h s g.

![Figure 5. Three couples. Above, the first person goes over as before. Below are two rows that no walk ever reaches.](figs/05-en.svg)

So with two couples or more, the right side always gets more strokes. With one couple there are only the rows H h and h H, and both belong on the right side. The mirror cleaner drew the line and gave the right side more room.

| Couples | All rows | No couple side by side | Exactly one | Two or more |
|---:|---:|---:|---:|---:|
| 1 | 2 | 0 | 2 | 0 |
| 2 | 24 | 8 | 8 | 8 |
| 3 | 720 | 240 | 288 | 192 |

These numbers were counted by going through all the rows. They agree with the walk: the number under "No couple side by side" is never larger than the number under "Exactly one". For three couples it is 240 against 288, and 48 are missing. These are the rows in which the only couple stands at the front. The walk does not reach them: the partner was at the third place or later, so after the walk somebody always stands before the couple.

## What the walk does not tell

Somebody asked how many strokes there would be on the right side. For two couples there are 16, and for three couples 480, but the walk does not say so. The walk only compares, it does not count. So think of a walk in one direction when a question asks "which are more?" or "are there at least as many?", and when nobody needs the two numbers.

And not every walk helps. Let the couple with the hats go to the front, always H first and then h, whatever the row was. This brings all 24 rows to only two, H h G g and H h g G. Nobody would say for that reason that 24 is at most 2. Here the children sit on each other's laps, twelve on each chair.

## The road so far

![Figure 6. Four kinds of walks from a list on the left to a list on the right, and what each of them tells.](figs/06-en.svg)

| The walk | What one learns | Where we met it |
|---|---|---|
| Different things stay different, and each thing on the right is reached | equally many | The plank in 7.1, the marbles in 7.4 |
| Different things stay different, but something on the right is not reached | fewer on the left | The couples |
| Always the same number of things meet, and each thing on the right is reached | one may divide | The wheel in 7.2 |
| Things meet, now more of them and now fewer | no more on the right than on the left, if each thing there is reached | The machine in 7.4 that pushed by twos |

::: {.verse}
**Chairs**

| If every child has found a chair,
|     And one chair still is free,
| Then there are fewer children there
|     Than chairs that you can see.
|
| You need not count a single one,
|     No child and not one chair.
| But ask how many came today:
|     The answer is not there.
:::

The couples began with the first row, and there was no reason to think that they would be done before midnight. On the bench by the door lay what the evening had left behind: a strip of paper, a wheel of cardboard, and a handful of dried beans. Which of all these pairings can you do with your own hands, so that each thing really comes home?

## The mathematical secret

> **One direction.** Let a rule $f$ lead from each thing of a list $A$ to a thing of a list $B$. If different things always have different results, $f$ is called **one-to-one**, and then $|A|\le|B|$. If in addition something in $B$ is not reached, then $|A|<|B|$.
>
> **Couples.** Let $n\ge1$ couples stand in a row in all possible orders. There are more rows in which at least one couple stands side by side than rows with no couple side by side.

How to read the signs: $|A|$ is the number of things in the list $A$. In our tale $A$ holds the rows without a couple side by side, $B$ holds the rows with at least one, and $f$ is the walk. The way back shows that $f$ is one-to-one. For $n\ge2$ a row with two couples side by side is not reached. For $n=1$ the list $A$ is empty, and $B$ has two rows. In the other direction, if each thing in $B$ is reached, then $|A|\ge|B|$. A rule that does both is the bijection of tale 7.1. If each thing in $B$ is reached from exactly $k$ things, then $|A|=k\cdot|B|$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| One couple is not enough | One half, then one third | See that a count of a part does not decide |
| The walk | H goes over to h | Turn a row without a couple into a row with one |
| Undo it | The left one goes to the front | Show that different rows stay different |
| The free chair | H h G g | Turn "at least as many" into "more" |
| Everybody to the front | Twelve children on one chair | Know when a walk tells nothing |

## Think about it

1. What does the row g h G H become after the walk? And from which row does G S h H g s come?
2. Somebody changes the rule: the first person goes to stand directly **behind** the partner. Does the proof still work?
3. For three couples, 240 rows have the hats side by side, 96 rows have the hats and the gloves, and 48 rows have all three couples. Use the plus and minus of tale 7.3 to find the number of rows with at least one couple side by side.

::: {.answers}
**Answers.** 1. It becomes h g G H. The second row comes from h G S H g s, since h is the left one of the only couple side by side. 2. Yes, almost as before. After the walk there is a new couple side by side. If somebody stood behind the partner before, he or she now stands behind the walker, and these two are no couple. So there is exactly one couple side by side, and now the right one goes back to the front. 3. $3\cdot240-3\cdot96+48=720-288+48=480$.
:::

## History notes

**A question from Braunschweig.** In 1989 the International Mathematical Olympiad was held in Braunschweig in Germany. Its sixth problem puts the numbers from 1 to $2n$ in a row and asks whether two neighbours differ by exactly $n$. One had to show that there are always more rows with such neighbours than without. The numbers 1 and $n+1$ are a couple there, just as 2 and $n+2$ are.

*Source: The problems of the 30th International Mathematical Olympiad, 1989, imo-official.org.*

**The numbers 0, 8, 240.** The On-Line Encyclopedia of Integer Sequences has a page for the number of ways in which $n$ couples can sit in a row so that nobody sits beside his or her partner. It begins with 1, 0, 8, 240 and 13,824. The first number belongs to no couple at all: there is one way to seat nobody.

*Source: The On-Line Encyclopedia of Integer Sequences, A007060.*
