---
title: Waiting for the Crown
form: 2
quote: "I don't sneeze near the urn any more. After all these mornings, one little push could do it."
by: "The man with the cushion"
---

There is a bench in the lot house for those who like to be near the crown when it happens. Oliver sat down on it at a quarter to eight, with a comb in his pocket and his boots polished. He had a lot of his own now. A sailor from Lantern Street had gone to sea for a year, and had lent him his place in the urn. One lot of 500 was Oliver's, and he only wanted to know how long he would have to sit.

The other end of the bench belonged to a man with a cushion. On the wall above him there were chalk strokes in neat bundles, one for each morning that he had waited in vain. There were 900.

Oliver looked at the strokes with respect and then with envy. His own lot was as green as grass, he thought, while the lot of this man must be so ripe that it would jump out of the urn by itself. He made him an offer. Lot for lot, and Oliver would add his breakfast rolls. The man with the cushion had grown fond of his lot, but he was also hungry. They shook hands, and the clerk of the urn wrote the exchange in her book. She looked at Oliver over her glasses, and said nothing.

Had he made a good bargain?

## Two hundred and forty-three people with a teacup

Let us take the teacup again, with three lots in it, one of them our own. Each morning we stir, draw and put the lot back. So each morning has the same chance $\frac13$, and we assume that no morning has anything to do with the others, since the cup is stirred each time. The question is new. We no longer fix the number of mornings. We go on until our lot comes, and write down the number of that morning. This number is called $T$.

Now imagine 243 people, each with a cup of their own, and let the chances be kept exactly. A third of those who sit there is king each morning, gets up and goes home. The others stay.

| Morning | On the bench before the draw | King this morning | Still waiting |
|---:|---:|---:|---:|
| 1 | 243 | 81 | 162 |
| 2 | 162 | 54 | 108 |
| 3 | 108 | 36 | 72 |
| 4 | 72 | 24 | 48 |
| 5 | 48 | 16 | 32 |

![Figure 1. The bench on five mornings. The orange part goes home with a crown, and the blue part stays.](figs/01-en.svg)

For the crown to come on the third morning, there must be two failures and then a success, and there is only one strip of this kind. Its chance is $\frac23\cdot\frac23\cdot\frac13=\frac4{27}$, and that is 36 of 243. Now take any chance $p$ and any morning, and call its number $n$. There must be $n-1$ failures, each with the chance $1-p$, and then a success:

$$\mathbb{P}(T=n)=(1-p)^{n-1}\,p$$

Each line is the line before it, multiplied by the same number $1-p$. A row of numbers with this habit is called geometric, and so this law is the **geometric distribution** $\operatorname{Geom}(p)$.

![Figure 2. The first crown in morning 1, 2, 3 or 4. For each morning there is one strip only, and each strip is two thirds as likely as the one before.](figs/02-en.svg)

The last column of the table is even simpler. Whoever is still waiting after $n$ mornings has had $n$ failures, and so $\mathbb{P}(T>n)=(1-p)^n$. This number gets as small as we like if $n$ is large enough. The chance of waiting for ever is smaller than all of them, so it is 0. We have to believe, of course, in an urn that lasts for ever.

## How long is it on average?

We could multiply each morning by its number of kings, and add without end. There is a shorter way. Let everybody pay one biscuit for each morning on which they sit down on the bench. Then a person who becomes king on the fifth morning has paid five biscuits, exactly as many as the length of the wait. How many biscuits are in the tin at the end?

Count them morning by morning, and it is the second column of the table: $243+162+108+72+48+\cdots$ Call the sum $S$. If we leave out the first number, each number that remains is two thirds of its neighbour on the left, so the rest is $\frac23S$. The first number is what the rest lacks, $243=S-\frac23S=\frac13S$, and so $S=3\cdot243=729$. (That such an endless sum has a value at all is shown in Chapter 4 of N1, the volume of these tales on calculus.) Shared among 243 people, this makes 3 biscuits each.

![Figure 3. One ninth of the bench, 27 people of 243. Each row is a person and each bar is a biscuit. A row is as long as the wait, and a column counts the people on the bench: 27 is a ninth of 243, 18 of 162, 12 of 108 and 8 of 72. How the white bars end is not shown.](figs/03-en.svg)

The mean wait is therefore 3 mornings, and in general it is $\frac1p$. That is the number of lots in the cup, if only one of them is ours. For Oliver it is 500 mornings.

Yet 500 is not a time by which the crown must have come. Here are 1000 people with a lot like his, again divided as the chances say:

| After this many mornings | Still waiting, of 1000 |
|---:|---:|
| 30 | 942 |
| 347 | 499 |
| 500 | 368 |
| 900 | 165 |
| 1500 | 50 |

