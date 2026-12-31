---
title: Any Time between Eight and Nine
form: 2
quote: "I sing when I sing. People who want to know more should learn to like cold tea."
by: "The copper kettle, a little after eight"
---

The tea mistress had been asked so often when the kettle would sing that she had painted the answer on the wall above the stove: ANY TIME BETWEEN EIGHT AND NINE. The kettle was made of copper and older than the tea house. Each evening at eight it went on the fire. Some evenings it sang before she had found the lid, and some evenings the gong of nine o'clock was the only thing that came after it. She had watched it for years, and it liked no moment better than another. In the town of fog nobody thought less of her for this answer. It was exact about the one thing that was known.

That evening there were forty cups to wash, and so there was a bet. Each of the three guests could choose ten minutes of the hour. If the kettle sang in somebody's ten minutes, this person was free, and the others washed.

Oliver took the five minutes before half past eight and the five minutes after it. Half past eight is the middle of the hour, and the tea mistress had told him that it was also the average of all her evenings. Alice took the time from 8:05 to 8:15. Professor Abel asked politely whether his ten minutes had to hang together. They did not have to, and he took five pieces of two minutes each and strewed them over the hour like raisins.

![Figure 1. Three ways to choose ten minutes between eight and nine. Who has the best chance?](figs/01-en.svg)

## Six hundred evenings

The tea mistress wrote down every evening when the kettle sang. What should such a list look like if all moments are alike? Cut the hour into six pieces of ten minutes. No piece is preferred, so of 600 evenings about 100 belong to each. A real list is not so tidy. (For this page a computer made the list, with random numbers from the start number 3. Another start gives another list.)

| Ten minutes from | 8:00 | 8:10 | 8:20 | 8:30 | 8:40 | 8:50 |
|---|---:|---:|---:|---:|---:|---:|
| All moments alike | 100 | 100 | 100 | 100 | 100 | 100 |
| In the list | 88 | 103 | 103 | 103 | 106 | 97 |

Now look at the bet. Oliver has 10 of the 60 minutes, and so has Alice. The professor has 2 minutes of 60 in each piece. His pieces do not overlap, so their chances add up, and five times $\frac2{60}$ is $\frac{10}{60}$ too. All three have the chance $\frac16$, which is 100 evenings of 600. In the list Oliver would have won 97 times, Alice 96 times and the professor 100 times.

So what is the average good for? Imagine the 600 moments as small equal weights on a rod that is one hour long. They lie everywhere, and the rod balances in the middle. This is the average, or mean. But the place where a rod balances need not be the place where most of the weights are.

![Figure 2. The 600 evenings of the list as weights on a rod. The rod balances near the middle, and no part of it is much fuller than the others.](figs/02-en.svg)

The middle is good for something else. Suppose somebody must name one single moment and pays a penny for each minute by which it is wrong. If one names half past eight, the misses run from 0 to 30 minutes, all alike, and the average is 15. If one names eight o'clock, they run from 0 to 60, and the average is 30. For this game the middle is the best choice of all. Whoever moves the guess away from the middle goes farther from more than half of the moments, and comes nearer to fewer than half.

::: {.verse}
**The Kettle's Answer**

| The kettle sat upon the fire
|     And let the people guess.
| "The middle!" cried the boy with pride.
|     "The average is my guess."
|
| It sang at seven minutes past,
|     It sang at ten to nine,
| It sang at half past eight for once,
|     And Oliver felt fine.
|
| "What has the middle," asked the spout,
|     "That five past hasn't got?
| Each minute puts one ticket in,
|     And I draw from the pot."
:::

## The butter on the hour

How does one draw this? Not with a bar on each moment. A single moment has no length, so the kettle sings at exactly half past eight, to the last split second, with the chance 0. The same is true of each other moment, and all the same it sings at one of them. This is like bread and butter: a single point of the slice carries no butter, and each piece carries some, even a short one. So one asks for the chance of a piece.

Take the whole chance, which is 1, and spread it over the hour like butter on a slice of bread. All moments are alike, so the butter is equally thick everywhere. How thick? Thickness times length must be 1. The slice is 60 minutes long, so the thickness is $\frac1{60}$ for each minute. This thickness is called the **density**, and the chance of a piece of time is the butter on it, an area:

$$\text{from 8:10 to 8:25}\qquad 15\cdot\frac1{60}=\frac14.$$

The tea mistress also had a small kettle for single guests. It was ready at some moment of the first quarter of an hour, and there too all moments were alike. Count in hours now. The slice of the copper kettle is $1$ long and $1$ thick. The small slice is only $0.25$ long, and to carry all the butter it must be $4$ thick, because $4\cdot0.25=1$. So a thickness may be larger than 1, and a chance never.

