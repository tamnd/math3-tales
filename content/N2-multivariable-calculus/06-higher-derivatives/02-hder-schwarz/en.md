---
title: Four Corners of a Field
form: 2
quote: "I have four legs and only three friends."
by: "A picnic table, asked about life in the mountains"
---

There are two ways to put a table into deep snow, and both of them spill the soup. The warden had tried the first one, and Oliver was trying the second. He turned the table round by a quarter, pressed on it with both hands, and let go. Three legs stood firm. The fourth was in the air.

"It is the table," said Oliver, and he looked about for a saw.

Alice looked at the ground. They had come here, some way from the signpost, to have soup, bread and cheese and to talk about two numbers. On the post stood the two slopes and the four small numbers, and two of the small ones were equal: for each rope to the north the slope east grew by 3, and for each rope to the east the slope north grew by 3 as well. Alice did not believe in luck that fits so well. It was the table that gave her the answer.

## Lunch on three legs

The legs stood at the corners of a square. We call the piece of ground between them a **field**. Alice took the lowest corner, in the southwest, as height 0, and measured the other three with the levelling stick, in centimetres. The ground at the southeast corner was 8 higher, at the northwest corner 6, and at the northeast corner 18.

![Figure 1. The table from the side and its four feet on the map. Three feet touch the snow, and the one in the northwest hangs 4 centimetres above it.](figs/01-en.svg)

Would a good carpenter have helped? On a flat piece of ground, even on a steep one, the climb of 8 along the south edge comes back along the north edge, so the last corner would lie at $6+8=14$. Then each table stands still. Here the corner lies at 18, and these 4 centimetres are too many. They belong to the ground. A table with a shorter leg would stand here and rock at the next place.

## The count by rows and the count by columns

Oliver wanted to see the 4 centimetres with his own eyes. He walked along the rows. On the south edge, from west to east, the ground climbs 8. On the north edge it climbs from 6 to 18, and that is 12. So the climb to the east becomes larger by $12-8=4$ when one goes to the north.

Alice walked along the columns. On the west edge, from south to north, the ground climbs 6. On the east edge it climbs from 8 to 18, and that is 10. So the climb to the north becomes larger by $10-6=4$ when one goes to the east.

![Figure 2. Two ways to count the same thing. By rows, two climbs to the east are compared. By columns, two climbs to the north are compared.](figs/02-en.svg)

Whoever writes out the two counts sees that they had no choice:

$$(18-6)-(8-0)=18-6-8+0=(18-8)-(6-0).$$

Both times the northeast and the southwest corners have a plus, and the other two have a minus. This sum over the four corners is the **wobble** of the field. Its sign says which diagonal is the higher one in the middle, and the wobble is 0 when a table stands still.

"So the order never matters," said Oliver. "Adding is adding, whichever way one walks. Now we can eat."

It was almost all. But his 4 was a difference of two climbs along whole edges. The 3 on the signpost is a small number at one single place, and the ground there is not the ground under the table.

## A smaller and smaller field

To get from a field to a place, we let the field shrink. In Chapter 4 a slope came out when a climb was divided by the length of the step. Here there are two steps, $h$ ropes to the east and $k$ ropes to the north. So we divide the wobble by both, that is, by the area $hk$ of the field.

Alice tried it with the slope of the warden, where the ground is $f(x,y)=x^3y+y^2$ metres higher than the hut. The southwest corner of her field was the post at $(1,2)$, and the field was first 10 metres long and wide, which is $0.1$ ropes. By the rule the four heights are 6 and $6.662$ in the south, and $6.51$ and $7.2051$ in the north. So the wobble is

$$7.2051-6.662-6.51+6=0.0331.$$

| Side of the field | Wobble | Wobble divided by the area |
|---:|---:|---:|
| 0.1 | 0.0331 | 3.31 |
| 0.01 | 0.00030301 | 3.0301 |
| 0.001 | 0.000003003001 | 3.003001 |

The last column goes to 3. Read by rows, this 3 says how much the slope east grows towards the north, and its sign is $f_{xy}$. Read by columns, it says how much the slope north grows towards the east, and that is $f_{yx}$. These are the two **mixed partial derivatives**. They are equal because both are made from one and the same wobble.

![Figure 3. Left, the field of 10 metres at the post with its four heights, and smaller and smaller fields with the same corner. Right, the numbers of the table.](figs/03-en.svg)

That they are equal is called **Schwarz's theorem**. But a theorem needs a reason that holds for every ground, and not only for this one.

## Somewhere in the field

Somebody who walks 4 kilometres in one hour walks at some moment at exactly 4 kilometres in the hour. He cannot be slower all the time, nor faster all the time. This is the mean value theorem of Chapter 4: if a way has a slope at each place, then its average slope is the true slope at some place on the way. The condition is needed. Over the ridge of a roof one goes up and down again, the average is 0, and no place is level, because at the ridge there is no slope.

