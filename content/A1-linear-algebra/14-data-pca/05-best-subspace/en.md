---
title: The Best Map of a World with Many Dimensions
form: 2
quote: "On your map it is one centimetre. I have walked it, and I missed lunch."
by: "An ant, on a roll of paper"
---

Oliver sat on the world for a quarter of an hour, and it was still round when he got up. The world was made of blue rubber and belonged to Professor Abel. One could let the air out and carry it in a pocket. Oliver had been asked to bring a map of it, and a map, as everybody knows, is flat.

Alice held the ball in front of the reading lamp instead. The rubber was thin, the light went through it, and there was a map on the wall at once. It was flat, and it had cost no trouble, but Spain and New Zealand lay on top of each other.

![Figure 1. The lamp makes a flat map of a round world. Two places on opposite sides of the ball fall on the same point of the wall.](figs/01-en.svg)

Whoever makes a round thing flat loses something. For the flowers it is hardly better. They live in a space with four dimensions, and a sheet of paper has two. The three machines found the directions in which the flowers differ most. But is the sheet along these directions also the one that loses least? To find out, one must first say how much is lost.

## What a map loses

Take the pumpkin leaves again. They live in a plane, and our map of them is only a line. Each leaf has its true place, and it has a place on the map. The map is better when these two places are near each other. What we lose for one leaf is the distance between the two, squared, and for the whole cloud we add up these squares.

First we must choose the place on the map with care. From leaf 4 one can go to the line in many ways. The shortest one meets the line at a right angle, because every other way is the long side of a right-angled triangle that has the short way as one of its sides. So the best place on the map is the shadow, the same one that gave us the scores. To go there is called **projection**. The lamp did something like it with the ball. But its rays spread, and here each point goes straight across, at a right angle.

![Figure 2. Leaf 4, its shadow on the line, and the middle of the cloud make a right-angled triangle.](figs/02-en.svg)

Now look at the triangle. Its long side goes from the middle to the leaf. One short side runs along the line and is the score of the leaf. The other short side is the loss. Pythagoras tells us how they hang together. For leaf 4 it is

$$1^2+3^2=10=8+2.$$

The ten belongs to the leaf, and a line can only divide it into two parts.

| Leaf | Square of the way from the middle | Kept along the line at 45° | Lost |
|---|---:|---:|---:|
| 1 | 18 | 18 | 0 |
| 2 | 2 | 2 | 0 |
| 3 | 0 | 0 | 0 |
| 4 | 10 | 8 | 2 |
| 5 | 10 | 8 | 2 |
| Sum | 40 | 36 | 4 |

## Two people with one line

Alice wanted the line that keeps most, and Oliver wanted the line that loses least. They did not see that this was a reason for working together. So each took a pencil and a copy of the five leaves, and they sat down back to back on the professor's carpet.

::: {.verse}
**Back to Back**

| "I shall keep all I can," Alice said to the floor.
|     "I shall lose what I must," said the boy, "and no more."
| So they sat back to back, and each looked for a line,
|     And each of them muttered, "The best one is mine."
| Then at last they turned round. There was one line, not two.
|     It was hers, it was his, it was straight, it was true.
| For forty is forty, however you share:
|     The more there is here, then the less there is there.
:::

![Figure 3. Four lines through the middle of the leaves. The kept part and the lost part always make 40.](figs/03-en.svg)

The sum is $40$ for each line, because $40$ belongs to the leaves. If the first part is as large as possible, the second part must be as small as possible. The line with the largest spread is therefore the line with the smallest loss, and we get it as before: the first principal direction.

Alice's doubt was settled, but there was one more thing to try. All these lines go through the middle of the cloud. Would another one do better? Oliver moved the line sideways and measured again.

| The line passes the middle at a distance of | 0 | 1 | 2 |
|---|---:|---:|---:|
| Lost squares | 4 | 9 | 24 |

It gets worse at once. The average is the point where the differences on both sides are in balance. Let $a$ be the distance of a leaf from the first line, with a plus on one side and a minus on the other. If the line moves away by $h$, the distance becomes $a-h$, and its square is $a^2-2ah+h^2$. The five numbers $a$ add up to $0$, so for the five leaves together the terms with $2ah$ cancel, and $5h^2$ is added. So the best line goes through the average, and that is one more reason for centring.

## A sheet for the flowers

With four features the map can be more than a line. It can be a sheet with two directions, or a space with three. We need one word for all three. None of them is curved, so each is called a **flat**, and the number of its directions is $k$. The triangle is the same as before, only the short side that lies in the flat is now made of several scores. For flower 3, the score $1.20$ and the score $0.29$ belong to the sheet.

