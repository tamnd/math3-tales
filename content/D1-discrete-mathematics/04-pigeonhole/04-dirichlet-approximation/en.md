---
title: The Lighthouse That Came Back
form: 2
quote: "I am not afraid of the dark. I only prefer to look at it from inside a light."
by: "Juno, pigeon number 10, as Gurrisk understood her"
---

Juno should have been home by six that Monday, and Gurrisk went to the window so often that the glass had a round spot from his nose.

She is a brave pigeon by day. At night she sits down wherever she is, and she flies only along the beam of the lighthouse, when it points at the pigeon house and she can see the whole way home. The beam need not hit the door. If it misses by no more than five degrees, she can still see the roof.

But the lighthouse was broken. Its lamp was meant to turn once between two flashes, and to flash each minute straight at the pigeon house. Now a wrong wheel had been put in. A rope runs around this wheel and around the small drum on which the lamp stands. The *diameter* of the wheel, which is the way across, was as long as the *circumference* of the drum, which is the way around. And the circumference of the wheel is $\pi$ times its diameter. So while the wheel turned once, which took a minute, it pulled the drum around $\pi$ times. That is $3.14159\ldots$ turns.

Three full turns do not matter, because a lamp that has turned three times looks where it looked before. What is left is $0.14159\ldots$ of a turn. A full turn has 360 degrees, so this is $50.973$ degrees. From one flash to the next the beam jumped on by this angle.

![Figure 1. The diameter of the wheel is as long as the circumference of the drum. One turn of the wheel makes the drum turn 3.14 times.](figs/01-en.svg)

Flash 0 still hit the pigeon house. "And when does it come back?" asked Gurrisk.

Exactly, it never comes back. The number $\pi$ is **irrational**: it is not a fraction of whole numbers, which we take on trust here, because the proof needs the tools of another volume. If the lamp stood exactly at the start after some number of flashes, say 50, then 50 times $\pi$ would be a whole number of turns, and $\pi$ would be a fraction with the bottom 50. So the beam never comes back exactly. A step of this kind we shall call a crooked step.

## Oliver runs

Oliver took a lantern for Juno and ran to the place on the shore where the light had been. When he arrived, it was somewhere else.

::: {.verse}
**Oliver and the Light**

| The light was here, so there he ran.
|     The light was somewhere new.
| He ran to that one. It was gone
|     Before he got there, too.
|
| He ran around the island once,
|     Six flashes and one more,
| And stood, with very little breath,
|     Close by the pigeons' door.
:::

That was at flash 7. He was so tired that he thought he had not moved at all. Alice had stayed on the steps with a compass and had written down where the beam pointed, in degrees from the pigeon house and always in the direction in which the lamp turned. Each number is the one before it plus $50.973$, and when it passes 360, a full turn is taken off.

| Flash | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| Degrees | 0 | 51.0 | 101.9 | 152.9 | 203.9 | 254.9 | 305.8 | 356.8 | 47.8 | 98.8 |

At flash 7 the beam is at $356.8$ degrees, only $3.2$ degrees short of the pigeon house. Was this luck, or does each crooked step do such a thing sooner or later?

## Pieces of a circle

A circle has no corner where the scissors could begin. But it can be cut like a cake. Alice drew it and cut it into nine pieces of 40 degrees, and she counted the line at the start of a piece to that piece. Ten flashes, from 0 to 9, go into nine pieces. So two of them are in the same piece, and they point less than 40 degrees apart.

![Figure 2. The ten flashes on the circle, and nine pieces of 40 degrees. Two pieces hold two flashes each.](figs/02-en.svg)

In her picture these were the flashes 1 and 8, at $51.0$ and $47.8$ degrees, and also 2 and 9. But this does not help Juno yet. Two flashes are near *each other*, and she wants one that is near the pigeon house.

But we can get the one from the other. From flash 1 to flash 8 the lamp made seven jumps, and after them it stood $3.2$ degrees behind the place where it had been. The lamp is a machine and does not know where it stands. Seven jumps do the same from every place: they always put it $3.2$ degrees back. So let it begin at the pigeon house, at flash 0. Seven jumps later, at flash 7, it is $3.2$ degrees short of the pigeon house. A subtraction has turned "near each other" into "near the start": $8-1=7$.

![Figure 3. The same seven jumps from two places. From flash 1 to flash 8, and from flash 0 to flash 7, the beam falls back by 3.2 degrees. The grey arc is the way of the seven jumps, without the full turns.](figs/03-en.svg)

The argument works for each angle, because nine pieces are too few for ten flashes, whatever the lamp does. So each lamp of this kind points within 40 degrees of its start again after at most nine minutes.