Oliver reads by rows. The southwest corner is $(a,b)$. He walks from west to east, and at each $x$ he notes how much higher the north edge is than the south edge, straight across from him:

$$D(x)=f(x,b+k)-f(x,b).$$

At the start this is the climb of the west edge, at the end it is the climb of the east edge. So on the whole way $D$ grows by the wobble. By the mean value theorem there is a place $x=c$ where it grows with the average speed:

$$\text{wobble}=h\,D'(c),\quad D'(c)=f_x(c,b+k)-f_x(c,b).$$

Here Oliver turns and walks along the line $x=c$ from the south edge to the north edge. Now he watches only the slope east, $f_x(c,y)$. On this second way it grows by exactly $D'(c)$, and the way has the length $k$. So there is a place $y=d$ with $D'(c)=k\,f_{xy}(c,d)$. Both steps together give

$$\text{wobble}=h\,k\,f_{xy}(c,d).$$

![Figure 4. Oliver's two ways on the map of the field. The first one finds the line x = c, the second one finds the place P = (c, d) on it.](figs/04-en.svg)

Alice does the same by columns and finds her own place, with $f_{yx}$ instead of $f_{xy}$. On the field of 10 metres, for example, both mixed derivatives are $3x^2$, and this has the value $3.31$ on the line $x\approx1.05$, near the middle of the field.

The two places lie inside the field, and the field shrinks to its corner. If the mixed derivatives do not jump at the corner, Oliver's number goes to $f_{xy}$ at the corner, and Alice's number goes to $f_{yx}$ at the corner. But it was the same number all the time. So the two values are equal.

## The table that could not decide

The small word "if" in this reason is needed. Around a place that we call the middle, it has the height

$$g(x,y)=xy\,\frac{x^2-y^2}{x^2+y^2},$$

and the height 0 in the middle itself. Along both axes it is level.

Alice puts one corner of a field into the middle. Three corners then lie on the axes, where the height is 0, so the wobble is the height of the fourth corner. Divided by the area $hk$ it is

$$\frac{h^2-k^2}{h^2+k^2}.$$

| Width to the east : depth to the north | Wobble divided by the area |
|---|---:|
| 1 : 1 | 0 |
| 2 : 1 | $3/5=0.6$ |
| 10 : 1 | $99/101\approx0.98$ |
| 1 : 2 | $-3/5=-0.6$ |
| 1 : 10 | $-99/101\approx-0.98$ |

Only the shape of the field counts here. A field of the shape 2 : 1 gives $0.6$ when it is as large as a village, and it gives $0.6$ when a flea fills it. However far the fields shrink, they do not agree on one number.

![Figure 5. Fields with one corner in the middle. Orange ground is higher than the middle, blue ground is lower. A wide field and a deep field disagree, and no shrinking helps.](figs/05-en.svg)

And the order matters now. On the north axis, at $(0,y)$, the slope east is $-y$: close to this axis $x^2$ is very small beside $y^2$, so the fraction is about $-1$ and the height is about $-xy$. Towards the north this slope changes by $-1$ for each unit, and so $f_{xy}$ for this ground is $-1$ in the middle. On the east axis, at $(x,0)$, the fraction is about $+1$ and the slope north is $x$, so the other order gives $+1$.

Where is the jump? Away from the middle the theorem holds, and the two orders agree. So at each other place of the east axis both mixed derivatives are $1$, and at each other place of the north axis both are $-1$. The two axes meet in the middle, and there the mixed derivatives jump.

If they jump, the theorem says nothing, and the two numbers may still be equal by chance. But for everything that is built from sums, products and whole powers of $x$ and $y$ they never jump.

## Less work, and a test for liars

First, one may now choose the easier order. Take $xy+\sqrt{1+y^4}$. Who begins with $y$ has a root to fight with. Who begins with $x$ gets $y$, because the root does not change when one walks east, and then 1.

The signpost gains space as well. The matrix of the second derivatives, the Hessian matrix, is now the same when its rows and columns change places. Such a matrix is called **symmetric**. Three numbers are enough instead of four. With a third direction, upwards, six are enough instead of nine, since two directions can change places while the third stands still.

And there is a test for false slopes. Professor Abel had come to lunch with a notebook from a shop of old books. It held the slopes of an unknown mountain. At each place $(x,y)$ the slope east was $y$, and the slope north was $2x$. It looked tidy. But the slope east grows by 1 for each rope to the north, and the slope north grows by 2 for each rope to the east, and neither of these jumps. So there is no such mountain.

![Figure 5. Once round a square of one rope in the false notebook. The climbs on the four sides are 0, 2, −1 and 0.](figs/06-en.svg)

Whoever does not trust the theorem may go for a walk in this notebook. From the corner $(0,0)$ one rope to the east the slope is 0. Then to the north, where $x=1$, one climbs 2 metres. Back to the west, where $y=1$, one goes down 1 metre, and then south, where $x=0$, one stays level. The walk ends where it began, and the walker is 1 metre above himself.

## The road so far

![Figure 7. From a table that wobbles to an order that does not matter. The condition stands at the last arrow.](figs/07-en.svg)

The warden had pushed her glove under the fourth leg, folded until it was 4 centimetres thick, and now the table stood. Most of the soup had found the low side by then. Alice wrote on the bread paper:

::: {.verse}
**The Picnic Table**

| The table stood on three good feet,
| The fourth one dangled. "Take a seat,"
| Said Oliver, "and mind the stew."
| We sat. The table held the view
| That left was best, and then that right.
| The soup went gently out of sight,
| The bread went after it. The cheese
| Came slowly down on someone's knees.
| And when we measured up the ground,
| By rows, by columns, all around,
| Both ways the count was just the same:
| Four centimetres were to blame.
:::

"One must be careful, then, with ground on which something jumps," said Alice. But she had looked at the strange ground for a long time, and she had not seen anything jump. The height did not, and the slopes did not. What can jump on a ground that looks as smooth as cream? And how many kinds of smooth are there?

## The mathematical secret

> Let $(a,b)$ be a point, and let $f$ have the partial derivatives $f_x$, $f_y$, $f_{xy}$ and $f_{yx}$ on a whole disc around it.
>
> The sum over the four corners of a field with the sides $h$ and $k$ is
>
> $$\begin{gathered}S(h,k)=f(a+h,b+k)-f(a+h,b)\\{}-f(a,b+k)+f(a,b).\end{gathered}$$
>
> **Schwarz's theorem.** If $f_{xy}$ and $f_{yx}$ are continuous at $(a,b)$, then
>
> $$f_{xy}(a,b)=f_{yx}(a,b).$$
>
> For more variables the same holds for each pair of them, while the others stand still. So if all second partial derivatives are continuous, the Hessian matrix is symmetric.
>
> **The reason.** For each small field there are two places in it, $P$ and $Q$, with
>
> $$S(h,k)=hk\,f_{xy}(P)=hk\,f_{yx}(Q).$$

How to read the signs: $S(h,k)$ is the wobble. "Continuous at $(a,b)$" means without a jump there: near $(a,b)$ the values come as close to the value at $(a,b)$ as one likes. The numbers $h$ and $k$ are not 0. They may be negative, and then the field lies to the west or to the south of $(a,b)$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Wobble | Plus, minus, minus, plus at the feet of a table | See a twist with four heights |
| Two counts | Along the rows or along the columns | Understand why the order does not matter |
| Mean value theorem, used twice | First the line $x=c$, then the place $(c,d)$ on it | Turn a field into one place |
| Schwarz's theorem | The field shrinks, and the number belongs to both | Choose the easier order |
| When it fails | The wide field and the deep field disagree | Ask first whether something jumps |
| Symmetric matrix | Three small numbers on the board instead of four | Less work, and a test for a false notebook |

## Think about it

1. At the corners of a field the heights are 2 in the southwest, 4 in the southeast, 7 in the northwest and 9 in the northeast. Does a table stand still there? What changes if the last height is 8?
2. In another notebook the slope east is $2xy$ and the slope north is $x^2$. Can there be such a mountain?
3. On the strange ground Alice uses only square fields, with one corner in the middle, and lets them shrink. Which number does she find, and why does it help neither Oliver nor her?

::: {.answers}
**Answers.** 1. The wobble is $9-4-7+2=0$, so the table stands still, although the ground is steep. With 8 the wobble is $-1$: the other diagonal is now the higher one, and the gap is 1 centimetre. 2. Yes. Towards the north the slope east grows by $2x$, and towards the east the slope north grows by $2x$ too. The test can only forbid a mountain, so one still has to show one: $x^2y$ has these two slopes. 3. She always finds 0. But one order gives $-1$ and the other gives $1$, so 0 is neither of them. One shape of field is not enough to find a limit.
:::

## History notes

**A hundred and thirty-three years.** Alexis Clairaut of Paris was the first who tried to prove that the order of the two derivatives does not matter. That was in 1740. Other mathematicians worked on the question after him, but the first acceptable proof is the one that H. A. Schwarz gave in 1873. In 1908 and 1909 W. H. Young showed that a weaker condition is enough.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (C)", MacTutor, with a reference to T. J. Higgins, 1940.*
