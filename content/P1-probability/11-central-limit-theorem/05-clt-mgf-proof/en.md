---
title: Why Always This One
form: 2
quote: "Two hats went in and one came out, and the one was neither of them. I am still thinking about it."
by: "A gentleman at the second-hand stall"
---

Among the lamps and the old coats at the second-hand stall there was a box with a crank. It had two funnels at the top, a drawer at the bottom and a notice on the front: *Two in, one out. If it comes out unchanged, you get your money back.* The market master did not like the look of that. A notice at his market must be true, and money that is promised must be there. So he wanted to know when the stall would have to pay. Is there anything at all that goes into this box and comes out as it was?

![Figure 1. The box with the crank. Two copies of a law go in at the top, and one law comes out at the bottom.](figs/01-en.svg)

The box takes laws. Whoever has a law with the mean 0 and the spread 1 may put it in. The box makes two independent numbers with this law, adds them, and divides the sum by $\sqrt2$. In the drawer lies the law of the result. Why by $\sqrt2$? Because the variances of independent numbers are added, $1+1=2$, so the spread of the sum is $\sqrt2$. After the division it is 1 again. The box cheats nobody about the mean and the spread. What it does to the shape is another matter.

## Money back

Alice put in a coin with the numbers $1$ and $-1$. Two of them add up to 2, 0, 0 or $-2$, so in the drawer lay a law with three places instead of two: $\sqrt2$, 0 and $-\sqrt2$, with the chances 1/4, 1/2 and 1/4. That was not the same, so there was no money back. The market wheel with its fields 0, 0, 0, 1 and 4 went in, brought to the mean 0 and the spread 1, and it came out with six places. Whatever they tried came out changed, and the stall seemed to be safe.

Then Oliver put in the hill. Its hanger is $e^{t^2/2}$, as we know from chapter 9. The box divides by $\sqrt2$, so an $x$ comes out as $x/\sqrt2$ and has the weight $e^{t\cdot x/\sqrt2}$. This is the old weight of $x$, taken at $t/\sqrt2$ and not at $t$. So each of the two copies contributes the hanger of the hill at $t/\sqrt2$, and that is $e^{t^2/4}$. The copies are independent, so we multiply:

$$e^{t^2/4}\cdot e^{t^2/4}=e^{t^2/2}.$$

It is the same hanger, so it is the same law. The hill had gone in and the hill came out. The stall paid, and Oliver put in the hill again.

That was not the end of it. Somebody took the wheel out of the drawer and put it in once more, and then again. After one pass it is the sum of two turns, after two passes the sum of four, after three of eight, always divided by the right root. After $k$ passes $n=2^k$ turns are in it, and the drawer holds the standardized sum $Z_n$ of 11.1.

![Figure 2. Above, the wheel goes through the box four times, and 1, 2, 4, 8 and 16 turns are in it. Below, the hill goes through, and nothing happens to it.](figs/02-en.svg)

After four passes one could already take it for the hill, and the stall began to be afraid. If each law ends as the hill, then sooner or later each one comes out nearly unchanged. We know from the board, from the wheel and from the coins that it looks like this. Now we want the reason. Why does the box throw away the shape of the wheel, and why does it stop at this one hill?

::: {.verse}
**The Box with the Crank**

| Put in two dice and turn the crank,
|     And out comes something new:
| A single roof with one sharp top,
|     Made from the flat bars of two.
|
| Put in two roofs and turn again.
|     The corners wear away.
| Put in the hill, and what comes out
|     Is what went in today.
|
| "I'll pay you back," the notice says,
|     "If nothing has been done."
| Of all the laws that travel through
|     It has to pay for one.
:::

## What a hanger is made of

We take the hanger of a single number $Y$ apart. $Y$ has the mean 0 and the spread 1, and it has a hanger on some interval around 0. Let $s$ be a small number. From calculus we know the series

$$e^{u}=1+u+\frac{u^2}2+\frac{u^3}6+\dots$$

Put $u=sY$ and take the mean of each part; chapter 9 has shown that this is allowed for a law with a hanger. Then the hanger is

$$1+s\cdot\text{mean}+\frac{s^2}2\cdot\text{mean of }Y^2+\frac{s^3}6\cdot\text{mean of }Y^3+\dots$$

This is a list of luggage. The first part says where the law stands. The second says how wide it is. In the third sits everything lopsided: if a law has a longer tail on the right, the cubes of the large numbers win, and the mean of $Y^3$ is positive. The parts after that describe the finer things.

The sum of $n$ such numbers is divided by $\sqrt n$, so each number is weighed at $s=t/\sqrt n$. Then $n$ equal hangers are multiplied. Now $1.001^3$ is a little more than 1.003: if one multiplies numbers near 1, the small parts beside the 1 are nearly added. So each part of the list is taken $n$ times. Hence a part with $s$ gets the factor $n/\sqrt n$, a part with $s^2$ gets $n/n$, and so on.

