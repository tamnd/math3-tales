---
title: A Slice through the Cloud
form: 2
quote: "I read three point two, and nobody asks me how much of it was only passing through."
by: "The pointer of the small scale"
---

The tea house in the town buys apple blossom for its spring tea, and it pays for blossom, not for water. A dry cluster can be weighed. But this cluster was wet from the night, the cart would leave in five minutes, and the weaver had to write a number on the label. The scale, which shows thousandths of a gram, stood exactly at $3.200$. Oliver tried to help and blew on the petals as long as he could. The pointer did not move, and Oliver had to sit down.

The gardener brought his book with four hundred clusters. He had weighed each one twice, in the morning with the dew and in the evening without it. Alice went down the first column with her finger. She found $3.196$ grams and $3.209$ grams, but no $3.200$. What dry weight should be on the label?

![Figure 1. The scale knows the sum of two numbers. The border between blossom and dew is what the label asks for.](figs/01-en.svg)

## A row that nobody has

In the last tale one looked for the right row, crossed out the rest and took the mean. Write $X$ for the wet weight and $Y$ for the dry weight, both in grams. The row $X=3.2$ is empty. A much thicker book might show $3.200$ once or twice, because this scale stops at thousandths. But we want to know the exact weight. It can be any number on a piece of a line, and in Chapter 6 we saw that a single point there has the chance $0$. The rule of the last tale would have to divide $0$ by $0$.

Oliver, still a little dizzy, had two suggestions. The dry weight lies between $0$ and $3.2$ grams, so the middle, $1.6$, must be fair. Or one takes the nearest cluster in the book. The nearest one weighed $3.196$ grams wet and $2.668$ dry. But the next one, $3.192$ grams wet, weighed only $2.021$ dry. Two neighbours in the book, and more than half a gram between their answers!

Alice drew a dot for each cluster, the wet weight to the right and the dry weight upwards.

![Figure 2. Four hundred clusters. No dot lies above the broken line, because a cluster is not heavier dry than wet.](figs/02-en.svg)

The dots make a cloud in the corner under the broken line. (No gardener has lent us such a book. A computer made these four hundred pairs from the model that comes below. Its random numbers were started with the number $8$, so whoever starts them there gets the same dots.)

A thin line at $3.2$ meets no dot. A strip does. Alice took all clusters between $2.7$ and $3.7$ grams, there were $207$, and the mean of their dry weights was $2.22$. But a cluster of $3.7$ grams is not much like ours, so she made the strip narrower.

![Figure 3. The narrower the strip, the more its clusters are like ours, and the fewer there are. The broken line is the mean of the dots in the strip.](figs/03-en.svg)

In the strip of $0.2$ grams there were $40$ clusters with the mean $2.27$, and in the strip of $0.02$ grams there were $3$ with the mean $2.37$. A wide strip asks the wrong clusters, and a narrow one asks too few. With the book alone Alice could not get out of this.

## From the cloud to a roof

So she needed the thing that the dots only show roughly, the thickness of the cloud at each place. This is the joint density of Chapter 7. Over the triangle of all possible pairs lies a roof, and its height says how thick the cloud is there. The volume under a part of the roof is the chance that a cluster falls into this part. The dots are few below and many above. So the gardener wanted a roof that starts at the ground, where the dry weight is $0$, and rises evenly with $y$. Its height is then a fixed number times $y$, and he had to find this number.

The whole volume must be $1$. The triangle has the corners $(0,0)$, $(4,0)$ and $(4,4)$ and the area $8$. Its balance point is the mean of the corners, as one can try with a piece of cardboard on a fingertip. So on average $y$ is $(0+0+4)/3=\tfrac43$, and under the height $y$ there would be the volume $8\cdot\tfrac43=\tfrac{32}3$. That is too much by just this factor. The number is $\tfrac3{32}$:

$$f(x,y)=\frac{3y}{32}\quad\text{for }0<y<x<4$$

Outside the triangle the height is $0$. This roof is a model. Another gardener might build another one.

Now one can cut at $3.2$ with a knife that has no thickness at all.

![Figure 4. The roof over the pairs, cut at 3.2 grams. The blue face is a triangle and rises to the height 0.3.](figs/04-en.svg)

The face of the cut is a triangle. Its base goes from $0$ to $3.2$. At the far end the roof has the height $3\cdot3.2/32=0.3$, and so the area is $\tfrac12\cdot3.2\cdot0.3=0.48$. The face shows where dry weights are thick and where they are thin among the clusters of $3.2$ grams. For a density only one thing is wrong with it. The area ought to be $1$.

