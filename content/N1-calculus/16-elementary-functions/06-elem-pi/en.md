---
title: The First Time at the Mark
form: 2
quote: "Soup has no corners either, but there I could make an exception."
by: "The plumber, at lunch"
---

The plates went out first, then the coins, the bucket, the lid of the drain and a large cheese.

All round things had to leave the room. The plumber stood at the door and made sure. Oliver handed over a marble, after some hesitation, and Euclid the cat was let through because he was lying stretched out. The pool could not be carried away, so she laid an old door over it.

Alice was the reason for all this. She had asked when the water in tank 3 comes down to its red mark for the first time. The plumber had hinted that this number had a famous relative, and that people know the relative from round things. "So nobody shall say afterwards that we read it off a plate," she said. "There will be two endless sums in this room, and nothing else."

Old Professor Abel, a friend of the two children, had come for lunch. He ate his soup from a drawer.

## Between one and two

The level of tank 3 after $x$ minutes is

$$
\cos x=1-\frac{x^2}{2}+\frac{x^4}{24}-\frac{x^6}{720}+\cdots
$$

At minute 0 it is 1. At minute 2 the first three pipes give $1-2+\frac23=-\frac13$. Up to minute 2 the terms get smaller from the second one on, and the signs change, so each new sum lies on the other side of the total (Chapter 4). After pipe 4 the sum is too high. So $\cos2$ is less than $-\frac13$.

At first above the mark and later below it. The level is continuous, it does not leap, and so by the theorem of Chapter 6 there is a moment in between at which it is exactly 0.

Could there be several? As long as tank 4 is above its mark, tank 3 falls: that is the rule of the quarrel. And up to minute 2 tank 4 is above its mark, because

$$
\sin x>x-\frac{x^3}{6}=x\left(1-\frac{x^2}{6}\right)\ge x\left(1-\frac46\right)=\frac x3\qquad\text{for } 0<x\le2 .
$$

So tank 3 falls the whole time from minute 0 to minute 2, and what falls the whole time passes 0 only once. So there is exactly one such moment.

![Figure 1. The level of tank 3 between its first two short sums. The short sums are 0 at 1.4142 and at 1.5925. The true zero lies between them, at 1.5708.](figs/01-en.svg)

Now they could look for it, always with enough pipes for the digits they needed. If the level is still positive, the moment comes later, if it is negative, it was earlier.

| Minute $x$ | Level $\cos x$ | So the moment is |
|---:|---:|:---|
| 1.5 | 0.0707 | later |
| 1.6 | −0.0292 | earlier |
| 1.57 | 0.0008 | later |
| 1.571 | −0.0002 | earlier |
| 1.5707 | 0.0001 | later |
| 1.5708 | −0.000004 | earlier |

Between 1.5707 and 1.5708. After some more lines they had 1.570796. Alice stared at this number for a while and then doubled it.

The professor lowered his spoon into the drawer. It was 3.141592.

*The number **pi**, written $\pi$, is twice the first positive zero of the cosine.* So $\cos\frac\pi2=0$. That is our definition. At school $\pi$ is something about circles, but for the length of a circle one needs the length of a crooked line, and nobody in this book has built that yet. For our definition we need only the two sums.

## A quarter turn

What happens to the soap at this moment? Tank 3 is at 0. As $\cos^2x+\sin^2x=1$, tank 4 must be at 1 or at −1, and we have just seen that it is above its mark. So $\sin\frac\pi2=1$, and the soap is at the top of the plan, straight up from the drain.

And then? The rule for adding minutes says where it is after another $\frac\pi2$ minutes, wherever it was before:

$$
\begin{aligned}
\cos\left(x+\frac\pi2\right)&=\cos x\cdot0-\sin x\cdot1=-\sin x,\\
\sin\left(x+\frac\pi2\right)&=\sin x\cdot0+\cos x\cdot1=\cos x .
\end{aligned}
$$

The place $(a,b)$ becomes the place $(-b,a)$. That is a quarter turn round the drain, to the left. *Each $\frac\pi2$ minutes the whole plan is turned by a quarter.* So all that comes later is the first quarter once more, turned.