Which sheet is the best? Each of the four principal directions holds one part of the squares, and this part is the square of its strength: about $23.376$, $0.280$, $0.050$ and $0.005$. A sheet keeps a share of each part. The share is $1$ if the direction lies in the sheet, $0$ if it stands at a right angle to the sheet, and something between them otherwise, because a shadow is never longer than its arrow. But a sheet with two directions has only two whole shares to give away. The four shares together make $2$, and the end of this tale shows why. What would you do with them? You would give both to the two largest parts.

So the best sheet lies along the first two principal directions. A flat with $k$ directions lies along the first $k$ in the same way. The loss is the sum of the squares of the strengths that you did not use.

| Directions kept, $k$ | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Lost squares of the five irises | 23.712 | 0.336 | 0.055 | 0.005 | 0 |
| Typical distance from a flower to the map, in cm | 2.18 | 0.26 | 0.11 | 0.03 | 0 |

With $k=0$ all the flowers are in one point, the average. The last line is easier to understand than the squares. Share the lost squares out among the five flowers and take the root, and you know how far a flower is from its place on the map. With two directions this is about one millimetre.

Could one not simply choose two of the four measurements? One could. The best pair is the length and the width of the petals, and it loses $2.24$. The sheet of the principal directions loses only $0.055$, about forty times less, because each of its axes mixes all four measurements.

![Figure 4. What different maps of the five irises lose. All of them have two axes. Three of the six pairs of measurements are shown.](figs/04-en.svg)

And from a place on the map one can go back. Start at the average, go the first score along the first direction and the second score along the second direction. You arrive at the shadow of the flower, not at the flower itself. That is what we did in the last tale when we built flower 3 from two layers.

How many directions should one keep? No rule can decide it without knowing what the map is for. To draw on paper you can use two. To store the flowers, you go on until the loss is smaller than the error of your ruler. In any case, write beside the map how much it has lost.

## Two lines that are easy to confuse

The professor remembered Chapter 11, where they had drawn another best line through some points, the regression line. It makes the squares of the errors straight up and down as small as possible. Is it the same one? Alice calculated both for the leaves.

![Figure 5. Two best lines through the same leaves. One measures the loss at a right angle to the line, the other straight up and down.](figs/05-en.svg)

| | Principal line | Regression line |
|---|---|---|
| For the leaves | length $=1\cdot$ width $+1$ | length $=0.8\cdot$ width $+1.8$ |
| Lost squares, at a right angle | 4 | 4.39 |
| Lost squares, straight up | 8 | 7.2 |
| The question | Where does the cloud lie? | The width is known. How long is the leaf? |
| Width and length | are treated alike | have different parts |

Each line wins its own contest. If you know the width of a leaf and want to guess its length, only the error in the length counts, and you need the regression line. If you want one line to stand for the leaf as a whole, you need the principal line. And if you ask for the width instead, you get a third line, which climbs $1.25$ in length for each $1$ in width. The principal line lies between the two.

## Things that will not lie flat

Now Oliver's ball came back to the table. Its middle is inside the rubber, where nobody lives. If places are spread evenly over the ball, each direction has one third of the spread, so any sheet through the middle keeps two thirds and loses one third. No sheet is better than another. And what a sheet loses here is not a small error. It is the difference between Spain and New Zealand.

A rolled sheet of paper is worse, because it looks harmless.

![Figure 6. A roll of paper seen from its end. The two marks are 1 centimetre apart through the air, but 16.5 centimetres apart along the paper.](figs/06-en.svg)

An ant on the paper would say that the two marks are far from each other. The map, which knows only straight distances, puts them side by side. The true shape has one direction, along the paper, but it is a curved one, and projection knows only flat things. There are methods that unroll such clouds. They ask each point only for its near neighbours, as the ant does.

So ask three questions before you trust a map. Is the cloud nearly flat, that is, are the left-out strengths small? Is there one point far away from all the others, whose square pulls the sheet to it? And do all features have a unit that makes their squares comparable? If one of the answers worries you, the sheet is still the best sheet, but it may be a poor map.

## The road so far

![Figure 7. How to make the best flat map, and how to see what it has lost.](figs/07-en.svg)

The professor let the air out of the world and folded it up. Alice wrote on the envelope:

::: {.verse}
**How to Lay the Sheet**

| Go to the middle. Lay your sheet
|     Along the widest view,
| And let each flower drop its foot
|     Straight down, as shadows do.
|
| What lies along the sheet is kept,
|     The step across is lost,
| And any sheet that keeps the most
|     Is that of lowest cost.
|
| But if the thing itself is round,
|     Or rolled up like a scroll,
| No sheet, however wisely laid,
|     Can ever show the whole.
:::

Is the sheet with the largest spread also the sheet that loses least? Among all sheets through the average, yes, because for them the two parts have a fixed sum. A sheet that misses the average only loses more. The five irises lie very near to their sheet. But Margaret has three species in her garden, and beside each iris stands a label with a name. If one took the labels away and drew the map from the numbers alone, would each flower still find its own kind?

## The mathematical secret

