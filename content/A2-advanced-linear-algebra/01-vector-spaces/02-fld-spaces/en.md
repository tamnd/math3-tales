---
title: Eight Rules on One Nail
form: 2
quote: "I shook it, I held it up to the lamp, and I asked it politely. It does not point anywhere."
by: "Oliver, about a recipe"
---

What can a list, a recipe and a dial have in common? Behind the door of the store there was at least something that they shared, and that was a nail.

The store has no windows. The stool of Forsolk stood on the threshold, half outside and half inside, so that he did not have to move for either. Three shelves ran past him into the dark. On the left one lay slips of paper with two numbers each. On the middle one lay recipes, such as $2+3x$ or $1-3x+x^2$, which say what to do with a number $x$, whichever number it may be. The right one held the settings of Number Eight. This is the machine at the bottom of the Dark Works: it has eight dials, and one beat of it changes them all at once by a fixed plan. What it is for, nobody knows.

Three such different shelves would need three cards with instructions, one would think. There was one nail in the wall, and on it hung one card. It had eight lines, and above them somebody had written: *Good for all three.*

![Figure 1. The inside of the store. Three shelves with three kinds of things, and one card on one nail for all of them.](figs/01-en.svg)

Oliver protested. In volume A1 the things that one adds and stretches were called vectors, and a vector is an arrow, as everybody knows. He took a recipe from the shelf, shook it, and held it up to the lamp to look for the point. Nothing. "Then it is not a vector," he said, "and the card is hanging on the wrong nail."

Can eight lines hold for a slip of paper, a recipe and a machine at the same time?

## What one does at a shelf

The professor did not ask what the things were. He asked what one could do with them. Two orders came to the store day after day, Forsolk said: "both of these together" and "this one three times over". So Alice took two things from each shelf and filled both orders.

| Shelf | One | Another | Together | The first one, twice |
|---|---|---|---|---|
| Lists | $(1,2)$ | $(3,1)$ | $(4,3)$ | $(2,4)$ |
| Recipes | $2+3x$ | $1-3x+x^2$ | $3+x^2$ | $4+6x$ |

For the lists one adds place by place. For the recipes one adds the plain numbers, then the amounts of $x$, then the amounts of $x^2$. For the dials she took the setting with 1 on all of them, and the setting that Number Eight shows one beat later. The plan of a beat is short. Dial 1 takes the number of dial 2, dial 2 takes that of dial 3, and dials 3 and 4 fall to 0. Dial 5 takes the opposite of dial 6, and dial 6 takes dial 5. Dial 7 takes the opposite of dial 8, and dial 8 takes dial 7 minus dial 8. The two settings can be added too, dial by dial.

![Figure 2. Eight dials with 1 on each, the same dials after one beat, and the sum of the two settings, dial by dial.](figs/02-en.svg)

None of this needs a point at the end. It needs a sum and a stretching, and both have to be decent: it must not matter in which sequence one adds, or whether one stretches before the adding or after it. What "decent" means is what stood on the card.

| | The rule | In the words of the store |
|---|---|---|
| 1 | $u+v=v+u$ | First this and then that, or the other way round |
| 2 | $(u+v)+w=u+(v+w)$ | It does not matter which two one packs first |
| 3 | $v+\mathbf 0=v$ | There is a thing $\mathbf 0$ that adds nothing |
| 4 | $v+(-v)=\mathbf 0$ | Each thing has an opposite that takes it back |
| 5 | $a(u+v)=au+av$ | Stretch the parcel, or stretch what is in it |
| 6 | $(a+b)v=av+bv$ | Two times and three times are five times |
| 7 | $(ab)v=a(bv)$ | Three times the double is six times |
| 8 | $1v=v$ | One times a thing is the thing |

Here $u$, $v$ and $w$ are any things from the same shelf, and $a$ and $b$ are any numbers from a **field**. A field, as in tale 1.1, is a set of numbers in which one can divide by all but 0, such as the fractions or the clock with five hours.

A shelf with a sum and a stretching that obey all eight rules is called a **vector space** over that field, and the things on it are called **vectors**. That is the whole meaning of the word. An arrow is a vector because arrows can be added and stretched by these rules, and for the same reason a recipe is one. The book name for such a recipe is **polynomial**. Oliver put it back on the shelf and wished it a good evening.

## The rule that nobody needed

The last line made him laugh. One times a thing is the thing! Who had been paid for writing that down?

Professor Abel said nothing, but he turned the lamp a little. In the corner stood a fourth shelf, a small one, and it had no card. It held slips with two numbers, like the first one, and somebody had built a stretching device for it. The device multiplied the first number and dropped the second one behind the shelf:

$$c\cdot(x,y)=(cx,\,0)$$

![Figure 3. The faulty shelf. The device sends (3, 2) to (6, 0) when it is asked for the double, and even when it is asked for one times the thing it gives back (3, 0).](figs/03-en.svg)

