---
title: What Happens in the Long Run
form: 2
quote: "I was invited for one day in 5039. I came, I had my tea, and nobody had kept a biscuit."
by: "The number 5039, in the visitors' book"
---

On the evening of day 5038 somebody had to decide how many cups to put out for the next morning. This is harder than it sounds. In the Office of Divisors the number 1 comes to tea every day. The number 2 comes every second day, the number 3 every third day, and so it goes on, and none of them ever sends a card. On day $n$ the visitors are just the divisors of $n$.

Oliver had a rule since the day with the ink. The average number of visitors up to day $x$ is close to $\log x$, and he had also added up the visitors' book: up to that evening there had been 8.7 visitors a day. So he put out nine cups and went to bed as a man of science.

On day 5039 there came two visitors, the 1 and the 5039. They sat in front of seven empty cups and spoke softly. Oliver learned from it. That evening he put out two cups. On day 5040 there came sixty. All the numbers from 1 to 10 stood on the stairs, and behind them fifty more, up to 5040 itself, who said that these were his friends and that he had told them to come.

![Figure 1. The visitors on eight days in a row. The line shows the average of all days so far.](figs/01-en.svg)

"What is the good of an average," asked Oliver, with a teapot in each hand, "if it is never right?"

## A calm line and wild days

Among the people on the stairs was Professor Abel, who teaches algebra in the town and never walks past a teapot. He was not a divisor of 5040. He asked for the visitors' book and laid two rows next to each other.

| Day | Visitors | Average of all days so far |
|---:|---:|---:|
| 5038 | 8 | 8.7 |
| 5039 | 2 | 8.7 |
| 5040 | 60 | 8.7 |
| 5041 | 3 | 8.7 |

Sixty guests at once, and the average does not even look up. It must share them among 5040 days, and then each day gets about a hundredth of a guest. This is the reason why it is so calm, and it is also the reason why it is of no use for tomorrow.

The days do not become quieter with time. There are infinitely many primes, and on a prime day only two visitors come, however late it is. On the other hand take the day $1\cdot2\cdot3\cdot4\cdot5\cdot6\cdot7=5040$. It can be divided by all numbers from 1 to 7. If one multiplies on to 100, one gets a day on which at least a hundred visitors come. So there are always days with two cups, and there are days with as many as one likes.

An average is not even a usual day. Oliver counted: on 3518 of the first 5040 days there were fewer guests than the average, that is on seven days out of ten. The few big days pull the average up, just as one giant in a class makes nearly all the children "smaller than the average".

![Figure 2. How often did how many visitors come? Most of the days lie to the left of the average.](figs/02-en.svg)

::: {.verse}
**The Tea Song**

| I laid the table, cup by cup,
|     The mean was eight point seven.
| A pair came in and drank it up
|     At something past eleven.
|
| Next day I laid for two, and lo,
|     Up came a crowd of sixty.
| I ran and ran, both to and fro,
|     And still I could not fix tea.
|
| The average is calm and wise
|     And does not move a feather.
| "I cannot come to tea," it sighs,
|     "I'm all the days together."
:::

For one day the average is no good. But for the tea merchant, who delivers for ten thousand days, it is just right. The ink man's question is a question about it. What becomes of the average if one never stops?

## What "in the long run" means

The average grows above every bound, because $\log x$ does. So it does not settle anywhere. But one can compare it with $\log x$, and for this one divides one by the other.

| Up to day $x$ | Average | Average $\div\log x$ | Average $-\log x$ |
|---:|---:|---:|---:|
| 10 | 2.70 | 1.173 | 0.3974 |
| 100 | 4.82 | 1.047 | 0.2148 |
| 1000 | 7.07 | 1.023 | 0.1612 |
| 10 000 | 9.37 | 1.017 | 0.1565 |
| 1 000 000 | 13.97 | 1.011 | 0.1545 |
| 1 000 000 000 | 20.88 | 1.007 | 0.1544 |

The third column goes towards 1. Does it ever get there? That is not what one asks. One plays a game. You name a tolerance, as small as you like, say one hundredth. I must name a day from which the column stays closer to 1 than your tolerance, and not only on some days but on all later ones. If I can answer every tolerance, then 1 is called the **limit** of the column.

I can answer. We know that the average and $\log x$ differ by at most 1. If one divides by $\log x$, the difference is at most $1/\log x$, and since $\log x$ grows above every bound, this gets smaller than any tolerance. In signs:

$$\lim_{x\to\infty}\frac{D(x)}{x\,\log x}=1$$

Here $D(x)$ is the number of all visitors up to day $x$. One says that the number of divisors has the **average order** $\log n$. This is a sentence about many days together, and not about any single one.

