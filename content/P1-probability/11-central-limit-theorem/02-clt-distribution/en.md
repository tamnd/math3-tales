---
title: When Are Two Curves Nearly One?
form: 2
quote: "I have carried cheese up both of them. The knees know the difference. The cheese does not."
by: "The donkey on the harbour ramp"
---

Two ways lead from the harbour up to the market, and they lie side by side like an old married couple. The left one is a stair of twenty stone steps, and the right one is a smooth ramp for the carts. They begin at the same post and end at the same post, and from a ship one sees a single line. The donkey that carries the cheese has looked more closely, because it walks with its nose near the ground: the stair is nothing but corners, and the ramp has not got one. At the foot of the two stood the market master with his slate. Since yesterday it said that a heap of bars was *nearly* the hill, and he would not sleep well before he knew what he had written. When may a thing with corners say that it is nearly a thing without any?

![Figure 1. The stair and the ramp. They begin and end at the same places, and only one of them has corners.](figs/01-en.svg)

## One and nought

At the clock stall by the pin board there are two clocks, and each has a single hand that goes round once in a minute. The hand of the first clock glides. The hand of the second clock jumps from mark to mark. It has sixty marks and rests one second on each.

Somebody looks up at the clocks at a moment that he did not choose. We assume that no moment of the minute is preferred. Then the gliding hand can be anywhere on the dial, and the chance that it stands in some piece of the dial is the length of this piece, as a part of the whole round. A single point has no length, so its chance is 0. The jumping hand stands on one of its sixty marks, and each of them has the chance 1/60.

![Figure 2. The gliding hand can stand anywhere. The jumping hand stands on one of its marks. Twelve marks are drawn here, so that one can see them.](figs/02-en.svg)

Do the two hands have nearly the same law? The market master went to work like an honest man and compared them place by place. That the hand stands exactly at the half has the chance 1/60 for one clock and 0 for the other. This is a small difference, and he was pleased. Then he asked for the chance that the hand stands on one of the marks. For the jumping hand it is 1. For the gliding hand it is 0, because sixty points have no length either. Two chances cannot be further apart than that.

He sent for a better clock with 600 marks. The answer was 1 and 0. He sent for one with 6000 marks, whose jumps nobody in the market could see, and the answer was 1 and 0 again. It was the question that had to go. So Alice asked another one: how large is the chance that the hand has come **at most** as far as a certain place?

| The hand stands | 60 marks | 600 marks | Gliding |
|---|---:|---:|---:|
| exactly at the half | 1/60 | 1/600 | 0 |
| on one of the marks | 1 | 1 | 0 |
| at most at a quarter | 16/60 = 0.267 | 151/600 = 0.2517 | 0.25 |
| at most at the half | 31/60 = 0.517 | 301/600 = 0.5017 | 0.5 |
| at most at three quarters | 46/60 = 0.767 | 451/600 = 0.7517 | 0.75 |

(The 16 is right: from the mark 0 to the mark 15 there are sixteen marks.) In the last three rows the clocks come together. The chance of "at most $x$", for each place $x$, is the **distribution function**, which we know from chapter 3. If one draws it for the two clocks, the picture looks strangely familiar.

![Figure 3. The chance that the hand has come at most as far as x. Twelve marks give a stair, and the gliding hand gives a ramp.](figs/03-en.svg)

The stair is never lower than the ramp, and never higher by more than one step. With sixty marks a step is 1/60, with 6000 marks it is 1/6000. This is how we shall compare laws from now on: not by single places, but by the chance of "at most $x$".

## The baker who opens at nine

It would be simple to end here and to say: laws come near to a law if this happens for each $x$. The baker prevents it. The stalls of the market open at nine. The baker, who had never managed this, had promised to improve, and he improves by a rule: on day number $n$ he opens $1/n$ of an hour after nine. The market master keeps a list with two questions for each day. Alice has carried it on for the days to come, and in the last row stands a punctual baker.

| Day | Opens after nine by | Open at 9:06? | Open at nine? |
|---:|---:|---|---|
| 1 | 60 minutes | no | no |
| 2 | 30 minutes | no | no |
| 10 | 6 minutes | yes | no |
| 60 | 1 minute | yes | no |
| 3600 | 1 second | yes | no |
| punctual | 0 | yes | yes |

Any reasonable person would say that this baker comes nearer and nearer to a punctual one. For each time after nine the two answers agree from a certain day on, and for each time before nine they agree from the start: both are closed. But at nine itself the list says no, and no, and no, and it will say so for ever.

![Figure 4. The chance that the baker is open at the time x. It is 0 or 1, because he leaves nothing to luck. The steps come nearer to the step of the punctual baker, but at nine they never reach the point.](figs/04-en.svg)

