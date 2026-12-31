---
title: Up and Down, Left and Right
form: 2
quote: "I have been round this pool so often that I am down to half my size."
by: "The soap"
---

The two tanks behind the wall had been quarrelling for sixty years, and they did it by strict rules.

They stood side by side in the dark, tank 3 behind the third tap and tank 4 behind the fourth, joined by a chain and a crooked pipe. On each of them was a red mark at half height. The plumber measured everything from this mark: a level of 0.5 is half a metre above it, a level of −0.5 half a metre below. Then she wrote down the rules of the quarrel.

*Tank 4 rises by as many metres per minute as the level of tank 3 says. Tank 3 falls by as many metres per minute as the level of tank 4 says.* If a level is negative, everything turns round: when tank 3 is below its mark, tank 4 sinks, and when tank 4 is below its mark, tank 3 rises.

One feeds the other, and is robbed for it. At the start tank 3 stands one metre above the mark, and tank 4 exactly at the mark. What will the levels be after $x$ minutes?

![Figure 1. Both tanks at the start and one minute later. The arrows say how each level changes.](figs/01-en.svg)

## Who pays whom

With the first tap we counted what each pipe brings and what it asks for. The same way works here. Only the bills go back and forth.

At the start tank 3 has 1. So tank 4 rises by 1 metre per minute, and after $x$ minutes it has $x$. Now tank 3 has to pay for these $x$: it falls with the speed $x$, and that makes $\frac{x^2}2$ less. But if tank 3 has less, tank 4 rises more slowly, and it lacks $\frac{x^3}{6}$. As tank 4 lacks something, tank 3 falls more slowly, and gets $\frac{x^4}{24}$ back. And so on.

They are the pipes of the first tap once more, $\frac{x^n}{n!}$. The even ones go to tank 3, the odd ones to tank 4, and the signs come in pairs: twice plus, twice minus.

![Figure 2. The pipes of the first tap, dealt out to the two tanks. Each pays for the one before it.](figs/02-en.svg)

$$
\begin{aligned}
\cos x&=1-\frac{x^2}{2}+\frac{x^4}{24}-\frac{x^6}{720}+\cdots\\
\sin x&=x-\frac{x^3}{6}+\frac{x^5}{120}-\frac{x^7}{5040}+\cdots
\end{aligned}
$$

The level of tank 3 is called the **cosine** of $x$, and the level of tank 4 is the **sine** of $x$. Both sums have a total for each $x$, because without the minus signs they are parts of the sum of the first tap, and that one has a total (Chapter 4). And both obey the rules of the quarrel, because Chapter 15 lets us take the slopes term by term:

$$
\sin' x=\cos x,\qquad \cos' x=-\sin x .
$$

Alice knew the two names from school. There they belong to a triangle with an angle. Here there is no triangle and no angle, only a clock, and $x$ is a number of minutes. Whether they are the same sine and cosine must stay open for now. We use nothing about them except the two sums.

After one minute three pipes are enough to see the tanks nearly at their places: $1-0.5+0.0417$ is 0.5417, and tank 3 stands at 0.5403.

## A cake of soap

Nobody can look at two tanks at once. So the plumber led two rods from the tanks to the round pool in the middle of the room, under its floor. Tank 3 pushes a magnet to the right or to the left, tank 4 pushes it up or down on her plan, always by the level of the tank in metres. On top, in the shallow water, a cake of soap with a nail in it follows the magnet. The drain is in the middle, and there both levels are 0.

They opened the taps. The soap set off, one metre to the right of the drain, and swam upwards on the plan. Oliver wanted to wash his hands. He sat down on the cover of the drain, from which his arm reached 80 centimetres in each direction, and waited until the soap would come nearer.

| Minute $x$ | To the right, $\cos x$ | Up, $\sin x$ | $\cos^2x$ | $\sin^2x$ |
|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 1 | 0 |
| 1 | 0.5403 | 0.8415 | 0.2919 | 0.7081 |
| 2 | −0.4161 | 0.9093 | 0.1732 | 0.8268 |
| 3 | −0.9900 | 0.1411 | 0.9801 | 0.0199 |
| 4 | −0.6536 | −0.7568 | 0.4272 | 0.5728 |
| 5 | 0.2837 | −0.9589 | 0.0805 | 0.9195 |
| 6 | 0.9602 | −0.2794 | 0.9219 | 0.0781 |

After six minutes he had turned round once and had no soap. Alice added the last two columns, line by line. She got 1 each time.

