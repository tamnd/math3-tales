---
title: The Smallest Culprit
form: 2
quote: "The culprit is mostly the one who is standing there. If nobody is standing there, the case is harder."
by: "Handbook for village constables, page 1"
---

Oliver turned up his collar and took the magnifying glass out of the kitchen drawer, for now there was a case. The letter had no sender, and the accusation was heavy: *One of your lamps never burns.* He wanted to begin at the foot of the cliff and question one lamp after another.

The keeper had done exactly this for thirty years. He knew how far one gets.

Alice stayed at the table. "Suppose the letter is right," she said. Then there are lamps that never burn, perhaps one, perhaps a thousand, perhaps all of them from some step on. One of them stands lower than the others. What do we know about this lowest one?

*Take a moment, and be the detective yourself.* There are three things that one can find out without leaving the chair.

It is not lamp $0$, because Oliver lit that one with his own hand. So there is a step below it. The lamp there is no culprit, because our culprit is the *lowest* one. So this lamp burns some day, and three minutes later its brass arm lights the next one. And the next one is the culprit, which never burns.

![Figure 1. The lowest culprit, if there is one. The lamp just below it burns some day, and its arm works.](figs/01-en.svg)

So the culprit never burns, and the culprit is lit. Both cannot be true, so there is no lowest culprit. And if there is no lowest one, there is none at all. The letter is wrong, and nobody had to get up from the table.

::: {.verse}
**The Lowest One**

| Suppose a lamp will never burn,
|     The lowest of them all.
| The one below it has an arm,
|     And soon the arm will fall.
|
| It gives its light, the culprit burns,
|     Who never burns, we said.
| So there was nobody to catch.
|     Detective, go to bed.
:::

## Is there always a lowest one?

Oliver did not go to bed. He suspected the word "lowest". How does Alice know that there is one, if there are endlessly many lamps to choose from?

It is a good question. Alice had used a sentence about the whole numbers here, and it has a name, the **well-ordering principle**: each set of whole numbers in which there is at least one number has a smallest number.

*Cover the last column of the table with your hand. In which rows is there no smallest number?*

| The set | Its smallest number |
|---|---|
| $14$, $9$, $3$, $10$, $6$, $5$ | $3$ |
| the whole numbers $n$ with $n\cdot n$ larger than $50$ | $8$, because $49$ is too small and $64$ is not |
| the even numbers $0,2,4,6,\dots$ | $0$ |
| the lamps that never burn | none, because the set is empty |
| the fractions $\frac12,\frac13,\frac14,\frac15,\dots$ | none, after each one there comes a smaller one |
| the numbers below zero, $-1,-2,-3,\dots$ | none, one can always go lower |

The two last rows have numbers in them and still no smallest one. But they are not sets of whole numbers. In this chapter only $0,1,2,3,\dots$ are whole numbers, and a number below zero does not count as one. The fractions get smaller and smaller above $0$, and the numbers below zero have no ground under them. The whole numbers have a ground, the flat stone with the number $0$.

And why does this help? Let somebody bring a set of whole numbers, of which we only know that $14$ is in it. We go up from the stone and ask on each step whether the number is in the set. Is $0$ in it? Is $1$? At step $14$ at the latest the answer is yes. The first yes is the smallest number of the set, because all the steps below have said no. This takes at most $15$ questions, even if the set goes on for ever.

![Figure 2. The questions from step 0 upwards, for the set 14, 9, 3, 10, 6, 5. The orange numbers are in the set, and the first yes is at step 3.](figs/02-en.svg)

## The same thing from above and from below

In 7.1 we went up: the first lamp burns, each one lights the next, so all burn. Now we have looked down: if not all burned, there would be a lowest dark one, and the lamp below it would light it. Did we need anything new for this?

Alice laid the two proofs side by side. In both there are only the first lamp and the arm. The first lamp is needed so that the culprit has a step below him. The arm is needed so that he does not stay a culprit.

![Figure 3. One staircase and two ways to look at it. From below the light goes from lamp to lamp. From above one asks for the lowest dark lamp.](figs/03-en.svg)

So each proof by induction can be told as a detective story. Take the smallest number for which the claim is false. It is not the first number, because there the claim was tested. For the number just before it the claim is true, for otherwise that one would be the smallest. Then the step makes it true for our number too, and the culprit is gone.

