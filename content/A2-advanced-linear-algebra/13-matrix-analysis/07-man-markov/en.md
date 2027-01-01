---
title: How Long to Shuffle
form: 2
quote: "I have been shuffled. I did not feel it."
by: "The card at the very bottom of the pack"
---

Oliver shuffled three times and began to deal, and nobody picked up a card. In the lunch room of the Dark Works there is a card game every Thursday, and since Oliver shuffles, nobody trusts it.

His way is this. He takes the top card, pushes it in at any place, and that is one shuffle. He likes to be first, so he likes to be finished. It looks mixed, he said. Alice, who likes to know why, asked how one can see that a pack is mixed, and how long one would have to shuffle until it is. Old Professor Abel put his sandwich down. He said that a pack of 52 cards is rather large to begin with, and that there were moths.

## Moths in two halls

Moths live in two halls under the Valley of Engines. Each night nine tenths of those in the left hall stay there, and one tenth flies to the right. From the right hall one fifth flies to the left, and four fifths stay. This is a plate again, a matrix, and it takes the shares of both halls and answers with the shares of the next night:

$$P=\begin{pmatrix}0.9&0.2\\0.1&0.8\end{pmatrix}$$

No number is negative, and each column adds up to $1$, since no moth gets lost. Such a plate is called **stochastic**, and the process a **Markov chain**.

![Figure 1. The two halls. Each arrow shows which share flies, or stays, in one night. With 15 moths, 10 on the left and 5 on the right is the steady state, for then one moth flies each way.](figs/01-en.svg)

All entries are positive. So tale 13.6 promises that the plate keeps exactly one direction with positive numbers, and that each start without minus signs comes to it. Here it is $\mathbf q=\left(\frac23,\frac13\right)$, because $0.9\cdot\frac23+0.2\cdot\frac13=\frac23$. This is the **steady state**: as many moths fly to the right as to the left. Now let all moths begin on the left. In each night some moths would have to change halls to give the steady state. We call their share the *share astray*.

| Night | Share on the left | Share astray |
|---:|---:|---:|
| 0 | 1 | 0.333 |
| 1 | 0.9 | 0.233 |
| 2 | 0.83 | 0.163 |
| 3 | 0.781 | 0.114 |
| 4 | 0.747 | 0.080 |

Oliver asked in which night it is exactly right. It never is. But look at the last column: each number is $0.7$ times the one above it. So after $k$ nights the share astray is $\frac13\cdot0.7^k$. Alice asked in another way: after how many nights is it less than one moth in a thousand? After 17, for $\frac13\cdot0.7^{17}$ is about $0.0008$, and with $16$ it is still $0.0011$.

![Figure 2. The share on the left sinks to two thirds. The orange part is the share astray, and each bar of it is 0.7 times the one before.](figs/02-en.svg)

## Where the 0.7 comes from

The difference between two lots of moths has the sum $0$: what is too much on one side is missing on the other. So at the start the difference from $\mathbf q$ is $\frac13(1,-1)$. Let the plate act on $(1,-1)$. It gives $(0.9-0.2,\ 0.1-0.8)=(0.7,-0.7)$. So $(1,-1)$ is an eigenvector, and $0.7$ is its eigenvalue, the second one of the plate. The first is $1$ and belongs to $\mathbf q$.

With more halls it goes the same way. Each push with the sum $1$ is $\mathbf q$ plus a difference with the sum $0$. The plate keeps $\mathbf q$, and from a difference with the sum $0$ it makes another one. Now let some power of the plate be positive, so let it be primitive, as tale 13.6 calls it. Then $1$ is a simple eigenvalue and belongs to $\mathbf q$, and all others are less than $1$ in size. Let $\gamma$ be the largest of these sizes. In tale 13.2 we saw what powers do: in the long run each step leaves about $\gamma$ times the difference before it.

