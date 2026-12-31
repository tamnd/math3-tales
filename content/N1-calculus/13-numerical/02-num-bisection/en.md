---
title: Half, and Half Again
form: 2
quote: "They say they have me between two posts. I have been between two posts all morning, and I am comfortable."
by: "The number"
---

There was a splash, and Oliver said that he had only wanted to look.

The wooden ball had come with the morning boat, it was two decimetres thick, and it lay well in the hand. It lay in the hand for a short time. Now it swam across the pool, quite calmly, turned once in front of the open gate, and went out through the gap, down the river.

The keeper of the sluice took off his cap. That ball was to hang on an iron arm and to turn off the inlet. When the pool is full, the ball has come up with the water, the arm lies level, and the tap is shut. For this the arm must be fixed at the right height, just as high as the middle of the floating ball. So one had to know how deep the ball sinks, and now it could not be asked any more. A second one was coming with the boat at noon. The hole for the arm had to be drilled before that, for the smith had another job in the afternoon.

![Figure 1. The ball at the full pool. It sinks to the depth d, and the arm is fixed at the height of its middle.](figs/01-en.svg)

## An equation for a ball

The label was still there. It said: radius 1 decimetre, 0.6 times as heavy as water.

An old law helps here, and it is due to Archimedes. A floating body pushes away just as much water as it weighs itself. That is physics, and we take it on trust. If the ball is 0.6 times as heavy as a ball of water, the part of it below the water must be 0.6 of the whole ball.

How big is the part of a ball that lies below the water when the ball is in to the depth $d$? Professor Abel wrote down a formula and said openly that he would not explain it today: with radius 1 the part has the volume $\frac{\pi}{3}d^2(3-d)$. One can at least test it. For $d=0$ it gives 0. For $d=2$ the ball is under completely, and it gives $\frac43\pi$, the volume of the ball. For $d=1$ it gives half of that.

The whole ball has $\frac{\pi}3\cdot4$, and 0.6 of it is $\frac{\pi}3\cdot2.4$. The factor in front is the same on both sides, and what remains is

$$d^2(3-d)=2.4$$

Oliver looked for a way to bring $d$ alone to one side. There is a formula for such equations, but nobody in the house knew it by heart. "Then we cannot do it," he said, and he looked at the gate, where the ball had gone.

## Too little and too much

Alice wanted to try a number. With $d=1$ the left side is $1\cdot2=2$, and that is too little. If the ball were in only to its middle, it would push away too little water, and it would sink further. With $d=2$ she got $4\cdot1=4$, and that is too much.

So the right depth is between 1 and 2. When $d$ goes from 1 to 2, the left side goes from 2 to 4 without a jump, and on its way it must pass 2.4 somewhere. (The tale 6.1 tells why.) Two numbers with the depth between them we shall call **posts**, as if they stood in the ground to its left and right.

But where between the posts? We look in the middle. That is 1.5, and there the left side is 3.375. Too much. So the change from "too little" to "too much" lies between 1 and 1.5, and the half from 1.5 to 2 can be forgotten. We have the same task as before, on a piece that is half as long. This is called **bisection**, which means cutting in two.

The machine did the multiplying, about three minutes for each middle. Alice wrote down the posts on paper, with all their digits, since halving a number needs no machine. The fourth column shows what stood in the windows. There each result has been rounded on the way, so a pocket calculator may give another last digit.

| Step | Between | Middle | $d^2(3-d)$ in the windows | The middle is |
|---:|---|---:|---:|---|
| 1 | 1 and 2 | 1.5 | 3.375 | too deep |
| 2 | 1 and 1.5 | 1.25 | 2.734 | too deep |
| 3 | 1 and 1.25 | 1.125 | 2.374 | not deep enough |
| 4 | 1.125 and 1.25 | 1.1875 | 2.557 | too deep |
| 5 | 1.125 and 1.1875 | 1.15625 | 2.464 | too deep |
| 6 | 1.125 and 1.15625 | 1.140625 | 2.420 | too deep |

![Figure 2. The curve of d²(3 − d) minus 2.4. Below 0 the ball still sinks, and above 0 it comes up. The posts close in on the place where the sign changes, in the black ring. The post 1.125 is already inside it.](figs/02-en.svg)

At each step the keeper stood behind them with the drill. "So it is 1.5?" he had asked at the first, and at the second: "So it is 1.25?" Alice explained to him that it was none of these numbers. All that they knew was between which two it lay.