It works the other way round as well. Suppose we trust only induction, and somebody brings a set of whole numbers and says that it has no smallest one. Then $0$ is not in it, because $0$ would be the smallest. Then $1$ is not in it either, because now $1$ would be the smallest. In the same way, if none of $0,1,\dots,n$ is in it, then $n+1$ is not in it. By strong induction no number is in it, and the set is empty. So a set with a number in it does have a smallest one. Each of the two principles gives the other.

## Two floors make one

Then why have two ways of telling it? Because at times only one of them comes to mind.

The keeper had two square floors of the same size, laid with small square tiles. He wanted to take up all the tiles and lay them again as *one* large square floor, with nothing left over and nothing missing. How large must the two floors be? Oliver began to try. Most sides were far off. Two floors of side $3$ have $18$ tiles, which is two too many for a floor of $4$ by $4$ and seven too few for $5$ by $5$. He wrote down only the near misses.

| Side of each small floor | Tiles in both together | Side of the large floor | Tiles that it needs | What happens |
|---:|---:|---:|---:|---|
| $1$ | $2$ | $1$ | $1$ | one left over |
| $2$ | $8$ | $3$ | $9$ | one missing |
| $5$ | $50$ | $7$ | $49$ | one left over |
| $12$ | $288$ | $17$ | $289$ | one missing |
| $29$ | $1682$ | $41$ | $1681$ | one left over |

"One tile! The next one will be right," said Oliver, and began to calculate again.

Alice put the two floors of $5$ by $5$ *into* the large one, in two opposite corners. They overlap in the middle, and in the two other corners the ground is bare.

![Figure 4. Two floors of 5 by 5 in one of 7 by 7. The dark square is covered twice, the two white squares are bare.](figs/04-en.svg)

The overlap has the side $5+5-7=3$, so $9$ places are covered twice. Each bare corner has the side $7-5=2$, and together they are $8$ places. If one takes the upper tiles away from the middle and fills the corners with them, one is left over. It is the same one as in the table.

Now suppose that somewhere there are floors for which it comes out exactly. Take the *smallest* ones for which it does. Then the tiles that lie double must fill the bare corners exactly. But this means that two small squares together make one larger square, with nothing left over and nothing missing. These are real floors, not empty ones, because the large floor is larger than a small one, so each corner has a side of at least $1$. So there are smaller floors for which it comes out, and we had taken the smallest.

![Figure 5. If the large picture came out exactly, then the middle square would be as large as the two corner squares together. That is the same task with smaller floors.](figs/05-en.svg)

The culprit is caught again: from the smallest one we have made a smaller one. So there are no such floors, and Oliver may stop. He was glad, for he had arrived at $169$.

What have floors to do with fractions? Let the small floors have the side $b$ and the large one the side $a$. It comes out exactly when $a\cdot a=2\cdot b\cdot b$. Divide both sides by $b\cdot b$, and it says $\frac ab\cdot\frac ab=2$. For the floors with $5$ and $7$ we get $\frac75\cdot\frac75=\frac{49}{25}$, and this is nearly $2$. Since the floors never come out exactly, no fraction multiplied by itself makes $2$. The positive number that does is called $\sqrt2$. So $\sqrt2$ is not a fraction, and one says that it is *irrational*. A pocket calculator shows $1.41421356$. That is a fraction, and so it can only be near.

::: {.verse}
**Two Floors**

| Two floors are laid in one great square,
|     Two corners still are bare.
| If what lies double fills them both,
|     Then smaller floors are there.
|
| And those have smaller ones in turn.
|     But this cannot go on:
| From any number down to none
|     The steps are quickly gone.
:::

## Oliver abolishes the fractions

This way of proving pleased Oliver so much that he used it at once on something else. *There are no positive fractions. For if there were some, we could take the smallest. Half of it is again a positive fraction, and it is smaller. This is a contradiction, so there are none.*

He had half an apple in his hand when he said it. Which line is wrong?

![Figure 6. Halving goes on and on, and it never arrives at zero.](figs/06-en.svg)

It is the line "we could take the smallest". For whole numbers one may say this as soon as there is any number in the set. For fractions there is no such promise. What Oliver has shown is that there is no *smallest* positive fraction, and that is true. From "no smallest" to "none at all" there is only a way where each set with something in it has a smallest member. So before one takes the smallest, one must ask: the smallest of what?

## The road so far

![Figure 7. What rests on what. The proof by the smallest culprit stands on the same three things as in 7.1.](figs/07-en.svg)

