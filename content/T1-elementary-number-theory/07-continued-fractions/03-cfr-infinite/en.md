---
title: The Tower Without a Lowest Floor
form: 2
quote: "I rang first, and I do not intend to be the one who stops."
by: "The bell on the left"
---

The customer was a tiler, and he had brought half a tile. The other half was at home, for he had cut a square tile from corner to corner. For his floors he wanted a machine with two wheels: when the large wheel has rolled along the cut edge once, the small one has rolled along a straight edge once. "I only need the two numbers of teeth," he said. "I can wait."

He has a comfortable chair now. Urradom measured the long edge with the short one, as she always does. It went in once, and a bit was left over. The bit went into the short edge twice, and a smaller bit was left over. The smaller bit went into the first one twice. And the next one went in twice, and the next one too.

She wrote $1$ on the roof of a new tower, and under it $2$, and $2$, and $2$. The strip of paper left the house. Oliver supposed that somebody had cut the tile badly. Alice was not so sure. Will this tower come to an end, only later than usual, or never? And if never, is it still a number at all?

## The bit that comes back

No measuring can decide this, for after nine floors or so the bits are thinner than a hair. One has to think.

Let the short edge be $1$ long. By the theorem of Pythagoras, the square on the cut edge is as large as the squares on both short edges together, $1+1=2$. So the length of the cut edge is the number whose square is $2$. It is called the square root of $2$ and written $\sqrt2$, and it is about $1.414$. Its whole part is $1$, and the bit is $\sqrt2-1$. Now $1$ must be divided by the bit. For this, multiply the bit by $\sqrt2+1$:

$$(\sqrt2-1)(\sqrt2+1)=2+\sqrt2-\sqrt2-1=1.$$

So the one is $1$ divided by the other:

$$\frac{1}{\sqrt2-1}=\sqrt2+1.$$

The whole part of $\sqrt2+1$ is $2$. And what is left over? $\sqrt2+1-2$, which is $\sqrt2-1$. It is the same bit that we had before.

So the next floor is a $2$ again, with the same bit under it, and so on for ever:

$$\sqrt2=[1;2,2,2,2,\dots]$$

One can also see it. Take a rectangle with the sides $1$ and $\sqrt2+1$, and cut off two squares. The piece that remains has the same shape, only smaller. So two squares can be cut from it as well, and so on.

![Figure 1. The long edge is measured with the short one. After the first step, each bit goes twice into the one before.](figs/01-en.svg)

![Figure 2. Cut off two squares, and the old shape remains. So the cutting has no end. The bold 1 and 2 only count the squares.](figs/02-en.svg)

A tower ends exactly when its number is a fraction of whole numbers. So $\sqrt2$ is no such fraction. It is **irrational**. No two wheels in the world are right for this customer, and it was some time before anybody told him.

## Two bells

But one can cut the tower off somewhere. The upper floors give the convergents $\frac11,\frac32,\frac75,\frac{17}{12},\frac{41}{29}$. Urradom has two bells over the bench for testing wheels. The one on the left is called Too Little, and rings when the large wheel has too few teeth. The one on the right is called Too Much. Each rings as loudly as the error is large.

One can find out without decimals which bell has to ring. The number $\frac pq$ is smaller than $\sqrt2$ exactly when $p^2$ is smaller than $2q^2$.

| Wheels | $p^2$ | $2q^2$ | Distance from $\sqrt2$ | Which bell? |
|---|---:|---:|---:|---|
| $\frac11$ | $1$ | $2$ | $0.41421$ | Too Little |
| $\frac32$ | $9$ | $8$ | $0.08579$ | Too Much |
| $\frac75$ | $49$ | $50$ | $0.01421$ | Too Little |
| $\frac{17}{12}$ | $289$ | $288$ | $0.00245$ | Too Much |
| $\frac{41}{29}$ | $1681$ | $1682$ | $0.00042$ | Too Little |

The bells ring strictly in turn, and each time more softly. (The two columns of squares miss each other by $1$ each time. Question 3 at the end asks why.)

![Figure 3. The convergents of the root of 2 lie in turn below the line and above it. (Small distances are drawn larger than they are.)](figs/03-en.svg)

Why in turn? Let us stop at floor $1$. With all that hangs below it, there really stands $2.414$ on this floor. We keep only the $2$, and that is too small. On the way up we divide $1$ by it. This gives $0.5$, and the true value is $1$ divided by $2.414$, only $0.414$. So now we are too large, and with the roof we get $1.5$ instead of $1.414$.

To turn a number over makes too small into too large, and too large into too small. If we stop at the roof, nothing is turned over, and the result is too small. From floor $1$ there is one turn, from floor $2$ there are two, and so the bells change places each time. This is so for each number whose tower does not end.

::: {.verse}
**Two Bells**

| "Too little!" said one on the left with a boom.
|     "Too much!" said the one on the right.
| They rang at each other across the whole room,
|     And softer and softer all night.
|
| And somewhere between them, as thin as a hair
|     And thinner at each of their calls,
| There waits for the wheels that will never be there
|     A number with bells for its walls.
:::