::: {.verse}
**The Third Post**

| It hides between two posts, said she,
|     And will not show its face.
| I set a third between, and see
|     Which half may be the place.
|
| I let the empty half go free
|     And cut the other one.
| A thousandth part is left to me
|     When ten such cuts are done.
:::

## How long will it take?

The smith wanted to know when he could begin. Usually one cannot answer such a question. Here one can, and even before the first step.

At the start the piece has the length 1. After one step it is $\frac12$ long, after two steps $\frac14$, after three $\frac18$, and after $n$ steps $\frac1{2^n}$. If you now name the middle of the last piece, the true depth lies to the left or to the right of it, and it is at most half a piece away. So the error of the middle that you name after $n$ steps is at most $\frac1{2^{n+1}}$.

The smith drills to a millimetre, and that is 0.01 decimetres. After six steps he can be given the middle of the last piece, with an error of at most $\frac1{128}$, and this is less than 0.01. Six steps of three minutes are eighteen minutes. Each further ten steps make the piece 1,024 times shorter, and that is about three more digits.

![Figure 3. The piece in which the depth lies, step after step. Each bar is half as long as the one above it. The middles are drawn for the first five steps, and after that the bars are too short.](figs/03-en.svg)

It does not matter how the curve looks between the posts. It may be bent or have waves: if it does not jump, the halves are the same, and so is the time. But the method also learns nothing from the curve. Even if the curve shows plainly that its zero, the place where it is 0, is close to the left post, bisection still goes to the middle.

## The promise says only: at most

Oliver found something in the table that he did not like. The middle of step 3 was 1.125, and after that the middles went to 1.1875 and to 1.15625. "It was better before," he said.

He was right. On Thursday we shall find a way to many digits of this depth, and it begins with 1.13414. With this number we can look back at the errors:

| Step | Middle | True error of the middle | Promised: at most |
|---:|---:|---:|---:|
| 1 | 1.5 | 0.366 | 0.5 |
| 2 | 1.25 | 0.116 | 0.25 |
| 3 | 1.125 | 0.009 | 0.125 |
| 4 | 1.1875 | 0.053 | 0.0625 |
| 5 | 1.15625 | 0.022 | 0.03125 |
| 6 | 1.140625 | 0.006 | 0.015625 |

The third middle was near by luck, and nobody could see the luck at that moment. What gets smaller at each step is the promise in the last column. The table speaks of the middle at which a step cuts. The sixth middle lies in a piece that is $\frac1{32}$ long, so it is promised $\frac1{64}$, or 0.015625. The $\frac1{128}$ for the smith belongs to the next middle, after the sixth cut.

![Figure 4. The dots are the true errors of the middles, and the line is the promise. No dot is above the line, but the dots jump.](figs/04-en.svg)

There was time left, so they went on past the sixth step. At the tenth the middle was 1.1337890625. The machine rounds this to 1.134, works out the left side, and shows 2.400. Is that too much or too little? The windows do not say. For 1.134 the true value is 2.3996, a little too little, but the windows can show only 2.399 or 2.400, and 2.400 is nearer. From here on more steps bring nothing, because the sign that they need is made of rounding errors. Nine cuts were good. They leave a piece that is $\frac1{512}$ long, and its middle, the 1.134, is wrong by about a thousandth of a decimetre at most, a tenth of a millimetre.

## Where halving finds nothing

The method needs two things: different signs at the two posts, and no jump between them. Look at what happens without them.

The function $(x-1)^2$ is 0 at 1, and everywhere else it is above 0. It comes down, touches the line, and goes up again. On both sides you find plus, there is no change of sign, and bisection cannot begin.

The function $\dfrac1{x-1}$ is below 0 to the left of 1 and above 0 to the right. If you start with 0 and 3, the halving works splendidly and closes in on 1. But there is no zero there. The function jumps over it, from far below to far above.

![Figure 5. Left: the curve only touches the line, and no sign changes. Right: the sign changes, but the curve jumps, and there is no zero.](figs/05-en.svg)

And if there are three zeros between the posts, bisection finds one of them and does not mention the others.

## The road so far

![Figure 6. The round of bisection. The way out is known before one enters: the number of steps is chosen at the start.](figs/06-en.svg)

At a quarter to twelve the smith drilled. The ball sinks 1.134 decimetres, so its middle is 0.134 decimetres, or 1.3 centimetres, below the water when the pool is full. That is where the arm went. The second ball came with the noon boat. Oliver was allowed to look at it from a distance of two metres.