| Time | $0$ | $\frac\pi2$ | $\pi$ | $\frac{3\pi}2$ | $2\pi$ |
|:---|---:|---:|---:|---:|---:|
| In minutes, about | 0 | 1.571 | 3.142 | 4.712 | 6.283 |
| $\cos$ | 1 | 0 | −1 | 0 | 1 |
| $\sin$ | 0 | 1 | 0 | −1 | 0 |
| The soap is | right | up | left | down | right |

![Figure 2. Four quarter turns. The first quarter of the way comes back four times, turned.](figs/02-en.svg)

After $2\pi$ minutes, about 6.28, the soap is back where it started. That is why it was not quite there at minute 6. And as the law and the start are now the same as in the beginning, it does everything all over again:

$$
\cos(x+2\pi)=\cos x,\qquad \sin(x+2\pi)=\sin x .
$$

One says that both have the **period** $2\pi$. The two waves of the last tale seemed to repeat themselves on the picture too. But a picture of ten minutes proves nothing about minute eleven. The quarter turn holds for each $x$.

Could the soap be back earlier? In the first quarter tank 3 falls steadily from 1 to 0, so the soap passes each point of this quarter of its ring once. The other three quarters are the same way, turned. So in one round it passes each point of the ring exactly once, and it is at the start again only at the end.

![Figure 3. Two rounds. The zeros of the sine are the multiples of π, those of the cosine lie in the middle between them.](figs/03-en.svg)

::: {.verse}
**Four Quarters**

| It started on the right-hand side
|     And swam up to the top.
| At pi it reached the left-hand side
|     And did not think to stop.
|
| At twice pi it was back again.
|     It bowed, and swam once more,
| And every quarter of the round
|     Was like the one before.
:::

## Minute ten, with small numbers

Yesterday the pipes brought up to 2755 metres at minute 10, only to end at −0.544. Today it is easier. Six quarter turns take $6\cdot1.5708=9.4248$ minutes. There remain 0.5752 minutes. Six quarter turns are a whole round and a half, and a half round changes both signs. So

$$
\sin10=-\sin0.5752 ,
$$

and for this small number three pipes are enough: $0.5752-0.0317+0.0005=0.5440$.

At minute 1000 the largest pipe would bring a number of metres with 433 digits. But 1000 minutes are 636.6 quarter turns. We take away 637 of them, which is a little too much, because then the rest is as small as it can be: 1000 minutes are 637 quarter turns less 0.6 minutes, and a negative rest is allowed. Programs that calculate a sine do it in this way. First they turn back, then they add a few terms. For that they must know $\pi$ to many digits, for an error in the quarter turn counts 637 times.

![Figure 4. Minute 10 is six quarter turns and a rest of 0.5752. The way is drawn as a spiral only to keep the rounds apart. The soap itself stays on its ring.](figs/04-en.svg)

## The plates come back

What about the plates? Look at how fast the soap swims. To the right it goes with the speed $-\sin x$, upwards with the speed $\cos x$. So by Pythagoras its speed is $\sqrt{\sin^2x+\cos^2x}=1$. It does one metre per minute, always. So in one round, which lasts $2\pi$ minutes, it should swim $2\pi$ metres. The ring is 2 metres wide. Then the way round is $\pi$ times as long as the way across, and that is what the school says.

![Figure 5. The speed of the soap at one moment. The part upwards is the level of tank 3. The other part is the level of tank 4 with the sign changed, so here it points to the left.](figs/05-en.svg)

This is not yet a proof. What the length of a crooked line is, and that it can be found from the speed in this way, will be shown only in the next volume of these tales, N2, The Mountains of Change. Until then we take it on trust: *the $x$ of $\cos x$ is also the length of the arc that the soap has swum*, and that is the way in which angles are measured. After that our number and the one from the plates are the same. We shall not use it as a proof before then.

The plumber opened the door, and all the round things rolled in again.

## The road so far

![Figure 6. One zero gives the quarter turn. From there one road is proved, and one is still on trust.](figs/06-en.svg)

::: {.verse}
**Lunch**

| No plate was there, no bowl, no cup,
|     The soup was in a drawer.
| The number that belongs to rings
|     Came in without a door.
:::

