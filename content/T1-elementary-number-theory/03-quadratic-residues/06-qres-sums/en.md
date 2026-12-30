---
title: How Far Must the Bed Go?
form: 2
quote: "I listened to the silence for an hour. It did not get any louder."
by: "Oliver, after his first night in the cave"
---

At night there is a draught in the cave, and each open gate whistles. A shut gate makes no sound. Gunnakarr is a light sleeper, and so on the evening after the business with the bowls he took his bed on his back and went to look for a silent gate.

In each hall he starts at gate 1, for there the door is. Gate 1 whistles, as it does in every hall. In the hall of 23 gate 2 whistled as well, and gate 3, and gate 4 too. Gate 5 was silent, and there he put the bed down. In the hall of 71 he had to carry it to gate 7. A bed becomes heavier from gate to gate, although no physicist will admit it. Is there a hall in which he must carry it to the last gate?

![Figure 1. The hall of 23. Four open gates whistle, and the first silent one is gate 5.](figs/01-en.svg)

::: {.verse}
**The Bed**

| He took his bed upon his back
|     And went from door to door.
| The first gate sang, the second sang,
|     And so did three and four.
|
| "I only want a silent gate.
|     The rest may sing or sneeze!"
| Gate five said nothing. Down he lay,
|     With blankets to his knees.
:::

## A row that looks like a coin

Oliver thought that it was a matter of luck. Half of the gates of a prime hall are open, and nobody can see a plan in the row. So each gate is like a coin that somebody throws, and the bed goes far only if the coin shows the same side many times.

He took the hall of 101 and wrote down the row of its 100 gates. Below it he wrote 100 throws of a coin, which a computer had thrown for him.

![Figure 2. Above, the gates 1 to 100 of the hall of 101, blue for open. Below, 100 throws of a coin, blue for heads.](figs/02-en.svg)

| | Gates of the hall of 101 | Coin |
|---|---|---|
| Open gates, or heads | 50 | 54 |
| Longest blue run | 7 (gates 19 to 25, and once more 76 to 82) | 5 |
| Neighbours that are both blue | 24 | 27 |

If nobody told you which row is which, would you know it? It is hard. But a coin forgets, and the gates do not. In the hall of 101 the gates 4 and 5 are open, and so gate 20 must be open, for open times open is open. No coin has to care about its throw 4 and its throw 5 when it comes to throw 20.

And something else is strange. If you throw the coin again, you get other numbers in the table. In the hall, the $24$ can be calculated before you look at a single gate. We want to see how such a thing is possible. The bed must wait for this a little, and Gunnakarr is lying on it anyway.

## Two callers together

Let two goats call at the same time. The hall squares both numbers and adds them. Goats $2$ and $5$ in the hall of 7 give $4+25=29$, and this leaves $1$. So gate 1 opens. How many such pairs $(x,y)$ open gate 1? We count all pairs of numbers from $0$ to $p-1$. The number $0$ may call too, although no goat wears it. The same number may call twice. And $(2,5)$ and $(5,2)$ count as two pairs.

$$x^2+y^2\equiv1\pmod p$$

On paper with $x$ and $y$ this is the equation of a circle, and we call it so here too, although it looks different. In the hall of 7 there are $8$ pairs: $(0,1)$, $(0,6)$, $(1,0)$, $(6,0)$, $(2,2)$, $(2,5)$, $(5,2)$ and $(5,5)$. In the hall of 13 there are $12$.

![Figure 3. All pairs of callers in the hall of 13. The twelve dots are the pairs that open gate 1. This is what a circle looks like in a cave.](figs/03-en.svg)

You could think that such numbers come out by accident, larger here and smaller there. But they are always $p-1$ or $p+1$. The reason begins with a subtraction. Which pairs have echoes with the difference $1$, so $y^2-x^2\equiv1$? The left side is a product:

$$(y-x)(y+x)\equiv1.$$

Call the two factors $u=y-x$ and $v=y+x$. In the hall of 7 each number $u$ from $1$ to $6$ has exactly one partner $v$ with $uv\equiv1$: these are $1\cdot1$, $2\cdot4$, $3\cdot5$, $4\cdot2$, $5\cdot3$ and $6\cdot6$. The number $0$ has none. And from $u$ and $v$ one gets $x$ and $y$ back. Their sum is $2y$ and their difference $v-u$ is $2x$, and in an odd hall one can divide by $2$: an odd number becomes even if one adds $p$. So there are exactly $6$ pairs, and in the hall of $p$ exactly $p-1$. The same holds for each other difference $a$ that is not $0$.

## The signs are counted without looking

Now count the same pairs a second time, one $x$ after the other. For a given $x$ we need $y^2\equiv x^2+1$. If the gate $x^2+1$ is open, there are two $y$. If it is shut, there is none. If the number is $0$, there is one. In the second tale the Legendre symbol gave an open gate the value $1$, a shut one $-1$, and $0$ the value $0$. Here we call this value the **sign** of the gate. Then the number of $y$ is always one more than the sign.

