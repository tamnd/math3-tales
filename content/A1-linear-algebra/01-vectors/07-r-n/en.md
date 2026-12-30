---
title: The Creature with a Hundred Dimensions
form: 2
quote: "Found behind the sofa: one button, half a biscuit, one cat. Fourth dimensions: none."
by: "The lost-property book of the professor's house"
---

Oliver had looked for the fourth dimension since supper, and he had already searched behind the sofa. Three numbers say where a thing is in a room: forwards, sideways and up. So a fourth number, he thought, must be a fourth way to go, and somebody had put it where one does not dust. He came out with a button, half a biscuit and the cat.

He had a reason to hurry. Professor Abel had shaken hands that morning with a creature from a hundred dimensions, and it was still in the house. The professor had a sheet with its hundred numbers, and Alice read them aloud by the fire. Number 1 was 138, its height in centimetres. Number 2 was 34, its shoe size. Number 3 was 4, the pieces of cake at tea. Number 4 was 1, the tables overturned this week. Number 5 was 26, the teeth. Oliver turned slowly to the mirror over the fireplace.

![Figure 1. The search behind the sofa, and the sheet with the hundred numbers.](figs/01-en.svg)

::: {.verse}
**Behind the Sofa**

| He looked for the fourth one with lantern and broom,
|     Behind and below and between.
| He found there the dustiest cat in the room,
|     And half of a biscuit, once clean.
|
| He pointed up high and he pointed down low,
|     To left and to right and ahead.
| "There's no other way for a finger to go,
|     So where is the fourth one?" he said.
|
| It is not in the corner, it's not in the hall,
|     It's not where the spiders have spun.
| It's only a number, the next of them all,
|     That you write when the third one is done.
:::

So the creature was Oliver. But if nobody can point in the fourth direction, what is it good for? And can one add, measure and compare arrows that nobody can draw?

## A list with n places

Alice took an apple from the bowl and described it with five numbers:

| | Weight in g | Width in cm | Sugar in g | Sourness, 0 to 10 | Redness, 0 to 100 |
|---|---:|---:|---:|---:|---:|
| The apple | 150 | 7 | 12 | 3 | 80 |

This is the list $(150,7,12,3,80)$. The set of all lists of $n$ real numbers in a fixed order is called $\mathbb R^n$, and $n$ is its **dimension**. The apple as we have described it is one point in $\mathbb R^5$. A sheet of paper is $\mathbb R^2$ and a room is $\mathbb R^3$, because there two or three numbers are enough to say where a point is.

So the dimension only counts how many numbers a list has. In $\mathbb R^3$ of the room the three numbers are three ways to go. But the fourth number of the apple is its sourness, and nobody points at sourness with a finger. Oliver had looked all over the room for the fourth number, and it stood in the fourth column of a table.

A small photograph with 100 rows of 100 dots, in black and white, gives a number for the brightness of each dot. That is one vector in $\mathbb R^{10{,}000}$. The only condition is that all agree on the order of the dots.

The same list can be called a point or a vector. We say point when it tells where something is, and vector when we add it, multiply it or use it as a move.

![Figure 2. A picture of the cat with 8 rows of 8 dots is a list of 64 numbers.](figs/02-en.svg)

"On the river each list was an arrow," said Alice. "The arrow was our first picture of a vector. The list goes on where the picture stops."

## The shopping lists

A list may be long, but does one calculate with it as with an arrow? The professor had his shopping lists for three days. Each is a vector in $\mathbb R^4$, and the order is always apples, loaves, cheeses, bottles of milk:

| | Apples | Loaves | Cheeses | Milk | Cost |
|---|---:|---:|---:|---:|---:|
| Price of one | 0.50 | 2 | 4.50 | 1.25 | |
| Monday | 4 | 1 | 2 | 3 | 16.75 |
| Tuesday | 6 | 0 | 1 | 2 | 10.00 |
| Wednesday | 3 | 2 | 2 | 5 | 20.75 |
| Three days | 13 | 3 | 5 | 10 | 47.50 |

