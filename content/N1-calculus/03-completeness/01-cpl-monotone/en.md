---
title: The Water That Never Runs Over
form: 2
quote: "The water in lock one will stop where it stops. The office wishes to know this place by Friday."
by: "The Harbour Office, in red ink"
---

The form had nineteen boxes, and Kolumm had filled in eighteen of them. The nineteenth asked at what height the water in lock one comes to rest. He had written "somewhere", and the Harbour Office had sent the form back.

Kolumm keeps a stair of eleven locks beside the river. A lock is a stone box with a gate at each end. A boat goes in at the bottom, water is let in, and the boat rises until it can go on into the next box. He is a thin man with ink on both cuffs, and he told Alice, Oliver and Professor Abel why nobody would be going on today. In lock one the water follows the rule book. A bell rings each hour. At the first bell Kolumm lets in one metre of water, at the second a quarter of a metre, at the third a ninth, and at bell $n$ it is $\frac1{n^2}$ of a metre. The rule book has no last bell. After each bell he makes a chalk mark on the wall.

| Bell | Water let in (m) | Height of the mark (m) |
|---:|---:|---:|
| 1 | 1 | 1.000 |
| 2 | 1/4 | 1.250 |
| 3 | 1/9 | 1.361 |
| 4 | 1/16 | 1.424 |
| 5 | 1/25 | 1.464 |
| 10 | 1/100 | 1.550 |
| 100 | 1/10000 | 1.635 |

![Figure 1. Lock one with the marks of the first five bells. The edge of the wall is at 2 metres.](figs/01-en.svg)

How can anybody know that this water comes to rest, if nobody can say where?

## The marks keep one direction

The marks are a **sequence**: one number for each bell, $a_1,a_2,a_3$ and so on without end. No water ever leaves lock one, so each mark is at least as high as the mark before it. Such a sequence is called **increasing**. If each number is at most as large as the one before it, the sequence is **decreasing**. A sequence that keeps to one of the two directions is called **monotone**. It may stand still for a while. It may not turn round.

But increasing is not enough. If Kolumm let in half a metre at each bell, that water would keep one direction too, and it would be in his kitchen by evening.

So does the water of the rule book run over? The wall is two metres high. Up to now every mark has been lower than that, but Alice did not want to stand there until the last bell. She made a promise instead: *after bell $n$ at least $\frac1n$ of a metre is still free below the edge.*

After bell 1 it is true, for one metre is free. After bell 2 there should be a half, and there is three quarters. At bell 3 Kolumm lets in a ninth. What is left is

$$\frac34-\frac19=\frac{23}{36},\qquad\text{and that is more than}\qquad\frac13.$$

Alice did not want to do such a sum for every bell. So she looked at the promise itself. Before bell 3 at least a half was free. After it, a third is enough. A half less a third is a sixth, so Kolumm may take up to a sixth of a metre, and he takes only a ninth. The promise holds again.

![Figure 2. What the promise lets Kolumm use, and what he lets in. The orange bar is always the shorter one.](figs/02-en.svg)

It goes like this at every bell. From $\frac1{n-1}$ to $\frac1n$ the promise shrinks by

$$\frac1{n-1}-\frac1n=\frac{n-(n-1)}{(n-1)\,n}=\frac1{(n-1)\,n}.$$

Kolumm lets in $\frac1{n\cdot n}$, and that is less, because $n\cdot n$ is more than $(n-1)\,n$. If the old promise held, the new one holds too, whichever bell it is. There is always a little free wall, and the water never reaches the edge. The sequence is **bounded above**, and $2$ is an upper bound: a number that no mark ever passes.

## Oliver's shoes

Oliver took this to mean that the water would come to rest at the edge. To be near when it happened, he climbed down the ladder in the lock and sat on a rung with his shoes just over the water.

Let us call a height *dry* if no mark ever gets above it, at no bell whatever. Two metres is dry; Alice has just shown it. Oliver wanted the lowest place with dry shoes. He sat at $1.5$ metres, and bell 7 drove him away. He sat at $1.6$, and at bell 22 he emptied his shoes again. After that he sat a little below $1.7$, and there he stayed dry through the whole evening. It proved nothing. One wet shoe shows that a height is not dry. But no shoe can show that a height is dry, because the next bell is always still to come.

::: {.verse}
**The Sitter on the Ladder**

| He sat on a rung and his stockings got wet,
|     So he moved a bit up and sat down.
| "The bell," he remarked, "hasn't got to me yet,"
|     And it rang, and he moved, with a frown.
|
| Two metres is dry, but it's rather too high
|     For a person who likes to sit low.
| Which rung is the lowest that always stays dry?
|     It is there. But the shoes do not know.
:::

