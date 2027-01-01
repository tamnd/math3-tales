---
title: The Buyer Pays for Squares
form: 2
quote: "Those who guess too high and those who guess too low, my dear, pay me the same."
by: "The buyer with the hat, to the cat on the wall"
---

The man in the hat laid down his contract. In autumn he would draw one of the twenty tags, and the gardener would name the soil of the tree. Then one looks at the card for the number of baskets that was forecast. For this the buyer pays $20$ coins, but he takes off the square of the miss. If the card says $4$ and the tree gives $6$, he takes off $4$. If the tree gives $9$, he takes off $25$, and one has to give him five coins of one's own.

He allowed only one card for the whole hotel. Within a quarter of an hour five were lying on the wall. Oliver had written $4$ three times, because the mean of all trees is $4$ and he had had enough of thinking. The cook believed that one should give sand a chance and praise the loam. The buyer himself had a card from the next valley. The gardener thought that his clay was better than people said. And the weaver had her means.

![Figure 1. Five cards for one contract. Which card would you hand in, and could a sixth one be better?](figs/01-en.svg)

There are more cards than one can try. How can anybody say that no better one exists?

## One soil at a time

As before, we believe the gardener's book, and each tag has the chance $1/20$. So a card can be tried on last year's trees. Alice began with the loam, whose trees gave $5$, $6$, $7$, $8$ and $9$ baskets. If the card says $8$, the misses are $3$, $2$, $1$, $0$ and $1$ baskets, the squares add up to $9+4+1+0+1=15$, and the mean is $3$. She did the same with other numbers.

| Guess for the loam | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|
| Mean square of the miss | 6 | 3 | 2 | 3 | 6 |

The smallest number stands under the $7$, the mean of the loam. The others are larger by $1$ or by $4$, and these are the squares of the distance from $7$.

![Figure 2. The mean square of the miss for each guess on the loam. Even the best guess leaves something to pay.](figs/02-en.svg)

This is the calculation of the last tale once more. From the guess $c$ one goes to the mean of the soil and from there to the tree. When one squares and adds up over the five trees, the cross products cancel. What stays is

$$\text{mean square}=2+(7-c)^2$$

The $2$ is the variance inside the loam. Nobody can guess it away. The second part is $0$ only if $c$ is $7$, and otherwise it is above $0$. So this one line speaks about all numbers $c$ at once, also about $6.9$ and $100$.

The same holds for the sand with $2$ and for the clay with $5$. A card has a free line for each soil, and no line disturbs another. If each line is the best for its soil, the card is the best card. It is the weaver's.

## What a wrong card costs

Now one can also say how much too expensive the others are. Oliver's card costs $5.5$ on average, since that is the variance of all twenty trees. The best card costs $1$, the mean of the variances inside. The difference, $4.5$, is the mean square of the distance between the two cards themselves: on the sand they lie $2$ apart, on the clay $1$, on the loam $3$, and $\tfrac12\cdot4+\tfrac14\cdot1+\tfrac14\cdot9=4.5$.

| Card | Distances from 2, 5, 7 | Mean square of the distance | Mean deduction |
|---|---|---:|---:|
| Oliver: 4, 4, 4 | 2, 1, 3 | 4.5 | 5.5 |
| the cook: 3, 5, 8 | 1, 0, 1 | 0.75 | 1.75 |
| the buyer: 1, 6, 9 | 1, 1, 2 | 1.75 | 2.75 |
| the gardener: 2, 6, 7 | 0, 1, 0 | 0.25 | 1.25 |
| the weaver: 2, 5, 7 | 0, 0, 0 | 0 | 1 |

In each line the last number is the one before it plus $1$. Write $g$ for the weaver's rule and $h$ for any other rule that sees only the soil. Then

$$E[(Y-h(X))^2]=E[(Y-g(X))^2]+E[(g(X)-h(X))^2]$$

![Figure 3. Each card pays the same 1. What comes on top depends on how far the card is from the best one.](figs/03-en.svg)

This is the sense in which the conditional expectation is the best guess. No rule that sees only $X$ has a smaller mean square of the miss.

## The shadow

A sum of squares, and a line without cross products. Alice knew that from triangles. There the squares of the two short sides add up to the square of the long one, and the reason is a right angle. Where is the right angle in an orchard?

