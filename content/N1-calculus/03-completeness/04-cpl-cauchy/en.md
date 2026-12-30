---
title: They Come Near to Each Other
form: 2
quote: "The fork fits, or it does not fit. What it fits is not the business of the fork."
by: "Instructions for use, paragraph 4"
---

A flat case came by post, and in it lay forks. They were of brass, each had two prongs, and none of them was made for eating. The Harbour Office had given up asking *where* a water comes to rest. It now only wished to know *whether*. For this it had bought the forks, and it asked the keeper to begin with lock eight.

Lock eight gives and takes. At bell 1 Kolumm lets in one metre, at bell 2 he lets out half a metre, at bell 3 he lets in a third, at bell 4 he lets out a quarter. So the water goes up and down.

| Bell | What happens (m) | Height of the mark (m) |
|---:|---|---:|
| 1 | 1 in | 1.000 |
| 2 | 1/2 out | 0.500 |
| 3 | 1/3 in | 0.833 |
| 4 | 1/4 out | 0.583 |
| 5 | 1/5 in | 0.783 |
| 10 | 1/10 out | 0.646 |
| 11 | 1/11 in | 0.737 |

These marks keep no direction, so the theorem of lock one is silent. To make a bet as in the last chapter, one would have to name the goal, and nobody knows it. But the forks do not ask for a goal. A fork has a width, for example ten centimetres. One holds it against two marks. If both of them go between the prongs, the fork fits. A pair that is exactly as wide as the fork does not go in.

![Figure 1. A fork of ten centimetres against two pairs of marks of lock eight. The late pair fits, the early pair does not.](figs/01-en.svg)

## Any two of the later marks

One pair that fits says little. The instructions ask for much more. Somebody chooses a fork, as narrow as he likes. Then Kolumm names a bell. And then the fork must fit on *any two* marks from that bell on, neighbours or not.

For the fork of ten centimetres Alice named bell 10. How could she know that? She followed the water. After bell 10 it goes up by $\frac1{11}$. Then it goes down, but only by $\frac1{12}$. That is less, so it does not get down to mark 10 again. Then it goes up by $\frac1{13}$, which is less again, and so it does not get up to mark 11. Each step goes back over a part of the step before and never over the whole of it. So all later marks stay between mark 10 and mark 11, at every bell that will ever ring. These two are $\frac1{11}$ of a metre apart, about nine centimetres. The fork fits on each pair.

![Figure 2. From bell 10 on all marks of lock eight lie between mark 10 and mark 11.](figs/02-en.svg)

For the fork of one centimetre she named bell 100, because $\frac1{101}$ is less than a hundredth. It works for each width. For a fork of width $\varepsilon$ take a bell $N$ with $\frac1{N+1}<\varepsilon$.

A sequence for which this can be done with each fork is called a **Cauchy sequence**: for each $\varepsilon>0$ there is an $N$ with

$$|a_m-a_n|<\varepsilon\qquad\text{for all }m,n\ge N.$$

No goal appears in it. Only the marks are there, and their distances.

::: {.verse}
**What the Fork Says**

| "Choose any two that came in late,
|     And hold me to the wall.
| I do not ask them where they wait,
|     Or if they wait at all.
|
| I only ask how far apart
|     The two of them may be.
| The rest of it is not my art.
|     You'll find no map in me."
:::

## The crumbs of lock nine

Oliver thought that one could make it shorter. If each mark is near to the next one, surely that is enough. He went to lock nine to try it.

At lock nine Kolumm only lets water in: one metre, then a half, then a third, at bell $n$ always $\frac1n$. After bell 100 a step is less than one centimetre. The narrow fork fits on each mark and the next one, and Oliver was already writing the certificate. Then Alice held the *half-metre* fork against mark 10 and mark 20.

| From bell | To bell | The water rises by (m) |
|---:|---:|---:|
| 1 | 2 | 0.500 |
| 10 | 20 | 0.669 |
| 20 | 40 | 0.681 |
| 100 | 200 | 0.691 |
| 1000 | 2000 | 0.693 |

No pair in this table fits. In the first row the rise is exactly half a metre, and that is already too much. And it can't fit on any pair of this kind. From bell $n$ to bell $2n$ there are $n$ steps, and the smallest of them is the last, $\frac1{2n}$. So together they bring at least

$$n\cdot\frac1{2n}=\frac12.$$

So there is no bell from which on this fork always fits. The steps go to zero, and the water still goes on for ever. It needs time: it is ten metres high only after $12\,367$ bells, and that is more than five hundred days. But there is no height that it does not pass. Small steps are not enough. It is *all* pairs that count, also those that lie far apart.

