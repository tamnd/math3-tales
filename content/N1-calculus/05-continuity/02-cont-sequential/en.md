---
title: Ask the Walkers
form: 2
quote: "My colleague is honest, careful and mistaken. He has written the same about me."
by: "The second inspector, last line of his report"
---

The two inspectors had looked at the same sheet through the same magnifying glass, and since that day they had not exchanged a word. Their reports lay one above the other in Gelsoth's cupboard, with a piece of cardboard between them.

The sheet came from the day when the miller upstream had played with his gate. The water went up and down between $230$ and $250$ centimetres, slowly at first, then faster, and faster still towards noon. At noon the pen gave up. After noon the paper is empty, so noon has neighbours only on one side.

![Figure 1. The sheet of the quarrel. The nearer to noon, the shorter the waves, and all of them are equally high.](figs/01-en.svg)

A real pen would have made one blue smear at the end. Let this one be perfect, so that every wave is there, however thin.

Let $s$ be the number of hours before noon. The curve crosses the height $240$ at $s=1$, $\frac12$, $\frac13$, $\frac14$ and so on. Between two crossings it goes down to $230$ or up to $250$, by turns.

"The water was going to $240$," the first inspector had written. "The water was going to $230$," the second had written underneath. Nobody could accuse either of them of guessing. And nobody can play the bet of Gelsoth's wall for every closeness there is. How do you find out who is right, or whether anybody is?

## People who walk to noon

Alice looked at what the inspectors had done. Each of them had put his glass down at one instant, then at a later one, then at a later one still. It was as if somebody were walking along the paper towards noon and calling out the height at every stop.

She made this into a rule. A **walker** has stops with the numbers $1, 2, 3, \ldots$ and a rule that says where they are. He must stand where the pen has written. He must never stand on noon itself. And he must come to noon: the distances of his stops have the limit $0$. What he calls out is his report. So a walker is a sequence of times $t_1, t_2, t_3, \ldots$, and his report is the sequence of the heights $h(t_1), h(t_2), h(t_3), \ldots$ If the report has a limit, say $240$, then we say that he **brings home** $240$. That is one number, while the report is a whole list.

First she sent three of them over the quiet sheet of Monday, where $h(t)=240+4t+t^2$ and $t$ counts the hours after noon. The steady walker stops at $\frac1n$. The halving walker comes from the morning side, and each time he halves what is left. The third one cannot make up his mind and hops from one side of noon to the other.

![Figure 2. Three walkers on the sheet of Monday. The numbers are the numbers of their stops.](figs/02-en.svg)

| Walker | Stop number $n$ | Report at stop 5 | Report at stop 20 |
|---|---|---:|---:|
| steady | $1/n$ | 240.84 | 240.20 |
| halving | $-1/2^n$ | 239.88 | 240.00 |
| hopping | $(-1)^n/n$ | 239.24 | 240.20 |

Their reports are different, and still all three bring home $240$. This is no accident. On Monday the bet can always be won: whatever closeness is named, there is a window around noon in which every height is good. A walker comes to noon, so from some stop on he is inside the window, and he does not leave it again. From that stop on, everything he calls out is good.

Take a closeness of $1$ centimetre. The window is $\frac15$ of an hour. Stop $5$ of the steady walker stands exactly on its edge, and from stop $6$ on he is inside. So from stop $6$ on, each height he calls out is certain to be within one centimetre of $240$. Another walker may need more stops, but he gets there too.

![Figure 3. On the left the steady walker enters the window after stop 5, which stands on its edge. On the right are the heights he calls out, stop after stop.](figs/03-en.svg)

If the limit is $240$, every walker brings home $240$.

## A hundred votes and a cat

Oliver wanted to settle the quarrel by a vote. He sent a hundred walkers over the sheet of the quarrel. The first one stopped at $\frac12$, $\frac13$, $\frac14$ and so on, just like the first inspector. The next started at $\frac13$, the next at $\frac14$. A hundred walkers went to noon, and a hundred came back with $240$, $240$, $240$. Oliver took off his cap to the first inspector.

In the meantime Euclid had stepped into the saucer with the ink. He crossed the table, and he crossed the sheet too, in the direction of noon, without any hurry. When he had gone, there was a blue paw mark at the bottom of every valley, and not one anywhere else. Alice measured. The marks were at $\frac23$, $\frac27$, $\frac2{11}$ of an hour before noon, and so on. They were the very stops that the second inspector had written down in his report.

