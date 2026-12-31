---
title: From the Curve Back to a Ship
form: 2
quote: At six this morning I saw a ship come in that was not there. It was late.
by: The woman with the two geese
---

At six in the morning the ferryman stood on the empty quay and scolded a ship. "YOU ARE LATE!" he called. Behind the hut Oliver stood with a lamp on his head and waited to be allowed to come in.

The noon ferry had been rehearsed with the tin and its eight tickets. For the lamp ship the tin does not help. The ship is on the dot with the chance $\tfrac14$, and otherwise it comes at some moment of three hours. For each moment one would need a ticket of its own. In place of the tin there was an old ship's wheel on the wall of the hut. The ferryman had written numbers on the rim, from 0 once around to 1, and a needle pointed at it. Whoever pushes the wheel gets a number between 0 and 1, and we suppose that pieces of the rim with the same length have the same chance. Let us call it a *fair number*.

How does one get a ship from it?

## Seven tenths

Alice pushed. The wheel stopped at 0.7.

Oliver had it at once: 0.7 of three hours are 2.1 hours, so the ship comes at 6.16. They did this for a while, until the boy with the scrubbing brush came to ask why the ship was never on the dot. In the harbour book it is, on a quarter of the afternoons. With Oliver's way each moment of the three hours is equally likely, and exactly 4.10 has the chance 0.

The wheel does not know the lamp ship. Everything that is known about its delay stands in the curve $F$ of tale 3.3: at 4.10 it jumps to $\tfrac14$, then it climbs evenly and reaches 1 at 7.10. Until now we gave the curve a time, and it gave us a height. Alice gave it a height and wanted a time.

She laid her finger on the left edge of the drawing, at 0.7, and went to the right until she met the curve. From there she went straight down. She landed 1.8 hours after 4.10, at 5.58.

![Figure 1. With the number of the wheel to the right until the curve, then down to the time.](figs/01-en.svg)

One can calculate it too. After 4.10 the curve has the height $\tfrac{1+t}4$ after $t$ hours. If this shall be $u$, then $t=4u-1$, and for $u=0.7$ this is 1.8.

And if the wheel stands at 0.1? At this height the finger meets no point of the curve. It walks through the jump. Just before 4.10 the curve is at 0, and at 4.10 it is at $\tfrac14$, already above 0.1. So Alice did not ask at which time the curve has *exactly* this height. She asked **at which time it is at least so high for the first time**. This is 4.10. All numbers of the wheel from just above 0 up to 0.25 give 4.10, on the dot. There is the quarter that Oliver had been missing.

| Wheel | 0.1 | 0.25 | 0.4 | 0.5 | 0.7 | 0.95 |
|---|---:|---:|---:|---:|---:|---:|
| The ship comes at | 4.10 | 4.10 | 4.46 | 5.10 | 5.58 | 6.58 |

![Figure 2. The curve lying on its side: below stands the wheel, on the left the time. The jump has become a level piece.](figs/02-en.svg)

::: {.verse}
**A Ship from a Wheel**

| Push the old wheel and let it spin.
| The needle shows where you begin:
| Climb to this height, then go to the right
| Until the curve comes into sight.
|
| Stop where you meet it, and look down:
| That is the time she comes to town.
| Low numbers meet the jump, no more,
| And then she's there at ten past four.
:::

## Two hundred ships before breakfast

In a rehearsal an hour lasts one minute, and for the rest of the ships nobody had to walk about with a lamp. They pushed the wheel 200 times and wrote the times down as the harbour office does.

| Arrival | Harbour book | From the wheel |
|---|---:|---:|
| at 4.10 exactly | 50 | 55 |
| after 4.10, by 4.40 | 25 | 20 |
| after 4.40, by 5.10 | 25 | 18 |
| after 5.10, by 5.40 | 25 | 35 |
| after 5.40, by 6.10 | 25 | 29 |
| after 6.10, by 6.40 | 25 | 21 |
| after 6.40, by 7.10 | 25 | 22 |

The two columns are not the same, and they do not have to be, because 200 other real afternoons would also give other numbers. To compare them, Alice drew the curve of the rehearsed ships over the old one. For each time it shows which part of the 200 is in by then. The two curves never stand higher or lower than each other by more than 0.045. This is the largest gap between their heights. With 2,000 ships it was 0.018, and with 20,000 it was 0.004. (For these long rows a computer took the place of the wheel.)

![Figure 3. The true curve and the staircase of the 200 rehearsed ships. Their heights differ nowhere by more than 0.045.](figs/03-en.svg)