And if 40 degrees are too many? Cut finer. Juno needs 5 degrees, and $360/5$ is 72. Take 72 pieces and the 73 flashes from 0 to 72. Two are in one piece, and the number of jumps between them is at most 72. So Gurrisk could be sure on Monday evening, without knowing the angle, that Juno would see her road within 72 minutes. With this lamp it took seven. She came in at the window, ate from the right pocket, and wished to be told that she had been punctual.

## A little better than nine pieces

The nine pieces were Alice's choice, and one can do without them. The ten directions themselves cut the circle, into ten gaps, and the gaps together make 360 degrees. By the rule of Saturday one gap is at most the average, which is $36$ degrees. The two flashes at the ends of this gap are the pair that we want.

So with at most nine jumps the lamp comes within a tenth of a turn of its start. In the same way, with at most $n$ jumps it comes within $\frac1{n+1}$ of a turn, since the flashes 0 to $n$ make $n+1$ gaps. Can one promise more? Not for all lamps. If a lamp jumps by exactly 36 degrees, its first nine flashes after the start stay at least 36 degrees away.

![Figure 4. The circle, unrolled. The ten flashes make ten gaps, and the gaps have the average 36 degrees.](figs/04-en.svg)

## What the lamp knows about fractions

"Seven jumps are 22 turns," said Oliver. Each jump has three full turns, and seven jumps have 21. The rest of a jump is $0.14159\ldots$ of a turn, and seven of these rests make nearly one turn more, the one around the island that he had run. So he was nearly right. Seven jumps are $7\pi\approx21.99115$ turns, and $22$ turns would be $0.00885$ of a turn more, which is the $3.2$ degrees again. If $7\pi$ is nearly 22, then $\pi$ is nearly $22/7$. To get from $7\pi$ and 22 to $\pi$ and $22/7$ we divide by 7, and the mistake is divided by 7 too:

$$\frac{22}{7}-\pi=0.00126\ldots$$

Is this good for a fraction with the bottom 7? The fractions with this bottom stand on the number line with gaps of $1/7$. So the nearest one to any number is at most half a gap away, which is $1/14$ or about $0.071$. That is all that one can promise for the bottom 7 alone. The fraction $22/7$ is more than fifty times nearer than that.

![Figure 5. The number line near 3. The fractions with the bottom 7 stand far apart, and one of them is very near to the number. Below, this place is enlarged.](figs/05-en.svg)

The lamp explains why some bottoms are so good. Forget the exact numbers for a moment, and take only what the ten flashes promise: one of the first nine jumps ends within $\frac1{10}$ of a turn of the start. Here it is jump 7. So $7\pi$ misses a whole number, 22, by at most $\frac1{10}$. Divide by 7, and $\pi$ misses $22/7$ by at most $\frac1{70}$. This is less than $\frac1{49}$, which is $1/7^2$.

With letters it is the same. We take the flashes 0 to $n$, and some jump $q$, not above $n$, ends within $\frac1{n+1}$ of a turn of the start. So $q\pi$ misses a whole number $p$ by at most $\frac1{n+1}$. Divide by $q$, and $\pi$ misses $p/q$ by at most $\frac1{q(n+1)}$. Since $n+1$ is more than $q$, this is less than $1/q^2$.

| Fraction | Bottom $q$ | What any bottom $q$ gives, $1/(2q)$ | What the lamp promises for its $q$, $1/q^2$ | True mistake |
|---|---|---|---|---|
| 3/1 | 1 | 0.5 | 1 | 0.1416 |
| 9/3 | 3 | 0.1667 | 0.1111 | 0.1416 |
| 22/7 | 7 | 0.0714 | 0.0204 | 0.0013 |
| 333/106 | 106 | 0.0047 | 0.000089 | 0.000083 |
| 355/113 | 113 | 0.0044 | 0.000078 | 0.0000003 |

In the first row the promise is no help, for $1$ is more than $0.5$. For the bottom 2 the two are equal, and from 3 on the promise is the better one. But it does not hold for *each* $q$. The nearest fraction with the bottom 3 is $9/3$, and it misses $\pi$ by $0.1416$, which is more than $1/9$. The promise holds for some bottoms, and the lamp finds them. The last two rows were calculated by a machine. After 113 minutes the lamp is about a hundredth of a degree from its start.

## How many such fractions are there?

For $\pi$ there are endlessly many. Suppose that somebody has a finite list of them. None of them is equal to $\pi$, so each misses it by something, and there is a smallest miss. Now choose $n$ so large that $\frac1{n+1}$ is smaller still. The lamp gives a fraction whose mistake is at most $\frac1{q(n+1)}$. This is not more than $\frac1{n+1}$, and so the fraction is nearer to $\pi$ than any on the list. The list was not complete.

This works for each irrational number. For a fraction it fails. Take a lamp that jumps by $3/8$ of a turn. After eight jumps it has made exactly three turns and stands at its start. So $3/8$ itself has the mistake 0. Which other fractions miss $3/8$ by less than $1/q^2$?