One adds two lists entry by entry, and one takes a multiple by multiplying each entry. This is the same rule as for an arrow with two entries. The **dot product** also stays: multiply the entries in the same places and add everything. The price list with Monday's list gives

$$0.50\cdot4+2\cdot1+4.50\cdot2+1.25\cdot3=16.75$$

That is the bill for Monday. So a dot product is not only something about right angles. Each entry of one list says how much the same entry of the other list counts.

The three bills together are $16.75+10+20.75=47.50$. If one adds the lists first and then calculates the bill, one gets 47.50 as well. This is no accident. In each place stands the price times a sum of three numbers, and there one may multiply out as one always could. In the same way each old rule of adding, of multiples and of the dot product comes along to $\mathbb R^n$. Its proof looks at one entry after another and uses only rules for numbers. It never asks how many entries there are.

![Figure 3. Three lists are added, place by place.](figs/03-en.svg)

## Length and angle without a picture

In the plane, the length of an arrow comes from Pythagoras. In a room one uses Pythagoras twice: first for the diagonal of the floor, then for this diagonal and the height. For four numbers nobody can draw the next triangle. So one takes the same rule and calls the result the **length**:

$$\|\mathbf x\|=\sqrt{x_1^2+x_2^2+\dots+x_n^2}$$

The arrow $(1,1,1,1)$ has the length $\sqrt4=2$. The distance between two lists is the length of their difference.

The **angle** comes from the dot product, as in the plane:

$$\cos\theta=\frac{\mathbf x\cdot\mathbf y}{\|\mathbf x\|\,\|\mathbf y\|}$$

Neither list may be $\mathbf 0$, for one cannot divide by 0. And there is one more care to take. A cosine is never larger than 1 and never smaller than −1, and nobody has promised this for our fraction when the lists have four numbers or a hundred. But the inequality of Cauchy and Schwarz promises it, $|\mathbf x\cdot\mathbf y|\le\|\mathbf x\|\,\|\mathbf y\|$.

Let us see it with Monday, $\mathbf x=(4,1,2,3)$, and Wednesday, $\mathbf y=(3,2,2,5)$. The squares of their lengths are 30 and 42, and their dot product is 33. As with the rope and its shadow, we take from $\mathbf x$ its shadow on $\mathbf y$. The shadow is $t\,\mathbf y$ with $t=\frac{33}{42}$, and the rest is $\mathbf x-t\,\mathbf y$. We multiply out the dot product of this rest with itself:

$$30-2t\cdot33+t^2\cdot42=30-2\cdot\frac{33^2}{42}+\frac{33^2}{42}=30-\frac{33^2}{42}\approx4.07$$

This is the square of a length. A sum of squares is never negative, so $\frac{33^2}{42}$ cannot be larger than 30, and $33^2$ cannot be larger than $30\cdot42$. Indeed, $1089$ is less than $1260$.

With letters it is the same line. For $\mathbf y\neq\mathbf 0$ we take $t=\frac{\mathbf x\cdot\mathbf y}{\|\mathbf y\|^2}$, and

$$0\le\|\mathbf x\|^2-2t\,(\mathbf x\cdot\mathbf y)+t^2\|\mathbf y\|^2=\|\mathbf x\|^2-\frac{(\mathbf x\cdot\mathbf y)^2}{\|\mathbf y\|^2}$$

So $(\mathbf x\cdot\mathbf y)^2$ is never larger than $\|\mathbf x\|^2\|\mathbf y\|^2$, and the roots of both sides give the inequality. If $\mathbf y=\mathbf 0$, both sides are 0. At no step did it matter how many numbers a list has, so the inequality holds in each $\mathbb R^n$.

Now Monday and Wednesday have an angle. Its cosine is $33/\sqrt{30\cdot42}\approx0.93$, and the angle is about 22°. A small angle says that the two days have nearly the same mixture, even if one basket is larger. The baskets $(4,0,2,0)$ and $(0,1,0,3)$ have nothing in common. Their dot product is 0, and they are orthogonal.

If neither of two lists is a multiple of the other, their mixtures make a plane, as the two lamps did, and their sum is one of the mixtures. In this plane one measures as on paper. So one can still draw two arrows and their angle, however many numbers they have:

![Figure 4. Monday and Wednesday, drawn in the plane that contains both.](figs/04-en.svg)

But one must not trust the picture for everything. In a square the diagonal makes an angle of 45° with a side. In $\mathbb R^4$ the diagonal $(1,1,1,1)$ has the length 2. Its dot product with the edge $(1,0,0,0)$ is 1, so the cosine is $\tfrac12$ and the angle is 60°. In $\mathbb R^{100}$ the diagonal has the length 10, the cosine is $\tfrac1{10}$, and the angle is about 84°. The square of the diagonal is 100 there, and each of the hundred edges gives only 1 of it. So a single edge has little to do with the diagonal, and the angle between them is nearly a right one.

![Figure 5. The diagonal and one edge in 2, 3, 4 and 100 dimensions. The number at the tip is the length of the diagonal if the edge is 1, and the last diagonal is cut short.](figs/05-en.svg)

## What is near?

Oliver wanted to know now which fruit in the bowl was most like his apple. Alice described two more fruits and calculated the distances:

| | List | Distance from the apple | With the weight in kilograms |
|---|---|---:|---:|
| The apple | $(150,7,12,3,80)$ | 0 | 0 |
| Another apple | $(220,8,12,3,75)$ | 70 | 5 |
| A lemon | $(150,6,3,9,20)$ | 61 | 61 |

In grams, the lemon is nearer to the apple than the other apple is. Oliver bit into the lemon, to be sure, and for a while he said nothing. The calculation was right. But 70 grams more weight counted in it as much as 70 steps of redness. In kilograms the same weight counts only 0.07, and then the other apple is nearest.

![Figure 6. The same three fruits with two units for the weight.](figs/06-en.svg)

A distance between lists depends on the units. Before one compares, one must decide how much each entry should count. Then the distance is useful. In this way a computer finds pictures, songs and texts that are like one another: each is a long list, and the computer looks for lists with a small distance or a small angle.

## All baskets that cost 10

Which baskets cost exactly 10? We look for the lists $\mathbf x$ in $\mathbb R^4$ with

$$0.50\,x_1+2\,x_2+4.50\,x_3+1.25\,x_4=10$$

Tuesday's basket is one of them, and five loaves are another. In $\mathbb R^2$ one such equation gives a line, and in $\mathbb R^3$ a plane. In $\mathbb R^n$ the set is called a **hyperplane**. The price list is its normal, for if two baskets cost the same, their difference costs 0, and so it is orthogonal to the prices. The hyperplane also contains lists with negative numbers. They fit the equation, but nobody can carry them home in a basket.

## What stays at home

One thing does not come along. The cross product takes two arrows of $\mathbb R^3$ that are not parallel, and gives one that is at right angles to both. In $\mathbb R^3$ all the arrows at right angles to both lie on one line. The area of the mat and the right hand then choose one of them. In $\mathbb R^4$ the arrows $(0,0,1,0)$ and $(0,0,0,1)$ are both at right angles to $(1,0,0,0)$ and to $(0,1,0,0)$, and so are all their mixtures. They fill a whole plane, and nothing says which of them the product should be.

## The road so far

![Figure 7. From a list to a hyperplane.](figs/07-en.svg)

The cat had gone back behind the sofa. Alice wrote on the back of the sheet with the hundred numbers:

::: {.verse}
**What Comes Along**

| A list may be long as a train in the night,
|     With a hundred small wagons or more.
| You add it by wagons, and it comes out right
|     As it did when the wagons were four.
|
| You square all the numbers, you add, and you find
|     The length, with a root at the end.
| The dot and the angle have not stayed behind,
|     However far wagons extend.
|
| The cross product only, which knew what to do
|     When three was the number of ways,
| Finds too many arrows stand upright on two,
|     And so in its own room it stays.
|
| But look at the units before you compare.
|     In grams, said the numbers, and then
| The lemon was near. When the kilos were there,
|     The lemon went far off again.
:::

