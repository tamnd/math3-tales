---
title: A Moment Has No Weight
form: 2
quote: "The view is excellent. We have this from the window."
by: "Card on the door of the best room in Bodmur's hotel"
---

One room in Bodmur's hotel has a view, and its bed has been freshly made for thirty years without anybody lying in it. The room is a prize. Each evening the kettle in the kitchen sings once, at some time between eight and nine, before the gong. Whoever writes on a card beforehand at which moment it will sing, and is exactly right, may move in.

The guests are fond of the game. The cards go into a jam jar beside the stove, and at nine Bodmur reads them, shakes his head sadly and gives them to the cook, who lights the fire with them.

"In thirty years somebody must have been lucky," said Oliver.

Bodmur thought that luck did not come into it. But he could not say what did.

## An hour of ribbon

On a form for this evening every moment between eight and nine is an outcome. Alice took a ribbon that was $1$ long, wrote *eight* at the left end and *nine* at the right end, and now the kettle had a whole ribbon on which to sing. Next she needed a reason for the weights. She asked everybody in the kitchen, and nobody had ever noticed that the kettle prefers one part of the hour. So she wrote down what she assumed: *two stretches of the same length are equally likely.*

This one sentence does nearly all the work. Cut the ribbon into sixty equal stretches, minute by minute. They exclude each other, they fill the hour, and they are alike, so each has the chance $\tfrac1{60}$. Then seventeen of them have $\tfrac{17}{60}$. In the same way one gets each stretch whose length is a fraction. And if the length is no fraction, for example $\sqrt{0.5}$? This lies between $0.707$ and $0.708$. So the stretch contains one with the chance $0.707$ and lies inside one with the chance $0.708$, and one can take finer fractions and squeeze as hard as one likes. Only one number remains, and it is the length itself. **The chance of a stretch is its length.**

Oliver tried it at once. He had to carry plates that evening, and he would be in the kitchen from $8.06$ to $8.18$, from $8.33$ to $8.36$ and from $8.48$ to $8.57$. How likely was it that he would hear the kettle himself? The three visits do not overlap, so he may add: $12+3+9$ minutes, together $24$ out of $60$. The chance is $0.4$.

![Figure 1. The hour as a ribbon. Oliver is in the kitchen during the blue stretches, and together they are 0.4 long.](figs/01-en.svg)

## The cards in the jam jar

A lady from room $19$ always writes *8.23*. If she means the whole minute, her card is not bad at all. It wins on one evening in sixty, more or less, and in thirty years she would have slept in the good bed more than once. But the rule says *exactly*. What does she get if she takes the word more and more seriously?

| What the card means | How long it is | Chance |
|---|---|---:|
| some time in the minute 8.23 | a minute | 1/60 |
| some time in the first second of it | a second | 1/3600 |
| in the first thousandth of that second | a thousandth of a second | 1/3 600 000 |
| the moment 8.23 itself | 0 | 0 |

The moment lies inside each of the stretches above it. So its chance is smaller than $\tfrac1{60}$, smaller than $\tfrac1{3600}$, smaller than the length of any stretch that one draws around it. Only $0$ is as small as that. And this was not the fault of $8.23$. Every moment of the hour has the chance $0$.

![Figure 2. Four looks at the same moment, each ten times as close as the one before. The stretch around it always has a length, and the moment never gets one.](figs/02-en.svg)

There is a small comfort in this for tidy people. Does half past eight belong to the first half of the hour or to the second? One may put it where one likes. Ends of stretches weigh nothing.

Oliver had seen such a thing before, with the evenings of the porter. A chance of $0$ does not forbid anything. The kettle *will* sing, and at that moment something happens that had the chance $0$. But now he remembered the board with the keys, and he frowned. A board on which each key carries $0$ carries nothing at all. Why does an hour in which each moment has $0$ not have the chance $0$ as well?

"Because you cannot hang it on the board," said Alice slowly. The third rule adds along a *list*. If somebody could write all the moments of the hour in a list, first, second, third, then the rule would be right to say $0+0+0+\cdots=0$, and the kettle would stay silent. But it sings. So there is no such list. The moments are too many for it, like the evenings that did not fit into Bodmur's book, and about sets that fit on no list the third rule makes no promise.

## Every card there is

If too many moments are the reason, what about a large bunch of them that does fit on a list? Oliver proposed all the moments that are a fraction of the hour: the half, the thirds, the quarters, $\tfrac{17}{60}$ and so on. They lie everywhere. In each stretch, though it be shorter than the blink of an eye, there are endlessly many of them. They seemed to cover the ribbon, and he guessed that they weigh at least a half, or perhaps all of it.

