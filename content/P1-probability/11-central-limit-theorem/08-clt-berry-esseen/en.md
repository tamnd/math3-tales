---
title: How Good Is the Hill?
form: 2
quote: "I sell signs. NO DOGS goes well, and NO CATS goes well. A sign that says IT DEPENDS I have never sold."
by: "The sign seller"
---

The word "about" stood nine times on the slate, and the market master put a ring around each of them. If somebody sells about a kilogram of cherries, he is asked to leave the market. On the eve of the Great Fair the master wanted to sweep up in his own house too, and beside each "about" he wanted a number. Then a man with a cart full of wooden signs came along. He had heard of the trouble, and he had the right thing in stock: a sign with the words 30 IS ENOUGH. If a sum has thirty terms, one may take the hill, everybody knows that. It cost one cheese. But in this market each sign must be true. Is thirty enough?

![Figure 1. The market master, the slate with the word "about", and the seller with his sign.](figs/01-en.svg)

## A number beside the word

In 11.2 we found out what "about" can mean. The stair of the sum and the smooth stair of the hill are drawn on top of each other, and one looks for the largest gap between them. If one knows this gap, then one has an answer to each question of the form "how probable is it that the sum is at most so large?": the hill is wrong by the gap at most. So one calculates gaps. Besides the coin, the die and the market wheel we take the well in the middle of the market. Its winch sticks, and how long one waits for the bucket follows the exponential law of Chapter 6, with a mean of one minute: most waits are short, and now and then there is a long one. The number in question is then the time that $n$ people need one after another.

| Terms n | Coin | Die | Market wheel | Waiting at the well |
|---:|---:|---:|---:|---:|
| 4 | 0.188 | 0.059 | 0.136 | 0.067 |
| 25 | 0.079 | 0.023 | 0.043 | 0.027 |
| 100 | 0.040 | 0.012 | 0.021 | 0.013 |
| 400 | 0.020 | 0.006 | 0.011 | 0.007 |

(The laws were added up elsewhere, step by step.) Oliver read the table downwards and not across. "From 100 to 400 the terms are four times as many, and each gap is one half," he said. So it is, apart from the rounding. Each gap falls like 1 divided by $\sqrt n$. If one multiplies the gap of the coin by $\sqrt n$, one gets 0.375, 0.396, 0.398 and 0.399, and this row hardly moves any more. This is the root of the first tale. For one more correct digit one needs a hundred times as many terms.

![Figure 2. The largest gap against the number of terms. Each of the curves falls to one half when n becomes four times as large.](figs/02-en.svg)

That the coin should be the worst of the four is surprising, for it is the fairest of them. Its trouble is the jump. With 100 coins the stair jumps in the middle, at 50 heads, by 0.080 at once. A smooth line that passes such a step must be wrong by at least half of its height, either before the jump or after it. That is 0.040, and no better curve could help. With the half step of 11.7 one goes around this. The waiting times have no jumps. Their gap comes mostly from the lopsided part, which we weighed in 11.5.

![Figure 3. The middle of the stair for 100 coins. The curve of the hill goes through the step at half its height.](figs/03-en.svg)

## A promise for each law

A table is a good thing, but it ends at four laws. The market master wanted a promise that he may write on the slate for each law and for each $n$. There is one. Andrew Berry found it in 1941 and Carl-Gustav Esseen in 1942.

One needs a single number for the shape of the law. Take the distance from the mean without its sign, raise it to the third power, take the mean, and divide by the third power of the spread. For the market wheel the distances are 1, 1, 1, 0 and 3. The mean of their cubes is $30/5=6$, the cube of the spread is $1.549^3=3.72$, and $6/3.72=1.61$. We call this the **shape number**. It is never smaller than 1. For the coin it is exactly 1, because both sides lie at the same distance. The further a few values lie outside, the larger it becomes. That is why one takes the third power. The second power gives the spread, and the spread is already in the hill. In the third power the far values count most: for the wheel the single distance 3 counts 27, and the three distances 1 count only 3 together.

The **Berry-Esseen theorem** says that the largest gap is at most

$$0.4748\cdot\frac{\text{shape number}}{\sqrt n}.$$

It holds for all $n$, and not only for large ones, whenever the terms are independent, have the same law and the shape number is finite. The proof is in Volume P3, and until then we take it on trust. For 100 terms it promises this:

| Law | Shape number | Promise for n = 100 | True gap |
|---|---:|---:|---:|
| Coin | 1 | 0.047 | 0.040 |
| Die | 1.28 | 0.061 | 0.012 |
| Market wheel | 1.61 | 0.077 | 0.021 |
| Waiting at the well | 2.41 | 0.115 | 0.013 |

For the coin the true gap nearly reaches the promise. Above we found that its gap is about $0.399/\sqrt n$. So with any number below 0.399 in place of 0.4748 the promise would be broken by the coin. For the well it is almost nine times too large. A promise that is to hold for each law in the world has to be careful, like an umbrella that must also fit a horse.

![Figure 4. The promise and the true gap, for 100 terms. The true gap never sticks out.](figs/04-en.svg)

::: {.verse}
**Umbrella for All**

| The tailor sews one umbrella for all,
|     For the mouse and the man and the mare.
| It is wide enough, and it keeps them dry,
|     And the mouse has some room to spare.
|
| "It is far too large!" says the mouse in the rain.
|     "I could live in the half of a half."
| "It is made," says the tailor, "for guests I don't know.
|     Tomorrow may bring a giraffe."
:::

## The bell at the well

Now to the sign. For the thirty people at the well the gap is only 0.024, and the seller had his hand open for the cheese. But the market master wanted to hang up a bell there. It was to ring if a group of thirty took so long that something had to be wrong with the winch. A false alarm in one group out of a hundred would be allowed.

The mean time is 30 minutes and the spread is $\sqrt{30}=5.48$ minutes. To the right of 2.326 the hill has the area 0.01. So the bell belongs at $30+2.326\cdot5.48=42.7$ minutes. The bell was already hanging when Alice added up the exact law:

| Where | Hill | Exact, for thirty waiting times |
|---|---:|---:|
| more than 1 spread above the mean | 0.159 | 0.157 |
| more than 2.326 spreads above | 0.0100 | 0.0170 |
| more than 2.326 spreads below | 0.0100 | 0.0034 |

In the first row the hill is good. In the second row it is wrong by only 0.007, and that is much less than the largest gap. But only 0.010 was allowed, and now 0.007 has come on top! The bell would ring for nothing in one group of 59 and not in one of 100. A second bell at 17.3 minutes, for groups that are suspiciously fast, would ring in one of about 290.

![Figure 5. The law of thirty waiting times and the hill. In the small windows below, the two tails are enlarged. On the right the hill is too low, and on the left it is too high.](figs/05-en.svg)

Do more terms help? For a group of 300 people the same bell hangs at $300+2.326\cdot\sqrt{300}=340.3$ minutes, and it gives a false alarm with the chance 0.0123, in one group of 81. For 3000 people it is one group of 93. It gets better, but slowly.

The promise is not broken by this. For thirty people at the well it says that the gap is at most 0.21. That is not much help even in the middle, where a chance of 0.5 could then be 0.29 or 0.71, and about one case in a hundred it says nothing. A gap that is small in the middle can be very large beside a rare event. Whoever wants to know how probable a flood is, or an empty shelf, or a false alarm, should calculate the exact law.

## What to ask the hill

The market master wiped the slate and wrote down what he would ask from now on, before he believed any hill.

| Question | If the answer is bad |
|---|---|
| Are the terms independent? | The spread itself is wrong, stop here |
| Is there a cow among them? | Take the hill for the rest, and the cow by itself |
| Do I count whole things? | Cut half a step earlier |
| How lopsided is one term? | Take the shape number and the promise |
| Do I ask about the middle or about the tail? | In the tail use the exact law |

Thirty does not occur in this list. For the coin and the middle of the law, thirty is a decent number: the largest gap is 0.072. For a lopsided law and a rare event even three hundred may be too few, as the bell has shown.

Alice went to the seller and helped him to make the sign true. They began behind the word ENOUGH. By the evening the sign read: 30 IS ENOUGH, FOR A COIN, IF A GAP OF 0.09 DOES NOT DISTURB YOU, AND NOT AT THE EDGE. (The 0.09 is the promise for thirty throws of a coin, rounded.) The sign was now longer than the cart, and there was nobody who wanted to have it. Then the baker bought it. It made an excellent shelf.

![Figure 6. The sign is true now.](figs/06-en.svg)

## The road so far

![Figure 7. From the word "about" to a list of questions.](figs/07-en.svg)

