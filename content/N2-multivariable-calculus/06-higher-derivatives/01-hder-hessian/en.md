---
title: The Slope of the Slope
form: 2
quote: "I have never told a lie in my life. I have only been moved."
by: "A signpost, in its own defence"
---

Nobody had asked the signpost whether it cared for walking. It had stood in the snow for eleven winters, above the last of the huts, always at the same place. But Oliver liked to be useful, and now it lay across his shoulder, pointing at the clouds.

The post belonged to the snow warden, a tall old woman with a coil of rope on her arm. Her work was to tell people who pulled sledges what the ground would do to them. For this she had painted two lines on the board of the post: EAST 6, NORTH 5. She measured every way in ropes, and one rope was 100 metres. She held the rope level, as on a map, and not along the snow. So the board said that here, at the post, the ground climbs 6 metres for each rope straight to the east, and 5 metres for each rope straight to the north.

"I have wood for forty more," she told Alice. "I only want to know how far apart they must stand."

Oliver had answered before Alice could think. Why forty? One good post is enough, if somebody is kind enough to carry it. And he had pulled it out of the snow and walked off to the east.

## A true board in a false place

"Climbs 6 metres for each rope" does not say that somebody has walked a whole rope. It says what the ground is doing at the post: one metre farther on it is about 6 centimetres higher.

![Figure 1. What the board says at the post. The heights are drawn 8 times as large as the lengths, or the eye would hardly see the climb.](figs/01-en.svg)

One rope farther east, Oliver stuck the post into the snow again. Professor Abel came by with a sledge full of books, read EAST 6, and began to pull. After ten steps he sat down on the books and read the board a second time. At this place the ground climbed 24 metres for each rope.

The warden knew her slope well, and she had a rule for it. At the place that lies $x$ ropes to the east and $y$ ropes to the north of her hut, the ground is $f(x,y)=x^3y+y^2$ metres higher than the hut. The post had stood at $(1,2)$. In Chapter 4 a slope in one of the two directions was called a **partial derivative**: we walk in this direction, and the other coordinate keeps its value. For $x^3y+y^2$ the two rules are

$$f_x=3x^2y,\qquad f_y=x^3+2y.$$

The small letter says which way we look: $f_x$ is the slope towards the east, and $f_y$ is the slope towards the north. At $(1,2)$ they give $3\cdot1\cdot2=6$ and $1+4=5$, which is what the board says. Alice put other places into the same two rules and painted in her thoughts a board for each of them.

![Figure 2. The map with three true boards. North is at the top, and each board belongs to the place of its dot.](figs/02-en.svg)

The board still told the truth, but about the place that it had left.
## The ground between two posts

So a slope belongs to one place, just as a height does, and at the next place it is another number. Alice asked about the slope what the board says about the height: how fast does it change, here, when I walk east?

The rule $3x^2y$ can tell her. She went from the post a tenth of a rope to the east, then a hundredth, then a thousandth, and wrote down how much the number on a true board would grow. Then she divided by the length of the step, because the board, too, speaks of whole ropes.

| Step to the east | Slope east at the end | It has grown by | Growth for each rope |
|---:|---:|---:|---:|
| 0.1 | 7.26 | 1.26 | 12.6 |
| 0.01 | 6.1206 | 0.1206 | 12.06 |
| 0.001 | 6.012006 | 0.012006 | 12.006 |

For smaller and smaller steps the last column goes to 12. This number is the slope of the slope. Its school name is **second partial derivative**, because the derivative was taken twice, and it is written $f_{xx}$. The warden called it **the bend** towards the east. At the post it is 12.

One can find it without any rule, with nothing but a levelling stick. The warden measured the ten metres before the post and the ten metres behind it. In the first piece the ground climbed $0.542$ metres, in the second $0.662$ metres. On straight ground the two climbs would be equal. Here the second is larger by $0.12$ metres, and if we divide by the square of the step, we have the bend again:

$$\frac{0.662-0.542}{0.1^2}=\frac{0.12}{0.01}=12.$$

Why the square? A climb divided by the step is a slope. The difference of two slopes, divided by the step between them, is a bend. So we have divided by the step twice.

![Figure 3. Two pieces of ten metres, one before the post and one behind it. The dashed line is the first piece, drawn on without a change. At the end the ground is 12 centimetres above it. The heights are drawn about 7 times as large as the lengths.](figs/03-en.svg)

## Steep is one thing, bent is another

The sign of the bend says on which side the ground leaves the straight line. With a plus it bends up, like a bowl. With a minus it bends down, like the top of a hat. Where the ground follows a straight line, the bend is 0, however steep this line is.

![Figure 4. Three pieces of ground with the same slope in the middle. The dashed line shows this slope. Only the bends differ.](figs/04-en.svg)

And a level place can be strongly bent. On a round summit the slope is 0 in every direction, yet one step to any side the ground goes down. The warden had measured this too, on the summit above her hut. A tenth of a kilometre to the west and a tenth of a kilometre to the east the ground is about 3 metres lower than the top. So the first climb is 3 metres and the second is $-3$ metres, and the bend is

