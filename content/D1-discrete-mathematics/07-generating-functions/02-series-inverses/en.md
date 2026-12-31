---
title: The Line of Ones
form: 2
quote: "This label is longer than it looks. Do not iron."
by: "Washing instructions, sewn on by the laundress"
---

The label said $\dfrac1{1-x}$, and Oliver turned it over to look for the rest.

There was no rest. On the back there was only a little glue. Yet the towel line went out of the window with a card on each peg, across the yard, across the canal and into the mist, and on each of its cards stood a $1$. The laundress was at lunch, so nobody could be asked. Alice held the label up to the light, and Oliver counted the ones as far as the canal.

How can five signs on a stamp say what hangs on a line without an end?

## The line and its twin

On a nail beside the window hung a second line of the same kind, rolled up. Alice hung it below the first one, but she began one peg later, so that its first $1$ hung on peg $1$. This is the line of ones times $x$, because $x$ moves each card one peg further. Then she took the lower line away from the upper line, peg by peg.

![Figure 1. The line of ones, the same line one peg later, and what is left when the second is taken from the first.](figs/01-en.svg)

On peg $1$ she had $1-1=0$, and on peg $2$ again, and on each later peg, because out there each line has a $1$. Only peg $0$ has no twin. There $1-0=1$ is left. If we call the line of ones $S$, all this work is one short sentence, $S-xS=1$. The upper line is $S$ taken once, and the lower one is $S$ taken $x$ times. So together we have taken $S$ exactly $1-x$ times:

$$(1-x)\cdot S=1.$$

So the line $1-x$, which has a $1$ on peg $0$, a $-1$ on peg $1$ and zeros after that, makes the line $1$ out of the line of ones. (A card may well be negative. The laundress uses such cards for things that she owes.) A line $B$ with $A\cdot B=1$ is called the **inverse** of $A$, and one writes $\dfrac1A$ for it. The label says exactly this: hung here is the line that gives $1$ when it is multiplied by $1-x$:

$$\frac1{1-x}=1+x+x^2+x^3+\cdots.$$

The fraction bar is no division of numbers, for $x$ is still only a name. In the same way $\dfrac CA$ is the line that gives $C$ when it is multiplied by $A$. It is $C$ times the inverse of $A$.

::: {.verse}
**The Line Without Its Twin**

| A line of ones runs out of sight,
|     Its twin hangs one peg on.
| Go peg by peg from left to right,
|     And pair by pair is gone.
|
| Peg eight has one less one, so none,
|     Peg eighteen has the same.
| The pegs fall empty, one by one,
|     Where line and twin both came.
|
| But at the window, left to wait,
|     One card hangs on its own.
| The twin set out a peg too late
|     And left that card alone.
:::

## A peg inside the kitchen

Oliver was delighted, and at once he wanted a stamp for each line in the house. He began with the shortest, the line $x$, which has a single $1$ on peg $1$. So he looked for a line $B$ with $x\cdot B=1$. This must be easy, he thought, for one only has to push the $1$ back from peg $1$ to peg $0$.

But multiplication by $x$ pushes each card one peg away from the window. To arrive on peg $0$, a card would have to start on a peg before it. Oliver went into the kitchen, held a card in the air behind the window, and asked for a peg with the number $-1$. The laundress, who was eating her soup there, looked at the place and said that this was where the salt stood.

![Figure 2. Multiplied by x, each line has a 0 on peg 0. A card that is to land there would have to start inside the kitchen.](figs/02-en.svg)

So $x$ has no inverse. The same happens to each line whose card on peg $0$ is a $0$: on peg $0$ of a product there is only the one term $a_0b_0$, and $0\cdot b_0$ is never $1$.

## One peg after the other

What if the card on peg $0$ is not $0$? Professor Abel laid a new line on the table, $1-x-x^2$. Can it be inverted?

Alice did not know, so she called the cards of the unknown line $b_0,b_1,b_2,\dots$ and looked at the product one peg at a time. It has to be $1$ on peg $0$ and $0$ on all others.

| Peg | What the product has there | What it must be | So the new card is |
|---:|---|---:|---|
| 0 | $1\cdot b_0$ | 1 | $b_0=1$ |
| 1 | $b_1-b_0$ | 0 | $b_1=b_0=1$ |
| 2 | $b_2-b_1-b_0$ | 0 | $b_2=1+1=2$ |
| 3 | $b_3-b_2-b_1$ | 0 | $b_3=2+1=3$ |
| 4 | $b_4-b_3-b_2$ | 0 | $b_4=3+2=5$ |

From peg $2$ on, each row of the table says the same: the new card is the sum of the two cards before it. "Those are my cuffs!" cried Oliver. They were indeed the numbers of the paver from Chapter 6, all of them, and the label for them is $\dfrac1{1-x-x^2}$.

