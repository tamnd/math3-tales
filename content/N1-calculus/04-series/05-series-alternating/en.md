---
title: One Step Forward, a Shorter One Back
form: 2
quote: "I have been open and shut eleven times this morning. Please make up your minds."
by: "The gate at the end of the Bridge of Flat Stones"
---

The gate at the end of the bridge could not decide if it was open. Oliver had pushed it. It swung out over the sill by $1$ metre, came back by $\frac12$ metre, went out again by $\frac13$, back by $\frac14$, and so on, and it creaked a little each time.

The mason Dolsemm knelt beside it with a hammer and a chisel. She had to cut a notch in the stone of the sill, for the latch, exactly where the gate comes to rest. "And when will that be?" she asked. Alice looked at the gate, which was just going out by $\frac15$ metre. A thing that goes to and fro with $\frac1n$ metre in swing number $n$ has no last swing.

![Figure 1. The end of the gate over the sill. It starts at 0, goes out to 1 metre, back to 1/2, out to 5/6 and back to 7/12.](figs/01-en.svg)

Can one know where the gate will rest while it is still swinging?

## Two walls that come nearer

"We must wait," said Oliver, and sat down. Alice wrote down where the gate had turned.

| Swing | Out or back, m | It turns at, m, about |
|---:|---:|---:|
| 1 | +1 | 1.000 |
| 2 | −1/2 | 0.500 |
| 3 | +1/3 | 0.833 |
| 4 | −1/4 | 0.583 |
| 5 | +1/5 | 0.783 |
| 6 | −1/6 | 0.617 |

The places in the last column are running totals. The first is $1$, the second $1-\frac12$, the third $1-\frac12+\frac13$. A sum in which plus and minus take turns is called an **alternating series**:

$$1-\frac12+\frac13-\frac14+\frac15-\frac16+\cdots$$

Read only the outer turning points: $1.000$, $0.833$, $0.783$. They come in. That must be so, for the gate has gone back by $\frac12$ and then out by only $\frac13$. It cannot reach the old place. Now read the inner ones: $0.500$, $0.583$, $0.617$. They go out, for the same reason.

So each swing builds a wall that the gate never passes again. After the first two swings it is caught between $0.5$ and $1$. After two more it is caught between $0.583$ and $0.833$. The room between the last two turning points is as long as the last swing, and it shrinks to $0$.

![Figure 2. The turning points of twenty swings. The outer ones fall, the inner ones rise, and the room between them closes.](figs/02-en.svg)

So there is only one place where it can come to rest. The inner points rise and have a ceiling, for example the point $1$. As with the neighbour's bill, what rises below a ceiling goes to a number. The outer points fall and have a floor, and so they go to a number too. The distance between the two is less than any swing, and the swings go to $0$. So the two numbers are the same. We call it $L$.

This is the **alternating series test**. It asks for three things: the signs take turns, each swing is shorter than the one before, and the swings go to $0$. Then the series has a sum.

## Cut now

Dolsemm did not want to know that there is a place. She wanted to know where it is, and to be home for supper. But she had seen something that the two others had not. The gate always rests between the last two turning points. If it has just turned, and the next swing is $\frac1{10}$ metre long, then the place $L$ is on the way of this next swing. So it is at most $\frac1{10}$ metre away.

So the error is never larger than the first swing that you leave out. You even know the side: after a swing out you are too far out, and after a swing back you are too far in.

| Swings seen | The gate is at, m | The error is at most, m | The true error, about, m |
|---:|---:|---:|---:|
| 9 | 0.745635 | 1/10 | 0.0525 |
| 99 | 0.698172 | 1/100 | 0.0050 |
| 999 | 0.693647 | 1/1000 | 0.0005 |
| 9999 | 0.693197 | 1/10000 | 0.00005 |

The last column uses the number $L$, which stands a little further down. The bound is right, but the gate is slow: each new digit costs ten times as many swings. And for this gate the true error is about one half of the bound.