In the last tale the row was divided by its sum. Here the slice is divided by its area. The height at the end becomes $0.3/0.48=0.625$, all other heights grow in the same way, and the area is now $1$. This is the **conditional density** of $Y$ when $X=3.2$ is known.

![Figure 5. The slice before and after the division. The shape stays, and the larger one balances at 2.13.](figs/05-en.svg)

The mean of a density is its balance point, for a triangle again the mean of the corners. Here they lie at $0$, $3.2$ and $3.2$ grams:

$$E[Y\mid X=3.2]=\frac{0+3.2+3.2}{3}\approx2.13$$

This number is again called a conditional expectation. An integral, which adds up many thin boards, gives the same. Oliver's middle of $1.6$ would be right if all dry weights from $0$ to $3.2$ were equally likely. But the slice is heavy on the right, since a cluster is mostly blossom. The weaver wrote $2.13$ on the label, and the cart left.

## Why may one divide by the area?

One cannot see $X=3.2$ happen as an event with a chance above $0$. A thin strip has one. Take the strip between $3.19$ and $3.21$ grams, which is $0.02$ wide. The part under the roof is nearly a board with the face $0.48$ and the thickness $0.02$, so its volume is about $0.48\cdot0.02$. How likely is it now that the dry weight is above $2.4$ grams? The part of the face up to $2.4$ is a triangle with the height $0.225$ and the area $0.27$, which leaves $0.48-0.27=0.21$ above it. The chance is a quotient of two volumes:

$$\frac{0.21\cdot0.02}{0.48\cdot0.02}=\frac{0.21}{0.48}=\frac7{16}$$

The thickness is above and below, and it goes away. A strip half as wide gives the same quotient, only with a smaller error, because the roof changes less inside it. So the slice is what the strips tend to. The mean under the roof can also be worked out for each strip, with an integral that we leave out here, and one can watch it settle down.

| Strip in grams | Clusters in the book | Mean in the book | Mean under the roof |
|---|---:|---:|---:|
| 2.7 to 3.7 | 207 | 2.22 | 2.168 |
| 3.0 to 3.4 | 77 | 2.19 | 2.139 |
| 3.1 to 3.3 | 40 | 2.27 | 2.135 |
| 3.19 to 3.21 | 3 | 2.37 | 2.133 |

The last column goes to $2.133$, the balance point of the slice. The column of the book does not settle in these four rows, and three clusters are too few to trust.

## A guess for each weight

Next week other clusters will lie on the scale. The knife can cut anywhere between $0$ and $4$, and each time the face is a triangle. At the wet weight $x$ its end has the height $3x/32$, its area is $3x^2/64$, and the quotient of these two is $2/x$.

| Wet weight | Height at the end | Area of the slice | Height after dividing | Best guess |
|---:|---:|---:|---:|---:|
| 0.5 | 0.047 | 0.012 | 4 | 0.33 |
| 1 | 0.094 | 0.047 | 2 | 0.67 |
| 2 | 0.188 | 0.188 | 1 | 1.33 |
| 3.2 | 0.3 | 0.48 | 0.625 | 2.13 |

Oliver pointed at the $4$ and said that nothing can be $400$ percent likely. He is right, and the $4$ is no chance. It is a thickness, and the chance is the area. The slice of the light cluster is only half a gram wide, so it has to stand high to reach the area $1$.

![Figure 6. A light cluster has a narrow and high slice, a heavy one a wide and low slice. Under both there is the same area.](figs/06-en.svg)

The best guess is two thirds of the wet weight each time. For the weaver this is one short rule, $g(x)=\tfrac23x$, and in the picture of the cloud it is a straight line. That comes from this roof. Another roof can give a curve.

In the evening the tea house turned the question round. A cluster weighed $2.13$ grams dry. How heavy had it been in the morning? Oliver said $3.2$ and was surprised that anybody asked. But now the knife goes the other way, along a fixed dry weight. There the roof is level, from $2.13$, a cluster without dew, up to $4$. A level slice balances in the middle, at $(2.13+4)/2\approx3.07$.

![Figure 7. Two lines of best guesses in one cloud. One follows the slices upwards, the other the slices to the right.](figs/07-en.svg)

So one may not walk the first line backwards. From wet to dry and from dry to wet are two questions, like the row and the column of the last tale.

Two things can stop the knife. No cluster of the model weighs $5$ grams. The slice there has the area $0$ and no density. And if $Y$ were the wet weight once more, written in ounces, all dots would lie on one line. A line has no thickness, so there is no roof to cut. The best guess is easy all the same, one just changes the unit. The rule with the slices needs a joint density, but best guesses do not end where it ends.

