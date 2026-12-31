---
title: One Definition for Both
form: 2
quote: "My lamps are good for ten hours. What they do with the ten hours is between them and the dark."
by: "The lamp maker"
---

The lamp maker had set out a hundred of his lamps on the floor of the office, in rows, so that Mr Edmund had to reach his own desk on tiptoe. He wanted to lend them out by the evening. A customer pays in the afternoon, and 1 penny for each hour of light is a decent price. But the customer pays before anybody knows how long this lamp will burn. So the lamp maker needed a mean.

What can happen was written in his book. Of a hundred lamps, 20 do not light, and their time is exactly 0 hours. Another 30 burn until the oil is gone, exactly 10 hours. The other 50 go out somewhere between, and no moment is preferred: in each of the ten hours the same share of them goes out, and in each half of an hour half of that share. We take the lamp of tonight as one of these hundred, drawn with closed eyes.

![Figure 1. The hundred lamps, sorted by their time. Each thin line is one lamp, and its length is the time for which it burns.](figs/01-en.svg)

"Zero, somewhere in the middle, or ten," said Oliver. "The middle is five."

But this counts three cases as if they weighed the same, and they do not. The full lamps are more than the dark ones, and they pull the mean to their side.

## A number that belongs nowhere

Mr Edmund laid his two cards beside each other. The first card says: hang a weight on a hook at each value. For the dark lamps he can do it, 20 at the mark 0, and for the full lamps, 30 at the mark 10. But the 50 lamps between have no hook, because no single moment has a weight.

The second card says: take a board and saw it into strips. For the 50 lamps he can do it, for they make a flat board from 0 to 10. But the dark lamps do not fit into a board. A fifth of all lamps sits on one single point. However narrow a strip at 0 may be, it would have to hold at least 20 lamps. Make the board there as thick as you like, say so thick that one hour would hold 100 lamps. Then a strip of one hundredth of an hour holds 1 lamp, and a strip half as wide holds half a lamp. No finite thickness is enough.

![Figure 2. Two weights on hooks and a flat board between them. Each card has a place for a part of the lamps only.](figs/02-en.svg)

Alice did what most of us would do. She took the board for one weight of 50, hung it from its middle at 5, and added:

$$\frac{20\cdot0+50\cdot5+30\cdot10}{100}=5.5$$

It looks sensible, and it is in fact right. But Mr Edmund does not sign a thing because it looks sensible. The first card speaks of hooks and the second of boards, and neither says that one may put them together. "And tomorrow," he said, "somebody will bring me a thing for which I have no card at all."

What he needed was one instruction for all numbers of chance. It was in his waistcoat pocket.

## A watch that pays for finished hours only

Mr Edmund's watch has one hand, and the hand jumps from hour to hour. At seven minutes to four it shows three, for an hour that is not finished has not happened. By this watch he has never been late in his life. Whatever the time may be, the watch shows no more than that.

Now he used it to time the lamps. A lamp that goes out after 3 hours and 40 minutes gets a 3. Whatever a lamp does, the watch can only say one of the numbers 0, 1, 2 and so on up to 10. These are eleven values, and eleven values are eleven hooks!

| The watch shows | 0 | each of 1 to 9 | 10 |
|---|---|---|---|
| Lamps of 100 | $20+5=25$ | 5 | 30 |

At 0 there are the 20 dark lamps and the 5 that go out in the first hour. In each later hour 5 lamps go out. The 30 full lamps have finished their tenth hour. So the mean of what the watch shows is a sum of 4.1:

$$\frac{25\cdot0+5\,(1+2+\cdots+9)+30\cdot10}{100}=\frac{225+300}{100}=5.25$$

This is too low, as each lamp was cut down to a full hour. But no lamp has lost a whole hour, so the true mean is not more than 1 above it. A watch that jumps every half hour is better. It shows all the full hours too, and some lamps get a half more, but none gets less. Then come the watches for quarters and for eighths of an hour.

![Figure 3. The fifteen lamps that go out between 3 and 6 hours, as two watches see them. Orange is the time that the watch leaves out. With half hours there is about half as much of it.](figs/03-en.svg)

| The watch jumps every | Mean of what it shows | Missing to 5.5 |
|---|---:|---:|
| 1 hour | 5.25 | 0.25 |
| $\frac12$ hour | 5.375 | 0.125 |
| $\frac14$ hour | 5.4375 | 0.0625 |
| $\frac18$ hour | 5.46875 | 0.03125 |

