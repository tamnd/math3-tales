---
title: The Curve That Fooled the Copyist
form: 2
quote: "I danced with everybody that night. It could not be avoided."
by: "A lady, about the Harvest Ball"
---

By ten o'clock every evening all the dancers were in the middle. They began along the walls, as is proper, and nobody pushed. But waltz after waltz they came nearer to each other, and with the last one forty couples stood in the space of six. The chairs came after them, and the lemonade had been there since nine.

The landlord of the dance hall blamed the copyist. In spring he had ordered the drawing of his floor, and it hung in the entrance: one straight line, forty metres long. The scrap from the nail in the middle of the old plan had shown a height of zero, a slope of zero and a bend of zero, and every number after that, down to the edge of the paper, was zero too. So each copy, with two numbers or with twenty, was the same level line. Only the corner where the promise belongs had stayed empty, and an empty corner is not noticed by anybody.

Now she stood in the hall with Alice, Oliver and a spirit level. Had she calculated wrong?

## What the spirit level said

In the middle of the hall the floor was level. Two metres away it was level. Oliver was already putting the instrument back into its case when Alice laid a long lath from the middle to the wall and looked underneath.

| Distance from the middle | Height of the floor |
|---|---:|
| 2 m | 0.000 000 000 01 m |
| 3 m | 0.015 mm |
| 5 m | 18 mm |
| 10 m | 37 cm |
| 20 m, at the wall | 78 cm |

![Figure 1. The hall from one wall to the other, with the heights drawn ten times too large. The dashed line is the copy. In the middle no eye can part the two. The dancers are not drawn to scale.](figs/01-en.svg)

The landlord was not surprised. Everybody walked uphill to the walls, he said, and everybody thought that the floor was old. But why did the drawing not show it? He brought the old plan from the cellar, or what the mice had left of its edge. There the builder had written down how high the floor is at the distance $x$. One unit of $x$ is ten metres, and the height is in metres:

$$f(x)=e^{-\frac1{x^2}}\quad\text{for }x\ne0,\qquad f(0)=0.$$

A minus in the exponent means one divided by the power. So $e^{-\frac1{x^2}}$ is $1$ divided by $e^{\frac1{x^2}}$. At ten metres, $x=1$, this is $\frac1e$, about $0.37$. At two metres, $x=0.2$, it is $1$ divided by $e^{25}$, and that is a number with eleven digits.

Below the formula stood in small letters: *So that they find each other.*

## The zeros were right

Oliver took it for certain that the copyist had read the scrap badly. A floor that climbs $37$ centimetres must have a number somewhere that is not zero. So they went through the numbers one by one.

The height in the middle is $0$. The slope there is what "height divided by distance" settles at. This is a question for the baskets of the last tale: is the height small beside $x$? And beside $x^2$, and beside $x^4$? They divided.

| Distance | $f(x)$ divided by $x^2$ | divided by $x^4$ | divided by $x^{10}$ |
|---|---:|---:|---:|
| 5 m, $x=0.5$ | 0.07 | 0.29 | 19 |
| 3 m, $x=0.3$ | 0.0002 | 0.002 | 3 |
| 2 m, $x=0.2$ | 0.0000000003 | 0.000000009 | 0.0001 |

The tenth power is already tiny there, and five metres out the floor is nineteen times as high as it. But at two metres the floor is far lower than this power too. Near enough to the middle it is lower than each power, however large, and the reason stands in the horn. The horn $e^t$ is the sum of all its pieces, and for positive $t$ all of them are positive. So $e^t$ is greater than each single one of them, for example greater than $\frac{t^6}{720}$. Now put $t=\frac1{x^2}$ and turn both sides upside down. The greater one becomes the smaller one:

$$e^{\frac1{x^2}}>\frac1{720\,x^{12}},\qquad\text{so}\qquad f(x)<720\,x^{12}.$$

Beside $x^{10}$ that is at most $720x^2$, and this goes to zero. For the hundredth power one takes a later piece of the horn. So there is a curve that rises, and near the middle it is lower than every power.

![Figure 2. The floor beside x squared and x to the fourth, up to ten metres. All three begin level. The floor stays down longest.](figs/02-en.svg)

From this the zeros follow. The height divided by $x$ goes to zero, so the slope in the middle is $0$. Outside the middle we use the chain rule. The slope of $-\frac1{x^2}$ is $\frac2{x^3}$, so the slope of the floor is $\frac2{x^3}\,f(x)$. To find the bend in the middle, one divides this by $x$. Now $f(x)$ is divided by $x$ four times, three times in the slope and once more here. But $f(x)$ divided by $x^4$ goes to zero, so the bend is $0$. Each further derivative only divides by $x$ a few times more, and $f$ is lower than every power. All numbers in the middle are zero. The copyist had read correctly.

