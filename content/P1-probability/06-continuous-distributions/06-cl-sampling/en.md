---
title: Which Curve Fits the Tea?
form: 2
quote: "I leave one visit in a thousand before I have come."
by: "A guest whom the normal law expects"
---

Nobody in the tea house is ever asked to go. The tea mistress only writes down how long each guest stayed, and she has done this for a thousand guests. She does it because of the gong. At nine all doors in the town are closed, because the old tiger from Chapter 1 takes his walk then. Whoever is still in the tea house then sleeps on the bench and needs a blanket.

On the evening with music thirty guests come at half past seven. A guest who stays longer than 90 minutes is still there at nine. On average a visit lasts 45 minutes, with a standard deviation of 15. Oliver thought that such a guest is so rare that one need not talk about him. Must there be a blanket in the house?

![Figure 1. The list, the clock at nine and the bench. How many blankets does the house need?](figs/01-en.svg)

## Four curves for one list

The inspector laid the list on the table and sorted the thousand visits into classes of 15 minutes. One draws them as bars, and the *area* of a bar is the share of its guests. Such a picture is called a **histogram**. A density has areas too, and so one can hold it beside the bars. (A computer made this list, with the start number 5.)

This chapter has four curves to try. Each of them can be set to the mean 45, and three of them also to the standard deviation 15. The flat one then runs from 19 to 71 minutes. The hill is $N(45,\,15^2)$. The gamma law has the mean $\frac r\lambda$ and the variance $\frac r{\lambda^2}$. If one divides the mean by the variance, $r$ drops out and $\lambda$ is left. Here the variance is $15^2=225$, so $\lambda=\frac{45}{225}=\frac15$, and from $\frac r\lambda=45$ comes $r=9$. For the lamp there is only one number to choose, and with the mean 45 its standard deviation is 45 as well.

| Minutes | 0 to 15 | 15 to 30 | 30 to 45 | 45 to 60 | 60 to 75 | 75 to 90 | over 90 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **The list** | **6** | **137** | **393** | **306** | **121** | **30** | **7** |
| Flat | 0 | 211 | 289 | 289 | 211 | 0 | 0 |
| Lamp | 283 | 203 | 146 | 104 | 75 | 54 | 135 |
| Hill | 23 | 136 | 341 | 341 | 136 | 21 | 1 |
| Gamma | 4 | 149 | 392 | 301 | 118 | 30 | 7 |

(All numbers are rounded, so a row can add up to 999 or 1001.) The flat curve knows no short and no long visits. The lamp says that most guests hardly sit down, because a lamp remembers nothing, not even that it has just begun. Both are out.

Two are left. The gamma curve is near the list in all classes. The hill is not bad either: it finds a middle, two sides and about the right width, and its largest miss is 52 guests of 1000. Oliver voted for the hill, because everybody knows the hill.

![Figure 2. The same bars four times. The flat curve and the lamp do not fit. The hill and the gamma curve do, at first sight. The seven guests over 90 minutes make a bar so low that one hardly sees it.](figs/02-en.svg)

There is a reason to like the gamma curve that has nothing to do with bars. With $r=9$ and $\lambda=\frac15$ it is the wait for the end of nine small things that last five minutes each on average: the greeting, the hat, the first cup, the weather, the second cup, and so on down to the search for the umbrella. That is only a story, but it can be true. The hill does something impossible: it gives the area $0.00135$ to visits shorter than 0 minutes.

::: {.verse}
**Two Curves**

| Two curves were laid along the tea,
|     And both lay smooth and near.
| How many late ones will there be?
|     The first said: Seven here.
|
| The other said: One guest, no more.
|     It also counted one
| Who took his coat and left before
|     His visit had begun.
:::

## The late hours

In the middle of the picture the two curves differ by a little. The blanket does not lie in the middle. It is about the guests beyond 90 minutes, and there the hill has the area $0.00135$ and the gamma curve $0.0071$. On the paper both look like nothing. But one of them is five times the other.

![Figure 3. The end of the two curves, drawn forty times as high. Beyond 90 minutes the gamma curve has five times the area of the hill.](figs/03-en.svg)