Is there a lowest dry height at all? This is a question about numbers and not about shoes, and Chapter 1 has answered it. The number line has no gaps: if a collection of numbers has an upper bound, it has a lowest upper bound, its **supremum**. The marks have the upper bound $2$. So there is a lowest dry height, and we call it $s$. We do not know how high $s$ is. We know that it is there.

![Figure 3. Wet heights and dry heights. The border between them is s, the lowest height that stays dry for ever. The picture begins at 1.4 metres.](figs/03-en.svg)

## The water comes to rest at s

What does it mean that the water comes to rest at $s$? The surface never stands quite still. Kolumm lets in some water at each bell, so the marks go on rising, and none of them is ever exactly at $s$. But they come as near to $s$ as you like, and they stay that near. It is the bet of the last chapter. You name how near, as small as you like. I name a bell from which on every mark is that near to $s$. If I can always answer, then $s$ is the **limit** of the marks, and one says that they converge to $s$.

"A hundredth of a metre," said Kolumm.

Alice looked at the height $s-0.01$. It is lower than $s$, and $s$ is the *lowest* dry height. So $s-0.01$ is not dry, which means that some mark gets above it. Let that be the mark of bell $N$. From then on the marks can't go down, so all later ones are above $s-0.01$ too. And none of them is above $s$, because $s$ is dry. From bell $N$ on every mark lies in the last hundredth below $s$, and the bet is won.

Nothing in this depends on the hundredth. Take any width in its place and call it $\varepsilon$, the Greek letter epsilon. It may be as small as you like, but not zero. The three steps are the same:

$$s-\varepsilon<a_N\le a_n\le s\qquad\text{for all }n\ge N.$$

![Figure 4. One mark gets into the band below s. After that no mark can leave it.](figs/04-en.svg)

The order of the moves matters. If Alice had to name her bell first, Kolumm would look at the mark of that bell, which is still a little below $s$, and ask for less than that little. She would lose each time.

This is the **monotone convergence theorem**: a sequence that increases and is bounded above converges, and its limit is its supremum. It asks for two things, and it needs both.

| The water | Keeps one direction? | Stays below some height? | What becomes of it |
|---|---|---|---|
| Lock one, by the rule book | yes | yes, below 2 m | It comes to rest |
| Half a metre at each bell | yes | no | It passes every height you can name |
| Up to 2 m, down to 1 m, up again | no | yes | It never comes to rest |

![Figure 5. The three waters of the table. Only the first one has both properties.](figs/05-en.svg)

Look at the second row once more. If an increasing sequence has no upper bound, then for each height that you name there is a mark above it, and all later marks are above it as well. So it goes to infinity. A monotone sequence has only these two ways to end.

Now Kolumm knew that lock one comes to rest. The theorem does not say at what height, nor how large $N$ is. He dipped his pen and wrote in the nineteenth box: "At $s$."

## Water that only falls

All this can be turned upside down. A decreasing sequence that stays above some number converges too, namely to its greatest lower bound, the **infimum**.

Kolumm had a use for it. He needed a square cloth of exactly two square metres to cover the well, and nobody knew how long its side had to be. A cloth $2$ metres long and $1$ metre wide has the right area and the wrong shape. The side of the square lies somewhere between $2$ and $1$, so take the middle, $1.5$. For the right area the other side must then be $2:1.5$, about $1.333$. Take the middle again, and so on. From a side $x$ one goes to the side $\frac12\left(x+\frac2x\right)$.

| Step | One side (m) | The other side (m) |
|---:|---:|---:|
| 1 | 2 | 1 |
| 2 | 3/2 = 1.5 | 1.333333 |
| 3 | 17/12 = 1.416667 | 1.411765 |
| 4 | 577/408 = 1.414216 | 1.414211 |

![Figure 6. Three cloths of two square metres. The long side falls, the short side rises, and the shape goes to a square.](figs/06-en.svg)

Why does the long side only fall? Look at the middle of the two sides, and make a square with it. That square is larger than the cloth:

$$\Bigl(\frac{x+\frac2x}2\Bigr)^2-2=\Bigl(\frac{x-\frac2x}2\Bigr)^2>0.$$

So the new side is again too long. The other side is then too short, because the area is exactly $2$. The middle of a long side and a short side is less than the long one. So the next side is lower again. The sides fall and never go below $1$, and by the theorem they have a limit $L$.

And now that there is a limit, one can find it. When $x$ is very near $L$, then $\frac2x$ is very near $\frac2L$, and the new side is very near $\frac12\left(L+\frac2L\right)$. But the new sides go to $L$ as well. Marks can't come to rest at two different heights, so

$$L=\frac12\Bigl(L+\frac2L\Bigr).$$

That gives $L=\frac2L$, so $L^2=2$. The side is $\sqrt2$.

Each side in the table is a fraction, and no fraction has the square $2$. On a wall that knew only fractions, these marks would fall and be bounded, and they would have nowhere to rest. The theorem holds because the number line has no gaps.

