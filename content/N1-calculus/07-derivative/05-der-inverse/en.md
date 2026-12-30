---
title: The Miller Reads It Backwards
form: 2
quote: "Everybody asks when I will be full. Nobody asks whether I would like to be."
by: "The tenth sack, still empty"
---

In thirty years nobody had asked the miller how many sacks she fills in an hour. They come to the window and say: "One more, please. How long will it take?" For thirty years she had answered "Not long", and people had missed coaches, dinners and one wedding. Now a driver stood at the window in the snow. His sledge was to leave in $25$ minutes. On it lay nine full sacks, and he wanted a tenth.

The miller opened her book. She opened the gate finger by finger, so the stone turned faster all day long. On the left stood the hours of work and on the right the sacks. After $t$ hours there were $\frac{t^2}4$ sacks. "There is everything in it," she said, "but the wrong way round." She laid her finger on the right column and moved it to the left. *How does one get from a speed in sacks an hour to the time for one sack?*

## The book from right to left

From left to right the book is a function $f$: one puts in the hours and gets the sacks. From right to left it is one too. One puts in the sacks and gets the hours. This is the **inverse function** of Chapter 6. We call it $g$ here.

| Hours $t$ | Sacks $f(t)=\frac{t^2}4$ |
|---:|---:|
| 2 | 1 |
| 4 | 4 |
| 6 | 9 |
| 8 | 16 |

Nine sacks belong to six hours of work, so $f(6)=9$ and $g(9)=6$. In general $s$ sacks need $g(s)=2\sqrt s$ hours.

![Figure 1. The same book, read in two directions. The orange arrow goes from the sacks to the hours.](figs/01-en.svg)

After $6$ hours the stone has the speed $f'(6)=\frac62=3$ sacks an hour. If three sacks come in one hour, then one sack needs a third of an hour, and that is $20$ minutes. One must turn the number over, together with its unit: from sacks an hour we get hours a sack. The number $\frac13$ is the *reciprocal* of $3$. This is not the same as the inverse function. A reciprocal turns a number over, and the inverse function turns the question round, from "how many sacks?" to "how long?".

## Thirteen minutes

Oliver had been faster. He knew that $f'(t)=\frac t2$. The driver had nine sacks, so he put in nine and got $4.5$ sacks an hour. Turned over, that is a good thirteen minutes. "Thirteen minutes," he called out of the window, and the driver took off one boot and began to warm his foot.

After thirteen minutes the sack was only two thirds full. After $19\frac12$ minutes it was tied up, and the driver had two warm feet and one cold boot. What had gone wrong? Nine was the number of the *sacks*. But into $f'$ one must put *hours*. After nine hours the stone would make $4.5$ sacks an hour, but it had run for only six.

![Figure 2. What thirteen minutes give: a sack that is two thirds full. After nineteen and a half it is full, and the sledge can still leave in time.](figs/02-en.svg)

So we must go from the nine sacks *back* to the six hours, read the speed $3$ there, and turn it over.

The $20$ minutes are not exact either. The stone gets faster while the sack is filled, so the tenth sack needs a little less, and the ninth had needed a little more, $20.6$ minutes. But for a small part $k$ of a sack it fits better and better:

| Sack, a part $k$ | Time for it, divided by $k$ |
|---:|---:|
| 1 | 19.47 minutes |
| 0.1 | 19.94 minutes |
| 0.01 | 19.99 minutes |

::: {.verse}
**One Sack More**

| The sacks are nine. Don't ask the nine
| How fast the millstone goes.
| Go back along the miller's line
| And ask the clock. It knows.
|
| Six hours have gone. The speed is three.
| Turn three about, and then
| A third part of an hour will be
| Enough for number ten.
:::

## Up becomes across

We can see all this without a stone. The graph of $f$ has the hours across and the sacks up. The graph of $g$ has the sacks across and the hours up. It is the same curve, and only the two axes have changed places. That is a reflection in the slanted line $y=x$, the dashed line in Figure 3. A small triangle under the tangent that goes $1$ across and $3$ up in one picture goes $3$ across and $1$ up in the other.

![Figure 3. On the left the sacks by the hours, on the right the hours by the sacks. The triangle is the same one, turned over.](figs/03-en.svg)