![Figure 3. The soap at the minutes 0 to 6, seen from above. In the middle sits Oliver, and the grey ring is as far as he can reach.](figs/03-en.svg)

By Pythagoras, $\cos^2x+\sin^2x$ is the square of the distance from the drain. So the soap kept its distance of one metre at each of these seven moments. But between them? A table cannot say. The rules can. By the product rule, the slope of $\cos^2x$ is $2\cos x\cdot(-\sin x)$, and the slope of $\sin^2x$ is $2\sin x\cdot\cos x$. What one square gains, the other one loses:

$$
(\cos^2x+\sin^2x)'=-2\cos x\sin x+2\sin x\cos x=0 .
$$

A quantity whose slope is always 0 does not change; that was shown in Chapter 8. At the start it is 1. So it is 1 for ever:

$$
\cos^2x+\sin^2x=1 .
$$

Oliver could have stayed on the drain for a year. (The plumber threw him a second piece.)

::: {.verse}
**Oliver on the Drain**

| "It has to come to me," he said,
|     "If I sit still and wait."
| It passed him on the right at six,
|     And at the top at eight.
|
| It never hurried, never stopped,
|     It never came in reach.
| So wait, if you have time to wait.
|     A soap is hard to teach.
:::

## Minute ten

Neither level can ever be more than 1 or less than −1, for a square cannot be larger than 1 if the other one is not negative. That sounds harmless. Now look at what the pipes bring to tank 4 at minute 10:

| Pipe | It brings, in metres | Sum so far |
|---:|---:|---:|
| 1 | 10 | 10 |
| 3 | −166.67 | −156.67 |
| 5 | 833.33 | 676.67 |
| 7 | −1984.13 | −1307.46 |
| 9 | 2755.73 | 1448.27 |
| 11 | −2505.21 | −1056.94 |
| 13 | 1605.90 | 548.97 |
| 19 | −82.21 | −16.81 |
| 29 | 0.01 | −0.54 |

Two and a half kilometres up, two and a half kilometres down. Whoever sees this list for the first time expects a flood. But after pipe 9 the terms get smaller, the jumps die away, and with pipe 29 the level is −0.54. In the end it is −0.544.

Nothing in the list itself tells you that the monsters will cancel so well. The soap tells you, because it has to be somewhere on its ring at minute 10 too. *Large terms say nothing about a large sum when the signs change.*

![Figure 4. Tank 4 at minute 10, pipe by pipe: the sum after each pipe. All the leaps end at −0.544.](figs/04-en.svg)

![Figure 5. Both levels from minute 0 to minute 10. Neither leaves the strip between −1 and 1.](figs/05-en.svg)

## Two runs, one after the other

Alice knew the levels at minute 1. Can one get those at minute 2 from them, without any pipe? Her first try was to take the double. That gives 1.683 for tank 4, and no level is higher than 1.

Now think of two starts. If the soap starts at the right, at $(1,0)$, it is at $(\cos x,\sin x)$ after $x$ minutes. If it starts at the top, at $(0,1)$, it is at $(-\sin x,\cos x)$. Check it with the rules: the slope of $-\sin x$ is $-\cos x$, minus the second level, and the slope of $\cos x$ is $-\sin x$, the first level. And at $x=0$ it is $(0,1)$.

At minute $y$ the soap is at $(\cos y,\sin y)$. That is $\cos y$ times the first start plus $\sin y$ times the second. Let it swim for $x$ more minutes. The rules let us multiply levels by a fixed number and add them up. So the soap is now at $\cos y$ times the first run plus $\sin y$ times the second run:

$$
\begin{aligned}
\cos(x+y)&=\cos x\cos y-\sin x\sin y,\\
\sin(x+y)&=\sin x\cos y+\cos x\sin y .
\end{aligned}
$$

![Figure 6. The place at minute y is a mixture of two starts. After x more minutes it is the same mixture of the two runs.](figs/06-en.svg)

There is one gap in this. Two pairs of levels obey the same rules and start at the same place. Must they stay together? Yes, and the soap has shown us why. The differences of the levels obey the rules as well, so the sum of their squares never changes, and at the start it is 0. Then it is always 0, and there is no difference. *One law and one start allow one motion.*

For minute 2 this gives $2\cdot0.8415\cdot0.5403=0.9093$ for tank 4, and $0.2919-0.7081=-0.4162$ for tank 3. The table has −0.4161, for we calculated with rounded numbers. From minute 2 one gets minute 4 in the same way, then minute 8. Astronomers have made long tables with rules of this kind since ancient times: a few values with much work, and then all the others by adding.

## The road so far

