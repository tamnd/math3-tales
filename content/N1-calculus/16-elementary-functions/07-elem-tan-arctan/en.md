---
title: One, Minus a Third, Plus a Fifth
form: 2
quote: "This morning I was whole. I would rather not talk about it."
by: "A coin, after the third payment"
---

"Four coins," said Oliver, and put them on the table.

He owed the plumber exactly $\pi$ coins for a piece of soap, and he had slept badly. Four was too much, and he knew it. So the plumber gave him a third of the four coins back, and for this she had to saw one up. Now she had 2.6667 coins, and that was too little. Oliver paid a fifth of four coins on top. She gave back a seventh.

$$
4-\frac43+\frac45-\frac47+\frac49-\cdots
$$

So it went for the whole evening. He paid, she gave change, the saw sang, and the heap of brass dust on the table grew. They got as far as payment 30. The last two lines of the table they worked out with a pencil.

| Payments | The last one | The plumber has |
|---:|---:|---:|
| 1 | 4 | 4 |
| 2 | 1.3333 back | 2.6667 |
| 3 | 0.8 | 3.4667 |
| 4 | 0.5714 back | 2.8952 |
| 5 | 0.4444 | 3.3397 |
| 10 | 0.2105 back | 3.0418 |
| 100 | 0.0201 back | 3.1316 |
| 1000 | 0.0020 back | 3.1406 |

![Figure 1. What the plumber has after each payment. It is too much and too little in turn, and the line in the middle is π.](figs/01-en.svg)

Oliver had this plan from the professor, who had written it on a napkin and gone to bed. *A quarter of $\pi$ is one, minus a third, plus a fifth, minus a seventh, and so on.* The numbers seemed to agree with him. But what have the odd numbers to do with the moment at which tank 3 comes down to its mark?

## A string over the soap

"Before I saw up another coin, I want to see the pipes," said the plumber. She tied a string to the drain in the middle of the pool and led it over the cake of soap to a long post. The post lay flat on the water, but on her plan it stood upright, exactly one metre to the right of the drain. We go on speaking of up and down as on the plan. As the soap swims, the string turns, and the place where it touches the post climbs.

Call this place the mark on the post. How high is it at minute $x$? The soap is $\cos x$ to the right and $\sin x$ up. If it is 0.8 to the right and 0.6 up, then to come from 0.8 to 1 one divides by 0.8, and the height becomes $0.6:0.8=0.75$. In the same way the height is always $\sin x$ divided by $\cos x$. This height is called the **tangent** of $x$:

$$
\tan x=\frac{\sin x}{\cos x}.
$$

![Figure 2. The string from the drain over the soap to the post. The mark on the post stands at the height tan x.](figs/02-en.svg)

At minute 0 the mark is at 0. At minute 1 it is at 1.557, at minute 1.5 already at 14.1, and shortly before minute $\frac\pi2$, when the soap is nearly straight up, it is far outside the bath house. At $\frac\pi2$ itself there is no height, because $\cos\frac\pi2=0$.

One moment is of interest to us, the minute $\frac\pi4$. The rule of the quarter turn was $\sin\left(x+\frac\pi2\right)=\cos x$. Put $x=-\frac\pi4$, and it says $\sin\frac\pi4=\cos\left(-\frac\pi4\right)$. The cosine has only even powers, so this is $\cos\frac\pi4$. Both tanks are at the same height, and the mark is at the height 1. *The mark needs $\frac\pi4$ minutes for the first metre.* If we could work out this time in some other way, we would know $\frac\pi4$.

How fast does the mark climb? By the quotient rule of Chapter 7 and with $\cos^2x+\sin^2x=1$,

$$
\tan' x=\frac{\cos x\cos x+\sin x\sin x}{\cos^2x}=1+\tan^2x .
$$

At the height $y$ the mark climbs at $1+y^2$ metres per minute. At the bottom that is 1, at the height 1 it is 2, at the height 3 it is 10.

## The time for one metre

Turn the question round, as we did with the first tap. At which minute is the mark at the height $y$? This function is called the **arctangent**, $\arctan y$. So $\arctan1=\frac\pi4$.

A runner who does $1+y^2$ metres per minute needs $\frac1{1+y^2}$ minutes per metre at this place. That is the rule for the slope of an inverse, from Chapter 7:

$$
\arctan' y=\frac1{1+y^2}.
$$

And if one knows how much time each small piece of the post costs, the time for the first metre is the sum of the pieces, an area (Chapter 11):

$$
\frac\pi4=\int_0^1\frac{1}{1+t^2}\,dt .
$$

At the door with two inscriptions, in the second tale, a time was an area too. There the area was under $\frac1t$, and here it is under $\frac1{1+t^2}$.

