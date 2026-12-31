---
title: A Curve out of Coins
form: 2
quote: "My coin has never seen the sea. That is why I trust its drawing: it cannot flatter."
by: "Arthur, to the harbour clerk"
---

"With throws," said the harbour clerk. She said it slowly, in the way in which one repeats an address that cannot be right.

She had come aboard with the map of the bay under her arm, one sheet wide. She had measured the shore at five posts, from the left edge of the sheet to the right edge, and between the posts it runs straight. The place on the lower edge is a number $x$ from $0$ to $1$. The height of the shore above it is $f(x)$.

![Figure 1. The shore on the map, with its five posts. At one quarter of the way it has a sharp cape of height 0.8.](figs/01-en.svg)

"The other harbours have no copy of my map," she said. "I can send them a letter, and in it a rule: numbers to be multiplied and added, nothing else." So the whole line, with all its corners, had to become a sum of powers of $x$ with numbers in front of them. For a wavy line one may hope for that. But a sum of powers has no corners. The steepness of $x$, $x^2$, $x^3$ and so on changes only gradually, and so does that of a sum of them. At a corner it changes at once.

## One place, one coin

Arthur began with a single place, $x=\frac14$. For this place he needed a coin that falls heads with the chance $\frac14$. The rain had shown him how to get one. He held a ruler out into it, as long as the map is wide. The drops fall on all places of the ruler with equal chances. Each drop on the ruler counted as one throw: to the left of $x$ it was heads, to the right tails. One quarter of the ruler lies to the left of $\frac14$, so heads has the chance $\frac14$.

He threw four times and had one head. The share of heads was $\frac14$, so he looked up the height at $\frac14$ and wrote down $0.8$. He threw four times again and had two heads. The share was $\frac24$, so he looked up the height at $\frac12$ and wrote down $0.3$. He went on like this and took the average of all that he had written.

"You want to know the height at one quarter," said Oliver, "and you look it up in the wrong places."

They were wrong, but most of them were near. The share of heads likes to be near the chance of heads. That is the law of this whole chapter. If one throws often enough, the share is almost certainly close to $x$, and if the line makes no jump, the height there is close to $f(x)$.

## Nobody has to throw

Alice noticed that the average need not be waited for. It settles down at a mean, and a mean can be worked out. For four throws with the chance $\frac14$ of heads these are the chances from Chapter 5, all with $256$ below the line:

| Heads | Share | Height there | Chance |
|---:|---:|---:|---:|
| 0 | 0 | 0.2 | 81/256 |
| 1 | 1/4 | 0.8 | 108/256 |
| 2 | 1/2 | 0.3 | 54/256 |
| 3 | 3/4 | 0.6 | 12/256 |
| 4 | 1 | 0.1 | 1/256 |

Height times chance, added up, is $\frac{126.1}{256}\approx0.493$. The cape has the height $0.8$. With four throws the coin is a bad draughtsman.

![Figure 2. Four throws for the place one quarter. The dots are the five heights that can be looked up, and the larger a dot, the larger its chance. The cross marks the mean, 0.493.](figs/02-en.svg)

Now the same for every place $x$. A row of throws with $k$ heads and $n-k$ tails has the chance $x^k(1-x)^{n-k}$, and there are $\binom nk$ such rows. So the mean height after $n$ throws is a sum with one part for each number of heads:

$$f\!\left(\tfrac kn\right)\binom nk\,x^k(1-x)^{n-k},\qquad k=0,1,\dots,n$$

With $n=4$, $x=\frac14$ and $k=1$ the height is $0.8$, and the rest is $4\cdot\frac14\cdot\left(\frac34\right)^3=\frac{108}{256}$. This is the second row of the table.

And there is the letter for the other harbours. The heights $f(\frac kn)$ are fixed numbers from the map. Everything else is multiplying and adding, so the sum is a **polynomial** in $x$. For two throws and a line with the heights $0.2$, $0.8$ and $0.4$ at $0$, $\frac12$ and $1$ it is

$$0.2\,(1-x)^2+1.6\,x(1-x)+0.4\,x^2=0.2+1.2x-x^2$$

No coin is left in it, only numbers and $x$.

::: {.verse}
**The Draughtsman**

