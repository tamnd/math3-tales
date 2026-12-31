---
title: The Day the Mill Stood Still
form: 2
quote: "They say that the corner does not matter. I should like to see the cube without me."
by: "A lump of sugar, sitting in the corner"
---

On Sunday the gate is closed, and the wheel stands still. On the kitchen table lie the miller's pocket mirror, a sheet of squared paper, a calculator and a box with sugar lumps that she has counted. There are $331$. Whoever comes in may use everything. Only the sugar must be all there in the evening.

## The laboratory

### 1. Two sides of an instant

For a derivative one must look from both sides. We take a small $h$, draw a line from our point to the place $h$ before it and another one to the place $h$ after it, and read the two slopes. Then $h$ gets smaller. Here are four old friends of this chapter:

- the **cork** at the count of ten, with the distance $\frac{t^2}{10}$,
- the **new wheel** at the count of ten, which stood still and then went $2$ metres a second,
- the **crack** in the plate, $\sqrt[3]x$, at $0$,
- the **speed** of the sledge at the fourth letter box, $2t$ before $0$ and $3t^2$ after it.

Guess first: for which of the four do the two slopes close in on one number?

::: {.play #two-sides}
![](figs/01-en.svg)

**Do the two slopes meet?** On the screen, choose a curve and make $h$ smaller. The two dots always stand $h$ before the point and $h$ after it, and the picture is enlarged so that they stay in sight, as under a glass that gets stronger. The picture here shows the cork for $h=1$ and the new wheel for $h=1$.

On paper it goes like this. Take the calculator, and for each of the four curves work out $\frac{f(a)-f(a-h)}h$ and $\frac{f(a+h)-f(a)}h$, first with $h=1$, then with $h=0.1$ and $h=0.01$. For the cork $a=10$, so the first number is $\frac{10-8.1}1=1.9$.
:::

This is what comes out. Read it after your guess. In each box the slope on the left stands first and the slope on the right second.

| Curve | $h=1$ | $h=0.1$ | $h=0.01$ | Derivative |
|---|---:|---:|---:|---|
| Cork | 1.9 and 2.1 | 1.99 and 2.01 | 1.999 and 2.001 | 2 |
| New wheel | 0 and 2 | 0 and 2 | 0 and 2 | none, a corner |
| Crack | 1 and 1 | 4.6 and 4.6 | 21.5 and 21.5 | none, upright |
| Speed at box four | 2 and 3 | 2 and 0.3 | 2 and 0.03 | none, a corner |

The crack is the one to think about. Its two slopes are always equal, and still there is no derivative, for they grow beyond every number. Two sides that agree are not enough. They must agree on a number.

Look also at the picture while $h$ gets smaller. The cork becomes a straight line under the glass. The corner of the wheel does not change at all. And the crack stands up more and more.

![Figure 1. The crack under the glass, which gets ten times stronger each time. Both slopes are equal, and both grow without end.](figs/02-en.svg)

### 2. A mirror on the curve

Draw the curve $y=\frac{x^2}{10}$ on squared paper, one centimetre for one unit. It goes through $(2,0.4)$, $(4,1.6)$, $(5,2.5)$, $(6,3.6)$ and $(8,6.4)$. Draw the upright axis too, up to $12$. Now stand the pocket mirror upright on the paper, across the curve, at the point $(5,2.5)$. In the mirror you see a piece of the curve, and as a rule it makes a corner with the real piece. Turn the mirror until *the corner is gone* and the curve runs into its own mirror image. Draw a line along the edge.

![Figure 2. The mirror stands across the curve. When the corner is gone, its edge is at a right angle to the tangent, and the line meets the axis at 7.5. The two triangles are the same one, turned by a quarter of a turn.](figs/03-en.svg)

Why does this find the tangent? Lay a pencil against the mirror. If it is slanted, the pencil and its image make a V. Only if it stands at a right angle to the mirror does the image run straight on. With the curve it is the same at the point where it meets the mirror. So the tangent stands at a right angle to your line. You have found a tangent without any calculation.

Now extend the line up to the axis and measure. Then do the same at the other points.

| Mirror at the place $x$ | Height of the curve | The line meets the axis at | Difference |
|---:|---:|---:|---:|
| 2 | 0.4 | 5.4 | 5 |
| 4 | 1.6 | 6.6 | 5 |
| 5 | 2.5 | 7.5 | 5 |
| 6 | 3.6 | 8.6 | 5 |
| 8 | 6.4 | 11.4 | 5 |

It is always five centimetres higher than the point! With a mirror you will be a few millimetres off, but the derivative says it exactly. At $x$ the curve has the slope $\frac{2x}{10}=\frac x5$. So under the tangent there is a triangle that goes $5$ to the right and $x$ up. Turn it to the left by a quarter of a turn. What went $5$ to the right now goes $5$ up, and what went $x$ up now goes $x$ to the left. This turned triangle lies on your line, because the line is at a right angle to the tangent. So the line has the slope $-\frac5x$, and on the way from the point to the axis, which is $x$ to the left, it goes up by exactly $5$, for each $x$.

### 3. Sugar for the power rule

This one is from the kitchen. Build a cube of sugar lumps, $4$ long, $4$ wide and $4$ high, and count how many you need to make it $5$ by $5$ by $5$. Do not begin with the whole shell. Put a square of $4\cdot4$ on the top, one on the right and one in front. Then see what is still open.

![Figure 3. On the left the cube of 64 lumps, on the right what it gains: three squares, three rows and one corner.](figs/04-en.svg)

| Side $n$ | Three squares, $3n^2$ | Three rows, $3n$ | Corner | Total | Share of the squares |
|---:|---:|---:|---:|---:|---:|
| 1 | 3 | 3 | 1 | 7 | 43% |
| 4 | 48 | 12 | 1 | 61 | 79% |
| 10 | 300 | 30 | 1 | 331 | 91% |
| 100 | 30000 | 300 | 1 | 30301 | 99% |

The three squares are the derivative $3n^2$ of $n^3$. The rows and the corner are the error, and compared with the squares it gets smaller and smaller when the cube is large. For $n=10$ the $331$ lumps of the miller are just enough for the shell, but the cube inside needs $1000$ more. So this one is only for the pencil. Begin with $n=2$. That takes $8$ lumps and then $19$ more. With the whole box you can get as far as a cube of $6$, which has $216$.

With sugar one can only add whole layers of the thickness $1$. If the layer has the thickness $h$, the parts are $3n^2h$, $3nh^2$ and $h^3$. Divide by $h$ and let it go to $0$. Then the rows and the corner vanish also for a small cube.

## Puzzles

The first ones are easy. The last ones need a walk along the river.

1. At which places does $x^3-6x^2$ have a level tangent?
2. A curve is $x^2$ up to $x=1$, and from there on it is a straight line $mx+c$. How must one choose $m$ and $c$ so that there is a derivative at $1$?
3. A block of dough is $10$, $20$ and $30$ centimetres long, wide and high, and each side grows by one centimetre a second. How fast does its volume grow at this instant?
4. From the point $(0,-4)$ two lines touch the curve $x^2$. Where do they touch it?
5. Let $g$ be the inverse of $f(x)=x^3+2x$. Find $g'(3)$ and $g'(12)$.
6. True or false? (a) If $f$ and $g$ have no derivative at $0$, then $f+g$ has none either. (b) If $f$ has a derivative at $0$ and $g$ has none, then $f+g$ has none.
7. Oliver wants to save time. He takes only one quotient, $\frac{f(a+h)-f(a-h)}{2h}$, with one place before and one after. Is this a good idea for $x^2$? And for $|x|$ at $a=0$?
8. A function is *even* if $f(-x)=f(x)$ for all $x$, like $x^2$. Suppose that $f$ has a derivative everywhere. Show that $f'(-x)=-f'(x)$. What is $f'(0)$?
9. Find all higher derivatives of $\frac1{1-x}$. How large is the $n$-th one at $0$?

*Hints.* 4: Write down the tangent at $(a,a^2)$ and see where it meets the axis. 6: Try $|x|$. For (b), subtract. 8: Read $f(-x)$ as a function in a function. 9: The inner function $1-x$ has the derivative $-1$.

::: {.answers}
**Answers.**

1. The derivative is $3x^2-12x=3x(x-4)$. It is $0$ at $0$ and at $4$.
2. There must be no jump, so $m+c=1$. The slopes must be equal, so $m=2$ and $c=-1$. The line is the tangent of $x^2$ at $1$.
3. With three factors each one grows once, and the two others stay: $20\cdot30+10\cdot30+10\cdot20=1100$ cubic centimetres a second. After a whole second it is $1161$ more. The missing $61$ are rows and a corner.
4. The tangent at $(a,a^2)$ has the slope $2a$. Back at $0$ it has the height $a^2-2a\cdot a=-a^2$. This is $-4$ for $a=2$ and $a=-2$. So they touch at $(2,4)$ and $(-2,4)$.
5. $f(1)=3$ and $f'(1)=5$, so $g'(3)=\frac15$. And $f(2)=12$ and $f'(2)=14$, so $g'(12)=\frac1{14}$.
6. (a) False: $|x|$ and $-|x|$ have none, but their sum is $0$. (b) True. If $f+g$ had a derivative, then $g=(f+g)-f$ would have one too.
7. For $x^2$ it is even perfect: the quotient is $\frac{4ah}{2h}=2a$, for each $h$. For $|x|$ at $0$ it is $\frac{h-h}{2h}=0$, and this looks like a derivative although there is a corner. The two sides have been mixed. If there is a derivative, his quotient finds it. But it cannot tell whether there is one.
8. The left side $f(-x)$ has the derivative $f'(-x)\cdot(-1)$ by the chain rule. The right side has the derivative $f'(x)$. So $f'(-x)=-f'(x)$. For $x=0$ this says $f'(0)=-f'(0)$, so $f'(0)=0$. Without the derivative one can say nothing: $|x|$ is even too, and at $0$ it has a corner.
9. The first is $\frac1{(1-x)^2}$, for the minus sign of the power and that of the inner function cancel. Then come $\frac2{(1-x)^3}$, $\frac6{(1-x)^4}$, and in general $\frac{n!}{(1-x)^{n+1}}$. At $0$ this is $n!$.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| How fast, at one instant? | The limit of the difference quotients | Ask from both sides, and it must be a number |
| How far may I trust the tangent? | Close to the point, where the error is small compared with $h$ | Far away it can be quite wrong |
| Can it jump and still have a derivative? | No. Where there is a derivative there is no jump | Without a jump there may still be a corner |
| How does one calculate it? | Sum, product, quotient, power, chain | Each factor of the chain at its own place |
| And read backwards? | One divided by the slope | Go back to $a$ first, and $f'(a)$ must not be $0$ |
| How fast does the speed change? | The second derivative, and so on | At a joint, one check for each order |

::: {.verse}
**When the Mill Stood Still**

| Two slopes, one left, one right, we find,
| And closer come the two.
| If in the end they're of one mind,
| The number there is true.
|
| A corner has two minds. A leap
| Lets one slope run away.
| And where a curve goes up too steep,
| No number there can stay.
|
| Two strips of dough, and gears that turn,
| The book from nine to six,
| A cup of tea: from these we learn
| The rules, and not the tricks.
:::

## The next door

In the evening the clerk from the second post came to the mill for a sack of flour. He had his book under his arm. "Your sledge," he said to the miller, "went by the first post at three o'clock exactly. My colleague sent me the time by telegraph. It went by my post $200$ seconds later." Between the posts there is one kilometre.

![Figure 4. Two posts, two times, and a wood in between.](figs/05-en.svg)

Oliver divided at once. $1000$ metres in $200$ seconds are $5$ metres a second on average. "On average," said Alice, "and we know what that is worth." The mule may have run, or stopped to eat from a bush.

But the clerk shut his book and said a strange thing. "At one instant at least," he said, "it went at exactly $5$ metres a second." And he said that he could swear to it before a judge. Nobody saw the sledge between the two posts. Can one still know how fast it was?