How many evenings with music have a late guest? Assume that the thirty visits are independent. None is late with the chance $0.99865^{30}$ under the hill and $0.9929^{30}$ under the gamma curve.

| | Hill | Gamma |
|---|---:|---:|
| One guest stays after nine | 0.00135 | 0.0071 |
| At least one of thirty | 0.04 | 0.19 |
| In words | one evening in 25 | about one evening in 5 |

By the hill the blanket can stay in the attic. By the gamma curve it is needed in every fifth week. The list takes sides: it has seven late guests in a thousand. If the hill were right, one would expect one or two of them. The chance of seven or more is a binomial sum as in Chapter 5, and it is only about 5 in 10,000.

So a curve that fits where most guests are can lie where few are, and nobody sees it from the middle. Whoever asks about a rare thing must look at the end of the curve. There the list is thin, and seven guests are few to judge by. So the gamma curve is not proved, it only fits better so far.

## Guests who were never there

Alice wanted to see such an evening, not only its chance. But the evening with music comes once a week, and she did not want to wait for twenty years. Can one make up guests who stay as long as real ones?

The tools for chance usually give only one kind of number: $U$, any number between 0 and 1, all alike. It is the kettle of Tale 6.1. (A computer calculates these numbers by a rule. They only behave like chance, and so they are called pseudo-random.) For the rest one needs the distribution function $F(t)$, the chance that a visit is over by the time $t$. It climbs from 0 to 1. Chapter 3 read this curve backwards, and this we do now:

$$T=F^{-1}(U).$$

The small $-1$ means here that $F$ is read backwards. It does not mean one divided by $F$. In words: take a height $U$, go across to the curve, and go down to the time $T$.

![Figure 4. Ten heights at equal distances, and the visits that belong to them. Where the curve is steep, the visits lie close together.](figs/04-en.svg)

In the picture the heights are $0.05,\,0.15,\dots,0.95$, and the visits are 23, 30, 34, 38, 42, 45, 49, 54, 60 and 72 minutes. Eight of the ten lie from 30 to 60, though no height was preferred. The curve is steep where the density is large, and a steep piece catches many heights.

Why is it right? The made-up visit is at most $t$ exactly when the height $U$ is at most $F(t)$. As $U$ is uniform, the chance of this is the length from 0 to $F(t)$, that is $F(t)$ itself. So the made-up guests have the law that we wanted.

For the lamp one can calculate the way back. From $1-e^{-\lambda T}=U$ comes $e^{-\lambda T}=1-U$, then $-\lambda T=\ln(1-U)$, and so

$$T=-\frac{\ln(1-U)}\lambda.$$

With a mean of 10 months the numbers $0.12$, $0.65$ and $0.97$ become lamps of $1.3$, $10.5$ and $35.1$ months. The number $U=1$ must not come, because $\ln0$ does not exist. Many computers give 0 now and then, but never 1, and therefore one writes $1-U$ here and not $U$.

The hill has no formula for the way back. There one searches in the table of areas: take the middle of a piece, see if the area is too large or too small, keep the right half, and do it again. After twenty steps the piece is a million times shorter. From one law one gets others by the recipes of this chapter.

| Wanted | Recipe |
|---|---|
| Any time between $a$ and $b$ | $a+(b-a)\,U$ |
| A lamp | $-\ln(1-U)/\lambda$ |
| A cup of tea | $\mu+\sigma Z$, with $Z$ from the table read backwards |
| The guest number $r$, a visit | add $r$ lamps |
| The fifth of nine guests on a day | sort nine numbers $U$, take the fifth |
| A fine, a steepness, a lump of sugar | $Z^2$, $\ Z_2/Z_1$, $\ e^Z$ |

## A thousand evenings

Now the computer let 1000 evenings pass, each with 30 made-up guests, once from the gamma curve and once from the hill (start number 1).

| Late guests on the evening | 0 | 1 | 2 | at least one |
|---|---:|---:|---:|---:|
| Evenings from the gamma curve | 802 | 176 | 22 | 198 |
| Evenings from the hill | 963 | 37 | 0 | 37 |

We expected about 190 and 40. Such counts jump by about 12 for the gamma curve, so this agrees. One can look at the evenings one by one, and one can ask them things for which one has no formula. For example, how often are two blankets needed? Here it was on 22 evenings of 1000.