| $x$ in the hall of 7 | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| $x^2+1$ | 1 | 2 | 5 | 3 | 3 | 5 | 2 |
| Sign of this gate | 1 | 1 | −1 | −1 | −1 | −1 | 1 |
| Number of $y$ | 2 | 2 | 0 | 0 | 0 | 0 | 2 |

The last row has the sum $6$, as we know already. It is the row of signs with $1$ added in $7$ places. So the signs have the sum $6-7=-1$. This works in every hall: $p-1$ pairs, $p$ places, and the **sum of the signs is always $-1$**. It works also for the signs of $x^2+a$ with any other $a$ that is not $0$, for the difference $a$ gave $p-1$ pairs too. A coin that did this every time would be sent back to the bank.

And the circle? There $y^2\equiv1-x^2$. Start with $x^2-1$. This is $x^2+a$ with $a=-1$, so its signs have the sum $-1$. Now $1-x^2$ is $x^2-1$ times $-1$. If the last gate, $-1$, is open, this factor changes no sign. The sum stays $-1$, and we get $p-1$ pairs. If the last gate is shut, each $1$ becomes $-1$ and each $-1$ becomes $1$. Then the sum is $1$, and we get $p+1$ pairs. By the third tale, $-1$ is open in the hall of 13 and shut in the hall of 7. So it is $12$ there and $8$ here.

The same count works for each gate instead of gate 1. So the number of pairs is never $0$: every gate, also a shut one, opens if two callers come together.

## Where the 24 comes from

Now the neighbours in the hall of 101. Let $a$ go from $1$ to $99$, and look at the gates $a$ and $a+1$. Take the sign of each of them, add $1$ to it, and multiply the two results. If both gates are open, this gives $2\cdot2=4$. If one of them is shut, it gives $0$. So the sum of all these products is $4$ times the number of open neighbours.

But the same sum can be found without looking. Multiply out, and each product becomes four pieces: a $1$, the sign of $a$, the sign of $a+1$, and the product of the two signs, which is the sign of $a(a+1)$. We add up each kind by itself.

| Piece | Sum over the 99 places | Why |
|---|---|---|
| 1 | 99 | there are 99 places |
| sign of $a$ | −1 | all 100 signs make 0, and gate 100, which is open, is left out |
| sign of $a+1$ | −1 | the same, and gate 1, which is open, is left out |
| sign of $a(a+1)$ | −1 | the sum of the signs from above |

The last line needs one more look. We have $4a(a+1)=(2a+1)^2-1$, and the factor $4$ changes no sign, because gate 4 is open. If $a$ goes through the whole hall, $2a+1$ goes through the whole hall too. So these are the signs of $x^2-1$ once more, and their sum is $-1$. The places $a=0$ and $a=100$ are missing in our row, but there the product $a(a+1)$ is $0$ and has the sign $0$.

Together this is $99-1-1-1=96$, and $96:4=24$. Nobody had to go to a gate for it. Oliver threw his coin 100 times more, and this time he got $39$.

## The silence comes early

Now back to the bed. Two things about the **first silent gate** can be said for every hall of an odd prime.

The first one is about its number, and it is a **prime**. Could it be gate 6? Then 2 and 3 were still whistling, both are open, and so $2\cdot3$ is open too. A product of smaller open gates cannot be silent.

The second one is that it is **not far**. Take the hall of 23 and its gate 5, and go round the hall in jumps of $5$: $5$, $10$, $15$, $20$, $25$. The fifth jump goes past the end, and $25$ leaves $2$.

![Figure 4. Jumps of 5 in the hall of 23. The fifth jump goes over the end and lands on gate 2, which lies before gate 5 and so is open.](figs/04-en.svg)

The first jump over the end goes less than $5$ beyond it. So it always lands before gate 5, where all gates whistle, and it cannot land on the end itself, because $23$ is a prime. So it lands on an open gate.

How many jumps were there? Here there were five, but let us act as if we had not counted, and call the number $m$. After $m$ jumps we have walked $5m$, so the gate on which we land is gate $5m$, and it is open. If $m$ were an open gate too, then $5m$ would be shut times open, and that is shut. So gate $m$ is shut. But all gates before 5 are open. So $m$ is at least $5$: the first jump over the end is never the fourth or an earlier one.

Nothing in this was special for 5 and 23. We do the same with the first silent gate $n$ in the hall of $p$. To pass the end one needs at least $n$ jumps of $n$. So $n-1$ jumps do not pass it, and $(n-1)\cdot n<p$. Then $n-1$ is smaller than the square root of $p$:

$$n<\sqrt p+1.$$

A number like this, beyond which the bed never goes, is called a **bound**. In the hall of 1009 the bed stops at gate 31 at the latest. It is not carried to the last gate, except in the hall of 3, and there the last gate is gate 2.

![Figure 5. The first silent gate in all halls of odd primes below 500. The line is the bound. All dots lie below it, and most of them far below.](figs/05-en.svg)

## What nobody knows

