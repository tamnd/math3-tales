---
title: A Rod without Gaps
form: 2
quote: "I ordered a board that balances. They sent me a board and a bill, and only the bill came out even."
by: "Mr Edmund, in a letter to the carpenter"
---

The ferry company had a simple wish. It wanted 1 penny for each minute by which the ferry is late, paid after the crossing, and it wanted to know the price before the crossing. So Mr Edmund had to put a delay on his brass rod, and here the trouble began. He took the hook for 10 minutes. But the ferry had never been late by 10 minutes. It had been late by 9 minutes and a bit, or by 10 minutes and a bit, and each time the bit was a different one.

A delay can be any number between 0 and 60, and no single number of them has a weight. The chance that the ferry is late by exactly 10 minutes, to the last hair of a second, is 0. If you hang up such weights one by one, the rod stays empty for ever.

## A wedge of wood

What Mr Edmund did have was the log of 36 crossings, in pieces of ten minutes:

| Delay in minutes | 0 to 10 | 10 to 20 | 20 to 30 | 30 to 40 | 40 to 50 | 50 to 60 |
|---|---:|---:|---:|---:|---:|---:|
| Crossings | 11 | 9 | 7 | 5 | 3 | 1 |

Each number is smaller by 2 than the one before, and so we choose a simple model. The chance has a **thickness** which is greatest at 0 and falls in a straight line to nothing at 60. At $x$ minutes it is $\frac{60-x}{1800}$. The $1800$ makes everything together 1, for a triangle of the length $60$ and the height $\frac{60}{1800}=\frac1{30}$ has the area 1. A thickness is not a chance. A chance is an area: a delay between 0 and 10 has the chance $\frac{11}{36}$, which is the area of the first piece, just as in the log.

The carpenter made a model of it from wood, as long as an arm, thick at one end and running out to a sharp edge at the other. Such a thing is called a wedge. Now nothing hangs on hooks. The wood itself is the weight, and there is a little of it everywhere.

![Figure 1. The bars of the log and the wedge that replaces them. The area over each piece is the chance of a delay in this piece.](figs/01-en.svg)

Where must the finger stand? Oliver said 30, because the wedge goes from 0 to 60. It fell towards the thick end at once, for three quarters of the wood lie to the left of 30. Then he did something cleverer. He looked for the mark that has just half of the wood on each side, at about $17.6$ minutes, and put his finger there. The wedge fell again, this time towards the thin end.

That surprised everybody. Two halves of the same weight, and yet no balance! But the halves do not lie at the same distance. The left half is short and lies close to the finger. The right half is long, and its last bits lie far away. A finger does not feel only how much wood there is. It feels how much, times how far.

![Figure 2. Three places for the finger. Only at 20 is the wedge level.](figs/02-en.svg)

## Saw it into strips

In 4.1 we knew what to do: value times weight, and add up. So Alice sawed. She cut the wedge at every ten minutes and got six pieces, with the weights $\frac{11}{36},\frac9{36},\frac7{36},\frac5{36},\frac3{36},\frac1{36}$. Then she hung each piece from a hook at its left edge, at 0, 10, 20 and so on. This means that she rounds each delay down to full tens. Now the rod had hooks, and she could calculate as before:

$$\frac{0\cdot11+10\cdot9+20\cdot7+30\cdot5+40\cdot3+50\cdot1}{36}=\frac{550}{36}\approx15.28$$

This price is too low, because she had shortened every delay. But she had shortened none by more than 10 minutes, so the true price is at most 10 pennies higher. The remedy is a finer saw. The table shows what came out for thinner strips. The sums were done in the same way, by a machine that does not get tired.

| Width of a strip | Price if rounded down | It is too low by at most |
|---|---:|---:|
| 10 minutes | 15.28 | 10 |
| 5 minutes | 17.57 | 5 |
| 1 minute | 19.50 | 1 |
| 6 seconds | 19.95 | 0.1 |

![Figure 3. Strips of ten and of five minutes. Each strip hangs from its left edge, so the rod with thinner strips is a better copy of the wedge.](figs/03-en.svg)

The prices climb, and the room that is left for the true price shrinks to nothing. Only one number fits into the room of every line, however thin the strips become. It is 20, a third of the way from the thick end to the thin one. (Take a wedge-shaped piece of cheese and try.)

