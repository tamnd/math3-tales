---
title: Two Good Loads Make a Good One
form: 2
quote: "My cart does not go crooked. It goes straight in a direction of its own."
by: "The carter, to the wheelwright"
---

You could hear the carter before you saw him, because he was arguing with his wheel.

The wheel was bent. With each full turn the cart went two tiles forward and one tile to the left, and so the carter arrived everywhere a little beside the place he had meant. Today he had brought a crate from two villages that wanted to dance as one. On the lid stood *5 × 13*, since there were thirteen packets of five tiles in it. The carter did not say how many that was. He was paid for driving.

Rennagrun said sorry to the wheel and then looked at the lid. Five was a good load: four and one. Thirteen was a good load too: nine and four. But the crate as a whole was no prime, and it left $1$, and since the affair of the twenty-one tiles nobody in the barn trusted a remainder of $1$.

"Must I begin again from nothing," he asked, "or does it help that I know the parts?"

## The bent wheel

Alice chalked squares of one tile on the yard, and let the carter drive on them. He began at a corner. Three turns of the wheel took him three times two tiles forward and three times one tile to the left. Then he pulled the cart round by a quarter turn to the left and drove two turns more. Where did he stop?

![Figure 1. Three turns of the wheel, a quarter turn, two turns more. The first step is 2 forward and 1 to the left. After the turn to the left a step is 1 back and 2 to the left, and the cart stops at 4 and 7. With the turn to the right it stops at 8 and 1 below the line.](figs/01-en.svg)

A step of the wheel is $2$ forward and $1$ to the left. After the quarter turn, what was forward is now left, and what was left is now backwards. So each of the last two steps is $1$ back and $2$ to the left. Together the five steps make $3\cdot2-2\cdot1=4$ tiles forward and $3\cdot1+2\cdot2=7$ tiles to the left. Now measure how far he had come, and measure it twice.

First on the chalk squares. By the theorem of Pythagoras the square of the distance is $4^2+7^2$.

Then with the wheel. One turn covers a slanted piece of road, and the square of its length is $2^2+1^2=5$. The carter drove $3$ such pieces, and then $2$ such pieces at a right angle. So the square of the distance is $3^2+2^2=13$ times as large as for one piece. That is $13\times5=65$.

It was one road, so both answers must be equal:

$$(2^2+1^2)\,(3^2+2^2)=65=4^2+7^2$$

There were the two floors for the crate, sixteen and forty-nine. The carter said that he had always known the wheel was good for something. He turned back to the corner and did it all again, but with the quarter turn to the right, and he stopped at $8$ forward and $1$ to the right. So $65=64+1$ as well. The crate has two different pairs of floors, one for each way to turn.

The same works for other numbers. Let a step be $a$ forward and $b$ to the left. Drive $c$ turns, make a quarter turn to the left, and drive $d$ turns more. After the quarter turn a step is $b$ back and $a$ to the left, so the cart stops at $ac-bd$ forward and $bc+ad$ to the left. With the turn to the right we get the second line. This is the **product rule** for sums of two squares:

$$\begin{gathered}(a^2+b^2)(c^2+d^2)=(ac-bd)^2+(ad+bc)^2\\(a^2+b^2)(c^2+d^2)=(ac+bd)^2+(ad-bc)^2\end{gathered}$$

You can check it by multiplying out, and the piece $2abcd$ appears once with a plus and once with a minus. *A good load times a good load is a good load.* And this answers the question for many crates at once. The prime $2$ is good, and so is each prime that leaves $1$. So all products of such primes are good.

## What about the bad ones?

Now a crate can also have bad primes in it, like $3$, $7$ or $11$, which leave $3$. Oliver thought that one bad prime would spoil a crate, like one bad egg, and that two of them would spoil it twice. Alice tried a few.

| Crate | Good? | The floors |
|---|---|---|
| $3\times7=21$ | no | none |
| $5\times7=35$ | no | none |
| $7\times7=49$ | yes | $49+0$ |
| $5\times7\times7=245$ | yes | $196+49$ |
| $5\times7\times7\times7=1715$ | no | none |

One seven spoils the crate, two sevens do not, and three sevens spoil it again.

What can two sevens do? Pack $49$ tiles into one large tile of seven by seven. Then the crate $5\times49$ holds five large tiles, and $5=2^2+1^2$. So lay two by two large tiles and one large tile. In small tiles the sides are $14$ and $7$.

![Figure 2. The crate with 245 tiles is the crate with 5 tiles, if each tile is a large one of seven by seven.](figs/02-en.svg)

So two equal bad primes never do any harm. They only make each tile larger. But why should a *single* seven be so harmful? Could there not be a load with one seven in it that lies down all the same?

## Seven cannot hide

Suppose that $7$ divides a sum $x^2+y^2$. Alice wanted to know which $x$ and $y$ make this possible. Only the remainders by $7$ matter, so a table with $7\times7$ cells tells us everything. Beside it she made the same table for $5$.

![Figure 3. The orange cells are the remainders x and y for which the sum of the squares is a multiple of 7, or of 5. For 7 there is one such cell, the corner. For 5 there are nine.](figs/03-en.svg)