![Figure 4. The people who are still waiting, of 1000. Half of them are gone after 347 mornings, well before the mean.](figs/04-en.svg)

After 347 mornings one half is through. The mean is so much larger because a small part has to wait for a very long time, and these people pay a great many biscuits. The standard deviation is $\frac{\sqrt{1-p}}p$, here about 499.5 mornings and almost as large as the mean. We take this formula on trust. Its proof is in the Math 3.0 handbook, the book with the full proofs that these tales go along with. A wait of 900 mornings is nothing that needs an explanation. It happens to about one person in six.

## Is a lot ever ripe?

Now for the bargain. Go back to the table with the cups, and look only at the 108 people who are still there after two mornings. They have waited in vain twice, and some of them feel that it is their turn. In the next three mornings 36, 24 and 16 of them become king.

| | First of these mornings | Second | Third |
|---|---:|---:|---:|
| All 243, from the start | $\frac{81}{243}=\frac13$ | $\frac{54}{243}=\frac29$ | $\frac{36}{243}=\frac4{27}$ |
| The 108, after two failures | $\frac{36}{108}=\frac13$ | $\frac{24}{108}=\frac29$ | $\frac{16}{108}=\frac4{27}$ |

The rest of the table is the whole table once more, only with fewer people. Cut off the beginning. The bars that are left add up to $\frac{108}{243}$ only, so divide each of them by $\frac{108}{243}$, and they stretch to the picture that you started with.

![Figure 5. The geometric law. Cut off the first two bars, divide the rest by the share of people who are left, and the old bars stand there again.](figs/05-en.svg)

So whoever has waited for $m$ mornings has the same law in front of them as a newcomer. Such a wait is called **memoryless**. In letters it takes one line. To wait more than $m+n$ mornings one must first wait more than $m$, so among those who are left after $m$ mornings, the share that waits $n$ more is

$$\frac{(1-p)^{m+n}}{(1-p)^m}=(1-p)^n$$

This says nothing against the 900 strokes on the wall. They have happened. But the man with the cushion has on average 500 more mornings in front of him, and so has Oliver, and so had the man on his first day.

::: {.verse}
**The Ripe Lot**

| A pear that is left on the tree until late
|     Grows softer and sweeter the longer it stays,
| But a lot does not sweeten by having to wait:
|     It's as hard as before after nine hundred days.
|
| The urn does not ask you how long you have sat,
|     It is stirred and it starts every morning anew.
| One lot in five hundred: each morning it's that
|     For the man with the cushion, for me and for you.
:::

## A cup that does remember

Where does the feeling come from that something is due? It is the right answer about another cup. Suppose that each lot which has been drawn stays on the table. Then two strangers leave the cup, one after the other, and the third draw must be ours.

| Our chance, if we have not come yet | Lot goes back | Lot stays outside |
|---|---:|---:|
| in the first draw | $\frac13$ | $\frac13$ |
| in the second draw | $\frac13$ | $\frac12$ |
| in the third draw | $\frac13$ | $1$ |

![Figure 6. The two cups after two strangers have been drawn. On the left they are back in the cup, on the right they lie on the table.](figs/06-en.svg)

In the second cup a lot really does ripen. A shoelace is like this cup: after three years it is thinner than a new one, and it has a shorter future. A cup has a memory if something in it changes. The great urn is put back into its old state each morning, and so there is no place in it where the 900 strokes could be written down.

It even goes the other way round. If a wait in whole mornings has no memory, then the chance to go on waiting is the same number on each morning. Call it $1-p$, and after $n$ mornings the share $(1-p)^n$ is left. So on whole numbers the geometric laws are the only ones without a memory.

## And a second crown?

Oliver thought further. To be king once might be an accident. How long until the second time? In the teacup, let the second crown come on the fourth morning. Then the last box is a crown, and exactly one of the three boxes before it is a crown too. That gives three strips with the chance $(\frac13)^2(\frac23)^2$ each, together $\frac4{27}$. In general the last box is fixed, and the other $r-1$ successes choose their places among the first $n-1$ boxes. This is the **negative binomial distribution**. It answers the question when success number $r$ will come.

![Figure 7. The second crown in morning 4. The last box is certain to be a crown, and the first crown has three places to choose from.](figs/07-en.svg)

The mean needs no new sum. After the first crown the urn does not know that anything has happened, and the wait begins again with the same law. Two waits of 3 mornings make a mean of 6. For $r$ successes it is $\frac rp$.

At nine minutes past eight the clerk rolled up her sleeve, stirred, and read out the name of a woman who had been king only the day before yesterday. The man with the cushion had eaten the rolls. He missed his old lot, and asked quietly whether they could change back. Oliver agreed at once. The clerk wrote it all in her book for the second time. Neither of the two exchanges had made any difference to anybody's chances.

