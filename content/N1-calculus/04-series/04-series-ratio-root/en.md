---
title: Each Item a Part of the Last
form: 2
quote: "On the thirtieth day I got a billionth of a coin. I have framed it."
by: "One of the thirty masons of that day"
---

On the first day one mason came, on the second there were two, on the third three, and on the fourth Dolsemm stopped learning their names. The river was rising against her bridge, and she wanted one helper more each day. But she also wanted the wages to stay small. So on day $n$ each of the $n$ masons was to get $\frac1{2^n}$ of a coin, that is, one coin halved $n$ times.

The first mason got $\frac12$. On the second day there were two quarters, and that is $\frac12$ again. On the third day it was three eighths. The masons counted their pay and then counted themselves. Alice held the cash box, and Oliver looked along the road, where more and more of them were coming.

![Figure 1. What each day costs. Each box is the wage of one mason. From day 6 on the boxes are too thin to be counted.](figs/01-en.svg)

If more people have to be paid each day, and there is no last day, can the bill have a total?

## The wage halves, the crowd grows

"More people each day, so no end of money," said Oliver. Alice looked into the cash box, where much had gone on the first days and little after that. She asked a new question. She did not ask how large a day was. She asked what part it was of the day before.

| Day | Masons | Wage of each | Cost of the day | Part of the day before, about |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1/2 | 0.5 | |
| 2 | 2 | 1/4 | 0.5 | 1.000 |
| 3 | 3 | 1/8 | 0.375 | 0.750 |
| 4 | 4 | 1/16 | 0.25 | 0.667 |
| 5 | 5 | 1/32 | 0.15625 | 0.625 |

Why do the parts become smaller? From day $n$ to day $n+1$ the wage halves, and the number of masons grows from $n$ to $n+1$. So the cost is multiplied by $\frac12\cdot\frac{n+1}n$. One mason more is a great deal when there are two. It is almost nothing when there are a thousand. So this factor goes to $\frac12$.

This factor is called the **ratio** of two neighbouring items. For items $a_1,a_2,a_3,\ldots$ it is $\frac{a_{n+1}}{a_n}$.

## The bill brings its own neighbour

In the village one finds out about a bill by laying it beside another one that has a total. Nobody had a bill like this. But now look at the ratios from day $4$ on. They are $\frac23$ or less, and they only go down. Day $3$ costs $\frac38$. So day $4$ costs at most $\frac23$ of that, day $5$ at most $\frac23$ of day $4$, and so on. Then the whole bill from day $3$ on is at most

$$\frac38\Bigl(1+\frac23+\frac49+\frac8{27}+\cdots\Bigr)=\frac38\cdot\frac1{1-\frac23}=\frac98 .$$

The brackets hold a geometric series, where each term is the one before times a fixed number, here $\frac23$. We know the sum of such a series. The days $1$ and $2$ cost one coin together. So the total is at most $2\frac18$ coins, for all the masons of all time.

This is only a bound. On this bill Alice could even find the total. Day $n$ costs $\frac{n+1}{2^{n-1}}-\frac{n+2}{2^n}$, so the days are $2-\frac32$, then $\frac32-1$, then $1-\frac58$ and so on. All that stands in the middle cancels, and the total is exactly $2$. Such luck is rare. The bound needs no luck.

![Figure 2. The cost of the days from day 3 on, and the neighbour that shrinks by exactly one third each day. The neighbour is never lower.](figs/02-en.svg)

So nobody had to lend them a neighbour. They made one from the bill itself. This is the **ratio test**. If the ratios go to a number $q$ that is less than $1$, choose a number $r$ between $q$ and $1$. From some item on all ratios are below $r$. From there each item is at most $r$ times the last, and a geometric series with the factor $r$ lies above the bill. So there is a total.

![Figure 3. The ratios of the wages go to 1/2. From the third dot on they are not above 2/3, and 2/3 is less than 1.](figs/03-en.svg)

If the ratios go to a number greater than $1$, then from some item on each item is larger than the last. Such items do not go to $0$, and so there is no total.

## A bill like a volcano

A maker of fireworks heard of this and brought a bill of his own. Item $n$ is $\frac{10^n}{n!}$, where $n!$ means $1\cdot2\cdot3\cdots n$. You get each item from the last if you multiply by $10$ and divide by the number of the new item.

| Item | Coins, about | Part of the item before, about |
|---:|---:|---:|
| 1 | 10 | |
| 2 | 50 | 5.000 |
| 5 | 833.3 | 2.000 |
| 6 | 1388.9 | 1.667 |
| 9 | 2755.7 | 1.111 |
| 10 | 2755.7 | 1.000 |
| 15 | 764.7 | 0.667 |
| 20 | 41.1 | 0.500 |

