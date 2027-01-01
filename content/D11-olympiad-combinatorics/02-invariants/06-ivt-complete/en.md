---
title: The Lamps over the Door
form: 2
quote: "I have been changed seven times this year, and I was never the trouble."
by: "The bulb in lamp number 5"
---

Whoever wanted to go home had to pass under the lamps, and so everybody went home late. Over the big door of the arcade hung twelve of them in a row, and below them ten iron levers stuck out of the wall. Eleven lamps were burning. On top of a ladder sat the lamplighter, who was putting a new bulb into number $5$, the seventh one that year. The old bulb burned very well in every other lamp. Beside the door hung a board: "LIGHT ALL TWELVE, OR SHOW WHY NOT."

The people in their coats pulled one lever after the other and shouted numbers. Alice and Oliver put down their umbrellas. Which half of the board would they need, the first or the second?

## Twelve lamps and ten levers

The lamps have the numbers $1$ to $12$ from the left. Lever $1$ works on the lamps $1$, $2$ and $3$, lever $2$ on $2$, $3$ and $4$, and so on up to lever $10$, which works on $10$, $11$ and $12$. If one pulls a lever, each of its three lamps changes: a lit one goes out, and a dark one lights up.

![Figure 1. The row at the start. All lamps are lit but number 5. Each of the ten levers below works on three lamps that hang side by side.](figs/01-en.svg)

It does not matter in which order one pulls the levers, for each lamp only counts how often it is changed. And a lever that is pulled twice has done nothing. So one only has to decide for each lever: pull it or leave it.

At home, lay twelve coins in a row, all heads but the fifth. A move turns three neighbours over. Try for a while to get twelve heads.

Oliver had a tidy plan. He went from left to right, and under the first dark lamp he pulled the lever with the same number. So he never spoiled anything that lay behind him. Lever $5$ lit the lamp $5$, and $6$ and $7$ went out. Lever $6$ lit these two, and $8$ went out. Then came lever $8$ and lever $9$. Now all lamps were burning but number $11$, and a lever $11$ does not exist.