Doctors use such slices for children. On a growth chart the age goes to the right and the height goes up. Whoever looks above "seven years and two months" sees which heights are usual at this age, though perhaps no measured child was exactly that old.

## The road so far

![Figure 8. From an empty row to a guess for each weight.](figs/08-en.svg)

::: {.verse}
**The Slice**

| The book was thick, the print was small,
| And three point two not there at all.
| A wide strip held too much to see,
| A narrow strip had only three.
|
| Now lay a roof on all we drew
| And cut it there, at three point two.
| The slice is small. Divide with care,
| Until a whole of one is there.
|
| It tips, it sways, it comes to rest
| Two thirds along, and that is best.
| But from the dry weight to the wet
| Another line is what you get.
:::

The weaver was pleased with the rule and turned to other things. Out of her apron she took a folded piece of paper. On it the gardener had written the soil of Alice's tree, and nobody had opened it yet. "What is the best guess for her baskets?" she asked. The word was already in her hand, and still nobody could name one number. Can one say anything about the best guess before the note is open?

## The mathematical secret

> **Conditional density.** Let $X$ and $Y$ have a joint density $f(x,y)$, and let the area of the slice at $x$ be
> $$f_X(x)=\int f(x,y)\,dy$$
> If $f_X(x)>0$ and finite, the conditional density of $Y$ given $X=x$ is
> $$f(y\mid x)=\frac{f(x,y)}{f_X(x)}$$
> The area under it is $1$.
>
> **Conditional expectation.** If $E|Y|<\infty$, then
> $$g(x)=E[Y\mid X=x]=\int y\,f(y\mid x)\,dy$$

The sign $\int$ adds up thin boards over all $y$. The number $f_X(x)$ is the density of $X$ alone, as in Chapter 7. For the roof $f(x,y)=3y/32$ one has $f_X(x)=3x^2/64$, then $f(y\mid x)=2y/x^2$ for $0<y<x$, and $g(x)=2x/3$. At $x=3.2$ and $y=3.2$ this is the height $0.625$ of the text. One warning is needed. If somebody raises the roof only along the line $x=3.2$, no volume changes, and so no chance changes, but the slice there does. The chances alone do not settle a single slice. If the roof has no jumps inside the triangle, as here, the thin strips tell us which slice is meant. The sixth tale comes back to this.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The empty row | No dot on the line at 3.2 | Why one cannot divide by the chance |
| A thin strip | 207, 40 and 3 clusters | It has a chance above 0, but few cases |
| Conditional density | The slice of the roof, made larger until its area is 1 | All chances once the wet weight is known |
| Balance point | Two thirds of the way | The best guess for one weight |
| Height above 1 | The narrow slice of the light cluster | Thickness is not chance |
| Two directions | Two lines in one cloud | Wet to dry is not dry to wet backwards |

## Think about it

1. A cluster weighs $3$ grams wet. What is the best guess for its dry weight? What is the best guess for the wet weight if the dry weight is $2$ grams?
2. A cluster weighs $3$ grams wet. How likely is it that more than half of this is blossom?
3. Before anything is weighed, the mean of the dry weights is $2$ grams in this model. For which wet weight does the scale leave this guess as it is?

::: {.answers}
**Answers.** 1. For the wet weight $3$ it is $\tfrac23\cdot3=2$ grams. For the dry weight $2$ the slice is level from $2$ to $4$, so the guess is $3$ grams. This time the way back does lead to $3$. The two lines cross at this one point. 2. The slice is a triangle. The part up to $1.5$ is a triangle with half the base and half the height, so it has a quarter of the area. The chance is $3/4$. 3. One needs $\tfrac23x=2$, so $x=3$ grams. A heavier cluster raises the guess, a lighter one lowers it.
:::

## History notes

**Two lines in a cloud of families.** In 1886 Francis Galton printed a table of the heights of $928$ grown children and of their parents, $205$ couples. He counted the pairs in small squares, smoothed the numbers, and joined places with equal numbers by curves. They looked like ellipses, all with the same centre. He also saw two different lines, one from the parents to the children and one from the children back to the parents. A mathematician, J. Hamilton Dickson, was given three measured numbers and the law of error, and got nearly the same curves by calculation. Galton wrote that he had never felt such a glow of loyalty and respect towards mathematical analysis as when this answer reached him.

*Source: F. Galton, "Regression towards mediocrity in hereditary stature", Journal of the Anthropological Institute 15 (1886), at galton.org.*
