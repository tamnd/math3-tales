---
title: Houses with a Light
form: 2
quote: "People ask how long the road is. Nobody asks how long it is between two cups of tea."
by: "The tenant of the house at stone 113"
---

Alice wanted to know how far it is from one prime number to the next. Professor Abel never answers a question if there is a road that can do it for him, so he put on his hat.

Behind the last of the Bell Hills there is a road that is perfectly straight and has never been anywhere else. At each step stands a stone, and on each stone stands its number, beginning with $1$. At some of the stones there is a house, and in front of each house there is a lamp. The lamps belonged to Tullakarr, a small woman of about seventy who carried a ladder on her shoulder and spoke more politely to lamps than to people, because lamps do not interrupt.

"Who decides where a house may be built?" asked Oliver.

"Those who live here already," said Tullakarr, and she went up her ladder.

The rule was old. Whoever lives at stone 2 also owns each second stone after it, for cabbages: 4, 6, 8 and so on. Whoever lives at stone 3 owns 6, 9, 12 and so on. A new house may stand only on a stone that nobody owns. So there is one at 5 and one at 7, but none at 9, which has been full of cabbages since the house at 3 was built. Stone 1 has always been empty. Its owner would have owned the whole road, and nobody wanted that neighbour.

![Figure 1. The first thirty stones. A house stands where no earlier house has a claim. The lines below a stone show whether 2, 3 or 5 owns it.](figs/01-en.svg)

From stone 2 on, a stone is free exactly when no smaller number except $1$ divides its number. So the houses stand at the **prime numbers**, and the cabbages grow at the composite ones.

## An order for oil

Each lamp burns one can of oil in a year. Tullakarr had to write to the oil merchant, and she did not know what to write. That the road has no last house has been known for more than two thousand years, so she could not order for all of them. The sensible question is another one: how many houses are there up to a given stone? This count has a name, $\pi(x)$, "the number of primes up to $x$". The letter is the one from the circle, but there is no circle in it.

Up to stone 10 there are the houses 2, 3, 5 and 7, so $\pi(10)=4$. Up to stone 100 there are 25. Oliver took the pencil. If 100 stones have 25 houses, then 1,000 stones have 250. He wrote the order, and Alice counted.

| Up to stone $x$ | Houses $\pi(x)$ | One house for how many stones |
|---:|---:|---:|
| 10 | 4 | 2.5 |
| 100 | 25 | 4.0 |
| 1,000 | 168 | 6.0 |
| 10,000 | 1,229 | 8.1 |
| 1,000,000 | 78,498 | 12.7 |

Oliver had ordered 82 cans too many. He had thought that the road looks the same everywhere, but the old rule does not allow it. Each new house lays claim to its own multiples, and the claims never expire. At stone 20 only a few neighbours can be in your way. At stone 20,000 there are a great many, and it takes more luck to find a stone that all of them have missed.

If you walk along the road and go up one step at each house, you walk on a staircase. This is the graph of $\pi(x)$.

![Figure 2. The staircase of the houses. It goes up by one at each prime. Far to the right the steps are longer, although not each step is longer than the one before.](figs/02-en.svg)

## The end of the road

The staircase shows the trouble as well. Some steps are long and the next one is short. Oliver found this out in his own way that evening, when he went ahead while Tullakarr was still lighting the lamps behind him.

At stone 113 somebody gave him tea. After that came ten stones in the dark, one after the other, without a house. A person who has just been told that houses become rare knows what to think of ten dark stones. At stone 124 Oliver took a board, wrote THE END OF THE ROAD on it, and began to nail it to a post.

![Figure 3. From stone 100 to stone 132. Four houses stand close together, then come thirteen stones without a house.](figs/03-en.svg)

::: {.verse}
**The End**

| He passed a lamp, he passed a stone,
|     And then ten stones of night.
| "The road is finished," Oliver said,
|     "There's no more lamp to light."
|
| He took a hammer and a nail,
|     He hammered loud and clear.
| A window opened three stones on:
|     "Must you do that so near?"
|
| "This is the end," said Oliver.
|     "I counted ten, all black."
| "Then count thirteen," the window said,
|     "And put the hammer back."
:::

How long can such a dark part be? As long as you like. Take $6!=1\cdot2\cdot3\cdot4\cdot5\cdot6=720$. Every number from 2 to 6 divides 720. So 2 divides 722, 3 divides 723, 4 divides 724, 5 divides 725 and 6 divides 726, and there are five stones in a row without a house. With $100!$, the product of all numbers from 1 to 100, the same reason gives 99 of them. But the houses also stand close together again and again, like 101 and 103, or 107 and 109. Whether such pairs ever run out is an open question. In 2026 nobody knows the answer.

