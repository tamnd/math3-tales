---
title: The Cat on the Blue Lamp
form: 2
quote: "Violet is closed until I wake up."
by: "Euclid, the professor's cat"
---

Alice owned forty-one jars of paint, but not one of them held the colour of last evening's sky. She had tried to mix it. The result looked like soup. So on the next night, when Professor Abel said that he could make this colour with three lamps and no paint at all, she was the first on the stairs to the attic.

The attic was the darkest room in the house. On a table stood a red lamp, a green lamp and a blue lamp, and all three shone on the same white sheet. Each lamp had a dial with the marks 0 to 10. At 0 the lamp was dark. At 10 it gave its full light, and at 5 it gave half of that. "How many colours are there in three lamps?" asked the professor.

![Figure 1. Three lamps, three dials and one white sheet. Where two lights fall on the same place, they add.](figs/01-en.svg)

Oliver had counted already. A lamp can be on or off, and with three lamps that gives $2\cdot2\cdot2=8$ colours, if one counts the dark as a colour. He wrote the number 8 on a piece of paper and folded it, so that he could show it later.

## A recipe with three numbers

Light is easy to write down as a list. The first entry says how much red light reaches the sheet, the second how much green light, and the third how much blue light. One mark on a dial gives one unit. So the three lamps are three vectors in $\mathbb R^3$, the lists with three numbers:

$$\mathbf r=(1,0,0),\qquad \mathbf g=(0,1,0),\qquad \mathbf b=(0,0,1)$$

To turn a dial is to multiply its lamp by a number. To let all lamps shine on one sheet is to add. Alice turned the red dial to 7, the green dial to 3 and the blue dial to 9, and there was last evening's sky:

$$7\mathbf r+3\mathbf g+9\mathbf b=(7,\ 3,\ 9)$$

Such a sum of multiples is called a **linear combination** of the vectors. The numbers in front, here $7$, $3$ and $9$, are the **weights**. One may think of a recipe. The vectors are the things in the cupboard, and the weights say how much to take of each. A weight may also be 0, if we do not want that lamp.

| Colour | Red dial | Green dial | Blue dial | Light on the sheet |
|---|---:|---:|---:|---|
| Yellow | 10 | 10 | 0 | $(10,10,0)$ |
| Orange | 10 | 4 | 0 | $(10,4,0)$ |
| Violet | 5 | 0 | 9 | $(5,0,9)$ |
| The sky last evening | 7 | 3 | 9 | $(7,3,9)$ |
| White | 10 | 10 | 10 | $(10,10,10)$ |
| Dark | 0 | 0 | 0 | $(0,0,0)$ |

![Figure 2. The recipe for the evening sky. Each dial has its own weight.](figs/02-en.svg)

Oliver unfolded his paper and looked at the 8. With whole marks only, each dial has 11 positions, and that gives $11\cdot11\cdot11=1331$ recipes. Between two marks there is always one more position. He put the paper in his pocket.

A person who mixes paint will not trust this table, for red paint and green paint do not make yellow. Lamps add light to a dark sheet. Paint takes light away from a white one. Alice's soup came from there, and in this tale we add only light.

## Euclid goes to bed

At nine o'clock the door opened a little, and Euclid came in. Euclid was the professor's cat. He was black, and he was not interested in colours. But lamps are warm.

::: {.verse}
**No Room for Violet**

| Old Euclid climbed the attic stair
|     To see what could be seen.
| He passed the red without a stare
|     And did not like the green.
|
| But blue was warm, and blue was wide,
|     And blue had room to spare.
| He turned three times, lay on his side,
|     And spent the evening there.
|
| So if you need a violet light
|     To make a picture bloom,
| Make sure, before you start at night,
|     No cat is in the room.
:::

Nobody in that house has ever moved Euclid, so the blue lamp was lost for the evening. The professor looked into the box and found one more lamp. It was yellow, and one mark on its dial gave $\mathbf y=(1,1,0)$. Oliver was content. There had been three lamps before, and there were three lamps now.

Alice wanted violet, $(5,0,9)$. She turned all three dials for a quarter of an hour. The sheet became orange, lemon yellow, and green like an apple, but it never became violet. The list shows the reason. Whatever the three weights $x$, $y$ and $z$ are, the sum is

$$x\,(1,0,0)+y\,(0,1,0)+z\,(1,1,0)=(x+z,\ y+z,\ 0)$$

The third entry is always 0. None of the three lamps has any blue, so no recipe can have any blue.

![Figure 3. The cat lies on the blue lamp. The yellow lamp takes its place, but the blue entry of each mixture stays 0.](figs/03-en.svg)