The column takes its time. For the tolerance of one hundredth our argument asks for $\log x>100$, and that is a day with 44 digits. In truth it is enough to wait until about day five million.

Professor Abel had a short sign for a bound like ours:

$$D(x)=x\log x+O(x)$$

The large O is a fence. It says that there is a fixed number $C$, here 1, and that the error always stays between $-Cx$ and $Cx$.

## The small piece that stays

Alice looked at the last column. It does not go to 0. It comes closer and closer to 0.1544, and much faster than the third column came to 1. What is it that stays?

Yesterday we compared the sum $1+\frac12+\dots+\frac1x$ with the area under the curve $1/t$. The steps stick out above the curve, and what sticks out are little pieces like shark fins. How large are they all together? Push each piece to the left into the same column, one unit wide. The first piece lies between the heights 1 and $\frac12$, the next between $\frac12$ and $\frac13$, the next between $\frac13$ and $\frac14$. They lie one below the other and none covers another. So however many there are, they all have room in one square with the side 1.

![Figure 3. On the left the pieces between steps and curve. On the right they are pushed into one square, and they do not collide.](figs/03-en.svg)

So the fins together cannot grow for ever. Their sum comes closer and closer to a number which is called **Euler's constant**, with the Greek letter gamma: $\gamma=0.5772\dots$. It is a little more than half the square, because the curve hangs down and each piece is a little larger than a triangle. The remainders that we forgot when we divided take a part of $\gamma$ away again, and 0.1544 is left. How large that part is, is not shown here.

## The orchard

After tea they went to the orchard behind the office. The trees stand in straight rows, one at every point of the squared paper, and Alice stood in the corner. She could see the tree in column 3, row 2. But she could not see the tree in column 6, row 4. It stands on the same line of sight, twice as far away, and the first one hides it. In the same way a tree in column $a$, row $b$ is hidden if some number larger than 1 divides both $a$ and $b$. So the trees that one can see are the pairs of strangers.

![Figure 4. The orchard seen from the corner. Green trees can be seen. Grey ones stand behind another tree.](figs/04-en.svg)

How many can she see? The third counter knows. In column $a$, up to the row $a$, she sees as many trees as $a$ has strangers. For the columns 1 to 10 this makes $1+1+2+2+4+2+6+4+6+4=32$ trees. The other half of the orchard is the mirror image. Only the tree in column 1, row 1 lies in both halves, and so she sees $2\cdot32-1=63$ trees out of a hundred. Up to 100 it is 60.87 per cent, up to 1000 it is 60.84, up to 10 000 it is 60.79. This time the number itself has a limit. Which one, and why?

A tree is hidden by the 2 if both numbers are even. A half of the columns and a half of the rows are even, so this happens to a quarter of the trees, and $1-\frac14$ remain. The 3 hides a third of a third, a ninth, and $1-\frac19$ of the trees get past it. How do the two go together? Look at a block of six columns and six rows. Of its 36 trees the 2 hides nine and the 3 hides four, and one of these, in column 6, row 6, is on both lists. So $36-9-4+1=24$ trees remain. This is just $36\cdot\frac34\cdot\frac89$. Among the columns that the 2 lets through, the 3 still takes every third, and so the shares are multiplied.

![Figure 5. A block of six by six trees. The 2 hides nine, the 3 hides four, and the tree in the corner is hidden by both.](figs/05-en.svg)

With each further prime there is one more factor.

| After the primes | Share that remains |
|:---|---:|
| 2 | 0.7500 |
| 2, 3 | 0.6667 |
| 2, 3, 5 | 0.6400 |
| 2, 3, 5, 7 | 0.6269 |
| 2, 3, 5, 7, 11, 13 | 0.6181 |
| all primes | 0.6079 |

The last line is $6/\pi^2$. It comes from a sum that Euler found, $1+\frac14+\frac19+\frac1{16}+\dots=\frac{\pi^2}6$, and it is a surprise, since nobody has drawn a circle in the orchard. Neither this sum is shown here, nor that one may go on to infinitely many primes at once.

So if you write down a fraction with two large numbers chosen at random, there is a chance of about 61 per cent that it cannot be reduced. And from a ring of $n$ lamps, about 61 per cent are lit on average.

## The road so far

![Figure 6. From nine cups of tea to the orchard.](figs/06-en.svg)

