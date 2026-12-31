---
title: One Day for the Whole Valley
form: 2
quote: "I paint everything on one morning or I paint nothing. My horse agrees with me."
by: "The painter, in a letter"
---

The painter wrote his letter on the back of a bill for blue paint. He would come on one day, he wrote, and only once. For each valley he would bring a stencil, cut exactly after the plan, and lay it against the model. Where the model is a centimetre or more away from the stencil, the paint runs under it. "So name me a day," the letter ended, "from which on the whole valley fits. A later day must be good too, because I am often late."

Two boards were waiting for him. The first was the board with the cliff, one metre long. Every evening Vessolm the model maker had scraped it, and on day $n$ its height at the place $x$ is $x^n$. In the plan of the finished valley all places before the end have height 0, and the end has height 1.

The second was a gorge, two metres long, from $-1$ to 1. In its plan the two sides run down straight and meet at the bottom, at $x=0$, in a sharp V: at the place $x$ the height is $|x|$. Nobody can form such an edge with wet plaster. So on day $n$ Vessolm made a model with a rounded bottom, of height $\sqrt{x^2+\frac1{n^2}}$, and each day the rounding was smaller. All places and heights are in metres.

![Figure 1. The gorge. The plan is a sharp V, and the models of days 1, 3 and 10 lie above it with a rounded bottom.](figs/01-en.svg)

## The slowest of all places

Oliver took the board with the cliff. In his list stood the first day on which the height at a place is less than a tenth of a metre.

| Place | 0.5 | 0.9 | 0.99 | 0.999 |
|---|---:|---:|---:|---:|
| Ready from day | 4 | 22 | 230 | 2302 |

"Every place gets ready some day," he said. "We ask all of them, take the latest day, and send for the painter."

For four pins this is right. The latest of four days is day 2302, and from then on all four are ready. But the board has more than four places. Between the last pin and the end there is always another place, and it needs longer than the last pin. Infinitely many days stand in the full list, and among them there is no latest one.

Alice asked it the other way round. She named a day, day 22 for example, and looked for a place that was late. The model of that day goes from height 0 to height 1 without a jump, so somewhere it is exactly 0.1 high (Chapter 6). She found this place at about 0.901. On day 230 it is at about 0.990, and on day 2302 at about 0.999. This latecomer moves toward the end, but on every day there is one.

![Figure 2. On each day one place before the end is still a tenth of a metre high. It moves to the right and never disappears.](figs/02-en.svg)

So a tenth of a metre is already too much to ask, and the painter wants a centimetre. For the board with the cliff there is no day to write into the letter.

## Who names first?

Everything depends on who names first. Somebody has said how wide a gap is allowed, one centimetre for example. In the first game a friend names a place, and then you name a day from which on the gap at this place is smaller than that. You know the place, and a slow place gets a late day. If you can win this game for each width and each place, the models converge **pointwise**.

In the second game you must name the day first. Then the friend walks along the board and looks for a place where the model, on this day or a later one, is too far from the plan. If you can win this game too, however narrow the allowed gap is, the models **converge uniformly**. One day serves all places together. The painter plays the second game.

In Tale 14.1 the question was which of two limits runs first. Here nothing runs. The question is who has to speak first, and who may answer.

With the gorge you win it. Take a right-angled triangle with the short sides $|x|$ and $\frac1n$. Its long side is $\sqrt{x^2+\frac1{n^2}}$, and that is the height of the model. Whoever goes along the long side goes the straight way, so it is at most as long as the two short sides together. So

$$|x|\le\sqrt{x^2+\tfrac1{n^2}}\le|x|+\tfrac1n.$$

The gap between model and plan is at most $\frac1n$, and in this bound there is no $x$ any more. On day 100 it is at most a centimetre, from day 101 on it is less than that, and it does not matter where the painter begins.

![Figure 3. The height of the model is the long side of a triangle. It is longer than one short side by at most the other one. The drawing is for day 10 and $x=0.24$.](figs/03-en.svg)

::: {.verse}
**The Painter's Terms**