![Figure 3. The unknown line is filled from the window outwards. Each new card needs only cards that already hang there.](figs/03-en.svg)

Nothing in this work is special to $1-x-x^2$. Take any line with cards $a_0,a_1,a_2,\dots$ and $a_0\ne0$. On peg $0$ we need $a_0b_0=1$, which gives $b_0=\tfrac1{a_0}$. On each later peg $n$ we need

$$a_0b_n+\underbrace{a_1b_{n-1}+\cdots+a_nb_0}_{\text{all known by now}}=0.$$

There is one new card $b_n$ in this equation, and one may divide by $a_0$. So $b_n$ can always be found, and it has only one possible value. This gives the rule: **a line has an inverse exactly when its card on peg $0$ is not $0$, and then it has only one.** The new cards may be fractions. For $2-x$ they are $\tfrac12,\tfrac14,\tfrac18$ and so on.

## Other lines from the same stamp

One stamp makes many others. We put $2x$ where the label has $x$. This is allowed: write $2x$ for each $x$ in the line and in its twin, and the same pairs still cancel. Then $x^n$ becomes $(2x)^n=2^nx^n$, and the card on peg $n$ becomes $2^n$:

$$\frac1{1-2x}=1+2x+4x^2+8x^3+\cdots.$$

One can also test it. In the product with $1-2x$, peg $n$ holds $2^n-2\cdot2^{n-1}=0$, for each $n$ from $1$ on. In the same way any number $c$ in place of the $2$ gives the cards $1,c,c^2,c^3,\dots$

| In the place of $x$ | Label | Cards on the line |
|---|---|---|
| $2x$ | $\dfrac1{1-2x}$ | $1,2,4,8,16,\dots$ |
| $-x$ | $\dfrac1{1+x}$ | $1,-1,1,-1,1,\dots$ |
| $x^2$ | $\dfrac1{1-x^2}$ | $1,0,1,0,1,\dots$ |

![Figure 4. Three lines from the line of ones: doubled at each peg, with changing signs, and with every second peg empty.](figs/04-en.svg)

Oliver wrote $1+x$ in the place of $x$ and found that it was forbidden. In $1+(1+x)+(1+x)^2+\cdots$ each bracket puts a $1$ on peg $0$. The card there would have to be $1+1+1+\cdots$ without an end, and no such number exists. With $2x$ or $x^2$ this cannot happen, because the higher powers start further and further away from the window. Peg $n$ gets something only from the first few powers. So this is the rule for an outer line without an end, such as the line of ones: one may put a line in the place of its $x$ if the card of that line on peg $0$ is $0$, and not otherwise. If the outer line has an end, every sum has an end too, and any line may go in. For example, $1+x$ in the place of $x$ makes $1+(1+x)^2=2+2x+x^2$ out of $1+x^2$.

![Figure 5. With 1 + x in the place of x, every power adds a 1 on peg 0, and the sum never stops. With 2x, only one power reaches each peg.](figs/05-en.svg)

## The meter on the wall

After lunch the man from the waterworks came and read the meter. It showed all the water since Thursday. The laundress wanted to know something else, the water of each day. In her book stood, in barrels, $3$, $1$, $4$, $1$ and $5$ for the five days.

Alice hung these five numbers on a line and multiplied it by the line of ones. All cards of the second line are $1$, so peg $n$ of the product is $a_0\cdot1+a_1\cdot1+\cdots+a_n\cdot1$. That is everything up to peg $n$:

$$3,\quad 3+1=4,\quad 4+4=8,\quad 8+1=9,\quad 9+5=14.$$

The meter stood at $14$. **To divide a line by $1-x$ is to make its running totals.** To multiply by $1-x$ takes the totals apart again, because it subtracts from each card the card before it: $4-3=1$, $8-4=4$, $9-8=1$, $14-9=5$.

![Figure 6. The water of each day and the running totals on the meter. One way is a division by 1 - x, the way back is a multiplication.](figs/06-en.svg)

Money is often kept in two ways like this: the coins of each day, and the sum in the box.

## Shirts of three colours

We can also make running totals of the line of ones. This gives $1,2,3,4,\dots$, the line for shirts that are white or blue. Once more gives $1,3,6,10,\dots$, and we know that line too, from the parcels of this morning. In the language of labels they are

$$\frac1{(1-x)^2}=1+2x+3x^2+4x^3+\cdots,\qquad\frac1{(1-x)^3}=1+3x+6x^2+10x^3+\cdots.$$