For $5$ there are nine such cells, for example $1$ and $2$, since $1+4=5$. For $7$ there is only the corner, where $x$ and $y$ are multiples of $7$ themselves. So if $7$ divides $x^2+y^2$, then it divides $x$ and it divides $y$. A seven cannot hide in the sum. It must be in both sides.

A table for $7$ says nothing about $11$ or $19$, so here is the reason, first with $7$. Suppose that $7$ divides $x^2+y^2$ but not $x$, say that $x$ leaves $3$. Multiply both sides of the floors by $5$. The new sum is $25$ times the old one, so $7$ still divides it. But $5\times3=15$ leaves $1$, so now the first square leaves $1$. Then the second square must leave $6$. And no square leaves $6$ by $7$: they leave $0$, $1$, $2$ or $4$.

Now let $q$ be any prime that leaves $3$ by $4$, and suppose that $q$ divides $x^2+y^2$ but not $x$. In Chapter 1 we saw that there is a number $u$ for which $ux$ leaves $1$ by $q$. For $q=7$ and $x=3$ it was the $5$. Multiply the sum by $u^2$, and it is still a multiple of $q$:

$$u^2x^2+u^2y^2\equiv1+(uy)^2\equiv0\pmod q$$

So the square of $uy$ is one less than a multiple of $q$. But in Chapter 3 we saw that for a prime that leaves $3$ there is no such square. So $q$ must divide $x$, and then it divides $y^2$ and therefore $y$ as well.

And what follows for the crate? If $x$ and $y$ are both multiples of $7$, then $x^2+y^2$ is a multiple of $49$. So a good load with one seven in it has a second one. Take both sevens out, that is, divide $x$ and $y$ by $7$. The rest is a good load again, and if there is still a seven in it, there are again two. The bad primes of a good load leave it in pairs, and in the end none is left. A load with an odd number of sevens cannot do this, so it is not good.

## The rule for all loads

Now both halves are together. *A number is a sum of two squares if and only if each of its primes that leave $3$ occurs an even number of times.*

![Figure 4. The primes of four crates. The primes that leave 3 are orange. In 45 and 245 they are joined in pairs. In 63 and 1001 one is alone.](figs/04-en.svg)

Rennagrun now looks at the parts first. The load $1{,}001=7\times11\times13$ leaves $1$ and looks friendly, but $7$ is alone and so is $11$, and he does not kneel down. The load $90=2\times3\times3\times5$ has two threes, so it is good. He finds its floors as well: $10=3^2+1^2$, with tiles of three by three this is $9^2+3^2=90$. The old tray for four tells him less than this. It could not stop $21$, because two remainders $3$ make $3\times3=9$, and that leaves $1$.

There is a price. To use the rule you need the primes of the load. For a load with a few digits that is quickly done. For a number with several hundred digits nobody knows a fast way.

## How many floors are in a crate?

The crate with $65$ tiles had two pairs of floors. Can one read this from the parts too? For this it is best to count each place where the cart can stop. We count $4$ and $7$, but also $7$ and $4$, and $-4$ and $7$, and so on: each point with whole numbers $x$ and $y$ whose distance from the corner has the square $65$.

![Figure 5. The sixteen points with the square of the distance equal to 65. They lie on one circle.](figs/05-en.svg)

There are $16$. Here is the rule, and we only state it today: *write down all divisors of the load. Subtract the number of those that leave $3$ from the number of those that leave $1$. Multiply by $4$.*

| Load | Divisors that leave $1$ | Divisors that leave $3$ | Number of points |
|---:|---|---|---:|
| 13 | $1$, $13$ | none | $4\times2=8$ |
| 65 | $1$, $5$, $13$, $65$ | none | $4\times4=16$ |
| 25 | $1$, $5$, $25$ | none | $4\times3=12$ |
| 9 | $1$, $9$ | $3$ | $4\times1=4$ |
| 21 | $1$, $21$ | $3$, $7$ | $4\times0=0$ |

For a prime that leaves $1$ we get $8$, and this is one pair of floors in eight positions. That is what Fermat wrote in his letter: a prime can be laid in one way only.

The numbers in the last column jump about. Among the first $100$ loads, $57$ have no point at all, and $65$ and $85$ have $16$. But what is their average? Professor Abel put a dinner plate on Alice's squared paper and drew a line round it. The points of a load $n$ are at the distance $\sqrt n$ from the middle. So the points of all loads from $1$ to $N$ are the points inside or on a circle whose radius is $\sqrt N$, without the middle point, which belongs to the load $0$. There is one small square of paper to each point. So the number of points is about as large as the area of the circle, and this is $\pi N$.

![Figure 6. Each point has its own small square. The squares cover about as much as the circle, so the number of points is close to its area.](figs/06-en.svg)

| All loads up to | Points | Points for each load |
|---:|---:|---:|
| 100 | 316 | 3.16 |
| 10,000 | 31,416 | 3.1416 |
| 1,000,000 | 3,141,548 | 3.141548 |