Take an orchard so small that one can draw it. Two trees stand on sand and give $1$ and $3$ baskets, one stands on clay and gives $4$. Write the three numbers as a list, $(1,3,4)$. A list of three numbers is a point in space. A card also makes a list, but not every list. It cannot tell the two sand trees apart, so it says the same number twice, $(a,a,b)$. All these points together fill a plane, and the point of the trees lies off it.

The mean square of the miss is the square of the distance between the two points, divided by three. So the best card is the point of the plane that lies nearest to the trees. Think of the plane as a floor, and of a lamp that shines straight down on it. The trees hang in the air, and their shadow lies right below them. From any other card one can go along the floor to the shadow and then straight up. These two ways meet at a right angle, so the direct way is the long side of a right triangle, and it is longer than the climb alone. The nearest point is the shadow. Here it must be $(2,2,4)$, the means of the two soils.

![Figure 4. The plane of the cards, drawn as a floor. Each crossing is a card with whole numbers. Beside the three ways stand the squares of their lengths.](figs/04-en.svg)

Do the numbers agree? Take the other card $(1,1,5)$. Its square distance from the trees is $0+4+1=5$. From the shadow to the trees it is $1+1+0=2$, from the card to the shadow $1+1+1=3$. And $5=2+3$, as Pythagoras wants it.

That is no accident of this card. The climb is $(1,3,4)-(2,2,4)=(-1,1,0)$, the misses of the three trees. A way along the floor has the form $(s,s,t)$, since the two sand trees always get the same number. If one adds the two ways and squares, the cross products are $-s+s+0=0$. So "the misses inside each soil cancel" and "the climb stands at a right angle to the floor" are the same sentence.

With twenty trees nobody can draw it any more, but one calculates in the same way. The book is one list with twenty places. The cards are lists too, but with only three free numbers, one for each soil. The shadow of the book on them is the card $2$, $5$, $7$.

Oliver has only one free number, the same for all trees. The nearest of these cards is $4$, $4$, $4$. The book, the weaver's card and Oliver's card are the corners of a right triangle.

![Figure 5. Pythagoras in the orchard. Beside the sides stand the mean squares, for the long side 5.5 and for the short ones 4.5 and 1.](figs/05-en.svg)

That is the $5.5=4.5+1$ of the last tale. And if one throws the shadow of the book first on all the cards and then from there on Oliver's, one arrives at the same $4$ as with one throw. This is the tower rule of the third tale.

The straight line that Chapter 7 laid through a cloud of points fits in here as well. If $X$ is a number and one allows only rules of the form $a+bX$, the nearest of them is that line. The conditional expectation is the nearest of all rules, straight or bent. So it lies nearer than the line, or just as near.

## Best at what?

The buyer nodded and asked two more questions. Does the weaver's card always win? In a single autumn it need not. If he draws the loam tree with nine baskets, his own card with the $9$ is perfect. The weaver's card is best for the mean over all draws.

And what if he takes off the size of the miss and not its square? Suppose three trees on one soil gave $1$, $1$ and $10$ baskets. The mean is $4$, and the squares of its misses add up to $9+9+36=54$. The guess $1$, the middle one of the three numbers, gets $0+0+81=81$. For squares the $4$ is better. But the sizes of the misses add up to $3+3+6=12$ for the $4$ and only to $0+0+9=9$ for the $1$.

![Figure 6. Three trees, two guesses, two ways to pay. The way of paying decides which guess is better.](figs/06-en.svg)

So "best" belongs to the square. Whoever pays for sizes should ask for the number in the middle, the median. A guess that moves up from the middle comes nearer to the trees above it, but it leaves at least as many trees behind. The buyer had a reason for his squares. For ten misses of one basket he takes off $10$ coins, since he can live with them. For one miss of ten baskets he takes off $100$, since on that day his cart comes home empty.

There is one more thing that the weaver's card does not promise. Somebody who knows the tree beside the well can write a line of its own for it and lose less. He sees more than the soil, and he has one more free number.

A telephone that cleans the noise out of a call looks for this shadow too. It knows only what the microphone has heard, voice and street together. Of all rules that turn this into a voice, the one with the smallest mean square of the miss is a conditional expectation. A real telephone only comes near to it.

## The road so far

![Figure 7. From five cards on a wall to a right angle.](figs/07-en.svg)

::: {.verse}
**The Shadow**

