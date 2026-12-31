---
title: The Door with Two Inscriptions
form: 2
quote: "I have waited so long for my bath that I am beginning to enjoy it."
by: "A guest, from behind a towel"
---

By breakfast there were six orders for baths on the counter, and all of them asked the wrong question.

The first tap in the wall can be asked how many litres there are after 3 minutes, and it answers 20.09. But no guest had written "a bath of 3 minutes, please". They wrote how much water they wanted. A lady with a small dog wanted 2 litres for the dog. A captain, who washes his boat along with himself, wanted a million. Alice copied the orders into a table, with an empty column for the minute at which the tap has to be closed, and nobody knew how to fill it.

## A column with one answer

The plumber took the pencil for sums and asked two things. Does each amount come at some minute? And does it come only once?

It comes at most once, because the water always rises: what has been passed does not return. And it comes, because of two facts. Forward in time the water becomes as high as one likes, and backward in time it becomes as low as one likes. In between it makes no jump. In Chapter 6 a river that went from one height to another without a jump had to pass each height between them.

So to each *positive* number of litres there belongs exactly one minute. This minute is called the **natural logarithm** of the number, and it is written $\ln y$. The plumber went to the second tap in the wall. It has a dial with litres and a pointer for minutes, and that is all it does: it reads the first tap backwards.

$$
\exp(\ln y)=y,\qquad \ln(\exp x)=x .
$$

| Order | Litres | Close after so many minutes |
|:---|---:|---:|
| a jug | 1 | 0 |
| the dog | 2 | 0.693 |
| a foot bath | 3 | 1.099 |
| twins, in one tub | 6 | 1.792 |
| the guest of last night | 100 | 4.605 |
| the captain | 1,000,000 | 13.816 |

The jug is easy, for 1 litre is in the tub from the start: $\ln1=0$. And $\ln e=1$, because after one minute there are $e$ litres, about 2.72.

![Figure 1. The curve of the first tap, read backwards. Go from the litres to the curve and then down to the minute.](figs/01-en.svg)

Two more notes came later. One guest wanted a bath with 0 litres, "dry, please", and one, who must have been angry about something, wanted −5. The second tap has no answer for them. A tenth of a litre was there at minute −2.3, and a thousandth at minute −6.9, but the tub never held 0 litres, and never less than that. *A number has a logarithm if it is positive, and only then.*

![Figure 2. The same curve with the litres on the horizontal axis. This is what the second tap shows. Near 0 litres it falls below each depth, and it never touches the upright axis at 0.](figs/02-en.svg)

## Twice as much, a little later

How does one fill the column without trying each time? Look at the twins. Six litres are twice three litres. The dog's 2 litres need 0.693 minutes, the foot bath's 3 litres need 1.099. After both times together there are, by the rule for adding from the last tale, $\exp(\ln2+\ln3)=2\cdot3=6$ litres. So

$$
\ln6=\ln2+\ln3=0.693+1.099=1.792 .
$$

For any two positive numbers the same line says

$$
\ln(xy)=\ln x+\ln y .
$$

Multiplying litres is adding minutes. For the captain, take 10 litres, which need 2.303 minutes, and multiply six times by 10: $6\cdot2.303$ is about 13.8. A division takes minutes away: $\frac xy$ times $y$ is $x$, so $\ln\frac xy+\ln y=\ln x$, and this says $\ln\frac xy=\ln x-\ln y$. Half a litre was there at minute $0-0.693$.

![Figure 3. Two pieces of a tape with minutes. The piece for 2 and the piece for 3, laid end to end, reach the mark for 6.](figs/03-en.svg)

For more than three hundred years people did their long multiplications in this way. They looked up two logarithms in a book, added them, and looked up which number has this sum. An addition of two long numbers is done in a minute, a multiplication is not.

## The door

In the corridor behind the counter was a door with two wings, and each wing had an inscription of its own. On the left one stood *How long must one wait?* On the right one stood *How much lies under the curve?* Alice went in on the left, and Oliver, who does not like waiting, on the right. Behind each there was a dark passage with several corners.

Alice came with a question about time: how long does the tap need to get from 1 litre to 2? She had the answer already, about 0.6931 minutes.

Oliver found a wall in his passage. On it was painted a curve which has the height $\frac1t$ above each point $t$ of the floor. He was to measure the area under it, from $t=1$ to $t=2$. He did what Chapter 10 does, and laid strips below the curve and strips above it. The true area is between the two sums:

| Strips | Sum of the low strips | Sum of the high strips |
|---:|---:|---:|
| 2 | 0.5833 | 0.8333 |
| 10 | 0.6688 | 0.7188 |
| 100 | 0.6907 | 0.6957 |
| 1000 | 0.6929 | 0.6934 |

![Figure 4. Ten low strips (dark) and ten high strips (light) under and over the curve with the height 1/t.](figs/04-en.svg)

Then both passages turned one last time, and Alice and Oliver bumped their heads together. They were standing in the same small cupboard, and each was holding a piece of paper. On hers stood 0.6931. On his stood "more than 0.6929, less than 0.6934".

::: {.verse}
**The Two Passages**

| She took the left, he took the right.
|     She waited, and he drew.
| They met in darkness, nose to nose,
|     And neither of them knew
|
| How waiting could come out as large
|     As space above a floor,
| And yet they stood in one small box
|     Behind a double door.
:::

## Why there is one cupboard

Her number lies between his two numbers. That can still be an accident. So let us walk through Alice's passage with Oliver's strips in the hand.

Take the first of ten strips, from 1 litre to 1.1 litres. How long does the tap need for this tenth of a litre? Its flow is as large as the content. So it is at least 1 litre per minute here, and at most 1.1. At the slow flow, a tenth of a litre takes $\frac{0.1}{1}=0.1$ minutes. At the fast flow it takes $\frac{0.1}{1.1}$, about 0.0909 minutes. The true time is between them. But 0.1 is the area of Oliver's first high strip: width 0.1, height $\frac11$. And 0.0909 is the area of his first low strip: width 0.1, height $\frac1{1.1}$.

It is the same at each strip. When there are $t$ litres, the next small bit takes its width divided by $t$ in minutes, or a little less, because the flow grows on the way. *Each bit of waiting is a thin strip under $\frac1t$.* So the whole waiting time is between the sum of the low strips and the sum of the high strips, for 10 strips, for 1000, for any number of them. The area is between the same two sums. And their gap becomes as small as one likes, so only one number has room in it. Waiting time and area are the same number. For the area from 1 to $x$ under the curve $\frac1t$ we use the sign of Chapter 10, a long S for "sum", with the two ends at its foot and its head. After it stands one thin strip, $\frac1t$ high and $dt$ wide:

$$
\ln x=\int_1^x\frac{dt}{t}\qquad\text{for } x>1 .
$$

For $x$ below 1 one walks from 1 to the left, and the area counts as negative, just like the minutes before the start.

The strip also tells the slope of the logarithm. At $t$ litres, a bit more water takes the width divided by $t$, so time per litre is $\frac1t$:

$$
\ln' x=\frac1x .
$$

At 1 litre the next litre is slow to come. At 1000 litres it takes about a thousandth of a minute.

## The areas that are all alike

Now each can use the passage of the other. Alice knows that the tap needs the same time from 1 to 2 as from 2 to 4 and from 4 to 8, because each is one doubling. So the areas over these pieces of the floor must be equal. And Oliver can see it: the piece from 2 to 4 is twice as wide as the piece from 1 to 2, and the curve over it is half as high.

![Figure 5. Three areas under 1/t, each about 0.693. Each is twice as wide and half as high as the one before.](figs/05-en.svg)

So does $\ln x$ stop somewhere? The curve $\frac1t$ sinks lower and lower, and Oliver would have sworn that the area under it is limited. But each doubling brings another 0.693, and one can double without end. After a hundred doublings the logarithm is about 69. *The logarithm has no ceiling*, but it rises slowly.

This is a true help wherever numbers run over many sizes. The strength of a sound, for example, is given in steps: a sound that is ten times as strong is one step higher. On such a scale a whisper and an aeroplane fit on one page.

## The road so far

![Figure 6. Two ways lead to one number: the tap read backwards, and the area under 1/t.](figs/06-en.svg)

::: {.verse}
**Forty-Two Ticks**

| From one to two the tap must run
|     For forty ticks and two.
| From two to four is twice as much,
|     And forty-two will do.
|
| A million litres, what a sea!
|     The captain packs a hat.
| It's twenty doublings, nothing more,
|     And he can wait for that.
:::

The guest of the evening had his 100 litres after 4 minutes and 36 seconds. Unfortunately he had poured the whole bottle of soap into them. The foam grew all night and all morning. It doubled each hour, and at noon the plumber measured exactly one bucket of it. How much there will be 2 hours or 3 hours after noon, everybody could say. But how much is there after $\sqrt2$ hours?

