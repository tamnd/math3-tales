---
title: The Half, and the Half of the Half
form: 2
quote: "We have never in our lives been so nearly there."
by: "The left boot of Lummane, on the ninth evening"
---

Lummane had never arrived anywhere, and was the most contented walker on the whole Long River. They were thin and patient, in a grey coat and boots that had been mended many times, and they had one rule. Each day they walked half of the way that was still left. In the evening they stopped exactly there, hung a kettle over the fire, and found that it was a very good place.

From the door of the inn to the Bridge of Flat Stones it is $1024$ metres. On the first day Lummane walked $512$ of them, on the second day $256$, on the third day $128$. Alice and Oliver went along and carried the kettle. The marches became shorter and the teas became longer. On the tenth evening the kettle hung one metre in front of the bridge, and Lummane went to bed there, because tomorrow would be another half metre.

![Figure 1. The road from the inn to the bridge. Each tent is an evening, and after the fifth evening there is no room to draw them.](figs/01-en.svg)

How long is the whole walk of somebody who walks every day and never arrives?

## Oliver is right

"The whole way," said Oliver. "Add up all the walks, and you get exactly the whole way."

Many people would have said something else. They would have said that endlessly many walks must make an endless way. Or they would have said that the total is a tiny bit less than the whole way, because a crumb is always left over. Oliver had not thought about crumbs. But he was right, and he was so proud of it that he carried the kettle without being asked.

"When did you finish adding?" asked Alice.

He had not finished. He had begun on the lid of the kettle, and the lid was full.

| Day | Walk of the day, m | Walked so far, m | Still left, m |
|---:|---:|---:|---:|
| 1 | 512 | 512 | 512 |
| 2 | 256 | 768 | 256 |
| 3 | 128 | 896 | 128 |
| 4 | 64 | 960 | 64 |
| 10 | 1 | 1023 | 1 |

The second column has no last line, so nobody can ever add it all. But look at the last column. What is still left is always as long as the walk that has just been made. It must be so: Lummane walks one half of the rest, so the other half stays. And this half shrinks below any length that you can name.

Now let the whole way be $1$. Then the walks are $\frac12,\frac14,\frac18$ and so on, and what is left after $n$ days is $\frac1{2^n}$, where $2^n$ means $n$ twos multiplied together. Write $s_n$ for the way of the first $n$ days.

$$s_n=\frac12+\frac14+\cdots+\frac1{2^n}=1-\frac1{2^n}$$

![Figure 2. A square of area 1 stands for the whole way. Each day takes one half of what is left. The white part is always as large as the last piece.](figs/02-en.svg)

## The totals, and where they go

An endless list of numbers with plus signs between them is called a **series**, and its numbers are its **terms**. The totals $s_1,s_2,s_3,\ldots$ that you write down on the way are its **partial sums**. Each partial sum is an honest sum with an end. A series asks only one question: where do these totals go?

To say it exactly we need a bet. You name how near the totals must come to $1$. I name a day, and I win if they are that near on this day and on every later one. You may ask for as little as you like, but you must speak first.

| You say: nearer than | I say: from day | Because then the rest is at most |
|---:|---:|---|
| 100 m | 4 | 64 m |
| 10 m | 7 | 8 m |
| 1 cm | 17 | about 8 mm |
| 1 mm | 20 | about 0.98 mm |

I can always win, because the rest falls below any length. If a bet about a number $S$ can always be won in this way, $S$ is the **limit** of the totals. Then we say that the series **converges**, and we call $S$ its **sum**. If there is no such number, the series **diverges**.

![Figure 3. The totals of ten days. From day 4 on, all of them stay in the band that is 100 metres wide below the line.](figs/03-en.svg)

So the word "sum" has got a new meaning. The line

$$\frac12+\frac14+\frac18+\cdots=1$$

does not say that Lummane will stand on the bridge one evening. It says that the totals go to $1$ and to no other number. This is why the crumb does no harm. Each total lacks a crumb, and the sum is not one of the totals. It is the place that they go to.

## Two lines and a pair of scissors

Lummane's sister had a similar rule, with thirds. She used to walk $1$, then $\frac13$, then $\frac19$, then $\frac1{27}$. How far does that go? Here nobody has told us how long the whole way is.

There is a trick. Write down the total. Write one third of it below. Taking a third pushes each number one place to the right, so nearly everything in the lower line has a twin in the upper one.

![Figure 4. A total and one third of it. The twins cancel. Only the first box of the upper line and the last box of the lower line are left.](figs/04-en.svg)