![Figure 3. The time for the first metre is an area. At the bottom each metre costs a minute, at the height 1 only half a minute.](figs/03-en.svg)

## Where the odd numbers come from

Now the area must be calculated. The areas under $1$, $t^2$, $t^4$, $t^6$ from 0 to 1 are known since Chapter 11: $1$, $\frac13$, $\frac15$, $\frac17$. There are the odd numbers. We only have to make $\frac1{1+t^2}$ out of such powers. Multiply $1-t^2+t^4$ by $1+t^2$. Nearly everything cancels, and $1+t^6$ is left. So

$$
\frac1{1+t^2}=1-t^2+t^4-\frac{t^6}{1+t^2}.
$$

This is exact: a finite sum and a rest at the end. Now take the areas. The rest is never larger than $t^6$, so its area is at most $\frac17$:

$$
\frac\pi4=1-\frac13+\frac15-\text{(at most }\tfrac17).
$$

![Figure 4. The curve and the sums 1, 1 minus t², and 1 minus t² plus t⁴. They lie above and below it in turn.](figs/04-en.svg)

With more powers it goes in the same way. After $n$ terms the rest is at most $\frac1{2n+1}$. This goes to 0, and so the endless sum is right. It is called the series of Leibniz:

$$
\frac\pi4=1-\frac13+\frac15-\frac17+\cdots
$$

Why did we take the trouble with the rest, and not write an endless sum of powers from the start? Because at $t=1$ that would be $1-1+1-1+\cdots$, and this has no total. The finite sum with its rest is right for each $t$ from 0 to 1, and at $t=1$ too.

::: {.verse}
**The Evening**

| He paid too much, she gave some back.
|     Too little then. He paid.
| The saw went through another coin,
|     And what a noise it made!
|
| "How long?" he asked at half past nine.
|     She looked, and took a drink.
| "It's getting nearer all the time.
|     But slower than you think."
:::

## Smaller coins

The sum is right, and it is a bad way to pay. After $n$ payments an error of about $\frac1n$ remains. For two correct digits after the point they need about a hundred payments, for three a thousand, for six a million. At one payment a minute that is almost two years of sawing.

It is slow because the first metre is a long way. For a height $x$ between 0 and 1 the same calculation gives

$$
\arctan x=x-\frac{x^3}{3}+\frac{x^5}{5}-\frac{x^7}{7}+\cdots
$$

At $x=1$ the powers do not help at all. At $x=\frac12$ each one is only a quarter of the last. So the plumber asked for smaller heights. Can the time for one metre be put together from the times for smaller heights?

Say the mark reaches the height $a$ after $x$ minutes and the height $b$ after $y$ minutes. Where is it after $x+y$ minutes? We have the rules for adding from the tale of the soap. Divide the one for the sine by the one for the cosine, and then divide top and bottom by $\cos x\cos y$:

$$
\tan(x+y)=\frac{\sin x\cos y+\cos x\sin y}{\cos x\cos y-\sin x\sin y}=\frac{\tan x+\tan y}{1-\tan x\tan y}=\frac{a+b}{1-ab}.
$$

The plumber wants this to be 1. Take $a=\frac12$. Then $\frac12+b$ must be equal to $1-\frac b2$, and that gives $b=\frac13$. Check it: the top is $\frac56$, and the bottom is $1-\frac16=\frac56$. So the two times together are $\frac\pi4$:

$$
\arctan\frac12+\arctan\frac13=\frac\pi4 .
$$

John Machin found something still better, with $\frac15$ and the tiny $\frac1{239}$. We take it over, and you can check it in the exercises:

$$
\frac\pi4=4\arctan\frac15-\arctan\frac1{239}.
$$

| Terms from each sum | One metre at once | With $\frac12$ and $\frac13$ | With $\frac15$ and $\frac1{239}$ |
|---:|---:|---:|---:|
| 1 | 4 | 3.333 | 3.1832636 |
| 2 | 2.667 | 3.117 | 3.1405970 |
| 3 | 3.467 | 3.146 | 3.1416210 |
| 4 | 2.895 | 3.1409 | 3.1415918 |
| 6 | 2.976 | 3.1416 | 3.1415927 |

All three columns go to the same number, but not at the same pace. For an error below a millionth the first one needs about a million terms, and the last one needs four.

![Figure 5. How large the error is after each term, on a scale on which each line is a hundredth of the line above it. All three ways go to π, the one with 1/5 and 1/239 fastest.](figs/05-en.svg)

So Oliver took his coins back and began again with those of Machin. After six rounds the difference was smaller than a grain of the dust on the table. But the plumber did not cross out the debt. Whether anyone can ever pay exactly $\pi$ coins with a saw, she did not know yet, and she wrote a question mark beside it.

## The road so far

