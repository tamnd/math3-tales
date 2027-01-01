---
title: The Goat Takes Another Way
form: 2
quote: "The straight way is for people who have to arrive. I walk in order to be somewhere."
by: "The goat, if anybody had asked her"
---

The shepherd likes to eat his soup out of doors, and for that he needs a place where the ground is level. He had thought of the garden post behind his house. At the post itself the ground lies at the height $0$, and he wanted to put a small table round it.

A table has four legs, and the soup stays in the bowl only if the ground under all of them is nearly equal. "Less than a tenth of a step, up or down, I can forgive," said the shepherd. He left the size of the table to Oliver. It might be as small as he liked, if only there was room for a bowl.

This is the game of tale 2.2 again. There the shepherd named a circle, and the answer was the number of a ring. Now he names how much the heights may differ, and the answer is a circle round the post. Everywhere in this circle the height must differ from $0$ by less than he demanded. The place of the post itself does not count, for a limit tells what the ground does round the place, whatever it does at the place. If Oliver could answer every demand, and not only the tenth of a step, the heights would have the **limit** $0$ at the post.

A rule that gives one number for each place is called a **function** of two variables. The height of the ground is such a rule. We write $f(x,y)$ for the height at the place that lies $x$ steps to the east of the garden post and $y$ steps to the north. To say that the height has the limit $L$ at the point $(0,0)$ we write

$$f(x,y)\to L\quad\text{for}\quad(x,y)\to(0,0)$$

![Figure 1. The demand is a strip of heights, and the answer is a circle on the map.](figs/01-en.svg)

## Twenty straight ways

Behind the house there is an old wall of earth, which the shepherd's grandfather built, and a ditch beside it, from which he took the earth. He built both by a rule. The rule hangs in a frame in the kitchen, and nobody had looked at it for years:

$$f(x,y)=\frac{xy^2}{x^2+y^4}$$

In the fog you could see neither the wall nor the ditch. So Oliver took a measuring stick and walked to the post from twenty sides, straight ahead each time. From the east, where $y=0$, the height was $0$ all the way. From the north, where $x=0$, it was the same. On each of the other ways he crossed a low bank or a shallow ditch once, and after it the heights went to $0$. Here are three of them.

| The straight way | $x=1$ | $x=0.1$ | $x=0.01$ | $x=0.001$ |
|---|---:|---:|---:|---:|
| $y=x$ | 0.5 | 0.099 | 0.01 | 0.001 |
| $y=2x$ | 0.235 | 0.345 | 0.040 | 0.004 |
| $y=10x$ | 0.01 | 0.099 | 0.5 | 0.099 |

On the third way the bank came so late, at $x=0.01$, that he took it for a molehill. At $x=0.0001$ he was down at $0.01$ again. So the height goes to $0$ on all three ways. And it is the same on every straight way. On the line $y=mx$ the rule becomes

$$f(x,mx)=\frac{m^2x^3}{x^2+m^4x^4}=\frac{m^2x}{1+m^4x^2}$$

The lower number is never less than $1$, so the height is never farther from $0$ than $m^2\lvert x\rvert$. With a fixed $m$ this goes to $0$ as $x$ goes to $0$. Oliver had tried twenty ways, and here was a reason for all the others. He put the table at the post and the bowl on the table.

![Figure 2. The heights along three straight ways. From left to right each mark is ten times nearer to the post. Each way passes over the wall once, and after that it goes down to 0.](figs/02-en.svg)

## The goat's way

The soup ran into the ditch. One leg of the table stood half a step higher than it should. Oliver took a smaller table, and then a footstool, and then the lid of a pot, and each time the soup went the same way. And along the top of the wall, slowly and with her bell in her beard, came the goat.

The top of the wall is not straight. It is the curve $x=y^2$, which bends round the post like a horseshoe. Put this into the rule:

$$f(y^2,y)=\frac{y^2\cdot y^2}{y^4+y^4}=\frac12$$

| The goat at | $(4,\ 2)$ | $(1,\ 1)$ | $(1/4,\ 1/2)$ | $(1/100,\ 1/10)$ |
|---|---:|---:|---:|---:|
| Distance to the post | 4.47 | 1.41 | 0.56 | 0.10 |
| Height | 1/2 | 1/2 | 1/2 | 1/2 |

She comes as near to the post as you like, and she never goes down. On the other side of the post, along $x=-y^2$, the bottom of the ditch lies at the depth $\frac12$ all the way. So no circle answers the demand of a tenth of a step, and $0$ is not the limit.

Could another number be the limit? No. In every circle round the post there are places on Oliver's ways with heights as near to $0$ as you like, and places on the goat's way with the height $\frac12$. No number $L$ is nearer than a tenth to both. So the heights have no limit at the post.

