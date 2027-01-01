---
title: The Last Cart
form: 2
quote: "I do not pull five. I do not pull seven. I am not a balance, I am a donkey."
by: "The donkey, as the mason translates it"
---

The donkey in the mason's yard knows one number, and it is six. With six stones on the cart it walks off by itself. With seven it sits down, and with five it turns its head and looks at you until you are ashamed. So the mason loads six stones into each cart, and whatever is left when no cart can be filled any more stays on the ground beside the gate.

One morning $47$ stones had to go to the bridge, and Professor Abel was to lead the donkey. Alice, Oliver and the mason worked out the loads, and before breakfast each of them hung a slip on the gate.

| Slip | Full carts | Stones left over | What it adds up to |
|---|---:|---:|---|
| Alice | $7$ | $5$ | $7\cdot6+5=47$ |
| Oliver | $6$ | $11$ | $6\cdot6+11=47$ |
| the mason | $8$ | $-1$ | $8\cdot6-1=47$ |

Oliver had been hungry and had stopped counting early. The mason had filled up the eighth cart in his head with a stone that he meant to borrow from his neighbour. The professor added up. All three slips came to $47$. Nobody had made a mistake, and still he could not tell how many times he had to walk to the bridge.

What does a slip need, so that only one of them can be right?

::: {.verse}
**Three Slips**

| "Seven full carts, and five stones to spare."
| "Six full carts, and eleven lie there."
| "Eight full carts, if you lend me one stone."
| The donkey just counted to six on his own.
:::

![Figure 1. Three slips for 47 stones. Each of them is true.](figs/01-en.svg)

## A rest that deserves its name

If eleven stones are left, one more cart can be filled. So eleven is not yet a rest. And if $-1$ stone is left, nothing is left at all, and something is missing. Alice's slip is the one that nobody can improve. Her rest is not below $0$, and it is too small for a cart.

So we demand two things of what is left over: it is **at least $0$**, and it is **smaller than one load**. Then the number of full carts is called the **quotient**, and what is left over is called the **remainder**. For $47$ stones and carts of $6$ the quotient is $7$ and the remainder is $5$.

That sounds like something from the second year at school. But now comes the question of this book. How do we know that there is such a slip for each number of stones, and that there are never two?

## There is always one, and there is only one

Write down what is left after $0$ carts, after $1$ cart, and so on.

![Figure 2. What is left after 0, 1, 2, ... carts. Each cart takes six away. The orange strip has the six places 0 to 5, and exactly one of the numbers falls into it.](figs/02-en.svg)

First, **there is one**. Some of these numbers are not below $0$, for example the $47$ at the start. By Rule 8 from the board in 8.1, one of them is the smallest. Could this smallest one be $6$ or more? Then one more cart could be filled, and what is left would be smaller and still not below $0$. But we have already got the smallest. So it lies below $6$, and it is what we are looking for.

And **there is only one**. Suppose that two people bring two good slips for the same stones. Both remainders lie between $0$ and $5$, so they are less than $6$ apart. But two numbers in the row above are always a whole number of loads apart: $0$, $6$, $12$ and so on. Of these, only $0$ is less than $6$. So the two remainders are equal, and then the numbers of carts are equal too.

Nothing in this depends on $47$ or on $6$. It needs only a start that is not below $0$. For $a\ge0$ stones and carts for $b$ stones it says: there is exactly one $q$ and exactly one $r$ with

$$a=q\cdot b+r\qquad\text{and}\qquad 0\le r<b.$$

This is called the **division algorithm**, although it is a theorem. An algorithm is a fixed list of steps. Here the steps are the carts: whoever loads them one after the other finds the two numbers.

The number of stones may also be small. With $6$ stones and a very large cart for $47$, no cart is filled, and all six are left: $6=0\cdot47+6$. Only one kind of cart is no good. Oliver once harnessed one whose bottom had fallen out. It holds $0$ stones. You load and load, and what is left does not get less. No remainder can be at least $0$ and also smaller than $0$. So $b$ must not be $0$.

## A debt of forty-seven

A week later it was the other way round. The yard owed the bridge builders $47$ stones, and in the mason's book that is $-47$. Oliver already had the answer. "The same with a minus," he said. "Minus seven carts, remainder minus five." It does add up, since $(-7)\cdot6-5=-47$. But a remainder of $-5$ is a missing remainder, and we have just agreed that this does not count.

The donkey solved the problem, because it pulls six stones or none. If seven carts go to the bridge, five stones are still owed. So an eighth has to go. Eight carts bring $48$ stones, the debt is paid, and the bridge builders hand one stone back.

