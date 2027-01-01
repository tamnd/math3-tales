---
title: Compare the Hangers
form: 2
quote: "I sell two tubas a day, on average. What an average tuba sounds like, I would rather not say."
by: "The tuba stall"
---

The next morning two crates from the archive stood at the market gate, and on each of them was pasted a notice: *For each crate that is opened, one cheese is due.* The market master owned one cheese. He had asked the archive a harmless question. At the tuba stall two tubas are sold on an average day, and he wanted to know how often there is a day without any. Unfortunately he did not know how many visitors come to the market, so he had asked for the answer for two visitors, for three, for four, and so on up to ten thousand. On the first crate stood LAWS. It held nearly ten thousand tables with fifty million numbers altogether, and the cart had sunk into the ground under it. On the second crate stood HANGERS, and one could lift it with a finger. Which of them should he pay for?

![Figure 1. Two crates and one cheese. The left crate holds all the numbers, and the right one holds only curves.](figs/01-en.svg)

First the model. There are $n$ visitors. Each of them buys a tuba with the chance $2/n$, independently of the others. So the mean is $n\cdot\frac2n=2$ tubas a day, whether many people come or few. The question is whether the rest of the law also stays nearly the same.

## What a hanger is

Choose a number $t$, give each value $x$ of a law the weight $e^{tx}$, and take the mean of the weights: this mean, for each $t$, is the hanger of the law. The name comes from chapter 9, where all the chances of a law hung like tickets on one curve. Take the market wheel with the five equal fields 0, 0, 0, 1 and 4. For $t=\frac12$ its weights are these.

| Field | 0 | 0 | 0 | 1 | 4 | Mean |
|---|---:|---:|---:|---:|---:|---:|
| Weight | 1 | 1 | 1 | 1.65 | 7.39 | 2.41 |

For a large $t$ the large numbers become very heavy. For a $t$ below 0 they become light, and the small numbers count most. So each $t$ looks at the law in another way, and if one draws the mean weight above each $t$, one gets a curve. Its long name is the **moment generating function**, and it is written like this:

$$M(t)=\text{the mean of }e^{tX}.$$

![Figure 2. The weights of the five fields of the market wheel for t = 1/2. The four buns weigh more than all the rest together.](figs/02-en.svg)

We bring two things along from chapter 9. If one adds independent numbers, their hangers are multiplied. And if two laws have the same finite hanger on some interval around 0, they are the same law.

The market master needed only *nearly* the same. Alice proposed to weigh each law once and to compare the results, and because $t=0$ is the simplest number, she took $t=0$. The wheel weighed 1. The tubas weighed 1. Everything in the market weighed 1. Oliver had seen it coming: $e^{0\cdot x}$ is 1 for each $x$, so at 0 all hangers hang from the same nail. One has to look to both sides of the nail.

![Figure 3. Three hangers: exactly one bun for each customer, the market wheel, and the tubas. At 0 they all have the height 1. Next to it they separate.](figs/03-en.svg)

How far to each side? A small interval is enough, and this is the news of today. If the hangers of some laws come near to the hanger of a law, for each $t$ in a small interval around 0, then the laws themselves come near to this law, in the way of 11.2: the chance of "at most $x$" tends to the right one wherever the limit does not jump. This is called the **continuity theorem**.

We take it on trust. The full proof is in the volume on measure and probability (P3), but one can say what it has to do. First it must show that no chance runs away to very large numbers. We shall see below, at the tubas, how the hangers prevent this. Second, suppose that some of the laws came near to one law and some to another. Both would have the same hanger, and two different laws cannot share one. The market master wrapped up the cheese, sighed and paid for the light crate.

::: {.verse}
**On the Nail**

| We hung up the wheel and we hung up the coin,
|     The tubas, the buns and the sand.
| At nought every one had the very same height;
|     They hung from one nail in a band.
|
| So look to the left of the nail, and the right,
|     A little way out on each side:
| The curves that together began at the nail
|     Grow apart there, some narrow, some wide.
|
| And if they come close on both sides of the nail,
|     The laws will come close as a pair
| In every "at most", if you ask as you should,
|     And not at a jump in the stair.
:::

## Many times nearly one

In the crate lay a slip of paper, and on it stood only $e^{2(e^t-1)}$. Where does this come from? One visitor buys nothing with the chance $1-\frac2n$, which weighs 1, and one tuba with the chance $\frac2n$, which weighs $e^t$. So his hanger is

$$\left(1-\frac2n\right)\cdot1+\frac2n\cdot e^t=1+\frac{2(e^t-1)}n.$$

The visitors are independent, so $n$ equal hangers are multiplied, and that makes a power:

$$\left(1+\frac{2(e^t-1)}n\right)^n.$$