That this gap goes to 0, with chance 1, is a theorem. The tools for it come in chapters 10 and 11, and until then we take it on trust. But no table proves that the *way* is right. A small mistake could hide behind a gap of 0.004. For that we need a reason.

## Two questions that always agree

Leave the wheel at 0.7, so that the ship comes at 5.58, and ask two questions for some other time. Is the ship in by then? And is 0.7 at most as high as the curve at this time?

| Time | Height of the curve | 0.7 at most this height? | Ship in by then? |
|---|---:|---|---|
| 5.10 | 0.5 | no | no |
| 5.58 | 0.7 | yes | yes |
| 6.10 | 0.75 | yes | yes |

The answers agree, and this is no accident of 0.7. Our ship comes at the first moment at which the curve is at least as high as the number $u$ of the wheel. Before this moment the curve is lower than $u$, and the ship is not in: twice no. After it the curve keeps its height, because it never goes down, and the ship is in: twice yes. And at the moment itself? If the curve jumps just there, it already has the upper value, as the full dot of tale 3.3 says. So the answer is twice yes there as well. Therefore "the ship is in by $x$" and "$u$ is at most $F(x)$" say the same.

![Figure 4. The ship is in by x exactly when the wheel stands in the orange piece from 0 to F(x).](figs/04-en.svg)

How likely is it, then, that the wheel stops between 0 and $F(x)$? The chance is the length of this piece, and the length is $F(x)$. **The rehearsed ship is in by $x$ with the chance $F(x)$, just like the real one.** This holds for each time $x$. So both have the same curve, and by tale 3.3 the same distribution.

Nowhere did we use that $F$ belongs to a lamp ship. We only used that the curve never goes down, runs from 0 to 1 and has the upper value at a jump. In tale 3.3 each random number had a curve with these three properties. Now we have the converse: to each curve with these three properties there is a random number, and one wheel is enough for all of them.

## The queue on the wheel

Is it enough for the noon ferry too? Its curve is the staircase of tale 3.4, with the heights $\tfrac18$, $\tfrac48$, $\tfrac78$ and 1. The finger goes to the right until it meets the staircase, at the first step that is high enough.

| Wheel | up to 1/8 | over 1/8, up to 4/8 | over 4/8, up to 7/8 | over 7/8 |
|---|---:|---:|---:|---:|
| Passengers | 0 | 1 | 2 | 3 |
| Chance | 1/8 | 3/8 | 3/8 | 1/8 |

![Figure 5. The staircase of the noon ferry cuts the rim into four pieces. They are the eight tickets of the tea tin.](figs/05-en.svg)



At the height $\tfrac12$ something special happens. There the staircase is level, from 1 to 2, and the finger slides along a whole step. "First time" decides: 1. A little higher, and it is 2. So a level piece of the curve becomes a jump on the way back.

## When does one put the kettle on?

The hotel cook has no use for rehearsals, but he wants to have hot water for the crew. For him the kettle shall be ready when the ship is in with an even chance. That is the middle of the three hours, he thinks, so 5.40.

But by 5.40 the ship is already in with the chance $\tfrac58$, because a quarter of the ships comes on the dot, and this makes the middle earlier. He must go into the curve at the height $\tfrac12$, and this gives 5.10. This value is called the **median**: at least half of the chance lies up to it, and at least half from it on. The piano tuner wants to eat with the crew, and he orders supper for the time at which the ship is in with the chance $\tfrac34$. That is 6.10. And how long must the soup stay warm, so that the ship is in with the chance 0.9? Until 6.46. Each such value is a **quantile**.

![Figure 6. The same curve, read backwards at three heights: 1/2 for the kettle, 3/4 for the supper, 0.9 for the soup.](figs/06-en.svg)

A median need not be the only one. At noon at least half of the chance lies on "at most 1", and at least half lies on "at least 1". But the same holds for 2, and for all that lies between. If one must name one number, the first time gives the smallest, 1.

## And back to the wheel?

Alice now went the other way. She took a ship that had come in, and read the height of its curve at its arrival. Does a fair number come out again?

For the mail boat, yes. Take the height 0.3. The curve of the mail boat climbs from 0 to 1 without a jump, so it passes 0.3 on its way, at about 4.02. A boat that is in by 4.02 gives a height of at most 0.3, and a later boat gives a larger one. How likely is it to be in by 4.02? That is what the curve says at 4.02: 0.3. So the read height is at most 0.3 with the chance 0.3, just like the number of the wheel. With each other $u$ it goes the same way, for each curve without a jump. (If the curve stays level at the height $u$ for a while, take the last moment of the level piece.)