![Figure 7. From the rules of the quarrel three roads go out.](figs/07-en.svg)

At minute 6 the soap was almost where it had started, but not exactly. Will it ever pass there again? Alice looked at the level of tank 3. It had been 0.54 at minute 1 and −0.42 at minute 2. So somewhere in between, tank 3 was exactly at its mark, and the soap stood exactly up from the drain on the plan. She asked the plumber for the time of this moment. The plumber said that it was a number with a famous relative, and that nobody would get it from her without work. Which number is it?

## The mathematical secret

> **Definition.** For each real $x$:
>
> $$
> \cos x=\sum_{k=0}^{\infty}\frac{(-1)^kx^{2k}}{(2k)!},\qquad \sin x=\sum_{k=0}^{\infty}\frac{(-1)^kx^{2k+1}}{(2k+1)!} .
> $$
>
> **Rules.** For all real $x$ and $y$: $\sin'=\cos$ and $\cos'=-\sin$; $\cos^2x+\sin^2x=1$; and
>
> $$
> \begin{aligned}
> \cos(x+y)&=\cos x\cos y-\sin x\sin y,\\
> \sin(x+y)&=\sin x\cos y+\cos x\sin y .
> \end{aligned}
> $$

How to read the signs: $\cos^2x$ is short for $(\cos x)^2$. The factor $(-1)^k$ is 1 for even $k$ and $-1$ for odd $k$, and $2k$ and $2k+1$ run through the even and the odd numbers.

For the proof of the last two rules, keep $y$ fixed and let $g(x)$ and $f(x)$ be the left side minus the right side, in the first line and in the second. Then $f'=g$ and $g'=-f$, so $(f^2+g^2)'=2fg-2gf=0$. For $x=0$ both are 0. So $f^2+g^2=0$ for all $x$, and $f=g=0$.

For $0\le x\le2$ the terms get smaller from the second one on, and the signs change. So the value lies between any two sums that follow one another (Chapter 4):

$$
1-\frac{x^2}{2}\le\cos x\le1-\frac{x^2}{2}+\frac{x^4}{24},\qquad x-\frac{x^3}{6}\le\sin x\le x .
$$

The cosine has only even powers, so $\cos(-x)=\cos x$. The sine has only odd ones, so $\sin(-x)=-\sin x$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\sin'=\cos$, $\cos'=-\sin$ | Two tanks quarrel by rules | Everything else follows from it |
| The two sums | The pipes of tap 1, dealt out in turn | Calculating values |
| $\cos^2x+\sin^2x=1$ | Oliver sits on the drain | Both stay between −1 and 1 |
| Slope 0 everywhere | What one gains, the other loses | To show that something never changes |
| Large terms, small sum | Two and a half kilometres up and down | Not to be afraid of minute 10 |
| Rules for $x+y$ | A mixture of two starts | New values from old ones |

## Think about it

1. Use three pipes for tank 4 to find $\sin\frac12$. How large can the error be at most?
2. The plumber starts the quarrel with tank 3 at 3 metres and tank 4 at 4 metres above the mark. How far from the drain does the soap swim?
3. Oliver changes the chain by mistake, and now tank 3 *rises* by as much as tank 4 says. Which sums come out for a start with 1 and 0? Does the soap still keep its distance?

::: {.answers}
**Answers.** 1. $\frac12-\frac1{48}+\frac1{3840}=0.479427$. The next pipe would take away $\frac{1}{128\cdot5040}$, less than two millionths, and the error is not larger than that. 2. The square of the distance is $9+16=25$, and by the rules it does not change. So the soap stays 5 metres from the drain. The pool should be large enough. 3. Then nothing is ever taken away. All signs are plus: tank 3 gets $1+\frac{x^2}2+\frac{x^4}{24}+\cdots$ and tank 4 gets $x+\frac{x^3}6+\cdots$. Together they are the first tap. The levels grow without end, and the soap leaves the pool. (We shall meet these two sums again three tales from now.)
:::

## History notes

**A fold by mistake.** The word sine was born from a chain of misunderstandings. In India, about the year 500, Aryabhata made tables of half chords and used the word *jya* for them. The Arabs took over the word by its sound, as *jiba*, which has no meaning. Later writers made it *jaib*, and this is a real word: a fold. Translators into Latin therefore wrote *sinus*, which means fold as well. The two endless sums come from India too. Madhava found them around 1400, more than two hundred years before they were found again in Europe.

*Source: J. J. O'Connor and E. F. Robertson, "Trigonometric functions" and "Madhava", MacTutor History of Mathematics, University of St Andrews.*