![Figure 4. Round marks: the stops of the first inspector, all at 240. Paws: the way of the cat, always at 230.](figs/04-en.svg)

| Walker | First stops, in hours before noon | Report |
|---|---|---|
| First inspector | $\frac12,\ \frac13,\ \frac14,\ \frac15$ | 240, 240, 240, 240 |
| The cat | $\frac23,\ \frac27,\ \frac2{11},\ \frac2{15}$ | 230, 230, 230, 230 |
| One who likes the crests | $\frac25,\ \frac29,\ \frac2{13},\ \frac2{17}$ | 250, 250, 250, 250 |

::: {.verse}
**The Cat's Report**

| A hundred walkers, neat and slow,
| Went up to noon, all in a row.
| They wrote it down, they signed their name:
| "Two hundred forty." All the same.
|
| The cat went too. He did not write.
| He set his paws down, soft and light.
| In every valley, blue and deep,
| He left a print, and went to sleep.
:::

The cat settles the quarrel. If the sheet had a limit at noon, every walker would have to bring it home, the inspector and the cat alike. They bring home $240$ and $230$. So there is no limit, neither $240$ nor $230$ nor anything between them. Each inspector was right about his own walk and wrong about noon.

The hundred walkers of Oliver had added nothing, because they all stepped into one another's footprints. What counts is this: **two walkers whose reports go to different numbers prove that there is no limit**. It is not enough that the reports are different lists. The three lists of Monday were different too, but they went to one number. For the proof you need no closeness and no window, only two well chosen roads.

One walker can be enough too, if he cannot settle. On Friday the water stood at $230$ until noon and at $238$ after it. The hopping walker calls out $230$, $238$, $230$, $238$ for ever, and that is no way to go to a number.

![Figure 5. The sheet of Friday with the hopping walker. He steps from side to side, and his report jumps with him.](figs/05-en.svg)

If all walkers must stay before noon, they all bring home $230$. That is the left limit. In the same way, walkers who go out past every day test a limit at infinity.

## The spoiler

So walkers can show that there is no limit. Can they also show that there is one? Suppose that every walker there could ever be came home with $240$. Would the bet then be won, for every closeness?

It does not sound certain. A window is full of instants, and a walker touches only a thin row of them. Professor Abel asked Alice to look at it from the other end. If the bet were lost, what would that look like?

It would be lost for some closeness, say $5$ centimetres. Lost means that no window works. The window of one hour does not work, so somewhere in it there is a bad instant, where the height is $5$ centimetres or more away from $240$. Put a foot there: stop $1$. The window of half an hour does not work either, so it has a bad instant too, which is stop $2$. The window of a third of an hour gives stop $3$, and so on.

![Figure 6. How the spoiler is built on the sheet of the quarrel. Each window gives him one bad instant, and he puts his foot there.](figs/06-en.svg)

The lost bets themselves have built a walker. His stop $n$ is less than $\frac1n$ of an hour from noon, so he comes to noon as he should. And each height he calls out is at least $5$ centimetres wrong, so his report does not go to $240$. On the sheet of the quarrel he can stop at $\frac23$, $\frac25$, $\frac27$, $\frac29$, and he calls out $230$, $250$, $230$, $250$, each of them $10$ away.

Now turn it round. If a bet can be lost, there is a spoiler. So if there is no spoiler, if really every walker brings home $240$, then no bet can be lost, and $240$ is the limit. The two ways to say it are the same: all bets are won, and all walkers bring home one number. This is called the **sequential criterion**, from the word sequence.

Everything depends on the word "every". A hundred walkers with the same number prove nothing, and neither does a million. To prove a limit by walkers, you must speak of an arbitrary one, about whom you know only that he comes to noon and does not stand on it.

## The machine is one walker

Oliver had the formula of the sheet put into a calculating machine, and he let it go to noon in the way that everybody does, with $0.1$, $0.01$, $0.001$.

| The machine tries | first | second | third | It seems to go to |
|---|---:|---:|---:|---:|
| 0.1, 0.01, 0.001 | 240.00 | 240.00 | 240.00 | 240 |
| 0.3, 0.03, 0.003 | 231.34 | 231.34 | 231.34 | 231.34 |

The first line looks like the most certain limit in the world, to the last digit. Then he started at $0.3$ and got the second line, which is just as certain. A computer that creeps up to a point with powers of ten is one walker, however many digits it prints. It can make you suspect a limit. If two roads disagree, it can show you that there is none. That there is one, it can never show.

Walkers have another use, and so they stay with us for the rest of the book. A rule about the limits of sequences often becomes a rule about the limits of functions: we send it along with an arbitrary walker.

