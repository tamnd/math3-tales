---
title: A Little Here, a Little There
form: 2
quote: "I was told that the water would be kept at forty. Nobody told me how still forty is."
by: "The duck, as far as anyone could understand her"
---

The duck had built her nest at forty-one centimetres, and she had not asked anybody. It sat in the reeds of the pond beside the gauge house, and the water of the pond stood at forty. That left her one centimetre.

The pond is fed from the river through a gate, and the gate is moved by an iron wheel with notches. Gelsoth has a table for it. When the wheel stands at $x$ notches, the water in the pond comes to rest at $10\sqrt x$ centimetres.

| Wheel, in notches | 0 | 1 | 4 | 16 | 25 | 100 |
|---|---:|---:|---:|---:|---:|---:|
| Pond, in cm | 0 | 10 | 20 | 40 | 50 | 100 |

![Figure 1. The pond beside the gauge house. The wheel stands at 16, the water at 40 and the nest at 41.](figs/01-en.svg)

So the wheel had to stay at $16$ until the eggs were hatched. But the river pushes at the gate, the iron grows warm at midday, and no hand in the world can put a wheel at exactly $16$. How exact is exact enough for a duck?

## The hand and the water

Oliver's first plan was to allow no movement of the water at all. He turned the wheel to what he took for $16$ and measured. Gelsoth, who has better eyes, read $16.1$ on the wheel, and the water stood at about $40.12$. Oliver tried again. Whatever he did, the wheel was a little off, and so was the water. He asked for something that no pond can give.

What he could ask for was less. If the hand is only a little wrong, is the water only a little wrong? This can be played as a bet, just like the bets of the brass wire. Gelsoth names a closeness for the water. Alice names a window for the hand.

He named $1$ centimetre, for the sake of the duck. The water may stand between $39$ and $41$. The wheel gives $39$ at $\frac{39^2}{100}=15.21$ notches and $41$ at $\frac{41^2}{100}=16.81$. So a hand that stays within $0.79$ of a notch is good enough. Then he named a millimetre. Now the water must stay between $39.9$ and $40.1$, the wheel between $15.9201$ and $16.0801$, and Alice named $0.079$. She had a smaller window for each smaller closeness, and never came to an end of windows.

![Figure 2. The height of the pond for each position of the wheel. A band of 1 centimetre around 40 is served by a window around 16.](figs/02-en.svg)

This is the property that the duck needs. A function $f$ is **continuous** at a place $a$ if for each closeness $\varepsilon$ around the value $f(a)$ there is a window $\delta$ around $a$ in which all values are that close. A little here gives only a little there, and "a little there" is named first.

## Three things that must be right

It is the old bet with two small changes. The number in the middle is no longer some number that one has to find. It is the value at the place itself. And the place itself may be looked at. So continuity asks for three things: there is a value, there is a limit, and they are the same number.

$$\lim_{x\to a}f(x)=f(a)$$

Each of the three can be missing. On the sheet of Monday the wire hid noon, so there was a limit of $240$ and no value. When we let the old blot count as a value, there were both, $240$ and $318$, but not the same. On Friday, when the gate of the weir opened at noon, the water went from $230$ to $238$ at one stroke, and there was no limit.

![Figure 3. Three sheets on which something is missing at noon, and one on which nothing is.](figs/03-en.svg)

On the fourth sheet nothing is missing. That is the sheet from which Gelsoth had taken the wire. The value stands where all its neighbours say that it should stand, and at such a place the curve is continuous.

::: {.verse}
**The Duck's Conditions**

| I do not ask for water still as glass,
| I know a river has its ups and downs.
| A little more, a little less may pass,
| But not the sort of more in which one drowns.
|
| Say first how high the water is to stray,
| Then hold the wheel as firmly as you must.
| One finger I can bear on any day.
| It is the sudden bucket I distrust.
:::

## The same hand in other places

Tables convince a duck, but Alice wanted a rule for all closenesses at once. The trouble is the root. She did with it what Professor Abel had done on the paper with the garden, and multiplied by the sum of the two roots:

$$\sqrt x-\sqrt a=\frac{x-a}{\sqrt x+\sqrt a}$$

The lower part is at least $\sqrt a$. So the water, which is ten times the root, is wrong by at most $\frac{10}{\sqrt a}$ times the mistake of the hand. At $16$ notches this is $2.5$ centimetres for each notch. The window $\delta=\dfrac{\varepsilon\sqrt a}{10}$ always wins, at each place $a$ above $0$. For $1$ centimetre at $16$ it says $0.4$ of a notch, which is stricter than the $0.79$ we found before. That does no harm. A bet needs a window that is small enough, and nobody asks for the largest.