| "A quarter's where I want the height!"
|     The coin came down: a half.
| It looked up there, and wrote it right,
|     And let the others laugh.
|
| It went on looking, east and west
|     Of where it should have been,
| And wrote it down, and gave, at best,
|     A height that lay between.
|
| It cut the cape, it filled the bay,
|     It had no edge to show.
| "Now throw," they heard the harbour say,
|     "And nearer it will go."
:::

## More throws, better curve

The clerk drew the curves for more throws on her map, all from the same shore.

![Figure 3. The shore and three curves from coins, for 4, 20 and 100 throws. The more throws, the closer the curve.](figs/03-en.svg)

| Throws | Height at the cape | Largest gap on the whole map |
|---:|---:|---:|
| 4 | 0.493 | 0.307 |
| 20 | 0.634 | 0.166 |
| 100 | 0.724 | 0.076 |
| 1000 | 0.776 | 0.024 |

The worst place is the cape each time. A smooth curve can come as near to a corner as one likes, but it has to go round it.

## Why it is near everywhere

It is not enough to be near at one place. The clerk wanted one number $n$ that serves the whole map. Alice divided the throws into two kinds.

**The share is near.** Choose a small distance $d$. If the share of heads is less than $d$ away from $x$, one looks up the height at a place less than $d$ away. This shore is nowhere steeper than $2.4$, so the height is wrong by less than $2.4\,d$.

**The share is far.** Then the height can be quite wrong, but never by more than $1$, since all heights lie between $0$ and $1$. And this happens seldom. By the weak law the chance is at most $\frac1{4n\,d^2}$, whatever $x$ is.

Together the curve is off from the shore by at most

$$2.4\,d+\frac1{4n\,d^2}$$

There is no $x$ in it, so it holds for the whole map at once. First choose $d$ to make the first part small, for example $d=0.01$. Then choose $n$ to make the second part small. For $100\,000$ throws the sum is $0.024+0.025=0.049$. This is a very careful promise. By the table the largest gap is $0.024$ already after 1000 throws.

![Figure 4. The chances of the share of heads for the place one quarter, with 20 and with 100 throws. The orange bars are 0.1 or more away from it. Their sum is 0.44 above and 0.03 below.](figs/04-en.svg)

The steepness helped, but it is not needed. For each line without a jump on the whole stretch from $0$ to $1$, ends included, and for each error that one allows, there is a distance $d$ that serves all places at once. This has to be said, for the line $\frac1x$ has no such distance: near $0$ it becomes steeper without end. But it has no height at $0$, so it is not one of our lines. We take the general statement on trust; it belongs to the volume on analysis. So for each such line there are sums of powers that come as near to it as one likes, everywhere at the same time. This theorem was found by Weierstrass. The proof with the coin is Bernstein's, and the curves are called **Bernstein polynomials**.

## What the coin cannot do

The curve starts exactly at the first post, since a coin with the chance $0$ never falls heads. In the same way it ends exactly at the last post. But as a rule it does not go through the posts between them.

It is also slow. For ten times the throws the gap at the cape becomes only about three times smaller. Whoever wants a good curve quickly takes other methods. This one shows that it can be done at all, and for which lines.

And the line must not jump. The clerk had a second sheet with a quay on it, a wall of stone that rises straight up from $0.2$ to $0.8$. Just at the wall the coin looks up the low side about half of the time and the high side the other half. The curve passes through the middle, $0.5$, and more throws do not change that. This is exact for an odd number of throws. For an even number the share can also fall just on the wall, and then the curve is a little off $0.5$ there, less and less with more throws.

![Figure 5. A quay with a jump. The curves for 5, 21 and 101 throws become steeper, but at the wall they all have the height 0.5.](figs/05-en.svg)

## The road so far

![Figure 6. From a place on the map to one polynomial for the whole shore. Each of the two conditions stands beside the step that needs it.](figs/06-en.svg)

::: {.verse}
**A Letter to the Harbours**

| Take any line that does not leap.
| Its hills may be both sharp and steep.
| For every place there is a coin
| That finds you heights for you to join:
| A few from left, a few from right,
| And, after many throws, not quite
| The height itself. But weigh them all,
| And see the error growing small.
| Then send the numbers, row by row,
| And in each port the shore will grow.
:::

The clerk folded the letter and stamped it. Then she took Arthur's coin and stamped that too, on both sides, so that nobody could say it was not registered.

