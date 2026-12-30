---
title: The Narrowest Place in the Aisle
form: 2
quote: "This ladder is too wide. Please bring a thinner one. No, thinner than that."
by: "Notice in the aisle without a ceiling"
---

A wall is a string wide and a string high. That is not a riddle, it is how Bernard writes it on the form: $[0,1]\times[0,1]$. Each point of the wall has two numbers, the first says how far it is along the floor and the second how high it is. A world that is put together from two others in this way is called their **product**, and the two are its **factors**.

The rugs of a wall are the open sets of the plane that lie on it. A rug may have any shape, with holes or fringes, as long as each of its points has a small rectangle of the same rug all round it. Bernard was to find out whether a few of these rugs are enough, whatever rugs the customer brings.

He began quite well. Above each point of the floor stands a **column** of the wall, thin as a hair and one string high. A column is only a string that stands up, so it is compact: a few of the rugs cover it. Then he did the next column, and the next. By lunch he had seen that he was in trouble. A few rugs for each column is very good, but there are infinitely many columns.

![Figure 1. The wall with one column. Three rugs cover the column. The next column may need others.](figs/01-en.svg)

If rugs that cover a column also covered a little to the left and to the right of it, one could go on in strips, and each strip would settle infinitely many columns at one stroke. So the question is this. **Is there room beside a column, the same room at each height?** It was Oliver who found out what is wrong with this question, and he found it out by getting stuck.

## The aisle without a ceiling

The library has an aisle where the encyclopedias stand. A white line runs up the middle, and the aisle has no ceiling, so that there is always room for one more volume. The shelves come nearer to each other the higher one goes. At the height of $y$ metres there is room of $\frac1y$ metres on each side of the white line.

Oliver went up on a ladder that is 10 cm wide and stands exactly on the line, so it needs 5 cm on each side.

| Height | Room on each side | Room for the ladder? |
|---:|---:|---|
| 1 m | 100 cm | yes |
| 2 m | 50 cm | yes |
| 10 m | 10 cm | yes |
| 20 m | 5 cm | it touches on both sides |
| 100 m | 1 cm | no |

At 20 metres he stopped, because he had to. He was between HARP and HEDGEHOG, with one elbow in each. Professor Abel came with a lantern and called up to ask whether there was any room up there. "There is room everywhere!" Oliver called down. "At each height! Only my ladder does not know it."

![Figure 2. The aisle becomes narrower and has no ceiling. The ladder of 10 cm stops at 20 m.](figs/02-en.svg)

He was perfectly right. At each height there is some room beside the white line. A ladder of 1 cm would have come up to 200 metres, a ladder of 1 mm up to 2000 metres, and then these too are stuck. No ladder fits all the way, for the aisle has no narrowest place.

They fetched him down with a rope. In the next room there was an aisle built after the same plan, but it had a ceiling at 8 metres. There the narrowest place is at the top, with 12.5 cm on each side. The same ladder stood upright from the floor to the ceiling, and Oliver climbed all of it with one hand in his pocket.

::: {.verse}
**Between Harp and Hedgehog**

| There is room at the bottom to dance and to lie,
| Higher up there is room for a flea,
| There is room at each height, be it ever so high,
| But not for a ladder and me.
|
| Oh, build me a ceiling, I do not care where,
| At eight or at eight hundred feet.
| Then some ladder will fit, be it thin as a hair,
| And the climb to the top is complete.
:::

## The narrowest of a few windows

What the ceiling does, a compact column does in general. Let the few rugs that cover the column over the floor point $x$ be sewn together. They make one open set $W$ of the wall, and the whole column lies inside it. Each point of the column then has a small rectangle in $W$ round it, a window with a certain height and a certain width. There are infinitely many windows, and perhaps none of them is the narrowest. But the heights of the windows cover the column, and the column is compact. So a few windows are enough from the floor to the top, and **among a few windows one is the narrowest.**

For example, let the column stand at $x=0.5$ and let three windows be enough.

| The window covers the heights | Room on each side of the column |
|---|---:|
| from the floor to $0.4$ | $0.2$ |
| from $0.3$ to $0.75$ | $0.08$ |
| from $0.6$ to the top | $0.15$ |