What counts is how far $\gamma$ is from $1$. The number $1-\gamma$ is called the **spectral gap**. With $\gamma=0.9$ the gap is $\frac1{10}$, and ten steps leave $0.9^{10}\approx0.35$ of the difference. With $\gamma=0.99$ the gap is $\frac1{100}$, and a hundred steps leave $0.99^{100}\approx0.37$. So it is for each small gap: about $\frac1{1-\gamma}$ steps leave a little more than a third, near to $\frac1e\approx0.37$ with the number $e\approx2.7$. A gap half as wide means to wait two times as long.

## Two rings of lamps

Dunmirra, the forewoman, had a question about her lamps. In one corridor $8$ of them hang in a ring, in another $16$, each at the same distance from the next. In the evening all moths of the corridor sit on one lamp. At each beat half of them rest. A quarter fly to the next lamp on the left, and a quarter to the next on the right. When are they spread evenly?

Two times as many lamps, two times as long, said Oliver. It sounded reasonable, and Alice counted.

| Lamps $n$ | $\gamma$ | Gap | Beats until less than $\frac1{100}$ is astray |
|---:|---:|---:|---:|
| 8 | 0.854 | 0.146 | 26 |
| 16 | 0.962 | 0.038 | 107 |

It takes about four times as long. The difference that lives longest is a wave with one hill and one valley, on opposite sides of the ring. Round the $8$ lamps it has the values

$$1,\ \ 0.707,\ \ 0,\ \ -0.707,\ \ -1,\ \ -0.707,\ \ 0,\ \ 0.707$$

At the hill the mean of both neighbours is $0.707$. At the next lamp it is $\frac12(1+0)=0.5$, and that is $0.707$ times $0.707$. It is the same at each lamp: the neighbours have $0.707$ times the value of the lamp itself. Half of the moths stay and half come from the neighbours, so one beat multiplies the wave by $\frac12+\frac12\cdot0.707=0.854$.

The number $0.707$ is the cosine of $45$ degrees, one eighth of the full turn $2\pi$. With $n$ lamps it is one $n$-th of the turn:

$$\gamma=\tfrac12+\tfrac12\cos\tfrac{2\pi}n$$

Waves with more hills are evened out sooner. With two times as many lamps the angle is halved, and for small angles the cosine then comes about four times as near to $1$. So the gap is about a quarter, and the wait is four times as long.

![Figure 3. Both rings after 10 beats, all moths having started at the top. The larger the dot, the more moths. In the small ring the moths have reached every lamp in good number. In the large one hardly any have come to the lowest lamp.](figs/03-en.svg)

![Figure 4. The share astray, for both rings. Each line on the scale is a tenth of the one above, so a steady factor gives a straight line. The line of the large ring is about four times as flat.](figs/04-en.svg)

## The Committee for Doing Nothing

Alice had an idea how to save time. If no moth rested, everything would happen two times as fast.

Oliver objected. He did this lying down, on a bench, as the chairman and only member of the Committee for Doing Nothing, which he had just founded. Rest is useful, he said, and he asked her to try it.

She tried the ring with $8$ lamps, numbered from $0$ to $7$. At the start all moths sit on lamp $0$. After one beat they are on the lamps $1$ and $7$, after two beats on $0$, $2$ and $6$. Each flight leads from an even lamp to an odd one, and back from an odd one to an even one. So after each beat at least half of the lamps are empty, and at least half of the moths are astray, for ever.

![Figure 5. Eight lamps without rest, after 10 beats and after 11. The moths are all on even lamps, and then all on odd ones.](figs/05-en.svg)

The plate shows it. The push with $1$ on the even lamps and $-1$ on the odd ones is turned into its opposite at each beat. Its eigenvalue is $-1$, which is as large in size as $1$, and so nothing shrinks. This plate is irreducible, for each lamp can be reached from each, but it is not primitive.

Now let half of them rest. Then each eigenvalue $\lambda$ becomes $\frac12+\frac12\lambda$, the mean of $1$ and $\lambda$. The $1$ stays $1$, and the $-1$ becomes $0$. The push that would have swung for ever is gone after a single beat. This works for each irreducible chain, and the steady state is the same as before. The chairman was right, and he was the only one not to be surprised. But rest has its price: the moths in the two halls, who settle well without it, would only become slower.