So the slope $m$ becomes the slope $\frac1m$, first for lines through two points and then for the tangent. This is how it looks as a calculation. Let $b=f(a)$, and let $b$ change by a small $k\ne0$. Then the time changes from $a$ to $a+h$, where $f(a+h)=b+k$. So $k=f(a+h)-f(a)$, and

$$\frac{g(b+k)-g(b)}k=\frac h{f(a+h)-f(a)}.$$

On the right stands the difference quotient of $f$, turned over. When $k$ goes to $0$, then $h$ goes to $0$ too: a very small piece of a sack needs only very little time. (The next section says when this is certain.) So the quotient of $f$ goes to $f'(a)$, and the whole, which is one divided by it, goes to $\frac1{f'(a)}$:

$$g'(b)=\frac1{f'(a)}\qquad\text{with }b=f(a).$$

On the left we take the slope at $b$, on the right at $a$. Oliver had taken $f'$ at $b$.

## Three bad days

The calculation used three things without a word about them, and there is a bad day for each of them.

On the first bad day the baker fetches flour, and he fetches it faster than the stone can grind. At noon there are nine sacks, then only seven, and in the evening nine again. To the question "When were there nine?" there are two answers, and the book cannot be read from right to left at all. So $f$ must go strictly in one direction, always up or always down.

On the second bad day a neighbour puts down three sacks at once. The number leaps from nine to twelve. Now nobody can say when there were eleven, for this never happened. So $f$ must have no jump. If $f$ is continuous on an interval and strictly goes one way, then by Chapter 6 $g$ is defined on an interval too, and is continuous. That is where we got our "$h$ goes to $0$".

The third bad day is every day, in the morning. At the time $0$ the stone stands still, $f'(0)=0$. How long does a sack take at this speed? $\frac10$ is not a number. The first hundredth of a sack takes $\frac15$ of an hour, so at this pace a sack would take $20$ hours. With the first ten-thousandth it would be $200$ hours. In the mirror the flat start becomes a wall. The graph of $\sqrt s$ stands upright at $0$, and there is no derivative. The same happened with the crack in the plate in Chapter 7.3, for the cube root is the inverse of $x^3$, and $x^3$ is flat at $0$. So $f'(a)$ must not be $0$.

![Figure 4. Three bad days: two hours for nine sacks, no hour for eleven, and a flat start that becomes a wall in the mirror.](figs/04-en.svg)

::: {.verse}
**In the Mirror**

| One step across and three steps high,
| So steep a curve can be.
| The mirror shows it going by
| With one step up for three.
|
| But where the curve lies flat and low
| The mirror shows a wall.
| How steep a wall is, none can know.
| It has no slope at all.
:::

## All roots at once

What is this good for, if one does not sell flour? In Chapter 7.1 we needed a trick for the square root. Now we get all roots together. Let us take the cube root at $8$. It is the inverse of $x^3$. We go back from $8$ to $2$, there $x^3$ has the slope $3\cdot2^2=12$, and turned over this is $\frac1{12}$. At any other $y>0$ we go back to $\sqrt[3]y$:

$$\bigl(\sqrt[3]y\bigr)'=\frac1{3\,\bigl(\sqrt[3]y\bigr)^2}.$$

One can also write the cube root as a power, $\sqrt[3]y=y^{\frac13}$. This fits the rule for powers of powers, for $\bigl(y^{\frac13}\bigr)^3=y^{\frac13\cdot3}=y$. And $y^{-s}$ is short for $\frac1{y^s}$. Then our result is $\frac13\,y^{-\frac23}$, and $-\frac23$ is $\frac13-1$. That is the power rule again! With $n$ in the place of $3$ it works in the same way:

$$\bigl(y^{\frac1n}\bigr)'=\frac1n\,y^{\frac1n-1}.$$

A **rational number** is a fraction $\frac pq$ of whole numbers. The power $x^{\frac pq}$ is the $p$-th power of a $q$-th root, so the chain rule of Chapter 7.4 gives its derivative. For a negative exponent, the rule for $\frac1g$ helps:

$$\left(\frac1{x^s}\right)'=-\frac{s\,x^{s-1}}{x^{2s}}=-s\,x^{-s-1}.$$

So for $x>0$ we have $(x^r)'=r\,x^{r-1}$ for each rational number $r$.

## The grandmother's book

