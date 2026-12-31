---
title: At Most This Late
form: 2
quote: The lamp ship arrives at 4.10, probably. Complaints about the word probably are received at 4.10, certainly.
by: The timetable on the quay
---

Three people stood in front of the hut, and each wanted to know something else about the same ship.

The hotel cook asked how likely it was that the ship would be in by 5.10, because then he could still light the lamps in time. The piano tuner asked how likely it was that it would come later than 6.10, because then he would rather have supper first. The boy who scrubs the plank only wanted to know if it would come at 4.10 exactly. He had bet the washing-up on it.

The ship is called the lamp ship, because it brings the oil for all the lamps in town. The ferryman scratched his beard under the yellow hat. Three questions, three sums. And behind the tuner the next people were already standing in line.

## The harbour book

The ship is due at 4.10, and it never comes earlier, because a chain is stretched across the harbour until then. If the ship lies in front of the chain in time, it glides in at 4.10 exactly, when the chain drops. Otherwise it is still out in the fog and feels its way. By 7.10 it has always been in so far.

The harbour master has written down 200 afternoons, and he irons his figures.

| When the lamp ship came | Afternoons |
|---|---:|
| at 4.10 exactly | 50 |
| after 4.10, by 4.40 | 25 |
| after 4.40, by 5.10 | 25 |
| after 5.10, by 5.40 | 25 |
| after 5.40, by 6.10 | 25 |
| after 6.10, by 6.40 | 25 |
| after 6.40, by 7.10 | 25 |

![Figure 1. The 200 ships of the harbour book. A quarter of them stands on one single point of time, and the others are spread evenly over three hours.](figs/01-en.svg)

From this Alice made a model. With the chance $\tfrac14$ the ship comes at 4.10 exactly. With the chance $\tfrac34$ it comes later, and then each moment of the three hours is as good as any other. This is an assumption about the ship. The book gives a reason for it, but no book can prove it.

## A jar with peas

The ferryman had an empty pickle jar and a sack of dried peas. He let the afternoon pass once more in his thoughts, for all 200 ships at the same time. Whenever a ship was in, he threw a pea into the jar.

At 4.10, 50 peas fell in with one rattle. After that they fell one by one. At any time, one glance at the jar tells how many ships are in **by then**.

![Figure 2. The jar at four times. The level shows how many of the 200 ships are in by then.](figs/02-en.svg)

| By | 4.10 | 4.40 | 5.10 | 5.40 | 6.10 | 6.40 | 7.10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Ships that are in | 50 | 75 | 100 | 125 | 150 | 175 | 200 |
| Share of all ships | 1/4 | 3/8 | 1/2 | 5/8 | 3/4 | 7/8 | 1 |

Now the times between. Let $t$ be the delay in hours, so that $t=0$ is 4.10 and $t=1$ is 5.10. Take $t=1$ first. The ships that were on time are in, a quarter. Of the other three quarters, one hour out of three has passed, so a third of them is in: $\tfrac14+\tfrac13\cdot\tfrac34=\tfrac12$. The table says the same. For any $t$ from 0 to 3, the share $\tfrac t3$ of the late ships is in:

$$F(t)=\tfrac14+\tfrac t3\cdot\tfrac34=\frac{1+t}4$$

Before 4.10 no ship is in, so $F(t)=0$ for negative $t$. After 7.10 all of them are in, so $F(t)=1$ for $t>3$.

![Figure 3. The distribution function of the delay. Up to 4.10 it lies at 0, there it jumps to a quarter, and then it climbs to 1.](figs/03-en.svg)

This is the **distribution function**: for each number $t$ it gives the chance that the delay is at most $t$. It is one curve for all the people in the line.

## The ship that sailed backwards

Oliver drew his own curve, without peas. He let it climb until five o'clock and then come down again, gently, towards evening. He could explain it too. Late in the evening hardly any ship comes in. So the chance gets smaller there, and so the curve goes down.

The ferryman looked at the paper for a long time. "WHICH SHIP," he asked, "DO YOU SEND BACK TO SEA?"