"Crooked, but surely not against the rules," said Oliver. Alice went down the card, line by line. The first four speak of adding only, and the adding was in order. For the other lines she wrote down both sides, with $u=(x,y)$ and $v=(s,t)$.

| Rule | Left side | Right side | Does it hold? |
|---|---|---|---|
| 5 | $a(u+v)=(ax+as,\,0)$ | $au+av=(ax+as,\,0)$ | yes |
| 6 | $(a+b)u=(ax+bx,\,0)$ | $au+bu=(ax+bx,\,0)$ | yes |
| 7 | $(ab)u=(abx,\,0)$ | $a(bu)=(abx,\,0)$ | yes |
| 8 | $1u=(x,\,0)$ | $u=(x,\,y)$ | only if $y=0$ |

So seven rules hold for this device, and only the eighth shows that it loses something.

::: {.verse}
**The Eighth Rule**

| "One times a thing is still the thing,"
|     The lowest line explained.
| They laughed, until a three and two
|     Went in, and three remained.
|
| The other seven had looked on,
|     And not one raised a hand.
| The one that had been laughed about
|     Was quick to understand.
:::

## Things that fall off the shelf

There is one more condition, and it is hidden in the word "shelf". What comes out when one adds or stretches must lie on the same shelf again.

Oliver wanted to tidy up and put all recipes with highest power exactly $x^2$ on a board of their own. He put $x+x^2$ there, and $1-x^2$ beside it, and then somebody ordered both together. The squares cancelled, and what came out was $1+x$. It has no $x^2$ in it, so it fell off the board. Even $\mathbf 0$ is missing there.

![Figure 4. The values of two recipes with highest power 2, and of their sum. The sum is a straight line, so it belongs to another board.](figs/04-en.svg)

The board becomes a vector space if one takes the recipes with $x^2$ or lower powers. Such a part of a larger shelf is called a **subspace**. There one need not check the eight rules again: they hold for all things on the large shelf, so also for those on the board. One checks that $\mathbf 0$ is there, and that sums and multiples stay on the board. Then one says that the board is **closed** under both. Another board of his held all lists of two whole numbers, with the fractions as multipliers. There half of $(1,0)$ is $(\tfrac12,0)$, and that has no place among whole numbers.

## Over which numbers?

At the very top of the card was a line that Alice had not noticed before: *Numbers used:* and then a blank. She asked if it mattered.

It does. Take the pairs of numbers from the clock with five hours, and use the same five numbers as multipliers. There are $5\cdot5=25$ such pairs, so the whole space fits on a page. What are all multiples of $(1,2)$? Three times it is $(3,6)$, and 6 is 1 on this clock, so it is $(3,1)$.

![Figure 5. All multiples of (1, 2). On the left with the numbers 0 to 4 of the clock, five points in a plane that has only 25. On the right the multiples by 0, 1, 2 and 3 with usual numbers, which lie on one straight line.](figs/05-en.svg)

Over $\mathbb F_5$ the pair $(3,1)$ is a multiple of $(1,2)$. Over the fractions it is not. The slip is the same, the numbers that one may multiply by are different, and so the space is a different one. So nobody says "the vector space of the lists" without saying over which field, and Forsolk does not give anything out before the blank is filled in. The four operations are all that is needed for elimination, the method of A1 for systems of equations, so elimination works over each field.

## Why eight rules are worth a nail

Suppose that one can show something by using these eight lines and nothing else. Then it has been shown for all shelves in one go, also for those that nobody has built yet. Alice tried it. Is zero times a thing always the thing $\mathbf 0$?

$$0v=(0+0)v=0v+0v$$

This is rule 6. Add the opposite of $0v$ on both sides, and $\mathbf 0=0v$ is left. For lists one could have seen this at a glance. But now it is also true for recipes and for the dials of Number Eight. In the same way $v+(-1)v=(1-1)v=0v=\mathbf 0$, so $(-1)v$ is an opposite of $v$. Rule 8 was needed for this one, because it turns $v$ into $1v$. And there is only one opposite. If $v+w=\mathbf 0$ and $v+w'=\mathbf 0$, then $w=w+(v+w')=(w+v)+w'=w'$. So $(-1)v=-v$.

![Figure 6. A proof that uses only the eight rules is made once, and each shelf that obeys them may use it.](figs/06-en.svg)

So people try to find the card on as many shelves as they can.

| Thing | Sum | Multiple | Field |
|---|---|---|---|
| A sound, as air pressure in time | both sounds at once | the same sound louder or softer | real numbers |
| A setting of Number Eight | dial by dial | all dials times the same number | fractions |
| A solution of $x+y+z=0$ | again a solution | again a solution | any field |
| A list of 0 and 1 on the clock with two hours | $1+1=0$ at each place | only by 0 and 1 | $\mathbb F_2$, the numbers 0 and 1 of that clock |

The first line is what a mixing desk works with. The air adds two sounds by itself, and everything that is proved for vectors may be used for music.