![Figure 3. The map of the wall and the ditch. The goat walks on the crest. Each slanting straight way crosses it once and then runs beside it. The way y = x/2 crosses it outside the map, at x = 4.](figs/03-en.svg)

How could Oliver miss a whole wall on so many ways? He had crossed it each time. The way $y=mx$ crosses the crest at $x=\frac1{m^2}$. This was the molehill at $x=0.01$, for $m=10$. After that the way runs beside the wall, and its height goes down. So each straight way has its own circle round the post in which it keeps the demand. But the steeper the way, the smaller its circle, and no circle is small enough for all. Towards the post the wall becomes thinner, but its height stays the same.

![Figure 4. Three cuts through the wall and the ditch, at 1, 1/2 and 1/4 step to the north of the post. The heights stay the same and the widths shrink.](figs/04-en.svg)

This gives a test. A function has the limit $L$ at a point $a$ exactly when its heights go to $L$ along every sequence of other points that goes to $a$. If the limit is $L$, the late rings of the sequence lie in every circle, so their heights meet every demand. And if $L$ is not the limit, there is a demand that no circle answers. Then there is a bad place in the circle of radius $1$, another in the circle of radius $\frac12$, another in the circle of radius $\frac13$, and these places go to $a$ while their heights stay away from $L$. To show that there is no limit, two sequences with different limits are enough, such as one of Oliver's and the goat's.

::: {.verse}
**The Table by the Post**

| He came from east, he came from west,
|     From north and in between.
| Along straight roads he made his test,
|     The fairest ever seen.
|
| "It's level here, as you can see,"
|     He said for all to hear.
| The goat came round the bend, and she
|     Began to chew his ear.
|
| He made the table half as wide.
|     The wall was there once more.
| Wherever soup was set, it tried
|     To leave him, as before.
:::

## All ways at once

In front of the house there is another post, and the ground round it follows another rule, again counted from the post:

$$g(x,y)=\frac{x^2y}{x^2+y^2}$$

Alice did not walk a single way. She looked at the fraction $\frac{x^2}{x^2+y^2}$. It is a part divided by the whole, so it lies between $0$ and $1$. Therefore the height is at most as large as $y$, up or down, and $y$ is at most as large as the distance to the post:

$$\lvert g(x,y)\rvert\le\lvert y\rvert\le\sqrt{x^2+y^2}$$

At $(3,\ 4)$ for example the distance is $5$ and the height is $\frac{36}{25}=1.44$. If the shepherd demands a tenth of a step, the circle with the radius of a tenth of a step is an answer. If he demands $\varepsilon$, the radius $\varepsilon$ will do. This covers every way at once, straight or bent, because only the distance counts. So the limit is $0$. To show a limit, one looks for a bound that depends on the distance only.

![Figure 5. Heights before the house and behind it, drawn over the distance to the post. On the left all of them lie between two lines that meet at 0. On the right the heights near the post are anything from -1/2 to 1/2.](figs/05-en.svg)

The shepherd had his soup in front of the house.

## Only the suspicious places

If the height at a place $a$ is just the limit that the heights round it have, we call the function **continuous** at $a$. So as you come near to $a$, the height comes near to $f(a)$. The rule $g$ gives $\frac00$ at the post, which is no number. But if the shepherd puts the value $0$ there, the ground is continuous at the post. Behind the house no value helps.

Must one test each place of a meadow like this? No, because one can see from most rules how they are built. The numbers $x$ and $y$ are continuous themselves: if you walk to $a$, they go to the coordinates of $a$. And by the sequence test, everything that N1 knows about limits of numbers is true for heights. Sums and products of continuous functions are continuous, and so are quotients wherever the lower number is not $0$. If one continuous rule is fed with the numbers of another, the result is continuous too. So the linear maps of Chapter 1 are continuous, since they only multiply and add, and the distance $\lVert x\rVert$ is continuous as well.

For the wall this settles all places but one. The upper number $xy^2$ and the lower number $x^2+y^4$ are made of products and sums. The lower number is $0$ only if $x$ and $y$ are both $0$. So the wall is continuous everywhere except at the post, and only the post needed a test.

![Figure 6. How the rule of the wall is built. Only the division can do harm, and only at one place.](figs/06-en.svg)

## Wet grass

In the night the fog settles in the low places. All grass that lies lower than some height $c$ is wet in the morning. Let the ground be continuous everywhere. If a sheep stands on wet grass, there is a little height left between her and $c$. Take this as the demand. The answer is a circle round her in which all the grass is wet too. So she has a rope, and the set of all wet places is open.

In the same way the places higher than $c$ are an open set. What remains are the places exactly at the height $c$, the **contour line**. Everything outside it is open, so it is closed. The contour line together with the wet places is closed too, because what remains outside are the places higher than $c$, and they are an open set. The distance to the middle post is a continuous function. So the meadow where it is less than $100$ is open, and the fence where it is equal to $100$ is closed, as we found with a rope in tale 2.1.