| "Don't say that here it's dry today
|     And there it needs a week.
| I come but once, I cannot stay:
|     One day is what I seek.
|
| Name first the day, and I will find
|     The place that is not done.
| If I find none of any kind,
|     Then all can dry as one."
:::

## One number for each day

One does not need to ask infinitely many places one after the other. For each day a single number is enough: the *largest gap* between model and plan on the whole board. If there is no largest one, one takes the lowest ceiling above all gaps, the supremum (Chapter 1). The models converge uniformly exactly when these numbers go to 0. For the gorge the largest gap is the one at the bottom, $\frac1n$.

| Gap of the gorge | at 0 | at 0.1 | at 0.5 | at 1 | largest |
|---|---:|---:|---:|---:|---:|
| Day 1 | 1.000 | 0.905 | 0.618 | 0.414 | 1 |
| Day 10 | 0.100 | 0.041 | 0.010 | 0.005 | 0.1 |
| Day 100 | 0.010 | 0.000 | 0.000 | 0.000 | 0.01 |

On the board with the cliff the gap at the end is 0, but next to the end there are heights as close to 1 as one likes. The lowest ceiling is 1 every day.

Vessolm did not like to throw a board away. She sawed off the last ten centimetres. On the piece from 0 to 0.9 the slowest place is now a real place, the new end, and its gap is $0.9^n$. That goes to 0. From day 44 on it is less than a centimetre, and the painter could come. In the same way each piece from 0 to a place $a$ before the old end gets its day, but the day depends on $a$. All these pieces together make up the whole board without its end, and for that there is still no day, because the latecomer of each day stands on it.

![Figure 4. The largest gap on each day. For the gorge and for the shorter board it goes to 0, for the whole board with the cliff it stays at 1.](figs/04-en.svg)

## The mole

Is it always a cliff that spoils the day? Behind the shed stood a third board, one metre long, on which there should be nothing but a flat floor. A mole had moved into the plaster. On day $n$ the height was

$$h_n(x)=\frac{nx}{1+n^2x^2}.$$

| Day | at 0.05 | at 0.2 | at 0.5 | at 1 | largest |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.050 | 0.192 | 0.400 | 0.500 | 0.5 |
| 5 | 0.235 | 0.500 | 0.345 | 0.192 | 0.5 |
| 20 | 0.500 | 0.235 | 0.099 | 0.050 | 0.5 |
| 100 | 0.192 | 0.050 | 0.020 | 0.010 | 0.5 |

In every column the numbers sink in the end. At a place $x>0$ the height is at most $\frac{nx}{n^2x^2}=\frac1{nx}$, and that goes to 0. At $x=0$ it is 0 on every day. So the plan is a flat floor without any tear.

But look at the last column. Write $u$ for $nx$. Then the height is $\frac{u}{1+u^2}$. The square $(1-u)^2$ is never below 0, so $2u\le1+u^2$, and the height is at most $\frac12$. At $u=1$, that is at the place $\frac1n$, it is exactly $\frac12$. Every day a hill of half a metre stands on the board, a little nearer to the left end than the day before. Each place is rid of it some day, but there is no day on which the board is.