With the lamp ship it fails. Its curve is at least $\tfrac14$ at each arrival, so a height such as 0.1 never comes, and $\tfrac14$ comes with the chance $\tfrac14$. On the wheel, 0.1 and 0.2 both gave 4.10. Whoever starts from 4.10 finds only the height $\tfrac14$, and cannot know which number the wheel had shown.

![Figure 7. The heights of 60 mail boats are spread from 0 to 1, with gaps, because 60 are few. Those of 60 lamp ships pile up at 1/4, and below it is nothing.](figs/07-en.svg)

## The road so far

![Figure 8. From the wheel to the ship.](figs/08-en.svg)

By Sunday half of the town was pushing the wheel. Only the boy with the scrubbing brush had no patience for it. He wrote down thirty-two ships out of his head and laid his sheet between the others, and nobody said a word. Then Alice put two of the sheets side by side. They looked equally late. Can one see from the numbers alone which ships were made up?

## The mathematical secret

> Let $F$ be a curve that never goes down, is continuous from the right and goes from 0 to 1. For $0<u<1$ the **quantile function** is
>
> $$F^{-1}(u)=\inf\{x:F(x)\ge u\}.$$
>
> 1. For each $x$: $F^{-1}(u)\le x$ holds if and only if $u\le F(x)$.
> 2. If $U$ is uniform on $(0,1)$, then $X=F^{-1}(U)$ has the distribution function $F$.
> 3. A **median** of $X$ is a number $m$ with $\mathbb P(X\le m)\ge\frac12$ and $\mathbb P(X\ge m)\ge\frac12$. The smallest one is $F^{-1}(\frac12)$.
> 4. If $X$ has the distribution function $F$ and $F$ is continuous, then $F(X)$ is uniform on $(0,1)$.

How to read the signs: the braces hold all $x$ at which the curve is at least as high as $u$, and $\inf$ is the left end of this set. Here it belongs to the set, so it is the first $x$. The small $-1$ says "backwards" and does not mean $1/F$. The heights 0 and 1 are left out, because some curves come near to them and never reach them. "Uniform on $(0,1)$" means that at most $x$ has the chance $x$ for each $x$ between 0 and 1.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Quantile function | Finger to the right, then down | Turn a chance into a value |
| At a jump | The first quarter of the wheel | Make a value that comes often |
| At a level piece | The step from 1 to 2 | See where the way back jumps |
| Two questions that agree | The orange piece of the rim | Prove that the way is right |
| Median | The cook's kettle | Name a middle that a lump may pull |
| From the ship to the wheel | 60 lamp ships, none below 1/4 | Test a curve without jumps |

## Think about it

1. Draw the curve of a fair die with the numbers 1 to 6. What does the finger find there if the wheel stands at 0.4? Which medians does the die have?
2. A dart hits a round board of radius 1, and equal areas have equal chances. The distance from the centre is at most $r$ with the chance $r^2$. How does one make this distance from the wheel, and what is the median?
3. Someone reads "for the first time higher than $u$" in place of "at least as high as $u$". What changes at noon for $u=\tfrac12$? Does it change the distribution of the rehearsed queue?

::: {.answers}
**Answers.** 1. The staircase has the heights $\tfrac16$, $\tfrac26$, $\tfrac36$ and so on. The first one that is at least 0.4 is $\tfrac36$, so the finger gives 3. At most 3 has the chance $\tfrac12$ and at least 4 has it too, so all numbers from 3 to 4 are medians. 2. From $r^2=u$ one gets $r=\sqrt u$: push the wheel and take the root. The median is $\sqrt{\tfrac12}\approx0.71$, because the outer rings have more area. 3. At $u=\tfrac12$ the answer is now 2 and not 1, and the two questions no longer agree there. The distribution stays the same, because the wheel stops at exactly $\tfrac12$ with the chance 0.
:::

## History notes

**A state of sin.** In 1951 John von Neumann wrote about random numbers for the first computers. One of his questions was the one of this tale: how does one get from evenly spread numbers to any other distribution? His answer was the inverse of the distribution function. A person can read it from a table well enough, he said, but for a machine it is likely to be cumbersome, and he looked for tricks with fewer steps. He also warned that whoever wants to make random digits by arithmetic lives in a state of sin, because a calculation always gives the same result. The numbers for our long rows of ships came from such a calculation, and one calls them pseudorandom.

*Source: J. von Neumann, "Various techniques used in connection with random digits", written down by G. E. Forsythe, National Bureau of Standards, Applied Mathematics Series 12, 1951, pages 36 to 38. We opened a reprint, which prints Series 3, on 31 December 2026.*