## The road so far

![Figure 8. The steps of this tale, from the first strip to the second crown.](figs/08-en.svg)

::: {.verse}
**The Bench**

| Five hundred mornings, that is the mean,
|     And most of us wait for less.
| The few who wait for a thousand and more
|     Make up for the others' success.
|
| But whoever has sat for a thousand days
|     Has a mean of five hundred to go,
| The same as the child who came in just now,
|     For the urn has no way to know.
:::

One cup has stayed on the table, the one in which the lots do not go back. In a week there is a procession, and the town needs seven people to carry the crown. They will be drawn all at once, in one handful. What happens to the chances when each lot changes the cup for the next one?

## The mathematical secret

> **Geometric law.** Let independent trials have the same chance $p$ of a success, with $0<p\le1$. The number $T$ of the first trial with a success has the law $\operatorname{Geom}(p)$. For $n=1,2,3,\dots$
>
> $$\mathbb{P}(T=n)=(1-p)^{n-1}p,\qquad \mathbb{P}(T>n)=(1-p)^n$$
>
> **Mean and variance.** $\mathbb{E}[T]=\dfrac1p$ and $\operatorname{Var}(T)=\dfrac{1-p}{p^2}$.
>
> **No memory.** If $0<p<1$, then for all whole numbers $m,n\ge0$
>
> $$\mathbb{P}(T>m+n\mid T>m)=\mathbb{P}(T>n)$$
>
> Among the laws on $1,2,3,\dots$ only the geometric laws have this property for all $m$ and $n$ with $\mathbb{P}(T>m)>0$.
>
> **Success number $r$.** The number $N$ of the trial in which it comes has the law $\operatorname{NegBin}(r,p)$. For $n=r,r+1,\dots$
>
> $$\mathbb{P}(N=n)=\binom{n-1}{r-1}p^r(1-p)^{n-r}$$
>
> Its mean is $\mathbb{E}[N]=r/p$.

How to read the signs: the upright line in $\mathbb{P}(A\mid B)$ is read "given that", so it is the chance of $A$ among the cases in which $B$ has happened. $\operatorname{Geom}(p)$ is the same law as $\operatorname{NegBin}(1,p)$. The variance is taken on trust here. The proof in the handbook uses a power series. Some books count only the failures before the first success. That is $T-1$, and its mean is $\frac1p-1$, so look first which of the two a book means.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Geometric law | A bench from which the same share goes home each morning | Ask when the first success comes |
| Mean $1/p$ | One biscuit for each morning on the bench | Know how long it takes on average |
| Half are through | 347 mornings, and the mean is 500 | Not to take the mean for a promise |
| No memory | Cut off, stretch, and the old picture is back | See that nothing is ever due |
| Negative binomial law | The last box is a crown for certain | Ask when success number $r$ comes |

## Think about it

1. In a board game you may start as soon as you roll a six. You have rolled six times without one. What is the chance that the next six rolls bring none either?
2. Lantern Street has the chance $\frac1{50}$ each morning. How many mornings does it wait on average for its first crown? After how many mornings is the chance of a crown larger than one half?
3. Someone says: "The man with the cushion will have waited 1400 mornings on average when he is king, so for him the mean is not 500." Is that right?

::: {.answers}
**Answers.** 1. $(\frac56)^6\approx0.33$, the same as at the start of the game. 2. On average 50 mornings. For the half we need $0.98^n<\frac12$. For $n=34$ the left side is about $0.503$, and for $n=35$ about $0.493$, so after 35 mornings. 3. Both numbers are right, and they answer different questions. 500 is the mean of the whole wait for everybody, seen from the first day. 1400 is the mean for the people who have already waited 900 mornings: these 900 and 500 more.
:::

## History notes

**Fermat and the fourth throw.** In 1654 Pierre de Fermat wrote to Blaise Pascal about a player who has eight throws to get a certain number with a die. What is each throw worth, if the player gives it up before the game? The first is worth $\frac16$ of the money, the second $\frac5{36}$, the third $\frac{25}{216}$ and the fourth $\frac{125}{1296}$. These are the lines of a geometric law. Then Fermat corrected his friend. If three throws have really been made and have failed, the fourth is not worth $\frac{125}{1296}$, but again $\frac16$ of the whole. It is common sense, he wrote, that each throw should be of equal value.

*Source: "Fermat and Pascal on Probability", the letters of 1654 in English, University of York, Materials for the History of Statistics.*

**An old law and a new name.** The words "geometric distribution" can be found in William Feller's textbook of 1950. The idea is much older. The historian Anders Hald has argued that one of Fermat's arguments of 1654 rests on this very law. If he is right, the thought is about three hundred years older than this textbook.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (G)", MacTutor.*
