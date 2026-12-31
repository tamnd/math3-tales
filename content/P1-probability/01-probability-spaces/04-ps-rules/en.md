---
title: Five Signs
form: 2
quote: "I paint what I am told. For the truth there is a surcharge."
by: "The sign painter of the town in the fog"
---

The town council had decided to save paint. There were five gates, and on each of them hung a sign which said that the tiger is probably not here. Now, five signs with the same sentence cost five times as much as one. So the council ordered a single large sign for the square, with the words: "The tiger is probably in none of the five places."

The sign painter had come to the hotel with her pots and an empty board. She was a small woman who was paid by the letter, and she had nothing against long sentences. But she had painted all five signs herself, and something about the sixth made her brush stop.

"Five times the truth," said Oliver, "should be true at least once."

Alice asked for the board. She only wanted to draw on the back of it.

## What a sign promises

In this town *probably* has a fixed meaning: a sign may say it only if the chance is above a half. Alice drew a strip that was $1$ long and cut it into five pieces, one for each place where the tiger may be tonight. How long are they really? Nobody has asked the tiger. The town knows only this much: the pieces fill the strip, and none of them is as long as a half.

![Figure 1. The strip of the tiger. The lengths are invented, and only two things about them count: they fill the strip, and each is below a half.](figs/01-en.svg)

The sign at the garden speaks of the opposite, of the strip without the first piece. The tiger is in the garden or it is not, and never both. So the two chances have the sum $1$, and the sign has the chance of what is left:

$$\mathbb P(\text{not in the garden})=1-\mathbb P(\text{in the garden})>\tfrac12 .$$

This goes for each of the five. Nobody has cheated, and *probably* is the right word on every gate. The rules on the wall do not mention an opposite. We got its chance from them by adding two disjoint pieces.

One gets more from them. Suppose the tiger is in the garden. Then it is also *in the garden or in the tea house*. The second event contains the first one and one more piece, and by the first rule no piece weighs less than $0$. So the larger event has at least the chance of the smaller.

## Taking signs together

"And now two of them," said the painter. "Garden *and* tea house. Is it probably in neither?"

One takes both pieces away and looks at what is left. With the invented lengths this could be done on the spot.

| Signs that shall be true together | Taken away | Left | *Probably*? |
|---|---:|---:|---|
| garden | 0.30 | 0.70 | yes |
| garden, tea house | 0.55 | 0.45 | no |
| garden, tea house, kite loft | 0.75 | 0.25 | no |
| the first four | 0.90 | 0.10 | no |
| all five | 1.00 | 0.00 | never |

Each sign keeps its promise when it is asked alone. Asked together, each takes its own piece away, and after the fifth nothing is left. In fact on every single morning four of the five sentences *it is not here* are true and one is false.

With other lengths the numbers in the middle would be different. The last line stays as it is. All five together have the chance $0$, because the tiger is somewhere. And four together? They are true only if the tiger is at the fifth place, and this has a chance below a half. So no sign for four places may say *probably* either, whatever the tiger prefers.

![Figure 2. Each further sign takes its piece away. If less than a half is left, one may no longer say *probably*.](figs/02-en.svg)

The painter put the lid on the pot with the word *none* in it.

## The six that had to come

She did bet, however. All people do in this town. Six dice stood in a cup on Bodmur's desk, and she asked Oliver what he thought of this: she throws all six, and if there is at least one six among them, he cleans her brushes.

Oliver reckoned under the desk, where nobody could see his fingers. One die shows a six with the chance $\tfrac16$. Six dice, six times $\tfrac16$, that makes $1$. A six is certain! He was about to refuse. But then he wondered what happens with seven dice.

| Dice | Oliver adds | Exact chance of at least one six |
|---:|---:|---:|
| 1 | 0.167 | 0.167 |
| 2 | 0.333 | 0.306 |
| 4 | 0.667 | 0.518 |
| 6 | 1.000 | 0.665 |
| 7 | 1.167 | 0.721 |

Seven dice would be more than certain, and the wall in the hall does not allow that. The mistake is there with two dice already. *The first shows a six* and *the second shows a six* are not disjoint. If both do, the cell $(6,6)$ is counted twice, and we have paid for this once before, at the customs house. It must be taken away once: $\tfrac16+\tfrac16-\tfrac1{36}=\tfrac{11}{36}\approx0.306$.