Dolsemm had noticed that too, with her chisel in her hand. Two neighbouring swings are almost equally long. So $L$ lies nearly in the middle between the last two turning points, and she marked the middle. After ten swings the middle is at $0.6956$ metres, and the error is only $2.5$ millimetres. After a hundred swings the error is a fortieth of a millimetre, and no chisel cuts so well.

![Figure 3. The rooms between two neighbouring turning points. Each room lies inside the one before, and the dot in the middle is already near the end.](figs/03-en.svg)

The number itself is $L=0.693147\ldots$. It has a name, the natural logarithm of $2$. What that is, and why the gate rests just there, a later chapter of this book will show. For the notch it was enough to know it to a millimetre.

::: {.verse}
**The Gate**

| Out goes the gate, then back, but less,
|     Then out, but less than back.
| Each turn leaves smaller room to guess,
|     Each swing a shorter track.
|
| You need not wait until it's still:
|     Mark its last turns, and then
| The place lies in between, and will
|     Not leave that room again.
:::

## Two gates that will not rest

Oliver now tested other gates in his mind. If one of the three things is missing, the test promises nothing.

In the first gate the swings get shorter but do not go to $0$. Swing number $n$ is $1+\frac1n$ metres long. Its turning points are $2$, $0.5$, $1.833$, $0.583$. The outer ones come in and the inner ones go out, but a metre always stays between them. This gate will swing for all time between two places.

In the second gate the swings go to $0$, but they do not get shorter each time. It goes out by $1,\frac12,\frac13,\ldots$ and back by $1,\frac14,\frac19,\ldots$. For the third and fourth swings that is $\frac12$ out and $\frac14$ back, and then $\frac13$ out and $\frac19$ back. The swings back have a total of less than $2$. But the swings out are the steps by which the flat stones of the bridge jut out, each over the next, and their total passes each number. So the gate wanders slowly off along the river.

And if the signs do not take turns? If the swings $1,\frac12,\frac13,\frac14,\ldots$ all go out, they are the steps of the flat stones again, and they pass each point on the river.

![Figure 4. Above, a gate whose swings do not go to 0. Below, a gate that goes out farther than it comes back. Neither comes to rest.](figs/04-en.svg)

| The gate | In turn? | Shorter each time? | To 0? | It rests? |
|---|---|---|---|---|
| $1,-\frac12,\frac13,-\frac14,\ldots$ | Yes | Yes | Yes | Yes |
| $2,-\frac32,\frac43,-\frac54,\ldots$ | Yes | Yes | No | No |
| $1,-1,\frac12,-\frac14,\frac13,-\frac19,\ldots$ | Yes | No | Yes | No |
| $1,\frac12,\frac13,\frac14,\ldots$ | No | Yes | Yes | No |

The first two conditions build the walls, and the third closes the room between them. The test says only that a gate with all three will rest. It does not say that each other gate wanders off. Some gates rest although a few swings are too long.

## Four swings for a sine

In a triangle with a right angle, the sine of an angle is the side opposite to it, divided by the longest side. Your calculator has a key for it. For an angle of one radian, about $57$ degrees, one can also get it from an alternating sum:

$$\sin 1=1-\frac1{3!}+\frac1{5!}-\frac1{7!}+\frac1{9!}-\cdots$$

Here $3!$ means $1\cdot2\cdot3=6$, and $5!=120$, and $7!=5040$. Why the sine is such a sum is for a later chapter, so take it on trust today. But how far does one have to add? The swings get shorter each time and go to $0$. If you stop after four of them, you have $0.841468$. The next swing would be $\frac1{9!}$, that is $\frac1{362\,880}$. So the error is less than $0.000003$, and because the last swing went back, the value is a little too small.

![Figure 5. Four swings are enough for the sine of 1. The third is very short, and the fourth is too short to be seen. The scale at the side does not begin at 0.](figs/05-en.svg)

## The road so far

