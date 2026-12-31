---
title: Not a Chance but a Thickness
form: 2
quote: We have received one and a half complaints about the number one and a half. The half one was about our stamp.
by: The harbour office
---

Oliver had put on a clean collar to write a complaint. In the hut hung a sheet on which Alice had calculated the arrivals of the mail boat, and beside 4.10 stood the number 1.5. A chance of one and a half, wrote Oliver, is against all rules. A chance is at most 1. He asked the harbour master to take the sheet down, or to explain it.

The letter went off on the next boat. While they waited for the answer, they had time to look at the sheet.

## Four heaps in the harbour book

The mail boat is due at 4.10, at a quay without a chain. It comes a little early or a little late, but never by more than half an hour. For 320 mail boats the harbour book says:

| Arrival | from 3.40 | from 3.55 | from 4.10 | from 4.25 |
|---|---:|---:|---:|---:|
| Boats in this quarter of an hour | 50 | 110 | 110 | 50 |
| Share of all boats | 5/32 | 11/32 | 11/32 | 5/32 |

This does not look like the noon ferry of tale 3.4. There the chance stood in bars, on 0, 1, 2 and 3. Here no single moment has a bar. In the whole book there are not two boats that came at exactly the same moment, if one looks at the clock closely enough. Each finer clock breaks the heaps into smaller ones, and still smaller ones.

So Alice did not ask how much chance lies *on* a moment. She asked how the chance is *spread*.

## Jam on a loaf that is one hour long

Think of a loaf of bread that begins at 3.40 and ends at 4.40. The whole chance, 1, is one jar of jam. All of it must go onto the loaf. It need not lie evenly. Around 4.10 one spreads it thickly, and towards the ends thinly, so that it agrees with the harbour book.

Let $x$ be the delay in hours, so that $x=0$ is 4.10 and the ends are at $-\tfrac12$ and $\tfrac12$. The simplest hill that is highest in the middle and comes down to 0 at both ends is $c\left(\tfrac14-x^2\right)$ with some number $c$. That the jam has this shape is an assumption, and Alice chose it because it is simple.

But $c$ is not free, for the jar must be used up exactly. How large is the area under $\tfrac14-x^2$? The $\tfrac14$ alone is a rectangle, 1 long and $\tfrac14$ high, with the area $\tfrac14$. The area under $x^2$ must be taken away from it. The volume N1 has found it by cutting it into thinner and thinner boards: from 0 to $b$ it is $\tfrac{b^3}3$. For $b=\tfrac12$ this is $\tfrac1{24}$, and the left side has as much again, together $\tfrac1{12}$. So there remains $\tfrac14-\tfrac1{12}=\tfrac3{12}-\tfrac1{12}=\tfrac16$. To make this 1, $c$ must be 6, and the thickness is

$$f(x)=6\left(\tfrac14-x^2\right)=\tfrac32-6x^2$$