## How far away is it still?

If one convergent is too small and the next is too large, then the number itself stands between them. And two neighbours are $1$ divided by both denominators apart, because their crosswise products differ by $1$. For $\frac{41}{29}$ and the next one, $\frac{99}{70}$, this is $\frac{1}{29\cdot70}=\frac1{2030}$. So $\frac{41}{29}$ misses $\sqrt2$ by less than $\frac1{2030}$.

And so the endless tower is a number. The rule for the denominators is: floor times the last, plus the one before. As each floor is at least $1$, a new denominator is at least the sum of the two before it. So the denominators grow at least as fast as $1,1,2,3,5,8,13$, and the gap between the two bells becomes smaller than any size that one can name. In such a gap there is room for only one number. This number is what we mean by $[1;2,2,2,\dots]$.

![Figure 4. Three looks through a stronger and stronger glass. The grey piece of one line is drawn larger on the next one, and the gap between two neighbours closes on one point.](figs/04-en.svg)

The tiler took $17$ and $12$ in the end. For an edge of one metre, the cut edge is then wrong by $2.5$ millimetres. With $41$ and $29$ it would be $0.4$ millimetres. He asked the price of both and said that his floors were for people with shoes on.

## Oliver writes a tower of his own

Until now there was a number first, and then came the tower. Oliver wanted to do it the other way round. He wrote $0,1,2,3,4,5$ and so on down a strip. Which number is $[0;1,2,3,4,5,\dots]$? Perhaps none. He had not asked anybody.

The rule makes the convergents: $\frac01,\frac11,\frac23,\frac7{10},\frac{30}{43},\frac{157}{225}$. The bells rang in turn as before. The last two are $0.6977$ and $0.6978$, only $\frac1{9675}$ apart, and between them stands Oliver's number, $0.69777\dots$, which nobody had ever ordered.

It works with each endless list, if only the numbers under the roof are whole and at least $1$. Again the denominators grow, and so the gap closes. (That there is a point where it closes, and no hole in the line, we take on trust here.) The condition is necessary. If a floor with $-1$ hung under a $1$, the sum there would be $1+\frac1{-1}=0$, and nobody can divide by $0$.

And who measures Oliver's number gets Oliver's list back. So each irrational number has exactly one endless tower, and each endless tower belongs to exactly one irrational number.

## The slowest tower of all

Alice asked which tower is the simplest. It is the one with nothing but $1$ on its floors, $[1;1,1,1,\dots]$. Call its number $\varphi$ (say "fie"). Under the roof there hangs the same tower once more, so $\varphi=1+\frac1\varphi$. Multiply by $\varphi$, and you get $\varphi^2=\varphi+1$, or $\varphi^2-\varphi=1$.

Equations with a square will come again in this chapter, so let us solve this one with paper. Take a square with the side $\varphi$. The equation says that if a strip of width $1$ is taken away, an area of $1$ is left. Cut the strip lengthwise into two halves, and take one half away on the right and the other one below. In the corner, a small square of $\frac12$ by $\frac12$ is then taken away twice, so we must give back $\frac14$. What remains is a square again. Its area is $1+\frac14=\frac54$ and its side is $\varphi-\frac12$:

$$\left(\varphi-\frac12\right)^2=\frac54,\qquad \varphi=\frac12+\frac{\sqrt5}2.$$

This is the **golden number**, about $1.618$.

![Figure 5. Half a strip on the right and half a strip below: the blue square that remains has the area 1 + 1/4.](figs/05-en.svg)

The table shows the denominators, floor by floor, for the golden number, for $\sqrt2$, and for $\pi=[3;7,15,1,292,\dots]$. (The number $\pi$, about $3.14159$, says how many times the width of a circle goes into the way round it.)

| Tower | Floor $0$ | Floor $1$ | Floor $2$ | Floor $3$ | Floor $4$ |
|---|---:|---:|---:|---:|---:|
| Golden number | $1$ | $1$ | $2$ | $3$ | $5$ |
| $\sqrt2$ | $1$ | $2$ | $5$ | $12$ | $29$ |
| $\pi$ | $1$ | $7$ | $106$ | $113$ | $33\,102$ |

The larger the numbers on the floors, the faster the denominators grow, and the faster the gap closes. At floor $4$, $\pi$ is known to nine decimals. The golden number has got as far as $\frac85$ and is still wrong by $0.018$. Each of its denominators is just the sum of the two before it, and these are the numbers of Fibonacci. No endless tower can grow more slowly.

## The road so far

![Figure 6. From half a tile to a tower for each number.](figs/06-en.svg)

The tower of a number that is no fraction does not end, and that does no harm. If you cut it off, you make an error, and you know its side and nearly its size.

::: {.verse}
**The Slowest Tower**

| One on every floor you meet,
| One more waiting at your feet:
| Smallest steps that one can take,
| Slowest tower one can make.
|
| Twos and sevens hurry past.
| Towers with large floors are fast.
| Going down by one and one
| Is the slowest way to run.
:::