The narrowest has $0.08$. So the whole strip from $0.42$ to $0.58$, from the floor to the top, lies inside $W$. In books this is called the **tube lemma**: an open set that contains a whole compact column also contains a strip round the column.

![Figure 3. Three windows from the floor to the top. The narrowest of them decides how wide the strip is.](figs/03-en.svg)

It is the smallest lamp of the reading room once more. A few things have a smallest one, and to have only a few is what compact worlds are for.

## Fourteen rugs

Now Bernard could start again. Over each floor point stands a column, and a few rugs cover the column. Sewn together these few rugs contain a strip round it. Thus the same few rugs do the work for a whole strip.

Each strip has a foot on the floor, and the foot is an open piece of the floor. All feet together cover the floor. But the floor is a string with both its ends, so a few feet are enough. That evening four strips were left on Bernard's list.

| Strip, on the floor | Rugs that cover it |
|---|---:|
| from the left end to $0.3$ | 3 |
| from $0.2$ to $0.55$ | 5 |
| from $0.5$ to $0.8$ | 2 |
| from $0.7$ to the right end | 4 |

Four strips with at most five rugs each. He kept $3+5+2+4=14$ rugs, or even fewer if a rug was counted twice, and the wall went into the suitcase. Nothing in this depends on the wall. **If two worlds are compact, their product is compact.** A room is a wall times a string, so it goes in too, and a product of five or fifty compact worlds goes in, one factor after the other.

![Figure 4. Four strips cover the wall, and each of them needs only a few rugs.](figs/04-en.svg)

::: {.verse}
**How to Pack a Wall**

| First take a column, thin and tall,
|     And cover it with few.
| The few will cover more than all
|     That you had asked them to.
|
| They cover left, they cover right,
|     A strip from floor to top.
| Now lay the strips till late at night.
|     A few, and you may stop.
:::

## What fits into a box

With the wall in the suitcase, a great many other things follow at no cost. A part of the plane is called **bounded** if it lies in some square, perhaps a very large one. A large square with its edge is a product of two strings with their ends, so it is compact. We know from the reading room that a closed part of a compact world is compact. So each part of the plane that is closed and bounded is compact.

It is also true the other way round. A compact part of the plane is closed, by the argument with the smallest lamp. And it is bounded: cover it with the squares of all sizes about the middle, and a few of them must be enough, so the largest of these few holds everything. This is the theorem of Heine and Borel for the plane, and it holds in the same way for the line, for our space and for the world of $n$ numbers, in which each point is a list of $n$ numbers. **There compact means closed and bounded.**

The table tests five parts of the plane. The curve $xy=1$ in it is made of all points whose two numbers have the product $1$, such as $(1,1)$, $(2,\frac12)$ and $(\frac1{10},10)$.

| Part of the plane | Closed? | Bounded? | Compact? |
|---|---|---|---|
| Disc with its edge | yes | yes | yes |
| Disc without its edge | no | yes | no |
| The horizontal axis | yes | no | no |
| The curve $xy=1$ | yes | no | no |
| Three separate shelves, each a string with both ends | yes | yes | yes |

![Figure 5. A disc with its edge and three shelves are compact. A disc without its edge and the curve xy = 1 are not. A dashed edge does not belong to the set.](figs/05-en.svg)

Many people like this test so much that they take it for the meaning of the word. That goes wrong outside the world of $n$ numbers. Look at the string without its ends once more, but now as a world of its own and not as a part of the line. The ends are missing from the line, but in this world there are no ends, and nothing at all lies outside it. So the whole of it is closed in itself. It is no longer than one metre. And yet it is not compact, as Oliver knows best of all.

## Shadows

Alice hung the lantern high above a wooden cube, so that the light fell straight down, and the cube threw its shadow on the floor. The shadow forgets the height and keeps the place on the floor. It is a continuous machine. So what it makes of a compact world is compact, and from this one can read the theorem backwards: **if a product of two worlds that are not empty is compact, then each factor is compact**, for it is a shadow of the product. A ribbon that is one metre wide and endlessly long will never go in.

Is the shadow of a closed set closed as well? Take the curve $xy=1$, which is closed in the plane. Its shadow on the horizontal axis is the whole axis except the point $0$, because each $x$ except $0$ has the height $\frac1x$. This is not a closed set. Near $0$ the curve runs away into the height, and the shadow loses a point.