## Three cards

Now the cards. The professor took only three of them, A, B and C. Then there are six orders, and the "halls" are these orders. One shuffle is Oliver's: take the top card and put it back at the top, in the middle or at the bottom, each with the chance one third. After $k$ shuffles there are $3^k$ equally likely ways, and one can count where they end.

| Shuffles | ABC | ACB | BAC | BCA | CAB | CBA | Share astray |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 0 | 0 | 0 | $\frac56$ |
| 1 | 1 | 0 | 1 | 1 | 0 | 0 | $\frac12$ |
| 2 | 2 | 1 | 2 | 2 | 1 | 1 | $\frac16$ |
| 3 | 5 | 4 | 5 | 5 | 4 | 4 | $\frac1{18}$ |
| 4 | 14 | 13 | 14 | 14 | 13 | 13 | $\frac1{54}$ |

![Figure 6. The chances of the six orders after 0 to 3 shuffles. The line is one sixth.](figs/06-en.svg)

From the first shuffle on, the share astray shrinks by the factor $\frac13$, and this is the second eigenvalue. So three shuffles are not bad, for three cards.

And for $52$? The gap is $\frac1{26}$, which we take on trust, so near the end about $26$ shuffles leave a third of the share astray. But that does not say how long the beginning takes. For this, watch the card at the very bottom. It rises by one place each time a card is pushed in below it. Those below it lie there in each order with the same chance, since each was pushed in at any place. Once the bottom card has come to the top and is pushed in itself, all orders of the pack are equally likely.

At first only one of the $52$ places is below it, so it waits $52$ shuffles on average. Then two places are below it, and it waits $\frac{52}2$, then $\frac{52}3$, and so on:

$$52\left(1+\tfrac12+\tfrac13+\dots+\tfrac1{52}\right)\approx236$$

So a pack of $52$ needs about $236$ of Oliver's shuffles on average until it is mixed. After $441$ shuffles the chance that the bottom card is not yet through is less than $\frac1{100}$, and the share astray is then less than $\frac1{100}$ too.

Oliver had moved three cards at most. The professor went through the pack, and there were the other $49$, in the order in which the last game had left them.

## The road so far

![Figure 7. From a pack that looks mixed to a number that says when.](figs/07-en.svg)

::: {.verse}
**Minutes of the Committee**

| From even lamps to odd they went
|     And back again, all night.
| So many flaps, and all well meant,
|     But never was it right.
|
| The lazy ones, who sat about
|     As often as they flew,
| Were all the sooner evened out,
|     With nothing more to do.
:::

They played in the end, with three cards and four shuffles, and Oliver lost to the moth on the lamp shade, or so he says. Alice put the three cards in her pocket. Three cards, a ring of eight lamps, a plate with four numbers: nothing in this hall had been larger than that. How much of it would fit on a kitchen table at home?

## The mathematical secret

> **The rate of a Markov chain.** Let $P$ be a stochastic matrix (no entry is negative, each column has the sum 1) that is primitive, with the steady state $\mathbf q$. Let $\gamma$ be the largest size of an eigenvalue other than the simple eigenvalue 1. Then $\gamma<1$. With $\mathbf 1=(1,\dots,1)$ and $Q=P-\mathbf q\,\mathbf 1^{\mathsf T}$, for each start $\mathbf x$ with the sum 1 and no negative entry, and each $k\ge1$:
> $$P^k\mathbf x-\mathbf q=Q^k\mathbf x\qquad\lim_{k\to\infty}\lVert Q^k\rVert^{1/k}=\gamma$$
>
> **Spectral gap.** The number $1-\gamma$. In the long run about $\frac1{1-\gamma}$ steps, or fewer, divide the distance to $\mathbf q$ by $e$, since $\gamma\le e^{-(1-\gamma)}$.
>
> **Laziness.** If $P$ is only irreducible, it still has exactly one steady state, but $P^k\mathbf x$ need not go to it. For $\frac12(I+P)$ it does, and the steady state is the same.

