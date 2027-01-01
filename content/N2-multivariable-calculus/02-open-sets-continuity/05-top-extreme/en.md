---
title: The Highest Sheep
form: 2
quote: "I have been the highest sheep three times. Each time it lasted until I looked uphill."
by: "A sheep with no bell"
---

By noon the golden bell had hung round five different necks, and the sixth sheep was already clearing her throat. The bell was a prize from the village, and the rule on the card had two sentences. "Find the highest place in the meadow. The bell goes to the sheep that stands on it." The shepherd had promised to hand it over before soup.

The meadow is round, with its middle post at $(0,0)$ and its fence at a distance of $100$ steps, and it is not level. It rises towards the north-east, where the goat has her post on the fence at $(60,\ 80)$. At the place $x$ steps to the east and $y$ steps to the north the ground has the height

$$h(x,y)=\frac{0.6x+0.8y}{10}$$

So the middle post stands at the height $0$, and places lower than it have a minus sign. The shepherd went up towards the goat, from sheep to sheep.

| Sheep | Her place | Height |
|---:|---|---:|
| 1 | $(30,\ 40)$ | 5 |
| 2 | $(40,\ 53.3)$ | 6.67 |
| 3 | $(45,\ 60)$ | 7.5 |
| 4 | $(48,\ 64)$ | 8 |
| 9 | $(54,\ 72)$ | 9 |
| 17 | $(56.7,\ 75.6)$ | 9.44 |

Each time he had just tied the bell, somebody bleated from farther up. Sheep $k$ stands at the height $10-\frac{10}{k+1}$. Sheep $17$ is the last one, and she stands higher than all the others. But the rule asks for the highest place, and above her there is still grass. The herd could be larger, and each new sheep would stand a little higher than the one before, but none would reach $10$. For by the old custom the meadow was counted without its fence.

![Figure 1. A cut through the upper part of the meadow, up to the post of the goat. Without the fence each sheep has room for another one above her.](figs/01-en.svg)

## The fence decides

Is there no highest place at all? In this meadow there is none. By tale 2.1 each place in it has a circle that lies inside the meadow, so from each place one can still take a small step uphill.

The shepherd thought of his feet. "From today the fence belongs to the meadow," he said. Then the search was over in a moment. Nobody in the meadow can be higher than one tenth of her distance to the middle post. This is so because $0.6x+0.8y$ is the dot product of $(x,y)$ with the arrow $(0.6,\ 0.8)$, which has the length $1$, and by Chapter 1 such a product is never larger than the length of $(x,y)$. The distance is at most $100$, so the height is at most $10$. And at $(60,\ 80)$ it is $\frac{36+64}{10}=10$.

On this post sat the goat. She had been there since breakfast.

If $f$ is a function on a set $K$ and $q$ is a point in $K$ with $f(x)\le f(q)$ for all $x$ in $K$, then $f(q)$ is the **largest value** of $f$ on $K$. For the smallest value the sign is turned round. The largest value must be reached at some point. A number that the heights only come near to, as the sheep came near to $10$, is no largest value.

![Figure 2. The round meadow from above with its contour lines. With the fence, the highest place is the post of the goat, and the lowest is the place across from it.](figs/02-en.svg)

::: {.verse}
**The Golden Bell**

| The first sheep wore it on the hill,
|     The second wore it, too.
| The third one stood up higher still
|     And had a better view.
|
| The fourth was tall, the fifth was tall,
|     The ninth was on her toes.
| The goat sat up above them all
|     And softly scratched her nose.
:::

## Three meadows without a winner

Oliver wanted to know whether one fence is always enough. Alice said, "Let us try to spoil the contest." It took them an hour, and they found three ways.

| The meadow | What is wrong | The heights | The highest place |
|---|---|---|---|
| The slope without its fence | It is not closed | They come near to 10 | None |
| A strip that begins at $x=0$ and runs to the east without end, with the height $\frac{x}{1+x}$ | It is not bounded | 1/2, 2/3, 3/4, 4/5, ... | None, for they stay below 1 |
| A round hill with its fence, with the height 10 minus one tenth of the distance, and a hole of depth 10 just at the top | The height jumps | They come near to 10 | None, for the top is missing |
| The slope with its fence | Nothing | From -10 to 10 | The goat's post |

![Figure 3. Three ways to lose the highest place: a missing fence, a strip without end, and a hole just at the top.](figs/03-en.svg)

In the first meadow a sequence of sheep leaves through the missing fence, and in the second it leaves towards the east. A set in which this cannot happen was called **compact** in tale 2.3: each sequence in it has a subsequence with a limit in the set. In $\mathbb R^n$ the compact sets are exactly those that are closed and bounded. The third meadow is compact, but its height is not **continuous**. Near the top the heights are close to $10$, and at the top the height is $0$.

