---
title: Rain on the Snow
form: 2
quote: "The umbrella is not for me. It is for the calculation."
by: "Oliver, wet to the skin"
---

Oliver stood on the high snow field and held up the largest umbrella in the house, and under it was nothing but snow. He was protecting the formula. Since 17.2 he had known what becomes of 1,000 tonnes when a tenth of it goes per day, and it had taken him long enough. Now it was raining, and rain did not occur in his formula.

Professor Abel always marks off exactly 1,000 tonnes with poles, because he likes to begin with a round number. The field lies in the shade like the hollow of 17.2. The rain that falls on it freezes in the snow and stays there as part of the heap. At the start of day 0 not a drop was falling yet, but then it rained harder from day to day: on day $t$ it brought $t$ tonnes per day.

The wind turned the umbrella inside out after four minutes. So the rain had to go into the calculation after all.

## Just add it?

Alice had a plan. Without rain, $1000e^{-t/10}$ tonnes of the old snow are left. The rain is an area as in Chapter 11, and up to day $t$ it is $\frac{t^2}{2}$ tonnes. So one adds the two.

| Day | Old snow left | Rain fallen so far | Alice's sum | The field (tonnes) |
|---:|---:|---:|---:|---:|
| 0 | 1,000 | 0 | 1,000 | 1,000 |
| 10 | 368 | 50 | 418 | 405 |
| 20 | 135 | 200 | 335 | 249 |
| 30 | 50 | 450 | 500 | 255 |

At first it nearly fits. But by day 30 her sum has become almost twice as large as the field. Where is the rest of the rain? It has melted. A tonne that fell on day 5 has been snow like all other snow since day 5, and it has lost a tenth of itself per day as well.