$$-47=(-8)\cdot6+1$$

The remainder is $1$, the stone that came home. But why is the quotient $-8$? Last week carts left the yard for the bridge too, and it was $+7$. The sign does not tell where the carts go. It tells what the number is made of. A heap of $47$ is seven loads of $+6$ and $5$ stones. A debt of $47$ is eight loads of $-6$ and $1$ stone back, and $8\cdot(-6)=(-8)\cdot6$.

![Figure 3. A debt of 47 stones. Eight carts bring one stone too many, and that stone comes back.](figs/03-en.svg)

Does every debt have such a slip? The row of rests cannot start at $-47$ and go down, for then no number in it is at least $0$. So first pay in full loads, one after the other:

$$-47,\ -41,\ -35,\ \dots,\ -11,\ -5,\ 1$$

After enough loads the number is no longer below $0$. If it were $6$ or more, we could take loads away again, as before. So a good slip exists here too. The proof that there is only one did not ask about the sign. The theorem holds for **all** integers $a$.

Why is the remainder not $5$ again? On the number line one sees it at once. The quotient belongs to the last multiple of $6$ that is not beyond the number. For $47$ that is $42$, and from there it is $5$ steps to the right. For $-47$ it is $-48$, and from there it is only $1$ step. From $47$ up to $48$ it is $1$ step too, and on the other side of $0$ this same step leads from $-48$ to $-47$. The two remainders $5$ and $1$ add up to a full load.

![Figure 4. The remainder is the way from the last multiple of 6 on the left. It is measured to the right on both sides of 0.](figs/04-en.svg)

| Number | Quotient | Remainder | Check |
|---:|---:|---:|---|
| $47$ | $7$ | $5$ | $7\cdot6+5$ |
| $-47$ | $-8$ | $1$ | $(-8)\cdot6+1$ |
| $48$ | $8$ | $0$ | $8\cdot6+0$ |
| $-48$ | $-8$ | $0$ | $(-8)\cdot6+0$ |
| $4$ | $0$ | $4$ | $0\cdot6+4$ |
| $0$ | $0$ | $0$ | $0\cdot6+0$ |

If you ask a computer, be careful. In the languages C, Java and Go, what is left of $-47$ after division by $6$ is given as $-5$, as Oliver said. In Python it is $1$. Both slips add up, but they follow different rules, and a programmer has to know which.

## Six drawers for all numbers

Now each integer has exactly one remainder when it is divided by $6$. So one can put all integers into six drawers, with the labels $0$ to $5$. None is left outside, and none lies in two drawers. In drawer $0$ are the numbers that $6$ divides, for "remainder $0$" and "goes in without a rest" are the same thing.

![Figure 5. Six drawers. Each integer lies in exactly one of them, also the numbers below 0.](figs/05-en.svg)

With carts for two stones there are only two drawers. In one lie the numbers $2k$, in the other the numbers $2k+1$. They are the even and the odd numbers. Everybody believes that each number is even or odd and never both. Now it has a reason: there is a remainder, there is only one, and below $2$ there is room only for $0$ and $1$.

The drawers can do more. The customer wants to lay the $47$ stones as a full square, with as many in a row as there are rows. Does that work? One could try. But let us ask for the remainder. Carts for two stones do not help, because $47$ leaves $1$, and so does the square $25$. So take carts for three. The side of a square is $3k$ or $3k+1$ or $3k+2$ stones long. There is no fourth case. For the side $3k+1$ we get

$$(3k+1)(3k+1)=9k^2+6k+1=3\,(3k^2+2k)+1.$$

With $k=1$ this is a square of side $4$, and $16=3\cdot5+1$. The other two cases go in the same way:

| Side | Number of stones in the square | Remainder |
|---|---|---:|
| $3k$ | $3\,(3k^2)$ | $0$ |
| $3k+1$ | $3\,(3k^2+2k)+1$ | $1$ |
| $3k+2$ | $3\,(3k^2+4k+1)+1$ | $1$ |

So a square of whole stones never leaves the remainder $2$. But $47=3\cdot15+2$. This cannot be a square, and neither can any other number in that drawer, however long it is. Three cases have settled infinitely many squares, because each number lies in one of the three drawers.

![Figure 6. A square of side 5 = 3 + 2. The four pieces have 9, 6, 6 and 4 stones. Only the 4 leaves one over.](figs/06-en.svg)

The professor now accepts a slip only if what is left over is at least $0$ and below $6$. There is one such slip each morning, whoever writes it.