In an aisle with a ceiling that cannot happen. If the heights form a compact world, **the shadow of each closed set on the floor is closed.** The reason is the tube lemma. Take a floor point $x$ outside the shadow. The whole column over $x$ is then outside the closed set, and this outside is open. So a whole strip round the column is outside, and the foot of the strip gives $x$ its room.

![Figure 6. Without a ceiling the shadow of a closed curve has a hole. With a ceiling the curve ends, and its shadow is closed. Only the right half of the curve is drawn.](figs/06-en.svg)

## The road so far

![Figure 7. From a hair to a strip, and from strips to a wall.](figs/07-en.svg)

To pack a product, one packs a column, looks for the narrowest of a few windows and gets a strip for nothing. Then a few strips are enough. Infinitely many columns are covered, and Bernard has kept no more than fourteen rugs.

But it had grown late. Bernard put the last rug on the shelf and rubbed his back. For each new world he has to be ready for all rugs that a customer could ever bring, and he has done this for forty years. Is there a quicker test than rugs?

## The mathematical secret

> **Tube lemma.** Let $Y$ be compact and let $W$ be an open set of $X\times Y$ that contains the whole column $\{x\}\times Y$. Then there is an open set $U$ in $X$ with $x\in U$ and $U\times Y\subseteq W$.
>
> **Finite products.** A product of finitely many compact spaces is compact. If a product of spaces that are not empty is compact, then each factor is compact.
>
> **Heine and Borel.** A part of $\mathbb R^n$ is compact exactly when it is closed and bounded.
>
> **Shadows.** If $Y$ is compact, the projection $X\times Y\to X$ sends closed sets to closed sets.

$X\times Y$ is the world of all pairs $(x,y)$ with $x$ from $X$ and $y$ from $Y$. The sign $\subseteq$ means "lies inside". $\mathbb R^n$ is the world whose points are lists of $n$ numbers, and the projection is the machine that keeps $x$ and forgets $y$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Product | Two numbers for each point of a wall | Build large worlds from small ones |
| Aisle without ceiling | Oliver between HARP and HEDGEHOG | See that room at each height is not room for all |
| Tube lemma | The narrowest of a few windows | Make a strip of a column |
| Compact product | Four strips, fourteen rugs | Pack walls, rooms and boxes |
| Closed and bounded | A thing with its edge in a box | Test parts of the plane quickly |
| Shadow | A curve that runs away upwards | Know when a shadow keeps its edge |

## Think about it

1. Oliver takes a ladder that is 4 cm wide into the aisle without a ceiling. At which height does it touch the shelves?
2. Take the wall and remove one corner point. The shadow on the floor is still a string with both ends, and so is the shadow on the side. Is the rest of the wall compact?
3. Is the set of all points $(x,y)$ of the plane with $x^2+4y^2\le 4$ compact? What about $x^2-4y^2\le 4$? Look first at the points on the two axes.

::: {.answers}
**Answers.** 1. It needs 2 cm on each side, and $\frac1y=0.02$ gives $y=50$ metres. 2. No. The rest is not closed, because the corner is missing and points of the wall come as near to it as you like. Two compact shadows do not prove that the thing itself is compact. 3. The first set is an oval with its edge. It reaches from $-2$ to $2$ on the horizontal axis and from $-1$ to $1$ on the vertical one. It is closed, and it lies in the square from $-2$ to $2$, so it is compact. The second contains the whole vertical axis, because $-4y^2\le 4$ is true for each $y$. So it is not bounded and not compact.
:::

## History notes

**The lemma that hardly anybody noticed.** In 1895 Pierre Cousin wrote a long paper about functions of several variables. In it there is a lemma about a piece of the plane inside a closed contour. Suppose that each point of the piece, and of its edge, is the centre of a circle, however small. Then one can divide the piece into finitely many regions, each of which lies inside one of these circles. That is a wall with rugs, eleven years before the word compact. The lemma was largely overlooked. It is usually attributed to Lebesgue, who published his proof in 1904.

*Source: Manya Raman-Sundström, "A pedagogical history of compactness", arXiv 1006.4131, 2014.*
