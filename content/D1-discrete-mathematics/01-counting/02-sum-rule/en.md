---
title: Either on This Shelf or on That
form: 2
quote: "My side of the rope is perfectly all right. It is the other side that is making the trouble."
by: "Oliver, from under the lower shelf"
---

Of all the things in a store, a rope is the best at being in two places at once. A lamp hangs on its hook, and a bucket stands where you left it, usually in the way. But a rope can lie on a shelf and at the same time lie on the shelf below, and it sees nothing wrong in that.

It was still the Day of the Two Counts, the last day of October, when everything in the store of the bridge office is counted, and then counted again. The lamps were done. The ropes came next. They lay in the darkest corner, some on an upper shelf and some on a lower one. Brennisk, the bridge master, had already knocked on both shelves with her fist, because she trusts nothing that has not been knocked on, and she had nodded.

## Four above, three below

Oliver counted the upper shelf, with a ticket for each rope: $1$, $2$, $3$, $4$. Alice counted the lower shelf in the same way: $1$, $2$, $3$. Then Oliver said "seven", as anybody would.

![Figure 1. Two shelves and two counts. Each rope lies on one shelf only.](figs/01-en.svg)

"Why?" asked Alice. She did not doubt it. She only wanted to see it happen.

To count things means to give each of them a number, starting with $1$, with no number skipped and none used twice. The tickets on the two shelves did not do that, since there were two ropes with the number $1$. But the upper shelf had used the numbers up to $4$. So Alice let her own three tickets begin after that. She added $4$ to each of them, and $1$, $2$, $3$ became $5$, $6$, $7$.

![Figure 2. Alice adds 4 to each of her tickets. Together the two shelves now use each number from 1 to 7 once.](figs/02-en.svg)

Now each rope has one number and the numbers run from $1$ to $7$. This is a correct count of all the ropes together, and it is the reason why one may add. It is called the **sum rule**. If each thing lies in exactly one of two groups, the number of all things is the sum of the two numbers. Let $A$ be the set of the ropes above and $B$ the set of the ropes below. The set of all of them together is written $A\cup B$. It is read "$A$ union $B$", and the sign $\cup$ means "or": a rope belongs to it if it lies above or below.

$$|A\cup B|=|A|+|B|=4+3=7$$

There is a small condition in this rule. It says "in exactly one". Two groups that have no thing in common are called **disjoint**, and Oliver nodded at the word as one nods at a stranger in the street.

## The rope that pulled back

Then there was tea, and after the tea came the second count. It was so dark in the corner that they felt for the ropes with their hands. Oliver found $5$ ropes above. Alice found $4$ below. "Nine," said Oliver. "Two more than before." Ropes come and go in a bridge office, and neither of them thought about it any longer.

"Good," said Brennisk. "I want them all on the bench. Fetch them."

Oliver took his first four ropes to the bench and went back for the fifth. It would not come. He pulled. At the other end of the shelves, on her knees, Alice was pulling at her fourth rope, and it would not come either. It even seemed to pull back, which is not usual in a rope. So Oliver put a foot against the wall and Alice put both of hers against the lowest beam, and they pulled as hard as they could. When Brennisk had nodded at the upper shelf, she had been thinking of ordinary use. It tipped over slowly, and it brought the last of the ropes down with it, and Oliver, and a tin of tar that was fortunately shut.

::: {.verse}
**The Rope That Pulled Back**

| He had one end, and she the other,
|     And neither knew, and both held on.
| "Mine sticks," said he. "Mine pulls," said she.
|     And then the upper shelf was gone.
|
| They'd pulled the way that people pull
|     Who are quite sure that they are right,
| Until the shelf came down between
|     And brought one rope, not two, to light.
:::

On the bench there were eight ropes and not nine. "Oh, the long one," said Brennisk. "I had it out on the bridge this morning. I put it back while you were at your tea." She had laid one end on the upper shelf and the other end on the lower one, and told nobody. Alice made a table of what had happened to each of them.

| Where the ropes lie | Ropes | Counted above | Counted below |
|---|---:|---:|---:|
| Only above | 4 | 4 | 0 |
| Only below | 3 | 0 | 3 |
| On both shelves | 1 | 1 | 1 |
| **Together** | **8** | **5** | **4** |