It floated as it should, and the keeper let it bob for a while and put oil on the joint. Then he went to his big gate, for there he had a trouble of the same kind, and an older one. The gate slides sideways, and it is supposed to stand just as far open as the water is deep. But when he moves it, the water changes too, and then the gate is wrong again. Can one catch such a number by running after it?

## The mathematical secret

> **Bisection.** Let $f$ be continuous on $[a,b]$, with $f(a)<0<f(b)$. Take the middle $m$ of the piece. If $f(m)>0$, go on with the left half, if $f(m)<0$, with the right half, and if $f(m)=0$, stop.
>
> **The promise.** After $n$ steps the piece has the length $\dfrac{b-a}{2^n}$ and holds a zero of $f$. Its middle is at most $\dfrac{b-a}{2^{n+1}}$ away from this zero.
>
> **How many steps.** For an error of at most $\varepsilon$ it is enough that $2^{n+1}\ge\dfrac{b-a}{\varepsilon}$.

How to read the signs: $[a,b]$ is the closed interval from $a$ to $b$. "Continuous" means no jump. The sign $\varepsilon$ is the error that we allow. If $f(a)$ is above 0 and $f(b)$ below, change the words left and right.

Why does it close in on a zero? The left ends only go up, the right ends only go down, and the pieces become as short as we like. By the nested intervals of Chapter 3 there is exactly one point $p$ in all of them. The left ends tend to $p$, and at each of them $f$ is below 0. Since $f$ does not jump, $f(p)$ is not above 0. The right ends tell us in the same way that $f(p)$ is not below 0. So $f(p)=0$.

How much does the machine spoil? If the value of $f$ is uncertain by an amount $e$, and the curve has the slope $s$ near the zero, then the zero is uncertain by about $\dfrac e{\lvert s\rvert}$. Here the slope is about 2.9, which is steep enough. If a curve crosses the line almost level, the same machine finds fewer digits.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Two signs and no jump | Too little at 1, too much at 2 | Know that there is something to find |
| Bisection | A third post in the middle | Halve the piece and keep the half with the change |
| The steps are known | The smith asks when he can begin | Plan the work before it starts |
| Promise and luck | 1.125 was better than the next two | Trust the bound, not a single middle |
| The machine ends first | 2.400, and no answer | Stop when the sign is made of rounding |
| Touch and jump | One finds nothing, one finds a wrong place | Test the conditions first |

## Think about it

1. Find $\sqrt2$ with three steps of bisection. Use $f(x)=x^2-2$ between 1 and 2. What do you know after that?
2. The posts are 3 apart, and the error shall be at most 0.001. How many steps are enough?
3. A function has the values $-1$ at 0 and 5 at 4, and it does not jump. It has exactly three zeros there. Can one of them be lost in the first step, and can all be lost?

::: {.answers}
**Answers.** 1. $f(1)=-1$, $f(2)=2$. In the middle $f(1.5)=0.25$, too much. $f(1.25)=-0.4375$, too little. $f(1.375)=-0.109375$, too little. So $\sqrt2$ is between 1.375 and 1.5, and the middle 1.4375 is wrong by at most 0.0625. 2. We need $2^{n+1}\ge3000$. Now $2^{11}=2048$ is not enough and $2^{12}=4096$ is, so 11 steps. 3. The half that is thrown away has the same sign at both ends. If the curve crosses 0 at each of the three places, the sign changes at each, so this half holds none of them or two. One alone can be lost if the curve only touches 0 there, as in Figure 5 on the left. All three cannot be lost, because the signs at the ends of the half that we keep are different, and there is no jump.
:::

## History notes

**Sixteen years for a middle.** Cutting in two also finds a word in a sorted list, and there it is called binary search. In his book *Programming Pearls* Jon Bentley wrote that the first binary search was published in 1946, and that the first one that works for each length of the list did not appear until 1962. In 2006 Joshua Bloch of Google told what came after. His own binary search for Java had an error that broke somebody's program after about nine years, and the program that Bentley had proved to be right had the same one. The middle was computed as (low + high) / 2. For lists of about a thousand million entries the sum can be too big for the machine.

*Source: J. Bloch, "Extra, Extra - Read All About It: Nearly All Binary Searches and Mergesorts are Broken", Google Research blog, 2 June 2006.*
