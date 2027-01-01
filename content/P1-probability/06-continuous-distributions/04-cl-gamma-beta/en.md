---
title: Until the Fifth Guest
form: 2
quote: "The first four of you are welcome. The fifth is hot water."
by: "A sign beside the big pot"
---

The big pot of the tea house has a rule of its own: it goes on the fire when the fifth guest of the morning has sat down. Alice, Oliver and Professor Abel did not count as guests, since they had been paying with washing-up for days. So they stood beside the cold stove and looked at five empty chairs.

In the morning ten guests come in an hour on average, one in six minutes. Oliver did the sum on his fingers. Five times six is thirty, so the fifth guest comes after thirty minutes, and one can put the wood in at twenty-five past.

![Figure 1. Five chairs for five guests, and a pot that waits for the last of them.](figs/01-en.svg)

## Count the guests, not the minutes

What do we assume? The guests come singly and by chance, one does not know of the other, and no minute is better than another. Then the wait for the first guest is the law of the lamp, with the rate $\frac16$ for each minute: he is still missing after $t$ minutes with the chance $e^{-t/6}$. The waits from each guest to the next are of the same kind, and they are independent.

The fifth guest is harder to catch, because one would have to follow five waits at once. But there is a trick. Do not watch the door, count the chairs. The fifth guest comes later than half past eight exactly if at half past eight at most four chairs are taken. The door opens at eight, so that is after 30 minutes. In this time 5 guests come on average, and for counts of chance arrivals Chapter 5 has the Poisson distribution:

$$\mathbb P(k\text{ guests})=e^{-5}\,\frac{5^k}{k!}.$$

Here $k!$ is the product $1\cdot2\cdots k$, and $0!=1$.

| Guests after 30 minutes | 0 | 1 | 2 | 3 | 4 | together |
|---|---:|---:|---:|---:|---:|---:|
| Chance | 0.007 | 0.034 | 0.084 | 0.140 | 0.175 | 0.440 |

So on 440 mornings of 1000 the pot is still cold after half an hour, and on the other 560 it is on the fire. For other times one puts $\frac t6$ in the place of the 5 and adds five numbers again.

| Minutes | 0 | 12 | 24 | 30 | 42 | 48 | 60 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Mornings of 1000 with a cold pot | 1000 | 947 | 629 | 440 | 173 | 100 | 29 |

The sum of $r$ independent exponential waits with the same rate $\lambda$ has a name of its own, the **gamma distribution**, written $\mathrm{Gamma}(r,\lambda)$. Our wait $T_5$ is $\mathrm{Gamma}(5,\frac16)$. For $r=1$ it is the lamp.

::: {.verse}
**Five Chairs**

| The first chair waited, and there came
|     A lady with a hat.
| The second waited just the same
|     And did not know of that.
|
| Five waits there were, some short, some long.
|     The pot looked cold and glum.
| It does not start its morning song
|     Until all five have come.
:::

## A curve with a belly

How thick is the chance around the time $t$? The fifth guest comes in a thin slice of time just after $t$ if two things happen: exactly four guests came before $t$, and one comes in the slice. The first has the chance $e^{-t/6}\,\frac{(t/6)^4}{4!}$. The second has the density $\frac16$ for each minute, whatever happened before. So the density of $T_5$ is

$$\frac16\cdot\frac{(t/6)^4}{4!}\,e^{-t/6}.$$

The lamp had its greatest thickness at the start. Here the density is 0 at the start, because nobody can be the fifth before four others have come. Then the power $t^4$ pushes the curve up, and later the falling $e^{-t/6}$ wins. Between them the curve has a belly.

Where is the highest place? In one short minute $t^4$ grows by about $\frac4t$ of itself, and $e^{-t/6}$ loses about $\frac16$ of itself. At $t=12$ the gain is $\frac4{12}$, more than $\frac16$, and the curve climbs. At $t=48$ it is only $\frac4{48}$, and the curve falls. Gain and loss are equal when $t$ is four times six. So the highest place is at 24 minutes, and not at 30.

![Figure 2. The waits for the first, the second, the fifth and the tenth guest. The first curve is the lamp, and it starts higher up than the picture reaches. The others start at 0 and have a belly.](figs/02-en.svg)

The more guests one waits for, the more even the belly becomes on both sides, and it begins to look like the hill of the teacups. Chapter 11 says why.

## Five waits in a row

Oliver's thirty minutes are the mean, and as a mean they are right: five waits of six minutes add up to 30. But how far from it is the fifth guest usually? A single wait has the standard deviation 6, as large as its mean. Is it 30 for five of them?

