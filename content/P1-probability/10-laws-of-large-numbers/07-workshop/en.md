---
title: A Ferry on the Kitchen Table
form: 2
quote: "They say that I settle down in the long run. Nobody has asked me."
by: "The button from Arthur's waistcoat"
---

Arthur's waistcoat had lost a button. He had not had it sewn on again, because the coin was against it. On Sunday afternoon the button lay in the middle of Alice's kitchen table and was a ferry.

Beside it stood a cup with ten coins, a bag of rice and a plate. Oliver had brought a bottle top, since he had had enough of coins. The coin had told Arthur to come at three and to bring a cake. He came at three with half a cake, for he had asked the coin again on the way.

You can do everything on this page with them. Write down a guess each time before you begin. The answers are at the end of the puzzles.

## The laboratory

### First experiment: the button and the share

You need ten equal coins, a cup, a button, a pencil and squared paper.

1. Draw a row of squares and number them from the middle: 1, 2, 3 to the right, −1, −2, −3 to the left. Forty on each side are enough. These are the jetties. Put the button on 0.
2. Below, draw a second line from 0 to 1. It is for the share of heads.
3. Shake the cup and tip the coins out. That is **one tip**, ten throws at once. For each head move the button one square to the right, for each tail one square to the left.
4. Divide all heads so far by all throws so far, and mark this share on the second line. Then tip again, twenty times in all.

![Figure 1. The table after the first tip. It had 7 heads and 3 tails, so the button is at 4 and the share is 0.7.](figs/01-en.svg)

Before the second tip, write down three guesses. Will the button be farther from the middle after 20 tips than it was after 5? How likely is it that it ends exactly on 0? And how far from one half will the share be?

Now take the bottle top. It can land on its back or on its rim, and you do not know the chance of its lying on its back. You are going to find it out, in the way that the harbour clerk likes. First write down the number of throws, 200. Then use Hoeffding's promise to work out how near your share will be, except once in twenty counts. For $n$ throws the distance is less than

$$d=\sqrt{\frac{\ln40}{2n}},\qquad \ln40\approx3.69$$

Throw only after that. (Five equal tops are quicker than one.) What do you write into the register?

### Second experiment: the patient cheat

A fair coin is to look crooked. Take the usual stray of the share, $\frac1{2\sqrt n}$ after $n$ throws, and lay a strip of two usual strays to each side of one half. Many reports use a strip of this kind. Whoever fixes 1000 throws in advance and looks only once, after the last one, finds a fair coin outside in fewer than one of twenty counts.

But you look after each tip. You may stop when you like, and you have a hundred tips. *Get the share out of the strip.* Then guess: of a hundred people who are as patient as you, how many succeed? (On a screen a machine can send a hundred such people. On paper you are the cheat yourself.)