Now look at one thin strip at the mark $x$. Its weight is thickness times width. Its pull is $x$ times thickness times width. The whole is the sum of all these pulls, for strips that become thinner and thinner. A sum of this sort is called an **integral**. It is an area made of thin boards, and N1 tells how to find it without sawing. If $f(x)$ is the thickness at $x$, one writes

$$\mathbb{E}[X]=\int_{-\infty}^{\infty}x\,f(x)\,dx$$

The sign $\int$ is a stretched S, for "sum". The $dx$ is the width of a strip. The two ends say that we go over the whole line, and where there is no wood, $f$ is 0 and nothing is added. For the wedge we get $\int_0^{60}x\cdot\frac{60-x}{1800}\,dx=20$. The company pays 20 pennies, and Mr Edmund's rule from the rod is still in force: value times weight, all added up.

::: {.verse}
**The Wedge**

| The wood is thick where delays are small
| And runs to an edge that is nothing at all.
| I put my one finger halfway and stood:
| It fell on the side with the most of the wood.
|
| I moved to the mark where the halves weigh the same.
| It fell on the thin side, and I got the blame.
| For wood at the end has the longer to sway,
| And level it lies at a third of the way.
:::

## Three places that are not the same

So a board has three interesting places: where it is thickest, where half of the wood is on each side, and where it balances. People mix them up when they say "usually". For the wedge they are 0, $17.6$ and 20.

![Figure 4. A flat board, the wedge, and a board with a long tail. The finger marks the mean, and the dashed line cuts the wood into two equal halves.](figs/04-en.svg)

If a board is equally thick everywhere from 0 to 60, the half and the balance are both in the middle, at 30. The third board belongs to the post. A letter needs any number of days, and the thickness falls to half of its size in every $6.9$ days, without ever reaching 0. Half of the letters are there after $6.9$ days. But the mean is 10 days, because of the few that travel for a month. (This board is called **exponential**, and N1 has the tool for its integral.) If the postmaster says "half of our letters need less than a week", and Mr Edmund says "I wait ten days on average", then nobody is lying, and it is still a quarrel.

## The lamp and the long wall

The last customer of the day was the harbour master. On the quay stands a lamp that turns, and opposite is a straight wall, which runs along the coast in both directions for longer than anyone has walked. The lamp is a hundred paces from the wall. In the evening somebody gives it a push. It stops in any direction, all directions towards the wall alike, and throws a spot of light on the wall. The harbour master wanted a policy on the spot: 1 penny from the office for each hundred paces to the right of the middle, and 1 penny to the office for each hundred paces to the left.

"That is free," said Oliver. "Left is like right. It must balance at 0."

It sounded sensible. The carpenter began to make the board for it, thick in the middle and thinner on both sides, but a lamp that stands almost along the wall throws its spot far away, and so the board had no end on either side. At four o'clock it went out of the window. At half past five it reached the post office, where it knocked over a pile of express letters, and Mr Edmund did not send an apology.

![Figure 5. The lamp and the wall, seen from above. Equal steps of the angle make longer and longer steps on the wall.](figs/05-en.svg)

Meanwhile Alice asked for the pull of the right half alone. We measure in hundreds of paces. The thickness at $x$ is then $\frac1{\pi(1+x^2)}$, which is a result about angles that we take from the handbook. With it a machine can add up the strips from 0 to some mark:

| Right half up to the mark | 10 | 100 | 1000 | 10,000 |
|---|---:|---:|---:|---:|
| Pull | 0.73 | 1.47 | 2.20 | 2.93 |

Each new stretch is ten times as long as the last and adds the same amount again, about $0.73$. The reason is in the thickness. Ten times farther out, the wood is about a hundred times thinner. But the stretch is ten times as wide, and the wood on it is ten times as far from the finger, and that makes up for it. There are endlessly many such stretches, so the pull of the right half grows past every number. The left half does the same.

And now Oliver's 0 does not hold. Saw the endless board off at the same distance left and right, and what is left balances at 0. But saw it off on the right at twice the distance, and the sum of the pulls is $0.22$, however far out you go. At ten times the distance it is $0.73$. The spot has not changed, only the saw. A number that depends on where somebody saws is not a property of the lamp. So this board has **no mean**, although its two sides look the same.

