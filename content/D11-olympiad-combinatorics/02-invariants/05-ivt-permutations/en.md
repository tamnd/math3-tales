---
title: A Prize for 14 and 15
form: 2
quote: "I had it on Thursday. Then somebody sneezed."
by: "The ninth person in the queue"
---

Everybody in the queue had nearly done it. Alice and Oliver heard it from eleven people in turn while they were waiting at the stand of Edmund & Sons. One gentleman had even done it completely, last Thursday, but he had been alone and could not say any more how. So that nobody had to stand all day, the man with the cups had put a cup with a number on the counter for each of those waiting, and the cups stood in line in their place. He had drawn a cup himself, for he wanted the prize as well. It was a lamp with a blue glass, and for the lamp one only had to slide two small tiles into the right order.

Why, then, was the lamp still standing there?

## Two tiles and one gap

In a flat box lie fifteen square tiles in four rows of four. One place is empty, the last one. In each step one slides a tile into the gap from the left, from the right, from above or from below. The tiles cannot be lifted out. Tile $14$ and tile $15$ stand in each other's places, and all the others are right. Whoever brings them all in order, with the gap in its corner again, gets the lamp.

![Figure 1. On the left the box as it lies on the counter. On the right the box that wins the lamp.](figs/01-en.svg)

You can play this at home. Draw four rows of four squares, write the numbers from $1$ to $15$ on slips of paper, and slide them as they slide in the box. Ten minutes are enough for a first meeting.

Oliver's number came up. He did not touch the upper rows at all, and after $16$ steps the $14$ lay in front of the $15$. The queue held its breath. Then he looked one row higher. There lay the $12$ in front of the $11$.