What becomes of it when the crowd grows? Oliver said 1, for the bracket goes to 1, and 1 times 1 stays 1. Alice said that a fixed number above 1 grows beyond all limits if one multiplies it with itself often enough. Both sentences are true, but neither fits: the bracket is never quite 1, and it is not fixed either. Take the simplest case $\left(1+\frac1n\right)^n$: for $n=10$ it is 2.594, for 100 it is 2.705, for 1000 it is 2.717, and it tends to $e=2.718\dots$. The logarithm shows the reason. For a small $u$, $\ln(1+u)$ is nearly $u$, so $n$ times the logarithm of $1+\frac cn$ is nearly $n\cdot\frac cn=c$. Hence

$$\left(1+\frac cn\right)^n\to e^c.$$

This remains true if $c$ still changes a little with $n$, as long as it settles down to a fixed number. We shall need that tomorrow. For the tubas $c$ is $2(e^t-1)$, and the limit is $e^{2(e^t-1)}$. At $t=1$, for example, $c=3.44$, and the limit is 31.08.

| Visitors n | t = −1 | t = 1/2 | t = 1 |
|---:|---:|---:|---:|
| 10 | 0.26 | 3.39 | 19.18 |
| 100 | 0.28 | 3.63 | 29.34 |
| 1000 | 0.28 | 3.66 | 30.90 |
| limit | 0.28 | 3.66 | 31.08 |

Here we also see why no chance can run away. At $t=1$ no hanger in the table is higher than 31.08. But each case with ten or more tubas has at least the weight $e^{10}\approx22\,000$. So the chance of such a day is at most $31.08/22\,000$, about 0.0014, for each number of visitors.

![Figure 4. The hangers of the tuba stall for 4, 10 and 100 visitors, and the curve to which they tend. The small window shows the left side 15 times as high.](figs/04-en.svg)

Whose hanger is the limit? It belongs to the law of Poisson with the mean 2, which we met in chapter 5 and which gives the chance $e^{-2}\,2^k/k!$ to the number $k$. To find its hanger we weigh each $k$ with $e^{tk}$ and add up. The series $1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots=e^x$ helps us, with $x=2e^t$:

$$\sum_{k\ge0}e^{tk}\cdot e^{-2}\frac{2^k}{k!}=e^{-2}\sum_{k\ge0}\frac{(2e^t)^k}{k!}=e^{-2}\,e^{2e^t}.$$

This is $e^{2(e^t-1)}$. The hangers come near, so the laws come near, says the theorem. Between two whole numbers nothing jumps, so we may ask there, for example at one half: "at most a half" means no tuba at all. In this way we get each single chance.

| Tubas | 0 | 1 | 2 | 3 or more |
|---|---:|---:|---:|---:|
| 10 visitors | 0.107 | 0.268 | 0.302 | 0.322 |
| 100 visitors | 0.133 | 0.271 | 0.273 | 0.323 |
| 1000 visitors | 0.135 | 0.271 | 0.271 | 0.323 |
| limit | 0.135 | 0.271 | 0.271 | 0.323 |

(The last digits are rounded.) So one does not have to know how many visitors come, if only there are many: on about 135 of 1000 days no tuba is sold, and this is one day in 7.4. The market master wrote it down, and the heavy crate went back unopened. In chapter 5 this law came from the formulas of the single bars. Now it came from the hangers.

![Figure 5. The number of tubas that are sold in a day, for 10 visitors, for 100 visitors and in the limit.](figs/05-en.svg)

## A parcel and an empty hook

At the bottom of the crate lay two more things. The first was the hanger of a parcel. On day number $n$ a parcel comes with the chance $1/n$, and if it comes, it weighs $n$ pounds. Otherwise the postman brings 0 pounds. The chance of 0 is $1-\frac1n$, so 0.9 on day 10 and 0.99 on day 100, and it tends to 1. The laws come near to the law of somebody who never gets anything. And the hangers? At $t=1$ the hanger of day $n$ is

$$1-\frac1n+\frac{e^n}n.$$

This is 2203.5 on day 10, and on day 20 more than 24 million. But the hanger of "always 0" is 1 everywhere. The laws come near one another and the hangers do not, because $e^{tx}$ gives an enormous weight to a parcel that hardly ever comes. So the theorem has a direction. From near hangers one may conclude near laws, but not the other way round.

![Figure 6. The parcel on days 2, 5 and 10. The bar at 0 grows, and the parcel moves away to the right. The hanger at t = 1 does not settle down at all.](figs/06-en.svg)

