---
title: The First Lamp and the Next
form: 2
quote: "Nobody has ever complained about the last step. We take this as praise."
by: "The mason, in a letter to the keeper of the lamps"
---

The keeper of the lamps had never once finished his work. Behind his house a staircase is cut into the cliff, with a lamp on every step, and each evening he had to light them all. He needed two minutes for a lamp. A night of twelve hours has $720$ minutes, so by sunrise he had lit $360$ lamps, and then it was day and he could put them out again.

Above him the steps went on. The staircase has a first step, the flat stone at the foot, and its number is $0$. After each step there is a next one, so the steps have the numbers $0$, $1$, $2$ and so on. These are the *whole numbers* of this chapter; numbers below zero are not among them. A last step was never cut. The mason had been asked for one, and had asked back what it was needed for.

The keeper had signed a paper. "All the lamps shall burn," it said, and he had worried about the word "all" for thirty years. How can one be sure of all the lamps, if no life is long enough to visit them?

## Forty lamps in a book

On the first evening of their visit Oliver went up behind the keeper with a notebook. Lamp $1$ burned, and he wrote it down. Lamp $2$ burned, and so did lamp $3$. At lamp $40$ he had a stitch in his side, so he stopped and closed the book. Forty lamps, and not one exception! On the cover he wrote that all of them burn. One step higher, lamp $41$ was still dark.

![Figure 1. Oliver on step 40. In his book there are forty lamps that burn. The next one is not in it.](figs/01-en.svg)

Professor Abel turned the book over and wrote an old rule on the back. Take a whole number, multiply it by itself, add the number, and add $41$. Does a prime come out, a number larger than $1$ that can be divided only by $1$ and by itself?

| The number $n$ | $n\cdot n+n+41$ | Is it a prime? |
|---:|---:|---|
| $0$ | $41$ | yes |
| $1$ | $43$ | yes |
| $2$ | $47$ | yes |
| $10$ | $151$ | yes |
| $39$ | $1601$ | yes |
| $40$ | $1681=41\cdot41$ | no |

The rows between them say yes as well. A small program tried all the numbers from $0$ to $39$ for this book. That makes forty good cases, one after the other, and the next one is bad. Good cases help us to guess. They do not prove anything about a case that nobody has looked at, and here there is always such a case.

## The box of matches

On the second evening the keeper had just lit lamp $7$ when his matches slipped out of his hand. The box hopped down the stairs to the foot of the cliff, and he went after it. So for the first time in thirty years a lamp on this staircase was left to itself, and Alice was standing beside it.

Each lamp has a small brass arm with a wick at the end. The keeper used to hang his hat on it. Now lamp $7$ grew warm, and the brass stretched. After three minutes the arm bent over and touched lamp $8$, and lamp $8$ burned. Then the arm of lamp $8$ began to move.

The keeper had never seen this, because he had always been one minute too quick.