![Figure 6. What to ask a sum with plus and minus in turn.](figs/06-en.svg)

Alice cut a poem into the wood of the gate, where one sees it only when it is open:

::: {.verse}
**The Rule of the Latch**

| Plus and minus, turn by turn,
|     Shorter each, and down to nought:
| Then the total, you will learn,
|     In between two ends is caught.
|
| If you stop, you need not doubt
|     How much error there can be:
| At the most the swing left out,
|     First of those you did not see.
:::

The latch fell into the notch and held. Oliver had written each swing on a slip of paper and piled the slips in the right order. Then Euclid the cat jumped on the pile, and the slips lay all over the sill. It was the same slips, and none was missing. If the gate made the same swings in another order, would it come to rest in the same notch?

## The mathematical secret

> **Alternating series test (Leibniz).** Let $a_1\ge a_2\ge a_3\ge\cdots\ge0$ and $a_n\to0$. Then
>
> $$\sum_{k=1}^\infty(-1)^{k+1}a_k=a_1-a_2+a_3-a_4+\cdots$$
>
> converges. Its sum $L$ lies between any two neighbouring partial sums $s_n$ and $s_{n+1}$, and so $\lvert L-s_n\rvert\le a_{n+1}$.

The factor $(-1)^{k+1}$ is $+1$ for odd $k$ and $-1$ for even $k$, and so it makes the signs take turns. The numbers $a_k$ are the lengths of the swings, without a sign. The partial sum $s_n$ is the place of the gate after $n$ swings. The proof is the picture with the two walls: $s_1\ge s_3\ge s_5\ge\cdots$ and $s_2\le s_4\le s_6\le\cdots$, and the distance $s_{2m-1}-s_{2m}=a_{2m}$ goes to $0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Alternating series | A gate that swings to and fro | Sums with plus and minus in turn |
| Two walls | The outer turns come in, the inner ones go out | See that there is only one place of rest |
| The error | The first swing that is left out | Know when one may stop |
| The middle | Dolsemm's mark between the last two turns | A much better guess for slow gates |
| Three conditions | The gate that wanders off along the river | Check before one uses the test |

## Think about it

1. A gate makes the swings $+1,-\frac14,+\frac19,-\frac1{16},\ldots$. Does it come to rest? After nine swings, how large is the error at most, and is the gate too far out or too far in?
2. Oliver wants the place $L$ of the first gate with an error of at most $\frac1{1\,000\,000}$. How many swings does he need by the bound? What would you advise him?
3. Somebody says: "A series with plus and minus in turn, whose terms go to $0$, has a sum." Which gate do you show?

::: {.answers}
**Answers.** 1. Yes, for the swings $\frac1{n^2}$ get shorter and go to $0$. After nine swings the error is at most the tenth swing, $\frac1{100}$ metre. The ninth swing went out, so the gate is too far out. 2. By the bound $999\,999$ swings are enough, for swing number $1\,000\,000$ is then the first one that is left out. It is better to take the middle between two neighbouring turning points and to have supper. 3. The gate that wanders off, $1,-1,\frac12,-\frac14,\frac13,-\frac19,\ldots$. The swings go to $0$, but they do not get shorter each time.
:::

## History notes

**The middle in Kerala.** Madhava lived in Kerala in the south-west of India, from about 1350 to 1425. His mathematical writings are lost, but later scholars from Kerala, such as Nilakantha, reported on his work. They knew the alternating sum $1-\frac13+\frac15-\frac17+\cdots$, whose value is $\frac\pi4$. This gate is slow too. By their account Madhava did more than stop. After $n$ swings he added a correction with the right sign, and the simplest one was $\frac1{4n}$. The next swing has the length $\frac1{2n+1}$, so his correction is about one half of it. This is Dolsemm's mark in the middle, made in Kerala about the year 1400.

*Source: J. J. O'Connor and E. F. Robertson, "Madhava of Sangamagrama", MacTutor, University of St Andrews.*