![Figure 3. Two dice. The row and the column share a cell, so together they have 11 cells and not 12.](figs/03-en.svg)

With six dice there are many such overlaps, between two dice, between three, and so on up to the case that all of them show a six. One can add and take away until it is dark. Alice asked for the opposite instead. The opposite of *at least one six* is *no six at all*, and this is one plain event. Each die misses with the chance $\tfrac56$. How likely is it that two dice miss? In Figure 3 the first die misses in five of the six rows and the second in five of the six columns. That leaves $5\cdot5=25$ of the $36$ cells, and $\tfrac{25}{36}=\tfrac56\cdot\tfrac56$. So one multiplies. With each further die, five sixths of the throws that had no six so far stay without one, if no die listens to the others. Then all six miss with the chance $\left(\tfrac56\right)^6\approx0.335$. So at least one six comes with the chance

$$1-\left(\tfrac56\right)^6\approx0.665 .$$

This is far from certain, and still good for the painter. Oliver declined politely.

## Fifty lamps

So was his sum good for nothing? Bodmur had listened with his hands behind his back. He had a worry of his own. Fifty lamps stand along the road to the five gates, and each is out in one night of a thousand on average: chance $0.001$. How likely is it that tonight at least one is out? He would have liked to do as Alice did and multiply the fifty chances to burn. But he did not know if his lamps listen to each other. Some of them hang on one wire.

Here Oliver's sum is worth a lot. Fifty times $0.001$ is $0.05$, and **more than $0.05$ it cannot be**, whatever the wires do.

Why not? One walks along the road and stops at the first dark lamp. *The first dark lamp is lamp $1$*, *it is lamp $2$*, and so on: these events are disjoint, for a night has only one first dark lamp. Together they say that at least one is out. So here one may add. And whenever *the first dark lamp is lamp $k$* happens, lamp $k$ is out. So this piece is at most as likely as *lamp $k$ is out*, and that has the chance $0.001$. Hence the exact chance is at most the sum of all fifty.

![Figure 4. Five nights and six lamps, dark ones are filled. In each night only the first dark lamp is counted, so no night is counted twice.](figs/04-en.svg)

| How the lamps hang | Chance that at least one is out |
|---|---:|
| All on one wire, they go out together | 0.001 |
| Each on its own, no lamp cares for the others | about 0.0488 |
| Never two dark in the same night | 0.05 |

The three ways to hang the lamps give three different chances, and the same bound holds for all of them. A sum of chances is an upper bound for *or*. It is exact when the events are disjoint. And if the sum is $1$ or more, as with Oliver's six dice, it says nothing that we did not know.

One can turn this around, and then it is a rule for signs. A sign is wrong with a small chance. Take two signs, one right with the chance $0.9$ and the other with $0.8$. At least one is wrong with a chance of at most $0.1+0.2=0.3$, so both are right with a chance of at least $0.7$. With more signs the bound gets smaller, and in the end it is $0$ or less and says nothing.

![Figure 5. The sum runs straight through the ceiling. The exact chance bends below it.](figs/05-en.svg)

::: {.verse}
**The Council Orders Paint**

| "The truth hangs five times in the fog,
|     And paint is dear," they said.
| "So paint one sign and hang it up
|     For all of them instead."
|
| The painter frowned. "Each sign is right
|     More often than it's not.
| But ask all five of them at once,
|     And nothing's in the pot."
|
| She took a board, she took a brush,
|     And wrote, for all to see:
| "The tiger is in one of five."
|     The full stop came for free.
:::

## The road so far

![Figure 6. Three rules on the wall, and what followed from them today.](figs/06-en.svg)

The council got its large sign. It hangs in the square and says: *The tiger is in one of the five places.* It has the chance $1$, and it cost less than five signs.

In the evening Oliver still had the cup of dice before him. With four dice the chance of a six is $0.518$, with six $0.665$, with seven $0.721$. With each further die it gets better, and it never gets to $1$. But suppose somebody throws without end. Then a six comes at some time, everybody says so. Is that certain? In the table the chance never gets to $1$. Where should the missing part come from?

## The mathematical secret