![Figure 2. Oliver's box after 16 steps. Now 14 and 15 are right, and 11 and 12 are not.](figs/02-en.svg)

"Breathe on the tiles," advised a lady, and somebody else knew that it only worked from the left. Oliver put $11$ and $12$ right, and then $14$ and $15$ had changed back. It was as if the box always kept one wrong pair in reserve. Is this clumsiness, or is it a law?

## The pairs in the wrong order

To find out one needs a number that says how untidy a box is. Read the tiles row by row like a book, as one long line. Then take every possible pair of tiles. If the larger one comes first, the pair is a wrong one. In the box on the counter there is exactly one wrong pair, $15$ before $14$. The gap is counted too, as if it were a tile with the number $16$. In the winning box it stands at the very end, so nothing is wrong there, and the number of wrong pairs is $0$.

What does one step do? The gap changes places with one tile. That is a **swap**: two things change places, and all the others stay. If the gap moves sideways, the two stand side by side in the line. If it moves up or down, three other tiles lie between them. So we must know what a swap does to the number of wrong pairs, even if the two things are far apart.

Here the cups on the counter helped, the numbered ones that were holding the places in the queue. Six of them stood in the order $2,5,3,6,1,4$, for people had been pushing. The wrong pairs are $2$ and $1$, $5$ and $3$, $5$ and $1$, $5$ and $4$, $3$ and $1$, $6$ and $1$, $6$ and $4$, so there are $7$. Now cup $5$ and cup $1$ shall change places. Let them walk, in such a way that only neighbours ever pass each other.

![Figure 3. Cup 5 walks to the place of cup 1, and then cup 1 walks back. On the right stands the number of wrong pairs in each row.](figs/03-en.svg)

When two neighbours pass each other, only this one pair changes, for everybody else still sees both of them on the same side as before. So the number of wrong pairs goes up by $1$ or down by $1$, and it changes from odd to even or from even to odd. Cup $5$ needs three such steps. Cup $1$ needs only two for its way back, for the $5$ has already passed it. Together these are five changes, and after five changes odd has become even. And so it is for all distances:

| Things in between | Steps there | Steps back | Together |
|---:|---:|---:|---:|
| $0$ | $1$ | $0$ | $1$ |
| $1$ | $2$ | $1$ | $3$ |
| $2$ | $3$ | $2$ | $5$ |
| $3$ | $4$ | $3$ | $7$ |

The way there is always one step longer than the way back. So the total is always odd. Each swap, near or far, turns an even number of wrong pairs into an odd one, and an odd one into an even one.

## The gap comes home

Now we only need to watch the gap. It starts in its corner, walks about, and at the end it must be in its corner again. For each step to the left it has to make one to the right, and for each step up one down. So when it is home, it has made an even number of steps.

![Figure 4. A walk of the gap. Each step leads from a white square to a grey one or back, and so the gap is home only after an even number of steps.](figs/04-en.svg)

Put the two things together. The box starts with one wrong pair.

| Steps so far | Number of wrong pairs | Can the gap be at home? |
|---|---|---|
| $0$ | $1$, odd | yes |
| $1,3,5,\dots$ | even | no |
| $2,4,6,\dots$ | odd | yes |

Whenever the gap is at home, the number of wrong pairs is odd. But the winning box has $0$ wrong pairs, and $0$ is even. So nobody will win the lamp, neither with patience nor from the left. Such a fact that no step can change is called an **invariant**. Here it ties two things together. The first is the number of wrong pairs. The second is how many steps the gap is away from home. This distance is odd after an odd number of steps and even after an even number, for each step leads from a white square to a grey one or back. So of the two numbers one is always odd and the other even.

::: {.verse}
**The Gap**

| The gap goes up and must come down,
|     Goes left and must go right.
| An even walk around the town
|     Has brought it home tonight.
|
| With every step two things change place,
|     And odd and even trade.
| An even walk can not erase
|     The odd with which we played.
|
| One wrong pair stood there at the start.
|     None wrong? That's even, so
| The box keeps those two worlds apart,
|     However tiles may go.
:::

## What if two pairs are wrong?

Alice wanted to help the gentleman from Thursday. Perhaps his box had been a little different. Suppose $1$ and $2$ have changed places as well. Then there are two wrong pairs, and two is an even number. Our count has no objection any more.

![Figure 5. Here 1 and 2 are swapped as well. Two wrong pairs are an even number, and the invariant forbids nothing.](figs/05-en.svg)

But is the way there as well? Our count cannot say that, for it knows only how to forbid. For this one needs somebody who shows how to slide. It has been done: every box with the gap at home and an even number of wrong pairs can be put in order. We take it on trust here, for the proof is a longer piece of work; the history note tells whose it is. For small boxes one can go through all positions, and somebody has done so.

| Box | All positions | Can be reached from the ordered box |
|---|---:|---:|
| $2$ rows of $2$, three tiles | $24$ | $12$ |
| $2$ rows of $3$, five tiles | $720$ | $360$ |
| $3$ rows of $3$, eight tiles | $362{,}880$ | $181{,}440$ |

Each time it is exactly half, and in the other half $0$ wrong pairs never come. In the smallest box one can see it with the eye. There the gap can only go round and round, and each half is a ring of twelve.

![Figure 6. All 24 positions of the smallest box, in two rings. Each step leads to the next box of the same ring, and no step leads to the other one.](figs/06-en.svg)

How do we recognise such problems? Each move swaps two things, and at the end an order is wanted. Then count the moves and the wrong pairs. This also helps with the cups. They stand in the order $2,5,3,6,1,4$, with $7$ wrong pairs, and somebody wants to sort them with exactly ten swaps of any two cups. He may save himself the trouble: ten swaps leave the number odd. One swap is not enough, but with three it can be done, and so with five, with seven and with every larger odd number.

## The road so far

Alice wrote the reason on a card, and the young salesman read it twice. He was pale at first, and then he was very much relieved, for they had only this one lamp, and it was borrowed. He put the card next to the box. The queue stayed where it was. After all, everybody in it had nearly done it.

![Figure 7. From one wrong pair to a box that keeps two worlds apart.](figs/07-en.svg)

The man with the cups collected his cups, for it was getting dark. Behind the stand is the big door that leads out of the arcade, and over the door hangs a row of twelve lamps, which are not borrowed. Eleven of them were burning. Oliver counted them twice, and then he saw the levers.

## The mathematical secret

> **Each swap of two things in a row changes the number of wrong pairs by an odd number. So if the order must be right after an even number of swaps, the number of wrong pairs must be even at the start.**

An arrangement of things in a row is called a permutation, and a wrong pair is called an inversion. Let $I$ be the number of inversions, and let $s$ be the number of swaps that have been made. If $I_0$ is the number at the start, then always

$$
I\equiv I_0+s\pmod 2
$$

One reads it so: $I$ and $I_0+s$ are both even or both odd. In the box on the counter $I_0=1$, and $s$ is even when the gap is at home. So $I$ is odd, and $I=0$ is impossible. The number of steps in a swap with $k$ things in between is

$$
(k+1)+k=2k+1
$$

and this is odd for every $k$, also for $k=0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Wrong pairs | The $5$ stands before the $3$ | To say with a number how untidy a row is |
| A swap is odd | Three steps there, two steps back | To follow odd and even through each move |
| The gap as number $16$ | A tile that nobody can see | To make each step a swap |
| The gap comes home | White square, grey square | To know that the number of steps is even |
| Two halves | Two rings of twelve | To see that an order can be out of reach for ever |

## Think about it

1. Somebody has put the tiles in backwards: $15,14,13$ and so on down to $1$, and the gap is at the end. Can this box be put in order?
2. Four cups stand in the order $2,3,4,1$. In how few swaps can you sort them? Can it be done in exactly four swaps, or in exactly five?
3. For the box on the counter somebody proposes another goal. The gap is to be in the first place, top left, and after it come $1,2,3$ and so on to $15$. Does our count forbid that?

::: {.answers}
**Answers.**

1. Each pair is wrong, and there are $\frac{15\cdot14}2=105$ pairs. This is odd, and the gap is at home. So it cannot be done.
2. The wrong pairs are $2$ and $1$, $3$ and $1$, $4$ and $1$, so there are three. Three swaps do it: swap the $1$ with the $4$, then with the $3$, then with the $2$. One swap is not enough, since no cup stands in its right place and one swap moves only two. Two and four are even and never fit. Five do it: swap any two cups, swap them back, and then make the three.
3. No. The gap is $3$ columns and $3$ rows away from home, so it has made an even number of steps, and the number of wrong pairs must still be odd. At the goal the $16$ stands before all $15$ tiles, which makes $15$ wrong pairs, an odd number. So nothing is forbidden. By the half of the theorem that we took on trust it can really be done.
:::

## History notes

**Two halves of a paper.** In 1879 the *American Journal of Mathematics* printed two notes about the box with fifteen tiles. In the first one W. W. Johnson showed why the odd positions cannot be put in order. In the second one W. E. Story showed that all the even ones can. The editors added an excuse for treating a game: it had been before the American public for some weeks, and had taken the attention of nine out of ten persons of both sexes and of all ages and conditions. So the first note deals with one half of the positions, and the second with the other half.

**Who had the idea?** For a long time the puzzle was believed to be the work of Sam Loyd, who told of a prize of a thousand dollars for $14$ and $15$. He first claimed it as his own in 1891. Later research found that he had not invented it. It was Noyes Chapman, the postmaster of Canastota in the state of New York, who applied for a patent in March 1880, and by July of that year the great craze was over. Loyd's thousand dollars were never in danger.

*Source: Aaron F. Archer, "A Modern Treatment of the 15 Puzzle", American Mathematical Monthly, 1999; Eric W. Weisstein, "15 Puzzle", MathWorld.*