> Let $Z$ be a centred table with rows $\mathbf z_1^{\mathsf T},\dots,\mathbf z_n^{\mathsf T}$ and singular values $\sigma_1\ge\sigma_2\ge\dots\ge0$. Let $W_k$ be the matrix of the first $k$ principal directions, one in each column, and let $Q$ be any matrix of $k$ unit columns at right angles to each other. Then
>
> $$\lVert\mathbf z_i\rVert^2=\lVert Q^{\mathsf T}\mathbf z_i\rVert^2+\lVert\mathbf z_i-QQ^{\mathsf T}\mathbf z_i\rVert^2.$$
>
> **Two aims in one:** the sum of the first terms on the right is largest exactly when the sum of the second terms is smallest.
>
> **The best flat:** $Q=W_k$ gives the smallest loss, and this loss is $\sigma_{k+1}^2+\sigma_{k+2}^2+\cdots=(n-1)(\lambda_{k+1}+\lambda_{k+2}+\cdots)$.
>
> **Moved flats:** among all flats with $k$ directions, also those that miss the average, none loses less.
>
> **The way back:** $\hat{\mathbf x}_i=\mathbf m+W_k W_k^{\mathsf T}\mathbf z_i$ is the point of the best flat nearest to $\mathbf x_i$.

Read the first formula as Pythagoras in many dimensions. The double bars mean the length of an arrow. $Q^{\mathsf T}\mathbf z_i$ is the list of the $k$ scores, which one can write on paper, and $QQ^{\mathsf T}\mathbf z_i$ is the shadow in the large space. The hat on $\hat{\mathbf x}_i$ says that this is not the object itself but its copy. If $\sigma_k=\sigma_{k+1}$, as for the ball, more than one flat is the best.

Why is $W_k$ the best? The kept part of any $Q$ is $\sigma_1^2c_1+\sigma_2^2c_2+\cdots$, where $c_j$ is the squared length of the shadow that the unit arrow $\mathbf w_j$ throws on the flat. A shadow is never longer than its arrow, so each $c_j$ is between $0$ and $1$. Now add them up over all principal directions. A column of $Q$ is an arrow of length $1$, and by Pythagoras the squares of its shadows on all these directions make $1$. There are $k$ columns, so the numbers $c_j$ make $k$. You get most if you give the full $1$ to the $k$ largest squares.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Projection | The foot of the shortest way to the sheet | Find the best place on the map |
| Kept and lost | The two short sides of a right-angled triangle | See why two aims have one answer |
| Best flat with $k$ directions | A sheet through the middle, along the widest view | Make a map with few numbers |
| The way back | From the middle, two steps along the sheet | Rebuild a flower from its map |
| Principal line and regression line | Short ways across, and short ways straight up | Choose the line that fits the question |
| Curved clouds | Two marks on a roll of paper | Know when no flat map is good |

## Think about it

1. A centred point is $(3,\ 4)$. Its score along a line through the middle is $4$. How large is the square that is lost?
2. A cloud has the singular values $6$, $3$, $2$ and $0$. How much is lost with $k=1$, with $k=2$ and with $k=3$? Is a map in three dimensions exact?
3. You know the height of a child and want to guess the length of the arm. Which of the two best lines do you use, and why?

::: {.answers}
**Answers.** 1. The whole square is $9+16=25$ and the kept one is $16$, so $9$ is lost. 2. With $k=1$ it is $9+4+0=13$, with $k=2$ it is $4$, and with $k=3$ it is $0$. The map is exact, since the cloud lies in a flat with three directions. 3. The regression line. The height is known, so only the error in the length of the arm counts.
:::

## History notes

**Planes of closest fit.** In 1901 Karl Pearson published a paper with the title "On Lines and Planes of Closest Fit to Systems of Points in Space". He began with a trouble that we have met. The usual method gives one line if you want the length of a leg from the height of a person, and another line if you want the height from the leg. He asked for the line or the plane that lies nearest to the points themselves. So he added the squares of the distances at a right angle and made this sum as small as possible. He also wrote that the term "best fit" is really arbitrary: one must say what is to be small.

*Source: K. Pearson, "On Lines and Planes of Closest Fit to Systems of Points in Space", Philosophical Magazine, series 6, volume 2, 1901, pages 559 to 572.*

**A map of Europe without a map.** In 2008 John Novembre and his colleagues looked at 1,387 people from Europe. For each of them they had nearly two hundred thousand places in the genes. That is a table with 1,387 rows and 197,146 columns. They drew the scores of the first two principal directions and turned the drawing a little. It looked like a map of Europe. People from the same region stood together, and one could find the peninsula of Spain and Portugal, and Italy. The method had not been told anything about countries. Two directions had kept something that a great many features had in common.

*Source: J. Novembre and others, "Genes mirror geography within Europe", Nature 456, 2008, pages 98 to 101.*