How to read the signs: $\mathbf q\,\mathbf 1^{\mathsf T}$ is the matrix in which each column is $\mathbf q$. It turns each start with the sum 1 into $\mathbf q$ at once, so $Q$ is what $P$ does apart from that. The bars are any norm of matrices that belongs to a ruler for pushes.

Why is $P^k=\mathbf q\,\mathbf 1^{\mathsf T}+Q^k$? Because $P\mathbf q=\mathbf q$ and $\mathbf 1^{\mathsf T}P=\mathbf 1^{\mathsf T}$, the products of $\mathbf q\,\mathbf 1^{\mathsf T}$ and $Q$ are $0$ in both orders, and nothing mixes. The eigenvalues of $Q$ are those of $P$, with one $1$ replaced by $0$. So its spectral radius is $\gamma$, and Gelfand's formula of tale 13.2 gives the limit. If $P$ has no basis of eigenvectors, the difference can shrink more slowly than $\gamma^k$ for a while, but not more slowly than $(\gamma+\varepsilon)^k$ times a constant, for each $\varepsilon>0$. And $\frac12(I+P)$ is primitive because a moth that may rest can arrive at each lamp at any later beat too.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Steady state | As many moths fly left as right | Know where it ends |
| Second eigenvalue | 0.7 of the share astray is left after each night | Know how fast it ends |
| Spectral gap | A flat wave on a long ring | Estimate how long to wait |
| The share astray | Moths that would have to move | Say what "mixed enough" means |
| Laziness | The Committee for Doing Nothing | Stop a chain that takes turns |
| Shuffling | The bottom card on its way to the top | Decide when one may deal |

## Think about it

1. In two other halls half of the moths on the left fly away each night, and a quarter of those on the right. Find the steady state and the second eigenvalue. After how many nights is less than one thousandth of the first difference left?
2. Four lamps hang in a ring, and half of the moths rest at each beat. What is $\gamma$? What goes wrong if none rest?
3. A pack has 10 cards, and Oliver shuffles in his way. What is the second eigenvalue, and how many shuffles divide the share astray by about $2.7$ in the long run? How many does it take on average until the bottom card has come up and is pushed in?

::: {.answers}
**Answers.** 1. The steady state is $\left(\frac13,\frac23\right)$, for then one sixth flies in each direction. The plate has the columns $\frac12$, $\frac12$ and $\frac14$, $\frac34$, and it turns $(1,-1)$ into $\frac14(1,-1)$. Since $4^5=1024$, five nights are enough. 2. $\gamma=\frac12+\frac12\cos\frac{2\pi}4=\frac12$. Without rest all moths are on even lamps and then on odd ones, and it never settles. 3. It is $\frac8{10}$. The gap is $\frac15$, so about 5 shuffles. The bottom card needs $10\left(1+\frac12+\dots+\frac1{10}\right)\approx29$ on average.
:::

## History notes

**Seven times.** Persi Diaconis ran away from home at the age of 14 to go on the road with a master of sleight of hand, and became a professional magician. At 24 he began to take college classes, to learn how to calculate the chances in gambling games. In 1992 he and Dave Bayer proved that it takes about seven ordinary riffle shuffles, in which the two halves of the pack run into each other, to mix a deck. Another way of mixing is to push the cards round on a table with both hands. How long that takes nobody knew when this was written in 2015.

*Source: Erica Klarreich, "For Persi Diaconis' Next Magic Trick", Quanta Magazine, 14 April 2015.*

**Chains without a use.** Andrei Markov developed the theory of his chains as a purely mathematical work, without considering physical applications. He did apply it to chains with two states, and these were not halls but letters: vowels and consonants in literary texts, for he was interested in poetry. In 1923 Norbert Wiener became the first to treat a continuous Markov process rigorously, and in the 1930s Andrei Kolmogorov laid the foundation of a general theory.

*Source: J. J. O'Connor and E. F. Robertson, "Andrei Andreyevich Markov", MacTutor History of Mathematics, University of St Andrews.*