![Figure 3. Lock nine. Its steps get as small as those of lock eight, but from each bell to the double bell it rises by at least half a metre.](figs/03-en.svg)

::: {.verse}
**Lock Nine**

| The steps get small, the steps get slight.
| It hardly rises overnight.
| It adds a crumb, and then one less.
| It must be near its end, you guess.
| But count the bells from ten to twenty:
| The crumbs together make a plenty.
| And count again from there to forty:
| Another half a metre. Naughty!
:::

## Where the goal comes from

Now for the thing that the office wanted. The forks fit in lock eight. Does it follow that the water comes to rest?

The other direction is easy. If the marks have a goal $L$, then from some bell on each of them is less than five centimetres away from it. To get from one such mark to another one can go by way of $L$, and that is less than five and five centimetres. So the fork of ten centimetres fits. Marks that all come near to one goal come near to each other.

But can marks not crowd together round nothing? They press closer and closer, and in the middle there is no number? For this we call the gull from the last tale.

*First, the marks stay on a wall.* Take a fork of one metre. From some bell on all marks are less than a metre away from the mark of that bell. Before it only a finite number of marks were made, and one of these is the highest and one the lowest. So all marks lie between two fixed heights.

*Second, there is a place.* A list that stays on a wall has a place $L$ to which it comes near again and again. That is the Bolzano-Weierstrass theorem, and it holds for marks as well as for gulls.

*Third, all marks go there.* "Again and again" is not enough for us yet, we want "from some bell on always". Take the fork of five centimetres, and let $N$ be the bell from which on it fits on each pair. Some mark later than $N$ is less than five centimetres away from $L$, because the marks come there again and again. And every other mark after bell $N$ is less than five centimetres away from *that* mark. So it is less than ten centimetres away from $L$.

![Figure 4. One late mark lies near L, and every other late mark lies near to it. So all late marks lie near L.](figs/04-en.svg)

Five and five are ten here, and in the same way half of $\varepsilon$ and half of $\varepsilon$ make $\varepsilon$. So we have the **Cauchy criterion**: a sequence of real numbers converges if and only if it is a Cauchy sequence. Lock eight got its certificate. Its water comes to rest at about $0.693$ metres. One can see this from two neighbouring marks, because all later marks lie between them: mark $1000$ is at about $0.6926$ and mark $1001$ at about $0.6936$. But for the certificate nobody had to know the place.

## What one may say before the end

The forks can do one thing more. They say how good an unfinished answer is.

In lock one there was the sum $1+\frac14+\frac19$ and so on, and nobody knew where it ends. After bell 10 the mark stands at about $1.5498$. How much can still come? Each new amount is small in a way that can be added up:

$$\frac1{11^2}<\frac1{10}-\frac1{11},\qquad\frac1{12^2}<\frac1{11}-\frac1{12},$$

and so on. If one adds the right sides, $\frac1{11}$ goes away against $\frac1{11}$ and $\frac1{12}$ against $\frac1{12}$. What is left is less than $\frac1{10}$. So from bell 10 on less than ten centimetres will still come, however many bells there are, and the place of rest lies between $1.549$ and $1.650$. In the nineteenth box of the old form one could now write something better than "somewhere".

## Marks on a wall of fractions

There is a wall on which the criterion fails. The sides of the square cloth from lock one were $2$, $\frac32$, $\frac{17}{12}$, $\frac{577}{408}$. They are fractions. They go down to $\sqrt2$ and never below it, so any two late sides lie between $\sqrt2$ and the first late side. That is why each fork fits on them from some step on. But their goal $\sqrt2$ is no fraction. If a wall knows only fractions, there really is a crowd that presses together round nothing.

The picture shows this wall three times, each time a smaller piece of it and larger. In each row a side of the cloth lies still nearer to $\sqrt2$. There are fractions as near to $\sqrt2$ as you like, but none of them is $\sqrt2$.

![Figure 5. The sides of the cloth press together. At the place where they should arrive there is no fraction.](figs/05-en.svg)

In our proof it was the gull's place that helped, and that place is there because the number line has no gaps. One can also turn this round. Start with nothing but the fractions. Wherever fractions press together round nothing, put a new number there. In this way one can build *all* real numbers. Different crowds can give the same number. The fractions $1.4$, $1.41$, $1.414$ and so on are such a crowd, and the sides of the cloth are another one. Compare the first fraction with the first side, the second with the second, and so on. If these distances go to zero, the two crowds count as one number. Here it is $\sqrt2$.

## The road so far