Each evening Oliver now counts the divisors of the next day, and the tea merchant gets the logarithm. When he had washed up sixty cups, he lay in the grass and tried to count the hidden trees. A quarter of them are hidden by the 2 and a ninth by the 3. He took away both, and then he sat up. The tree in column 6, row 6 had gone twice, just as the all-blue string had. And what about a tree that three primes hide at once? At that moment the registrar came through the gate with a letter from the City of Bridges. A clerk there had taken 372 cards out of a drawer that held 360, and he asked for help. Who takes away too much, and who puts it right?

## The mathematical secret

> **Limits of the averages** (the second one is not proved here). For $x\to\infty$,
>
> $$\frac{1}{x\log x}\sum_{n\le x}\tau(n)\to1,\qquad\frac1{x^2}\sum_{n\le x}\varphi(n)\to\frac3{\pi^2}.$$
>
> The share of the pairs $(a,b)$ with $1\le a,b\le N$ and $\gcd(a,b)=1$ is $\frac{2\Phi(N)-1}{N^2}$ with $\Phi(N)=\sum_{n\le N}\varphi(n)$. It goes to $\frac6{\pi^2}=0.6079\dots$
>
> **Euler's constant.** $\gamma=\lim_{n\to\infty}\left(1+\frac12+\dots+\frac1n-\log n\right)=0.5772\dots$
>
> **The second term** (not shown here). $\lim_{x\to\infty}\left(\frac1x\sum_{n\le x}\tau(n)-\log x\right)=2\gamma-1=0.1544\dots$
>
> **The fence.** $f(x)=O(g(x))$ means: there is a number $C$ with $|f(x)|\le C\,g(x)$ for all $x\ge1$.

How to read the signs: $\to$ is read "goes to", and $x\to\infty$ is read "when $x$ grows above every bound". A function $g$ is an **average order** of $f$ if the sums of $f$ and $g$ up to $x$ have a quotient that goes to 1. So $\tau(n)$ has the average order $\log n$, and $\varphi(n)$ has $6n/\pi^2$. The number $C$ in the fence may not change with $x$. The folded sheet of the last tale gives the finer $D(x)=x\log x+(2\gamma-1)x+O(\sqrt x)$. $\gcd(a,b)=1$ says that $a$ and $b$ are strangers. The large $\Phi$ is a Greek capital phi. The share $\frac3{\pi^2}$ for $\varphi$ is one half of $\frac6{\pi^2}$, because the lamps up to $N$ fill only half of the square.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Average order | Nine cups, two guests, sixty guests | Speak about many, not about one |
| Limit | A game with a tolerance | Say exactly what "in the long run" is |
| Euler's constant $\gamma$ | Shark fins in one square | Know the sum $1+\frac12+\dots+\frac1n$ closely |
| $O(x)$ | A fence on both sides | Say how wrong one may be |
| $6/\pi^2$ | The trees seen from the corner | The chance that two numbers are strangers |

## Think about it

1. How many visitors come on day 5042, and who are they? And on which days does an odd number of visitors come?
2. Is $x=O(x^2)$ for $x\ge1$? Is $x^2=O(x)$?
3. An orchard has 10 000 columns and 10 000 rows. Roughly how many trees does one see from the corner?

::: {.answers}
**Answers.** 1. $5042=2\cdot2521$, and 2521 is a prime. So 1, 2, 2521 and 5042 come, four visitors. An odd number comes on the days with square numbers, such as $5041=71^2$ with three visitors, as on the fold of the sheet. 2. Yes, with $C=1$, because $x\le x^2$ for $x\ge1$. No: from $x^2\le C\,x$ it would follow that $x\le C$, and $x$ grows above every $C$. 3. About $0.6079\cdot100\,000\,000$, so nearly 61 million. The exact number is 60 794 971.
:::

## History notes

**A number that nobody knows well.** Euler described the constant $\gamma$ in 1740 and found it "worthy of serious consideration". One can calculate as many digits as one likes. But it is not known if $\gamma$ is a fraction of two whole numbers, and that was still so in 2026. Hilbert named this question as one before which mathematicians stand helpless. It is told of the English mathematician Hardy that he offered his chair at Oxford to anyone who could prove that it is no fraction, but nobody has found where he wrote it.

*Source: MathWorld, E. W. Weisstein, "Euler-Mascheroni Constant".*

**A game of chance.** Is one allowed to speak of chance with numbers that have been fixed for ever? Mark Kac thought that one is. Together with Paul Erdős he brought the methods of probability into the theory of numbers, and later he said that this was what he was happiest about. "To put it poetically," he said, "primes play a game of chance." We played it in the orchard, when we let the 2 and the 3 hide the trees as if they did not know of each other.

*Source: MacTutor History of Mathematics, J. J. O'Connor and E. F. Robertson, "Mark Kac".*