| Wheel at | Water at | The rule names | The largest window |
|---:|---:|---:|---:|
| 100 | 100 cm | 1 | 1.99 |
| 16 | 40 cm | 0.4 | 0.79 |
| 1 | 10 cm | 0.1 | 0.19 |
| 0 | 0 cm | (no answer) | 0.01 |

Look at the third column. The closeness is $1$ centimetre in every line, and the window is different in every line. High up a careless hand will do. Near the bottom the same hand is much too rough.

The last line was found by Oliver, and not on paper. In autumn the gate is closed and the pond is empty, and he had climbed in to rake up the leaves. A closed gate, he thought, is the one place where nobody has to be careful. He leaned the rake against the wheel. The wheel moved by a quarter of a notch, and he raked on. A quarter of a notch gives $10\sqrt{0.25}=5$ centimetres of water, and that is just enough to fill two shoes.

![Figure 4. The same band of 1 centimetre at four places. The window becomes narrower and narrower towards the closed gate.](figs/04-en.svg)

At $0$ the rule of Alice divides by nothing and is silent. But the water stays below $\varepsilon$ if $10\sqrt x<\varepsilon$, that is, if $x<\left(\frac\varepsilon{10}\right)^2$. For one centimetre this is a hundredth of a notch. So the pond is continuous at $0$ too, and it is only much harder to be careful there. The window may depend on the closeness, and it may also depend on the place.

At $0$ we also see that only positions which exist are counted. The wheel cannot go below $0$, so the window reaches to one side only. The places where a function has values are its **domain**, and all talk about continuity is about the function on its domain. The miller has an old wheel that clicks and can stand only at whole notches. Is his pond continuous at $16$? Alice names a window of half a notch. In it there is one single position, $16$ itself, and there the water is right to the last hair. She wins every bet. A place without near neighbours has nobody who could disagree with it.

![Figure 5. The wheel that clicks. In a window of half a notch around 16 there is no other point.](figs/05-en.svg)

## Many at one blow

Must one play a bet for every function in the world? The rules for limits do most of the work. If $f$ and $g$ are continuous at $a$, their limits there are their values. The limit of the sum is the sum of the limits, and so it is the value of the sum. The same goes for products, and for quotients if the lower value is not $0$. The function $x$ is continuous, because the window can be as large as the closeness. A fixed number never moves. From these two we can build every polynomial, so **every polynomial is continuous at every place**. The size $|x|$ is continuous as well, since two numbers are never closer to each other than their sizes are.

One way of building is still missing, and it stood behind the reeds. The water of the pond drives a small mill. At a height of $y$ centimetres the mill turns $\dfrac{y^2}{80}$ times a minute, so at $40$ centimetres it turns $20$ times. The wheel moves the pond, and the pond moves the mill. The miller wanted his $20$ turns kept to within $1$. How careful must the hand at the wheel be?

Alice began at the end of the chain.

- The mill stays between $19$ and $21$ turns if the pond stays within $0.9$ centimetres of $40$.
- The pond stays within $0.9$ centimetres of $40$ if the hand stays within $0.7$ of a notch of $16$.

The window of the second machine is $0.9$. She gave this number to the first machine as its closeness, and the first machine answered with its own window. Nothing else is needed for a chain: **if $g$ is continuous at $a$ and $f$ is continuous at $g(a)$, then the chain $f(g(x))$ is continuous at $a$**.

![Figure 6. The chain, read from right to left. The closeness of the mill gives a window for the pond, and this window is the closeness for the wheel.](figs/06-en.svg)

It matters that the second machine is continuous. Suppose that a lamp burns whenever the water is not at exactly $40$, and is dark at $40$. Write $1$ for burning and $0$ for dark. At all heights near $40$ the lamp gives $1$, so its limit there is $1$. Now let the pond stand at $40$ and not stir at all. The limit of the pond is $40$, and yet the lamp gives $0$ all the time. The lamp is not continuous at $40$, and so one may not carry a limit through it.

## What one centimetre is good for

The duck did not care about the mill. She wanted to know one thing: does the water stay below $41$? At $16$ notches it is at $40$, so there is a margin of $1$ centimetre. Take the margin as the closeness, and the bet gives a whole window in which the water stays below her nest.

This works with every margin. If the pond stood at $40.9$, or at $40.999$, there would still be some margin, and so there would still be a window, only a smaller one. **If a continuous function is below a line at one place, it is below the line in a whole window around that place.** The same is true above a line. So if the value is greater than $0$ at one place, it is greater than $0$ at all places near by.

![Figure 7. The margin of the duck. Because the water is below 41 at one position of the wheel, it is below 41 in a whole window.](figs/07-en.svg)