## First whether, then where

Oliver liked the trick with $L$. He tried it on a lock in which each mark is twice as high as the one before: $1,2,4,8$ and so on. In the end $L=2L$, so $L=0$. "It comes to rest at the bottom," he called from the ladder, with the water at his chin.

His sum was right. If this water had a limit, the limit would be $0$. But the sum cannot find out whether there is one. That question comes first, and for it one needs the direction and the bound.

## The road so far

![Figure 7. From the chalk marks to the nineteenth box.](figs/07-en.svg)

::: {.verse}
**The Nineteenth Box**

| It only climbs. It has a lid.
|     So somewhere it must stay.
| Name me how near, and then a bell
|     Will bring it all that way.
|
| Without the lid it climbs for good.
|     If up and down it goes,
| The lid alone won't make it rest,
|     As every harbour knows.
|
| So ask it first if it will rest,
|     And only then ask where.
| The sum will gladly name a place
|     For rest that isn't there.
:::

Oliver hung his socks over the gate of lock two. A contract was nailed to it, about water that is lent at one hundred percent interest. "Payable in as many parts as the keeper likes," it said at the bottom. If Kolumm asks for more and more parts, does the water in lock two rise over everything, or does this one stop too, and at which number?

## The mathematical secret

> **Monotone.** A sequence $(a_n)$ is increasing if $a_n\le a_{n+1}$ for all $n$, decreasing if $a_n\ge a_{n+1}$ for all $n$, and monotone if it is one of the two.
>
> **Monotone convergence theorem.** An increasing sequence that is bounded above converges, and $\lim a_n=\sup a_n$. A decreasing sequence that is bounded below converges, and $\lim a_n=\inf a_n$. So a monotone sequence converges exactly when it is bounded.
>
> **Without a bound** an increasing sequence tends to $\infty$.
>
> **Sequences with a rule** $a_{n+1}=f(a_n)$: first show a bound and a direction, and then find $L$ from $L=f(L)$, where $f$ must be continuous at $L$.

The sign $\sup$ is read "supremum" and stands for the lowest upper bound, and $\inf$ for the greatest lower bound. Continuous means that $f(a_n)$ goes to $f(L)$ when $a_n$ goes to $L$. For the rule of the cloth this is true because $L$ is not $0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Monotone | Marks that never turn round | One look at the direction instead of a look at everything |
| Bounded above | Free wall after each bell | It takes away the way to infinity |
| Supremum | The lowest place with dry shoes | It names the place before anybody has seen it |
| Convergence | A band that no mark leaves again | To be sure without knowing where |
| $L=f(L)$ | The cloth that becomes a square | Find the place, when there is one |

## Think about it

1. A sequence starts with $a_1=1$, and the next number is always $\sqrt{2+a_n}$. It begins $1,\ 1.732,\ 1.932,\ 1.983$. Show that it stays below $2$ and increases. Where does it go?
2. In the proof the marks of lock one were not allowed to go down. At which step does the proof break if they may?
3. A sequence increases, and all its numbers are below $5$. Must its limit be $5$? Can its limit be $5$?

::: {.answers}
**Answers.** 1. If $a_n<2$, then $2+a_n<4$, and its root is below $2$ again. If $0<a<2$, then $a^2<2a<2+a$, so $a$ is less than the root of $2+a$, and the sequence increases. So there is a limit $L$, and $L=\sqrt{2+L}$ gives $L^2=2+L$, that is $L=2$ or $L=-1$. All its numbers are positive, so it is $2$. 2. At the step from bell $N$ to the later bells. One mark still gets above $s-\varepsilon$, but the next one could be lower again. 3. It need not be: lock one stays below $5$ too. It can be: $5-\frac1n$ increases, is always below $5$, and goes to $5$.
:::

## History notes

**A flight of eight.** On the Caledonian Canal in Scotland, Thomas Telford had to bring ships up by ninety feet in a short distance. He built eight large locks close together on the side of a hill and named them Neptune's Staircase. The works there took many years. At the other end of the canal the ground was mud. So the builders threw a great load of earth and stones on it, let it settle for twelve months, and only then dug the shaft for the lock. They too had to wait until something came to rest.

*Source: Samuel Smiles, "The Life of Thomas Telford", Project Gutenberg, ebook 939.*

**The side of 720.** Heron of Alexandria describes the way of the cloth in his book *Metrica*, with the number $720$. The next square number is $729$, with the side $27$. Divide $720$ by $27$, which gives $26\frac23$, and take the middle of the two, $26\frac56$. Its square is $720\frac1{36}$. If somebody wants a smaller difference, Heron says, he should begin again with $26\frac56$ in place of $27$. According to MacTutor the Babylonians knew this way two thousand years before him.

*Source: J. J. O'Connor and E. F. Robertson, "Heron of Alexandria", MacTutor.*
