---
title: Edmund Checks Two Slopes
form: 2
quote: "Two signatures are enough for a house, a ship and a marriage. Why should a hill want more?"
by: "Edmund, on filling in his forms"
---

Forty-one posts stood on the mountain, and each of them was waiting for a certificate.

Edmund had put them up himself. One stands at each crossing of the kilometre lines on the map, which makes $5\cdot5=25$, and one in the middle of each square between them, which makes $4\cdot4=16$ more. The first post is at the hut. At every post a guest should be able to ask for a board that fits. So at every post somebody had to test one, and the test of the last two tales is a long one: the gap, divided by the distance, has to go to $0$ on all ways at once.

It was noon. At four, Edmund has his tea.

He looked for a shorter form, and he made one. It had two lines. *Slope to the east: ...... Slope to the north: ...... Signed, Edmund.* These two numbers can be calculated at a table. The test of the gap has vanished from the form.

"The model in the shop window had two slopes as well," said Alice, and looked at the spot where the tea had been. May one ever leave out the test?

![Figure 1. The map with the 41 posts. The one at the hut is red. The lines join places of equal height, in metres.](figs/01-en.svg)

## First east, then north

They took the post at the hut, where both slopes are $300$ metres for a kilometre. The board there has the height $1200+300h+300k$ after a step of $h$ kilometres to the east and $k$ to the north. Oliver was to walk from the post to the place $(0.1,\ 0.1)$. He could have gone straight across, but there $x$ and $y$ change at the same time. So he went around the corner: first $0.1$ to the east, and then $0.1$ to the north. On each leg only one variable moves, and for this there is N1, the volume on functions of one variable.

On the first leg he climbed from $1200$ to $1229.9$ metres, as in the table of 4.1. On the second leg $x$ stands still, and the bracket with $y$ gives another $29.9$. So he arrived at $1259.8$ metres. The board says $1200+30+30=1260$. The gap is $0.2$ metres, and divided by the distance, about $0.1414$, it is about $1.41$.

![Figure 2. The walk around the corner, seen on the map. On the first leg only x moves, on the second only y. Q and R are places on the two legs at which the slope of the ground is the slope of the whole leg.](figs/02-en.svg)

That was one walk. Edmund wanted to know how wrong the board can be after any walk of this kind, and for this he did not have to walk.

Chapter 8 of N1 has a theorem for such a leg, the **mean value theorem**. If one divides the whole rise of a leg by its length, one gets the slope that the ground really has at some place of this leg. On the first leg that is $29.9:0.1=299$. The slope of the ground begins with $300$ at the post and is $297$ at the corner, and somewhere between them, at the place Q, it is $299$. The theorem does not say where, and nobody needs to know. It is enough that Q lies on the leg.

Now look at the whole neighbourhood of the post, at all places within $0.1$ kilometres of it. Both slopes are $300\,(1-x^2)$ and $300\,(1-y^2)$. There $x^2$ and $y^2$ are at most $0.01$, so the slopes lie between $297$ and $300$. They differ from those of the board by $3$ at most. That holds at Q too, and so it holds for the whole first leg: the ground and the board rise by amounts that differ by at most $3$ metres for each kilometre. After $h$ kilometres they are at most $3h$ metres apart. For a leg to the west one takes the length without the minus sign. In the same way the second leg gives at most $3k$. Neither leg is longer than the distance $d$ from the post to the end. So together it is at most $6d$, and the quotient is at most $6$.

A bound of $6$ is not impressive. But one can choose a smaller neighbourhood:

| Within this distance of the post (km) | Both slopes lie between | They differ from 300 by at most | Gap divided by distance is at most |
|---:|---|---:|---:|
| 0.1 | 297 and 300 | 3 | 6 |
| 0.01 | 299.97 and 300 | 0.03 | 0.06 |
| 0.001 | 299.9997 and 300 | 0.0003 | 0.0006 |

The last column goes to $0$. And it speaks about every place in the neighbourhood, whether one came there straight, around the corner, or like an ant. The walk around the corner was only a way of calculating. So a board fits at the hut, and nobody had to ask the directions one by one.

## What the walk needed

The calculation looked at the slopes **around** the post. It used that they settle: the nearer one comes to the post, the nearer they come to the two slopes at the post. In one word, they are continuous. A slope that jumps at the post does not settle. Nor does one that swings to and fro without rest.

**A function is called continuously differentiable on an open piece of the map if both partial derivatives exist at each of its places and are continuous there.** "Open" means that from each place of the piece one can walk a little in every direction without leaving it. One writes $C^1$ for the whole property, and says "C one". Then, at each place of this piece, a board fits.

