---
title: The Round Tool for the Square Hole
form: 2
quote: "Please turn me the other way. No, that is the same way again."
by: "The lid, to the carpenter"
---

A round lid cannot fall into its own well, and a square one can. A square is longer from corner to corner than from side to side, so one only has to turn it a little and stand it on its edge. The well digger knew this from experience. His square lid was still down there. A round lid has the same width in each direction, and however one turns it, it stays above.

So he ordered a round one, of oak, with a radius of one metre. The carpenter is paid by the area, and he wanted to know it before he cut anything. Alice remembered from school that it was $\pi$ square metres. "Who measured it?" asked the carpenter, and there she stopped, for she had never met anybody who had.

They took a quarter of the lid. Put its centre at $0$. At the distance $x$ to the right the rim has the height $\sqrt{1-x^2}$, by Pythagoras, because the radius is $1$. So the area of the quarter is

$$\int_0^1\sqrt{1-x^2}\,dx .$$

The top drawer had nothing for this. The inside is $1-x^2$, but its partner $x$ is not there, and no other tool in the drawer was made for such a root.

![Figure 1. A square lid slips through its own hole when it stands on its edge. A round lid does not. Below is a quarter of the round lid.](figs/01-en.svg)

## Go round the rim

The digger took out a round tool, a piece of rope as long as the radius with a nail at one end. One need not go from left to right, he said. One can go along the rim.

Start at the highest point and walk down along the rim. Let $t$ be the way that one has walked, in metres. Since the radius is $1$, the number $t$ is also the angle at the centre. After the way $t$ one stands at the distance $x=\sin t$ to the right and at the height $\cos t$. At the right end, on the floor, one has walked a quarter of the rim. The whole rim is $2\pi$ long, for this is what $\pi$ means, so the quarter is $\frac\pi2\approx1.57$.

| way $t$ along the rim | $0$ | $0.4$ | $0.8$ | $1.2$ | $\frac\pi2$ |
|---|---:|---:|---:|---:|---:|
| distance $x=\sin t$ | 0 | 0.39 | 0.72 | 0.93 | 1 |
| height $\cos t$ | 1 | 0.92 | 0.70 | 0.36 | 0 |

Now the root disappears. Put $\sin t$ in place of $x$, and under the root stands $1-\sin^2t$. That is $\cos^2t$, because $\sin^2t+\cos^2t=1$. The root of it is the height $\cos t$, as it must be.

But the strips are no longer of equal width. Equal steps on the rim are wide strips at the top, where the rim is nearly flat, and thin ones at the right, where it falls steeply. At $t=0.7$ a step of $0.01$ on the rim moves one only $0.0076$ to the right, since $\cos0.7\approx0.765$. In general the derivative of $\sin t$ is $\cos t$, so a short step $dt$ makes a strip of the width $dx=\cos t\,dt$. This width must go into the bill:

$$\int_0^1\sqrt{1-x^2}\,dx=\int_0^{\pi/2}\cos t\cdot\cos t\,dt=\int_0^{\pi/2}\cos^2t\,dt .$$

It is the substitution of Chapter 11, used backwards. There one looks for an inside that stands on the slip already, and here we have put one in.

![Figure 2. Equal steps along the rim make strips of different width. Each strip is cos t high and about cos t times the step wide.](figs/02-en.svg)

## Two waves on one board

The root is gone. How large is the area under $\cos^2t$?

Take a board that is $\frac\pi2$ long and $1$ high, and draw both $\cos^2t$ and $\sin^2t$ on it. One wave begins at the top and comes down to the floor. The other begins at the floor and goes up, and it is the first one seen in a mirror. So the two areas are equal. But at each place the two heights together are exactly $1$, so the two areas together are the whole board. Each has one half of it, and that is $\frac\pi4$.

![Figure 3. The two waves are mirror pictures, and together they fill the board. Each has half of its area.](figs/03-en.svg)

So a quarter of the lid has $\frac\pi4\approx0.785$ square metres, and the whole lid has $\pi$. For a lid of the radius $r$ all widths and all heights are $r$ times as large, and the area is $\pi r^2$. The carpenter was content. Nobody has to measure this number, for it follows from the length of the rim.

The mirror works from $0$ to $\frac\pi2$. If somebody saws the lid off at another place, one needs a tool for each $t$. From $\cos2t=\cos^2t-\sin^2t$ and $1=\cos^2t+\sin^2t$ one gets, by adding,

$$\cos^2t=\frac{1+\cos2t}2 .$$

There is no square on the right, and the drawer opens it: $\frac t2+\frac{\sin2t}4$. Take the part of our quarter from $x=0$ to $x=\frac12$. It ends at the angle $\frac\pi6$, and its area is $\frac\pi{12}+\frac{\sqrt3}8\approx0.478$. This is only the part above the middle line. If one saws a strip out of the whole lid, the same comes once more below.

::: {.verse}
**The Lid**

| A square lid, set upon its edge,
|     Slid down and was not found.
| A round one stays upon the ledge,
|     However it goes round.
|
| And if a root lies on a square
|     That will not come undone,
| Go round the rim. You'll find a pair
|     Of squares that add to one.
:::

