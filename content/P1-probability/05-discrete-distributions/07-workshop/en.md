---
title: The Lot House after Closing
form: 2
quote: "Whoever drops rice on my floor may pick it up again. I found forty grains, a die and a button."
by: "The woman who sweeps the lot house"
---

Once a year the clerk of the urn takes an evening off, and then somebody has to stay with the crown. This time she gave the key to Alice. "The rice is in the cupboard," she said, "the letters are in the basket, and nobody knows why there is a die in the umbrella stand." At nine the gong sounded, all the doors of the town closed, and whoever was in the lot house had to stay there until the morning.

So Alice and Oliver had a long night, a table and a lamp. This page tells you what they did, and you can do it too. The numbers of "one evening" were thrown by a computer, in a way that can be repeated: the same program always gives the same numbers. Yours will be different.

## The laboratory

### First experiment: rice on 36 squares

You need a sheet of paper, 54 grains of dry rice and a tray. Draw a board of six by six squares, each as wide as three fingers, and put it in the tray. Hold a grain as high as your chin, close your eyes, move your hand about, and let the grain fall. If it lands beside the board, it gets another turn. If it lands on a line, it belongs to the square that holds the larger part of it. Do this with all 54.

Before you begin, guess: how many of the 36 squares will stay empty?

Each grain lands in a given square with the chance $\frac1{36}$, if your hand has no favourite place. The mean is $\frac{54}{36}=1.5$ grains for a square, and the law is nearly $\operatorname{Poisson}(1.5)$.

| Grains in the square | 0 | 1 | 2 | 3 | 4 | 5 or more |
|---|---:|---:|---:|---:|---:|---:|
| Squares, mean by the law | 8.0 | 12.0 | 9.0 | 4.5 | 1.7 | 0.7 |
| Squares, one evening | 9 | 10 | 9 | 6 | 2 | 0 |

![Figure 1. The board of that evening. Nine squares are empty, although there are enough grains for all. In the pictures of this page each grain has been moved a little inside its square, so that it does not lie on a line or on another grain.](figs/01-en.svg)

If your middle squares get far more than the edge, your hand has stayed in one place. Then the chances of the squares are not equal, and the board shows it to you. Do it once more with cooked rice that sticks together, and count the empty squares again.

Now a game. Three boards lie on the table, each with 54 grains. On one of them each grain fell alone and by chance. On another Oliver laid the grains by hand and tried to make it look like chance. On the third the rice was wet and fell in lumps. *Which board was filled grain by grain and by chance?* Say it first, and count after that.