![Figure 3. The same butter on two slices. Both are drawn with the same scale and counted in hours. The height is a thickness, and the area is the chance. Both areas are 1.](figs/03-en.svg)

A chance number with such a flat density on the piece from $a$ to $b$ has the **uniform distribution** on it. One writes $X\sim\mathrm{Unif}(a,b)$ and reads "X is uniform from a to b". The density is $\frac1{b-a}$ between $a$ and $b$ and $0$ outside. If $X$ is the number of minutes after eight, then $X\sim\mathrm{Unif}(0,60)$, and for each piece from $c$ to $d$ inside the hour

$$\mathbb P(c\le X\le d)=\frac{d-c}{60}.$$

One can also ask how likely it is that the kettle has sung by a certain time. At eight the answer is 0, at a quarter past eight $\frac14$, at nine 1. This curve, the distribution function of Chapter 3, is a straight ramp: after $x$ minutes it is at $\frac x{60}$.

![Figure 4. How likely it is that the kettle has already sung. The ramp climbs from 0 at eight to 1 at nine.](figs/04-en.svg)

How far from the middle does the kettle sing? Chapter 4 measures this with the squares of the distances. The distances run from 0 to 30 minutes, all alike. What is the mean of such squares? Try ten distances, $0.5$, $1.5$ and so on up to $9.5$: the mean of their squares is $33.25$, nearly a third of $10^2$. With finer steps it comes as near as one likes to a third of the largest square. So here the mean of the squares is $\frac13\cdot30^2=300$, and the root of it is about $17.3$ minutes. This is the **standard deviation**, and for each uniform distribution it is about $0.29$ of the whole length.

## A wet guest at half past eight

At half past eight the door opened, and a guest came in out of the fog. He put his hat on the stove to dry. The kettle had not sung yet. How long would he have to wait?

Of 600 evenings, about 300 are over at half past eight: the kettle has sung. Cross them out. The other 300 have not moved. They lie over the second half of the hour as evenly as before. So for the guest all moments that are left are again alike, and his wait is uniform from 0 to 30 minutes. But the slice has become shorter, and the same 100 evenings in the next ten minutes are now 100 of 300.

| The kettle is still silent at | Evenings left of 600 | It sings within ten minutes | Average wait from now |
|---|---:|---:|---:|
| 8:00 | 600 | 1/6 | 30 minutes |
| 8:20 | 400 | 1/4 | 20 minutes |
| 8:30 | 300 | 1/3 | 15 minutes |
| 8:40 | 200 | 1/2 | 10 minutes |
| 8:50 | 100 | 1 | 5 minutes |

In the list 306 evenings were left at half past eight, and on 103 of them the kettle sang within ten minutes. That is about a third.

![Figure 5. The evenings on which the kettle is silent until half past eight. They stay where they were, and there are fewer of them.](figs/05-en.svg)

So this kettle has a memory of a kind. Each silent minute counts, because the gong at nine does not move.

## Stretch, move, square

If one moves all moments by the same time, or multiplies all of them by the same number, then pieces of equal length stay pieces of equal length, and all of them keep their chance. So one uniform number $U$ between 0 and 1 is enough for every slice: $a+(b-a)U$ is uniform from $a$ to $b$. For the kettle this is $60\,U$.

With the honey cake it was different. It was square, and its side was anything from 0 to 10 centimetres, all lengths alike, as the honey allowed. So the largest cake had 100 square centimetres. Oliver concluded that all areas from 0 to 100 were alike too, and that he would get less than 25 only one time in four.

But a cake has less than 25 square centimetres when its side is shorter than 5, and this happens one time in two.

| Side | Area | Chance |
|---|---|---:|
| 0 to 5 cm | 0 to 25 cm² | 0.50 |
| 5 to 7.07 cm | 25 to 50 cm² | 0.21 |
| 7.07 to 8.66 cm | 50 to 75 cm² | 0.16 |
| 8.66 to 10 cm | 75 to 100 cm² | 0.13 |

From side 1 to side 2 the area grows by 3, and from side 9 to side 10 by 19. So the small areas crowd together and the large ones stand far apart. The average area is 33.3 and not 50, a third of the largest again.

![Figure 6. Ten cakes with sides of 1 to 10 centimetres. The sides stand at equal steps, and their areas do not.](figs/06-en.svg)

On a line without an end there is no uniform distribution at all. "Your letter will come on some day from tomorrow on, and all days are alike," the postman once said, and he thought that this was only a longer hour. Give each day the chance $\frac1{1000}$. Then the first 1001 days together have more than 1. Any other chance above 0 meets the same trouble after enough days. Give each day the chance 0, and all days together have 0, and the letter never comes.

## Where one meets it