$$\frac{-3-3}{0.1^2}=-600.$$

This number is so large because the big map in the hut counts ways in kilometres. It means that one kilometre farther on, the slope would be smaller by 600 metres for each kilometre.

## Four questions

"But the other line is still good," said Oliver. He had come back, and he was rubbing his shoulder. "I walked east. So only EAST can be wrong. NORTH is none of my business."

It sounds fair, and it is wrong. One rope east of the post the slope north was 12 and no longer 5. So the slope north, too, changes when one walks east, and the slope east changes when one walks north. There are two numbers on the board and two ways to walk, and that makes four questions. Alice asked each of them with small steps. For the slope north on the way east, for example, the step $0.1$ gives $5.331$, a growth of $3.31$ for each rope, the step $0.01$ gives $3.0301$, and the numbers go to 3. Here are all the answers for the post. The warden called them **the four small numbers**:

| | I walk east | I walk north |
|---|---:|---:|
| The line EAST grows, for each rope, by | 12 | 3 |
| The line NORTH grows, for each rope, by | 3 | 2 |

The two numbers on the diagonal from top left to bottom right are bends, one towards the east and one towards the north. The other two are called **mixed partial derivatives**, because two directions take part. What do they measure on the ground?

Alice found the answer on a slope with the rule $xy$. Towards the east it is straight everywhere, and towards the north also, so both bends are 0. One could build it from straight planks. And yet it is not flat. The slope east is $y$: along the lower edge it is 0, one rope farther north it is 1, and then 2. Each plank is a little steeper than its neighbour, as the blades of a propeller turn from the middle outwards. The mixed number measures this **twist**.

![Figure 5. The ground with the height xy. On the left are its straight planks, on the right the map with the slope of each plank. The slope grows by 1 for each rope to the north.](figs/05-en.svg)

To write four numbers of this kind one needs a little order. The sign $f_{xy}$ means $(f_x)_y$: first the slope towards $x$, then its change towards $y$. The letters are read from left to right, in the order in which we do the work. In another way of writing, the curly $\partial$ stands for a step of a derivative, and there the same number is

$$f_{xy}=\frac{\partial^2f}{\partial y\,\partial x}.$$

Now the order is the other way round. It is like socks and shoes: what stands nearest to the foot was put on first, and $x$ stands nearest to $f$. At the post, $f_{xy}$ is the 3 in the upper row, and $f_{yx}$ is the 3 in the lower row.

## What the warden painted

A table of numbers with rows and columns is a **matrix**. The matrix of the four second partial derivatives is the **Hessian matrix** of $f$, and its sign is $H_f$:

$$H_f=\begin{pmatrix}f_{xx}&f_{xy}\\f_{yx}&f_{yy}\end{pmatrix},\qquad H_f(1,2)=\begin{pmatrix}12&3\\3&2\end{pmatrix}.$$

The two lines of the board, $(f_x,f_y)$, are together the arrow that Chapter 4 called the **gradient**. So the Hessian matrix does for the board what the board does for the height. It says how the gradient changes, for each way to walk. From the post, walk 10 metres east and 20 metres north, that is $0.1$ and $0.2$ ropes, and correct each line with its own row:

$$6+12\cdot0.1+3\cdot0.2=7.8,\qquad5+3\cdot0.1+2\cdot0.2=5.7.$$

The rules $3x^2y$ and $x^3+2y$ give $7.986$ and $5.731$ at that place. The corrected board is not exact, because the small numbers, too, change on the way. But the old board says 6, and it is wrong by almost 2, while the corrected one is wrong by less than $0.2$.

Now Alice could answer the warden. Suppose that no line of the board may be wrong by more than 1. To the east, the line EAST grows by 12 for each rope, so it has grown by 1 after a twelfth of a rope, and that is about 8 metres. To the north it takes a third of a rope, about 33 metres. So the post speaks for 8 metres on its east side, and the next post speaks for about 8 metres on its west side. The two may stand about 16 metres apart, and a pair from south to north about 66 metres. Other places have other small numbers, and where these are large the posts must stand closer together.

![Figure 6. Around the post, the grey field holds the places where both lines of the old board are right to within 1, calculated with the four small numbers. It leans to the northwest: a step west makes the line EAST smaller, a step north makes it larger, and the two changes cancel in part.](figs/06-en.svg)

The warden looked at the grey field, and at her wood, and then she took a thin brush. Below the two large numbers she painted the four small ones, 12 and 3, 3 and 2. With these a walker can correct the board himself, and a post can speak for a good deal more snow.

## The road so far

![Figure 7. From the height to the four small numbers. Each step asks how fast the thing before it changes.](figs/07-en.svg)

Oliver carried the signpost back and stamped the snow firm around it. Then he gave it a poem:

::: {.verse}
**The Truthful Post**