What is so bad about nine? It is the one place where the distribution function of the punctual baker jumps, from 0 up to 1. The whole chance hangs on a single moment there, and if one is late by a second, one loses all of it. So we do not ask at a jump of the limit. We lose nothing by this, since the places just before and just after it tell the story. Now the idea is complete. Laws **converge in distribution** to a law, if their chances of "at most $x$" tend to its chance of "at most $x$", for each $x$ at which the limit does not jump. The normal curve has a distribution function without any jump. For the hill we may therefore ask at each $x$, and that is what the theorem of 11.1 says.

::: {.verse}
**The Baker Improves**

| "I'll open at nine," said the baker, "you'll see!"
|     And he opened at ten, with a yawn.
| At half past nine on day number two;
|     On the third, twenty minutes were gone.
|
| On the sixtieth day he was one minute late,
|     And nobody minded at all,
| But the slate said "No" to the question "At nine?",
|     And it hung for us all on the wall.
|
| "Then ask me a little bit later," he said,
|     "Or ask me a little before.
| At nine there's a jump, and a jump is no place
|     To measure a man or a door."
:::

## Nine chalk marks

Alice was not content. At each place the gap becomes small, she said, but each place has its own patience. Could there not always be some place where it is still bad, today here and tomorrow there, like a mouse under a carpet? The market master turned pale. There are infinitely many places, and it was only a week to the fair.

Oliver borrowed the chalk, walked up the ramp and made nine marks on it, at 1/10, 2/10 and so on up to 9/10 of the height. "These will do," he said, and he was right. Let us see why. Both ways only go up. This is so for each distribution function: if $x$ grows, "at most $x$" allows more cases, so its chance cannot fall. Between two marks that are neighbours the ramp rises by 1/10. Suppose that at each of the nine marks the stair and the ramp differ by at most $m$. Between two marks the stair is not lower than at the lower mark and not higher than at the upper one. It is caught there, and it cannot be further from the ramp than $m+\frac1{10}$. At the bottom and at the top both ways are at 0 and at 1, so these ends are as good as marks.

![Figure 5. Between two chalk marks the stair is caught in a box. The box is higher than the ramp needs by at most m above and by at most m below.](figs/05-en.svg)

For nine places one can wait until the slowest of them is ready, so $m$ becomes as small as we like. If 1/10 is too much for somebody, he makes 99 marks and gets 1/100. Hence: if the limit has no jump, then not only each single gap goes to 0, but also the **largest gap** of all. This is a theorem of George Pólya, and the mouse has to leave the carpet.

Now one can measure the hill. Toss $n$ coins, write $+1$ for a head and $-1$ for a tail, add up, and divide by $\sqrt n$. This is the standardized sum of 11.1, because one such number has the mean 0 and the spread 1. Its stair stands beside the smooth area of the normal curve.

![Figure 6. The stairs of 4, 16 and 64 coins, and the ramp that belongs to the normal curve.](figs/06-en.svg)

The gap is largest in the middle, as one finds when one goes through all the steps. There the stair jumps by the chance of "as many heads as tails". Left and right are alike, so the ramp passes through the step at half its height, and the largest gap is one half of the jump. For 4 coins, 6 of the 16 ways have two heads, like the 6 ways to box 2 on Alice's little board. The jump is $6/16=0.375$, and the gap is 0.1875.

| Coins | Chance of as many heads as tails | Largest gap |
|---:|---:|---:|
| 4 | 0.3750 | 0.1875 |
| 16 | 0.1964 | 0.0982 |
| 64 | 0.0993 | 0.0497 |
| 256 | 0.0498 | 0.0249 |

For four times as many coins the gap is about half as large. The market master breathed again. From now on "nearly" meant on his slate that somebody can name the largest gap.

## Through the magnifying glass

He made one more mistake, and it is a common one. He thought that two numbers with nearly the same law are nearly the same number. Toss a hundred coins and count the heads, and count the tails too. The two counts have exactly the same law, so their gap is 0 at each place. But if there are 60 heads, there are 40 tails. A law tells how the chances are spread out over the numbers, and it does not tell which number comes today.

What is all this good for? A law that is nearly the hill stays so if one shifts it or stretches it, as long as the hill is shifted and stretched in the same way. So we may go back from the ruler of 11.1 to real buns. The mean number of buns for each customer is the total of $n$ turns divided by $n$, and this is

$$1+\frac{1.55}{\sqrt n}\cdot Z_n.$$

For 100 customers this is a small hill around 1 with the spread 0.155, and for 10 000 customers the spread is 0.0155. The hill becomes narrower and narrower, and its stair becomes a single step at 1, like the stair of the baker. That is the weak law of chapter 10: the mean settles down. But put a magnifying glass over the 1 that enlarges $\sqrt n$ times, and the small errors do not vanish. They have the shape of the hill.