## Oliver walks past the end

Oliver wanted to try the rim himself. He laid the lid on the grass and walked along the edge from the top, and he was so busy with counting that he did not notice the end of the quarter. He went on to $t=\pi$, half round the lid. Then he calculated $\int_0^\pi\cos^2t\,dt=\frac\pi2\approx1.57$. This, he said, is the integral of $\sqrt{1-x^2}$ from the place where I started to the place where I stand.

The number $1.57$ is a true area. It is exactly the half of the lid that he had walked round. But the integral of $\sqrt{1-x^2}$ asks for something else. It goes from one $x$ to another $x$, and where had he started, and where did he stand? At $x=0$, both times. An integral from $0$ to $0$ is $0$, and not $1.57$.

The mistake sits in the root. A root is never negative. Beyond the right end $\cos t$ is negative, because the rim is below the middle line there, and the root of $\cos^2t$ is then not $\cos t$ but its absolute value $|\cos t|$. So the height is $|\cos t|$. The width of a step is $\cos t\,dt$, and that is negative, because one is walking back to the left. So the second quarter is subtracted, and $\frac\pi4-\frac\pi4=0$, as it must be. Whoever wants to write $\cos t$ for the root must stay between $-\frac\pi2$ and $\frac\pi2$.

![Figure 4. After the right end the walk goes back to the left. There the height times the width, |cos t| cos t dt, is negative, and the strips are subtracted.](figs/04-en.svg)

## Three squares, three triangles

The round tool worked because there is a triangle behind $1-x^2$: the long side is $1$, one short side is $x$, and Pythagoras gives the other. For $1+x^2$ one draws another one. There $1$ and $x$ are the short sides, as with a ladder that stands $1$ metre from a wall and reaches $x$ metres up. With the angle $t$ at its foot, $x$ is $\tan t$.

| It says | In the triangle | Put | Then |
|---|---|---|---|
| $1-x^2$ | $1$ is the long side | $x=\sin t$ | $1-x^2=\cos^2t$ |
| $1+x^2$ | $1$ and $x$ are the short sides | $x=\tan t$ | $1+x^2=\frac1{\cos^2t}$ |
| $x^2-1$ | $x$ is the long side | $x=\cosh t$ | $x^2-1=\sinh^2t$ |

Try the second line on $\frac1{(1+x^2)^2}$ from $0$ to $1$. The derivative of $\tan t$ is $\frac1{\cos^2t}$, so $dx=\frac{dt}{\cos^2t}$. The bottom $(1+x^2)^2$ becomes $\frac1{\cos^4t}$, and to divide by this means to multiply by $\cos^4t$. Together this is $\cos^4t\cdot\frac1{\cos^2t}=\cos^2t$, from the angle $0$ to $\frac\pi4$. That is the wave that we know, and the area is $\frac\pi8+\frac14\approx0.643$.

The third line needs two functions that we have not met here. $\cosh t$ is half the sum of $e^t$ and $e^{-t}$, and $\sinh t$ is half their difference. At $t=1$ they are about $1.543$ and $1.175$, and $1.543^2-1.175^2\approx2.381-1.381=1$. It is so for each $t$: $\cosh^2t-\sinh^2t=1$. The derivative of $\cosh t$ is $\sinh t$. So with $x=\cosh t$ the hard slip $\frac{dx}{\sqrt{x^2-1}}$ becomes $\frac{\sinh t\,dt}{\sinh t}$, which is only $dt$.

![Figure 5. Three triangles with a right angle. Pythagoras tells which side is the root. In the first two $t$ is an angle, and in the third it is not.](figs/05-en.svg)

## An odd one, and one that comes back

After such a change one has powers of sine and cosine in the hand. If one of the powers is odd, there is a quick way. In $\sin^2t\,\cos^3t$ set one $\cos t$ aside as the partner of $\sin t$. Of $\cos^3t$ there remains $\cos^2t=1-\sin^2t$, and with $u=\sin t$ only a polynomial remains:

$$\int_0^{\pi/2}\sin^2t\,\cos^3t\,dt=\int_0^1u^2(1-u^2)\,du=\frac13-\frac15=\frac2{15}.$$

With even powers this fails. If one sets a $\cos t$ aside from $\cos^2t$, a single $\cos t$ remains, and one cannot write it with $\sin t$ unless one uses a root. Then one takes the rule with $2t$.

On the last slip stood $e^x\sin x$, from $0$ to $\pi$. Here one integrates **by parts**, that is, one uses the product rule backwards. The product $uv$ has the derivative $u'v+uv'$. So the integral of $u'v$ is $uv$, taken at the end minus at the start, minus the integral of $uv'$. Call our integral $I$, and take $u'=e^x$ and $v=\sin x$. At both ends $\sin x$ is $0$, so $uv$ gives nothing, and $I=-\int_0^\pi e^x\cos x\,dx$. In the second round take $v=\cos x$, whose derivative is $-\sin x$:

$$\int_0^\pi e^x\cos x\,dx=e^\pi\cos\pi-e^0\cos0+\int_0^\pi e^x\sin x\,dx=-e^\pi-1+I .$$