This is no accident. Each colour gives one line of ones, because there is one bundle of each size in white only, one in blue only, one in yellow only. A product counts the ways to put them together. So the card on peg $n$ of $\frac1{(1-x)^k}$ says how many bundles of $n$ shirts there are in $k$ colours, if only the number of each colour counts. Chapter 2 counted this with sticks: lay the $n$ shirts in a row and put $k-1$ sticks between the colours. There are $n+k-1$ places, and we choose the places of the sticks. The card is

$$\binom{n+k-1}{k-1}.$$

For $3$ shirts in $3$ colours this is $\binom52=10$, and $10$ is the card on peg $3$.

![Figure 7. Three shirts and two sticks. The shirts before the first stick are white, those between the sticks blue, those after the second stick yellow. There are 10 rows.](figs/07-en.svg)

## The road so far

![Figure 8. From one stamp to many.](figs/08-en.svg)

Oliver asked for a new shirt with the label $\dfrac1{1-x-x^2}$ sewn into the cuff. It was much lighter to wear than the numbers. Alice wrote under it:

::: {.verse}
**What Goes on a Stamp**

| A line of ones that never ends
| Goes on a letter to your friends:
| Write one above, and write below
| One minus x, and let it go.
| Put in two x, the cards will double.
| Put in one plus x, and there's trouble.
| But x itself comes to a halt:
| The card it needs hangs by the salt.
:::

The label in the cuff says all the numbers of the paver. But the paver himself wants to know what hangs on peg $50$, and he has no wish to walk past forty-nine others. Can one read a single card far out on the line, straight from the label?

## The mathematical secret

> **Inverse:** $B$ is the inverse of $A$ if $A\cdot B=1$. One writes $B=\dfrac1A$. It exists exactly when $a_0\ne0$, and then it is the only one:
>
> $$b_0=\frac1{a_0},\qquad b_n=-\frac{a_1b_{n-1}+a_2b_{n-2}+\cdots+a_nb_0}{a_0}\quad(n\ge1).$$
>
> **Geometric series:** $\dfrac1{1-x}=1+x+x^2+\cdots$, and for each number $c$ the coefficient of $x^n$ in $\dfrac1{1-cx}$ is $c^n$.
>
> **Running totals:** the coefficient of $x^n$ in $\dfrac{A(x)}{1-x}$ is $a_0+a_1+\cdots+a_n$.
>
> **Powers:** for $k\ge1$ the coefficient of $x^n$ in $\dfrac1{(1-x)^k}$ is $\binom{n+k-1}{k-1}$.
>
> **Putting in:** a series $G(x)$ may stand in the place of $x$ if its coefficient of $x^0$ is $0$. If the outer series has only finitely many terms, any $G(x)$ may stand there.

In school one learns $1+x+x^2+\cdots=\frac1{1-x}$ for numbers $x$ between $-1$ and $1$. Here no such condition is needed, because no number is put in.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\frac1{1-x}$ | A line minus its twin that starts one peg later | Write an endless line of ones on a stamp |
| Inverse | Fill the pegs one after the other | Undo a multiplication |
| No inverse if $a_0=0$ | The peg $-1$ would be in the kitchen | Know when one may not divide |
| $\frac1{1-cx}$ | Each card is $c$ times the one before | Recognise the powers of a number |
| Division by $1-x$ | The water meter | Add up everything so far |
| $\frac1{(1-x)^k}$ | Shirts in a row with $k-1$ sticks | Count bundles in $k$ colours |

## Think about it

1. What hangs on the first four pegs of $\dfrac1{1-3x}$, and which rule takes you from one card to the next?
2. Which of the lines $5+x$, $x+x^2$ and $1-x^3$ have an inverse?
3. The line $\dfrac{1+x}{1-x}$ is the line of the running totals of $1+x$. What are its cards?

::: {.answers}
**Answers.** 1. The cards are $1,3,9,27$. Each card is three times the card before it. 2. The first and the third, because their cards on peg $0$ are $5$ and $1$. The line $x+x^2$ has a $0$ on peg $0$, so it has no inverse. 3. The line $1+x$ has the cards $1,1,0,0,\dots$, so the totals are $1,2,2,2,\dots$ From peg $1$ on nothing new comes in.
:::

## History notes

**Euler gets tired of dividing.** In the fourth chapter of his *Introduction to the Analysis of the Infinite*, Leonhard Euler turns fractions into endless series. First he divides again and again, as one divides numbers on paper. He finds this wearisome. Then he shows a second way. He writes a series with unknown letters in the place of the coefficients, multiplies it by the lower part of the fraction, and compares each power of the variable on both sides. When the lower part has three terms, he finds that each coefficient comes from the two before it. That is how Alice filled the line with the label $\tfrac1{1-x-x^2}$.

*Source: L. Euler, "Introductio in analysin infinitorum", vol. 1, Chapter 4, translated by Ian Bruce.*