The items grow, and Oliver went pale. But the factor to item $n+1$ is $\frac{10}{n+1}$, and it goes to $0$. After item $20$ each item is less than half of the last. So all that comes after it is less than item $20$ itself, about $41$ coins. The total is a little more than $22{,}000$ coins. That is a lot of money, but it is a total.

![Figure 4. The items of the fireworks. They rise up to item 9, item 10 is as large, and then they fall to 0. Item 1, with its 10 coins, is too low to be seen.](figs/04-en.svg)

::: {.verse}
**The Volcano Bill**

| Ten coins! Then fifty! A hundred and more!
| The customer hides and he bolts the front door.
| The thousands begin at line six. After ten
| It starts to get tired, and more tired again.
|
| By line twenty each is but half of the last,
| And the worst of the fire and the thunder is past.
:::

So the first ratios do not matter. Only what they do in the long run matters.

## Where the test says nothing

Now Oliver thought that he had it: if each item is smaller than the last, there is a total. He tried it on the stones of the bridge, with the steps $1,\frac12,\frac13,\ldots$. The ratio is $\frac n{n+1}$, and it is less than $1$ each time. And yet these steps pass each distance, as Dolsemm's pile over the river has shown.

What is missing? The ratios $\frac12,\frac23,\frac34,\ldots$ creep up to $1$. Each one is below $1$, but no fixed number below $1$ stands above them all. The number $0.9$ is passed after ten stones, and $0.99$ after a hundred. So no geometric series lies above the bill.

![Figure 5. The ratios of the stones. Each dot is below 1, but each line below 1 is passed at some time.](figs/05-en.svg)

If the ratios go to $1$, this does not mean that there is no total. For the slabs with $\frac1{n^2}$ the ratio is $\bigl(\frac n{n+1}\bigr)^2$, for example $0.9801$ at $n=99$. It goes to $1$ too, and that bill has a total. The test is silent here, and one has to go back and find a neighbour. It sees only bills that shrink as fast as a geometric series or faster.

## A bill that limps

The last bill came from an old carter who could not read well. He always wrote two neighbouring lines in the wrong order: $\frac14,\frac12,\frac1{16},\frac18,\frac1{64},\frac1{32}$ and so on. The ratios are $2,\frac18,2,\frac18$. They do not go to any number.

Alice asked for less. She did not want to know each single factor. She wanted the mean one. Which fixed factor, taken $n$ times from $1$, would lead to item $n$? It is the $n$-th root of the item. For example the third root of $\frac18$ is $\frac12$, because $\frac12\cdot\frac12\cdot\frac12=\frac18$.

| Item number $n$ | Item | Its $n$-th root, about |
|---:|---:|---:|
| 1 | 1/4 | 0.250 |
| 2 | 1/2 | 0.707 |
| 3 | 1/16 | 0.397 |
| 4 | 1/8 | 0.595 |
| 9 | 1/1024 | 0.463 |
| 10 | 1/512 | 0.536 |

The roots limp too, but less and less, and they go to $\frac12$. That is no wonder, for the item is $\frac12$ taken $n$ times and then doubled or halved once. The larger $n$ is, the less this once counts.

![Figure 6. Above, the ratios of the limping bill jump between 2 and 1/8. Below, its roots go to 1/2.](figs/06-en.svg)

If the roots go to a number less than $1$, choose $r$ between that number and $1$ again. From some item on the root is below $r$, so item $n$ is less than $r^n$, and a geometric series lies above the bill. So there is a total. If the roots go to a number greater than $1$, then from some item on the root is above $1$, and so is the item itself. Such items do not go to $0$, and there is no total. This is the **root test**. It works whenever the ratio test works, which we take on trust here, and sometimes when that one does not. But the ratios are often easier to find. For a root that goes to $1$ it is silent as well.

## When may one stop?

There is a number that a calculator shows as $2.718281828\ldots$. It is called $e$, and it is the sum

$$e=1+1+\frac1{2!}+\frac1{3!}+\frac1{4!}+\cdots .$$

The count starts at $0$ here, and $0!$ is set to $1$, so there are two ones. A machine that adds these items has to stop somewhere, and it must know what it has left out. Each item is a part of the last here too: item by item one divides by $2$, $3$, $4$, $5$. If we stop before $\frac1{10!}$, then the next ratios are $\frac1{11}$ or less. So the rest is at most $\frac1{10!}\cdot\frac1{1-\frac1{11}}$, and that is about $0.0000003$.