::: {.play #patient-cheat}
![Figure 2. A count with a fair coin. The strip becomes narrower with each tip. After tip 11 the share is outside, and here a cheat stops.](figs/02-en.svg)

On paper: use the cup and the button. The strip ends where the share is $\frac1{\sqrt n}$ away from one half. For $n$ throws that is a surplus of $\sqrt n$ heads. The button stands at heads minus tails, and this is twice the surplus. So the share is outside when the button is more than $2\sqrt n$ squares away from 0. That is at least 8 squares after the first tip, 10 after the second, 12 after the third, 14 after the fourth and 16 after the fifth. After ten tips it is 22 and after twenty 30. Do ten counts, each with at most ten tips. In how many of them could you have stopped and called the coin crooked?
:::

### Third experiment: rice instead of rain

You need rice, a round plate, a large sheet of paper and four books.

1. Draw round the plate with a pencil. Then draw the square that touches the circle on all four sides.
2. Stand the books along the sides of the square, so that no rice can leave it.
3. Throw in a spoonful of rice from high above, and shake the paper until the rice lies thin and even. Nobody may aim.
4. Count all grains, then those in the circle. A grain on the line belongs to the side where its larger part is.

![Figure 3. The square between the books, with the circle of the plate and the first 25 grains.](figs/03-en.svg)

Multiply the share in the circle by $4$. Which number do you expect? How good can it be with 100 grains, and how good with 500?

Then do it badly on purpose. Pour the rice in the middle and do not shake. Guess which way the number moves, and whether five times as much rice makes it better.

## Puzzles

1. A guest house by the harbour has a guest on night $n$ with the chance $\frac1n$, independently of all other nights. Does the number of guests go to $0$ in probability? Does it go to $0$ almost surely? (What is the chance that nobody comes in any of the nights from $m$ to $N$?)
2. After 40 throws of a fair coin there were 26 heads. How many heads do you expect after 100 throws? What becomes of the surplus, and what of the share?
3. The parcels on the ferry are independent and have a usual stray of 4 kilograms. How many must you weigh so that the usual stray of their average is 100 grams?
4. The tea house draws 800 of its guests by lot and asks if they like the new cake. How near is the share, except once in twenty? What changes if the town has a hundred times as many people?
5. Two clerks write about the share of heads. One writes: "On evening 10,000 it is almost certainly within a hundredth of one half." The other writes: "Almost surely there is an evening after which it stays within a hundredth of one half for ever." Which is the weak law, and which is the strong one? Can the second clerk say when that evening comes?
6. A big leaf lies on a sheet of 20 by 30 centimetres. Of 500 even drops 210 fall on the leaf. How large is it, and by how much may you be wrong, except once in twenty?
7. A line falls straight from height 1 at $x=0$ to height 0 at $x=\frac12$ and then rises straight to height 1 at $x=1$. What does the coin with 2 throws make of it? What height does the curve have at $\frac12$ for 2 throws, and for 4?
8. True or false? (a) After six tails in a row heads is more likely. (b) With four times as many cases the usual stray of the average is half as large. (c) The number of heads comes closer and closer to half the number of throws. (d) A million answers from one club are better than a thousand drawn by lot.

![Figure 4. The line of puzzle 7.](figs/04-en.svg)

::: {.answers}
**Answers.**

1. In probability yes, since the chance of a guest is $\frac1n$. Almost surely no. The chance that nobody comes from night $m$ to night $N$ is $\frac{m-1}m\cdot\frac m{m+1}\cdots\frac{N-1}N=\frac{m-1}N$. Each bottom cancels with the next top, and only the first top and the last bottom are left. This goes to $0$ when $N$ grows. So after each night, almost surely, another guest comes.
2. $26+30=56$. The surplus is 6 heads and stays 6 on average. The share goes from $0.65$ to $0.56$.
3. The stray must become 40 times smaller, so one needs $40\cdot40=1600$ parcels.
4. $\sqrt{\frac{\ln40}{1600}}\approx0.048$. Nothing changes. The promise asks for the number of cases, not for the size of the town.
5. The first is the weak law, for one late evening. The second is the strong law, for all evenings from some point on. When this evening comes depends on the throws, and nobody can name it in advance.
6. The sheet has 600 square centimetres, and $600\cdot0.42=252$. The band is $600\cdot\sqrt{\frac{\ln40}{1000}}\approx36$ square centimetres to each side.
7. For 2 throws the heights are $1,0,1$, and the curve is $(1-x)^2+x^2$. At $\frac12$ its height is $\frac12$. For 4 throws it is $\frac1{16}(1+4\cdot\frac12+0+4\cdot\frac12+1)=\frac38$. The line itself has the height $0$ there, and the curve sinks towards it slowly.
8. (a) False, for a coin has no memory. (b) True. (c) False. The share does that. The number strays farther and farther. (d) False. More answers from the wrong place only make the wrong number exact.

**The first experiment.** The chances for a fair coin can be counted exactly. After 20 tips the button is farther from 0 than after 5 tips with the chance $0.68$, and nearer with $0.22$. It is exactly on 0 with $0.056$; after 5 tips it was $0.112$. The usual stray of the share is $0.035$ at the end. On one evening of a computer it went like this:

| Tips | Heads so far | Button | Share |
|---:|---:|---:|---:|
| 1 | 7 | 4 | 0.700 |
| 5 | 25 | 0 | 0.500 |
| 10 | 55 | 10 | 0.550 |
| 15 | 80 | 10 | 0.533 |
| 20 | 105 | 10 | 0.525 |

At the tips 10, 15 and 20 the button stood on the same square, and still the share came nearer to one half. Ten evenings with different starts ended at −30, 0, −10, −4, 34, −24, 0, 6, 10 and 0. None of them was left out.

For the bottle top the distance is $\sqrt{\frac{\ln40}{400}}\approx0.096$. The computer's top lay on its back in 78 of 200 throws. The entry is: between $0.294$ and $0.486$. The computer had been told the chance $0.38$. Nobody can tell you the number of your top.

**The second experiment.** Whoever looks only once, after the last tip, finds a fair coin outside with the chance $0.046$. For a patient cheat the chance is $0.16$ within ten tips, $0.28$ within fifty and $0.33$ within a hundred. One in three succeeds. On paper, with ten counts of at most ten tips, you can expect one or two that let you stop. Ten cheats of a computer found their moment at the tips 4, 11, 75 and 3, and the six others found none. After the last tip all ten shares were inside the strip.

**The third experiment.** The circle is $\frac\pi4\approx0.785$ of the square, so the number settles down at $\pi$. With 100 grains Hoeffding promises $0.54$ to each side, and with 500 grains $0.24$. A grain in the middle of the heap is in the circle for sure, so poured rice gives too much, and more rice does not help:

| Grains | Shaken: in the circle | Share times 4 | Poured: in the circle | Share times 4 |
|---:|---:|---:|---:|---:|
| 50 | 34 | 2.72 | 46 | 3.68 |
| 100 | 77 | 3.08 | 94 | 3.76 |
| 200 | 151 | 3.02 | 187 | 3.74 |
| 500 | 386 | 3.09 | 469 | 3.75 |
:::

## The notebook of the chapter

While the rice was being cooked, Alice wrote the six tales on one page.

| Tale | The question | What one writes down | What becomes of it | Take care |
|---|---|---|---|---|
| The lamp | Does it go out? | A row, a column or a list of chances | Almost surely, in probability, in distribution | Only from the first to the last, not back |
| The logbook | Is tails due? | The average of $n$ cases | Near the mean at a late moment | The surplus is thinned, not paid back |
| The red pens | How many are enough? | $2\,e^{-2nd^2}$ | Sure is cheap, near is dear | Fix $n$ before you begin |
| The bell | Does it stay near? | The sum of all chances to be off | A finite sum, a last ring | Almost surely is not always |
| The rain | How large is it? | The wanted number as a mean | A number and a band | The rain must fall evenly |
| The map | Can powers draw any shore? | For each place a coin with that chance, and the mean of the heights at its share | $B_nf$ comes near $f$ everywhere | The line must not jump |

::: {.verse}
**What the Button Knew**

| The button went to left and right,
|     It never learned to stay.
| The more they threw, the more it might
|     Be very far away.
|
| The share was pushed at every throw,
|     And yet it settled down.
| The pushes shrank. They had to grow
|     As light as thistledown.
|
| So ask for shares and not for sums,
|     And name the last throw first,
| And shake your rice! A true count comes
|     From grains that lie dispersed.
:::

The coin was asked who should do the washing-up, and it said Arthur. He meant to ask it again a hundred times and to write down how often it said so. After the eleventh time he wanted to stop. "How many throws did you name before you began?" asked Alice, and handed him the plate.

## The next door

On the back of the squared paper there was something that nobody had asked for. After each tip Alice had made a stroke above the number of heads in it. Twenty tips, twenty strokes. They did not lie about just anywhere. Most of them were crowded in the middle, and to both sides they became fewer.

![Figure 5. Alice's twenty strokes. On the right the board with pins that stands in the market. The boxes below are covered with a cloth.](figs/05-en.svg)

"Chance," said Oliver. But he had made strokes too, for his bottle top, and Arthur had weighed one spoonful of rice after another while he waited for the kettle. The three sheets had nothing to do with each other, and yet they looked like members of one family.

Arthur knew of another such sheet, a large one. The market master had just bought a board with pins in it. One pours sand in at the top, and each grain must go left or right at each pin. Under the board there are boxes, and over the boxes there was still a cloth. The market master was quite sure what one would see when he lifted it.

The mean settles down, that they knew now. What do the small errors look like that are left?