| Part | What it says | Factor for n numbers | After ten passes, n = 1024 |
|---|---|---:|---:|
| s | mean | √n | 32 |
| s² | width | 1 | 1 |
| s³ | lopsidedness | 1/√n | 0.031 |
| s⁴ | finer shape | 1/n | 0.001 |

The third column explains the box. The first part grows without end. So the mean must be subtracted before, or everything runs away. The second part gets the factor 1, and it is the only one that passes the box unharmed. The third part becomes smaller at each pass, the fourth still faster, and so do all the later ones. So the box cannot keep the shape of the wheel: all that describes the shape belongs to $s^3$ or to a higher power, and there each factor becomes smaller and smaller.

![Figure 3. What the box does to the four parts. Only the width stays as it is.](figs/03-en.svg)

"Then only the width is left," said Oliver, "and all of them have the width 1." So it is. The mean of $Y^2$ is the variance, because the mean is 0, and the variance is 1. What remains of the hanger of one number is $1+\frac{s^2}2$, and with $s=t/\sqrt n$ this is

$$1+\frac{t^2}{2n}.$$

"But there are infinitely many parts that die out," said Alice. "If each of them is small, can they not be large together?" This must indeed be answered. Make $s$ ten times smaller. Then the part with $s^3$ becomes 1000 times smaller, and each later part shrinks still more. So all of them together, even if we count each without its sign, become at least 1000 times smaller, but $s^2$ only 100 times. Therefore the whole rest is small against $s^2$.

Now we need the rule of 11.4, in which the bracket creeps towards 1 while the power grows. If $c_n$ settles down to $c$, then $\left(1+\frac{c_n}n\right)^n$ tends to $e^c$. Here $c_n$ is $\frac{t^2}2$ plus the parts that die out, and so

$$\left(1+\frac{c_n}n\right)^n\to e^{t^2/2}.$$

This is the hanger of the hill. By the continuity theorem the laws come near to the hill too, and because the hill has no jump, the largest gap goes to 0. That is the central limit theorem for each law with a hanger. Two things we took on trust: the continuity theorem, and from chapter 9 that one may take the mean part by part.

## The wheel in numbers

Let us watch it with the wheel at $t=1$. For one turn, the number of buns minus 1, divided by 1.549, has the values $-0.645$ three times, 0 once and 1.936 once. The mean of the cubes is 1.291. So the lopsided part is $1.291/6=0.215$ for one turn, and for $n$ turns it is divided by $\sqrt n$.

| Turns n | Width part | Lopsided part | c, all parts together | Hanger |
|---:|---:|---:|---:|---:|
| 1 | 0.5 | 0.2152 | 0.9015 | 1.9015 |
| 16 | 0.5 | 0.0538 | 0.5621 | 1.7376 |
| 100 | 0.5 | 0.0215 | 0.5228 | 1.6844 |
| 10 000 | 0.5 | 0.0022 | 0.5022 | 1.6523 |
| hill | 0.5 | 0 | 0.5 | 1.6487 |

For a single turn the finer parts are still large, $0.9015-0.5-0.2152$, but for 100 turns only 0.0013 of them is left. After that it is the lopsided part that keeps the wheel away from the hill, and it goes slowly. To make it ten times smaller, one needs a hundred times as many turns. For a coin the third part is 0 from the start, since left and right are alike. That is why the coins were so quick.

![Figure 4. The logarithm of the hanger, for the coin and for the wheel. For the hill it is t²/2, the dashed curve. The coin comes from below, and the wheel comes from above and more slowly.](figs/04-en.svg)

## The wheel in the mirror

On the other side of the market a second wheel had appeared, with the fields 2, 2, 2, 1 and $-2$. On the last field a customer must bring two buns back. The mean is $(2+2+2+1-2)/5=1$, the same as before. The distances from the mean are 1, 1, 1, 0 and $-3$, so the variance is $12/5=2.4$, and this is also the same. The shape is the first wheel in a mirror. Its lopsided part is $-0.215$.

How many buns does this wheel need for a hundred customers? Mean and variance are equal, so the hill is the same, and 131 buns are the right order here too.

| More buns than | First wheel | Wheel in the mirror | Hill |
|---|---:|---:|---:|
| 131 for 100 customers | 0.024 | 0.017 | 0.021 |
| 462 for 400 customers | 0.024 | 0.020 | 0.022 |

(A program has added up the wheels. The hill begins half a step later, at 131.5 and at 462.5, as with the boards of 11.3.) One wheel lies above the hill and the other below it, because their lopsided parts have opposite signs, and with more customers they draw together. This is what the theorem is good for: for a large heap it is enough to know two numbers of the law, the mean and the variance.

![Figure 5. The two wheels, each with its law for one turn, and below them the laws for a hundred turns. The mean and the variance are equal, so the hill is the same.](figs/05-en.svg)