::: {.verse}
**What the Slate Says Tonight**

| A sum has a hill if its pieces are free,
|     And no single piece is too great.
| Four times the pieces, and half is the gap:
|     That stands with the rest on the slate.
|
| But out where the hill comes down to the plain
|     And one in a hundred is all,
| There add it up slowly, there count it again,
|     For there even mice can be tall.
:::

In the evening the lamps were lit over the stalls. The cart stood packed, the scale had been swept, and the slate had no "about" left without a number beside it. The seller of signs sat on his cart and was asked whether he would come to the fair in the morning. That depends, he said, on how today was. In all these days nobody had given such an answer, neither a grain of sand nor a coin nor a wheel. They had forgotten each throw before the next one. What if the next step depends on the last one?

## The mathematical secret

> **The Berry-Esseen theorem.** Let $X_1,X_2,\dots$ be independent with the same law, with mean $\mu$, variance $\sigma^2>0$ and finite $\rho=\mathbb E\left[|X_1-\mu|^3\right]$. Let $Z_n=\dfrac{S_n-n\mu}{\sigma\sqrt n}$. Then for each $n\ge1$
>
> $$\sup_x\left|\mathbb P(Z_n\le x)-\Phi(x)\right|\le\frac{0.4748\,\rho}{\sigma^3\sqrt n}.$$
>
> (Proof with characteristic functions in Volume P3. The number 0.4748 is from 2011.)
>
> **The rate cannot be better.** For $n$ throws of a fair coin with even $n$, the largest gap is half of the jump in the middle, and $\sqrt n$ times this gap tends to $\dfrac1{\sqrt{2\pi}}=0.399$.
>
> **Absolute, not relative.** The bound holds for the difference. It says nothing about the quotient of $\mathbb P(Z_n>x)$ and $1-\Phi(x)$ when both are small.

How to read the signs: $\sup_x$ is the largest gap over all places $x$. $\Phi$ is the smooth stair of the hill. The Greek letter $\rho$ (rho) is the mean cube of the distance, and $\rho/\sigma^3$ is the shape number. It has no unit, so it is the same for minutes and for hours.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| "About" gets a number: the largest gap | Nine rings on the slate | Say how wrong an answer can be |
| The gap falls like 1 divided by the root of n | Four times the terms, half the gap | Plan how many terms one needs |
| Whole numbers keep a gap of half a jump | The step at 50 heads | Know why the half step helps |
| One promise for all laws | An umbrella that fits a horse | Be sure, even without an exact law |
| In the tail the hill can be badly wrong | The bell at the well | Careful with rare events |

## Think about it

1. For how many throws of a coin does the theorem promise a gap of at most 0.01?
2. A lopsided coin shows heads with the chance 1/10. Calculate its shape number. What does the theorem promise for 400 throws?
3. The seller has a new sign: 1000 IS ENOUGH. Can there be a law with a finite shape number for which 1000 terms still look nothing like a hill?

::: {.answers}
**Answers.** 1. We need $\sqrt n\ge47.48$, so $n\ge2254.4$, that is 2255 throws. 2. The distances are 0.9 with the chance 0.1 and 0.1 with the chance 0.9. The mean cube is $0.0729+0.0009=0.0738$. The spread is 0.3, and its cube is 0.027. The shape number is 2.73. For 400 throws the gap is at most $0.4748\cdot2.73/20=0.065$. 3. Yes. Take a coin that shows heads with the chance 1 in 1000. Then 1000 throws bring no head at all with the chance 0.37, as for the tubas of 11.4. So the law has a step of height 0.37 at 0 and nothing at all to the left of 0. Its shape number is about 32, and the promise is only 0.47.
:::

## History notes

**A race for a small number.** The theorem says that there is a fixed number that serves for all laws, but it does not say which. In 1956 Esseen showed that nothing below 0.4097 can be right. From above, one stood at 0.7655 until Irina Shevtsova came to 0.7056 in 2006. In 2009 several papers followed one another within months: Ilya Tyurin gave 0.5894 in June, and 0.4785 in November. In November 2011 Shevtsova proved 0.4748. In 1967 Vladimir Zolotarev had guessed that 0.4097 is the true number, and when she wrote, nobody had proved or refuted it.

*Source: I. Shevtsova, On the absolute constants in the Berry-Esseen type inequalities for identically distributed summands, arXiv 1111.6554, 2011.*