It was even worse, for the yellow lamp brought nothing new at all. It is itself a mixture of the other two: $\mathbf y=\mathbf r+\mathbf g$. If the dials had no end, the red lamp and the green lamp could do alone whatever the three can do together. With dials that stop at 10, yellow still brings no new colour. It only makes an old one brighter: $10\mathbf r+10\mathbf y=(20,10,0)$, and red alone cannot give 20. For example, $6\mathbf r+0\mathbf g+4\mathbf y$ and $10\mathbf r+4\mathbf g$ are two recipes for the same orange, $(10,4,0)$.

If one vector of a group is a linear combination of the others, the group is **linearly dependent**. The vector that is a mixture of the others can then go home, and no mixture is lost. But it must be the right one. In the group red, green, yellow and blue, yellow may go. If blue went, violet would go with it. If no vector is a combination of the others, the group is **linearly independent**, and each vector is needed. Red, green and blue are independent. Every mixture of red and green has 0 in the third place, so it is never blue, and the other two cases go in the same way.

![Figure 4. Three vectors in space. Yellow lies in the plane of red and green, and blue points out of it.](figs/04-en.svg)

Figure 4 shows the same thing with arrows. All mixtures of red and green lie in one plane. The yellow arrow lies in this plane too. Only the blue arrow leaves it.

## Two arrows on paper

The attic now smelled of warm cat, so they went on at the kitchen table. Alice drew two arrows on squared paper, $\mathbf u=(2,1)$ and $\mathbf v=(1,3)$. Can we come to any place on the paper if we walk only along these two, forwards or backwards? Oliver chose a place, $(8,9)$, because it looked difficult.

Alice drew the net of Figure 5 and counted. From the origin it was 3 steps of the first arrow and then 2 steps of the second:

$$3\mathbf u+2\mathbf v=(6,3)+(2,6)=(8,9)$$

![Figure 5. The two arrows make a leaning net over the paper. Three steps of u and two steps of v lead to (8, 9).](figs/05-en.svg)

Two arrows are called **parallel** if they lie on one line or on two parallel lines, no matter whether they point the same way or opposite ways. The arrows $\mathbf u$ and $\mathbf v$ are not parallel, and so it was not luck that this place could be reached. Start at any place on the paper and walk along the direction of $\mathbf v$, forwards or backwards. The line through $\mathbf u$ is not parallel to your way, so somewhere you must cross it. From $(8,9)$ in Figure 5 you go two steps back and cross it at $(6,3)$. The way from the origin to this crossing is a multiple of $\mathbf u$. The rest of the way is a multiple of $\mathbf v$. This works for all places, and so two arrows are enough for the whole sheet. How one finds the two weights by calculation is a question for the next chapter.

Arrows allow more than lamps do. A weight may be negative, and then we walk backwards. A lamp that gives $-2$ marks of red light has not been built.

But the reason had a condition in it: the two arrows must not be parallel. Oliver took $(1,2)$ and $(2,4)$. The second is only twice the first, so $y$ steps of it are $2y$ steps of the first, and each mixture $x\,(1,2)+y\,(2,4)$ is equal to $(x+2y)\,(1,2)$. We walk up and down one line, and the rest of the sheet stays empty.

![Figure 6. Two arrows on one line reach only that line. The place (4, 3) cannot be reached.](figs/06-en.svg)

## The span

The set of all linear combinations of some vectors, with all possible weights, is called their **span**. It answers the question where one can get to:

| We have | The span is |
|---|---|
| Only the zero vector | One point, $\mathbf 0$ |
| One arrow that is not $\mathbf 0$ | The line through $\mathbf 0$ along this arrow |
| Two arrows on one line through $\mathbf 0$ | The same line, and nothing more |
| Two arrows that are not parallel | The whole plane through $\mathbf 0$ and both arrows |
| A third arrow in this plane, like yellow | The same plane |
| A third arrow out of this plane, like blue | The whole space $\mathbb R^3$ |

The zero vector is in every span, because all weights may be 0. A line that does not go through the origin is therefore not a span of anything. The last row is true for the same reason as before. Start at any place in space and walk along the direction of the third arrow, forwards or backwards. It is not parallel to the plane, so somewhere you must meet the plane, and in the plane two arrows are enough.

So the number of vectors alone does not tell us how far we can get. We must ask of each new vector whether the old ones could make it already.

People mix in this way wherever things can be added:

| Who mixes | The vectors | The weights |
|---|---|---|
| A screen | A small red, green and blue light in each dot | How brightly each one shines |
| A farmer | What one kilogram of oats, hay or maize contains | How many kilograms of each |
| An organ | The tones of the single pipes | How loud each pipe sounds |