Late in the evening the bells were still ringing, but one had to put one's ear to them. Oliver had cut a wheel with thirty teeth in the meantime. The tower of $\sqrt2$ goes from $29$ to $70$ and has no wheel with thirty, and he was rather proud of that. Can a wheel that is not in the tower do better all the same?

## The mathematical secret

> **Theorem 1.** Let $x$ be irrational with the convergents $\frac{p_n}{q_n}$, and let $x_{n+1}$ be the number that stands at floor $n+1$ before its whole part is taken off. Then for $n\ge0$
>
> $$x-\frac{p_n}{q_n}=\frac{(-1)^n}{q_n(x_{n+1}q_n+q_{n-1})}$$
>
> and therefore
>
> $$\frac1{q_n(q_n+q_{n+1})}<\left|x-\frac{p_n}{q_n}\right|<\frac1{q_nq_{n+1}}\le\frac1{q_n^2}.$$
>
> **Theorem 2.** The convergents with even $n$ increase and are smaller than $x$, those with odd $n$ decrease and are greater than $x$. The denominators satisfy $q_n\ge F_{n+1}$, where $F_1=F_2=1$ and $F_{k+2}=F_{k+1}+F_k$.
>
> **Theorem 3.** Let $a_0,a_1,a_2,\dots$ be whole numbers with $a_n\ge1$ for $n\ge1$. Then there is exactly one irrational number $x=[a_0;a_1,a_2,\dots]$, and its partial quotients are these $a_n$.
>
> **Examples.** $\sqrt2=[1;2,2,2,\dots]$ and $\dfrac{1+\sqrt5}2=[1;1,1,1,\dots]$.

Theorem 3 says that a list and its number belong together. For what hangs under a roof is $1$ divided by something larger than $1$, so it lies between $0$ and $1$. Thus the roof must be the whole part, and so it goes on each lower floor.

The factor $(-1)^n$ is the bell: it is $1$ for even $n$, when the convergent is too small, and $-1$ for odd $n$. The formula in Theorem 1 comes from the number in the hole. One writes the whole tower as the upper floors with $x_{n+1}$ hung under them, $x=\frac{x_{n+1}p_n+p_{n-1}}{x_{n+1}q_n+q_{n-1}}$, and subtracts $\frac{p_n}{q_n}$. The second line holds the error between two bounds, and the left one is at least half as large as the right one. So the error is never much smaller than the right bound.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Irrational number | The same bit comes back, so the measuring never ends | To know that no two wheels fit exactly |
| Error in turn | Too Little on the left, Too Much on the right | To catch a number between two fractions |
| Size of the error | A gap of $1$ divided by both denominators | To know how good a wheel is without digits of the number |
| An endless list is a number | Oliver's list, and the bells close in on it | To make irrational numbers as one likes |
| Golden number | A $1$ on each floor | The slowest tower, to compare the others with |

## Think about it

1. Which towers belong to $\sqrt2-1$ and to $\frac1{\sqrt2}$?
2. Oliver's friend writes the list $3,3,3,3,\dots$ on each floor. Which equation does the number satisfy, and what is the number?
3. In the table $p^2$ and $2q^2$ always differ by $1$. After the wheels $\frac pq$ come the wheels $\frac{p+2q}{p+q}$. Try it, and then find out what becomes of $p^2-2q^2$ in this step.

::: {.answers}
**Answers.** 1. $\sqrt2-1=[0;2,2,2,\dots]$, because only the roof changes. And $\frac1{\sqrt2}=[0;1,2,2,2,\dots]$, because $1$ divided by a number greater than $1$ puts a roof $0$ on its tower. 2. $x=3+\frac1x$, so $x^2=3x+1$ and $x=\frac{3+\sqrt{13}}2$, about $3.303$. 3. From $\frac75$ one gets $\frac{17}{12}$, and so on. $(p+2q)^2-2(p+q)^2=p^2+4pq+4q^2-2p^2-4pq-2q^2=-(p^2-2q^2)$. So only the sign changes. It begins with $1-2=-1$, and therefore it is $1$ or $-1$ for ever.
:::

## History notes

**Cataldi and the root of 18.** Pietro Antonio Cataldi, a mathematician of Bologna, published a small book in 1613 about the shortest way to find the square root of a number. In it he writes the root of $18$ as $4$ and a fraction that goes on under the line, with an $8$ on each floor and a $2$ above each line. (Our towers allow only $1$ above the line, so his is a relative of ours.) He worked out the fractions that one gets by stopping, and he noticed that they are in turn greater and smaller than the root.

*Source: J. J. O'Connor and E. F. Robertson, "Pietro Antonio Cataldi", MacTutor History of Mathematics Archive.*

**A tower that was not believed.** Around 1655 William Brouncker, who later became the first president of the Royal Society, found an endless tower for $\frac4\pi$. It has $1$ on the roof and $2$ on each floor below, and above the lines stand the odd squares $1,9,25,49$ and so on. Christiaan Huygens had strong doubts about it. He gave them up when Brouncker used his tower to work out the first ten decimal places of $\pi$ correctly.

*Source: J. J. O'Connor and E. F. Robertson, "William Brouncker", MacTutor History of Mathematics Archive.*