![Figure 7. The wet places of a hollow are an open set. Each sheep in the wet has a circle that is wet as well. The contour line is closed.](figs/07-en.svg)

In general, let $U$ be any open set of heights. Then the places whose heights lie in $U$ form an open set, for the same reason as the wet grass. For a closed set of heights they form a closed set, because all other heights are an open set, and so the places outside are one too.

## The road so far

![Figure 8. What one asks about a limit, and in which order.](figs/08-en.svg)

The grandfather's rule is still in its frame. Under it there is now a note in Oliver's writing, which says that one should look at the rule before one carries out the soup.

On the same day a parcel came up from the village with a golden bell in it, a prize for the sheep that stands highest in the meadow. The shepherd was pleased. Then he began to wonder. He could go to any sheep and ask whether another stands higher. But must there be a highest place at all? That is the next tale.

## The mathematical secret

> **Limit:** $f(x)\to L$ for $x\to a$ means that for each $\varepsilon>0$ there is a $\delta>0$ with $\lvert f(x)-L\rvert<\varepsilon$ for all $x$ with $0<\lVert x-a\rVert<\delta$.
>
> **Sequence test:** this is true exactly when $f(x_k)\to L$ for every sequence $x_k\to a$ with $x_k\neq a$. Two sequences with different limits show that there is none.
>
> **Continuous:** $f$ is continuous at $a$ if $f(x)\to f(a)$ for $x\to a$.
>
> **Building:** sums, products and chains of continuous functions are continuous, and so are quotients where the denominator is not $0$. A map with several numbers is continuous exactly when each of its numbers is.
>
> **Sets from functions:** if $f$ is continuous on $\mathbb R^n$, then $\{f<c\}$ is open, and $\{f\le c\}$ and $\{f=c\}$ are closed.

How to read the signs: here $x$ and $a$ are points, not single numbers. The Greek letter $\varepsilon$, epsilon, is the demand on the heights, and $\delta$, delta, is the radius of the circle in the answer. The $0<$ leaves out the point $a$ itself. The braces $\{f<c\}$ mean "all points with a height less than $c$". A chain means that one function is fed with the numbers of another.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Limit of a function | The table round the post | Say what the ground does near a place |
| Straight ways are not enough | The goat on the crest $x=y^2$ | Do not trust twenty good walks |
| Two sequences | Oliver at 0, the goat at 1/2 | Show that there is no limit |
| A bound by the distance | The circle before the house | Show a limit for all ways at once |
| Continuous, suspicious places | Look at the rule before you carry out the soup | Test only where a denominator is 0 |
| Sets from functions | Wet grass and the contour line | Recognise open and closed sets at once |

## Think about it

1. Does $\dfrac{x^3}{x^2+y^2}$ have a limit at $(0,0)$? Look for a bound.
2. Does $\dfrac{x^2-y^2}{x^2+y^2}$ have a limit at $(0,0)$? Look for two ways.
3. Is the set of all places with $x^2+y^4=1$ closed? Is it compact?

::: {.answers}
**Answers.** 1. Yes, the limit is $0$. The fraction $\frac{x^2}{x^2+y^2}$ lies between $0$ and $1$, so the size of the whole is at most $\lvert x\rvert$, and this is at most the distance. 2. No. From the east, with $y=0$, the value is always $1$. From the north, with $x=0$, it is always $-1$. 3. It is closed, because it is a contour line of a continuous function. Since $x^2\le1$ and $y^4\le1$, it lies in a square round the post, so it is bounded. By tale 2.3 it is compact.
:::

## History notes

**An example in the back of a book.** In his textbook of analysis Cauchy claimed that a function of several variables that is continuous in each of them separately is also continuous in all of them together. In 1884 a book on calculus by Angelo Genocchi appeared in Turin, edited by Giuseppe Peano. One of its notes names the page of Cauchy and calls the statement inexact. Another example in the book is a function that has the limit zero in whatever direction one approaches the point, and has no limit all the same. That is Oliver's experience behind the house.

*Source: A. Genocchi, "Calcolo differenziale e principii di calcolo integrale, pubblicato con aggiunte dal Dr. Giuseppe Peano", Turin 1884, notes to section 99, and section 123.*

**Who wrote it?** Genocchi was not altogether happy with this book under his name. He declared in public that he had had no part in putting it together, and that everything was due to "that outstanding young man Dr Giuseppe Peano". Peano was 26 years old at the time. Later he became famous for the axioms of the natural numbers.

*Source: J. J. O'Connor and E. F. Robertson, "Giuseppe Peano", MacTutor.*