Oliver was in high spirits. He had just had a second piece of soap from the plumber, and he promised to pay for it: exactly $\pi$ coins, not a splinter more or less. The plumber took one of her pencils and wrote down the debt. How does one pay such an amount?

## The mathematical secret

> **Theorem and definition.** The cosine has exactly one zero $z$ between 0 and 2. The number $\pi$ is $2z$, so $\cos\frac\pi2=0$ and $\sin\frac\pi2=1$.
>
> **Quarter turn and period.** For each real $x$:
>
> $$
> \begin{aligned}
> \cos\left(x+\tfrac\pi2\right)&=-\sin x,&\sin\left(x+\tfrac\pi2\right)&=\cos x,\\
> \cos(x+2\pi)&=\cos x,&\sin(x+2\pi)&=\sin x .
> \end{aligned}
> $$
>
> No positive number smaller than $2\pi$ is a period.
>
> **The circle.** For each point $(a,b)$ with $a^2+b^2=1$ there is exactly one $t$ with $0\le t<2\pi$ and $(\cos t,\sin t)=(a,b)$.

How to read the signs: $\pi$ is read "pi". It is the Greek p. A zero of a function is a number at which its value is 0.

The proof that there is no smaller period: if $p$ is a period, then the soap is at minute $p$ where it was at minute 0, on the right. In the first round it is there only at the start. So $p$ is at least $2\pi$.

All zeros are now known as well. $\sin x=0$ holds exactly for $x=k\pi$, and $\cos x=0$ exactly for $x=\frac\pi2+k\pi$, with whole numbers $k$. The short sums also give a first estimate of $\pi$. With the pipes up to 2 and up to 4, as in Figure 1, the zero lies between 1.4142 and 1.5925, so $2.828<\pi<3.185$. With the pipes up to 6 and up to 8 one gets $3.139<\pi<3.142$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\cos\frac\pi2=0$, first zero | Tank 3 at its mark for the first time | To define $\pi$ without a circle |
| Falling the whole time | It passes 0 once | "Exactly one" |
| $(a,b)$ becomes $(-b,a)$ | A quarter turn of the plan | All other values from the first quarter |
| Period $2\pi$ | The soap bows and starts again | To make large $x$ small |
| $\sin10=-\sin0.5752$ | Turn back first, then add | How calculators work |
| Speed 1 | One metre per minute | $x$ is an arc: on trust until N2 |

## Think about it

1. Where is the soap after $\frac{7\pi}{2}$ minutes, and what are the two levels?
2. When are both tanks at the same height for the first time, and how high is that?
3. Oliver says: "$\cos x$ is 0 at 1.5708, my calculator shows it." What is wrong about it?

::: {.answers}
**Answers.** 1. Seven quarter turns are one whole round and three quarters. The soap is at the bottom: $\cos\frac{7\pi}2=0$ and $\sin\frac{7\pi}2=-1$. 2. At minute $\frac\pi4$. The rule of the quarter turn at $x=-\frac\pi4$ says $\sin\frac\pi4=\cos\left(-\frac\pi4\right)$, and the cosine has only even powers, so this is $\cos\frac\pi4$. Both squares together are 1, so each level is $\frac1{\sqrt2}$, about 0.707. Before that, tank 3 is higher, because it falls and tank 4 rises. 3. At 1.5708 the level is −0.0000037. A calculator with few digits rounds it to 0. The zero is $\frac\pi2=1.57079632\ldots$, and 1.5708 is a little too late.
:::

## History notes

**A letter, and a bill.** The sign $\pi$ was first used for our number by William Jones in 1706. He was a Welshman who had been a teacher of mathematics in the coffee houses of London, where for a penny one got a lecture together with the right to drink coffee. Euler took over the sign in 1737, and then it stayed. The number itself has had worse luck. In 1897 the House of Representatives of Indiana passed a bill with a new "mathematical truth" about the area of a circle, and not one member voted against it. The Senate put it off for an indefinite time.

*Source: J. J. O'Connor and E. F. Robertson, "William Jones" and "A history of Pi", MacTutor History of Mathematics, University of St Andrews.*