One thing still had to be cleared up. Who writes such a letter, and why? In the evening they went down into the valley and looked back. The lamps stood in a row across the cliff, and there was a gap, as clear as a missing tooth, at lamp $9$.

They climbed up to it. Lamp $9$ was burning. In front of it, with his back to the valley, sat Euclid, who is black and likes warm places. The writer had seen something true, evening after evening, and had drawn the wrong conclusion from it.

Oliver put the magnifying glass back in its drawer. There, under the stamps, he found a bundle of old notes, with a number on each. On number $8$ it said: *First do what note $7$ says. Then move the largest one. Then do again what note $7$ says.* How can one obey a note that only sends one to another note?

## The mathematical secret

> **The well-ordering principle.** Each set of whole numbers that is not empty has a smallest member.
>
> **A proof by the smallest counterexample.** Let $P(n)$ be a sentence for each whole number $n\ge m$. Suppose that it is not true for all of them. Then there is a smallest $k\ge m$ for which $P(k)$ is false. If one gets a contradiction from this, then $P(n)$ is true for all $n\ge m$.
>
> **The square root of two.** There are no whole numbers $a$ and $b$ with $b\ge1$ and $a^2=2b^2$. So $\sqrt2$ is not a fraction.
>
> **Why.** Let $b$ be the smallest one for which there is such an $a$. Then $b<a<2b$, so $a-b$ is at least $1$ and smaller than $b$. But
> $$(2b-a)^2-2(a-b)^2=2b^2-a^2=0,$$
> so $a-b$ would be a smaller one.

"$b<a<2b$" is true because $2b^2$ lies between $b^2$ and $(2b)^2=4b^2$. In the last line $2b-a$ is the side of the square that is covered twice, and $a-b$ is the side of a bare corner. You can check the calculation by opening the brackets: $4b^2-4ab+a^2-2a^2+4ab-2b^2$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The smallest culprit | The lowest lamp that never burns | All claims "for each whole number" |
| There is a smallest one | The first yes on the way up from $0$ | It is allowed to take it |
| Up and down | One staircase and two ways to look at it | Induction and the smallest culprit are the same principle |
| A smaller one from the smallest | Two floors in a large floor | Proofs that something does not exist |
| Ask of what | Half an apple | With fractions there may be no smallest one |

## Think about it

1. Take a whole number $n\ge2$ and its smallest divisor larger than $1$. For $91$ this is $7$. Why is this divisor always a prime?
2. The floors with sides $12$ and $17$ are one tile short. Put them into each other as in Figure 4. Which sides do the overlap and the bare corners have?
3. Tell the proof that $1+2+\dots+n=\frac{n(n+1)}2$ for $n\ge1$ as a detective story.

::: {.answers}
**Answers.** 1. Suppose it had itself a divisor larger than $1$ and smaller than itself. That one would also divide $n$, and would be smaller than the smallest. So it has none, and it is a prime. 2. The overlap has the side $12+12-17=7$, each bare corner $17-12=5$. So $49$ places are covered twice and $50$ are bare, and one tile is missing. It is the line before it in the table. 3. Let $k$ be the smallest number for which the claim is false. It is not $1$, because $1=\frac{1\cdot2}2$. For $k-1$ the claim is true, so $1+\dots+(k-1)=\frac{(k-1)k}2$. Add $k$, and you get $\frac{k(k+1)}2$. So the claim is true for $k$ after all.
:::

## History notes

**A sum of two squares.** In 1659 Pierre de Fermat, a lawyer in Toulouse, sent an account of his discoveries about numbers to Christiaan Huygens. In it he described a method that he called infinite descent. If something were possible, he makes from it the same thing with smaller whole numbers, then with smaller ones again, and this cannot go on for ever. With it he could also show, he said, that certain primes are always the sum of two square numbers. He did not write how the smaller numbers are found. Leonhard Euler had to work this out later. The keeper's two floors go down in the same way.

*Source: J. J. O'Connor and E. F. Robertson, "Pierre de Fermat", MacTutor History of Mathematics Archive.*

**No boring numbers.** There is a joke with this proof, and Martin Gardner printed it in 1958. Suppose that there are uninteresting whole numbers. Then there is a smallest uninteresting one. But to be the smallest uninteresting number is something very interesting! So there are none. The proof has the same form as the one about the lamps. Its weak place is another one: for each lamp it is certain what "burns" means, but nobody has said exactly what "interesting" means, and without this there is no set from which one could take the smallest number.

*Source: Eric W. Weisstein, "Interesting Number Paradox", MathWorld.*