![Figure 1. The jam on the loaf. The four boxes are the harbour book, and each box has the area of its share. The curve is Alice's model. Both have the area 1.](figs/01-en.svg)

How much jam lies between two moments? That is the chance that the boat comes between them. From 0 to $x$, the rectangle under $\tfrac32$ has the area $\tfrac32x$, and under $6x^2$ lies $6\cdot\tfrac{x^3}3=2x^3$. So the area is $\tfrac32x-2x^3$. For the quarter of an hour after 4.10, with $x=\tfrac14$, this is $\tfrac38-\tfrac1{32}=\tfrac{11}{32}$, about 0.34. In the book there are 110 of 320 boats, and that is $\tfrac{11}{32}$ too.

A function like $f$ is called a **density**. It is never negative, and the whole area under it is 1. **The chance of an interval is the area over it.**

![Figure 2. The chance from 4.10 to 4.25 is the darker area. A single moment is a line without width, and there is no area under it.](figs/02-en.svg)

And the moment 4.10 itself? It is a line without any width. The jam stands high there, but its area is height times width, and that is $1.5\cdot0=0$. So the chance of this one moment is 0, and it makes no difference if one counts the ends of an interval or not.

::: {.verse}
**One Jar of Jam**

| One jar of jam, an hour of bread:
| Here it is thick, and there it's thin.
| No matter how the jam is spread,
| One jar is all that was put in.
|
| Cut off a slice: it holds a share.
| A thinner slice has less to spill.
| A slice that has no width is bare,
| However high you heap the fill.
|
| The height is something you can see,
| But how much jam? Don't answer yet.
| Height times a little width will be
| About the jam that you will get.
:::

## How thick is it at ten past four?

What does the 1.5 mean then? Take a piece of the loaf with 4.10 in its middle, see how much jam is on it, and divide by its length in hours. Then make the piece shorter.

| Length of the piece | Chance of the piece | Chance for each hour of length |
|---:|---:|---:|
| 60 minutes | 1 | 1 |
| 30 minutes | 0.6875 | 1.375 |
| 12 minutes | 0.296 | 1.48 |
| 6 minutes | 0.1495 | 1.495 |
| 2 minutes | 0.04998 | 1.4994 |

![Figure 3. Shorter and shorter pieces around 4.10. The chance of the piece runs to 0. The chance for each hour runs to 1.5.](figs/03-en.svg)

The middle column goes to 0, as it must. The right column goes to 1.5. So 1.5 is a thickness: **chance for each hour**. If the jam were as thick as at 4.10 for a whole hour, one would need a jar and a half. But it is nowhere that thick for a whole hour. A cyclist can ride at 30 kilometres an hour for five minutes, and nobody asks him where he left the 30 kilometres.

Near 4.10 the thickness is useful for quick sums. For a short piece, the chance is about the thickness times the length. For two minutes, $\tfrac1{30}$ of an hour, this gives $1.5\cdot\tfrac1{30}=0.05$, and the table says 0.04998. For a long piece this fails, because the height changes on the way.

## The answer of the harbour master

The answer came with a stamp. In the harbour, it said, the clocks are read in minutes. Somebody had checked the number, and for each minute it was 0.025. This was not larger than 1, and he saw no reason for a complaint. In a very small hand he had added that for each day it would be 36, but that this should not be spread about in town.

He had only changed the unit. An hour has 60 minutes, so for each minute there is a sixtieth of the jam: $1.5:60=0.025$. A day has 24 hours, and $1.5\cdot24=36$. The loaf, the jam and all the chances are the same in the three cases. The two minutes around 4.10 have the chance $2\cdot0.025=0.05$, as before.

![Figure 4. The same loaf three times. The numbers on the upright axis change with the unit. The area stays 1.](figs/04-en.svg)

So whoever writes down a thickness must also write down the unit.

## Two curves for one boat

In tale 3.3 each question was answered by the distribution function $F$, the chance of "by then". For the mail boat, $F(x)$ is all the jam to the left of $x$. Up to 4.10 this is half a jar, because the hill is the same on both sides. After that comes the area from before:

$$F(x)=\tfrac12+\tfrac32x-2x^3$$

If one moves on a little, by $h$ hours, the jam of a thin slice is added, about $f(x)\cdot h$. So $F$ climbs steeply where the jam is thick, and hardly at all where it is thin. The thickness is the slope of $F$: $F'(x)=f(x)$, wherever $f$ makes no jump.

![Figure 5. Above the thickness, below the jam that has been counted from the left. Where the hill is highest, the lower curve is steepest.](figs/05-en.svg)

The boy who scrubs the plank once licked off the jam at 4.10 exactly, just at this one line without width. So his density is 0 there, and Alice's is 1.5. All areas are still the same, and so are all chances. The two curves describe the same boat, and for this reason one says "a density" and not "the density".

## Other loaves

The salt boat comes at any moment from 3.10 to 5.10, and pieces of the same length are equally likely. Its loaf is two hours long and the jam lies evenly on it, so the thickness is $\tfrac12$ for each hour, everywhere. This is called a **uniform distribution**. On a loaf from $a$ to $b$ the even thickness is $\tfrac1{b-a}$, for the length times the height must be 1.

A loaf may even have no end. One jar is still enough for it, if the jam gets thin fast enough. Chapter 6 needs such a loaf.

## What cannot be spread

Now the lamp ship, with which the question began. On three afternoons of four, on average, it comes after 4.10, and then the next three hours are evenly covered. So three quarters of the jar are spread over three hours, $\tfrac14$ for each hour. That is where the chance of the late ships lies, and no list of moments could catch it.

But the chance of 4.10 exactly is $\tfrac14$. There a quarter of the jar lies on a line without width. No thickness can do this, because every thickness leaves a single moment with the chance 0. So the lamp ship has no density, and neither has the noon ferry with its bars.

![Figure 6. The lamp ship. The even layer has the area 3/4. The lump at 4.10 has no width, so it cannot be drawn as an area. The arrow marks it, and beside it stands its weight.](figs/06-en.svg)

If there is no lump, is there always a density? No. In 1884 Georg Cantor described a curve that climbs from 0 to 1 without a jump, and still has no density. In the middle third it is level. In the middle thirds of the two pieces that remain it is level again, and so on without end. After one round $\tfrac23$ of the way remains for the climb, after two rounds $\tfrac49$, and after ten rounds less than $\tfrac1{50}$. The handbook works this out in the exercises of its section 3.5, and we take the end of it on trust.

![Figure 7. Cantor's curve. The picture can show only the first rounds. The level pieces go on and become shorter and shorter, and in the end all of them together are as long as the whole way.](figs/07-en.svg)

## The road so far

![Figure 8. From the heaps to the thickness and back to the chance.](figs/08-en.svg)

Oliver framed the answer with the stamp. And because he now knew how to deal with offices, he took on the salt boat, which must pay a fee to the harbour for its delay. The fee is the square of the delay. All delays up to an hour are equally likely. Then all fees must be equally likely too, mustn't they?

## The mathematical secret

> A random variable $X$ has the **density** $f$ if $f(x)\ge0$ for each $x$ and for its distribution function
>
> $$F(x)=\int_{-\infty}^x f(t)\,dt\qquad\text{for each }x.$$
>
> Then:
>
> $$\begin{gathered}\int_{-\infty}^{\infty}f(t)\,dt=1,\\ \mathbb P(a<X\le b)=\int_a^b f(t)\,dt,\\ \mathbb P(X=x)=0,\\ F'(x)=f(x)\ \text{ where } f \text{ is continuous.}\end{gathered}$$
>
> For a short length $h$, the chance $\mathbb P(x<X\le x+h)$ is about $f(x)\cdot h$, where $f$ is continuous. The value $f(x)$ is no chance. It is a chance for each unit of $x$, and it may be larger than 1.

How to read the signs: $\int_a^bf(t)\,dt$ is the area under the curve $f$ from $a$ to $b$. With $-\infty$ at the bottom, one starts farther and farther to the left, and the area comes as near as one likes to a fixed number. $F'(x)$ is the slope of $F$ at $x$. "Continuous" means that the curve $f$ makes no jump at this place.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Density | Jam on a loaf that is one hour long | Describe a number that can be anything in between |
| Chance is area | The slice from 4.10 to 4.25 | Get the chance of an interval |
| A single moment | The line without width | See that its chance is 0 |
| Thickness | Shorter and shorter pieces | Read $f(x)$ as chance for each hour |
| Unit | The answer with the stamp | Not be afraid of a number above 1 |
| Slope of $F$ | The two curves of the mail boat | Go from one curve to the other |
| No density | The arrow at 4.10 | Look first if a single value has a chance |

## Think about it

1. A boat comes at any moment of the twenty minutes after noon, with a uniform distribution. How thick is the chance for each hour, and how thick for each minute?
2. A dart hits a round board of radius 1, and equal areas have equal chances. Let $R$ be the distance from the centre. Find $F(r)$ and the density. Why is it 0 in the middle, though the middle is a good place to hit?
3. The boy draws a density that has the height 1 from 4.10 to 5.40 and is 0 elsewhere, measured for each hour. What is wrong, and how can it be repaired?

::: {.answers}
**Answers.** 1. The loaf is $\tfrac13$ of an hour long, so the thickness is 3 for each hour and $\tfrac1{20}$ for each minute. 2. At most $r$ means the small disc, and its share of the area is $r^2$. So $F(r)=r^2$ and the density is its slope $2r$, for $r$ from 0 to 1. The places near the middle are no worse than others, but there are few of them: a ring with a small radius has little area. 3. An hour and a half with the height 1 has the area 1.5, and it must be 1. With the height $\tfrac23$ it is right.
:::

## History notes

**A word for the thickness.** Mathematicians used such curves long before they agreed on a name for them. In 1912 "Wahrscheinlichkeitsdichte", probability density, stands in a German book by A. A. Markov. Heinrich Liebmann translated that book from the Russian, so the word may be his. In English, J. V. Uspensky said in 1937 that a variable is "distributed with the density" of a certain function, and Harold Jeffreys wrote "probability density" in 1939. The longer name "probability density function" stands in the English edition of a book by Harald Cramér from 1946. All of these words borrow from the density of a wire or a stone, which is also so much for each unit and not a weight.

*Source: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (P)", MacTutor, University of St Andrews, and the catalogue entry of Markov's "Wahrscheinlichkeitsrechnung", Internet Archive, both opened on 31 December 2026.*