::: {.verse}
**The Snail**

| The height was nought, the slope was nought,
|     The bend was nought again.
| So all of it was flat, she thought,
|     And drew it with a pen.
|
| But nought was nought beneath the nail.
|     Ten metres from the place
| The floor, as quiet as a snail,
|     Had climbed, and left no trace.
:::

## Why more zeros do not help

With the horn it was so simple. With each further number the mistake shrank, and after fourteen numbers the engraver could begin. Alice put the horn at its mouth and the floor at ten metres side by side.

| Copy | Mistake for the horn | Mistake for the floor |
|---|---:|---:|
| $T_1$ | 0.7183 | 0.37 |
| $T_3$ | 0.0516 | 0.37 |
| $T_5$ | 0.0016 | 0.37 |
| $T_9$ | 0.0000003 | 0.37 |

Each new piece for the floor is $0$. The copies $0$, $0+0$, $0+0+0$ settle down at once, as well as one can wish, only not at the floor. The remainder is the whole floor, and it stays $37$ centimetres.

![Figure 3. The mistake of the first ten copies. For the horn at its mouth it dies away. For the floor at ten metres it never moves.](figs/03-en.svg)

Two questions had looked like one to all of them. Do the copies settle down? And do they settle down at the curve? The second question has only one judge, the remainder. The copies go to the curve at the place $x$ exactly when the remainder $R_n(x)$ goes to zero.

And the empty corner? The formula of Lagrange says that the mistake is the next piece, with its derivative taken somewhere on the way. For the floor at $x=1$ this mistake is $0.37$. So somewhere between the middle and there, the derivative of order $n+1$ is as large as $0.37\cdot(n+1)!$. A cap must be at least so large. For $T_1$ this is $0.7$, for $T_5$ it is $265$, and for $T_9$ it is $1.3$ million. For the horn one cap was good for all derivatives, and the factorial below it grew without end. Here every cap grows at least as fast as the factorial, and the promise can never fall below $37$ centimetres. In spring the copyist had found no cap that she could sign, and had blamed it on the late hour.

## Two curves with one scrap

It gets worse, and the professor would have been pleased. Lay the floor on top of the horn: $e^x+f(x)$. In the middle the floor has only zeros to add. So this new curve has the same height as the horn there, the same slope, and all other numbers are the same as well. It would leave the same scrap under the nail. At ten metres one curve is $2.718$ high and the other $3.086$.

![Figure 4. The horn, and the horn with the floor on top. Under the nail both have the same numbers, and all their copies are the same.](figs/04-en.svg)

So nobody can tell from a scrap alone to which curve it belongs. The copyist had restored the horn correctly, but the scrap was not the only reason. She also knew that it was the horn, and the horn keeps its derivatives under a cap.

The theorem about the copies was not broken by this. It promised that near the nail the copy $T_n$ leaves less than each share of $x^n$, and at two metres from the middle nobody could wish for more. It never spoke about the walls.

## A seam that nobody feels

The copyist offered to have the floor planed. The landlord was already thinking of something else. Behind the hall he wanted a ramp for the wheelchairs and the barrels, starting from level ground, and every ramp he had seen so far began with a jolt.

For this the curve is made. Leave the ground level to the left of the nail, and let it be $f$ to the right. At the seam the heights agree, the slopes, the bends, and every number after that. Two rails can meet like this too, better than with the piece of track in the fourth tale. Whoever joins a level line to $x^2$ has a jump in the bend, and with $x^3$ a jump in the third number. With $f$ there is no jump at all.

One can do it on both sides. Then one gets a hill that stands on a level plain, is exactly zero beyond its foot, and has no seam anywhere.

![Figure 5. Left: level ground that becomes a ramp without a seam. The ramp rises from the nail on, but at first too little for the eye. Right: a hill that is exactly level beyond its foot.](figs/05-en.svg)

The curves of this kind have work everywhere where something must be switched on softly: a motor, a tone, a force. The landlord took the ramp, and he left the hall as it was. But he moved the lemonade to the middle himself and doubled its price.

## The road so far

How much of a curve is hidden in one of its points? If it is a polynomial, all of it. If its remainders go to zero, as with the horn and the wave, all of it too, but one must know this about the curve and cannot read it from the scrap. In general the scrap says only what happens near the nail, and not how far this reaches. In the evening the copyist wrote a second line under her sign: *Please say what kind of curve it was.*

![Figure 6. The way of this chapter. The numbers at one point give the copies, and the remainder decides which way it goes from there.](figs/06-en.svg)

::: {.verse}
**What One Point Knows**