The last column has a reason. The dark lamps and the full lamps lose nothing. Only the 50 others lose something. They go out anywhere between two marks, so on average each loses half a jump. And since they are half of all lamps, the mean loses a quarter of a jump. The jumps become as short as we like, and so the means climb to $5.5$, come as close to it as we like, and never pass it.

There was no need to ask whether a lamp belongs to the hooks or to the board. **The watch turns all the lamps, of both kinds, into one finite table.**

::: {.verse}
**Mr Edmund's Watch**

| My watch has one hand, and it moves with a jump.
| It stands on an hour like a frog on a stump.
| At seven to four it is showing you three:
| An hour not yet over is nothing to me.
|
| The next has more marks, and it never shows less.
| The next has still more, and it makes a good guess.
| They climb, and they climb, and the truth is the line
| That none of them crosses, the coarse or the fine.
:::

## More marks, and a last mark

One thing is still missing. Lamps stop after 10 hours, but a letter in the post can take any time at all, and a watch with infinitely many marks would again need infinitely many hooks. So each watch gets a last mark. If a time is longer than that, the watch shows the last mark and gives up.

The first watch has jumps of $\frac12$ hour and gives up at 1. The second has jumps of $\frac14$ and gives up at 2. The third has jumps of $\frac18$ and gives up at 3. And so on: every new watch has jumps half as long, and it holds out one hour longer. Let us follow one lamp that burns for exactly $1.7$ hours.

| Watch | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Jump | $\frac12$ | $\frac14$ | $\frac18$ | $\frac1{16}$ |
| Gives up at | 1 | 2 | 3 | 4 |
| Shows for 1.7 hours | 1 | 1.5 | 1.625 | 1.6875 |

![Figure 4. One lamp of 1.7 hours and the first four watches. Each watch shows the last mark that the lamp has reached.](figs/04-en.svg)

At first the watch gives up too early. After that only the jump is missing, and it shrinks to nothing. This happens with each finite time. So whatever the random variable $X\ge0$ is, every watch has a finite table and a mean from 4.1. These means never go down. Then there are only two cases (N1, the volume on calculus, proves it): either they climb towards one number, their **limit**, or they grow beyond every number. Mr Edmund wrote it on a new card: **the mean of $X$ is the limit of the means of the watches.** In the second case we say that it is infinite.

Is this a third kind of mean, beside the two that we had? No. For a number on hooks it gives the sum of 4.1. For a board it gives the integral of 4.2, where Alice also rounded down and then took thinner strips. We take both facts on trust. The proofs are in N6, the volume on measure.

The lamp maker had an objection. His own clock came from a ship, and it divides each hour in thirds, and each third in thirds again. Would he not get another mean? His clock says $5.25$, then $5.417$, $5.472$ and $5.491$. Again a quarter of a jump is missing each time, and so it climbs to $5.5$ as well. Any other family of watches gives the same mean too, if three things are true: no watch shows too much, no watch shows less than the one before it, and each time is reached as closely as we like. This proof is also in N6.

![Figure 5. Two families of watches, one with halves and one with thirds. Both climb to 5.5, and neither passes it.](figs/05-en.svg)

## When the number can go below zero

The rule was made for numbers that are not below 0. But Oliver had already started a bet. For each hour above five he would get a penny from the lamp maker, and for each hour below five he would pay one. Here "never too much" is confused: is a loss of $1.7$ pennies cut down to a loss of 1 or to a loss of 2?

So Mr Edmund never puts gains and losses on one page. He keeps two books. In one book stands the gain, or 0 if there was none. In the other stands the size of the loss, or 0 if there was none. Both books hold numbers that are not below 0, and each has its mean.

* **Gains.** The 30 full lamps bring 5 pennies each. Of the 50 lamps between, 25 go out after the fifth hour, and they bring $2.5$ on average. Together this is $150+62.5=212.5$ pennies for a hundred lamps, or $2.125$ for each.
* **Losses.** The 20 dark lamps cost 5 pennies each, and the other 25 lamps cost $2.5$ on average. Together this is $100+62.5=162.5$, or $1.625$ for each.

The mean of the bet is gains minus losses, $2.125-1.625=0.5$. This fits with the lamps, for $5.5$ is half an hour more than five.

![Figure 6. Two books for one bet. Each lamp stands in one of them only, with the hours by which it is above or below five.](figs/06-en.svg)