![Figure 2. The drawing in the keeper's kitchen. There is no number on it, only "this step" and "the next step".](figs/02-en.svg)

In his kitchen hung the drawing from which all the lamps were made. It showed a lamp that burns, the lamp after it, and how the arm works. It did not say which lamp it was. So what one learns from it holds for each lamp, also for those that nobody will ever visit: *if this lamp burns, it lights the next one.*

So here is one half of a way to prove something for all whole numbers. This half, the passage from each number to the next, is called the **inductive step**. Oliver liked the word step, and he thought that it was the whole.

::: {.verse}
**Thirty Years**

| He struck a match, he struck one more,
|     He climbed till it was day,
| And never saw what brass is for,
|     Because he did not stay.
|
| One night the box of matches fell.
|     He chased it down the stair,
| And lamp by lamp it went as well
|     Without the keeper there.
:::

## Supper in the dark

On the third evening Oliver sent the keeper to bed. Each lamp lights the next, so nobody had to climb any more. They set the table at the foot of the stairs and waited for the light to go up over their heads.

It became dark. They found the soup by its smell, and Oliver buttered his sleeve. The arms were in order, every single one. Where was the mistake?

"If this lamp burns, it lights the next one." The sentence begins with *if*. About a lamp that does not burn it promises nothing. That evening no lamp burned, so no arm had to move, and every arm had kept its promise. Somebody has to light lamp $0$.

On the fourth evening Oliver did that himself. Now lamps $0$ to $9$ burned, and above them it was dark. On step $9$ sat Euclid the cat, on the warm brass arm, and with a cat on it an arm does not bend.

On the fifth evening Alice put a cushion beside the kitchen stove, and Euclid moved there. Oliver lit lamp $0$ again. After thirty minutes lamp $10$ burned, and they watched the light climb the cliff until it was too small to see.

| Evening | Is lamp $0$ lit? | Does each arm work? | Which lamps get their light? |
|---|---|---|---|
| The third | no | yes | none |
| The fourth | yes | all but the arm of lamp $9$ | $0$ to $9$ |
| The fifth | yes | yes | every lamp |

![Figure 3. Three evenings on the stairs. Only with both things, the first lamp and all the arms, does the light go on and on.](figs/03-en.svg)

A proof by **induction** has these two parts: it shows the first case, and it gives a reason that leads from each case to the next. To see the first lamp, one goes there. Nobody can visit all the arms, but the drawing shows why each of them works.

The light takes its time. Lamp $5000$ has its turn after $5000\cdot3=15\,000$ minutes, which is more than ten days, so from now on the keeper left the lamps burning by day as well. With sentences instead of lamps nobody has to wait.

## A sentence on each step

How does a sentence get on a step? One says of a number $n$ something that is true or false, and hangs it on step $n$. If the sentence is true, the lamp burns.

Here is one from Oliver. He has one sweet, and each day somebody doubles his sweets. After $n$ days he has $2^n$ of them, which means $n$ doublings of the number $1$. He says that after $n$ days there are at least $n+1$.

| Days $n$ | $0$ | $1$ | $2$ | $3$ | $4$ |
|---|---:|---:|---:|---:|---:|
| Sweets $2^n$ | $1$ | $2$ | $4$ | $8$ | $16$ |
| Promised, $n+1$ | $1$ | $2$ | $3$ | $4$ | $5$ |

Five good cases are no proof. Lamp $0$ burns, because $1$ is at least $1$.

For the arm, look at the third day first. There are $8$ sweets, which is at least $4$. Doubling makes them at least twice $4$, that is $8$, and only $5$ were promised for the fourth day. Now without a number: let $k$ be some day, and *if* there are at least $k+1$ sweets on this day, there are at least $2(k+1)$ on the next. That is $k+2$ and another $k$, so it is never less than $k+2$:

$$2^{k+1}=2\cdot2^k\ \ge\ 2(k+1)=(k+2)+k\ \ge\ k+2.$$

The sign $\ge$ is read "is at least".

![Figure 4. The arm of Oliver's sentence. The upper bars say what we may use, the lower bars what we need.](figs/04-en.svg)

Lamp $0$ burns and the arm works for each $k$, so the sentence is true for all whole numbers.

Alice had a doubt here. *Have we not used the very thing that we wanted to show?* We wanted it for all days. We used it for one day $k$, and only after the word "if". We have only said what happens to the next lamp in case lamp $k$ burns. This "if" part is called the **induction hypothesis**, and the look at the first lamp is the **base case**.

## Where the light begins

Oliver now claimed more: after $n$ days there are *more than* $2n$ sweets. Lamp $0$ burns, since $1$ is more than $0$. But on day $1$ there are $2$ sweets, and that is not more than $2$. So lamp $0$ burns and lamp $1$ does not: the arm between them is broken.

All the other arms work. If $2^k$ is more than $2k$, its double is more than $4k$, and $4k=2k+2k$ is at least $2k+2$ as soon as $k$ is at least $1$. But the arms of lamps $1$ and $2$ have no light to hand on, because $4$ is not more than $4$ either. On day $3$ there are $8$ sweets, which is more than $6$. This lamp we can light by hand, and from there the light goes on.

![Figure 5. Oliver's second claim. The arm from 0 to 1 is broken. The arms from 1 and 2 are good, but their lamps are dark. From lamp 3 on every lamp gets its light.](figs/05-en.svg)

So one may light the first lamp higher up. Then one knows the sentence from there on, and about the steps below one has to look by hand.

And here is a proof of something false. *Every whole number is equal to the next one. For if $k=k+1$, then add $1$ on both sides, and $k+1=k+2$. So it passes on from each number to the next.* Where is the mistake?

The arm is in order: if the first equation were true, the second would be true as well. But the line about the first lamp is missing, and it cannot be written, because $0=1$ is false.

## Does the light get everywhere?

One thing we have taken on trust. How do we know that no step is left out? We know it because of what we mean by whole numbers: each of them is reached if one starts at $0$ and goes to the next one often enough. In Chapter 11 the numbers are built, and this property is built into them.

It is not true of every collection of numbers. Suppose that a second staircase hung on the cliff, with the steps $\frac12$, $1\frac12$, $2\frac12$ and so on. Its arms work too. Lamp $0$ burns, and still nothing ever happens there, because no way leads to it from $0$.

![Figure 6. The second staircase has good arms as well. But from step 0 no arm leads over to it.](figs/06-en.svg)

## The road so far

![Figure 7. What rests on what. The light needs two things from us, and one from the numbers.](figs/07-en.svg)

The word "all" had frightened the keeper for thirty years. Now he knew how to keep his promise, with one match and one good drawing.

::: {.verse}
**Two Things**

| Each lamp that burns will light the next.
|     They do it, every one.
| But if the first is cold and dark,
|     Then nothing is begun.
|
| The lamp is lit at number nought,
|     But one arm will not bend,
| And where the cat sits on the brass
|     The light comes to an end.
|
| So light the lowest, and then show
|     That any arm will do,
| And name whatever step you like:
|     The light will get there too.
:::

The keeper slept until noon. Then he sat down on the third step, without a match in his hand, and for the first time he looked at the stairs themselves. They are built of square blocks: one block at step $1$, two at step $2$, three at step $3$. How many blocks are there in a staircase that goes up to step $100$, and must one really count them?

## The mathematical secret

> **Induction.** For each whole number $n=0,1,2,\dots$ let $P(n)$ be a sentence that is true or false. Suppose that
>
> 1. $P(0)$ is true (the base case), and
> 2. for each whole number $k$: if $P(k)$ is true, then $P(k+1)$ is true (the inductive step).
>
> Then $P(n)$ is true for every whole number $n$.
>
> **Another start.** If $P(m)$ is true and the step holds for each $k\ge m$, then $P(n)$ is true for every $n\ge m$.
>
> **Why.** If a set $S$ of whole numbers contains $0$, and with each number also the next one, then $S$ contains all of them. Take for $S$ the numbers $n$ for which $P(n)$ is true.

Read $P(n)$ as "P of $n$", the sentence on step $n$. The letter $k$ stands for some step, and we do not know which. The property under "Why" belongs to the whole numbers themselves. In this book it is a starting point, and nothing in this chapter proves it.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Many good cases | Forty lamps in a book, and the next one dark | To guess, and never to prove "all" |
| Base case | The match at lamp $0$ | Something is true at last, and not only "if" |
| Inductive step | One drawing for all lamps | One reason instead of endlessly many tests |
| Induction hypothesis | The word "if" on the drawing | It lets us use step $k$ on the way to step $k+1$ |
| Another start | The match at lamp $3$ | Claims that are false for small numbers |
| No step left out | The second staircase, which stays dark | It says why the whole numbers allow this |

## Think about it

1. Show that $3^n$ is at least $2n+1$ for each whole number $n$. What is the first lamp, and what is the arm?
2. A friend has tested a claim about whole numbers for the numbers from $0$ to one million. It was always true. What does your friend know, and what is still missing?
3. All arms work, and somebody lights only lamp $5$. Which lamps burn in the end? What does that mean for a sentence that is true for $n=5$?

::: {.answers}
**Answers.** 1. The first lamp: $3^0=1$ and $2\cdot0+1=1$. The arm: if $3^k$ is at least $2k+1$, then three times as much is at least $6k+3$, and that is at least $2k+3$, the promise for $k+1$. 2. The claim is true for these $1\,000\,001$ numbers, and it is a good guess for the others. What is missing is one reason that leads from each number to the next. 3. Lamp $5$ and all the lamps above it burn. If the step holds for each $k\ge5$, the sentence is true from $5$ on. About $0$, $1$, $2$, $3$ and $4$ we know nothing.
:::

## History notes

**A name by the way.** The proof is older than its name. In 1838 Augustus De Morgan wrote the article "Induction (Mathematics)" for the *Penny Cyclopaedia*. In it he suggested the name "successive induction". He used the words "mathematical induction" too, but only in passing, and this second name is the one that stayed. In Germany the usual name became "complete induction", after Richard Dedekind had used it in a paper of 1887. All these names contain the word "induction", and that word used to mean what Oliver did with his notebook, to guess a rule from many cases. The proof with the first lamp and the arm does something else.

*Source: Jeff Miller and contributors, "Earliest Known Uses of Some of the Words of Mathematics (M)", MacTutor History of Mathematics Archive.*

**A cascade.** The French mathematician Henri Poincaré asked how a proof can speak about all numbers at once. He wrote the small conclusions one under the other. The theorem is true of $1$. If it is true of $1$, it is true of $2$, so it is true of $2$. If it is true of $2$, it is true of $3$, and so on. They are arranged, he says, "if you will allow me the expression", in a cascade. One could go down as far as one likes in this way and would never reach all numbers. But all the "if" lines have one form, so one sentence can stand for them, and the endless row is "reduced to a phrase of a few lines".

*Source: Henri Poincaré, Science and Hypothesis, Part I, Chapter I, in The Foundations of Science, translated by George Bruce Halsted, Project Gutenberg.*