## The road so far

![Figure 7. The two arrows are the two directions of the criterion. Below them stand two tests that you can really carry out.](figs/07-en.svg)

The spoiler was the only one of them whom Alice wrote a song for. She thought that somebody who works so hard to be wrong deserves one.

::: {.verse}
**The Spoiler's Song**

| One hour, one step. Then half, then third:
|     A step in each, and each step bad.
| I come to noon and bring you word
|     Of every quarrel that you had.
|
| But if you win at every size,
|     I find no stone where I can stand.
| I pack my shoes, I dry my eyes,
|     And go to spoil some other land.
:::

Gelsoth took the cardboard out from between the two reports and laid them side by side. In the back room of the gauge house there is a third pen, which has no float and has never touched the water. It writes only what two other pens tell it. If the two come to rest at noon, does the third one come to rest as well?

## The mathematical secret

> Let $f$ be a function with domain $D$, and let $a$ be a place with points of $D$, other than $a$, as near as we like.
>
> **Sequential criterion.** $\lim\limits_{x\to a}f(x)=L$ if and only if, for every sequence $(x_n)$ in $D$ with $x_n\ne a$ and $x_n\to a$,
>
> $$f(x_n)\to L$$
>
> **Test for no limit.** If two such sequences give $f(x_n)\to L$ and $f(y_n)\to M$ with $L\ne M$, or if for one of them $f(x_n)$ has no limit, then $f$ has no limit at $a$.
>
> **Example.** $f(x)=\sin\dfrac\pi x$ has no limit at $0$: it is $0$ at each $\dfrac1n$ and $-1$ at each $\dfrac2{4n-1}$.
>
> The criterion also holds for one-sided limits (all $x_n$ on that side) and at infinity ($x_n\to\infty$).

How to read the signs: $(x_n)$ is a sequence, the walker, and $x_n$ is his stop with the number $n$. The arrow in $x_n\to a$ says that the sequence has the limit $a$. The sign $\sin$ belongs to a wave that goes up and down between $-1$ and $1$. It gets its exact meaning in a later chapter. Here we need only that it is $0$ at all whole multiples of the number $\pi$, and that halfway between them it is $1$ and $-1$ by turns. The sheet of the quarrel is $240+10\sin\dfrac\pi s$. For $s=\frac13$, for example, $\frac\pi s$ is $3\pi$, a whole multiple of $\pi$. So the wave is $0$ there, and the height is $240$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Walker | Footsteps on the paper that come to noon | Turn a question about functions into one about sequences |
| Limit, so all agree | Three walkers and one number | Calculate a limit along any convenient road |
| Two who bring home different numbers | Round marks at 240 and paws at 230 | Prove that there is no limit |
| The spoiler | One bad step in each window | See why "every walker brings home 240" is enough |
| One road only | The machine with three times 240 | Not to trust many digits |

## Think about it

1. Two walkers on some sheet both bring home $7$. What do you know about the limit?
2. Can a walker on the sheet of the quarrel bring home $245$?
3. A curve has the height $1$ at each time that is a fraction and the height $0$ at every other time. Send one walker to $0$ with the stops $\frac1n$ and another with the stops $\frac{\sqrt2}n$. What do they bring home? (In Chapter 1, "The Landing without a Mark", we saw that $\sqrt2$ is not a fraction.)

::: {.answers}
**Answers.** 1. Only this: if there is a limit, it is $7$. There may be a third walker with another number. 2. Yes. Every wave goes through $245$ on its way from $240$ to $250$, so he puts one foot at such a place in each wave. For every height from $230$ to $250$ there is a walker who swears to it. 3. The first calls out $1$ each time and brings home $1$. The number $\frac{\sqrt2}n$ is never a fraction, because $n$ times a fraction is a fraction, and $\sqrt2$ is none. So the second calls out $0$ each time and brings home $0$. There is no limit at $0$. We shall meet this curve again.
:::

## History notes

**A limit is a kind of walk.** When Augustin-Louis Cauchy explained the word limit in his textbook of 1821, he did not speak of bands and windows first. He spoke of values that follow one after another. If the successive values that are given to a variable approach a fixed value, he wrote, so that in the end they differ from it by as little as one wishes, then this value is called the limit of all the others. That sounds very much like Alice's walkers. In the same work he also used the letter $\varepsilon$. Today we know that both ways of speaking say the same, and the spoiler is the reason.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", entry "Limit", MacTutor, University of St Andrews.*