In the morning Alice went ashore with a coin of her own in her pocket, on her way home to a kitchen with a table, a bag of rice and a round plate. What of all this can one try there with one's own hands?

## The mathematical secret

> **Bernstein polynomials.** For a function $f$ on $[0,1]$ and $n\ge1$ let
>
> $$B_nf(x)=\sum_{k=0}^n f\!\left(\frac kn\right)\binom nk x^k(1-x)^{n-k} .$$
>
> If $S_n$ is the number of heads in $n$ independent throws with the chance $x$ of heads, then $B_nf(x)=\mathbb E\bigl[f(S_n/n)\bigr]$.
>
> **Theorem.** If $f$ is continuous on $[0,1]$, then
>
> $$\max_{0\le x\le1}|B_nf(x)-f(x)|\longrightarrow0 .$$
>
> **Bound.** If $|f|\le M$ and $|f(s)-f(t)|\le\varepsilon$ whenever $|s-t|<\delta$, then for all $x$
>
> $$|B_nf(x)-f(x)|\le\varepsilon+\frac{M}{2n\delta^2} .$$

How to read the signs: $\binom nk$, "n choose k", is the number of ways to have $k$ heads in $n$ throws. $B_nf$ is the curve that the coin makes of $f$ with $n$ throws. The Greek letters are $\delta$, delta, for what counts as near (our $d$), and $\varepsilon$, epsilon, for the error of the near throws (for our shore $2.4\,d$).

Where does $\frac M{2n\delta^2}$ come from? The share of heads has the variance $\frac{x(1-x)}n\le\frac1{4n}$. By Chebyshev it is far away with a chance of at most $\frac1{4n\delta^2}$, and then two heights between $-M$ and $M$ differ by at most $2M$. On the map all heights lie between $0$ and $1$. Two of them differ by at most $1$, so there we wrote $1$ where the general bound has $2M$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A coin for each place | A ruler in the rain | Turn a place into a chance |
| Look up at the share | The right map, nearly the right place | Read $f(x)$ with the help of throws |
| Take the mean | Five dots and a cross | Throws become a polynomial |
| Near and far | Blue bars and orange bars | One proof for all places at once |
| No jump | The quay at the height 0.5 | Know which lines can be written this way |

## Think about it

1. Let the shore be the straight line $f(x)=x$. What does the coin make of it? (What is the mean of the share of heads?)
2. A shore has all heights between $0.4$ and $0.6$. Can a curve of the coin reach the height $0.7$ somewhere?
3. For $f(x)=x^2$ the curve is $x^2+\frac{x(1-x)}n$. How far is it from $f$ at most, for $n=10$? How many throws make this ten times smaller?

::: {.answers}
**Answers.** 1. Exactly the same line, for each $n$, since the mean of the share of heads is $x$. 2. No. The curve is a mean of heights, and a mean lies between the smallest and the largest of them. 3. The product $x(1-x)$ is at most $\frac14$, so the gap is at most $\frac1{40}$, at $x=\frac12$. A hundred throws make it ten times smaller. For this smooth line that is a better price than at the cape.
:::

## History notes

**Weierstrass and the coin.** Karl Weierstrass published in 1885 the theorem that every continuous line over a closed stretch can be approached by polynomials as closely as one likes. In 1912 Sergei Bernstein gave a proof with the methods of probability that fills only two pages. It also shows the polynomials themselves. Each one can be written down at once, with nothing but some heights of the line.

*Source: Encyclopedia of Mathematics, "Weierstrass theorem" and "Bernstein polynomials"; T. Cui and F. Pillichshammer, "Bernstein approximation and beyond: proofs by means of elementary probability theory", arXiv 2307.11533.*

**The same curves in letters and cars.** For a long time Bernstein's polynomials were thought too slow to be useful. About 1960 two engineers of French car makers used them to draw. Paul de Casteljau worked at Citroën from 1959 on, and Pierre Bézier published his curves in 1962 for Renault. They did not take many throws but few posts, three or four for each piece, and joined many pieces together. That the curve does not pass through the middle posts is no fault there. One pulls at a post, and the curve follows gently. The letters on this page are probably drawn with such pieces.

*Source: M. Kamermans, "A Primer on Bézier Curves", pomax.github.io/bezierinfo.*