The two counts of the shelves were both right. There are $5$ ropes that lie above and $4$ that lie below. But $5+4=9$ counts the long rope twice, once for each shelf, so one has to be taken away again:

$$5+4-1=8$$

![Figure 3. The long rope has a ticket from each shelf. So the sum of the two shelves is one too large.](figs/03-en.svg)

What if five ropes had been lying on both? Then five ropes would be counted twice, and one would take away $5$. With more than two shelves it becomes a longer story, with taking away and giving back, and Chapter 5 tells it.

Brennisk knew a shorter way. She put the shelf back, nailed a third one under the other two, and gave it to the long rope. Now every rope lay on exactly one shelf: $4+3+1=8$. For three shelves the sum rule needs no new reason. Think of the first two as one large shelf with $7$ ropes, and add the third shelf to it. With four shelves or forty, you do the same thing again.

## How many squares are in the window?

"While you are at it," said Brennisk, "count the squares in that window. The glazier has bet me a pie that I can't."

The window had three rows of three panes. Oliver said "nine" at once, and then he looked longer, and saw that four panes together also make a square, and that the whole window is one as well. Squares lay inside other squares and over other squares. It was the long rope again, only worse.

But now they knew what to do. They needed shelves, and each square had to lie on exactly one of them. Alice sorted the squares by their size.

| Panes along one side | How the square can lie | Squares |
|---|---|---:|
| 1 | Each pane is one | 9 |
| 2 | At the top or at the bottom, and there on the left or on the right | 4 |
| 3 | Only the whole window | 1 |

![Figure 4. One of the nine small squares, all four squares of size 2, and the whole window. A square has only one size, so the three groups are disjoint.](figs/04-en.svg)

A square cannot have two sizes, so nothing is counted twice. And the panes along one side can only be $1$, $2$ or $3$, so nothing is left out. That makes $9+4+1=14$, and Brennisk went across the yard to collect her pie.

She came back without it. "He says there are twenty," she said.

The glazier had not looked at the panes. He had looked at the lead between them, and at the $16$ points where the lines of lead meet or end, along the frame too. If each of these points is a nail, one can stretch a string around four of them. Then there are also squares that stand on one corner, and no pane is like that.

![Figure 5. Tilted squares on the sixteen nails. A box of 2 by 2 panes holds one of them, and the box of 3 by 3 panes holds two.](figs/05-en.svg)

Here a whole shelf had been forgotten. How many squares lie on it? Look at Figure 5. Around each tilted square there is an upright box, and in the corners of the box there are four triangles. They are four copies of one triangle, each turned by a quarter turn. So if you walk around the box, each side is cut into the same two pieces, in the same order.

In a box two panes wide, the pieces can only be $1$ and $1$. That is one square. In the box three panes wide, they can be first $1$ and then $2$, or first $2$ and then $1$. That is two squares. A box one pane wide has no nail inside its sides, so it holds none. There are $4$ boxes of width two and $1$ of width three. So there are $4\cdot1+1\cdot2=6$ tilted squares, and $14+6=20$.

Alice's $14$ was correct for squares made of whole panes, and the glazier's $20$ is correct for squares with corners on nails. Before you add, you must check two things: does anything lie on two shelves, and is there a shelf that one has not seen?

## The dry pulleys

It was nearly noon, and only one crate was left. It held a hundred pulleys with the numbers from $1$ to $100$. Somebody had oiled every fifth one: number $5$, number $10$ and so on up to number $100$. The form asked for the dry ones.

Oliver began to count the dry ones, $1$, $2$, $3$, $4$, $6$, and lost his place at once, because the numbers have holes in them. Alice looked at it from the other side. Each pulley is either oiled or dry, and none is both. So the two numbers add up to $100$. The oiled ones are easy: divide their numbers by $5$, and they are paired with the numbers from $1$ to $20$.

$$100-20=80$$

![Figure 6. A hundred pulleys. The 20 oiled ones are easy to count, and the others are the rest.](figs/06-en.svg)