![Figure 1. The field in the growing rain, and dashed Alice's sum. She forgot that the rain melts too, once it lies there.](figs/01-en.svg)

How much melts depends on all the snow, old and new. How much rain falls depends only on the day. So the rule has two parts:

$$y'=-\frac{y}{10}+t.$$

Could one sort it on the door of 17.3? If one divides by $y$, the rain on the other side becomes $\frac ty$, and there is the snow again. A sum cannot be sorted like a product. But the rule has another good property. In it $y$ and $y'$ stand alone, or times a factor that depends only on the day, like $\frac1{10}y$ or $t\,y$. Such a rule is called **linear**. The snowball $y'=y^2$ of 17.3 is not linear, because of the square.

## The glass once more

In 17.2 a glass helped, whose content $w=e^{t/10}$ grew at the rate at which the snow melted. Snow times glass stayed the same. What does it do in the rain? We carry the melting to the other side, $y'+\frac{y}{10}=t$, and take the product rule again:

$$(yw)'=y'w+\frac{yw}{10}=w\left(y'+\frac{y}{10}\right)=w\,t.$$

The melting has gone. Only rain times glass is left, and in this there is no $y$ any more. The product does not stay the same now, but we know its slope for each day, and from the slope Chapter 11 gives the product back. The factor $w$ is called an **integrating factor**, because after multiplying by it one can add up.

Why does this multiplying make sense? By day 10 a tonne of the first snow has melted down to $\frac1{2.72}$ of a tonne. A tonne of rain that falls on day 10 is still whole, so it is worth as much as 2.72 tonnes of the first snow. The glass counts in just this way. It stands at 1 on day 0 and at 2.72 on day 10. So it turns tonnes of different days into tonnes of the first snow, and these we may add.

![Figure 2. What a tonne of rain counts on the scale of the glass, depending on the day on which it falls.](figs/02-en.svg)

Now we add up the slope $t\,e^{t/10}$. By parts (Chapter 11) one gets $10t\,e^{t/10}-\int10\,e^{t/10}\,dt$, and this is $(10t-100)e^{t/10}$. The test is quick: its slope is $10e^{t/10}+(t-10)e^{t/10}=t\,e^{t/10}$. So the product is this function plus a fixed number. At the start it was $1000\cdot1$, and the function was $-100$, so the number is 1,100. We divide by the glass:

$$y=10t-100+1100\,e^{-t/10}.$$

On day 30 this is $200+54.8$, about 255 tonnes, as on the field. And as in 17.2 we did not ask which solution $y$ was. So there is no other one with this start.

When is there least snow? When it melts just as fast as it rains, so when $y=10t$. We put in our $y$, and $10t$ drops out on both sides: $1100\,e^{-t/10}=100$, so $t=10\ln11\approx24$. That is on day 24, with 240 tonnes. After that the field grows, in the middle of the thaw.

## The bare field next door

Next to the poles lay a field of the same size that the wind had swept bare. The same rain fell on it. It started with 0 tonnes. So the product was $0\cdot1$ at the start and the function again $-100$, and in place of 1,100 the number is 100.

| Day | Started with 1,000 | Started with 0 | Difference |
|---:|---:|---:|---:|
| 0 | 1,000 | 0 | 1,000 |
| 10 | 405 | 37 | 368 |
| 20 | 249 | 114 | 135 |
| 30 | 255 | 205 | 50 |
| 40 | 320 | 302 | 18 |

![Figure 3. Two fields in the same rain. Their difference melts like snow without rain, and both approach the same line.](figs/03-en.svg)

The last column is an old acquaintance. It is $1000e^{-t/10}$, the snow without any rain. This is no accident. Both fields get the same rain, so it drops out of the difference, and the difference only melts. From this follows a recipe for all starts at once: take one solution with rain, whichever you like, and add all solutions without rain.

$$\text{all solutions}=\underbrace{10t-100}_{\text{one with rain}}+\underbrace{C\,e^{-t/10}}_{\text{all without rain}}.$$

The line $10t-100$ is itself a solution. As a heap of snow it makes no sense before day 10, because it is below zero there, but as a member of the family it does its work. Only the piece $Ce^{-t/10}$ depends on the start, and it dies away. Lummane, who had been standing under the broken umbrella for a while, looked from one field to the other. On day 40, they said, one would still have to weigh them, 320 tonnes against 302. But if it went on raining like this until day 80, the difference would be a third of a tonne, and nobody could tell which one had been bare.

::: {.verse}
**Two Fields**

| One field was white, one field was bare,
|     The rain did not ask why.
| It gave to each an equal share
|     Of ice out of the sky.
|
| The white one lost, the bare one won,
|     The gap grew thin and low.
| Come back when eighty days are done
|     And guess. You will not know.
:::

## The corks forget nothing

Does every linear rule forget its start? In 17.1 it was the other way round. The basin had $y'=y-x$, and two corks at a distance of 20 centimetres were 4 metres apart in the end. This rule is linear too. We write it in the same form, one below the other:

| Rule | Factor before $y$ | What becomes of a difference |
|---|---:|---|
| Snow: $y'+\frac1{10}y=t$ | $+\frac1{10}$ | shrinks like $e^{-t/10}$ |
| Basin: $y'-y=-x$ | $-1$ | grows like $e^{x}$ |

The rain or the stones on the right side do not matter for this question, for they drop out of the difference. If the factor before $y$ is a positive number, two neighbours come closer, and the start is forgotten. If it is a negative one, they move apart, and a small difference at the start becomes a large one.

![Figure 4. On the left all solutions of the snow field run together. On the right those of the basin run apart.](figs/04-en.svg)

In a hospital the first case is wanted. A drip gives a patient 20 milligrams of a medicine per hour, and let the body remove a tenth of what is there per hour. The rule is $y'+\frac{y}{10}=20$. It has a solution that stands still, 200 milligrams: there exactly as much goes as comes. All others approach it, and the difference has the factor $e^{-t/10}$. But whoever starts at 0 has reached 90 percent of this level only after about 23 hours. If one cannot wait that long, one gives a large dose at the start, 200 milligrams at once, and lets the drip keep it there. That the body removes a fixed part is an assumption. It fits many medicines well and others not at all.

![Figure 5. The drip. Without a first dose the level is slow to come, with it the level is there at once.](figs/05-en.svg)

## The road so far

![Figure 6. Two ways from one rule. The factor gives each start its one solution, and the difference of two solutions tells what becomes of the start.](figs/06-en.svg)

On day 40 the professor pulled his poles out of the snow. The longest one was missing. It had slid down to the lake, and there it floated upright, with a good piece sticking out of the water. But it did not stand still. It went down, came up, went past the middle and came down again. Until now one number at the start was enough to fix a solution, and no solution ever swung to and fro. What kind of rule makes a thing come back?

## The mathematical secret

> **Linear differential equation of first order.** This is an equation $y'+p(x)\,y=q(x)$ with functions $p$ and $q$ that are continuous on an interval $I$. If $q=0$, it is called homogeneous.
>
> **Theorem.** Let $x_0$ be in $I$ and $P(x)=\int_{x_0}^xp(s)\,ds$. For each $y_0$ there is exactly one solution with $y(x_0)=y_0$. It exists on the whole interval $I$, and
> $$y(x)=e^{-P(x)}\left(y_0+\int_{x_0}^xe^{P(s)}q(s)\,ds\right).$$
>
> **Structure.** All solutions are one of them plus $Ce^{-P(x)}$ with any constant $C$. The one is called a particular solution, the whole family the general solution.

How to read the signs: $p$ is the factor before $y$, for the snow $\frac1{10}$, and $q$ is what comes from outside, the rain. $P$ adds up $p$ from the start on, so for the snow $P(t)=\frac t{10}$. The integrating factor $e^{P}$ is the glass.

*Proof.* Because $P'=p$, the product rule gives $(e^Py)'=e^P(y'+py)$. So $y$ is a solution exactly when $e^Py$ has the slope $e^Pq$. This function is continuous, so by the main theorem of Chapter 11 the functions with this slope are $\int_{x_0}^xe^{P(s)}q(s)\,ds$ plus a constant. At $x_0$ one has $e^{P(x_0)}y_0=y_0$, and this fixes the constant. Dividing by $e^P$ is always allowed, since $e^P$ is never 0.

So here the solution never ends too early, unlike the snowball $y'=y^2$ of 17.3. That one is not linear. If $p$ is not a constant, one looks at $P$: the start is forgotten when $P(x)$ grows beyond all bounds.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Linear equation | Snow that melts, and rain on it | Loss by size plus something from outside |
| Integrating factor | The glass that makes tonnes comparable | Turn the left side into one slope |
| One plus all homogeneous | Two fields, and the rain drops out | One solution is enough to get all |
| Fading of the start | Two fields that differ less and less | A steady dose, a steady room |
| Growing of the start | The corks of 17.1 | Know when a small mistake gets large |

## Think about it

1. Solve $y'+2y=4$ with $y(0)=0$. Which level do all solutions approach?
2. Solve $y'-\frac yx=x$ for $x>0$. Take $\frac1x$ as the factor.
3. A room follows the weather with a delay: $y'+y=\sin x$. Try $a\sin x+b\cos x$ as one solution. How far can two solutions with different starts still be apart at $x=5$?

::: {.answers}
**Answers.** 1. With the factor $e^{2x}$ one gets $(ye^{2x})'=4e^{2x}$, so $ye^{2x}=2e^{2x}-2$ and $y=2-2e^{-2x}$. All solutions approach 2. 2. $\left(\frac yx\right)'=\frac{y'}x-\frac y{x^2}=1$, so $\frac yx=x+C$ and $y=x^2+Cx$. 3. Putting it in gives $(a-b)\sin x+(a+b)\cos x$, and this is $\sin x$ for $a=\frac12$, $b=-\frac12$. So $y=\frac12(\sin x-\cos x)+Ce^{-x}$. The difference of two solutions has the factor $e^{-x}$, and at $x=5$ less than 0.7 percent of the difference at the start is left.
:::

## History notes

**The only one of twenty.** Alexis Clairaut's mother had twenty children, and he alone grew up. His father taught mathematics in Paris and educated him at home. Alexis learned to read from Euclid's *Elements*, and at 13 he read a paper on new curves to the Paris Academy. In 1739 and 1740 he published work on the integral calculus. In it he proved that there are integrating factors for solving differential equations of first order. Before that he had been in Lapland for more than a year with an expedition that measured the Earth.

*Source: J. J. O'Connor and E. F. Robertson, "Alexis Clairaut", MacTutor History of Mathematics, University of St Andrews.*