The second thing was a hook with nothing on it. It belonged to a quite orderly law with the mean 1.5 and the variance 0.75, in which a number is larger than $x$ with the chance $1/x^3$, for each $x$ from 1 on. This chance falls quickly, but $e^{tx}$ grows more quickly than each power of $x$ falls, even if $t$ is tiny. So the mean weight is infinite for each $t$ above 0. Such a law has no hanger on any interval around 0, and today's theorem has nothing to say about it. The market master hung the empty hook on the wall of his office, where it will be of use to us in 11.6.

## The road so far

![Figure 7. The way from two crates to the law of rare buyers.](figs/07-en.svg)

::: {.verse}
**The Postman**

| The postman brings nothing on most of his days,
|     And later still less than before.
| But once in a while, when he comes, he must knock
|     With a parcel too big for the door.
|
| We look at his days, and we nod, and we say
|     That nothing is nearly his load.
| But the hanger bends down, for it thinks of the day
|     When the parcel comes up the road.
:::

We came to the market for the hill and not for the tubas. The hill has a hanger too, chapter 9 has calculated it, and it is a short one: $e^{t^2/2}$. So the way is open. We must weigh a standardized sum, for the coins, for the wheel, for anything with a hanger, and look what comes out for many terms. But the wheel and the coin look so different. Why should $t^2/2$ come out both times, and what becomes of all that is lopsided in the wheel?

## The mathematical secret

> **The continuity theorem for moment generating functions.** For a random variable $X$ let $M_X(t)=\mathbb E\left[e^{tX}\right]$. Let $Z,Z_1,Z_2,\dots$ be random variables, and let $t_0>0$. Suppose that all their functions $M$ are finite for $|t|<t_0$, and that
>
> $$M_{Z_n}(t)\to M_Z(t)\quad\text{for each }t\text{ with }|t|<t_0.$$
>
> Then $Z_n$ converges in distribution to $Z$. (Proof in Volume P3.)
>
> **Powers near 1.** If $c_n\to c$, then $\left(1+\dfrac{c_n}n\right)^n\to e^c$.
>
> **Rare events.** If $S_n$ counts the successes in $n$ independent trials with the chance $\lambda/n$ each (for $n\ge\lambda$), then $S_n$ converges in distribution to the law of Poisson with the mean $\lambda$.

How to read the signs: $\mathbb E$ is the mean, and $M_X$ is the hanger of $X$. The index $n$ of $Z_n$ is only a number in a row of random variables; for us it is the number of terms. $|t|<t_0$ is the interval around 0, and it may be as small as we like, if only it is the same one for all $n$. $c_n$ is the $c$ that may still change with $n$. The Greek letter $\lambda$ (lambda) is a fixed positive number; for the tubas it is 2.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The hanger M(t) | The mean of the weights of all fields | Put a whole law on one curve |
| At 0 each hanger is 1 | All of them on one nail | Compare on an interval around 0, one place is too little |
| Near hangers give near laws | Pay for the light crate | Find a limit without looking at the bars |
| 1 + c/n to the power n | Many times nearly one | Limits of products with many equal factors |
| It works in one direction only | The parcel, and the empty hook | Know when to use another tool |

## Think about it

1. Each number of the market is multiplied by 0. What is the hanger of the result, and to which law does it belong?
2. A die is thrown 6 times, and we hope for a six. Then a drum with 1000 numbers is turned 1000 times, and we hope for the number 1000. How large are the two chances that our wish is never fulfilled? To which number do such chances tend?
3. The hangers of some laws come nearer and nearer to the function that is $\frac12+\frac12e^t$. What will these laws look like for large $n$?

::: {.answers}
**Answers.** 1. The mean of $e^{t\cdot0}=1$ is 1 for each $t$. It belongs to the law in which 0 is certain. 2. $\left(1-\frac16\right)^6=0.335$ and $\left(1-\frac1{1000}\right)^{1000}=0.368$. Here $c=-1$, and the limit is $e^{-1}=0.368$. 3. The limit is the hanger of a fair coin with the numbers 0 and 1, because each of the two weights $e^{0}=1$ and $e^t$ has the chance 1/2. By the theorem the laws come near to it: about half of the chance gathers at 0 and half of it at 1.
:::

## History notes

**One name, two curves.** Laplace was the first to apply functions of this kind to chances, in 1810. The name "fonction caractéristique" stands in the book on probability by Henri Poincaré from 1912, and there it means the curve that we have called a hanger. Later the name moved to another curve, which we shall need in 11.6. "Moment generating function" came into English in 1929 with a paper by R. A. Fisher, who had probably seen the French words in a paper by V. Romanovsky. Some English papers of the 1930s still used the new name for the other curve. Since about 1940 each of the two has kept its own.

*Source: J. Miller and others, Earliest Known Uses of Some of the Words of Mathematics, entries "Characteristic function" and "Moment generating function", MacTutor, University of St Andrews.*