## The road so far

![Figure 7. The theorem rests on the two reasons on top, and the drawers rest on the theorem.](figs/07-en.svg)

The rest used to be the thing that made a stone or a cart fail. Now it is a second answer that belongs to each division, and one can work with it.

::: {.verse}
**The Last Cart**

| Fill up the carts while a load can be found.
| The rest is too little, and stays on the ground.
| If it were as much as a full cart, or more,
| Another could go where the last went before.
|
| And if you owe stones, let the carts pay for all.
| The rest is what comes back again, and it's small.
:::

One can do the same with a rod and a stone. Lay the rod along the stone as often as it goes. The piece that is left is shorter than the rod. Then it could itself be a rod. Whom could it measure?

## The mathematical secret

> **The division algorithm.** Let $a$ and $b$ be integers with $b>0$. There is exactly one pair of integers $q$ and $r$ with
>
> $$a=qb+r\qquad\text{and}\qquad 0\le r<b.$$
>
> $q$ is the **quotient** and $r$ is the **remainder** of $a$ on division by $b$. The remainder is also written $a\bmod b$.
>
> **Remainder zero.** For $b>0$: $b\mid a$ exactly when $a\bmod b=0$.
>
> **Even and odd.** Each integer is $2k$ or $2k+1$ for an integer $k$, and never both.
>
> If $b$ is negative, the same is true with $0\le r<\lvert b\rvert$.

How to read the signs: $0\le r<b$ says that $r$ is at least $0$ and smaller than $b$, so there are $b$ possible remainders, $0,1,\dots,b-1$. The word "mod" in $47\bmod6=5$ is read "forty-seven modulo six is five". The proof has two halves, and each uses something from 8.1. That there is a pair comes from the smallest number in the row, Rule 8. For a negative $b$ one takes carts for $\lvert b\rvert$ stones and changes the sign of the quotient: $47=7\cdot6+5=(-7)\cdot(-6)+5$. That there is no second pair comes from the fact that no multiple of $b$ lies strictly between $0$ and $b$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $a=qb+r$ | Full carts and what stays on the ground | Turn a division into an equation |
| $0\le r<b$ | The coloured strip | Choose the one right slip out of many true ones |
| Negative numbers | Eight carts, one stone comes back | Get remainders right below $0$ |
| Drawers | Each number in exactly one | Settle all numbers with a few cases |

## Think about it

1. What are quotient and remainder of $-100$ on division by $7$?
2. A program tests whether $n$ is odd by asking whether the remainder of $n$ by $2$ equals $1$. It is written in a language that gives $-5$ for $-47$ and $6$. For which $n$ does it go wrong?
3. In the proof that there is a good slip, where did we use that a cart holds at least one stone?

::: {.answers}
**Answers.** 1. $-105=(-15)\cdot7$ is the last multiple that is not beyond $-100$, and from there it is $5$ steps. So the quotient is $-15$ and the remainder is $5$. 2. For the negative odd numbers. For $-3$ this language gives $-1$, and $-1$ is not $1$, so the program says "not odd". One should ask whether the remainder is different from $0$. 3. Where one more cart makes the rest smaller. If a cart holds $0$ stones, the rest stays the same, and the smallest rest does not have to be smaller than a load.
:::

## History notes

**A slip for the years before 1970.** In 2010 Guido van Rossum, who made the language Python, explained why it rounds a quotient down, so that $-5$ divided by $2$ gives $-3$. In C the same division is cut off toward $0$. One of his examples is about time. Many computers count time in seconds since the start of 1970, and a day has $86\,400$ seconds. So the remainder of the time on division by $86\,400$ tells you how late it is in the day. A moment before 1970 has a negative number. With the remainder that is at least $0$ the answer is still right. With the other kind, he wrote, it would be meaningless.

*Source: G. van Rossum, "Why Python's Integer Division Floors", The History of Python, 24 August 2010.*

**The last day of a long year.** On 31 December 2008, thousands of music players of one kind stopped at the same time. They were the first Zunes with 30 gigabytes, made by Microsoft. The company said that the cause was a fault in the internal clock, in the way in which it dealt with a leap year. The advice to the owners was to let the battery run empty, to charge it, and to switch the player on again the next day. The news did not say more. But one can see why leap years are a trap. A year has $365$ days or $366$. Whoever counts full years from a number of days has carts of two sizes, and has to know before each cart which size comes next.

*Source: BBC News, "Microsoft Zune affected by 'bug'", 31 December 2008.*