It is less. For independent waits the variances add, and not the standard deviations. A single wait has the variance $6^2=36$, five have $5\cdot36=180$, and the root of it is about $13.4$ minutes. A long wait and a short one partly cancel each other. In general the mean is $\frac r\lambda$ and the variance $\frac r{\lambda^2}$.

And does this wait forget, as the lamp does? It is made of five parts that forget. Suppose we hear that after 30 minutes the pot is still cold. How likely is it that it goes on the fire within the next 12? From the table: of 440 such mornings 173 still have a cold pot after 42 minutes, so 267 of 440, about $0.61$. In the first 12 minutes of a morning the chance was only $0.05$.

So this wait remembers. The memory does not sit in the door, which knows nothing. It sits in the chairs. After 30 minutes some of them are probably taken. If one looks into the room and sees four guests, then the past no longer matters, and one last forgetful wait is left. It ends within 12 minutes with the chance $1-e^{-2}\approx0.86$.

![Figure 3. The same twelve minutes at the start and after half an hour. The coloured areas are the chances that the fifth guest comes in them.](figs/03-en.svg)

## Nine guests on one day

Once a year everybody goes to the market on the other side of the river, and the tea house is open only from eight to four, with noon in the middle. This year nine guests came on that day. Suppose that each of them came at any moment of the day, all moments alike, and did not know of the others. When did the fifth of the nine come?

The fifth is the one in the middle, with four before and four after, and it is tempting to say that he comes at noon. But again one counts. He is there at ten o'clock if at least five of the nine came in the first quarter of the day, and this is a sum with binomial chances from Chapter 5.

| Hour | 8 to 9 | 9 to 10 | 10 to 11 | 11 to 12 | 12 to 1 | 1 to 2 | 2 to 3 | 3 to 4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| The fifth comes, of 1000 days | 2 | 46 | 168 | 283 | 283 | 168 | 46 | 2 |

He comes before noon with the chance $\frac12$, for noon is a mirror. And the four guests on each side hold him near the middle, but not very tightly: on about 43 days of 100 he is more than an hour away from it.

Now measure the day from 0 to 1, so that noon is $\frac12$. The density at the place $x$ is found as before. Somebody must come in the thin slice at $x$, four of the others before it and four after. There are 9 guests for the slice. Then one chooses the four early ones of the other 8, and the number of ways to choose 4 of 8 is $\binom84=70$. Together this makes $9\cdot70=630$, and the density is

$$630\,x^4(1-x)^4.$$

This is the **beta distribution** $\mathrm{Beta}(5,5)$. The two numbers in it are one more than the powers. In general the $k$-th of $n$ such guests has $k-1$ guests before and $n-k$ after, and its place on the day is $\mathrm{Beta}(k,\ n+1-k)$.

![Figure 4. Nine guests on the day from eight to four, and the curves for the first, the fifth and the last of them.](figs/04-en.svg)

The nine guests cut the day into ten pieces, and on average all ten are equally long. To see why, bend the day into a ring and sew the end to the beginning. Then the seam is a tenth point among nine others, and none of the ten points is special. So the fifth guest is at $\frac5{10}$ on average, and the first at $\frac1{10}$, 48 minutes after eight. The mean of $\mathrm{Beta}(a,b)$ is $\frac a{a+b}$.

## A curve for a share

There is a second use for these curves. Which share of the guests comes before noon? It is a number between 0 and 1, and it is another one on each day. The hill of the teacups does not fit well, because it goes on below 0 and above 1. The beta curves live exactly on this piece, and two numbers bend them into many shapes.

| Beta | Shape | What the days would be like |
|---|---|---|
| (1, 1) | flat | each share is as likely as any other |
| (5, 5) | hump | about half of the guests on most days |
| (2, 1) | slope | large shares are more likely |
| (½, ½) | bowl | on most days nearly all or nearly none |

![Figure 5. Four beta curves on the piece from 0 to 1, each with the area 1. The dark part of the slope holds the shares above one half.](figs/05-en.svg)

Suppose the tea mistress finds that her share follows $\mathrm{Beta}(2,1)$, with the density $2x$. On how many days do more than half of the guests come before noon? The shares below $\frac12$ belong to a triangle with the width $\frac12$ and the height $1$, and its area is $\frac14$. So it happens on three days of four. The mean share is $\frac2{2+1}$, two thirds.

The bowl has the powers $-\frac12$, and the factor in front of it needs numbers between the factorials. They come from the gamma function $\Gamma$ in the box below. With it the gamma law has a meaning for $r=\frac12$ too, and the next tale will need this.

## The road so far