![Figure 5. The mole's board. The hill keeps its height of half a metre and moves to the left end.](figs/05-en.svg)

## Without a plan

Sometimes the plan is not known, and there is only the pile of models. Then one can compare the models with each other. Lay two late models of the gorge on each other, those of days 100 and 400. They are furthest apart at the bottom: there one is 1 centimetre high and the other $\frac14$, so the gap is $\frac34$. From day 100 on, *any two* models are everywhere less than a centimetre apart, and from day 1000 on less than a millimetre. For this one does not need the plan.

Suppose that it works in this way for each width that somebody names. Then a plan exists, and the models converge to it uniformly.

The reason comes from Chapter 3. At each single place the heights come as close to each other as one likes. Such a list is called a Cauchy sequence, and it has a limit. These limits are the plan. Now take one late model and compare it with all later ones. At no place are they further apart than the named width. If the later one goes on to its limit, it becomes the plan, and "at most" is kept. So the model that we took is at most this width away from the plan, everywhere.

One promise for all places is also what a calculator needs. If it works out $\sin x$ as $x-\frac{x^3}6$ for angles from 0 to 0.5, it does not know which angle the next customer will type. But the next term of the endless polynomial would be $\frac{x^5}{120}$, and the gap is at most as large as this term (Chapter 9). At 0.5 it is about 0.00026, and for smaller angles less. So one number is good for all of them: the gap is never more than 0.0003.

## The road so far

![Figure 6. The same gap, two orders of the moves. Only one of the two roads leads to the painter.](figs/06-en.svg)

Vessolm wrote to the painter: the gorge from day 101 on, the short board from day 44 on. About the cliff she wrote nothing. That evening she nailed a sheet to the gate: *Whoever brings me models without a jump, with one day for all places, and with a cliff in the plan, gets my best scraper.* Will anybody ever win the scraper?

## The mathematical secret

> **Uniform convergence.** Functions $f_n$ on a set $D$ converge uniformly to $f$ if for each $\varepsilon>0$ there is an $N$ such that $|f_n(x)-f(x)|<\varepsilon$ for all $n\ge N$ *and all* $x$ in $D$. The $N$ may depend on $\varepsilon$, but not on $x$.
>
> **One number for each day.** Let $M_n=\sup_{x\in D}|f_n(x)-f(x)|$. Then $f_n\to f$ uniformly on $D$ if and only if $M_n\to0$.
>
> **Without the limit (Cauchy).** The $f_n$ converge uniformly on $D$ to some function if and only if for each $\varepsilon>0$ there is an $N$ with $|f_m(x)-f_n(x)|<\varepsilon$ for all $m,n\ge N$ and all $x$ in $D$.
>
> **Uniform is stronger.** Uniform convergence gives pointwise convergence to the same $f$. The converse is false: $x^n$ on $[0,1)$, and $\frac{nx}{1+n^2x^2}$ on $[0,1]$.

Read $f_n$ as the model of day $n$, $f$ as the plan and $\varepsilon$ as the gap that is allowed. In the first box the day $N$ is named before the place $x$, and this order is the whole difference from Tale 14.1. The sign $\sup$ is the supremum, the lowest ceiling above all the gaps of one day. "Uniformly" always belongs to a set $D$: on $[0,\,0.9]$ the functions $x^n$ converge uniformly, on $[0,1)$ they do not.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Uniform convergence | The painter comes once for all places | One promise that holds for the whole board |
| Who names first? | The place is named first, or the day is named first | Tell the two kinds of convergence apart |
| The largest gap | The gap at the bottom of the gorge | Test it with one number for each day |
| The latecomer | A place at height 0.1 that moves to the end | Show that no day is good for all |
| The mole | A hill of half a metre on its way to the left | Remember that it can fail without any cliff |
| Any two late models | Two models on top of each other, no plan | Find a limit that nobody knows yet |

## Think about it

1. On day $n$ a model of one metre has the height $x/n$ at the place $x$. What is the largest gap to the plan, and is there one day for all places?
2. The same model stands on a board without end, for all $x\ge0$. What does the painter say now?
3. On a board with only three places, 0.2, 0.5 and 0.9, some models converge pointwise. Do they always converge uniformly there?

::: {.answers}
**Answers.** 1. The plan is 0, and the largest gap is at the end, $\frac1n$. It goes to 0, so there is one day for all places, for each width. 2. On day $n$ the place $x=n$ still has the height 1. The gaps of one day have no ceiling at all, so the models converge pointwise, but not uniformly. 3. Yes. Each of the three places has its day, and the latest of three days is good for all of them. This is what Oliver wanted to do, and with finitely many places it works.
:::

## History notes

**One idea, four people.** The mathematician George Gabriel Stokes wrote about this difference in 1847, Philipp Ludwig von Seidel in 1848, and Augustin-Louis Cauchy in 1853. Karl Weierstrass was earlier: he had uniform convergence in a paper on power series of 1841. The name comes from him too. But he did not publish the paper at that time, so the others could not know of it. Seidel lived in Munich, where he also worked on the errors of lenses and on astronomy.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (U)", and "Philipp Ludwig von Seidel", MacTutor History of Mathematics Archive.*