::: {.play #three-boards}
![Figure 2. Three boards with 54 grains each. Only one of them was filled grain by grain and by chance.](figs/02-en.svg)

On paper: decide with your eye first. Then count the empty squares on each board and compare with the table above. The answer stands under "Answers", after the puzzles.
:::

### Second experiment: a die that is asked to remember

You need a die, squared paper and patience for about 220 rolls. Write one long row, and put a mark at each six. Each piece of the row up to a mark is one wait. Stop after 36 sixes, and you have 36 waits. (Alice rolled, Oliver wrote, and Euclid the cat caught the die twice.)

How many of the waits are longer than 3 rolls? How many are longer than 6, and so on? For a fair die the share of waits longer than $n$ is $(\frac56)^n$.

| Longer than this many rolls | 0 | 3 | 6 | 9 | 12 |
|---|---:|---:|---:|---:|---:|
| Of 36 waits, mean by the law | 36 | 20.8 | 12.1 | 7.0 | 4.0 |
| One evening | 36 | 20 | 15 | 10 | 4 |

Now the test of the memory. Take only the waits longer than 6, cross out their first six rolls, and look at the rest as if they were new. If a six were due by then, few of these rests could be longer than 3 rolls. By the law the share is $(\frac56)^3\approx0.58$, exactly as from the start. On that evening it was 20 of 36 from the start and 10 of 15 afterwards. That is 0.56 and 0.67. Is 0.67 too far from 0.58? For the share among 15 waits, the standard deviation is $\sqrt{0.58\cdot0.42/15}\approx0.13$. So a distance of 0.09 is nothing unusual.

![Figure 3. The 36 waits of the evening, in order of length. To the right of the line lies what is left after six rolls in vain.](figs/03-en.svg)

The same row also answers another question without a new roll: how many sixes come in ten rolls? The row of that evening had 240 rolls. Alice cut it into 24 pieces of ten and counted the sixes in each. The die is the same, but the card is now $\operatorname{Bin}(10,\frac16)$.

| Sixes in ten rolls | 0 | 1 | 2 | 3 or more |
|---|---:|---:|---:|---:|
| Of 24 pieces, mean by the law | 3.9 | 7.8 | 7.0 | 5.4 |
| One evening | 2 | 12 | 6 | 4 |

### Third experiment: twice as much post

In the tale of the letters the clerk hung up six hooks. The mean was 2.5 letters, and on about 14 mornings of 1000 something still lay on the floor. Suppose she wants a stricter rule: at most 10 mornings of 1000 with a letter on the floor, and no hook more than needed.

*How many hooks does she need for the mean 2.5? And if the post doubles to a mean of 5 letters, does she need twice as many?* Guess the second answer before you try it.

::: {.play #enough-hooks}
![Figure 4. The mean 2.5 and six hooks. The orange bars belong to the mornings on which a letter lies on the floor.](figs/04-en.svg)

On paper: begin with $e^{-2.5}\approx0.0821$, and multiply by $\frac{2.5}1$, $\frac{2.5}2$, $\frac{2.5}3$ and so on. Add up the lines until the sum is at least 0.99. The number of the last line is the number of hooks. For the mean 5 begin with $e^{-5}\approx0.00674$ and multiply by $\frac51$, $\frac52$, $\frac53$.
:::

## Puzzles

1. A quiz has ten questions with the answers yes and no. Whoever has at least eight right gets a crown of paper. Oliver lets a coin answer. What is his chance?
2. The mean wait for a six is 6 rolls. Somebody bets that a six comes within the first four. Is that a bad bet for him?
3. Four red and four blue socks are in a drawer. You take two in the dark. Are two of the same colour as likely as two different ones? And if the first sock goes back into the drawer?
4. Lantern Street has the chance $\frac1{50}$ on each morning. What is more likely in 50 mornings, no crown or exactly one? For which number of mornings are the two equally likely?
5. You roll a die until the second six. What is more likely, that it comes on roll 6 or on roll 7?
6. A cake is cut into 50 pieces. How many raisins must go into it, so that your piece has none with a chance of at most $\frac1{100}$?
7. The king gets 2.5 letters on average each morning, and the clerk 1.5. All people write independently and seldom. Which law has the number of all letters together? How likely is a morning without any?
8. Which card, or none? (a) The number of red cards among 13 that are dealt from 52, of which 26 are red. (b) The number of people who have their birthday today, in a village of 730. (c) The number of mornings until each of the 50 streets has been king at least once. (d) The number of rolls until the fifth six.

::: {.answers}
**Answers.**

1. All $2^{10}=1024$ rows of answers have the same chance. Of these, $\binom{10}8+\binom{10}9+\binom{10}{10}=45+10+1=56$ have at least eight right. The chance is $\frac{56}{1024}\approx0.055$.
2. No. He loses only if four rolls fail, and that has the chance $(\frac56)^4\approx0.482$. So he wins with about $0.518$. The mean is 6 because some waits are very long.
3. There are $\binom82=28$ pairs, and $\binom42+\binom42=12$ of them have one colour. That is $\frac37$, less than one half, because the first sock is missing from its own colour. If it goes back, the chance is exactly $\frac12$.
4. The step from no crown to one is the factor $\frac n1\cdot\frac1{49}$. For $n=50$ this is $\frac{50}{49}$, so exactly one crown is a little more likely (0.372 against 0.364). For $n=49$ both are equally likely.
5. Both have the same chance, about 0.067. From roll 6 to roll 7 the first six has 6 places instead of 5, which is the factor $\frac65$. And there is one more failure, which is the factor $\frac56$.
6. With the mean $m$ the chance is about $e^{-m}$, and it is at most $\frac1{100}$ from $m\approx4.61$ on. That makes about 230 raisins. (Exactly, $0.98^n\le0.01$ needs $n\ge228$.)
7. $\operatorname{Poisson}(4)$. One may think of all possible letters, to the king and to the clerk, as one large crowd of independent trials with small chances, and then only the mean is left. A morning without any letter has the chance $e^{-2.5}\cdot e^{-1.5}=e^{-4}\approx0.018$.
8. (a) $\operatorname{Hyp}(52,26,13)$. (b) $\operatorname{Bin}(730,\frac1{365})$, if all days are equally likely and nobody has a twin there. This is nearly $\operatorname{Poisson}(2)$. (c) None of the six. With each new street the chance for the next new one gets smaller. But it is a sum of waits, and the mean is $\frac{50}{50}+\frac{50}{49}+\cdots+\frac{50}1\approx225$ mornings. (d) $\operatorname{NegBin}(5,\frac16)$.

*The three boards.* Board C was filled by chance. It has 7 empty squares, and the variance of its 36 counts is 1.25. By the law of Poisson the mean number of empty squares is 8. For the variance the exact card is $\operatorname{Bin}(54,\frac1{36})$, which gives $54\cdot\frac1{36}\cdot\frac{35}{36}\approx1.46$, and the Poisson card gives nearly the same, 1.5. On board A the rice was wet: 22 squares are empty, and the variance is 4.25. Board B is Oliver's. He left no square empty and put no more than two grains into any, and the variance is 0.25.

*The hooks.* For the mean 2.5 she needs 7 hooks, and then about 4 mornings of 1000 are too many for them. For the mean 5 she needs 11 and not 14. For the mean 10 she needs 18. The mean doubles, but the standard deviation $\sqrt\lambda$ only grows by the factor $\sqrt2\approx1.41$. Above the mean she keeps a reserve of 4.5, 6 and 8 hooks. So the reserve grows with the mean, but more slowly.
:::

## The notebook of the chapter

At four in the morning Alice wrote the chapter on one page. Oliver held the lamp, and the cat sat on the page.

| Tale | The question | Law and mean | Picture to remember | Take care |
|---|---|---|---|---|
| Thirty mornings | How many successes in $n$ trials? | $\operatorname{Bin}(n,p)$, $np$ | Strips that all weigh the same | The mean is not the chance of at least one |
| Waiting | On which trial comes the first? | $\operatorname{Geom}(p)$, $\frac1p$ | A bench beside an urn that forgets | Nothing is ever due |
| Lots that stay out | How many marked ones in a handful? | $\operatorname{Hyp}(N,K,n)$, $n\frac KN$ | A litter with seven handles | All places are equal, but not independent |
| The rare | How many, if many could and few do? | $\operatorname{Poisson}(\lambda)$, $\lambda$ | Stairs with the factors $\frac\lambda k$ | Each chance must be small, and nobody asks the others |
| Raisins and stars | How many in one place, or in one hour? | $\operatorname{Poisson}(\lambda t)$, $\lambda t$ | An hour cut into slots | Clumps are normal, and one looks in many places |
| The cards | Which law is it? | Three questions | Six cards and the doors between them | Some counts have no card |

Under the table she wrote what holds the page together: behind each of the six cards there is a row of trials with two results. One can count the successes, or count until a success. The lots can go back, or not. And if the trials are many and the chances tiny, only the mean is left.

::: {.verse}
**Before You Take a Card**

| How many? The end of the count has been set.
|     How long? You may wait the whole day.
| And if you hold on to each lot that you get,
|     The chances will change on the way.
|
| But where there are many, and each of them rare,
|     One number will do for them all,
| For letters, for raisins, for stars in the air:
|     The mean, be it large, be it small.
|
| So look at the lots and the way they are taken
|     Before you reach out for a card.
| Some counts, though the urn is quite honestly shaken,
|     Fit none of the six, and are hard.
:::

## The next door

In the morning the fog hung in front of the windows, and the clerk came back in an excellent mood. She counted the lots, all 500, and then the hooks. She did not ask about the rice. Alice and Oliver went across the square to the tea house, because nobody there minds if one has not slept.

The tea mistress had just put her copper kettle on the fire. Beside it burned a small lamp.

"How long until it sings?" asked Oliver. He already had his pencil in his hand, and he looked for the trials. One minute, one trial? Then the kettle could only sing on the full minute. One second, one trial? They had done that with the stars, and then they had cut finer and finer.

![Figure 5. Six boxes for a count, and a line for a time. On the line there is a place between any two places.](figs/05-en.svg)

He put the pencil down. On a wall of cards one can ask for the chance of exactly 3. But how likely is it that a kettle sings after exactly three minutes, not a blink earlier or later? Alice looked at the lamp. It had burned for a year, and nobody could say when it would go out. One can count crowns. How does one describe the time until something happens?