If nothing of all this is wrong, there is always a highest place. A continuous function on a compact set that is not empty has a largest value and a smallest value. This is the **extreme value theorem**, and many books name it after Weierstrass.

## Why there must be a highest place

The reason is the crowd of tale 2.3. Let $K$ be a compact meadow with a continuous height $f$.

First, could the heights grow beyond every number? Then there would be a place in $K$ higher than $1$, one higher than $2$, one higher than $3$, and so on. Put a sheep on each. By tale 2.3 some endless part of this herd crowds towards a place $q$ in $K$. Since the ground is continuous, the heights of these sheep go to the height of $q$, which is one fixed number. But they also grow beyond every number. Both cannot be true, so there is a ceiling.

There are many ceilings. If $12$ is one, then so is $13$. Let $M$ be the lowest of them, which is also called the **supremum**. There is such a lowest ceiling because the line of numbers has no gap between the heights and their ceilings. This is the completeness of N1. Nobody stands higher than $M$. Is there anybody at $M$?

The number $M-\frac1k$ is lower than $M$, so it is no ceiling. Hence for each $k$ there is a place $x_k$ in $K$ with

$$M-\frac1k<f(x_k)\le M$$

Again put a sheep on each, and again some of them crowd towards a place $q$ in $K$. Their heights go to $M$, because they are squeezed between $M-\frac1k$ and $M$. Their heights also go to $f(q)$, because the ground is continuous. So $f(q)=M$, and $q$ is a highest place. For the lowest place, use the same words with the ground turned upside down.

![Figure 4. Each sheep stands in a thinner strip below the ceiling M. Some of them crowd towards a place q of the meadow, and the height of q is M.](figs/04-en.svg)

We needed a compact $K$ to get the place $q$ in $K$, and a continuous $f$ to know its height. The proof does not tell where $q$ is. There may also be several highest places, and on a level meadow each place is one. Chapter 7 shows how to find them.

The theorem is useful all the same. In Chapter 1 the size $\lVert T\rVert$ of a linear map was its greatest stretch for arrows of length $1$. The tips of these arrows form a circle, which is closed and bounded, and the stretched length is continuous. So some arrow has the greatest stretch. For the cloth with $T(x,y)=(x+y,\ y)$ this stretch is about $1.618$.

![Figure 5. The arrows of length 1 and what the cloth makes of them. By the theorem one of them has the greatest stretch.](figs/05-en.svg)

## One table for all places

After soup the shepherd came back to his table. In tale 2.4 he had named a bound for the difference of the heights under it, and the answer was a circle round one post. But he likes to eat in different places, and he owns one table. Is there one circle that is small enough everywhere?

If each demand can be answered with one radius that is good for all places at once, the function is called **uniformly continuous**. For a continuous function the radius may be a different one at each place.

Take the ground with the height $\frac{xy}{100}$. In the round meadow with its fence, a move of $s$ steps from $(x,y)$ to $(x',y')$ changes each of the two numbers by at most $s$, and neither is larger than $100$. The product changes in two stages, first $y$ and then $x$:

$$x'y'-xy\;=\;(x'-x)\,y'+x\,(y'-y)$$

Each of the two parts is at most $100s$ in size. So the height changes by at most $\frac{100s+100s}{100}=2s$. If the shepherd demands a change of less than one step, the radius $\frac12$ will do from fence to fence. Now let the same ground go on without end, and go far to the east:

| The table at | Move to the north | Height before | Height after |
|---|---:|---:|---:|
| $(100,\ 0)$ | 1 | 0 | 1 |
| $(1000,\ 0)$ | 1/10 | 0 | 1 |
| $(10\,000,\ 0)$ | 1/100 | 0 | 1 |

Each place still has its own circle, but the circles shrink towards $0$, and no table is good for all. This cannot happen in a compact meadow. There a continuous function is always uniformly continuous, and this is the theorem of **Heine and Cantor**.

Suppose it were false for some demand $\varepsilon$. Then no radius is good, and the radius $\frac1k$ is not good either. So for each $k$ there are two sheep less than $\frac1k$ apart whose heights differ by $\varepsilon$ or more. Call one sheep of each pair the first and the other the second. By tale 2.3 endlessly many of the first sheep crowd towards a place $a$ in the meadow. The second sheep of these pairs come to $a$ too, since each is less than $\frac1k$ away from her partner. At $a$ the ground is continuous, so the heights of both go to $f(a)$, and their difference goes to $0$. But it is always $\varepsilon$ or more, and this is a contradiction.

![Figure 6. On the left one circle size is good for the whole meadow. On the right the meadow has no end, and for the same demand the circles shrink to about 1, 1/10 and 1/100 of a step. The circles are drawn too large for the meadows.](figs/06-en.svg)

![Figure 7. The sheep of each pair stand closer together than those of the pair before, and the pairs crowd towards a. Their two heights must then have the same limit. Blue dots are the first sheep, black dots the second.](figs/07-en.svg)

A linear map $T$ needs no fence for this, because a move of $s$ steps changes $T(x)$ by at most $\lVert T\rVert s$ everywhere. In Chapter 10 the theorem will measure the earth in a hill: one cuts the ground into small squares, and one size of square is good for the whole.

## The road so far

![Figure 8. From the prize to the two theorems.](figs/08-en.svg)

With the fence, the goat sat on the highest place, but the card said "sheep", and so the bell went to nobody. When the shepherd looked for it, it was gone, and the goat was chewing something that rang.

Two sheep had missed the whole contest. One lay far in the west of the meadow and one far in the east, and for three days each had been calling for the other. Between them grew the thistles. Can they meet?

## The mathematical secret

> **Extreme value theorem:** if $K\subseteq\mathbb R^n$ is compact and not empty and $f:K\to\mathbb R$ is continuous, then there are points $p$ and $q$ in $K$ with $f(p)\le f(x)\le f(q)$ for all $x$ in $K$.
>
> **Uniformly continuous:** for each $\varepsilon>0$ there is a $\delta>0$, the same for all points, such that $\lvert f(x)-f(y)\rvert<\varepsilon$ for all $x$ and $y$ in the set with $\lVert x-y\rVert<\delta$.
>
> **Heine and Cantor:** a continuous function on a compact set is uniformly continuous.

How to read the signs: $f:K\to\mathbb R$ means that $f$ gives one real number for each point of $K$. The letters $p$ and $q$ are points, and $f(p)$ and $f(q)$ are the smallest and the largest value. In the second box $\delta$ may depend on $\varepsilon$, but not on $x$ and $y$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Largest value | The goat on her post | It must be reached at some place |
| Closed, bounded, continuous | The three spoiled meadows | Check all three before you look for the highest place |
| The proof by a crowd | Sheep in thinner and thinner strips below the ceiling | Know that a highest place exists, not where |
| Greatest stretch | One arrow on the circle | The size of a linear map is reached by an arrow |
| Uniformly continuous | One table for the whole meadow | Cut a ground into equal small squares |

## Think about it

1. Has $x^2+y^2$ a largest value on the square with $0\le x\le1$ and $0\le y\le1$? And on the same square without its four sides?
2. Let $A$ be a closed set that is not empty, and let the goat sit outside it. Why is there a place of $A$ that is nearest to her, even if $A$ has no end?
3. The height $\dfrac1{x^2+y^2}$ on the disc of radius $1$ without its middle is continuous. Is it uniformly continuous?

::: {.answers}
**Answers.** 1. With its sides the square is compact, and the largest value is $2$, at the corner $(1,1)$. Without its sides there is none: the values come as near to $2$ as you like and never reach it. 2. Take any place $b$ of $A$. Only places in the closed disc round the goat that has $b$ on its edge can be nearer. This part of $A$ is closed and bounded, so the distance, which is continuous, has a smallest value on it. 3. No. On a straight way to the middle, at the distances $\frac1k$ and $\frac1{k+1}$, the heights are $k^2$ and $(k+1)^2$. They differ by $2k+1$, although the places come as near to each other as you like.
:::

## History notes

**Where a state is highest.** The highest place of the American state of Connecticut is not a summit. The Geological Survey of the United States names it as Mount Frissel, on the south slope at the state line, 2,380 feet or about 725 m high. The mountain goes on rising, but its top lies in the next state. In Delaware, too, the highest place lies on the state line, on a road, at 448 feet or about 137 m. Who leaves out the line of the border, as the village left out the fence, finds no highest place on such a slope.

*Source: United States Geological Survey, "Elevations and Distances in the United States".*

**One radius for all.** Eduard Heine used the words "uniformly continuous" in a paper on the elements of the theory of functions in 1872, and proved there that a continuous function on a closed and bounded interval has this property. Peter Gustav Lejeune Dirichlet had already proved it in his lectures on integrals, but these lectures were printed only in 1904, long after his death. The theorem carries the names of Heine and Cantor.

*Source: E. Heine, "Die Elemente der Functionenlehre", Journal für die reine und angewandte Mathematik 74 (1872), p. 184; G. Lejeune Dirichlet, "Vorlesungen über die Lehre von den einfachen und mehrfachen bestimmten Integralen", edited by G. Arendt, Braunschweig 1904.*