## The mathematical secret

> **Definition.** For $y>0$, $\ln y$ is the only real number $x$ with $\exp x=y$. The natural logarithm $\ln$ is defined for positive numbers only.
>
> **Rules.** For $x,y>0$: $\ln(xy)=\ln x+\ln y$, $\ln\dfrac xy=\ln x-\ln y$, and $\ln(x^n)=n\ln x$ for each whole number $n$.
>
> **Slope and area.** $\ln'x=\dfrac1x$ and $\ln x=\displaystyle\int_1^x\frac{dt}{t}$ for $x>0$.
>
> **How it grows.** $\ln$ is continuous and strictly increasing, and it takes every real value once.

How to read the signs: $\ln$ is read "natural logarithm of". The sign $\int_1^x\frac{dt}t$ is the area under $\frac1t$ from 1 to $x$, as in Chapter 10. For $x<1$ it is minus the area from $x$ to 1.

There is a second proof, without strips. The slope of an inverse function is 1 divided by the slope of the function, so $\ln'y=\frac1{\exp(\ln y)}=\frac1y$. The area up to $x$ also has the slope $\frac1x$, by the main theorem of Chapter 11. Two functions with the same slope differ by a constant (Chapter 8), and at 1 both are 0.

Some books start with the area. They *define* $\ln x$ as the area under $\frac1t$, and the first tap as its inverse. Both roads lead to the same wall.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\ln$ is the inverse of $\exp$ | An order in litres, an answer in minutes | Solving $e^x=y$ |
| Only for $y>0$ | The dry bath gets no minute | Knowing when one may write $\ln$ |
| $\ln(xy)=\ln x+\ln y$ | Two pieces of tape end to end | Turning products into sums |
| $\ln x=\int_1^x\frac{dt}{t}$ | Two passages, one cupboard | The integral of $\frac1t$ |
| $\ln'x=\frac1x$ | The thousandth litre comes at once | Slopes of everything with $\ln$ |
| No ceiling, but slow | Each doubling costs the same | Scales for many sizes |

## Think about it

1. You know $\ln2=0.693$ and $\ln3=1.099$. When does the tap reach 12 litres, and when was there $\frac32$ of a litre?
2. Why is $\ln x$ at most $x-1$ for each $x>1$? Think of the area and of one rectangle.
3. Oliver adds $1+\frac12+\frac13+\cdots+\frac1{1000}$. Which strips under or over the curve $\frac1t$ are these numbers, and about how large must the sum be?

::: {.answers}
**Answers.** 1. $12=2\cdot2\cdot3$, so the time is $0.693+0.693+1.099=2.485$ minutes. For $\frac32$ it is $1.099-0.693$, about 0.406 minutes. (With more places: 0.4055.) 2. From 1 to $x$ the curve $\frac1t$ is at most 1 high. So the area under it fits into a rectangle with the width $x-1$ and the height 1. 3. They are high strips of width 1: the number $\frac1k$ stands on the floor from $k$ to $k+1$. So the sum is larger than $\ln1001$, about 6.91. Push each strip to the left by 1. Then all but the first are low strips, so the sum is smaller than $1+\ln1000$, about 7.91. It is 7.49. That the harmonic sum of Chapter 4 has no ceiling, and that $\ln$ has none, is one fact.
:::

## History notes

**A quarter of an hour.** John Napier of Merchiston in Scotland published his logarithms in 1614. In the summer of 1615 Henry Briggs travelled from London to Edinburgh to see him, which took at least four days. An old account tells how they met: almost a quarter of an hour passed, and each looked at the other with admiration before one word was spoken. Then they agreed on better tables, in which the logarithm of 1 is 0. Another story says that Napier asked a miller near his house to stop the mill, because its clack disturbed his thoughts.

*Source: J. J. O'Connor and E. F. Robertson, "John Napier", MacTutor History of Mathematics, University of St Andrews.*

**A book of 1250 pages.** The Jesuit Gregory of Saint-Vincent wanted to make a square with the same area as a circle, with ruler and compass. His book about it appeared in 1647 and has more than 1200 pages. The proof was wrong: Huygens found the error on page 1121. But the same book shows that the areas under the curve $\frac1t$, which is called a hyperbola, are equal when the ends are multiplied by the same number. His pupil Alphonse Antonio de Sarasa saw that such areas behave like logarithms.

*Source: J. J. O'Connor and E. F. Robertson, "Gregorius Saint-Vincent", MacTutor History of Mathematics, University of St Andrews.*
