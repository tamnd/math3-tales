---
title: Dividing a Recipe
form: 2
quote: "Whoever takes a card apart must put the pieces back in the right order. There is no right order. Put them back."
by: "Notice inside the drawer"
---

The drawer of the drawing office was eleven metres long, and the office was seven. Whoever wanted one of the last cards had to go out through the door, across the corridor and into the boiler room, where the end of the drawer stuck out of the wall. The stoker dried his socks on it.

At the other end sat the draughtswoman of the Dark Works. She had a pencil behind each ear and a third one in her hand, and she drew plans of machines that nobody was allowed to open.

Alice asked her in a low voice, as one does down there. In Chapter 4 she had seen that a machine can have rooms, and what is in a room stays in it. But she had no plan, only dials and a button. She could set a number on each dial, and this was her push. One press of the button was one beat, and then the dials showed new numbers. Could one find the rooms in this way?

"Yes," said the draughtswoman, "but you must first learn to cut a recipe."

A recipe says what to do with the beats of a machine. Take 3 times the push, 2 times what the dials show after one beat, and once what they show after two beats, and add it all up. On a card this is $3+2x+x^2$. The power of $x$ counts the beats.

![Figure 1. A card and the recipe on it. Each power of x stands for a number of beats, and the number in front says how much of it one takes.](figs/01-en.svg)

The handbook calls such a recipe a **polynomial** in $x$. The numbers in front are its **coefficients**, and they come from a field: from numbers that one can add, subtract, multiply and divide (but not by 0), such as the fractions, or the hours of a clock with five hours from Chapter 1. The highest power that is really there gives the **degree**, and its coefficient is the leading coefficient. The card above has degree 2.

## A card that says nothing

Oliver had been asked to tidy up. He began with the cards for the clock with two hours. This clock knows only 0 and 1, and on it $1+1$ is 0. One card said $x^2+x$. He tried hour 0 and got $0+0=0$. He tried hour 1 and got $1+1=0$.

"This card says 0 whatever you ask it," said Oliver, and he threw it into the wastepaper basket. It landed on Euclid, the cat, who lived there.

The draughtswoman took the card out again and brushed the hair off. Oliver had asked it both hours, she said, but in this office other things than hours would soon go into the place of $x$.

So a recipe is the list of its coefficients. Two recipes are equal if and only if their lists are equal. The card $x^2+x$ has the list $0,1,1$, and the recipe 0 has only zeros. They give the same value at both hours of this clock, and they are still two cards.

![Figure 2. Two cards for the clock with two hours. They give the same values at both hours, and their lists of coefficients are different.](figs/02-en.svg)

## Seventeen by five

Two cards lay on the table, $x^3-1$ and $x^2-1$. Cards that share a piece were to stand behind the same tab. A piece is a **factor** of degree 1 or more: $x+1$ is a piece of $x^2-1$, because $x^2-1=(x+1)(x-1)$. Oliver held the two cards against the lamp, one behind the other, and saw mainly the lamp.

"How do you divide 17 by 5?" asked Professor Abel. He had been sharpening the same pencil since breakfast.

You take 5 away three times, and 2 is left. Then you stop, because 2 is smaller than 5. With recipes "smaller" means "of smaller degree", and everything else stays as it was. We take $x$ times $x^2-1$ away, so that the highest power goes:

$$(x^3-1)-x\,(x^2-1)=x^3-1-x^3+x=x-1$$

The degree of $x-1$ is 1, and the degree of $x^2-1$ is 2. So we stop.

| We divide | by | It goes in | and leaves |
| --- | --- | --- | --- |
| $17$ | $5$ | $3$ times | $2$ |
| $x^3-1$ | $x^2-1$ | $x$ times | $x-1$ |
| $x^2-1$ | $x-1$ | $x+1$ times | $0$ |

![Figure 3. The first division, one column for each power. The highest power goes, and what is left has a smaller degree than the divisor.](figs/03-en.svg)

If the divisor begins with $2x^2$, one must divide by 2, and in a field one can. No other number is ever divided by. So this works over each field, and it always ends, because each step makes the degree smaller.