> Let $A,B,A_1,A_2,\dots$ be events. From the three rules follows:
>
> **Opposite.** $\mathbb P(A^{\mathsf c})=1-\mathbb P(A)$.
>
> **Larger event.** If $A\subseteq B$, then $\mathbb P(A)\le\mathbb P(B)$ and $\mathbb P(B\setminus A)=\mathbb P(B)-\mathbb P(A)$. So no chance is above $1$.
>
> **Or.** $\mathbb P(A\cup B)=\mathbb P(A)+\mathbb P(B)-\mathbb P(A\cap B)$.
>
> For three events one adds the three chances, takes away the three overlaps of two, and adds the overlap of all three again. An outcome that lies in all three was added three times and taken away three times, so it is missing once.
>
> **Union bound.** $\mathbb P(A_1\cup A_2\cup\cdots)\le\mathbb P(A_1)+\mathbb P(A_2)+\cdots$, for finitely many events and for endless lists.
>
> **And.** $\mathbb P(A\cap B)\ge\mathbb P(A)+\mathbb P(B)-1$.
>
> *Why the bound holds:* let $B_k$ be the event that $A_k$ happens and none of $A_1,\dots,A_{k-1}$. The events $B_k$ are disjoint, they have the same union as the $A_k$, and $\mathbb P(B_k)\le\mathbb P(A_k)$.

How to read the signs: $A\subseteq B$ says *whenever $A$ happens, $B$ happens too*. $B\setminus A$ is what is in $B$ and not in $A$. The bound for *or* does not ask if the events depend on each other. The number $1-\left(\tfrac56\right)^6$ does: it assumes that no die listens to the others.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Opposite | A strip without one piece | Find the chance of *at least one* |
| Larger event | Garden, or garden and tea house | Compare chances without knowing them |
| Inclusion and exclusion | The cell (6,6) paid twice | Add events that overlap |
| Union bound | The first dark lamp on the road | A safe upper bound without knowing the wires |
| And of good promises | The signs, one after another | See how *probably* gets used up |

## Think about it

1. Among the numbers from $1$ to $30$, how many can be divided by $2$, by $3$ or by $5$? Add and take away, and count the overlap of all three.
2. On a list of a hundred statements each is right with the chance $0.99$. What does the bound say about the chance that all are right?
3. Of a hundred guests seventy take tea and sixty take coffee. How many at least take both? How many at most?

::: {.answers}
**Answers.** 1. There are $15$, $10$ and $6$. In pairs they share $5$, $3$ and $2$, and the number $30$ is in all three. So $15+10+6-5-3-2+1=22$. 2. Each statement is wrong with the chance $0.01$, and a hundred of these have the sum $1$. So the bound says only that at least one is wrong with a chance of at most $1$, and this we knew. For *all are right* it says at least $1-1=0$, and that is no help either. If the statements do not depend on each other, all are right with the chance $0.99^{100}\approx0.366$. 3. At least $70+60-100=30$, because only a hundred guests are there. At most $60$, if all who take coffee take tea as well.
:::

## History notes

**Mr. Pepys asks Mr. Newton.** In November 1693 Samuel Pepys asked Isaac Newton which of three things is the easiest: at least one six with six dice, at least two with twelve, or at least three with eighteen. Pepys had thought it was the third. Newton answered in three letters that it is the first. His exact count for the first two was right, and today one writes the three chances as $0.665$, $0.619$ and $0.597$. He also gave a short reason without a count, and this reason was wrong, as Stephen Stigler showed in 2006. It would also fit some loaded dice for which the answer is another one.

*Source: Stephen M. Stigler, "Isaac Newton as a Probabilist", Statistical Science 21 (2006), 400-403, arXiv math/0701089.*

**A serious possibility.** In March 1951 a report for the government of the United States said that an attack on Yugoslavia in that year "should be considered a serious possibility". Sherman Kent had worked on it. When somebody asked him what odds this meant, he said about $65$ to $35$. The reader had taken it for much less. Then Kent asked his colleagues, who had all agreed to the sentence. The lowest had thought of about $20$ to $80$ and the highest of $80$ to $20$. The town in the fog puts a number beside the word *probably*, and this story shows what for.

*Source: Sherman Kent, "Words of Estimative Probability", Studies in Intelligence, on cia.gov.*