| It stood where it was told to stand,
|     And what it said was so.
| Then came a kind and helping hand
|     And took it through the snow.
|
| It said its five, it said its six,
|     It said them far and wide.
| The man who pulled was in a fix,
|     And yet no one had lied.
|
| So when a post is wrong, be kind,
|     And ask it, if you dare,
| Which piece of ground it had in mind.
|     It may be right, but there.
:::

Alice was still looking at the small numbers on the board. The line EAST, carried north, grows by 3. The line NORTH, carried east, grows by 3 as well. These are two different questions, and the rules $3x^2y$ and $x^3+2y$ do not look alike. Was it luck that the two answers are the same?

## The mathematical secret

> Let $f$ be a function of $x$ and $y$ that has the partial derivatives $f_x$ and $f_y$. If these have partial derivatives again, they are the **second partial derivatives** of $f$:
>
> $$f_{xx}=(f_x)_x,\quad f_{xy}=(f_x)_y,\quad f_{yx}=(f_y)_x,\quad f_{yy}=(f_y)_y.$$
>
> $f_{xy}$ and $f_{yx}$ are the **mixed partial derivatives**.
>
> The **Hessian matrix** of $f$ at the place $(a,b)$ is
>
> $$H_f(a,b)=\begin{pmatrix}f_{xx}(a,b)&f_{xy}(a,b)\\f_{yx}(a,b)&f_{yy}(a,b)\end{pmatrix}.$$
>
> Each row is the gradient of one partial derivative. So $H_f$ is the matrix of the derivative of the gradient. For $n$ variables it has $n$ rows and $n$ columns, and in row $i$ and column $j$ stands $\dfrac{\partial^2f}{\partial x_j\,\partial x_i}$.

How to read the signs: $f_x$ is the slope in the direction of $x$, and in $f_{xy}$ the first letter says which slope, and the second letter in which direction it changes. In $\dfrac{\partial^2f}{\partial x_j\,\partial x_i}$ the variables are called $x_1,x_2,\ldots,x_n$, the small 2 at the top counts two derivatives and is not a square, and the derivative that stands nearest to $f$ comes first. In Chapter 4 the matrix of the derivative of a map had the name Jacobian matrix. So the Hessian matrix of $f$ is the Jacobian matrix of its gradient. With three variables there are nine numbers. For example, $xyz+x^2$ has the slopes $yz+2x$, $xz$ and $xy$, and the first row of its matrix tells how $yz+2x$ changes towards $x$, $y$ and $z$: it is $2$, $z$, $y$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Slope at a place | A board that is true only at its post | Know how steep it is here |
| Second partial derivative | Two climbs of ten metres, and their difference | Know how fast the slope changes |
| Sign of the bend | Bowl or hat | Know on which side the ground leaves the straight line |
| Mixed partial derivative | Straight planks, each a little steeper | See a twist that the two bends overlook |
| Order of the letters | Socks and shoes | Know which derivative was first |
| Hessian matrix | Four small numbers below two large ones | Correct the board after a short step |

## Think about it

1. Take the same slope $x^3y+y^2$ at the place $(2,1)$. What does a true board say there, and what are its four small numbers?
2. Three heights in a row, each one rope from the next, are 10, 14 and 15 metres. Is the ground there like a bowl or like a hat? What is the difference of the two climbs?
3. Another slope has the rule $6x^2+3xy+y^2$. Find its four second derivatives. What is special about them for the warden and her wood?

::: {.answers}
**Answers.** 1. EAST $3\cdot4\cdot1=12$ and NORTH $8+2=10$. The rules of the small numbers are $6xy$, $3x^2$, $3x^2$ and $2$, so they are 12 and 12, 12 and 2. 2. The climbs are 4 and 1, so the ground still climbs, but less: the difference is $1-4=-3$, and it is like a hat. 3. The slopes are $12x+3y$ and $3x+2y$, so the four numbers are 12 and 3, 3 and 2, and they are the same at every place. One set of small numbers is enough for the whole slope, and a corrected board is exact, however far one walks. This is so for each rule in which the terms have at most two factors $x$ or $y$.
:::

## History notes

**The name that should have been another.** The matrix is called after Ludwig Otto Hesse of Königsberg, who taught physics and chemistry at a trade school. In the 1840s he used the determinant of these second derivatives when he studied curves. The name was coined by James Joseph Sylvester, who at once had doubts about it, for he wrote: "The Hessian, or as it ought to be termed, the first Boolian Determinant." The name that "ought" to be used is forgotten, and the other one stands in the books, for the table of all second slopes of a function.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (H)", MacTutor; J. J. O'Connor and E. F. Robertson, "Ludwig Otto Hesse", MacTutor.*

**The bend on a real mountain.** The avalanche service of Canada teaches skiers to look at the shape of a slope and not only at its steepness. Where a slope becomes steeper as one goes down, there is a place where the angle changes most, and the service calls it a convex roll. It writes that avalanches often break exactly there or just below. Slopes that slowly become flatter towards the valley are generally safer, but a slope that is steep enough can let go whatever its shape is. So two places that are equally steep can differ in their danger, because the slope of the slope differs.

*Source: Avalanche Canada, AvySavvy, "Slope Size and Shape".*