So a single gap tells you almost nothing. If there is order on this road, it must be in the average.

## Each zero costs 2.3 stones

Alice looked at the last column of her table again. She added the line for stone 100,000, where one house comes for 10.4 stones, and then she did not write the numbers one below the other. She drew them.

![Figure 4. The average distance between two houses, for 10, 100, 1,000 and so on. From 100 on, each new zero makes it larger by 2.0 to 2.3, and the points run beside the dashed grey line, most of them a little below it.](figs/04-en.svg)

The first step is a little shorter. After that, each time the stone number gets one more zero, the average distance grows by about the same amount, by $2.0$ to $2.3$. Logarithms behave like this: multiply the number by 10, and the logarithm grows by a fixed amount. The size of this amount depends on the base. With the base $e\approx2.718$ it is $2.303$, which fits our table. This is the **natural logarithm**: $\log x$ is the exponent that you must give to $e$ to get $x$.

The table counts from the start of the road, where the houses are crowded. What about the houses near a far stone? Between 900,000 and 1,000,000 there are 7,224 houses, one for 13.8 stones. That is a little more than the 12.7 in the table, and $\log1{,}000{,}000$ is also about 13.8. So here is a guess: near stone $x$ there is, on average, one house for $\log x$ stones. Most stones up to $x$ have nearly the same logarithm as $x$, so for the whole count this means roughly

$$\pi(x)\approx\frac{x}{\log x}.$$

For 100 stones the formula gives 22 houses, and there are 25. For 1,000 it gives 145, and there are 168. For a million it gives 72,382, which is 8 percent too few. That is good for a guess, but a table that fits is not a reason. This chapter will find reasons, and at its end we shall see what the sign $\approx$ is allowed to mean here.

It says nothing about one single stone. It does not even promise that each hundred stones have fewer houses than the hundred before. In the first ten hundreds there are 25, 21, 16, 16, 17, 14, 16, 14, 15 and 14 houses. The fifth hundred has more than the fourth, and nobody has done anything wrong.

![Figure 5. The houses in each of the first ten hundreds. The numbers go down, but not at each step. The dashed marks show what the logarithm expects. In the first hundred it expects 30, which is five too many.](figs/05-en.svg)

## A weight at each house

There is a way to make the staircase straight. Near stone $p$ there is about one house for $\log p$ stones. So hang a weight of $\log p$ at the house $p$. A house with few neighbours then has a large weight, just large enough for the empty stones around it, and on average each stone of the road counts for 1. The sum of the weights up to stone $x$ is called $\theta(x)$ (say "theta"):

$$\theta(10)=\log2+\log3+\log5+\log7=\log210\approx5.35.$$

Why is this $\log210$? When powers of $e$ are multiplied, their exponents are added. So $\log2+\log3=\log6$, in numbers $0.69+1.10=1.79$, and a sum of logarithms is always the logarithm of the product. This means that $\theta(x)$ measures the size of the product of all the houses. We shall need this, because the size of a product can be estimated without a list of its factors.

A second sum hangs a weight at some cabbage stones too. If a stone is a power of a prime, such as $4$, $8$ or $9$, it gets the weight of that prime. This sum is $\psi(x)$ (say "psi"). Up to stone 10 the 2 counts at 2, 4 and 8, the 3 counts at 3 and 9, and 5 and 7 count once:

$$\psi(10)=\log(2^3\cdot3^2\cdot5\cdot7)=\log2520\approx7.83.$$

And 2520 is the smallest number that all of 1, 2, 3 up to 10 divide. It needs three twos because of the 8, and two threes because of the 9. So $\psi(x)$ is the logarithm of the least common multiple of all the stones up to $x$.

![Figure 6. The two sums of weights up to stone 100. Both stairs stay near the grey line, on which each stone counts for exactly 1.](figs/06-en.svg)

| Up to stone $x$ | $\pi(x)$ | $\theta(x)$ | $\psi(x)$ |
|---:|---:|---:|---:|
| 10 | 4 | 5.3 | 7.8 |
| 100 | 25 | 83.7 | 94.0 |
| 1,000 | 168 | 956.2 | 996.7 |

The two sums differ little, because the powers are rare. Up to stone 100 there are only ten of them: 4, 8, 9, 16, 25, 27, 32, 49, 64 and 81. With the weights, the odd curve of the houses has become nearly a straight line, and a straight line is something that one can hope to prove.

## The road so far