| Items added | Total, about | The rest is at most about |
|---:|---:|---:|
| 6 | 2.716666666667 | 0.0016 |
| 8 | 2.718253968254 | 0.000028 |
| 10 | 2.718281525573 | 0.0000003 |
| 14 | 2.718281828447 | 0.000000000012 |

So the same idea that shows that there is a total also says how good the running total is. Fourteen items are enough for ten digits after the point. This is how one can calculate numbers that nobody can write down to the end.

## The road so far

![Figure 7. How to question a bill that has no neighbour.](figs/07-en.svg)

On the thirtieth evening Alice wrote on the lid of the cash box:

::: {.verse}
**What Part of the Last?**

| Ask each line, however small,
|     What part it is of the last.
| If one fraction tops them all,
|     Less than one, then hold it fast.
|
| Steps that shrink by it each time
|     Lie above and have a sum.
| But if late parts slowly climb
|     Up to one, the test is dumb.
:::

The water fell, and the masons went home. Dolsemm hung a gate at the end of the bridge. It had no latch yet, and when somebody pushed it, it swung to and fro: one metre out, half a metre back, a third of a metre out. Up to now each bill has only had lines to pay. What happens if the lines go plus and minus in turn?

## The mathematical secret

> **Ratio test.** Let $a_k>0$ and $\dfrac{a_{k+1}}{a_k}\to q$. If $q<1$, then $\sum a_k$ converges. If $q>1$, it diverges. If $q=1$, the test says nothing.
>
> **Root test.** Let $a_k\ge0$ and $\sqrt[k]{a_k}\to q$. If $q<1$, then $\sum a_k$ converges. If $q>1$, it diverges. If $q=1$, the test says nothing.
>
> **The rest.** If $\dfrac{a_{k+1}}{a_k}\le r<1$ for all $k>n$, then $a_{n+1}+a_{n+2}+\cdots\le\dfrac{a_{n+1}}{1-r}$.

Here $q$ is the limit of the factors. In the proof one needs a fixed number $r$ between $q$ and $1$, not equal to either of them. If you know only that each ratio is below $1$, you have no $r$. The third statement gives the bounds in the table for $e$, with $r=\frac1{n+2}$ if one stops at $\frac1{n!}$. The root test is often named after Cauchy. It is not the same as his test with the late blocks.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Ratio test | More masons, but the wage halves | Items with powers and with $n!$ |
| The number $r$ below $1$ | A line above all the late dots | Make a geometric neighbour from the bill |
| The silent case | The stones creep up to $1$ | Do not conclude anything there |
| Root test | The carter who limps | Items whose ratios jump |
| The bound for the rest | The next item, divided by $1-r$ | Know when one may stop |

## Think about it

1. A bill has the items $\frac{n^3}{3^n}$. The first ratios are $\frac83$ and $\frac98$, so it rises. Does it have a total?
2. On the stones $\frac1n$, Oliver has calculated ratio number $1000$. It is about $0.999$. "Less than $1$," he says, "so there is a total." What do you ask him?
3. Dolsemm wants to go home after day $10$ and to put aside enough for all the days that are left. How much is enough? Use the bound for the rest.

::: {.answers}
**Answers.** 1. Yes. The ratio is $\frac13\cdot(\frac{n+1}n)^3$, and it goes to $\frac13$. The rise at the beginning costs only a few coins. 2. "Which number below $1$ stands above all the late ratios?" He cannot name one, for the ratio $\frac n{n+1}$ passes each number below $1$. 3. Day $11$ costs $\frac{11}{2048}$, and the ratios from there on are at most $\frac6{11}$. So $\frac{11}{2048}\cdot\frac1{1-\frac6{11}}$ is enough, about $0.0118$ coins. Exactly $\frac{12}{1024}$ is needed, about $0.0117$: after day $n$, all that is left of the total $2$ is $\frac{n+2}{2^n}$.
:::

## History notes

**The child from the church steps.** The ratio test has the name of Jean Le Rond d'Alembert. As a newly born child he was left on the steps of the church of St Jean Le Rond in Paris, and he got his name from it. The wife of a glazier brought him up. Later he wrote for the great French encyclopedia, and there he asked in 1754 for a firm foundation for the theory of limits. His thoughts about limits led him to the test. It stands in the fifth volume of his collected mathematical papers, which appeared between 1761 and 1780.

*Source: J. J. O'Connor and E. F. Robertson, "Jean Le Rond d'Alembert", MacTutor, University of St Andrews.*