If you subtract, the twins go away. Two thirds of the total are $1-\frac1{81}$. With more terms the last box becomes $\frac1{243}$, $\frac1{729}$ and so on. It goes to $0$. So two thirds of the sum are $1$, and the sum is $\frac32$.

Nothing here needs a third. A series in which each term is the one before times a fixed number $r$ is called a **geometric series**, and with the same scissors we get

$$1+r+r^2+\cdots+r^n=\frac{1-r^{n+1}}{1-r},\qquad 1+r+r^2+\cdots=\frac1{1-r}.$$

The first formula holds for each $r$ except $1$. The second one needs that the last box $r^{n+1}$ goes to $0$, and this happens exactly when $r$ lies between $-1$ and $1$. Oliver tried it with $r=2$. The second formula told him that $1+2+4+8+\cdots$ is $-1$, and for some minutes he planned to pay his debts in this way. But with $r=2$ the last box doubles each time, and the totals $1,3,7,15$ run away. There is no sum, and so the formula has nothing to talk about.

Doctors need the first case. Somebody takes a pill of $200$ milligrams each morning, and by the next morning half of what was in the blood has gone. After the pill of the first day there are $200$ milligrams, then $300$, then $350$, then $375$. Will it rise for ever? No: the pills of all the days give $200\,(1+\frac12+\frac14+\cdots)=400$. The level goes to $400$ and never passes it.

![Figure 5. The medicine in the blood after the pill of each morning. The pale part is what is left of the days before. The dashed line is the sum of the series, 400 milligrams.](figs/05-en.svg)

And you have met such a series at school, behind a decimal point. The number $0.3636\ldots$ is $\frac{36}{100}+\frac{36}{10000}+\cdots$, each term a hundredth of the last, so it is $\frac{36}{100}\cdot\frac{1}{1-\frac1{100}}=\frac{36}{99}=\frac4{11}$. In the same way $0.999\ldots$ is $\frac9{10}\cdot\frac{1}{1-\frac1{10}}=1$. It is not nearly $1$. It is a second name for $1$, because it means the place where $0.9$, $0.99$, $0.999$ go, and this is the bridge itself.

## The winter rule

In winter Lummane has another rule. On the first evening they stop when a half of the whole way is left, on the second when a third is left, then a fourth, then a fifth. The second day's walk is then $\frac12-\frac13=\frac16$, and the third day's is $\frac13-\frac14=\frac1{12}$. In general day $n$ takes $\frac1n-\frac1{n+1}=\frac1{n(n+1)}$.

![Figure 6. Four winter days. What one day starts with is what the day before has left, so everything in the middle cancels.](figs/06-en.svg)

When you add these walks, all the numbers in the middle meet their opposites. The sum closes up like a telescope, and one calls it a **telescoping sum**:

$$\frac1{1\cdot2}+\frac1{2\cdot3}+\cdots+\frac1{n(n+1)}=1-\frac1{n+1}.$$

So this series also has the sum $1$. But it is slow. After ten days a summer walker has one metre left, and a winter walker has $93$.

## How many cats are in the room?

At the inn Euclid wanted to go in. When he was in, he wanted to go out. Alice kept count of the cats in the room: $+1$ when he came, $-1$ when he left.

$$1-1+1-1+1-1+\cdots$$

The totals are $1,0,1,0,1,0$. Oliver put brackets round each pair, $(1-1)+(1-1)+\cdots$, and found that the room has $0$ cats in the end. Then he put them one place later, $1-(1-1)-(1-1)-\cdots$, and found $1$. He was willing to agree on half a cat. But the bet cannot be won for any number: ask for nearer than a quarter, and $1$ and $0$ cannot both be so near to the same place. This series has no sum, and the brackets have only skipped every second total.

![Figure 7. The number of cats in the room. The totals jump for ever, so there is no number that they go to.](figs/07-en.svg)

So before you calculate with an endless sum, ask if it has one. If it has, you may do some of the things that you do with other sums, and the reason is the same each time: do it with the totals first.

| What you do | What happens |
|---|---|
| You leave out the first three walks | There is still a sum. It is smaller by $\frac78$, so it is $\frac18$ |
| You double each term | The sum doubles |
| You add two series term by term | Their sums add |
| You put brackets in a series that has a sum | The sum stays, because you only skip some totals |

The first line says something that will be useful all the time. The first terms help to decide how large the sum is, but only the endless rest decides if there is one. And what still comes after the first $n$ terms, the **remainder**, goes to $0$ in each series that has a sum.

::: {.verse}
**Lummane's Song**