![Figure 6. A machine drew 10,000 delays and 10,000 angles at random (start number 7) and took the average after each draw. The average delay settles near 20. The average place of the spot still jumps when a spot falls far out. This is an illustration and proves nothing.](figs/06-en.svg)

This is why the condition from 4.1 returns. Make all pulls positive and add them up over the whole line. Only if this is finite does the board have a mean. The harbour master did not get a policy. He got a cup of tea, and the carpenter got the board back, or as much of it as the post office would release.

## The road so far

![Figure 7. The way from the log to the price.](figs/07-en.svg)

Thus Mr Edmund had two methods. For things that he can count he takes the rod with hooks, and for things that flow he takes the board, and he had them written on two cards.

The next morning a lamp maker came in. "My lamps have oil for ten hours," he said. "Some do not light at all. They last exactly 0 hours. Some go out at any moment you like. And some burn to the end, exactly 10 hours. What is a lamp good for, on average?" Mr Edmund looked at the first card, and at the second card, and then at the back of both. What do you do with a number that is of both kinds?

## The mathematical secret

> Let the chance number $X$ have the thickness (density) $f$. This means that $\mathbb{P}(a\le X\le b)$ is the area under $f$ from $a$ to $b$.
>
> **Mean:** if $\displaystyle\int_{-\infty}^{\infty}\lvert x\rvert\,f(x)\,dx$ is finite, then $\displaystyle\mathbb{E}[X]=\int_{-\infty}^{\infty}x\,f(x)\,dx$. If it is not finite, $X$ has no mean. For $X\ge0$ one then writes $\mathbb{E}[X]=\infty$.
>
> **Flat board from $a$ to $b$:** the thickness is $\dfrac1{b-a}$, and the mean is $\dfrac{a+b}2$.
>
> **Exponential board, $\lambda>0$:** the thickness is $\lambda e^{-\lambda x}$ for $x\ge0$, and the mean is $\dfrac1\lambda$.
>
> **The lamp (Cauchy):** the thickness is $\dfrac1{\pi(1+x^2)}$, and there is no mean.

The letter $\lambda$, read "lambda", is a rate. The letters of the post have $\lambda=\frac1{10}$ for each day, and so their mean is 10 days. The number $e\approx2.718$ is the base of natural growth from N1.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Mean of a thickness | A finger under a wedge | Find a fair price for a time or a length |
| Strips | A saw that becomes finer | See that the integral is the old sum |
| Half point and balance point | The wedge falls on the thin side | Do not mix up "half of them" and "on average" |
| No mean | The board on its way to the post office | Test the pull of each side before you trust a symmetry |

## Think about it

1. Turn the wedge round, so that it is thin at 0 and thick at 60. Where does it balance, and why do you not have to calculate?
2. Why does Alice hang each strip from its left edge? What would happen if she hung all of them from the right edge?
3. A board begins at 1 and has the thickness $\frac1{x^2}$ for all $x\ge1$. Its area is 1. Does it have a mean?

::: {.answers}
**Answers.** 1. At 40. The wedge is the same, only seen in a mirror, so the finger is a third of the way from the thick end, 20 before 60. 2. From the left edge every price is too low, and from the right edge every price is too high, by at most one width. The truth is between them. Both ways lead to 20. 3. No finite one. The pull of a strip is $x\cdot\frac1{x^2}=\frac1x$ times its width. From 1 to 10, from 10 to 100 and so on, each stretch adds the same amount, as with the lamp. So the mean is infinite.
:::

## History notes

**A curve with a wrong name.** The outline of the lamp's board is old. Guido Grandi gave a construction for the curve in 1703 and later called it *versiera*, from a Latin word for a rope that turns a sail. Maria Gaetana Agnesi used this name in her Italian textbook of 1748. Her English translator, John Colson, took it for *l'aversiera*, "the witch" or "the she-devil", and in English the curve has been the "witch of Agnesi" since then. In 1824 Poisson used it for chances, and in 1853 Cauchy came back to it. Today the lamp's distribution, the one without a mean, carries Cauchy's name.

*Source: MacTutor, University of St Andrews: "Maria Gaëtana Agnesi"; Earliest Known Uses of Some of the Words of Mathematics, entries "Witch of Agnesi" and "Cauchy distribution".*