Only the squares near the edge are cut or stick out, and the edge matters less and less as the plate grows. So a load has $\pi$ points on the average.

## The road so far

![Figure 7. Good parts multiply. Bad primes must come in pairs.](figs/07-en.svg)

The two villages danced on forty-nine tiles, and the band had sixteen. The carter would not let the wheelwright touch his wheel any more. Alice wrote on the lid of the empty crate:

::: {.verse}
**Seven Wants Company**

| A seven sits in no good load
|     Without another seven.
| So make the two one larger tile,
|     And call the matter even.
|
| But if you find a third one there,
|     With nobody beside it,
| The load will not lie down for you,
|     And no kind words can hide it.
:::

But one thing did not leave her in peace. The number $65$ had come apart on a slanted road, as if the $5$ had been the step of a wheel. What kind of number is a step, two forward and one to the left? And can one multiply by it?

## The mathematical secret

> **Product rule (Brahmagupta, Fibonacci).** For all whole numbers $a,b,c,d$:
> $$(a^2+b^2)(c^2+d^2)=(ac-bd)^2+(ad+bc)^2.$$
>
> **Lemma.** Let $q\equiv3\pmod4$ be a prime. If $q\mid x^2+y^2$, then $q\mid x$ and $q\mid y$.
>
> **Theorem (two squares).** A positive whole number $n$ is a sum of two squares if and only if each prime $q\equiv3\pmod4$ has an even exponent in the factorization of $n$.
>
> **Number of representations.** Let $r_2(n)$ be the number of pairs $(x,y)$ of whole numbers, positive, negative or $0$, with $x^2+y^2=n$. Then $r_2(n)=4\,(d_1(n)-d_3(n))$, where $d_1(n)$ and $d_3(n)$ count the positive divisors of $n$ that leave $1$ and $3$ when they are divided by $4$. On the average, $r_2$ is $\pi$: $\dfrac1N\displaystyle\sum_{n=1}^N r_2(n)\to\pi$ as $N$ grows.

How to read the signs: $q\mid x$ says that $q$ divides $x$. The exponent of $7$ in $245=5\times7^2$ is $2$, and a prime that does not occur has the exponent $0$, which is even. The arrow $\to$ says that the average comes as close to $\pi$ as you like if $N$ is large enough.

For the direction from right to left, write $n=k^2m$, where $m$ has no prime that leaves $3$. Then $m$ is good by the product rule, $m=x^2+y^2$, and $n=(kx)^2+(ky)^2$. For the other direction, use the lemma until no such prime is left. The formula for $r_2(n)$ is not proved in this tale. Its reason comes in 6.4.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Product rule | A cart with a bent wheel | Build the floors of a crate from its parts |
| Two equal bad primes | A tile of seven by seven | They only make the tiles larger |
| Lemma for primes that leave $3$ | One orange cell in the table for $7$ | They must be in both sides |
| Theorem for all loads | Orange primes joined in pairs | Decide from the parts |
| Number of points | Sixteen points on a circle | Count the ways |
| Average $\pi$ | A dinner plate on squared paper | See order in a wild row of numbers |

## Think about it

1. The product of two bad loads can be good, for example $3\times3$. Can the product of a good load and a bad load be good?
2. Two different crates are both good, and one divides the other. Is the quotient good too?
3. Why do the loads $85$ and $65$ have the same number of points?

::: {.answers}
**Answers.** 1. No. In the bad load some prime that leaves $3$ occurs an odd number of times. In the good load it occurs an even number of times, perhaps $0$. Odd plus even is odd, so the prime is still alone in the product. 2. Yes. Each prime that leaves $3$ has an even exponent in both, and even minus even is even. For example $90$ divided by $10$ is $9$, which is good. 3. Both are products of two different primes that leave $1$: $65=5\times13$ and $85=5\times17$. So each has four divisors, all of which leave $1$, and $4\times4=16$.
:::

## History notes

**A book about squares.** In 1225 Leonardo of Pisa, called Fibonacci, finished his *Liber quadratorum*, which means the book of squares. The rule for the product of two sums of two squares is often named after him. But a more general rule of this kind is much older. The Indian mathematician Brahmagupta used it about a thousand years before Fermat's time, for the expression $b^2-na^2$. If you put $-1$ in the place of $n$, you get sums of two squares. We will need his version again in Chapter 8.

*Source: MacTutor, "Pell's equation" and "Fibonacci".*

**A pair for thirteen.** Diophantus of Alexandria wanted to write $13$ as a sum of two squares each of which is larger than $6$. With whole numbers there is only $9+4$, so he allowed fractions, and found the sides $\tfrac{257}{101}$ and $\tfrac{258}{101}$. Put them to the test: $257^2+258^2=132{,}613$, and this is $13\times101^2$. In tiles: cut each side of a tile in $101$ parts, and thirteen tiles become a load of $13\times101^2$ small ones. The prime $101$ leaves $1$, so by the rule for the points this larger load has more pairs of floors than $13$ has, and one pair is almost equal.

*Source: MacTutor, "Diophantus".*