| The twenty trees are up in space,
| One point, and out of reach.
| The cards below it have their place,
| One point of floor for each.
|
| The lamp above it throws its light,
| The shadow marks the floor.
| The card right there pays for the height,
| And it pays nothing more.
|
| A card that lies some steps away
| Pays for this height as well,
| And squares the steps it has to pay
| From where the shadow fell.
:::

The buyer signed for the weaver's card. On the way out he drank from the tap of the rain barrel behind the shed. The barrel has a lid, and only its upper half has a window of glass. "Today I can see the water", he said, "and on other days I see that I cannot see it. What does your card say then?" There were no soils here to give a row to, and a slice did not seem to fit either.

## The mathematical secret

> **Best prediction.** Let $E[Y^2]<\infty$ and $g(X)=E[Y\mid X]$. For each rule $h$ with $E[h(X)^2]<\infty$
> $$E[(Y-h(X))^2]=E[(Y-g(X))^2]+E[(g(X)-h(X))^2]$$
> So $g(X)$ has the smallest mean square of the miss, and any other rule with the same mean square agrees with it with the chance $1$.
>
> **Right angle.** For each such rule $h$
> $$E[(Y-g(X))\,h(X)]=0$$

Here $E[UV]$ plays the part that the product of two lists played for the trees. Two random variables stand at a right angle if $E[UV]=0$, and $E[U^2]$ is the square of a length. The second line follows from the third tale. Once $X$ is known, $h(X)$ is a fixed number and may be taken out, and the mean of $Y-g(X)$ is $0$. The first line is the square of $(Y-g(X))+(g(X)-h(X))$. In its cross product stands the rule $g-h$, and so it is $0$ by the second line. Nothing here needs a table. It holds for densities as well, where a rule has infinitely many free numbers.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Square of the miss | 20 coins minus the square | Makes "best" a question that can be decided |
| One soil | A curve with its bottom at 7 | The mean is the best single number |
| The extra price | 1, and the distance of the cards on top | How much a wrong rule costs |
| The shadow | A lamp over the plane of the cards | The best guess is the nearest point |
| Right angle | The climb $(-1,1,0)$ | How to test that a guess is the best |
| Another way to pay | 1, 1 and 10 | With sizes the middle number wins |

## Think about it

1. Three trees on one soil gave $2$, $4$ and $9$ baskets. What is the best guess for squares, and what is the mean square of the miss? What is it for the guess $6$? Use the first result.
2. In the small orchard with the list $(1,3,4)$ somebody forgets the soils and allows only cards $(a,a,a)$. Where is the shadow now? Test the right angle.
3. A forecaster knows the temperature of today and guesses the one of tomorrow with the best rule. His neighbour knows today's temperature and today's wind. Can the neighbour's best rule be worse?

::: {.answers}
**Answers.** 1. The mean is $5$, and the squares $9$, $1$ and $16$ have the mean $26/3\approx8.67$. The guess $6$ lies $1$ from the mean, so its mean square is $26/3+1=29/3\approx9.67$. 2. The shadow is the mean of all, $8/3$ in each place. The climb is $(-\tfrac53,\tfrac13,\tfrac43)$, a way along these cards has the form $(s,s,s)$, and the products add up to $s\,(-\tfrac53+\tfrac13+\tfrac43)=0$. 3. Not if one measures by the mean square. The neighbour may simply forget the wind, so each rule of the forecaster is one of his rules too. On a single day he can still be further off.
:::

## History notes

**A rule that repairs guesses.** In 1945 the young mathematician David Blackwell heard a talk by the statistician Abe Girshick about tests that may stop early, and from then on statistics did not let him go. Two years later he published a paper with "Conditional Expectation" in its title. One of its ideas works like the gardener's sharing out. If somebody has a guess that hangs on unimportant accidents, one replaces it by its conditional expectation, given the part of the data that matters. The mean square of the error does not become larger. C. R. Rao had come to it as well, in a paper of 1945, and Kolmogorov too is named with it. In many textbooks it is called the Rao-Blackwell theorem.

*Source: MacTutor History of Mathematics Archive, "David Blackwell"; D. Blackwell, "Conditional Expectation and Unbiased Sequential Estimation", Annals of Mathematical Statistics 18 (1947); Encyclopedia of Mathematics, "Rao-Blackwell-Kolmogorov theorem".*