| I walk one half of all that's left,
|     And then I stop for tea.
| Tomorrow half of all that's left
|     Is quite enough for me.
|
| "And shall you ever reach the bridge?"
|     "No, never," I reply.
| "But tell me just how near to come:
|     I'll do it by and by."
:::

## The road so far

![Figure 8. How to give a meaning to an endless sum.](figs/08-en.svg)

On the lid of the kettle there was still a little room, and Alice wrote round the edge:

::: {.verse}
**The Bill without a Bottom Line**

| The bill goes on and has no end,
| So do not add it all, my friend.
| Write down the total up to here,
| Add one more line. Do they draw near
| To one fixed number? Very well:
| That number is the sum to tell.
| But if they hop or climb away,
| There is no sum, do what you may.
:::

In front of them lay the bridge. It was not finished. Its flat stones hung out over the water, and each one hung out a little less than the one above it. Their steps became smaller and smaller, like Lummane's walks. Does such a bridge have to stop somewhere over the river too?

## The mathematical secret

> **Definition.** For real numbers $a_1,a_2,a_3,\ldots$ let $s_n=a_1+a_2+\cdots+a_n$ be the $n$-th **partial sum** of the series $\displaystyle\sum_{k=1}^\infty a_k$. The series **converges** to $S$ if for each $\varepsilon>0$ there is an $N$ with $\lvert s_n-S\rvert<\varepsilon$ for all $n\ge N$. Then $S$ is its **sum**. If there is no such $S$, the series **diverges**.
>
> **Geometric series.** $\displaystyle\sum_{k=0}^\infty r^k=\frac1{1-r}$ if $\lvert r\rvert<1$. If $\lvert r\rvert\ge1$, it diverges.
>
> **Telescoping sum.** If $a_k=b_k-b_{k+1}$ and $b_k\to0$, then $\displaystyle\sum_{k=1}^\infty a_k=b_1$.
>
> **Rules.** If $\sum a_k=A$ and $\sum b_k=B$, then $\sum(a_k+b_k)=A+B$ and $\sum c\,a_k=cA$. If one changes finitely many terms, the series still converges or still diverges. For a convergent series the remainder $S-s_n$ goes to $0$.

How to read the signs: $\sum$ means "add up", the line below it says where the counting starts, and $\infty$ above it says that it has no last number. The $\varepsilon$ is what you ask for in the bet, and $N$ is the day that I name. The bars in $\lvert s_n-S\rvert$ make a distance out of a difference. For $\lvert r\rvert\ge1$ the terms $r^k$ do not go to $0$, so the totals never come to rest.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Partial sum | The third column on the lid of the kettle | Make an endless question into many that have an end |
| Sum of a series | The totals enter each band and stay there | Say what an endless sum means |
| Geometric series | Two lines, and the twins cancel | Medicine, recurring decimals, everything that shrinks by a fixed part |
| Telescoping sum | A telescope that closes | Find a sum exactly |
| Divergence | The cat goes in and out | Do not calculate with a sum that does not exist |

## Think about it

1. A lazier walker walks three quarters of the rest each day, not one half. What is the sum of these walks, if the whole way is $1$? Who is nearer to the bridge after three days?
2. Lummane has a bad day at the beginning and walks only $10$ metres. After that the old rule holds again. Does the sum still exist? Does it change?
3. Someone says: "Endlessly many numbers that are all greater than $0$ must add up to something endless." What do you show them?

::: {.answers}
**Answers.** 1. The sum is $1$ again, for $\frac34+\frac3{16}+\frac3{64}+\cdots=\frac34\cdot\frac1{1-\frac14}=1$. Three quarters are more than one half, so this walker is not lazier at all: after three days only $\frac1{64}$ is left, and for Lummane it is $\frac18$. 2. It still exists, and it is still the whole way of $1024$ metres. The single terms are different, but each day still halves what is left. 3. The square in Figure 2. All the pieces are greater than $0$, and they lie side by side in a square of area $1$, so no total can ever pass $1$.
:::

## History notes

**A monk and the cat.** In 1703 the Italian monk Guido Grandi published a book in which the sum of the cat appears, $1-1+1-1+\cdots$. From a series for $\frac1{1+x}$ he obtained $\frac12$. But if one takes the terms in pairs, one gets only zeros. In his first draft Grandi claimed that he had thus proved that God could create the world out of nothing. The censor let the mathematics pass and struck out the comment. In the second edition of 1710 it was allowed. Today we answer in a different way: the totals do not go to any number, so there is no sum that could be equal to $0$ or to $\frac12$.

*Source: J. J. O'Connor and E. F. Robertson, "Luigi Guido Grandi", MacTutor, University of St Andrews.*