| One point can tell you how a curve
|     Sets out, and how it bends.
| But will the same few numbers serve
|     Wherever it extends?
|
| For horn and wave the cap held tight,
|     The copies found their way.
| The floor had every number right
|     And still it went astray.
:::

From the back door of the hall one looks out on a meadow, where the guests leave their carriages. Three of its sides are straight, and the fourth follows a brook. The landlord wanted to know how many carriages it holds. How large is a meadow, if one of its sides is crooked?

## The mathematical secret

> **The flat function.** Let $f(x)=e^{-1/x^2}$ for $x\ne0$ and $f(0)=0$. Then $f$ has derivatives of all orders at each real $x$, and $f^{(k)}(0)=0$ for all $k\ge0$. All its Taylor polynomials with the nail at $0$ are $0$, and $f(x)>0$ for all $x\ne0$.
>
> **Why.** For each $m\ge0$ and each $x\ne0$, $0<e^{-1/x^2}<m!\,x^{2m}$.
>
> **When the series gives the curve.** Let $f$ have derivatives of all orders at $a$. Then $\sum_{k=0}^\infty\frac{f^{(k)}(a)}{k!}(x-a)^k=f(x)$ exactly when $R_n(x)\to0$ as $n\to\infty$.
>
> **Enough for this:** one number $M$ with $|f^{(n)}(t)|\le M$ for all $n$ and all $t$ between $a$ and $x$.

For $x\ne0$ each derivative of $f$ is $f$ times a polynomial in $\frac1x$. The first is $\frac2{x^3}f(x)$, the second $\bigl(\frac4{x^6}-\frac6{x^4}\bigr)f(x)$. A finite sum of such pieces, divided by $x$, still goes to zero at $0$. So from each zero at the nail the next one follows.

The infinite sum is the Taylor series of $f$. Chapter 15 is about such series. How far the zoo of smooth curves goes is told by a theorem of Borel, which we only name here and take on trust: for each list of numbers there is a curve with derivatives of all orders that has exactly these numbers at the nail.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Zeros at one point do not make a curve level | The dancers at ten o'clock | Do not conclude from a point to a whole curve |
| $e^{-1/x^2}$ is below each power | At two metres it has beaten $x^{10}$ | Know why all numbers are zero |
| The remainder is the judge | $0+0+0$ beside $37$ centimetres | Ask where the copies settle down |
| One scrap, many curves | The horn with the floor on top | Say what else must be known |
| Joining without a seam | The ramp behind the hall | Switch something on softly |

## Think about it

1. Which numbers under the nail does the curve $x^2+f(x)$ have? Is the middle a hollow?
2. The floor has bend $0$ in the middle, and all later numbers are $0$ too. So the rule of the first number from the fourth tale is silent. Is the middle a hollow, a hill or a shelf?
3. The copies of $\frac1{1-x}$ with the nail at $0$ and the copies of the floor both fail at $x=2$. What is the difference?

::: {.answers}
**Answers.** 1. Bend $2$, and all the others are $0$, just like $x^2$ alone. The bend is positive, so it is a hollow. 2. A hollow, because $f(0)=0$ and $f(x)>0$ everywhere else. The rule says nothing here, but the curve itself does. 3. The copies of $\frac1{1-x}$ do not settle down at $2$ at all, they grow without end. The copies of the floor settle down at $0$, but the floor is $0.78$ there.
:::

## History notes

**With all respect.** The book of the famous Lagrange built the whole of calculus on the Taylor series. In 1823 Augustin-Louis Cauchy published his lectures at the École Polytechnique and wrote in the foreword that he would not follow, "despite all the respect that so great an authority commands". The series of a function may converge, he said, and its sum may still be essentially different from the function. At the end of lesson 38 he gives the example: $e^{-1/x^2}$, and also $e^{-x^2}+e^{-1/x^2}$, which has the same series as $e^{-x^2}$ alone.

*Source: A.-L. Cauchy, "Résumé des leçons données à l'École royale polytechnique sur le calcul infinitésimal", Paris 1823, foreword and lesson 38.*

**A soft beginning for black holes.** When two black holes circle each other and merge, a detector on the earth may catch only the last few turns. To find them, one compares what the detector heard with a calculated signal. If the calculated signal begins and ends with a hard edge, the edge itself disturbs the search, and there are more false alarms. In 2010 McKechan, Robinson and Sathyaprakash proposed switching the signal on and off softly. Their curve for this contains the exponential function with a fraction in the exponent, and so its flat parts join on without a seam.

*Source: D. J. A. McKechan, C. Robinson and B. S. Sathyaprakash, "A tapering window for time-domain templates and simulated signals in the detection of gravitational waves from coalescing compact binaries", arXiv:1003.2939.*