Professor Abel shook hands with the creature once more, and the creature had still a little lemon on its fingers. Then he asked them to come to the attic in the morning. There were three lamps, an ant and a torch, and all that they had learned about arrows could be tried there with one's own hands. Was all of it true?

## The mathematical secret

> **The space** $\mathbb R^n$ is the set of all lists $\mathbf x=(x_1,\dots,x_n)$ of $n$ real numbers. Its **dimension** is $n$.
>
> **Sum, multiple and dot product:** $\mathbf x+\mathbf y=(x_1+y_1,\dots,x_n+y_n)$, $c\,\mathbf x=(cx_1,\dots,cx_n)$ and $\mathbf x\cdot\mathbf y=x_1y_1+\dots+x_ny_n$. They have the same rules as in the plane.
>
> **Length, distance and angle:** $\|\mathbf x\|=\sqrt{\mathbf x\cdot\mathbf x}$, the distance is $\|\mathbf x-\mathbf y\|$, and $\cos\theta=\dfrac{\mathbf x\cdot\mathbf y}{\|\mathbf x\|\,\|\mathbf y\|}$ for $\mathbf x\neq\mathbf 0$ and $\mathbf y\neq\mathbf 0$. This is allowed because of the **Cauchy-Schwarz inequality** $|\mathbf x\cdot\mathbf y|\le\|\mathbf x\|\,\|\mathbf y\|$.
>
> **Hyperplane:** all $\mathbf x$ in $\mathbb R^n$ with $\mathbf n\cdot\mathbf x=d$, where the normal $\mathbf n$ is not $\mathbf 0$.
>
> **The cross product** of two vectors, as we know it, belongs to $\mathbb R^3$.

The letter $n$ stands for any whole number from 1 up. The three dots mean "and so on up to the last one". The thin $n$ is a number, and the thick $\mathbf n$ is a vector, the normal.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\mathbb R^n$ | A train with n wagons | Describe an apple, a photograph or a person as one vector |
| Dimension | How many numbers are on the list | Know that it is not a place in the room |
| Dot product | A price list and a shopping list | Calculate a bill, or let entries count differently |
| Length and angle | Pythagoras with more squares | Compare two lists |
| Units | The lemon in grams and in kilograms | Decide first how much each entry counts |
| Hyperplane | All baskets that cost 10 | See one equation as a set with a normal |

## Think about it

1. A weather station writes down temperature, wind, rain and air pressure once in every hour of the day. In which $\mathbb R^n$ is the list of one whole day?
2. Two shopping lists have the angle 0°. What do they have in common, and in what may they differ?
3. How far is $(1,2,3,4)$ from $(1,2,3,9)$? Why can one see the answer without a root?

::: {.answers}
**Answers.** 1. There are 4 numbers in each of 24 hours, so 96 numbers. The list is in $\mathbb R^{96}$, if the order is fixed. 2. One list is a positive multiple of the other. The mixture of goods is the same, but one basket may be larger, for example twice as large. 3. The distance is 5. The lists differ only in the last place, and the root of $5^2$ is 5.
:::

## History notes

**The baby with 30,976 numbers.** In 1957 Russell Kirsch and his colleagues at the National Bureau of Standards in the United States put a photograph into a computer. It showed Kirsch's son Walden, who was three months old. A machine with a turning drum read the picture dot after dot. There were 176 dots along each side, together $176\cdot176=30{,}976$. For the computer it was a list, and so the baby was one vector in a space with 30,976 dimensions.

*Source: National Institute of Standards and Technology, Fiftieth Anniversary of First Digital Image Marked, 2007.*

**A list for somebody far away.** On 16 November 1974 the radio telescope at Arecibo sent a message towards a crowd of stars about 25,000 light-years away. It was one list with 1,679 entries, and each entry was 0 or 1. Whoever receives it has only the order. But $1{,}679=23\cdot73$, and both are prime numbers. So there are not many ways to lay the list out as a rectangle, and in rows of 23 it is a picture with a small human being in it. In this way a picture was sent as a list, and whoever finds the 23 can put it together again.

*Source: Cornell Chronicle, 12 November 1999, on the Arecibo message.*