![Figure 3. The slope to the east near a post. Left: beside the hut it is almost 300 everywhere, and nothing happens at the post. Right: on the line north of the middle of the first plaster model it is 1/y, and at the middle it is 0.](figs/03-en.svg)

The first plaster model of 4.2, with the height $\frac{xy}{x^2+y^2}$, had the slopes $0$ and $0$ at its middle. Edmund now looked beside the middle as well. At the place $(0,y)$ a small step $h$ to the east leads to the height $\frac{hy}{h^2+y^2}$. Divided by $h$ that is $\frac{y}{h^2+y^2}$, and when $h$ gets small it goes to $\frac1y$.

| Place, in units of 10 cm | Slope to the east |
|---|---:|
| (0, 0.1) | 10 |
| (0, 0.01) | 100 |
| (0, 0.001) | 1000 |
| (0, 0) | 0 |

The slopes grow without end, and then, at the middle, stands $0$. That is a jump if ever there was one. A clerk who writes down only the last line sees a level place.

::: {.verse}
**Instructions for the Clerk**

| Two slopes are easy to write down,
|     But do not sign it yet.
| The slopes beside the post count too,
|     And these the clerks forget.
|
| Walk here and there about the post
|     And read the slopes once more.
| If they have settled, sign the form
|     And nail it to the door.
:::

## Forty-one at one stroke

One need not really walk about, if one has a rule. On the mountain the slopes are $300\,(1-x^2)$ and $300\,(1-y^2)$, and such expressions are continuous everywhere. Sixteen posts stand on the edge of the map, but there the ground goes on by the same rule, so one can walk a little in every direction from them too. So Edmund could sign for all $41$ posts at once, and for every place between them. He signed everything twice, so it took him until half past three all the same.

This is the use of the theorem. Whatever is made of sums and products of the variables has partial derivatives that are again made of sums and products, and these are continuous everywhere. With quotients it is the same wherever the denominator is not $0$, and the sine, the cosine and the exponential function make no trouble either. At the plaster model the denominator is $0$ exactly at the middle.

The cloth of 4.4 also gets its certificate. Its four slopes are $\cos\theta$, $\sin\theta$, $-r\sin\theta$ and $r\cos\theta$. All four are continuous, so the matrix was the derivative at each place of the strip. That is the reason that was still missing there. With more than two variables one walks around more corners, one leg for each variable.

## The pond that was refused

Beside the last post but one there is a pond, and the rule of the mountain says nothing about its ice. It was frozen, and a wind had drawn rings of ripples into the ice, close together in the middle and farther apart outside. Some guests were sitting close together on a small board that was frozen into the middle of it, quite level, and they were comfortable.

Edmund calculated the slopes near the middle, and took the pen from the paper. Here he could not sign. He asked the guests to stand up.

The ice had the height, in metres, at the distance $r$ from the middle:

$$z=r^2\sin\frac1r\ \text{ for }r\ne0,\qquad z=0\ \text{ for }r=0$$

The sine lies between $-1$ and $1$, so the ice is never more than $r^2$ above or below the level board. That is at most one centimetre at the distance of ten centimetres, and at most a tenth of a millimetre at one centimetre. The gap is at most $r^2$, and divided by the distance $r$ it is at most $r$. This goes to $0$ on all ways at once. So the board fits! Its tilts are $0$ and $0$.

And the slopes around it? To the east of the middle, at $(x,0)$ with positive $x$, one has the product $x^2\cdot\sin\frac1x$. Its slope is $2x\cdot\sin\frac1x$ plus $x^2$ times the slope of $\sin\frac1x$. The last one is $\cos\frac1x\cdot\left(-\frac1{x^2}\right)$, and the $x^2$ cancels:

$$2x\sin\frac1x-\cos\frac1x$$

The first part gets small. The second swings to and fro between $-1$ and $1$, again and again, however near one comes. At $x=\frac1{2\pi}$, which is about $0.159$, the slope is $-1$, at $\frac1{3\pi}$, about $0.106$, it is $1$, at $\frac1{4\pi}$, about $0.080$, it is $-1$ once more. The ripples get lower, but they do not get less steep. These slopes do not settle.

![Figure 4. The cut through the middle of the pond, with lengths in metres. Above: the ice runs between the two dashed curves with the heights r² and −r², and the level board is frozen into it. The heights are drawn twice too large. Below: the slope of the ice to the east. It swings to and fro between about −1 and 1 up to the middle.](figs/04-en.svg)

So the form is a promise in one direction only. If the slopes are continuous, a board fits. If they jump or swing without rest, the form says nothing, and one must do the long test of 4.3.

