---
title: The Kitchen over Lock Eleven
form: 2
quote: "Ring as much as you like. Whoever sleeps over lock eleven sleeps through everything."
by: "Kolumm, through the bedroom door"
---

Kolumm is asleep. On the kitchen table lie three of his brass forks, the bell, a pack of cards and a strip of paper that he cut from an old form. The cheese is on its shelf, and it is dry. Anybody who comes in may try the things out, but the bell goes back to its place afterwards.

## The laboratory

### 1. The keeper's fork

The fork asks only one thing: are two marks nearer to each other than its prongs? You ring the bells. *Find the first bell from which the fork fits on any two later marks*, the mark of that bell included. Do it for three locks. In lock one bell $n$ adds $\frac1{n^2}$ metres. In lock eight $\frac1n$ goes in at odd bells and out at even bells. In lock nine $\frac1n$ is added each time.

Guess first: which of the three locks needs the latest bell for the fork of one centimetre?

::: {.play #keepers-fork}
![](figs/01-en.svg)

**From which bell on does the fork fit?** Choose a lock and a fork, then move the bell. The lower prong is held at the lowest mark that is still to come. The picture shows lock one, from bell 5 and from bell 10. An orange mark does not go into the fork.

On paper it goes like this. Write the marks of lock eight one below the other with a calculator: $1$, $0.5$, $0.833$, $0.583$ and so on. Cut a slit of $10$ centimetres into a piece of card, draw the wall in its real size on a roll of wallpaper, and hold the card against the late marks.
:::

This is what comes out. Read it after your guess.

| Lock | Fork of 50 cm | Fork of 10 cm | Fork of 1 cm |
|---|---:|---:|---:|
| Lock one | bell 2 | bell 10 | bell 100 |
| Lock eight | bell 2 | bell 10 | bell 100 |
| Lock nine | never | never | never |

The first two rows are equal, although the water in lock one creeps up and the water in lock eight swings. That is no accident. In lock eight the worst pair from bell $n$ on is mark $n$ and its neighbour, and they are $\frac1{n+1}$ apart. For $n=9$ that is exactly ten centimetres, and an exact fit does not count. For $n=10$ it is less.

In lock one we look at all that is still to come after bell $n$. The piece of bell $k$ lies between two differences:

$$\frac1k-\frac1{k+1}=\frac1{k(k+1)}<\frac1{k^2}<\frac1{(k-1)k}=\frac1{k-1}-\frac1k.$$

Add these for all $k$ from $n+1$ on. In the middle everything cancels. On the left $\frac1{n+1}$ remains, and on the right $\frac1n$. So after bell $9$ more than $\frac1{10}$ is still to come, and after bell $10$ less than $\frac1{10}$.

In lock nine the slider comes to its end, and the fork still does not fit. On paper you would run out of paper. From bell $n$ to bell $2n$ there are $n$ pieces, each at least $\frac1{2n}$, so the marks $n$ and $2n$ are at least half a metre apart, however large $n$ is. No slider can show that for all bells. The proof can.

### 2. Ten cards in a row

Take the cards from ace to ten, the ace counts as $1$. Shuffle them and lay them in a row. Now look for four cards that *rise* from left to right, or four that *fall*. They need not lie side by side. Shuffle again, as often as you like. Can you lay the ten cards so that there is neither the one nor the other?

![Figure 1. The blue cards 1, 2, 6, 8 rise. Below each card stands how long a rising run and a falling run can be if it ends there.](figs/02-en.svg)

You can't, and two small numbers below each card show why. The first says how long a rising run can be that ends with this card, the second does the same for falling runs. *Two different cards never have the same pair of numbers.* If the later card is higher, one can add it to each rising run that ends with the earlier card, so its first number is greater. If it is lower, its second number is greater. Now suppose that no run is longer than three. Then only the numbers $1$, $2$ and $3$ can be used, and that makes $3\cdot3=9$ pairs. Ten cards need ten.

With nine cards one can escape: $3,2,1,6,5,4,9,8,7$. With the gull we met the same thing on an endless list. There one can't escape at all: the lookouts always gave us a subsequence that goes only one way. The ten cards are a small piece of that theorem, and one can hold it in the hand.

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

After three rounds the error is less than a millimetre, and the paper has measured nothing. The first fold puts the crease in the middle between the mark $m$ and $30$, that is at $\frac{m+30}2$. The second fold halves the way from $0$ to the crease, so the new mark is at $\frac{m+30}4$. How far is that from $10$?

$$\frac{m+30}4-10=\frac{m-10}4.$$

So each round leaves a quarter of the error. The marks fall and stay above $10$. So they have a limit $L$, by the theorem of lock one. And as with the side of the square cloth, the rule must hold for the limit too: $L=\frac{L+30}4$, which gives $L=10$. Try it once more with a guess of $5$. What do the marks do now? You find it at the top of the answers.

## Puzzles

The first ones are easy. For the last two, make yourself a cup of tea.

1. A lock gets $\frac12$, $\frac14$, $\frac18$ of a metre and so on. How much is missing from one metre after bell $n$? From which bell on does the fork of one centimetre fit?
2. For each case name a list, or say why there is none. (a) Bounded, but without a limit. (b) With a limit, but neither increasing nor decreasing. (c) Increasing and bounded, but without a limit.
3. Where do $\left(1+\frac1n\right)^{n+5}$ and $\left(1+\frac1{2n}\right)^{2n}$ go? No calculator is needed.
4. A list has marks at $\sqrt n$. Show that the steps get smaller than any fork. Does it converge?
5. In a list the even bells go to a number $A$, the odd bells to a number $B$, and the bells $3,6,9,\dots$ also go to some number. Show that the whole list converges.
6. Find a list for which *every* number from $0$ to $1$ is a place to which some subsequence goes. What are its limit superior and its limit inferior?
7. Two restless locks flow into one basin, and their marks are added. Show that the limit superior of the sum is at most the sum of the two limits superior. Find an example in which it is less.
8. A list begins with $1$, and the next number is always $1+\frac1{\text{the last one}}$. So it goes $1,2,\frac32,\frac53,\frac85$. It jumps up and down. Show that each step is at most half as long as the one before. Where does it go?

*Hints.* 5: Which bells belong to two of the three lists at once? 6: Walk from $0$ to $1$ again and again, each time with smaller steps. 7: Take a width $\varepsilon$ and use the first line of the limit superior for each of the two locks. 8: If $b=1+\frac1a$, how large is the product $ab$?

::: {.answers}
**Answers.** The strip with the guess $5$: the creases are at $17.5$, $19.375$ and $19.84375$, and the marks at $8.75$, $9.6875$ and $9.921875$. This time the marks rise and stay below $10$. The error is $5$, then $1.25$, then $0.3125$, again a quarter each time.

1. What is missing is $\frac1{2^n}$. The fork fits from bell $7$ on, for then less than $\frac1{128}$ metre is still to come. At bell $6$ it is $\frac1{64}$, about $1.6$ centimetres, and that is too much.
2. (a) Lock eleven, or simply $1,-1,1,-1$ and so on. (b) Lock eight. (c) There is none. That is the theorem of lock one.
3. Both go to $e$. The first is $\left(1+\frac1n\right)^n$ times five factors that all go to $1$. The second is what is left of the list from lock two if one keeps only the numbers at the even places. That is a subsequence, and it goes where the whole list goes.
4. One has $\sqrt{n+1}-\sqrt n=\frac1{\sqrt{n+1}+\sqrt n}$, and that goes to $0$. But the marks $n$ and $4n$ are $\sqrt n$ apart, so no fork fits. The list goes beyond every height.
5. Let $C$ be the number to which the bells $3,6,9,\dots$ go. The bells $6,12,18,\dots$ are a subsequence of them, so they go to $C$. But they are even bells too, so they go to $A$. Hence $A=C$. In the same way the bells $3,9,15,\dots$ are odd, and so $B=C$. So the even and the odd bells go to the same number. For each $\varepsilon$ the even marks are less than $\varepsilon$ away from it from some bell on, and the odd marks from another bell on. From the later of the two bells on this holds for all marks.
6. Go from $0$ to $1$ in steps of $\frac12$, then in steps of $\frac13$, then of $\frac14$ and so on: $0,\frac12,1,0,\frac13,\frac23,1,0,\frac14$. Take any number $x$ from $0$ to $1$. In the round with steps of $\frac1k$ some mark is at most $\frac1k$ away from $x$. Choose one such mark from each round. These marks form a subsequence, and it goes to $x$. The limit superior is $1$, the limit inferior is $0$.
7. Let $A$ and $B$ be the two limits superior. From some bell on the marks are below $A+\varepsilon$ and $B+\varepsilon$, so the sum is below $A+B+2\varepsilon$. Hence its limit superior is at most $A+B+2\varepsilon$. This holds for each $\varepsilon$, however small, and so it is at most $A+B$. For $1,-1,1,-1$ and $-1,1,-1,1$ the sum is always $0$, but $A+B=2$.
8. All numbers are at least $1$. If $a$ is followed by $b=1+\frac1a$, then $ab=a+1\ge2$. The next step has the length $\left|\frac1b-\frac1a\right|=\frac{|a-b|}{ab}$, at most half of $|a-b|$. The steps are at most $1,\frac12,\frac14,\frac18$ and so on. Then all steps that are still to come make together at most twice the next one, and that goes to $0$. So any two late marks are near to each other. It is a Cauchy sequence, it has a limit $L$, and $L=1+\frac1L$ gives $L=\frac{1+\sqrt5}2$, about $1.618$.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| Does it stop, if it only rises? | Yes, if it is bounded. The limit is the supremum | Without a wall it goes beyond every height |
| What is $e$? | The limit of $\left(1+\frac1n\right)^n$, about $2.718$ | The factor goes to $1$, but the power grows too |
| It jumps about, but stays on the wall. What is left? | A subsequence converges (Bolzano and Weierstrass) | There can be more than one such place |
| How does one see a limit without knowing it? | Any two late marks are near to each other (Cauchy) | Not only neighbours, all late pairs |
| It never rests. What can one say? | $\limsup$ and $\liminf$, the highest and the lowest habit | A habit is not a record |
| When is it at rest after all? | When both are the same number | |

All these answers need one thing. The real numbers have no gaps: each bounded set that is not empty has a supremum. On a wall made only of fractions the first five answers would be lost. Rising water could stop at $\sqrt2$, and that is not on the wall. The number $e$ is not there either. The gull could gather at such a missing place, late marks could press together round it, and the highest habit could be missing.

::: {.verse}
**While the Keeper Sleeps**

| A water that rises but can't leave the lock
| Must settle. It won't tell you where.
| A gull that is fond of one wall by the dock
| Likes one spot, and keeps landing there.
|
| And if all the late marks are close, they will go
| To one single place on the wall.
| And if they won't rest, there's a high and a low,
| And no need to worry at all.
|
| So put out the lamp and lie down for the night,
| You needn't sit up for the bell.
| It rings on and on, but the forks have it right,
| And the cheese on its shelf is quite well.
:::

## The next door

Alice had the strip in her hand and was looking at her marks: $14$, $11$, $10.25$, $10.0625$. Beside them she wrote how far the mark had moved each time. First $3$ centimetres, then $0.75$, then $0.1875$, always a quarter of the last move. In the end the mark stands at $10$. So all the moves together must be as long as the way from $14$ to $10$:

$$3+\frac34+\frac3{16}+\frac3{64}+\cdots=4.$$

![Figure 3. The moves of the mark, one behind the other. They fill four centimetres. The pieces after the third one are too small for a number here.](figs/04-en.svg)

She showed it to Oliver. Endlessly many numbers stood there, none of them was zero, and the sum was $4$. He said that this was cheating, because nobody could have added them. Then they both thought of lock one, lock eight and lock nine. There the water had been such a sum all the time. At each bell something was added or let out, and the mark on the wall was the sum so far.

So far they had always looked at the marks. But often one has only the list of the pieces, like a bill on which the total is missing. In lock one the pieces were small, and the water stopped. In lock nine they were small too, and it ran over every wall. What do endlessly many small steps add up to, and can one see it from the steps?
