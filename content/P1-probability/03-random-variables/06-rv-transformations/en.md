---
title: The Square of a Delay
form: 2
quote: This week I was half an hour early once and half an hour late once. The office has added it up and says that I was still not on time.
by: The skipper of the salt boat
---

By evening there was salt in Oliver's shoes, and one of his four boxes could no longer be seen under the bags.

The salt boat pays its fee to the harbour in salt. The rule is short: take the delay in hours, multiply it by itself, and bring that many sacks. An hour late makes one sack, half an hour makes $\tfrac12\cdot\tfrac12=\tfrac14$ of a sack. Whoever comes early must pay as well, because then the quay is not free yet. Oliver was to store the fees of the last 200 salt boats, one bag for each boat, light or heavy, and he had built four boxes for them: one for fees up to $\tfrac14$ of a sack, one for fees over that and up to $\tfrac12$, one from there up to $\tfrac34$, and one from there up to 1. Each box held 50 bags. For the salt quay has no chain, the boat comes at any moment between an hour too early and an hour too late, and all these moments are equally likely. So, he thought, all fees must be equally likely too.

| Fee in sacks | up to 1/4 | over 1/4, up to 1/2 | over 1/2, up to 3/4 | over 3/4, up to 1 |
|---|---:|---:|---:|---:|
| Bags | 100 | 41 | 32 | 27 |