This is the sum rule read backwards. But one may only take away what was in the crate. Three more oiled pulleys were hanging out on the bridges that day, and they had nothing to do with this sum.

## The road so far

![Figure 7. Before you add, ask if something is counted twice and if something is missing.](figs/07-en.svg)

Oliver wrote the numbers into the form: $8$ ropes, $80$ dry pulleys, and, although nobody had asked for them, $20$ squares. Alice wrote something else on the side of the empty crate:

::: {.verse}
**Before You Add**

| One shelf for each, and none on two:
| Then add the shelves, for that will do.
| A rope on both gets counted twice.
| Subtract it once: that is the price.
| And ask, before you close the book,
| If there's a shelf where none would look.
| Six squares were standing on one toe,
| And did not tell us. Now we know.
:::

At noon there was a knock at the door. It was only the rain, which had come to see if the roof was tight. The soup was on the other side of the yard, and beside the door hung three coats, with four hats above them. "Three and four," said Oliver, who had learnt a lot about adding that morning. "So there are seven ways to dress for the rain." Are there?

## The mathematical secret

> **Definition.** The **union** $A\cup B$ has all elements that are in $A$ or in $B$ or in both. The **intersection** $A\cap B$ has the elements that are in both. Two sets are **disjoint** if $A\cap B=\varnothing$.
>
> **Sum rule.** If $A$ and $B$ are finite and disjoint, then $|A\cup B|=|A|+|B|$.
>
> If no two of the finite sets $A_1,A_2,\dots,A_k$ have an element in common, then the number of elements in all of them together is $|A_1|+|A_2|+\dots+|A_k|$.
>
> **Rest.** If all elements of $A$ are in the finite set $S$, then the number of elements of $S$ that are not in $A$ is $|S|-|A|$.
>
> **If the two sets overlap:** $|A\cup B|=|A|+|B|-|A\cap B|$.

How to read the signs: $A\cup B$ is read "$A$ union $B$", and $\cup$ means "or". $A\cap B$ is read "$A$ intersection $B$", and $\cap$ means "and". $\varnothing$ is the empty set, and $|A|$ is the number of elements of $A$. The small numbers in $A_1$, $A_2$ and so on only give each set a name. The last formula comes from the sum rule. The elements that are only in $A$, only in $B$ and in both are three disjoint groups, and $|A|+|B|$ counts the third group twice. In probability the word **or** has the same meaning: "one or the other or both".

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Sum rule | Alice's tickets begin after Oliver's | Add groups that share nothing |
| Counted twice | The rope that pulled back | Take away what both groups have |
| Count by cases | One shelf for each size of square | Turn a hard count into easy ones |
| The forgotten case | Squares that stand on a corner | Ask if the cases are complete |
| Rest | The dry pulleys | Count the other part and take it away |

## Think about it

1. How many of the numbers from $1$ to $999$ are written with one digit only, like $7$, $44$ or $222$?
2. A window has only two rows of two panes. How many squares does Alice find, and how many does the glazier find?
3. The bridge office has $30$ workers. $18$ of them own a hammer, $15$ own a saw, and $7$ own both. How many own neither?

::: {.answers}
**Answers.** 1. Sort them by their length. Each length gives $9$ numbers, one for each digit from $1$ to $9$, and no number has two lengths. So there are $9+9+9=27$. 2. Alice finds $4+1=5$. The glazier has $9$ nails and finds one more, with its corners at the middles of the four sides, so he has $6$. 3. The sum $18+15=33$ counts the seven with both tools twice. So $33-7=26$ own at least one tool, and $30-26=4$ own neither.
:::

## History notes

**People with two homes.** In a census a country tries to count each person once. A report on the 2020 census of the United States explains how this can fail. Too many people of $50$ years and older were counted, and the report says that some older adults may have been counted twice, because they had more than one home, such as a holiday house, and were counted in both places. Students could be counted both in their college rooms and at home. Other people were missed. So the same census can have people who are counted twice and people who are not counted at all, and in the total the two mistakes partly hide each other.

*Source: Population Reference Bureau, "How Accurate Was the 2020 Census, and Why Should You Care?"*