| At one place | What follows from it | An example that it does not follow back |
|---|---|---|
| The partial derivatives are continuous around the place | a board fits | the pond: a board without the certificate |
| A board fits | the ground has no jump | the tip of a tent: no jump and no board |
| A board fits | a slope along each straight line, and the slopes add | the second model: all these slopes and no board |
| A slope along each straight line | both partial derivatives | the first model: only these two |

![Figure 5. Four properties, from the strongest to the weakest. The arrows to the right always hold. Under each arrow stands the example that forbids the way back.](figs/05-en.svg)

## The road so far

![Figure 6. Why two slopes are enough, if one also looks beside the post. If the slopes do not settle there, one does the long test.](figs/06-en.svg)

Edmund gave the guests their pond back, with an apology and without a certificate. At four he had his tea.

The forms hung on all posts now, in frames. But nobody read them. People on a mountain do not want two numbers, they want to know which way is up. If two slopes are enough, can one signpost say it?

## The mathematical secret

> Let $f$ be defined on an open piece $U$ of the map. $f$ is **continuously differentiable** on $U$, in short $f\in C^1(U)$, if $\frac{\partial f}{\partial x}$ and $\frac{\partial f}{\partial y}$ exist at each place of $U$ and are continuous on $U$.
>
> **If $f\in C^1(U)$, then $f$ is differentiable at each place of $U$.**
>
> The reason at $\mathbf a=(a,b)$: for a short step $(h,k)$ there are a place $\mathbf q$ on the leg to the east and a place $\mathbf r$ on the leg to the north with
>
> $$f(a+h,b+k)-f(a,b)=\frac{\partial f}{\partial x}(\mathbf q)\,h+\frac{\partial f}{\partial y}(\mathbf r)\,k$$
>
> When the step gets short, $\mathbf q$ and $\mathbf r$ go to $\mathbf a$, and the two slopes go to those at $\mathbf a$.
>
> **The condition is enough, and it is not needed:** $r^2\sin\frac1r$ with $r=\sqrt{x^2+y^2}$, and $0$ at $(0,0)$, is differentiable at $(0,0)$, but its partial derivatives are not continuous there.

How to read the signs: "open" means that around each place of $U$ a small disc still belongs to $U$, so that one can walk a little in each direction. $f\in C^1(U)$ is read "f is in C one of U". With more variables, or with several numbers that come out, all partial derivatives must be continuous, and then the Jacobian matrix is the total derivative.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Continuously differentiable | The slopes settle near the post | Sign without testing the gap |
| First east, then north | One variable moves on each leg | Use what N1 knows |
| Slopes beside the post | 10, 100, 1000, and then 0 | See why two numbers at the post are too few |
| Enough, but not needed | The guests on the pond | Do not say no when the form is silent |

## Think about it

1. Why does a board fit at every place for $f(x,y)=\sin(x^2y)+e^{x-y}$? What are its two tilts at $(0,0)$?
2. Somebody says: "At the tip of the tent in 4.3 both slopes beside the tip are numbers between $-1$ and $1$, so they are small, and a board fits." What is wrong?
3. Near a post the slopes to the east lie between $4.9$ and $5.1$, and those to the north between $1.9$ and $2.1$. At the post they are $5$ and $2$. One goes $0.3$ to the east and $0.4$ to the north and stays in this neighbourhood. By how much can the ground differ from the board?

::: {.answers}
**Answers.** 1. It is made of products, a sine and an exponential function, so its partial derivatives $2xy\cos(x^2y)+e^{x-y}$ and $x^2\cos(x^2y)-e^{x-y}$ are continuous everywhere. At $(0,0)$ they are $1$ and $-1$. 2. Small is not the question. To the east of the tip the slope to the east is $-1$, and to the west of it $1$, so it jumps at the tip. At the tip itself it does not exist. 3. By at most $0.1\cdot0.3+0.1\cdot0.4=0.07$.
:::

## History notes

**One name on the cover.** William Henry Young and Grace Chisholm Young were both mathematicians, and they were married. In 1910 a book on the basic theorems of the differential calculus appeared, and on its cover stood the name of William. According to his biographers, the calculus of several variables was perhaps his most important field. In a letter to Grace he had written that their papers ought to be published under both names, but that then neither of them would get the benefit. "Mine the laurels now and the knowledge. Yours the knowledge only." Together they wrote about 220 articles and several books.

*Source: J. J. O'Connor and E. F. Robertson, "William Henry Young" and "Grace Chisholm Young", MacTutor, University of St Andrews.*