The picture shows that the bound is too careful. Below $1000$ no first silent gate is farther than 13, and this happens only once, in the hall of 479. In more than half of these halls the bed stops at gate 2. But if you wait for the right hall, it goes farther and farther. The table shows the first hall in which it goes to each gate:

| Gate | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 |
|---|---|---|---|---|---|---|---|---|---|
| Hall | 23 | 71 | 311 | 479 | 1559 | 5711 | $10\,559$ | $18\,191$ | $31\,391$ |

There is no last distance. For each number of steps there is a hall in which the bed goes farther. We take this on trust now, for its proof needs the next chapter and one more fact about primes.

What is the true bound? In 1957 David Burgess proved that for large $p$ the first silent gate comes before a power of $p$ with an exponent only a little above $0.152$. The square root is the power with the exponent $0.5$. What does the exponent do? It tells what part of the digits is left. If $p$ has $100$ digits, its square root has $50$, and its power with the exponent $0.152$ has only $16$. As of December 2026 no better exponent has a proof that referees have checked. Mathematicians expect much less. If a famous unproved conjecture is true, the generalized Riemann hypothesis, then the gate lies below $2(\ln p)^2$, where $\ln$ is the natural logarithm. It is about $2.3$ times the number of digits. For a prime with 100 digits this is about $106\,000$. That is a small number for a computer, and it is good news for the way back from the echo, which needs a shut gate to begin.

In the hall of 479 Gunnakarr carried his bed to gate 13. The oldest goat, who has the bell 13, was already lying there. She had gone straight to it, without a bed and without a theorem.

## The road so far

![Figure 6. The steps of the tale.](figs/06-en.svg)

::: {.verse}
**A Coin Forgets**

| A coin forgets what it has done.
|     The gates remember more:
| If three and five are open ones,
|     Fifteen's an open door.
|
| The first that stops is always prime,
|     And jumps of it will show
| That from the door to where it stands
|     There is not far to go.
|
| But just how far, in every hall,
|     No book has ever said.
| So pack your things for such a trip,
|     And choose a little bed.
:::

Now the gates of the cave are counted and tested, and even the silence has a bound. Before we leave, there is a workshop with a strip of paper, some beans and a hall that you can set yourself.

## The mathematical secret

> **Sum of the signs.** Let $p$ be an odd prime that does not divide $a$. Then
> $$\sum_{x=0}^{p-1}\left(\frac{x^2+a}{p}\right)=-1.$$
>
> **The circle.** If $p$ does not divide $a$, then $x^2+y^2\equiv a\pmod p$ has exactly $p-\left(\frac{-1}{p}\right)$ solutions. So each number is modulo $p$ a sum of two squares.
>
> **Neighbours.** Among $1,\dots,p-1$ there are exactly $\frac14\left(p-4-\left(\frac{-1}{p}\right)\right)$ pairs $a$, $a+1$ in which both are quadratic residues.
>
> **The least nonresidue.** The smallest positive quadratic nonresidue $n$ modulo an odd prime $p$ is a prime number, and $(n-1)n<p$. So $n<\sqrt p+1$.

The sign $\sum$ says: put in $x=0$, $x=1$ and so on up to $x=p-1$, and add everything. The Legendre symbol $\left(\frac ap\right)$ is $1$, $-1$ or $0$, and it is not a fraction.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A row like a coin | 100 gates above 100 throws | To see what looks like chance and is not |
| Two callers together | Twelve dots in the hall of 13 | To open also a shut gate |
| Sum of the signs | Count the pairs in two ways | To find the 24 without looking at a gate |
| The first silent gate | A bed on a back | To find a shut gate quickly |
| Jumps over the end | 25 lands on 2 in the hall of 23 | To prove that the silence is near |

## Think about it

1. Why is gate 1 never the silent one, whatever the hall?
2. How many pairs $(x,y)$ open gate 3 in the hall of 11, if they call together? Count as in the tale, with $0$ and with equal numbers.
3. What if somebody says that the first silent gate in his hall is gate 15?

::: {.answers}
**Answers.** 1. $1^2=1$, so goat 1 opens gate 1 in every hall. 2. $11$ leaves $3$ by $4$, so the last gate is shut there, and the count is $11+1=12$. 3. Then he made a mistake, or his hall is no prime. In the hall of a prime 3 and 5 would still whistle, and so would $15=3\cdot5$.
:::

## History notes

**A question from St Petersburg.** Ivan Vinogradov graduated in St Petersburg in 1914, and his work about quadratic residues and nonresidues was so good that he was encouraged to go on. The first shut gate stayed with him. He conjectured that it lies below every power of $p$, however small the exponent, if $p$ is large enough. More than a hundred years later the mathematician Efthymios Sofos described the state of the question. Without unproved assumptions, he wrote in 2022, the problem is wide open, and the best result is still that of Burgess. So Gunnakarr is in good company when he takes up his bed in the evening and does not know how far.

*Source: Efthymios Sofos, "Statistics of small prime quadratic non-residues", arXiv 2212.14816, 2022; "Ivan Matveevich Vinogradov", MacTutor History of Mathematics.*