![Figure 1. Oliver's boxes for 50 bags each. The first one gets 100.](figs/01-en.svg)

## Go back to the delays

Nothing was wrong with the boat. But chance decides only the delay. The fee is calculated from it afterwards. So one can go back from each fee to the delays that belong to it.

When does a boat pay at most $\tfrac14$ of a sack? When it is at most half an hour late, or at most half an hour early. That is a whole hour, from 3.40 to 4.40, out of the two hours from 3.10 to 5.10. Half of all the boats go into the first box.

For the second box one needs the delays whose square lies over $\tfrac14$ and is at most $\tfrac12$. The square root of $\tfrac12$ is about 0.707, and 0.707 of an hour is 42.4 minutes. So it is the boats that miss the time by 30 to 42.4 minutes, and that is only about 12.4 minutes on each side.

| Fee in sacks | Minutes late or early | Both sides together, about | Chance |
|---|---|---:|---:|
| up to 1/4 | 0 to 30 | 60 | 0.5 |
| over 1/4, up to 1/2 | 30 to 42.4 | 24.9 | 0.207 |
| over 1/2, up to 3/4 | 42.4 to 52 | 19.1 | 0.159 |
| over 3/4, up to 1 | 52 to 60 | 16.1 | 0.134 |

![Figure 2. Above, the two hours in which the boat can come. Below, the fees: on the left those of the early boats, on the right those of the late ones. Equal pieces of fee come from very unequal pieces of time, and each fee comes from two sides.](figs/02-en.svg)

Of 200 boats this gives 100, about 41, about 32 and about 27. The boxes had counted correctly.

## The safe way

Now for each fee at once. Let $X$ be the delay in hours and $Y=X^2$ the fee in sacks. Take a number $y$ from 0 to 1 and ask, as in tale 3.3, for the chance of at most $y$. The fee is at most $y$ if the delay lies between $-\sqrt y$ and $\sqrt y$. This piece is $2\sqrt y$ hours long, and the chance lies on it with the thickness $\tfrac12$ for each hour. So the distribution function of the fee is

$$F_Y(y)=2\sqrt y\cdot\tfrac12=\sqrt y$$

![Figure 3. The rule as a curve. Below the height 1/4 lie all the delays from half an hour early to half an hour late.](figs/03-en.svg)

Try it with $y=\tfrac14$: the root is $\tfrac12$, and that is the first box. From tale 3.5 we know how to get the thickness from $F_Y$: it is the slope. How steep is $\sqrt y$ at $\tfrac14$? Go 0.01 to the right. There $\sqrt{0.26}$ is about 0.5099, so the curve has climbed 0.0099 on a way of 0.01, and the slope is about 1. The volume N1 gives a formula for each $y$, and at $\tfrac14$ it gives $\tfrac1{2\cdot0.5}=1$ as well:

$$f_Y(y)=\frac1{2\sqrt y}\qquad\text{for } 0<y<1$$

At $y=1$ the thickness is $\tfrac12$ for each sack, at $\tfrac14$ it is 1, at $\tfrac1{100}$ it is already 5. Towards 0 it grows above every number. And still the jar of chance is not used up there, because the area from 0 to $y$ is only $\sqrt y$, and this becomes small together with $y$.

![Figure 4. The thickness of the fee. The darker area up to 1/4 is 1/2, although this piece is only a quarter of the width.](figs/04-en.svg)

The safe way always goes like this: first the question "at most $y$?", then all the $x$ that belong to it, then their chance, and the slope only at the end. (One must be allowed to ask about the set of these $x$. For a rule without jumps that is so, and also for a rule that only ever goes up, or only ever goes down. The handbook proves both, and we take it on trust.)

::: {.verse}
**Four Boxes**

| He built four boxes, each the same,
| One for each quarter of the fee.
| To every box a like share came,
| He thought, and went to have his tea.
|
| Be half an hour late, and pay
| A quarter sack, the rule is plain.
| Be half an hour early: they
| Will ask a quarter sack again.
|
| An hour of boats, from left and right,
| Went to the first and filled it high.
| One hour was left. He saw that night
| Three boxes share it, and knew why.
:::

## The short way, and what it loses

Oliver found the safe way too long. A fee $y$ comes from the delay $\sqrt y$. The thickness there is $\tfrac12$. So the thickness of the fee is $\tfrac12$ as well. Finished.

There is a quick test for this. The fees run from 0 to 1, and with the thickness $\tfrac12$ everywhere the area is $\tfrac12$. But all the chance together must be 1. Half of it is gone. Alice asked where he had put it, and he looked into his shoes.

He had lost two things. The first is easy to find: the fee $y$ comes from *two* delays, $\sqrt y$ and $-\sqrt y$. He had forgotten all the boats that come too early. But with them he gets 1 everywhere, and the first box would still hold 50 bags. The second loss is better hidden, and to see it we need a watch.

The skipper of the salt boat has a watch that once fell into the brine. Since then it has run at double speed, and at 4.10 it shows 5.10. For a delay of $x$ hours it shows a delay of $2x+1$. The true loaf goes from $-1$ to 1 and is two hours long. On the watch it goes from $-1$ to 3 and is four hours long. But it is the same jam. On twice the length it lies only half as thick, $\tfrac14$ in place of $\tfrac12$.

![Figure 5. The same jam on the true loaf and on the loaf of the wet watch. Twice as long, half as thick, the same area.](figs/05-en.svg)

**A rule that stretches makes the jam thinner. A rule that presses together makes it thicker.** The watch stretches everywhere by the same factor. The square does not. Around the delay 0 it presses hard: all the delays up to 6 minutes, a tenth of an hour, have fees up to $\tfrac1{100}$. Far outside it stretches.

![Figure 6. Delays at equal distances and their fees. Near 0 the fees crowd together.](figs/06-en.svg)

How much, near the fee $y$? We have measured it already. The fees from 0.25 to 0.26 come from the late delays from 0.5 to 0.5099. So a piece of fee of the length 0.01 gets the jam from a piece of time of the length 0.0099, and the factor is about 1. The root leads back from the fee to the delay, so call it the *way back*. The factor is the slope of the way back, $\tfrac1{2\sqrt y}$. Now nothing is missing, one part for the late boats and one for the early ones:

$$\tfrac12\cdot\tfrac1{2\sqrt y}+\tfrac12\cdot\tfrac1{2\sqrt y}=\tfrac1{2\sqrt y}$$

This is what the safe way said.

## When each fee has only one delay

If a rule $g$ gives different values to different $x$, there is one way back only. Call it $h$. Then the short way becomes one line: the thickness at the place one comes from, times the factor of the way back.

$$f_Y(y)=f_X(h(y))\cdot|h'(y)|$$

The bars around $h'(y)$ mean that a minus sign is left out, because a rule may also turn left and right around. For the watch, $h(y)=\tfrac{y-1}2$ has the slope $\tfrac12$, and $\tfrac12\cdot\tfrac12=\tfrac14$. For the square one may use this line only on each side by itself, and then one must add.

With bars it is easier still. Bars have no width, so nothing can be stretched. For the noon ferry the ferryman once put out exactly one cushion, whoever might come, and Oliver wrote down the square of the mistake, $(x-1)^2$, for $x$ passengers. With 1 passenger it is 0, with 3 passengers it is 4, but 0 passengers and 2 passengers both give 1. These two bars stand on top of each other: $\tfrac18+\tfrac38=\tfrac48$.

| Passengers | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Chance | 1/8 | 3/8 | 3/8 | 1/8 |
| Square of the mistake | 1 | 0 | 1 | 4 |

![Figure 7. Bars that arrive at the same number are added.](figs/07-en.svg)

## The road so far

![Figure 8. The safe way, and what the short way must not forget.](figs/08-en.svg)

Alice turned the pencil in her fingers. The skipper's delay lies evenly on its two hours, and one short rule had made something quite uneven out of it. Is there also a rule that makes the delay of the lamp ship out of an even number, with a whole quarter at 4.10 exactly?

## The mathematical secret

> Let $X$ be a random variable and $Y=g(X)$, where the rule $g$ is continuous or goes only one way. Then $Y$ is a random variable, and one finds its distribution by
>
> $$F_Y(y)=\mathbb P(g(X)\le y).$$
>
> 1. If $X$ has a density and $Y=aX+b$ with $a>0$, then $f_Y(y)=\frac1a\,f_X\!\left(\frac{y-b}a\right)$.
> 2. Let $X$ have a density that is continuous on an open interval $I$ and 0 outside. Let $g$ have a continuous slope on $I$ that is never 0, and let $h$ be the way back. Then $f_Y(y)=f_X(h(y))\,|h'(y)|$ for each $y$ that $g$ reaches from $I$, and 0 for the others.
> 3. If $X$ is discrete, then $\mathbb P(Y=y)$ is the sum of all $\mathbb P(X=x)$ with $g(x)=y$.

How to read the signs: $F_Y$ and $f_Y$ are the distribution function and the density of $Y$, and the small letter below only says whose they are. $|h'(y)|$ is the slope of the way back without its sign. If $g$ reaches a value from several sides, line 2 does not hold. Then use $F_Y$, or cut $I$ into pieces and add.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A rule changes the thickness | One box overflows, three are not full | Do not trust "equally likely" after a calculation |
| The safe way | A strip of time for each box | Find the distribution for each rule |
| Two ways back | Half an hour early, half an hour late | Forget no part |
| Stretching | The wet watch | Longer loaf, thinner jam |
| Test by the area | Half of the chance is gone | Find a wrong density in one line |
| Bars that meet | Too many and too few cushions | Do the same for whole numbers |

## Think about it

1. Oliver wants to keep four boxes for 50 bags each. Where must he put the borders between the fees?
2. The harbour master changes the rule. Now the fee is the delay itself, without its sign: half an hour early or late costs half a sack. Are all fees up to 1 equally likely now?
3. $X$ lies between 0 and 1, and no place is better than another. What is the density of $3X+2$?

::: {.answers}
**Answers.** 1. Each box shall get a quarter of the boats, so $\sqrt y$ must be $\tfrac14$, $\tfrac12$ and $\tfrac34$. The borders are $\tfrac1{16}$, $\tfrac14$ and $\tfrac9{16}$ of a sack. 2. Yes. At most $y$ means a delay from $-y$ to $y$, and this has the chance $2y\cdot\tfrac12=y$. The slope is 1 everywhere. There are still two ways back, but nothing is stretched or pressed. 3. It lies between 2 and 5, and the loaf is three times as long. So the density is $\tfrac13$ there and 0 elsewhere.
:::

## History notes

**Where does the sun shine most?** One can draw the light of the sun as a curve over the wavelength or as a curve over the frequency. The frequency is a fixed number divided by the wavelength, so this is the same light with another rule. For a glowing body at 5800 degrees on the Kelvin scale, about as hot as the surface of the sun, the first curve has its peak at a wavelength of about 500 nanometres, in the middle of the visible light. The second curve has its peak at 880 nanometres, in the infrared, which no eye sees. Both are right. The peak of a density belongs to the unit in which one measures. What agrees is the area over a piece of wavelengths and over the piece of frequencies that belongs to it.

*Source: J. M. Marr and F. P. Wilkin, "A better presentation of Planck's radiation law", American Journal of Physics 2012, arXiv:1109.3822, opened on 31 December 2026.*