![Figure 7. What we have learnt on the first evening.](figs/07-en.svg)

Oliver took down his sign and wrote something else on the back of it:

::: {.verse}
**On the Back of the Sign**

| Each house lays claim, in even strides,
| To every stone that it divides,
| And further out, as claims have grown,
| It's hard to find a stone your own.
|
| Two lamps may shine as near as twins,
| And then a long dark part begins.
| But take the mean, and you will see:
| Each further nought adds two point three.
|
| Let every lamp have log for weight,
| And then the stairs are nearly straight.
| But if you nail a sign: "The End",
| Do hammer softly, my dear friend.
:::

Alice's table ends at a million, and the road does not. Further out they could only guess. What they needed was a number whose size they knew, and which had the houses in it. At stone 100 there is a gate, and over the gate somebody has carved the product of all the stones up to there. It has 158 digits. How often is a prime in a number that nobody has ever worked out?

## The mathematical secret

> **Counting function:** $\pi(x)$ is the number of primes $p\le x$.
>
> **Two sums with weights:** $\theta(x)=\displaystyle\sum_{p\le x}\log p$ is the logarithm of the product of all primes up to $x$.
>
> $\psi(x)=\displaystyle\sum_{p^k\le x}\log p$ is the logarithm of the least common multiple of $1,2,\dots,\lfloor x\rfloor$.
>
> **Gaps:** for each $n\ge2$ the $n-1$ numbers $n!+2,\dots,n!+n$ are all composite.
>
> **What the table suggests:** $\pi(x)\approx x/\log x$, $\ \theta(x)\approx x$, $\ \psi(x)\approx x$.

How to read the signs: the letter $p$ under the sum always means a prime, and $p\le x$ says "all primes up to $x$". Under the second sum stand all prime powers up to $x$, and $k$ is $1,2,3$ and so on. The brackets $\lfloor x\rfloor$ cut off what is behind the decimal point, and $n!$ is the product of the numbers from 1 to $n$.

Why does $n!+d$ have the divisor $d$ when $d$ is one of $2,\dots,n$? Both parts of the sum can be divided by $d$. And $n!+d$ is larger than $d$, so it is composite. The last line of the box is no theorem yet. It says what we have seen, and the sign $\approx$ still waits for its exact meaning.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\pi(x)$ | A staircase with a step at each house | Count the primes up to a stone |
| Primes become rare | Old claims never expire | See why the steps become longer |
| Long gaps | The sign "The end", three stones before a lamp | Do not trust ten empty stones |
| $\log x$ | Each zero costs 2.3 stones | Know the average distance |
| $\theta(x)$, $\psi(x)$ | Weights that make the stairs straight | Turn counting into the size of a product |

## Think about it

1. Why does nobody need to ask the owner of stone 6 before a house is built at some stone further out?
2. How would you find 1,000 stones in a row without a house? Must there be a house just before them?
3. In Figure 6, by how much does the stair of $\psi$ go up at stone 64, and by how much at stone 65?

::: {.answers}
**Answers.** 1. Nobody lives at 6. All the multiples of 6 already belong to the houses 2 and 3, so a claim of 6 would add nothing. This is why only primes matter. 2. Take $1001!+2$ up to $1001!+1001$. The reason says nothing about the stone $1001!+1$ before them, which may be prime or not. 3. At 64 it goes up by $\log2\approx0.69$, because $64=2^6$. At 65 it does not go up at all, because $65=5\cdot13$ is no power of a prime.
:::

## History notes

**A quarter of an hour to spare.** In 1791 Carl Friedrich Gauss was fourteen and got a book of logarithms as a present. In a letter of 24 December 1849 he remembered what he had done soon after that. He had counted the primes in several chiliads, which are blocks of a thousand numbers, and had seen that their frequency is "on the average inversely proportional to the logarithm". Later, because he had no patience for a long count, he often spent "an idle quarter of an hour" on one more chiliad. His tables have some small mistakes. Like Alice, he saw the law long before anybody could prove it.

*Source: Y. Tschinkel, "About the cover: On the distribution of primes, Gauss' tables", Bulletin of the American Mathematical Society 43, 2006, with the letter to J. F. Encke.*

**Nine and two.** How badly behaved is the road on a short piece of it? There are 9 primes in the hundred numbers just before 10,000,000. There are 2 in the hundred just after. The logarithm expects about 6 in both. The two hundreds lie side by side, and no rule that looks only at the size of a number can tell them apart. The order that the table shows belongs to long stretches of the road.

*Source: J. J. O'Connor and E. F. Robertson, "Prime numbers", MacTutor.*