![Figure 5. A thousand made-up evenings from each curve, one square for each. The coloured squares are evenings with a late guest, and the dark ones are evenings with two.](figs/05-en.svg)

But look at the second row. The computer made no mistake there. With a million evenings from the hill it would give $0.04$ with great care, and the answer would still be wrong for this house. Made-up guests know no more than the curve from which they come. They repair no wrong curve, and they do not know that the baker and his wife always leave together.

## The road so far

![Figure 6. From a list to made-up evenings.](figs/06-en.svg)

::: {.verse}
**Read Backwards**

| Put down your finger on the height
|     Where chance has let it fall.
| Go to the curve, that is, go right,
|     Then down, and that is all.
|
| So thirty thousand came like this
|     Who never drank a cup,
| And if the curve was drawn amiss,
|     They will not make it up.
:::

The tea mistress fetched two blankets from the attic. When the gong sounded that night, there was one guest left in the room. It was the inspector, who had come at 8:34 in the morning and had not yet finished his report.

Until nine that makes 12 hours and 26 minutes. Alice asked the gamma curve for the chance of a visit as long as this. The answer had 51 zeros after the point before the first other digit. That says little about him. He had come to work and not for tea, and the curve knows only guests like those in the list.

He lay down on the bench, and before he slept he looked up at the lamp and at the candle in the window. In his office, he said, everything is changed before it breaks. For which of the two is that worth the money?

## The mathematical secret

> **Reading backwards:** let $F$ be a distribution function that grows without steps and without flat pieces between its ends, and let $U$ be uniform between 0 and 1. Then $T=F^{-1}(U)$ has the distribution function $F$, because
>
> $$\mathbb P(T\le t)=\mathbb P(U\le F(t))=F(t).$$
>
> **Exponential law:** $T=-\frac1\lambda\ln(1-U)$.
>
> **Histogram:** the area of a bar is the share of the data in its class, so it can be compared with the area under a density.

The rule also holds for curves with steps and flat pieces. Then $F^{-1}(u)$ must be read as the first place where the curve reaches the height $u$. In this chapter each density gave a curve without such places.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Histogram | A thousand visits as bars | Hold a curve beside a list |
| Set the numbers of a law | $\frac{45}{225}=\frac15$, and then $r=9$ | Get $\lambda$ and $r$ from mean and variance |
| The end of a curve | Who is still here at nine? | Questions about rare things |
| Reading backwards | Across to the curve, then down | Made-up values for a law |
| Recipes | Add lamps, square errors, sort numbers | New laws from old ones |
| The limit of made-up guests | A million evenings from a wrong curve | Mistrust the curve, not only the count |

## Think about it

1. Take the lamp curve with the mean 45 minutes. Which visit belongs to the height $U=0.5$?
2. How does one make up the wait for the fifth guest of the morning, with one guest in six minutes on average?
3. A friend simulates with the hill and gets a visit of $-3$ minutes. He calls it 0 and goes on. What does this repair, and what not?

::: {.answers}
**Answers.** 1. $-45\ln(1-0.5)\approx31.2$ minutes. It is the median, for half of all heights lie below $0.5$. 2. Take five numbers $U_1,\dots,U_5$ and add the five waits $-6\ln(1-U_k)$. 3. No visit is shorter than 0 any more. But the other end of the curve stays as it was: beyond 90 minutes there are still five times too few guests.
:::

## History notes

**Columns with a name.** Karl Pearson made up the word "histogram". It appears in a lecture that he gave at Gresham College in November 1891. In a paper of 1895 he explained it in a footnote: columns that mark as areas the frequency in the range of their base.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (H)".*

**A patient plays cards.** In 1946 Stanislaw Ulam was recovering from an illness and played solitaire. He asked himself what the chance is that a Canfield solitaire with 52 cards comes out. This question led him to try many made-up cases in the place of a calculation. In 1949 he and Nicholas Metropolis published a paper on this way of working, "The Monte Carlo Method".

*Source: J. J. O'Connor and E. F. Robertson, "Stanislaw Marcin Ulam", MacTutor History of Mathematics.*