Could Oliver get another result with the same two cards? Suppose $a=qb+r$ and also $a=q'b+r'$. Then $(q-q')\,b=r'-r$. In a product the degrees add up, because in a field the two leading coefficients never give 0. So if $q$ and $q'$ were different, the left side would have at least the degree of $b$. The right side has a smaller one. So $q=q'$, and then $r=r'$.

## What both cards share

Look at the first division from the side of a piece. If a piece is in $x^3-1$ and in $x^2-1$, it is also in $x-1$, because $x-1$ is made of these two. And if a piece is in $x^2-1$ and in $x-1$, it is in $x^3-1=x\,(x^2-1)+(x-1)$. So the pair at the top and the pair below it share exactly the same pieces, and the pair below is smaller.

The second division leaves 0. Every recipe is a factor of 0, because 0 times it is 0. So the pair of $x-1$ and 0 shares just the pieces of $x-1$, and the largest piece that both cards share is $x-1$. This is their **greatest common divisor**: the common factor of the highest degree, with leading coefficient 1. (If the last card before the 0 were $2x-2$, one would divide it by 2.)

"This is Euclid's method," said the professor. The cat raised its head and lowered it again.

![Figure 4. Three pairs with the same common pieces. The remainder of each division goes into the next pair, until 0 is left.](figs/04-en.svg)

::: {.verse}
**Seventeen and Five**

| Three fives go into seventeen,
| And two are over. Why?
| No five will fit in two, so stop
| And put the scissors by.
|
| A recipe is cut like this:
| Strike out its highest power,
| And stop when what is left is short.
| It doesn't take an hour.
:::

The first division also gives a line that Alice wanted to rub out, because it was only on the way:

$$x-1=1\cdot(x^3-1)+(-x)\cdot(x^2-1)$$

"Leave it," said the draughtswoman, and she copied it onto her cuff. The common divisor is a mixture of the two cards. If two cards share no piece, the last card before the 0 is a number. Divided by itself it is 1, and so the number 1 is such a mixture. In 5.5 she will use this to cut a machine.

## One number in place of a division

To divide by $x-2$, one hardly has to divide. Take $x^3-1$ again:

$$x^3-1=(x^2+2x+4)(x-2)+7$$

Now put 2 in the place of $x$. The bracket $x-2$ is 0, so the whole product is 0, and only 7 is left. And $2^3-1$ is 7. In the same way the remainder by $x-c$ is always the value at $c$. So $x-c$ is a factor if and only if the value at $c$ is 0, and then $c$ is called a **root**. At 1 the value is $1-1=0$, and there is our piece $x-1$ again.

![Figure 5. The curve of x³ − 1. The height at 2 is the remainder by x − 2, and at 1 the curve meets the axis.](figs/05-en.svg)

## A card in red pencil

The next card said $x^2+1$. Oliver wanted to cut it over the fractions. A recipe of degree 2 can only fall into two factors of degree 1, and each of these brings a root: $ax+b$ is 0 at $-b/a$. But the square of a fraction is not negative, so $c^2+1$ is at least 1 and never 0. There is no root and no cut. A recipe of degree 1 or more that is not a product of two recipes of smaller degree is called **irreducible**. "CANNOT BE CUT," wrote Oliver on the card, in red.

Then Alice carried it to the shelf for the clock with five hours.

| Hour $c$ | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- | --- |
| $c^2$ | $0$ | $1$ | $4$ | $4$ | $1$ |
| $c^2+1$ | $1$ | $2$ | $0$ | $0$ | $2$ |

![Figure 6. The clock with five hours. Outside each hour stands the value of x² + 1 there, and at two hours it is 0.](figs/06-en.svg)

The hours 2 and 3 are roots. So $x-2$ and $x-3$ are factors, and on this clock they are the same as $x+3$ and $x+2$. The test: $(x+2)(x+3)=x^2+5x+6$, and here 5 is 0 and 6 is 1. The card came apart in Alice's hands. Oliver took the red pencil and wrote "OVER THERE" below his words, with an arrow to the fractions.

So "irreducible" says something about a recipe and a field together. The card $x^4-1$ shows it too. Over the fractions it has three pieces. On the clock with five hours it has four, because the piece $x^2+1$ falls into two. (There $x+1$ is also $x-4$.)

![Figure 7. The recipe x⁴ − 1 cut as far as it goes, over the fractions and on the clock with five hours.](figs/07-en.svg)

One warning goes with this. That a card without a root cannot be cut is true for the degrees 2 and 3, because there each cut has a factor of degree 1. The card $x^4+2x^2+1$ has no root over the fractions, and it is $(x^2+1)(x^2+1)$.

This is how the drawer is ordered. Each recipe of degree 1 or more is a number times irreducible pieces with leading coefficient 1. Whoever does the cutting finds the same pieces, and only the order can differ. We take this on trust. The proof is in the handbook, section 5.1, and it needs the line on the cuff.

## The road so far

![Figure 8. From the list on a card to its last pieces.](figs/08-en.svg)

Recipes can be divided like numbers, because each step takes the highest power away. From this come the common piece, the short way through the roots and the last pieces of a card.

::: {.verse}
**In Red**

| "It can't be cut," he wrote in red,
| And hung it by the five-hour clock.
| "Two twos and one are nought," it said.
| The card fell open at the knock.
|
| So when you write "It can't be split",
| Then write the field beside it too.
| The five-hour clock has opened it
| At hour three and hour two.
:::

The draughtswoman pushed the drawer shut, and in the boiler room something fell down softly. Then she put a small machine with two dials on the table and laid a card with an $x$ in front of it. Until now, only numbers had gone into the place of $x$. What happens if the machine goes in?

## The mathematical secret

> **Division with a remainder.** Let $F$ be a field, and let $a$ and $b$ be polynomials over $F$ with $b\neq0$. There is exactly one pair $q$, $r$ with $a=qb+r$, where $r=0$ or $\deg r<\deg b$.
>
> **Roots.** The remainder of $a$ by $x-c$ is $a(c)$. So $x-c$ divides $a$ if and only if $a(c)=0$.
>
> **Common divisor.** If $a$ and $b$ are not both 0, repeated division gives their greatest common divisor $d$, if one divides the last remainder that is not 0 by its leading coefficient. There are polynomials $s$ and $t$ with $d=sa+tb$. If $d=1$, the two are called coprime.
>
> **Irreducible factors.** Over a field each polynomial of degree at least 1 is a number times irreducible factors with leading coefficient 1. The list of the factors is unique up to the order.

The sign $\deg r$ means the degree of $r$. To divide $a$ means to be a factor of $a$: nothing is left over. The number 0 as a recipe has no degree, and so the box names it apart.

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |
| Polynomial | A card with a list, not its values | Put other things than numbers in |
| Remainder | 2 left from 17, $x-1$ left from $x^3-1$ | Make a question smaller |
| Root | A curve that meets the axis | Find a factor without a division |
| Greatest common divisor | Pairs that become smaller | Find what two recipes share |
| Mixture $sa+tb$ | The line on the cuff | Cut a machine in 5.5 |
| Irreducible | A card in red, with the field on it | Know where a recipe ends |

## Think about it

1. Divide $x^5-3x^3+x+2$ by $x^2-1$.
2. Is $x^3+x+1$ irreducible on the clock with two hours?
3. On the clock with two hours, $x^2+1$ is a product of two factors of degree 1. Which ones?

::: {.answers}
**Answers.** 1. Take $x^3$ times $x^2-1$ away: $-2x^3+x+2$ is left. Take $-2x$ times $x^2-1$ away: $-x+2$ is left, and its degree is 1. So the quotient is $x^3-2x$ and the remainder $-x+2$. 2. Yes. At 0 the value is 1, and at 1 it is $1+1+1=3$, which is 1 on this clock. There is no root, and for degree 3 this is enough. 3. At 1 the value is $1+1=0$, so $x-1$ is a factor, and here $-1$ is the same as 1. The product is $(x+1)(x+1)=x^2+2x+1=x^2+1$, because 2 is 0.
:::

## History notes

**Less than nothing, at nineteen.** Al-Samawal grew up in Baghdad and began to study mathematics seriously when he was about thirteen. At eighteen he had read almost all the mathematics that one could find, and at nineteen he wrote a book, *The Brilliant in Algebra*. In it he explains how one adds, subtracts, multiplies and divides polynomials, also with powers such as $x^{-1}$. To divide, he had to take away more than was there. His rule says that a positive number taken from an empty power leaves the same number, negative. He was also a doctor, and several rulers were among his patients.

*Source: J. J. O'Connor and E. F. Robertson, "Ibn Yahya al-Maghribi Al-Samawal", MacTutor History of Mathematics Archive.*