![Figure 3. All fractions with a denominator up to 12, the small denominators as tall lines. With every further denominator the ribbon gets more crowded.](figs/03-en.svg)

But one can write them down one after another, first by the denominator and then by the size, and leave out what has been there already. None is forgotten: $\tfrac{17}{60}$ comes when the denominator $60$ has its turn.

| Place in the list | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Part of the hour | 0 | 1/2 | 1/3 | 2/3 | 1/4 | 3/4 | 1/5 |
| On the clock | 8.00 | 8.30 | 8.20 | 8.40 | 8.15 | 8.45 | 8.12 |
| Chance | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Here is a list, so here the third rule speaks, and it says $0$. All the fractions together weigh nothing. Being everywhere is one thing and having a length is another. The kettle almost surely sings at a moment that is no fraction of the hour at all.

Bodmur sat down on the coal box. For what can a guest write on a card? He writes hours, minutes, seconds, perhaps some digits behind them, and at some point he hands the card in. That is always a fraction of the hour. So the lady from room $19$ has the chance $0$, and so has everybody. More than that: if every guest in his endless hotel handed in a card, room $1$, room $2$, room $3$ and so on, and all of them together had to be right only *once*, the chance of this would still be $0$.

"I have been changing the sheets," he said, "for a set of length nought."

::: {.verse}
**The Kettle and the Teapot**

| *At eight-fifteen?* the teapot asked.
|     The kettle said, *Not quite.*
| *Between eight-ten and half past eight?*
|     *One third that you are right.*
|
| *Then name the very dot!* it begged.
|     *A dot weighs nought, my dear,*
| The kettle said, and on a dot
|     It sang for all to hear.
:::

## A needle on the floor

One question was left over, and it came from the sewing box. The cook dropped a needle. The floor of the kitchen is made of boards, each two inches wide, and the needle is one inch long. It may lie across a crack, or it may not. *How likely is it, if it falls at random?*

It was agreed that the middle of the needle likes no place on the board better than another. So its distance from the nearest crack is some number between $0$ and $1$ inch, and all stretches of the same length are alike. But the needle also points somewhere. Alice said: *all directions are alike*, so the angle to the crack is some angle from $0$ to $90$ degrees. Oliver said: *what matters is how much of the width of the board the needle covers. Lying along the board it covers $0$, lying across it covers $1$ inch, and all widths are alike.* Both had said *at random*. They let a computer drop ten thousand needles for each of them.

| Who | What is alike | Crossings in 10 000 throws | Chance |
|---|---|---:|---:|
| Alice | all angles | 3220 | 1/π, about 0.318 |
| Oliver | all covered widths | 2505 | 1/4 |

The computer used random numbers with the seed $7$. The last column comes from areas, as with the plate on the officer's tray. Each throw is a point in a rectangle: on one side the way it lies, on the other the distance to the crack. The needle crosses if the distance is at most half the covered width. With Oliver's widths this is a triangle, a quarter of the square. With Alice's angles it is the hill under a sine curve.

![Figure 4. Two needles on the boards. The left one has its middle nearer to the crack than half the width that it covers, and so it crosses.](figs/04-en.svg)

![Figure 5. Each throw is a point. Below the line the needle crosses. The hill of Alice fills 1/π of her rectangle, the triangle of Oliver 1/4 of his.](figs/05-en.svg)

Neither of them had made a mistake in the sum. They had answered two different questions, and the words *at random* fit both. **Whoever says *at random* has to say what is alike.** Mathematics cannot say which model fits a real needle. A needle that nobody aims should not care in which direction the boards were laid, and this speaks for the angles. Oliver's needles would lie nearly along the boards too often. Whoever does not believe it has to throw real needles, and count.

## The road so far

![Figure 6. From the ribbon to the word that has to be explained.](figs/06-en.svg)

The kettle sang while they were still picking up needles. It was a little after $8.41$, and one card in the jar said *8.41*. Bodmur read it, shook his head sadly, and went upstairs to change the sheets.

On the way he passed the round corridor. Its length is called $1$, and since it runs in a circle, nobody knows where it begins. In its wall there is a nail at every point. Long ago a guest asked him about a certain set of these nails, and the box for its chance on the form is still empty. A length did not fit, and not even $0$ did. What sort of set can that be?

## The mathematical secret