## The road so far

![Figure 7. The road of this tale. The two checks in the middle are the ones that Oliver and Alice needed.](figs/07-en.svg)

::: {.verse}
**What Is a Vector?**

| It need not point, it need not fly,
|     It needs no length at all.
| You add two of a kind, or try
|     To stretch one, large or small.
|
| A recipe, a sound, a list
|     May lie upon the shelf.
| Go down the card, let none be missed,
|     And find it out yourself.
:::

Alice hung the card back on its nail. Then she went along the shelf with the recipes, with one hand on the wood. After $x^2$ came $x^3$, after $x^{40}$ came $x^{41}$. She walked for a good while, and the shelf did not stop. On the floor stood the basket for the customers, and it was a small one. How does one fetch things from a shelf without end, if the basket holds only so many?

## The mathematical secret

> Let $F$ be a field. A **vector space over $F$** is a set $V$ with a sum $u+v$ in $V$ for all $u,v$ in $V$ and a multiple $av$ in $V$ for all $a$ in $F$ and $v$ in $V$, such that for all $u,v,w$ in $V$ and all $a,b$ in $F$:
>
> 1. $u+v=v+u$
> 2. $(u+v)+w=u+(v+w)$
> 3. there is a $\mathbf 0$ in $V$ with $v+\mathbf 0=v$ for each $v$
> 4. for each $v$ there is a $-v$ in $V$ with $v+(-v)=\mathbf 0$
> 5. $a(u+v)=au+av$
> 6. $(a+b)v=av+bv$
> 7. $(ab)v=a(bv)$
> 8. $1v=v$
>
> The members of $V$ are called **vectors**, and the members of $F$ are called **scalars**.
>
> **Consequences:** in each vector space $0v=\mathbf 0$ and $(-1)v=-v$.
>
> **Subspace:** a part $W$ of $V$ is a vector space with the same sum and the same multiples if and only if $\mathbf 0$ is in $W$ and all sums $u+v$ and multiples $av$ of members of $W$ are in $W$ again.
>
> **Examples:** $F^n$, the lists of $n$ numbers from $F$, and $F[x]$, the polynomials in $x$ with coefficients from $F$. A polynomial is its list of coefficients.

How to read the signs: $u,v,w$ are vectors and $a,b$ are numbers. The number $0$ and the vector $\mathbf 0$ are two different things, and in $0v=\mathbf 0$ both appear. In rule 6 the plus on the left adds two numbers, and the plus on the right adds two vectors. The square brackets in $F[x]$ say that $x$ is a sign to calculate with.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Vector space | One card on one nail | One proof for lists, recipes, sounds and dials |
| Vector | A thing that lies on such a shelf, with or without a point | To add and to stretch |
| Rule 8 | The device that dropped the 2 | A rule that looks like a joke can be needed |
| Closed | The sum that fell off the board | The first check for each new shelf |
| Over $F$ | The blank at the top of the card | To say which numbers may stretch |

## Think about it

1. Another device keeps the second number: $c\cdot(x,y)=(cx,y)$. Which rule catches it?
2. On the clock with two hours, what values does the recipe $x+x^2$ give for $x=0$ and for $x=1$? Is it the recipe $\mathbf 0$?
3. Solve $x+2y=1$ and $2x+y=1$ on the clock with five hours.

::: {.answers}
**Answers.** 1. Rule 6. For $a=b=1$ the left side is $2(x,y)=(2x,y)$ and the right side is $(x,y)+(x,y)=(2x,2y)$. They are different when $y$ is not 0. Rules 5, 7 and 8 hold. 2. It gives $0+0=0$ and $1+1=0$. So all its values are 0, but the recipe is not $\mathbf 0$, because it says "one $x$ and one $x^2$". The shelf holds recipes and not values. Over the fractions this difference never shows. There are endlessly many fractions, and a recipe other than $\mathbf 0$ gives 0 for finitely many $x$ only. (We take the second half on trust here.) 3. Take twice the first equation away from the second: $-3y=-1$, so $3y=1$. The inverse of 3 is 2, so $y=2$ and $x=1-4=-3=2$. The check: $2+4=6$ and $4+2=6$, and both are 1.
:::

## History notes

**Peano's card.** The first list of rules of this kind is in a book that Giuseppe Peano published in Turin in 1888, "Calcolo geometrico". The rules say that $a+b=b+a$, that a number can be shared out over a sum, and also that $1a=a$. Peano named his teachers in the matter: Leibniz, Möbius, Grassmann and Hamilton. He knew that polynomials fit the rules too. The book had little influence for many years. In the 1890s Salvatore Pincherle studied operators on endless spaces, but he did not build on Peano. Stefan Banach put such rules at the beginning again in his dissertation of 1920. He needed them for spaces whose members are functions.

*Source: J. J. O'Connor and E. F. Robertson, "Abstract linear spaces", MacTutor, University of St Andrews.*