And how many colours are there in three lamps? There are as many as there are lists of three numbers from 0 to 10, and this has no end. With whole numbers there are 1,331. But if a cat lies on the blue lamp, there are only the lists that end with 0.

## The road so far

![Figure 7. From three dials to the span.](figs/07-en.svg)

At bedtime Euclid was still asleep on the blue lamp. Alice wrote her poem beside him, by the light of the yellow one:

::: {.verse}
**How Far a Few Arrows Go**

| One arrow, made both long and short,
|     Will draw a single line.
| Two arrows of a different sort
|     Fill all this page of mine.
|
| But if the second runs along
|     The line the first one drew,
| However long, however strong,
|     It brings you nothing new.
|
| So if a lamp can only show
|     What others showed before,
| You may just leave it there and go:
|     It opens no new door.
:::

From the attic window they could see down into the lane. An apple cart stood there with one wheel in a rut. The owner pulled at it, his horse pulled at it, and they did not pull in the same direction. Alice could add their two arrows now. But she wanted to know something else. How much of each pull goes along the road, where the cart has to go?

## The mathematical secret

> Let $\mathbf v_1,\ldots,\mathbf v_k$ be vectors with the same number of entries.
>
> **Linear combination:** a vector $c_1\mathbf v_1+c_2\mathbf v_2+\cdots+c_k\mathbf v_k$. The real numbers $c_1,\ldots,c_k$ are the **weights**.
>
> **Span:** the set of all linear combinations of $\mathbf v_1,\ldots,\mathbf v_k$. It always contains $\mathbf 0$.
>
> **Linearly dependent:** one of the vectors is a linear combination of the others, or the only vector is $\mathbf 0$. If this is not so, the vectors are **linearly independent**.
>
> In $\mathbb R^2$, two vectors span the whole plane exactly when neither is a multiple of the other.

The small numbers under the letters only count: $\mathbf v_1$ is the first vector and $c_1$ is its weight. The letter $k$ says how many vectors there are, and the dots stand for those between the second and the last. For the lamps, $k$ is 3. The vector $\mathbf 0$ counts as dependent even when it is alone, because nothing is lost when it goes: with no arrow at all we still stand at $\mathbf 0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Linear combination | Three dials and one sheet | Mix a vector from others |
| Weight | The number at the dial | Say how much of each we take |
| Span | The leaning net over the paper | Know all the places that we can reach |
| Dependent | Yellow is red and green | Find a vector that we do not need |
| Independent | Red, green, blue: no two of them make the third | Know that no vector is wasted |

## Think about it

1. There are a red lamp, a blue lamp and a lamp with the light $(1,0,1)$. Which entry is always 0? Name a colour from the first table that cannot be made.
2. Find the place that you reach with $2\mathbf u-1\mathbf v$, when $\mathbf u=(2,1)$ and $\mathbf v=(1,3)$. Why can lamps not do this?
3. A line goes through the points $(0,1)$ and $(1,2)$. Why is it not the span of any vectors?

::: {.answers}
**Answers.** 1. The second entry, green, is always 0. So orange, yellow, white and the evening sky cannot be made, and violet and dark can. 2. $(4,2)-(1,3)=(3,-1)$. One weight is negative, and no lamp can take light away from the sheet. 3. Every span contains $\mathbf 0=(0,0)$, because all weights may be 0. This line crosses the upward axis at 1 and passes the origin by.
:::

## History notes

**Three lanterns and a ribbon.** On 17 May 1861 James Clerk Maxwell gave a lecture on colours at the Royal Institution in London. A coloured ribbon had been photographed three times, through a red, a green and a blue liquid. Three lanterns then threw the three pictures on one screen, each through its own liquid, and the ribbon appeared in colour. Maxwell himself said that the picture was not perfect, because the red and the green photographs were weaker than the blue one. Our screens still use his recipe. Each dot has three small lights, and a colour is a list of three weights.

*Source: J. C. Maxwell, "On the Theory of Three Primary Colours", 1861, in The Scientific Papers of James Clerk Maxwell, vol. 1, 1890.*

**A teacher in Stettin.** The idea of the span is older than its fame. Hermann Grassmann was a schoolteacher in Stettin, and in 1844 he published a large book about quantities that are made from independent directions by adding and stretching. Hardly anybody read it. Nine years later he wrote about something that more people had seen with their own eyes, the mixing of colours, and there he used the same kind of thinking. Two lights that are added make a new light, just as two arrows make a new arrow.

*Source: J. J. O'Connor and E. F. Robertson, "Hermann Günter Grassmann", MacTutor, University of St Andrews.*