![Figure 6. From five empty chairs to a curve for shares.](figs/06-en.svg)

::: {.verse}
**The Door and the Chairs**

| The door forgets how many came.
|     The five chairs know it well.
| They keep the number, not the name,
|     And that is all they tell.
|
| Nine guests came on the market day.
|     The fifth had, left and right,
| Four guests who would not let him stray
|     To morning or to night.
:::

This morning it took 34 minutes. The fifth guest hung up his coat, sat down, and the big pot went on the fire. Then he took a notebook out of his pocket. He came from the Office of Weights and Measures, he said, and he had heard of a house where the cups are filled by eye.

There would be a fine. It would not grow with the error, but with the square of the error. The tea mistress knows the hill of her errors. What becomes of a hill if one squares it?

## The mathematical secret

> **Gamma distribution:** for $r>0$ and the rate $\lambda>0$ the law $\mathrm{Gamma}(r,\lambda)$ has the density $\frac{\lambda^r}{\Gamma(r)}\,t^{r-1}e^{-\lambda t}$ for $t>0$. Its mean is $\frac r\lambda$ and its variance $\frac r{\lambda^2}$. For a whole number $r$ it is the law of the sum of $r$ independent waits $\mathrm{Exp}(\lambda)$.
>
> **Beta distribution:** for $a,b>0$ the law $\mathrm{Beta}(a,b)$ has the density $\frac{\Gamma(a+b)}{\Gamma(a)\Gamma(b)}\,x^{a-1}(1-x)^{b-1}$ for $0 < x < 1$. Its mean is $\frac a{a+b}$.
>
> **Order of the guests:** of $n$ independent uniform numbers between 0 and 1, the $k$-th smallest has the law $\mathrm{Beta}(k,\ n+1-k)$.
>
> **Gamma function:** $\Gamma(r)=\int_0^\infty x^{r-1}e^{-x}\,dx$, and $\Gamma(r)=(r-1)!$ for whole numbers $r\ge1$.

The sign $\int_0^\infty$ means the area under the curve from 0 on, without end. The factor in front of each density is there so that the area is 1. For the fifth of nine guests we found it by counting, $630=\frac{9!}{4!\,4!}$. This gives an integral as a present: the area under $x^4(1-x)^4$ from 0 to 1 is $\frac1{630}$. As with the lamp, some books write $\frac1\lambda$ in the place of the rate.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Gamma distribution | Five chairs, one after another | The wait for the $r$-th event |
| Count instead of wait | At most four chairs are taken | Turn a wait into a Poisson sum |
| The belly | Nobody is the fifth at the start | Know the curve from its start and its peak |
| The variances add | Five short waits partly cancel | Spread of a sum: $\sqrt5\cdot6$ and not $5\cdot6$ |
| The chairs remember | Four guests in the room | See what a wait remembers |
| Beta distribution | Nine guests, and four on each side of the fifth | Places in an order, and shares |

## Think about it

1. What is the chance that after 6 minutes fewer than two guests have come?
2. The tea mistress has a second pot, for the tenth guest. How long does she wait on average, and what is the standard deviation?
3. On the market day, what is the chance that the first of the nine guests came before ten o'clock?

::: {.answers}
**Answers.** 1. In 6 minutes one guest comes on average. The chance of no guest is $e^{-1}$, and of one guest also $e^{-1}$, together $2e^{-1}\approx0.74$. 2. The mean is $10\cdot6=60$ minutes. The variance is $10\cdot36=360$, so the standard deviation is about 19 minutes. For twice as many guests the wait is twice as long, but the standard deviation only grows from 13 to 19. 3. Each guest comes after ten with the chance $\frac34$. All nine do so with $\left(\frac34\right)^9\approx0.08$. So the answer is about $0.92$.
:::

## History notes

**The man who counted telephone calls.** Agner Krarup Erlang joined the Copenhagen Telephone Company in 1908. In 1909 he showed that telephone calls which come at random follow the Poisson distribution. In 1917 he published a formula for lost calls and waiting times, and telephone companies in many countries used it, among them the British Post Office. Sums of exponential waits, like the one of our pot, are often named after him.

*Source: J. J. O'Connor and E. F. Robertson, "Agner Krarup Erlang", MacTutor History of Mathematics.*

**A paper found after a death.** Thomas Bayes left an essay on chance among his papers. Richard Price found it and sent it to the Royal Society, and it was printed in 1764. Its problem leads to areas under the beta curve, and Bayes had to calculate such areas without a table. The name beta for this distribution was used by Corrado Gini in 1911.

*Source: "Thomas Bayes", MacTutor History of Mathematics, and J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (B)".*