| What | From where to where | Why all values are alike |
|---|---|---|
| The error of a scale that shows whole grams | $-0.5$ to $0.5$ gram | The weight does not care where the marks are |
| The wait for a tram that comes exactly every ten minutes | 0 to 10 minutes | The passenger did not look at the timetable |
| The direction of a spun bottle | 0 to 360 degrees | The floor is level |

In each row the last column is an assumption. Whoever looks at the timetable does not wait uniformly, and on a sloping floor the bottle has a favourite direction.

## The road so far

![Figure 7. From a painted wall to the number U.](figs/07-en.svg)

::: {.verse}
**An Hour of the Kettle**

| Ten minutes here, ten minutes there,
|     Or ten in bits and crumbs,
| Are each a sixth. No one can swear
|     To when the music comes.
|
| When half the hour is gone, and yet
|     The kettle makes no sound,
| The minutes that are left will get
|     The chance that's going round.
|
| Stretch out the hour or move its start,
|     And all stay just as fair.
| But square them, and they crowd one part
|     And leave the others bare.
:::

The kettle sang at 8:33. Oliver was free, and he said that he had known it, because of the average. This happens to a wrong reason one evening in six. Alice washed, and the professor dried.

From the sink one could see the lamp over the front door. It had burned for a year, and nobody had told it anything about nine o'clock. How long does one wait for something that has no gong?

## The mathematical secret

> **Uniform distribution:** $X\sim\mathrm{Unif}(a,b)$ with $a < b$ has the density $\frac1{b-a}$ on the interval from $a$ to $b$ and $0$ outside. For $a\le c\le d\le b$ the chance is $\mathbb P(c\le X\le d)=\frac{d-c}{b-a}$.
>
> **Mean and variance:** $\mathbb E[X]=\frac{a+b}2$, and $\operatorname{Var}(X)=\frac{(b-a)^2}{12}$. The standard deviation is $\frac{b-a}{\sqrt{12}}\approx0.29\,(b-a)$.
>
> **If nothing has happened before $c$:** given $X>c$, with $a\le c < b$, the number $X$ is uniform from $c$ to $b$.
>
> **One for all:** if $U\sim\mathrm{Unif}(0,1)$, then $a+(b-a)U\sim\mathrm{Unif}(a,b)$. But $\mathbb P(U^2\le y)=\sqrt y$ for $0\le y\le1$, so $U^2$ is not uniform.

Read $\mathbb E[X]$ as "the mean of X" and $\operatorname{Var}(X)$ as "the variance of X". The variance is the mean of the squares of the distances from the mean. Half of the length is the largest distance, so it is $\frac13\bigl(\frac{b-a}2\bigr)^2$, and that is the 12 in the box. The ends $a$ and $b$ may belong to the interval or not, because a single point has the chance 0.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| All moments alike | Ten minutes in one piece or like raisins | Find a chance by measuring a length |
| Density | Butter on a slice of bread | Tell a thickness from a chance |
| The mean | A rod that balances in the middle | Guess one moment and be wrong by little |
| The rest is uniform again | A wet guest at half past eight | Update a wait that has an end |
| $a+(b-a)U$ | One slice, stretched and moved | Make each uniform number from one |
| $U^2$ is not uniform | Small honey cakes in a crowd | Be careful with curved changes |

## Think about it

1. Someone chooses the time from 8:55 to 9:05. What is the chance to win the bet with it?
2. The tea mistress says that the kettle has sung before half past eight, but not when. What is the chance that it sang in Alice's ten minutes, from 8:05 to 8:15?
3. A round cake has a radius that is uniform from 0 to 10 centimetres. How often does it have less than a quarter of the largest area?

::: {.answers}
**Answers.** 1. It is $\frac5{60}$, one in twelve. After nine there is no butter. 2. It is $\frac{10}{30}$, one in three. The same rule holds from the other side: the evenings that are left are spread evenly over the first half. 3. One time in two. The area goes with the square of the radius, so a quarter of the area belongs to half of the radius, as with the square cake.
:::

## History notes

**An index that only lost.** About 1982 the stock exchange of Vancouver started a new index at $1000.000$. It was calculated again after each transaction. Twenty-two months later it stood at $520$, and the correct value was $1098.892$. The numbers after the third decimal place had been cut off and not rounded. Rounding makes errors on both sides of 0. Cutting off makes errors from 0 to $0.001$, always on the same side. If they are uniform there, one step loses $0.0005$ on average, and by our own sum it takes about 1.2 million steps to lose as much as this.

*Source: "Disasters due to rounding error", a page of T. Arbogast at the University of Texas at Austin, which names The Wall Street Journal of 8 November 1983.*

**The word uniform.** In a textbook of 1937, James Victor Uspensky called a distribution uniform "if probabilities attached to two equal intervals are equal". That is the bet of this tale. Before that, one said "rectangular distribution" more often, after the shape of the picture.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", entry "uniform distribution", MacTutor.*