Continuity is at work wherever somebody measures. No ruler gives an exact number, and no calculator holds the whole of $\sqrt2$. If we put $1.41$ in its place in a formula and get a useful answer, we have trusted that the formula is continuous there. Then the answer can be made as good as we like by using more digits. Without continuity a last digit could change everything, and there would be no sense in measuring at all.

## The road so far

![Figure 8. How to see that a function is continuous at a place.](figs/08-en.svg)

The miller sings while he works. His song goes backwards, as Alice's calculation did.

::: {.verse}
**The Miller's Chain**

| My stone goes round the way it must
|     As long as nothing stirs the pond.
| The pond keeps quiet, if I trust
|     The hand that holds the wheel beyond.
|
| So ask the stone what it can bear,
|     And ask the pond what that will need,
| Then climb the bank, and stand up there,
|     And hold the wheel, and mind the reed.
:::

In June there were seven ducklings, all dry when they chose to be. Oliver bought new shoes. Gelsoth hung up the sheet without a fault, next to the three with something missing, and looked along the row for a long time. If three things must be right, in how many ways can it go wrong?

## The mathematical secret

> **Continuity at a place.** Let $f$ be a function with domain $D$, and let $a$ be in $D$. Then $f$ is continuous at $a$ if for each $\varepsilon>0$ there is a $\delta>0$ such that
>
> $$|f(x)-f(a)|<\varepsilon\quad\text{for all }x\text{ in }D\text{ with }|x-a|<\delta$$
>
> If $D$ has other points in every window around $a$, this says the same as $\lim\limits_{x\to a}f(x)=f(a)$. If $a$ stands alone in some window, $f$ is always continuous at $a$. A function is **continuous** if it is continuous at each place of its domain.
>
> **With walkers:** $f$ is continuous at $a$ if and only if $f(x_n)\to f(a)$ for each sequence $x_n\to a$ in $D$.
>
> **Building:** sums, products, multiples and chains of continuous functions are continuous. So are quotients where the lower value is not $0$. Polynomials, $|x|$ and $\sqrt x$ are continuous on their domains.
>
> **Margin:** if $f$ is continuous at $a$ and $f(a)>0$, there is a window around $a$ in which $f(x)>\frac{f(a)}2>0$.

How to read the signs: $f(x)$ is the value of $f$ at $x$, and $f(g(x))$ means that $g$ works first and $f$ works on its result. In the last line the margin $f(a)$ is cut in half, and the half is taken as the closeness. The walkers may stand on $a$ here, because the value at $a$ is no longer hidden. If $x_n\to a$, one may take the limit inside: $\sqrt{16+\frac1n}$ goes to $\sqrt{16}=4$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Continuous at a place | A hand on a wheel, water that hardly stirs | Trust a value that is only nearly exact |
| Three demands | The row of four sheets | Find out what is missing |
| Window and place | The rake at the closed gate | Remember that the window can change from place to place |
| Lonely place | The wheel that clicks | Ask for the domain first |
| Chain | Mill, pond, wheel, read from the end | Put continuous things one behind the other |
| Margin | The duck's centimetre | Turn one good point into a whole good window |

## Think about it

1. The wheel stands at $4$ notches, and the water may be wrong by $1$ centimetre. Which window does Alice's rule name, and what is the largest window?
2. On the sheet of Monday we may write any one number at noon. For which number is the curve continuous there?
3. Each of two functions is not continuous at $0$. Can their sum be continuous at $0$?

::: {.answers}
**Answers.** 1. The rule names $\frac{1\cdot\sqrt4}{10}=0.2$. The water is between $19$ and $21$ if the wheel is between $3.61$ and $4.41$, so the largest window is $0.39$. 2. Only for $240$, the limit. Every other number is a blot. 3. Yes. Think of the two arms of the river on the day of the lock: one jumps down by $5$, the other jumps up by $5$. If each value at noon is the one after the jump, the sum stands at $236$ all the time.
:::

## History notes

**A proof that stopped in the middle.** In the 1890s René Baire was the best student in the written part of a great examination in Paris. In the oral part he was asked to prove that the exponential function, a well-known one, is continuous. He gave a proof that he had learned at school, and in the middle of it he saw that it was only an artifice, because it hardly used how the function is defined. The examiners were hard on him, and he was very disappointed. Then he went back to his notes and began to study continuity for functions of every kind. His thesis on discontinuous functions followed in 1899. The question had been about one function, and the bet of this tale can be played with all of them.

*Source: J. J. O'Connor and E. F. Robertson, "René-Louis Baire", MacTutor, University of St Andrews.*