## The road so far

![Figure 6. The way from the box to the proof.](figs/06-en.svg)

::: {.verse}
**Luggage**

| The mean is a trunk, and it grows on the way,
|     So leave it at home by the door.
| The width is a bag that will always weigh
|     The same as it weighed before.
|
| The crooked umbrella grows shorter each time
|     That somebody opens a gate.
| The hats and the feathers are first to be gone,
|     And nobody asks them to wait.
|
| So one with a die and one with a wheel
|     Arrive at the top of the hill,
| And open their bags, and the bags are the same,
|     And nothing is lopsided still.
:::

Now the market master knew when the stall must pay: for the hill, and for nothing else. But Oliver had put in the hill again and again, and so the master wrote below the notice: *Only once for each visitor.* The box, however, always gets two copies of the same law, and the empty hook on the office wall has never been inside, since a law without a hanger cannot be taken apart like this. At a real market apples, lamps and fish lie on one scale. What remains of the hill if the terms are not alike, and what if there is nothing to hang them on?

## The mathematical secret

> **Central limit theorem, with the moment generating function.** Let $X_1,X_2,\dots$ be independent with the same law, with the mean $\mu$ and the variance $\sigma^2>0$. Suppose that $\mathbb E\left[e^{tX_1}\right]$ is finite on an interval around 0. Then for each $x$
>
> $$\mathbb P\left(\frac{S_n-n\mu}{\sigma\sqrt n}\le x\right)\to\int_{-\infty}^x\frac1{\sqrt{2\pi}}e^{-u^2/2}\,du,$$
>
> and the largest gap between the two sides goes to 0.
>
> **The proof in three lines.** Let $Y=(X-\mu)/\sigma$ and let $t$ be fixed. Then
>
> $$M_Y(s)=1+\frac{s^2}2+(\text{a rest that is small against }s^2),$$
>
> $$M_{Z_n}(t)=M_Y\left(\frac t{\sqrt n}\right)^n=\left(1+\frac{c_n}n\right)^n,\qquad c_n\to\frac{t^2}2,$$
>
> so $M_{Z_n}(t)\to e^{t^2/2}$, and the continuity theorem gives the result.

How to read the signs: $S_n$ is the sum of the first $n$ numbers and $Z_n$ the standardized sum. $M_Y(s)$ is the hanger of one number on the ruler of spreads. "Small against $s^2$" means that the rest divided by $s^2$ goes to 0 if $s$ goes to 0; for the wheel the rest begins with $0.215\,s^3$. The independence is used when we multiply, and the same law when the product becomes a power.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The hill stays the same when two are added and shrunk | Money back | See why the hill can be a last station |
| A hanger is made of parts | A list of luggage | Separate the mean, the width and the shape |
| Only the part with s² has the factor 1 | The bag that keeps its weight | Understand why nothing else is left |
| The lopsided part goes like 1 over the root of n | A hundred times the turns, a tenth of the error | Judge how fast it goes |
| Only mean and variance count | The wheel in the mirror | One order for two wheels |

## Think about it

1. The box is built wrongly and divides by 2 and not by $\sqrt2$. What happens to a law with the mean 0 and the spread 1 if it goes through this box again and again?
2. A die has the mean 3.5. Somebody forgets to subtract it. Which part of the luggage then causes trouble, and what does one see?
3. Suppose that some law with a hanger, with the mean 0 and the spread 1, comes out of the right box unchanged. Why must it be the hill?

::: {.answers}
**Answers.** 1. The spread becomes $\sqrt2/2=0.71$ times as large at each pass, so it goes to 0, and all of the chance gathers near 0. After $k$ passes this is the mean of $2^k$ numbers, and it is the law of large numbers of chapter 10. 2. The first part, which gets the factor $\sqrt n$. The sum divided by $\sqrt n$ then has the mean $3.5\sqrt n$, and it runs away to the right. 3. If it comes out unchanged once, it does so each time. But after many passes it must be as near to the hill as we like, by the theorem. A law that does not move and comes as near as we like has been there from the beginning.
:::

## History notes

**A theorem found twice.** Alan Turing was born in 1912 in London. In 1935 King's College in Cambridge elected him as a fellow, for a dissertation with the title "On the Gaussian error function". In it he proved the central limit theorem. In this general form the theorem had been found some years before (11.6 tells of it), but he did not know this and discovered it by himself. In the next year he published the paper on computable numbers, and today his work counts as a foundation of computer science. The theorem itself has a longer history. De Moivre had the case of the coins in 1733, as 11.3 tells, and Aleksandr Lyapunov gave a proof with the characteristic function in two papers of 1900 and 1901.

*Source: J. J. O'Connor and E. F. Robertson, Alan Mathison Turing, and Aleksandr Mikhailovich Lyapunov, MacTutor, University of St Andrews.*