![Figure 7. The mean of 25, 100 and 400 customers. Above, on the true scale, it draws together at 1. Below, enlarged 5, 10 and 20 times, it keeps its width and becomes the hill.](figs/07-en.svg)

## The road so far

![Figure 8. The way from the two clocks to the largest gap.](figs/08-en.svg)

::: {.verse}
**Two Ways up the Hill**

| The ramp goes up like a line in the sand,
|     The stair with a stop and a start.
| But cut every step into ten little steps,
|     And who can tell them apart?
|
| Don't ask for the stones where a foot may stand,
|     For there they will never agree.
| Just ask of them both, at each place, how high,
|     And write down the gap you see.
|
| And if the ramp never leaps on its way,
|     Nine marks with a chalk will do,
| For what goes up, and only goes up,
|     Is caught between every two.
:::

For 256 coins a machine had added up all the ways. In the evening the market master emptied his till, and there lay a thousand coins. How large is the jump in the middle now, and can one find it with nothing but a pencil?

## The mathematical secret

> **Convergence in distribution.** Let $F_n(x)=\mathbb P(X_n\le x)$ and $F(x)=\mathbb P(X\le x)$. The laws of $X_n$ converge in distribution to the law of $X$, written $X_n\xrightarrow{d}X$, if $F_n(x)\to F(x)$ for each real $x$ at which $F$ does not jump.
>
> **Pólya's theorem.** If $X_n\xrightarrow{d}X$ and $F$ has no jump at all, then the largest gap goes to 0:
>
> $$\sup_x|F_n(x)-F(x)|\to0.$$
>
> **Shift and stretch.** If $Z_n\xrightarrow{d}Z$, $a_n\to a>0$ and $b_n\to b$, then $a_nZ_n+b_n\xrightarrow{d}aZ+b$.
>
> **The central limit theorem in this language:** $Z_n\xrightarrow{d}Z$, where $Z$ has the normal law with the mean 0 and the spread 1.

How to read the signs: $X_n$ is the number of the clock with $n$ marks, or the opening time of the baker on day $n$, and $F_n$ is its stair. The letter $d$ over the arrow comes from "distribution". It reminds us that only the laws come near one another, and not the numbers. The sign $\sup$ means the least height that no gap exceeds. In the story it was "the largest gap". The third rule says that a change of the ruler does no harm, also if the ruler itself still changes a little with $n$. We take it on trust. Its proof uses the same trick as the chalk marks: a stair is caught between two places near $x$ at which the limit does not jump.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Ask for "at most x" | A stair and a ramp seen from a ship | Compare a law of single points with a smooth one |
| Leave out the jumps of the limit | The baker who is never open at nine | Do not call a good limit a bad one |
| Largest gap, theorem of Pólya | Nine chalk marks on the ramp | Give one number for "nearly", valid at all places |
| Near laws, not near numbers | 60 heads and 40 tails | Do not promise too much for today |
| The factor root of n | A magnifying glass over the mean | See the errors that the law of large numbers hides |

## Think about it

1. On day $n$ another baker opens $1/n$ of an hour **before** nine. At which times does his chance of being open tend to that of the punctual baker? Is nine a problem for him too?
2. A clock has 12 marks. How large is the gap between its stair and the ramp at most?
3. Someone says: "The numbers on the slate have nearly the normal law, so each of them is nearly 0." What would the donkey answer?

::: {.answers}
**Answers.** 1. At all times. At nine he is open on each day, so his answer is yes, like that of the punctual baker. A jump of the limit can be harmless, but one cannot rely on it. 2. At most one step, 1/12. 3. That a law says how the numbers are scattered, and not where each one lies. About 32 of 100 such numbers lie further than 1 from the 0, as the table of 11.1 shows.
:::

## History notes

**Who called it central?** In 1920 George Pólya wrote a paper in German on the "zentraler Grenzwertsatz" of the calculus of probability, in the Mathematische Zeitschrift, volume 8. Jeff Miller's list of the first uses of mathematical words says that he apparently coined the name there. The word "central" did not mean the middle of a curve. It meant that the theorem has a central place in the theory. In English the list finds "central limit theorem" in 1937, in a book by Harald Cramér.

*Source: J. Miller, Earliest Known Uses of Some of the Words of Mathematics (C), MacTutor, University of St Andrews.*

**Three times normal.** The same collection tells that the name "normal" for the curve was used independently by three people: Charles Peirce in 1873, Wilhelm Lexis in 1877 and Francis Galton in 1877.

*Source: J. Miller, Earliest Known Uses of Some of the Words of Mathematics (N), MacTutor, University of St Andrews.*