And now the wall of 4.2 has its place on the card too. There the right half alone had a pull beyond every number, and the left half too. In both books the mean is infinite, and infinite minus infinite is not a number. One could make 0 of it, or 7, only by the order in which one counts. So the card has one condition: **both books must have a finite mean.** If not, Mr Edmund does not subtract, and there is no mean.

## The road so far

![Figure 7. The way from a number of both kinds to one card.](figs/07-en.svg)

The new card went into the frame, and the two old ones stayed in the drawer. They are still the quick way to calculate when a number is of one kind.

The lamp maker paid his fee in light, and that evening his hundred lamps, or those that felt like it, stood in the garden at a party with fifty guests. At the door a boy had taken fifty hats. He had put them on one large heap, and he had no tickets. How many guests will go home under their own hat? The watch does not help here, for this number is a whole number already. What is missing is the table. There are more ways to hand back fifty hats than anybody can write down. Can one find a mean without it?

## The mathematical secret

> **For a random variable $X\ge0$.** Watch number $n$ rounds $X$ down to a multiple of $\frac1{2^n}$, and shows $n$ if this is more than $n$. Call the result $X_n$. It has finitely many values, and
>
> $$\mathbb{E}[X]=\lim_{n\to\infty}\mathbb{E}[X_n]$$
>
> which is a number or $\infty$. This is the mean (the expected value) of $X$.
>
> **For every $X$.** The book of gains is $X^+=\max(X,0)$, and the book of losses is $X^-=\max(-X,0)$. If both have a finite mean, $X$ is called **integrable**, and
>
> $$\mathbb{E}[X]=\mathbb{E}[X^+]-\mathbb{E}[X^-]$$
>
> **It agrees with the old means:** with hooks it is the sum of value times chance, and with a density $f$ it is $\int_{-\infty}^{\infty}x\,f(x)\,dx$.

The sign $\lim$ is read "limit": the number that the terms come as close to as we like, and stay close to. And $\max(a,b)$ is the larger of the two numbers $a$ and $b$. For a loss of $1.7$ we have $X=-1.7$, so $X^+=\max(-1.7,0)=0$ and $X^-=\max(1.7,0)=1.7$. The watches use nothing except chances such as "between 3 and 4 hours". So the mean depends only on these chances, that is, on the distribution. In other books the same number is written $\int_\Omega X\,d\mathbb{P}$: an integral over all cases, each with its weight. The letter $\Omega$ stands for the set of all cases, in our story the hundred lamps.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A number of both kinds | Two weights and a board on one rod | Waiting times that can be exactly 0 |
| Round down, then make the jumps shorter | A watch that pays for finished hours only | Give every number that is not below 0 a mean |
| The kind of watch does not matter | Halves and thirds climb to 5.5 | Choose the steps that are easy to calculate |
| Gains and losses apart | Two books, both finite | Know when one may subtract |

## Think about it

1. At a bus stop a bus is already there half of the time, and you wait 0 minutes. Otherwise you wait any time between 0 and 10 minutes, all moments alike. What is the mean waiting time? What does a watch that shows only full minutes make of it?
2. Why must the watches round down to finer and finer marks *and* move the last mark? What goes wrong if the last mark always stays at 1?
3. In a game the book of gains has the mean 3, and the book of losses has an infinite mean. Is the game integrable?

::: {.answers}
**Answers.** 1. $\frac12\cdot0+\frac12\cdot5=2.5$ minutes. The watch loses half a minute on average in the second case, and nothing in the first, so it says $2.25$. 2. Then every time above 1 is shown as 1, however fine the marks are. The means climb to the mean of "$X$, but at most 1", and this is too small when $X$ is above 1 with a positive chance. 3. No. Both books must have a finite mean. Nobody can name a finite fair price for this game.
:::

## History notes

**An integral for everything that has a weight.** Henri Lebesgue described his new integral in a short paper that appeared in the *Comptes Rendus*, the reports of the Academy of Sciences in Paris, on 29 April 1901. At that time he was teaching at a school, the Lycée Centrale in Nancy. The full theory became his doctoral dissertation, *Intégrale, longueur, aire* ("Integral, length, area"), which he presented in Paris in 1902. It was printed in the same year and has 130 pages. In 1933 Andrey Kolmogorov built the whole theory of probability from a few axioms in his book *Grundbegriffe der Wahrscheinlichkeitsrechnung* ("Basic concepts of probability"). MacTutor compares the way he did it with Euclid's treatment of geometry.

*Source: MacTutor, University of St Andrews: "Henri Léon Lebesgue" and "Andrey Nikolaevich Kolmogorov".*