![Figure 2. Oliver's way from left to right. The dark place wanders from 5 to 8 and from 8 to 11.](figs/02-en.svg)

"Pull them all at once!" somebody shouted. The lamplighter took his ladder and his bulb and moved on to number $11$.

## A count that says nothing

Does even and odd help? Twelve is even, and at the start $11$ lamps are lit. A lever can find three dark lamps, or two, or one, or none. So the number of lit lamps changes by $+3$, $+1$, $-1$ or $-3$. Each time that is an odd number, so it changes with each pull: odd, even, odd, even. After an odd number of pulls it is even, and twelve is even too.

So this count has no objection. One only learns that the number of pulls would have to be odd. The lamps must be counted in another way.

A lever works on three neighbours, so let us take three colours and paint the lamps in turn. Lamp $1$ is red, lamp $2$ yellow, lamp $3$ blue, and then again red, yellow, blue, up to the end.

![Figure 3. The lamps in three colours. Each lever, wherever it is, has one red, one yellow and one blue lamp. Here it is lever 6.](figs/03-en.svg)

Three neighbours always have three different colours. So each lever changes exactly one red, one yellow and one blue lamp. The number of lit red lamps goes up or down by $1$, and so do the two other numbers. All three change from even to odd or from odd to even, and they do it together.

| Pulls so far | Red lit | Yellow lit | Blue lit |
|---|---|---|---|
| none | $4$, even | $3$, odd | $4$, even |
| $1,3,5,\dots$ | odd | even | odd |
| $2,4,6,\dots$ | even | odd | even |

Let us say that two numbers are of the same kind if both are even or both are odd. Red and blue are always of the same kind, and yellow is always of the other kind. But if all twelve burn, then there are $4$ red, $4$ yellow and $4$ blue ones, all even. That never comes. Nor can one make it quite dark, for then it would be $0$, $0$ and $0$, and all three are even again. This is an **invariant**, something that no allowed move changes: yellow differs from red, and yellow differs from blue.

So eleven is the best. And which lamp may stay dark? If it were a red one, then $3$ red, $4$ yellow and $4$ blue lamps would be lit, and yellow would be of the same kind as blue. With a blue one it goes wrong in the same way. Only a yellow lamp can be the dark one. Number $5$ was yellow from the beginning, and Oliver sent the dark place along to $8$ and to $11$. If he had pulled the levers $2$ and $3$ at the start instead, it would have gone to $2$.

::: {.verse}
**Twelve Lamps**

| Red, yellow, blue, red, yellow, blue,
|     The lamps stand in a row.
| One red, one yellow, one blue too
|     Will change at every throw.
|
| Red even, yellow odd at first,
|     And blue of red's own kind.
| Pull any lever, best or worst,
|     All three will change their mind.
|
| So yellow will not fall in line
|     With red, pull as you may.
| Eleven lamps at most can shine.
|     One dark one has to stay.
:::

## And everything else?

Alice took a pencil to write the reason under the board. Then she stopped. An invariant says what is impossible. But among the pictures that the colours allow there might still be some that nobody ever finds. Is there perhaps a second law that we have not seen?

So let somebody wish for any picture that the colours allow. The lamplighter wished that only lamp $2$ should burn, for then he would have less to clean. This is $0$ red, $1$ yellow and $0$ blue, so it is allowed. Now Oliver's tidy way is useful. Go from left to right and compare each lamp with the wish. If it is wrong, pull the lever with its number. This lever touches no lamp farther to the left, so what is right stays right.

![Figure 4. The wish "only lamp 2". Six levers set the lamps 1 to 10, one after the other. The lamps 11 and 12 come right by themselves.](figs/04-en.svg)

With ten levers the lamps $1$ to $10$ can always be set as one likes. But who takes care of $11$ and $12$? The colours do. All red lamps are right now, for the last red one is number $10$. So the number of lit red lamps is the one in the wish. Yellow is always of the other kind, in our row and in the wish. So yellow is right about even and odd, and only one yellow lamp is not yet checked, number $11$. If it alone were wrong, the kind would be wrong too. So it is right. For blue and number $12$ it goes the same way.

Every picture that the colours allow can be reached. Such an invariant is called **complete**: whatever it does not forbid can really be done.

## Count both sides

One can check this by counting. Each lamp is lit or dark, which makes $2^{12}=4{,}096$ pictures. Each lever is pulled or not, which makes $2^{10}=1{,}024$ choices. Two different choices never give the same picture. Go from the left to the first lever that is pulled in one choice and not in the other, say lever $4$. Up to there both rows look the same. Now lamp $4$ changes in one row and not in the other, and no later lever touches lamp $4$. So the two pictures differ there. So the levers make $1{,}024$ pictures. And the colours allow $1{,}024$ as well: the first ten lamps are free, and for the last two there is then only one way.

What about the other $3{,}072$? They belong to other families, and no lever leads from one family to another.

| Family | Pictures | An example |
|---|---:|---|
| yellow differs from red and blue | $1{,}024$ | only number $5$ is dark |
| red differs from yellow and blue | $1{,}024$ | only number $4$ is dark |
| blue differs from red and yellow | $1{,}024$ | only number $6$ is dark |
| all three are alike | $1{,}024$ | all twelve are lit |

![Figure 5. The four families, each with 1,024 pictures. All levers stay inside a family, and the row over the door belongs to the first one.](figs/05-en.svg)

That an invariant is right does not yet make it complete. Suppose that lever $10$ has rusted in. Then the law of the colours still holds, for the other levers still change one lamp of each colour. But now there are only $512$ pictures, and the colours still allow $1{,}024$. Here a second law is at work, and it is a very plain one: lamp $12$ always burns, since no lever reaches it any more.

So after each "it cannot be done" one should ask: can everything else be done? Count what the invariant allows, and count what the moves can make. If both numbers are the same, nothing is missing. If not, go and look for the second law.

## The road so far

Alice wrote under the board: "Paint the lamps red, yellow, blue in turn. Yellow is always of the other kind. Eleven is the best, and everything else that the colours allow can be had." The lamplighter read it from above. He screwed the good bulb back in, and then he asked the crowd to leave number $11$ dark, for from there it was not far to his supper.

![Figure 6. From one dark lamp to an invariant that says everything.](figs/06-en.svg)

::: {.verse}
**The Other Half**

| "It can't be done" is half the tale.
|     Now ask what can be done.
| Go left to right along the rail
|     And set them, one by one.
|
| Ten lamps will do what they are told,
|     The colours tell two more.
| Now count the pictures, new and old:
|     One thousand twenty-four.
:::

The man with the cups had been standing in the crowd with his cups in a hatbox. He looked at the lamps for a long time. There was nothing under them, he said at last, and he had liked that trick best of all. Then he held the door open for them. Outside one could hear the sea. He added that on the next day his cups would stand on the table from ten o'clock on, and that anybody could come and pull, turn and tear whatever he liked. What does one try first?

## The mathematical secret

> **An invariant is complete if two pictures with the same value can always be turned into each other. That it is an invariant one proves by looking at each kind of move. That it is complete one proves by showing a way.**

Let $r$, $y$ and $b$ be the numbers of lit red, yellow and blue lamps. Each lever changes all three by $1$, up or down. So $r+y$ and $y+b$ change by $-2$, $0$ or $2$, and they stay odd for ever:

$$
r+y\equiv1,\qquad y+b\equiv1\pmod 2
$$

One reads it so: of red and yellow exactly one is even, and of yellow and blue too. In a row of $n$ lamps with $n-2$ levers for three neighbours each there are $2^n$ pictures, and the levers reach

$$
2^{n-2}=\frac{2^n}4
$$

of them, a quarter. For $n=12$ this is $1{,}024$. The proof from left to right works for every $n$ from $3$ on.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Colours in turn | Three neighbours, three colours | To make all moves alike |
| Counts that change together | Three people who all change at the same moment, from sitting to standing or back | To see that alike stays alike, and different stays different |
| From left to right | The dark place that wanders to the end | To show how to reach a picture |
| Complete invariant | Ten lamps are set, two follow | To know that no second law is missing |
| Count both sides | Four families of $1{,}024$ | To test whether an invariant is complete |

## Think about it

1. Can one make the row in which only lamp $5$ burns? And the one in which only lamp $4$ burns?
2. In a small row there are six lamps and four levers, and at the start all are dark. How many pictures are there, and how many can be reached? Can all six be lit?
3. Now all lamps are dark at the start, and there are seven of them with five levers, or eight with six, or nine with seven. In which of these rows can all be lit?

::: {.answers}
**Answers.**

1. Only lamp $5$: $0$ red, $1$ yellow, $0$ blue. Yellow is of the other kind, so it can be reached. Only lamp $4$: $1$ red, $0$ yellow, $0$ blue. Here yellow is like blue, so never.
2. There are $2^6=64$ pictures, and $2^4=16$ can be reached. All six lit means two of each colour, so all three are even, as at the start. Levers $1$ and $4$ do it.
3. At the start all three numbers are $0$, so they are alike, and they stay alike. With seven lamps there are $3$ red, $2$ yellow and $2$ blue ones, with eight $3$, $3$ and $2$: never. With nine there are $3$, $3$ and $3$, and levers $1$, $4$ and $7$ do it.
:::

## History notes

**A whole wall of lamps.** In the puzzle called Lights Out the lamps do not hang in a row but fill a rectangle, and a switch changes its own lamp and the lamps directly beside, above and below it. Here too the order does not matter, and each switch is used once or not at all. Somebody asked whether one can always get from "all lit" to "all dark". In 1989 K. Sutner showed that this is possible on every square board, however large it is. But on some square boards, for example with four times four lamps, there are other patterns that can never be put out. So even there both questions are needed: what is impossible, and is everything else possible?

*Source: Eric W. Weisstein, with Margherita Barile, "Lights Out Puzzle", MathWorld.*