Try the bottom 10. The difference between $3/8$ and a fraction with the bottom 10 can be written with the bottom $8\cdot10=80$, and its top is not 0. So it is at least $\frac1{80}$. But the promise asks for less than $\frac1{100}$, and this cannot be. For each bottom $q$ from 8 on it is the same: the difference is at least $\frac1{8q}$, and this is not less than $\frac1{q^2}$. Only the bottoms 1 to 7 are left, and each of them has only a few fractions near $3/8$. Together these are finitely many.

![Figure 6. A lamp with the step 3/8. It uses eight directions and comes back exactly at flash 8.](figs/06-en.svg)

## The road so far

![Figure 7. The road of this tale. From a crowded circle to a good fraction.](figs/07-en.svg)

Gurrisk rubbed the window clean, and Alice wrote the rule on the pane with her finger, where one can still read it when it is cold.

::: {.verse}
**The Crooked Step**

| A crooked step goes round and round
|     And never comes back home.
| It passes near it now and then,
|     And then goes on to roam.
|
| Take many steps upon a ring,
|     And two of them are near.
| As many as there lie between
|     Will bring you close to here.
:::

The mechanic promised to come with the ferry on Tuesday morning. The lamp had an order that nobody had seen at first. At the landing people would stand as they had come, tall ones and short ones, and none of them had thought about order at all. Is there any order in such a row?

## The mathematical secret

> **Dirichlet's approximation theorem.** Let $\alpha$ be a real number and $n\ge1$ a whole number. Then there are whole numbers $p$ and $q$ with $1\le q\le n$ and
>
> $$\lvert q\alpha-p\rvert\le\frac1{n+1}.$$
>
> **Good fractions.** For these $p$ and $q$,
>
> $$\Bigl\lvert\alpha-\frac pq\Bigr\rvert\le\frac1{q(n+1)}<\frac1{q^2}.$$
>
> **How many.** If $\alpha$ is irrational, there are infinitely many fractions $p/q$ with a mistake below $1/q^2$. If $\alpha$ is a fraction, there are only finitely many.

How to read the signs: $\alpha$ is the number of turns between two flashes, $q$ is the number of jumps, and $p$ is the whole number of turns that is nearest. The bars in $\lvert x\rvert$ mean the size of $x$ without its sign, so $\lvert q\alpha-p\rvert$ is the distance of the lamp from its start, measured in turns. An irrational number is a number that is not a fraction of two whole numbers.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Circle in pieces | Nine pieces of cake, ten flashes | Two directions are near each other |
| Take the difference | $8-1=7$ | To turn "near each other" into "near the start" |
| Ten gaps | The circle, unrolled | One gap is at most the average |
| Finer pieces | 72 pieces for 5 degrees | To choose how near is near enough |
| Good fractions | 22 turns in seven minutes | To come nearer than $1/(2q)$ |
| Irrational or not | The lamp with $3/8$ | To tell an irrational number from a fraction |

## Think about it

1. A lamp turns $\sqrt2=1.4142\ldots$ times between two flashes. Find where it stands at the flashes 0 to 5, in parts of a turn with two digits after the point. Which two are nearest to each other, and which fraction do they give for $\sqrt2$?
2. Gurrisk wants a lamp that is back within one degree of its start. For how many minutes must he be ready to wait, if he does not know the step?
3. A lamp jumps by $2/5$ of a turn. Which directions does it use, and when does it return exactly?

::: {.answers}
**Answers.** 1. The parts are 0, 0.41, 0.83, 0.24, 0.66 and 0.07. The flashes 0 and 5 are nearest, $0.07$ of a turn apart. Five jumps are about 7 turns, so the fraction is $7/5=1.4$. Its mistake is about $0.014$, and $1/25$ is $0.04$. 2. At most 360 minutes. Cut the circle into 360 pieces of one degree. The 361 flashes from 0 to 360 cannot all have their own piece, and the number of jumps between two of them is at most 360. (With the gaps one gets by with 359.) 3. It uses the five directions 0, $1/5$, $2/5$, $3/5$ and $4/5$ of a turn, in the order 0, $2/5$, $4/5$, $1/5$, $3/5$. After five jumps it has made two turns and is back.
:::

## History notes

**A fraction from a lost book.** Zu Chongzhi, who lived in China from 429 to 501, gave two fractions for $\pi$. He called $22/7$ the approximate value and $355/113$ the precise one, and he knew that the number lies between $3.1415926$ and $3.1415927$. This is reported in the history of the Sui dynasty. The book in which he described his method was lost, so nobody knows how he found the second fraction. It stands in the last line of the table above, and no fraction with a smaller bottom comes nearer to $\pi$.

*Source: MacTutor History of Mathematics, University of St Andrews, "Zu Chongzhi".*