![Figure 6. From a fork without a goal to a goal.](figs/06-en.svg)

Kolumm sent the certificate for lock eight and kept the forks. In the evening he took them up to lock eleven, over which he lives. He tried the narrow one, the wide one, and in the end the one of one metre. There was no bell from which any of them would fit. Lock eleven swings to and fro, and it will never come to rest. For the office the case is closed. But Kolumm has to sleep there. Is there nothing at all that one can say about a water that never rests?

## The mathematical secret

> **Cauchy sequence.** For each $\varepsilon>0$ there is an $N$ such that $|a_m-a_n|<\varepsilon$ for all $m,n\ge N$.
>
> **Cauchy criterion.** A sequence of real numbers converges if and only if it is a Cauchy sequence.
>
> **Steps that shrink fast.** If $0\le r<1$ and $|a_{n+1}-a_n|\le C\,r^n$ for all $n$, then $(a_n)$ is a Cauchy sequence, and its limit $L$ satisfies
> $$|a_n-L|\le\frac{C\,r^n}{1-r}.$$

The third box is good for steps that shrink by a fixed factor $r$ or faster. The number $C$ says how large the first step may be. For example, let the steps be $\frac12,\frac14,\frac18$ of a metre and so on. After the step $\frac18$ there are still $\frac1{16},\frac1{32}$ and so on to come. Each of them fills half of what is missing, so together they make $\frac18$, twice the next step.

For another factor one needs the sum $1+r+r^2+\cdots+r^k$. Multiply it by $1-r$, and all goes away except $1-r^{k+1}$. That is at most $1$. So the sum is at most $\frac1{1-r}$, however many steps there are. For $r=\frac12$ this is $2$, and for $r=\frac13$ it is $\frac32$. In lock nine the steps do not shrink by a fixed factor, and so the box says nothing about it.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Cauchy sequence | A fork that fits on any two late marks | Ask whether, without knowing where |
| Small steps are not enough | The crumbs of lock nine, from ten to twenty | Test pairs that are far apart too |
| Bounded, a place, all go there | A wall, the gull, half and half | The three steps of the proof |
| An error without a goal | Less than ten centimetres will still come | Say how good an unfinished sum is |
| A crowd round nothing | The cloth on a wall of fractions | See why the real numbers are needed |

## Think about it

1. What must one show if one wants to prove that a sequence is *not* a Cauchy sequence?
2. The marks are $1,\frac12,\frac13,\frac14$ and so on. From which bell on does the fork of one centimetre fit on any two?
3. The water starts at a height of $1$ metre. The steps are $-\frac13,+\frac19,-\frac1{27},+\frac1{81}$ and so on, each a third of the one before. After the step $\frac1{81}$ Oliver stops. How far away from the place of rest is he at most?

::: {.answers}
**Answers.** 1. One fork is enough, a single width for which no bell works: from each bell on there is a pair on which it does not fit. In lock nine it is the half-metre fork, with the pair $n$ and $2n$. 2. From bell 100 on. All later marks lie between $0$ and $\frac1{100}$, and none of them is $0$, so two of them are less than $\frac1{100}$ apart. 3. The next step has the size $\frac1{243}$, and each further one is a third of the one before. The sum $1+\frac13+\frac19+\cdots$ is at most $\frac32$, as the third box says. So all further steps make together at most $\frac1{243}\cdot\frac32=\frac1{162}$. Oliver is less than a hundredth away, and he has not asked where the goal is.
:::

## History notes

**A man who was four years early.** The test is named after Augustin-Louis Cauchy. But Bernard Bolzano in Prague had it in his paper of 1817, four years before it appeared in the work of Cauchy. According to MacTutor it is unlikely that Cauchy had read him. In 1906 Maurice Fréchet spoke of "the conditions of Cauchy", and the words "Cauchy sequence" are found in print in 1920. So the test has the name of the second man who found it. The forks do not mind.

*Sources: J. J. O'Connor and E. F. Robertson, "Bernard Bolzano", MacTutor. J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (C)".*

**Lock eight and lock nine in Bologna.** In a book of 1650 Pietro Mengoli showed that the sum $1+\frac12+\frac13+\cdots$ has no end, although its numbers go to zero. In the same book there is the sum of lock eight, and he found its value, the number that we call the natural logarithm of $2$, about $0.693$. The sum of lock one he could not find. Leonhard Euler found it in 1735: $\frac{\pi^2}6$, about $1.6449$. It lies where the fork said, between $1.549$ and $1.650$.

*Source: J. J. O'Connor and E. F. Robertson, "Pietro Mengoli" and "Leonhard Euler", MacTutor.*