> The **uniform probability** on $[0,1]$ gives each interval its length:
>
> $$\mathbb P\big([c,d]\big)=d-c\qquad(0\le c\le d\le1).$$
>
> Unions of finitely many or of a list of disjoint intervals get the sum of the lengths.
>
> **A point weighs nothing.** For each $x$ we have $\mathbb P(\{x\})=0$. So the ends of an interval do not matter.
>
> **A list weighs nothing.** If $x_1,x_2,x_3,\dots$ is a list of points, then
>
> $$\mathbb P(\{x_1,x_2,x_3,\dots\})=0+0+0+\cdots=0 .$$
>
> All fractions between $0$ and $1$ are such a list. The whole of $[0,1]$ has the chance $1$, so it is none.
>
> On an interval $[a,b]$ the chance of $[c,d]$ is $\dfrac{d-c}{b-a}$.
>
> **What we take on trust.** The events here are all sets that one gets from intervals with *not* and with *or* along a list, again and again. That there is exactly one probability on all of them which gives each interval its length is a theorem of measure theory, and we have not proved it.
>
> **The needle.** If it has the length $\ell$, the boards have the width $w\ge\ell$, and place and angle are uniform, it crosses a crack with the chance
>
> $$\frac{2\ell}{\pi w}.$$

How to read the signs: $[c,d]$ is the stretch from $c$ to $d$ with both ends. $\{x\}$ is the set with the single point $x$. *Uniform* means that equal lengths have equal chances, and one always has to add: lengths of what. For the area of the hill we have used, without proof, that the sine curve over a quarter turn has the area $1$ below it.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Length is chance | The hour as a ribbon | Read off chances for times and places |
| A moment weighs 0 | The card *8.23*, taken more and more exactly | Ask for stretches and not for points |
| A list weighs 0 | All fractions of the hour | Know that crowded is not the same as long |
| No list of all moments | It sings after all | See where the third rule is silent |
| At random | Two answers for one needle | Ask first what is alike |

## Think about it

1. A train leaves every twenty minutes, exactly on time. You arrive without having looked at the timetable, and every arrival within the twenty minutes is alike. How likely is it that you wait at most five minutes? How likely is it that you wait *exactly* five?
2. Write the moment of the kettle as a decimal of the hour, $0.x_1x_2x_3\ldots$ How likely is it that there is no $7$ among the first three digits? And how likely is it that there is never a $7$?
3. Oliver's needles lie *nearly along the boards* too often. How often do they make an angle of less than $30$ degrees with the crack, and how often do Alice's? (At $30$ degrees a needle covers half its length.)

::: {.answers}
**Answers.** 1. $\tfrac5{20}=\tfrac14$, and $0$. 2. For the first digit $\tfrac1{10}$ of the ribbon falls away, from each of the nine stretches that are left again a tenth, and so on. So it is $\left(\tfrac9{10}\right)^3=0.729$ for three digits. For $n$ digits it is $\left(\tfrac9{10}\right)^n$, and this runs to $0$. There is almost surely a $7$ somewhere, although endlessly many moments have none. 3. Less than $30$ degrees means that the covered width is less than half an inch. For Oliver this has the chance $\tfrac12$. For Alice it is $\tfrac{30}{90}=\tfrac13$.
:::

## History notes

**Too good a needle.** The naturalist Buffon described the problem of the needle in 1777. Since $\pi$ stands in the answer, one can estimate $\pi$ by throwing. In 1901 Mario Lazzarini reported $3408$ throws with a needle of $2.5$ cm and lines $3$ cm apart, and $1808$ crossings. This gives $\tfrac{355}{113}$, which is right to six decimals. A single crossing more or less would have made it about $3.140$ or $3.143$. Lee Badger examined the numbers in 1994, and the mathematician Antonio Durán writes that Lazzarini either was very lucky or, more likely, cheated. The formula does not need his help: it follows from a uniform place and a uniform angle.

*Sources: J J O'Connor and E F Robertson, "Georges Louis Leclerc Comte de Buffon", MacTutor History of Mathematics Archive, University of St Andrews. Antonio J. Durán, "Lazzarini and Buffon's needle", blog of the Instituto de Matemáticas, Universidad de Sevilla, 2019.*

**Integral, length, area.** This was the title of the thesis that Henri Lebesgue presented in Paris in 1902, while he was a teacher at a school in Nancy. It has 130 pages. The theory of measure in it gives a length to very many sets besides intervals, and today the uniform probability on $[0,1]$ is built on it. In that theory, too, a single point has the length $0$.

*Source: J J O'Connor and E F Robertson, "Henri Léon Lebesgue", MacTutor History of Mathematics Archive, University of St Andrews.*