![Figure 6. The string gives a time and an area. From there one road leads to the slow sum, and another one to the fast ones.](figs/06-en.svg)

Then the plumber put the saw away and showed them the long side wall. High up on the left was a hook, and another one on the right. Between them she had painted a curve on the plaster. Tomorrow a chain would come that was to hang exactly along it. Oliver knew this curve at once. It was a parabola, he said, everything that is thrown or that hangs is a parabola. Would the chain agree with him?

## The mathematical secret

> **Definition.** $\tan x=\frac{\sin x}{\cos x}$ for each $x$ with $\cos x\ne0$. For each real $y$, $\arctan y$ is the one number $x$ between $-\frac\pi2$ and $\frac\pi2$ with $\tan x=y$.
>
> **Slopes.** $\tan'=1+\tan^2$ and $\arctan' y=\frac1{1+y^2}$.
>
> **The series of Leibniz.** With $S_n=1-\frac13+\frac15-\cdots\pm\frac1{2n-1}$:
>
> $$
> \left|\frac\pi4-S_n\right|\le\frac1{2n+1}.
> $$
>
> For $-1\le x\le1$: $\displaystyle\arctan x=\sum_{k=0}^\infty\frac{(-1)^kx^{2k+1}}{2k+1}$.

How to read the signs: tan is read "tangent", and arctan is read "arc tangent": the arc for this tangent. The sign $\pm$ stands here for plus if $n$ is odd and minus if $n$ is even.

Why is there exactly one $x$ for each height? Between $-\frac\pi2$ and $\frac\pi2$ the slope $1+\tan^2x$ is positive, so the mark climbs all the time. Towards the right end it climbs above each height, and towards the left end it sinks below each. In between it leaves out no height, by the theorem of Chapter 6.

For the rest in general: $\frac1{1+t^2}=1-t^2+\cdots\pm t^{2n-2}\mp\frac{t^{2n}}{1+t^2}$, and the area of the last piece from 0 to 1 lies between 0 and $\int_0^1t^{2n}\,dt=\frac1{2n+1}$.

In the rule for $\tan(x+y)$ the three cosines, of $x$, $y$ and $x+y$, must be different from 0. For $\frac12$ and $\frac13$ both times are smaller than $\frac\pi4$, so their sum is smaller than $\frac\pi2$, and there the height 1 belongs to $\frac\pi4$ alone.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\tan x=\frac{\sin x}{\cos x}$ | The mark on the post | How steep a line through the drain is |
| $\tan'=1+\tan^2$ | The higher, the faster | The way to the area |
| $\arctan1=\frac\pi4$ | The time for the first metre | $\pi$ without a sine |
| A finite sum with a rest | At most $\frac17$ after three terms | To be sure of the error |
| $1-\frac13+\frac15-\cdots$ | An evening of sawing | Right, but slow |
| $\frac12$ and $\frac13$ | Smaller coins | The same number, fast |

## Think about it

1. Estimate $\arctan\frac12$ with three terms. How large can the error be?
2. After how many payments is Oliver certain to be less than 0.001 coins away from $\pi$? Use $\frac4{2n+1}$.
3. Check Machin's formula: put together $\frac15$ and $\frac15$ with the rule for the tangent, then the result with itself, and take $\frac1{239}$ away from it.

::: {.answers}
**Answers.** 1. $\frac12-\frac1{24}+\frac1{160}=0.46458$. The next term is $\frac1{7\cdot128}$, about 0.0011, and the error is not larger. (The value is 0.46365.) 2. $\frac4{2n+1}<0.001$ holds for $2n+1>4000$, so from $n=2000$ on he is certain. In fact about 1000 payments are enough, for the bound is twice as large as the true error. 3. $\frac{2/5}{1-1/25}=\frac5{12}$. Then $\frac{10/12}{1-25/144}=\frac{120}{119}$. For the difference one takes $b=-\frac1{239}$. The top is $\frac{120}{119}-\frac1{239}=\frac{28561}{28441}$, and the bottom is $1+\frac{120}{119\cdot239}=\frac{28561}{28441}$. So the height is 1.
:::

## History notes

**707 places.** William Jones wrote in 1706 that $\pi$ had been computed to more than 100 places "by the accurate and ready pen of the truly ingenious Mr John Machin". William Shanks used the same formula and went much further. He calculated new digits all morning, and all afternoon he checked them, on many long days. In 1873 he published 707 places. In the 1940s D. F. Ferguson calculated $\pi$ once more by another formula, and from the 528th place on his digits were different. He found out that Shanks had left out two terms. Of the 707 places, 527 are correct.

*Source: J. J. O'Connor and E. F. Robertson, "John Machin", "William Shanks" and "A history of Pi", MacTutor History of Mathematics, University of St Andrews.*