![Figure 4. Oliver's curve says: at 5.10 more ships are in than at 7.10. Then one of them must have left again.](figs/04-en.svg)

For Oliver had mixed up two questions. "How likely is it that the ship comes in just now?" can become smaller in the evening. "How likely is it that the ship is in by now?" cannot. If a ship is in by five, it is in by six as well. All the stories that belong to "by five" also belong to "by six", and a few more are added. A larger set of stories never has a smaller chance.

![Figure 5. The later the hour, the longer the strip. Each strip lies inside the next one.](figs/05-en.svg)

So a distribution function never goes down. It may stay level for a while, when no ship comes in, and it may jump. On the far left it is as near to 0 as one likes, and on the far right as near to 1 as one likes, because sooner or later "by then" takes in every ship. With the lamp ship these two values are even reached.

::: {.verse}
**The Falling Line**

| He drew a hill. It climbed till five,
| And after five he let it fall.
| "So late," he said, "few ships arrive,
| And soon there will be none at all."
|
| "The ships that came by half past four
| Are in the port at eight o'clock.
| Which one of them shall leave the shore
| And sail out backwards from the dock?"
|
| A line that counts what has come in
| Can jump, can climb, can lie there still,
| But from the height where it has been
| It does not sink, and never will.
:::

## Three answers from one curve

Now the line in front of the hut moved quickly.

The cook wants "by 5.10". That is $F(1)=\tfrac12$. The tuner wants "later than 6.10". That is everything that does not belong to "by 6.10", so $1-F(2)=1-\tfrac34=\tfrac14$. A lady wanted to know if the ship would come after 4.40 and by 5.40, because at this time she would be at the window. She gets what is in by 5.40, without what was already in by 4.40: $\tfrac58-\tfrac38=\tfrac14$.

![Figure 6. "By 5.10" is a height, "later than 6.10" is the part that is missing up to 1, and "between" is the difference of two heights.](figs/06-en.svg)

The boy with the washing-up is left. "At 4.10 exactly" is the jump. Just before 4.10 the curve is at 0, at 4.10 it is at $\tfrac14$, and the difference is the chance of this one moment. At 5.10 the curve has no jump, and so the chance of "at 5.10 exactly, to the breath" is 0. A single moment gets a chance only where the curve leaps.

At such a place one must read slowly. "Before 4.10" has the chance 0. "By 4.10" has the chance $\tfrac14$. Everywhere else on this curve it makes no difference if the last moment is counted or not, and just here it decides everything. The cook calculated once more: from 4.10 to 5.10, that is $F(1)-F(0)=\tfrac12-\tfrac14=\tfrac14$. But by this subtraction he had thrown out all the ships that come at 4.10 on the dot, and they were the best of all. With them it is $\tfrac12$.

| Question | From the curve | Chance |
|---|---|---:|
| by 5.10 | $F(1)$ | 1/2 |
| later than 6.10 | $1-F(2)$ | 1/4 |
| after 4.40, by 5.40 | $F(1{.}5)-F(0{.}5)$ | 1/4 |
| exactly 4.10 | the jump at 0 | 1/4 |
| from 4.10 to 5.10, both ends counted | $F(1)$ minus the value just before 4.10 | 1/2 |

## The full dot and the empty dot

In Figure 3 there are two dots above 4.10: an empty one at the height 0 and a full one at $\tfrac14$. The full one is the value. Is that a matter of taste?

Let us come from the right. "In by one hour after 4.10" has the chance $\tfrac12$, by half an hour after it $\tfrac38$, by one minute after it a little more than $\tfrac14$. These sets of ships shrink. Which ships are in all of them, no matter how short the time is? Not a ship that comes one second late, because it is missing in "by half a second after 4.10". Only the ships that are there at 4.10 itself remain. So the heights go down to $\tfrac14$, and this is also the value at 4.10. In tale 1.5 the chances of shrinking sets ran to the chance of what is left at the end, and that is all we need here.

From the left it is different. "In by one second before 4.10" has the chance 0, and so has every earlier time. All of them together only make "before 4.10", and the ships at 4.10 are missing. So the curve is connected with its right side, and it may have a gap on its left.

## The road so far

![Figure 7. One curve, and what it says without a new sum.](figs/07-en.svg)

Does the curve know everything about the delay? For each interval we have just seen it. For all the other sets that one can ask about it is true as well: **two numbers with the same distribution function have the same distribution.** The proof builds these sets from intervals, and it needs more tools than we have here. The handbook proves it in volume N6, and until then we take it on trust.

At 4.10 the chain dropped, and no ship was to be seen. The boy went to do the washing-up. Alice noticed that he counted the plates, one, two, three, and that between two plates there never was a half one. If a number moves only in whole steps, what does its curve look like?

## The mathematical secret

> The **distribution function** of a random variable $X$ is
>
> $$F(x)=\mathbb P(X\le x)\qquad\text{for each real number }x.$$
>
> 1. $F$ never goes down: if $a\le b$, then $F(a)\le F(b)$.
> 2. $F(x)$ goes to $0$ for $x\to-\infty$ and to $1$ for $x\to\infty$.
> 3. $F$ is **continuous from the right**: if $x$ comes down to $a$, then $F(x)$ goes to $F(a)$.
>
> Let $F(a-)$ be the limit from the left. Then $F(a-)=\mathbb P(X<a)$, and for $a<b$
>
> $$\begin{gathered}\mathbb P(X=a)=F(a)-F(a-),\\ \mathbb P(X>a)=1-F(a),\\ \mathbb P(a<X\le b)=F(b)-F(a),\\ \mathbb P(a\le X\le b)=F(b)-F(a-).\end{gathered}$$

How to read the signs: $\mathbb P(X\le x)$ is the chance that the random number $X$ is at most the fixed number $x$. $x\to\infty$ means that $x$ grows beyond every bound, and $F(a-)$, read "F of a minus", is the height just to the left of $a$. The letters in $F(t)$ and $F(x)$ do not matter. Only the place counts at which one reads the curve.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Distribution function | The jar with peas | One curve for each question of the kind "by then" |
| It never goes down | The ship that sails backwards | Find a wrong curve at once |
| Later than | The part that is missing up to 1 | Answer without a new sum |
| Between | The difference of two heights | Get each interval |
| Jump | The chain drops at 4.10 | See the chance of a single moment |
| Full dot | From the right the heights go down to it | Tell "before" from "by" |

## Think about it

1. A fair die shows $X$. What is $F(4{.}7)$? And how large is the jump at $4{.}7$?
2. The fog lets no ship through between 5.10 and 5.40, but all the other ships come as before. What does the curve look like in this half hour?
3. Oliver draws a curve that starts at 0, climbs without a jump and stops at the height 0.9 for all later times. What would it say about the ship?

::: {.answers}
**Answers.** 1. "At most 4.7" means 1, 2, 3 or 4, so $F(4{.}7)=\tfrac46=\tfrac23$. The jump there is 0, because a die never shows 4.7. 2. It is level. By 5.40 no more ships are in than by 5.10. A level piece means that the number never falls there. 3. With the chance 0.1 the ship would never come at all, however long one waits. Then the delay is not always a number, and the curve is not a distribution function: on the far right it must come as near to 1 as one likes.
:::

## History notes

**One point of a curve in the newspaper.** A railway that reports its punctuality reads its distribution function at one place. For German railways, a train is "on time" if it is at most 5 minutes and 59 seconds late. For November 2026, Deutsche Bahn gives 55.0 percent for its long distance trains and 85.6 percent for its regional trains. So 55.0 percent is the height of the curve at 5 minutes and 59 seconds, taken from the trains of one month. It does not say how late the other 45.0 percent were. For this one would need the curve further to the right.

*Source: Deutsche Bahn, "Erläuterung Pünktlichkeitswerte für den November 2026", deutschebahn.com, opened on 31 December 2026.*
