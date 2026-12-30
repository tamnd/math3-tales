---
title: The Kitchen over Lock Eleven
form: 2
quote: "Ring as much as you like. Whoever sleeps over lock eleven sleeps through everything."
by: "Kolumm, through the bedroom door"
---

Kolumm is asleep. On the kitchen table lie his three brass forks, the bell, a pack of cards and a strip of paper that he cut from an old form. The cheese is on its shelf, and it is dry. Anybody who comes in may try the things out, but the bell goes back to its place afterwards.

## The laboratory

### 1. The keeper's fork

The fork asks only one thing: are two marks nearer to each other than its prongs? You ring the bells. *Find the first bell from which the fork fits on any two later marks*, the mark of that bell included. Do it for three locks. In lock one bell $n$ adds $\frac1{n^2}$ metres. In lock eight $\frac1n$ goes in and out by turns. In lock nine $\frac1n$ is added each time.

Guess first: which of the three locks needs the latest bell for the fork of one centimetre?

::: {.play #keepers-fork}
![](figs/01-en.svg)

**From which bell on does the fork fit?** Choose a lock and a fork, then move the bell. The lower prong is held at the lowest mark that is still to come.

On paper it goes like this. Write the marks of lock eight one below the other with a calculator: $1$, $0.5$, $0.833$, $0.583$ and so on. Cut a slit of $10$ centimetres into a piece of card, draw the wall in its real size on a roll of wallpaper, and hold the card against the late marks.
:::

This is what comes out. Read it after your guess.

| Lock | Fork of 50 cm | Fork of 10 cm | Fork of 1 cm |
|---|---:|---:|---:|
| Lock one | bell 2 | bell 10 | bell 100 |
| Lock eight | bell 2 | bell 10 | bell 100 |
| Lock nine | never | never | never |

The first two rows are equal, although the water in lock one creeps up and the water in lock eight swings. That is no accident. In lock eight two neighbours are the worst pair, and from bell $n$ on they are $\frac1{n+1}$ apart. In lock one we look at all that is still to come after bell $n$. The piece of bell $k$ is less than $\frac1{(k-1)k}$, and that is $\frac1{k-1}-\frac1k$. If one adds these differences, everything in the middle cancels, and $\frac1n$ is left. In the same way one finds that more than $\frac1{n+1}$ is still to come. So at bell $9$ it is still more than $\frac1{10}$, and at bell $10$ it is less.

In lock nine the slider comes to its end, and the fork still does not fit. A longer slider would not help. From bell $n$ to bell $2n$ there are $n$ pieces, each at least $\frac1{2n}$, so the marks $n$ and $2n$ are at least half a metre apart. This no slider can show. It takes a proof.

### 2. Ten cards in a row

Take the cards from ace to ten, the ace counts as $1$. Shuffle them and lay them in a row. Now look for four cards that *rise* from left to right, or four that *fall*. They need not lie side by side. Shuffle again, as often as you like. Can you lay the ten cards so that there is neither the one nor the other?

![Figure 1. The blue cards 1, 2, 6, 8 rise. Below each card stands how long a rising run and a falling run can be if it ends there.](figs/02-en.svg)

You can't, and two small numbers below each card show why. The first says how long a rising run can be that ends with this card, the second does the same for falling runs. *Two different cards never have the same pair of numbers.* If the later card is higher, one can add it to each rising run that ends with the earlier card, so its first number is greater. If it is lower, its second number is greater. Now suppose that no run is longer than three. Then only the numbers $1$, $2$ and $3$ can be used, and that makes $3\cdot3=9$ pairs. Ten cards need ten.

With nine cards one can escape: $3,2,1,6,5,4,9,8,7$. The gull did the same with an endless list. There the lookouts gave us an endless part that goes only one way. Ten cards give a small piece of that, and one can hold it in the hand.

### 3. One third without a ruler

Cut a strip of paper $30$ centimetres long. Somebody wants it in three equal parts. Mark the first third by eye, and guess badly on purpose, for example at $14$ centimetres. Then do this:

1. Fold the *right* end to your mark, press, and unfold. That gives a crease.
2. Fold the *left* end to this crease, press, and unfold. That gives a new mark.
3. Forget the old mark and begin again with the new one.

![Figure 2. Three rounds, with a bad guess at the start. The dashed crease is only a helper.](figs/03-en.svg)

| Round | Mark before (cm) | Helping crease (cm) | New mark (cm) | Error left (cm) |
|---:|---:|---:|---:|---:|
| 1 | 14 | 22 | 11 | 1 |
| 2 | 11 | 20.5 | 10.25 | 0.25 |
| 3 | 10.25 | 20.125 | 10.0625 | 0.0625 |

After three rounds the error is less than a millimetre, and the paper has measured nothing. The first fold finds the middle between the mark $m$ and $30$, the second one halves that, so the new mark is $\frac{m+30}4$. The marks fall and stay above $10$. So they have a limit $L$, by the theorem of lock one. And as with the side of the square cloth, the rule must hold for the limit too: $L=\frac{L+30}4$, which gives $L=10$. Try it once more with a guess of $5$. What do the marks do now?

## Puzzles

The first ones are easy. For the last two, make yourself a cup of tea.

1. A lock gets $\frac12$, $\frac14$, $\frac18$ of a metre and so on. How much is missing from one metre after bell $n$? From which bell on does the fork of one centimetre fit?
2. For each case name a list, or say why there is none. (a) Bounded, but without a limit. (b) With a limit, but neither increasing nor decreasing. (c) Increasing and bounded, but without a limit.
3. Where do $\left(1+\frac1n\right)^{n+5}$ and $\left(1+\frac1{2n}\right)^{2n}$ go? No calculator is needed.
4. A list has marks at $\sqrt n$. Show that the steps get smaller than any fork. Does it converge?
5. In a list the even bells go to a number $A$, the odd bells to a number $B$, and the bells $3,6,9,\dots$ also go to some number. Show that the whole list converges.
6. Find a list for which *every* number from $0$ to $1$ is a place to which some part goes. What are its limit superior and its limit inferior?
7. Two restless locks flow into one basin, and their marks are added. Show that the limit superior of the sum is at most the sum of the two limits superior. Find an example in which it is less.
8. A list begins with $1$, and the next number is always $1+\frac1{\text{the last one}}$. So it goes $1,2,\frac32,\frac53,\frac85$. It jumps up and down. Show that each step is at most half as long as the one before. Where does it go?

::: {.answers}
**Answers.**

1. What is missing is $\frac1{2^n}$. The fork fits from bell $7$ on, for then less than $\frac1{128}$ metre is still to come. At bell $6$ it is $\frac1{64}$, about $1.6$ centimetres, and that is too much.
2. (a) Lock eleven, or simply $1,-1,1,-1$ and so on. (b) Lock eight. (c) There is none. That is the theorem of lock one.
3. Both go to $e$. The first is $\left(1+\frac1n\right)^n$ times five factors that all go to $1$. The second is the even part of the list from lock two, and each part goes where the whole goes.
4. One has $\sqrt{n+1}-\sqrt n=\frac1{\sqrt{n+1}+\sqrt n}$, and that goes to $0$. But the marks $n$ and $4n$ are $\sqrt n$ apart, so no fork fits. The list goes beyond every height.
5. The bells $6,12,18,\dots$ belong to the even ones and to the threes, so the threes go to $A$. The bells $3,9,15,\dots$ are odd and also belong to the threes, so the threes go to $B$. Hence $A=B$. From some bell on both the even and the odd marks are near to it, and so are all.
6. Go from $0$ to $1$ in steps of $\frac12$, then in steps of $\frac13$, then of $\frac14$ and so on: $0,\frac12,1,0,\frac13,\frac23,1,0,\frac14$. In the round with steps of $\frac1k$ there is a mark at most $\frac1k$ away from any given number. The two numbers are $1$ and $0$.
7. Let $A$ and $B$ be the two limits superior. From some bell on the marks are below $A+\varepsilon$ and $B+\varepsilon$, so the sum is below $A+B+2\varepsilon$, for each $\varepsilon$. For $1,-1,1,-1$ and $-1,1,-1,1$ the sum is always $0$, but $A+B=2$.
8. All numbers are at least $1$. If $a$ is followed by $b=1+\frac1a$, then $ab=a+1\ge2$. The next step has the length $\left|\frac1b-\frac1a\right|=\frac{|a-b|}{ab}$, at most half of $|a-b|$. So it is a Cauchy sequence with a limit $L$, and $L=1+\frac1L$ gives $L=\frac{1+\sqrt5}2$, about $1.618$.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| Does it stop, if it only rises? | Yes, if it is bounded. The limit is the supremum | Without a wall it goes beyond every height |
| What is $e$? | The limit of $\left(1+\frac1n\right)^n$, about $2.718$ | The base goes to $1$, but the power grows too |
| It jumps about, but stays on the wall. What is left? | A part of it converges (Bolzano and Weierstrass) | There can be more than one such place |
| How does one see a limit without knowing it? | Any two late marks are near to each other (Cauchy) | Not only neighbours, all late pairs |
| It never rests. What can one say? | $\limsup$ and $\liminf$, the highest and the lowest habit | A habit is not a record |
| When is it at rest after all? | When both are the same number | |

All these answers stand on one floor. The real numbers have no gaps, so each bounded set has a supremum. On a wall made only of fractions, the first, the third and the fourth row would be false.

::: {.verse}
**While the Keeper Sleeps**

| A water that rises and stays in its box
| Must stop, though it never says where.
| A gull that is kept on the wall by the locks
| Comes back to some place that is there.
|
| And if all the late marks are close, they will go
| To one single place on the wall.
| And if they won't rest, there's a high and a low
| At which they still knock, after all.
|
| So put out the lamp and go up to your bed,
| You needn't sit up for the bell.
| You know what they'll do, all the marks still ahead,
| And you know it uncommonly well.
:::

## The next door

Alice had the strip in her hand and was looking at her marks: $14$, $11$, $10.25$, $10.0625$. She did not write down where the mark was. She wrote down how far it had moved each time. First $3$ centimetres, then $0.75$, then $0.1875$, always a quarter of the last move. In the end the mark stands at $10$. So all the moves together must be as long as the way from $14$ to $10$:

$$3+\frac34+\frac3{16}+\frac3{64}+\cdots=4.$$

![Figure 3. The moves of the mark, one behind the other. They fill four centimetres.](figs/04-en.svg)

She showed it to Oliver. Endlessly many numbers stood there, none of them was zero, and the sum was $4$. He said that this was cheating, because nobody could have added them. Then they both thought of the locks. In each of them the water had been such a sum all the time. Bell after bell something was added, and the mark on the wall was the sum so far.

So far they had always looked at the marks. But often one has only the list of the pieces, like a bill on which the total is missing. In lock one the pieces were small, and the water stopped. In lock nine they were small too, and it ran over every wall. What do endlessly many small steps add up to, and can one see it from the steps?