There is the $I$ again! Oliver thought that the work had been for nothing. But put this into the first round. The $I$ has come back with a minus sign:

$$I=e^\pi+1-I,\qquad\text{so}\qquad I=\frac{e^\pi+1}2\approx12.07 .$$

If $I$ had come back with a plus sign, the line would say $0=0$, and one would have to begin in another way.

## The road so far

![Figure 6. Look at the slip, and choose the way. The first two lead to waves, and the waves have two ways of their own.](figs/06-en.svg)

::: {.verse}
**The Sum That Came Back**

| I sent a sum away by train,
|     By parts, and parts once more.
| It came the whole way back again
|     And knocked upon my door.
|
| But it had brought a minus sign,
|     And I did not despair:
| I moved it over on my line,
|     And there I had a pair.
:::

The new lid lay on the well, and nobody could turn it so that it fell in. The digger sat down on it to eat. Then the professor unfolded a contract that two villages had sent, and the digger forgot his spoon. They wanted a well without a bottom. The price of a metre was written there, and below it stood the question: how much is it in all, if one never stops digging?

## The mathematical secret

> **Trigonometric substitution.** On the ranges in the brackets the root becomes one function without a sign question:
>
> - $\sqrt{1-x^2}$: put $x=\sin t$ ($-\frac\pi2\le t\le\frac\pi2$). Then $\sqrt{1-x^2}=\cos t$ and $dx=\cos t\,dt$.
> - $1+x^2$: put $x=\tan t$ ($-\frac\pi2<t<\frac\pi2$). Then $1+x^2=\frac1{\cos^2t}$ and $dx=\frac{dt}{\cos^2t}$.
> - $\sqrt{x^2-1}$ for $x\ge1$: put $x=\cosh t$ ($t\ge0$). Then $\sqrt{x^2-1}=\sinh t$ and $dx=\sinh t\,dt$.
>
> **Powers of sine and cosine.** If one power is odd, use one factor as the partner and turn the rest with $\sin^2t+\cos^2t=1$. If both are even, use
>
> $$\cos^2t=\frac{1+\cos2t}2,\qquad\sin^2t=\frac{1-\cos2t}2 .$$
>
> **A disk** of the radius $r$ has the area $\pi r^2$.

With $a^2$ in place of $1$, for a number $a>0$, one puts $x=a\sin t$, and so on. The angle $t$ is measured by the length of the arc on a circle with the radius $1$. The limits of the integral must be changed with the variable: from $x=0$ and $x=1$ to $t=0$ and $t=\frac\pi2$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $x=\sin t$ | A walk along the rim of a lid | A root of $1-x^2$ disappears |
| $\cos^2t$ and $\sin^2t$ | Two waves share one board | Each has the mean height $\frac12$ |
| The absolute value of $\cos t$ | Oliver goes on after the end | Stay on the range where the sign is right |
| $x=\tan t$ | A ladder at a wall | $1+x^2$ below a line |
| An odd power | One factor is set aside | Sine and cosine become a polynomial |
| By parts, twice | A sum comes back with a minus | $e^x\sin x$ and $e^x\cos x$ |

## Think about it

1. Find $\int_0^\pi\sin^3t\,dt$. Which factor do you set aside?
2. An oval lid has the rim $y=3\sqrt{1-\frac{x^2}4}$ above, for $x$ from $-2$ to $2$, and the same below. What is its area?
3. The formula $\sin2t\,\sin3t=\frac{\cos t-\cos5t}2$ comes from the rules for $\cos(3t-2t)$ and $\cos(3t+2t)$. What is $\int_0^\pi\sin2t\,\sin3t\,dt$?

::: {.answers}
**Answers.** 1. Set one $\sin t$ aside, the partner of $\cos t$ up to the sign. With $u=\cos t$ one gets $\int_{-1}^1(1-u^2)\,du=2-\frac23=\frac43$. 2. Put $x=2\sin t$. Heights are multiplied by $3$ and widths by $2$, so the area is $6\pi$, and in general $\pi ab$. 3. It is $0$, because $\sin t$ and $\sin5t$ are $0$ at both ends. Two waves with different whole numbers of swings cancel in this way. Chapter 17 lives on it.
:::

## History notes

**He went between the numbers.** John Wallis wanted the area under $\sqrt{1-x^2}$, a quarter of a disk, and he had no substitution. In his book of 1656 he could treat $(1-x^2)^n$ for each whole $n$. The root is the case $n=\frac12$, and that one lies between $0$ and $1$. So he guessed from the pattern of the whole numbers what must stand between them. For this he used the word interpolation, which he brought into mathematics. The area is $\frac\pi4$, and Wallis wrote the double of it, $\frac\pi2$, as an endless product: $\frac{2\cdot2\cdot4\cdot4\cdot6\cdot6\cdots}{1\cdot3\cdot3\cdot5\cdot5\cdot7\cdots}$. Huygens did not believe it until he was shown that it gives the right numbers. With $x=\sin t$ the same area needs only two waves and a mirror.

*Source: J. J. O'Connor and E. F. Robertson, "John Wallis", MacTutor.*