On the shelf there was a second book, from the miller's grandmother. She did not start with a standing stone, and she opened the gate more boldly. After $t$ hours she had $t+t^3$ sacks. Both parts grow all the time, so this book too can be read from right to left. When did she have $s$ sacks? One would have to solve $t+t^3=s$ for $t$, and there is no simple formula for that. Oliver was about to put the book back.

But who needs the formula? We ask at two sacks. One hour gives $1+1=2$, so $g(2)=1$. The speed there is $1+3\cdot1^2=4$ sacks an hour. So $g'(2)=\frac14$, a quarter of an hour for a sack. We know one single value of $g$, and yet we have its slope there.

![Figure 5. The grandmother's book. We go from 2 sacks back to 1 hour, and there the slope is 4. After 2 hours it is 13, but nobody asked for that.](figs/05-en.svg)

Who puts in two here gets $1+3\cdot2^2=13$ and promises a sack in under five minutes. The driver had put his boot on again and wanted to know no more about it.

| Asked at | Hours of work | Speed there | Time for a sack |
|---|---:|---:|---:|
| 9 sacks, the miller | 6 | 3 | $\frac13$ hour |
| 2 sacks, the grandmother | 1 | 4 | $\frac14$ hour |
| 0 sacks, the miller | 0 | 0 | no number |

## The road so far

![Figure 6. From the window to the grandmother's book.](figs/06-en.svg)

The tenth sack lay on the sledge five minutes before the time. Next to it sat Professor Abel with a cup of tea that the miller had filled to the brim. When the sledge started, half of the tea jumped into his lap. Later they went much faster, over the flat fields, and the rest of the tea lay in the cup as still as in a cupboard. "So it was not the speed," said the professor and looked at his trousers. What was it then?

## The mathematical secret

> **Theorem (derivative of the inverse function).** Let $f$ be continuous and strictly monotone on an open interval, and let $g$ be its inverse function. If $f$ is differentiable at $a$ and $f'(a)\ne0$, then $g$ is differentiable at $b=f(a)$, and
> $$g'(b)=\frac1{f'(a)}=\frac1{f'(g(b))}.$$
>
> **Roots and powers.** For each rational number $r$ and each $x>0$,
> $$(x^r)'=r\,x^{r-1}.$$

"Strictly monotone" means: always up or always down, without a place where the value stays the same. The last form of the first line is read from the inside to the outside: from $b$ back to $g(b)$, there take $f'$, and then turn it over.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Inverse function | The book from right to left | From the sacks to the hours |
| Slope $\frac1m$ | The triangle that is turned over | The speed of the inverse |
| The right place | The driver with one boot | Go back to $a$ first, then take $f'(a)$ |
| $f'(a)\ne0$ | The flat start becomes a wall | Shows where the root has no slope |
| No formula needed | The grandmother's book | One value and one slope are enough |

## Think about it

1. Let $f(x)=x^5+2x-1$, and let $g$ be its inverse. It goes strictly up. How large is $g'(2)$?
2. Find the derivative of $x^{\frac23}$ for $x>0$, and that of $\sqrt[3]{x^2+1}$ for all $x$.
3. Oliver wants to read $x^2$ backwards on the interval $(-1,1)$. Which of the three bad days is it?

::: {.answers}
**Answers.** 1. We look for the $x$ with $f(x)=2$. It is $1$, for $1+2-1=2$. Now $f'(x)=5x^4+2$, so $f'(1)=7$ and $g'(2)=\frac17$. 2. The first is $\frac23x^{-\frac13}$. The second is a function in a function: $\frac13(x^2+1)^{-\frac23}\cdot2x$. The inner value $x^2+1$ is always at least $1$, so the root never stands at its bad place $0$. 3. It is the first: $x^2$ goes down and then up, and $\frac14$ is the value at $\frac12$ and at $-\frac12$. If one takes only $(0,1)$, it works.
:::

## History notes

**Two points on two lines.** To explain his logarithms, printed in 1614, John Napier used two points that start together with the same speed. One runs evenly along its line. The other has a line of fixed length before it, and at each place its speed is equal to the distance that is still left. So it gets slower and slower. Napier called the distance that the even point has covered the logarithm of the distance that is left to the other. In the words of today, the slow point gives the distance left as a function of the time. The logarithm is this function read backwards, from the distance to the time.

*Source: J. J. O'Connor and E. F. Robertson, "John Napier", MacTutor.*
