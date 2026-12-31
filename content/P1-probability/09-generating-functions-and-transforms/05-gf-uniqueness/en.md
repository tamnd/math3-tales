---
title: The Same Sums, as Often
form: 2
quote: "For years I shouted at that cupboard, and it opened when it liked. Now I hear that it was fair."
by: "The eldest of the three Drizzle sisters"
---

On Thursday the door of the cupboard fell off. It fell flat on its back, and the iron plate jumped off. Two dice rolled over the floor and lay still under the lamp. For the first time in the history of the archive, somebody could look at them.

Oliver picked them up. He turned one of them around, and then the other, and then he turned them once more. The first die had the numbers $1,2,2,3,3,4$. The second die had $1,3,4,5,6,8$.

The archivist took the register from the shelf. Under $3{,}600$ sums stood his own handwriting: "Two usual dice. Proved." The numbers had agreed so well. Had the register been wrong for years?

![Figure 1. The door on the floor, and the two dice as nobody had seen them before.](figs/01-en.svg)

## Thirty-six pairs

Think first. One die has an $8$, the other has two $2$, and neither has a $7$. Do such dice give the sums from $2$ to $12$ as often as two usual ones? Oliver was sure that they do not. He had the pen in his hand already to cross out the archivist's line.

Alice made the table. Each die has six faces, and we take them as equally likely. The two dice are independent. So each of the $36$ pairs has the chance $\frac1{36}$:

| | 1 | 3 | 4 | 5 | 6 | 8 |
|---|---:|---:|---:|---:|---:|---:|
| **1** | 2 | 4 | 5 | 6 | 7 | 9 |
| **2** | 3 | 5 | 6 | 7 | 8 | 10 |
| **2** | 3 | 5 | 6 | 7 | 8 | 10 |
| **3** | 4 | 6 | 7 | 8 | 9 | 11 |
| **3** | 4 | 6 | 7 | 8 | 9 | 11 |
| **4** | 5 | 7 | 8 | 9 | 10 | 12 |

Now count. The $2$ stands there once, the $3$ twice, the $4$ three times. The $7$ stands there six times. Then it goes down again, to one $12$. These are the numbers of ways $1,2,3,4,5,6,5,4,3,2,1$ of two usual dice, without a single exception.

![Figure 2. Each sum has as many pairs with the odd dice as with two usual ones. The pairs themselves are different.](figs/02-en.svg)

Oliver put the pen down. The register was right, sum by sum. But counting shows only that it is so. It does not say why, and it does not say if there are still other dice that could sit behind such a dial.

## The calculator gives the first hint

The hangers know more than the table. In tale 9.2 we multiplied the hanger of a usual die by itself, and at $s=10$ a calculator did it: $111{,}111^2=12{,}345{,}654{,}321$. The digits are the numbers of ways.

What do the odd dice give? The small die has one $1$, two $2$, two $3$ and one $4$. Written in digits from the $4$ down to the $1$, this is $1221$. The large die has one face each for $8$, $6$, $5$, $4$, $3$ and $1$, and none for $7$ and $2$, which gives $10{,}111{,}101$. Multiply:

$$1221\cdot10{,}111{,}101=12{,}345{,}654{,}321$$

It is the same number. So one number can be a product in two ways. That happens every day: $12$ is $2\cdot6$, and it is also $3\cdot4$, because $12$ consists of the smaller factors $2$, $2$ and $3$, and one can put them into two heaps in more than one way. Let us look for the smaller factors here:

$$111{,}111=11\cdot111\cdot91$$

And there are the odd dice: $11\cdot111=1221$, and $11\cdot111\cdot91\cdot91=10{,}111{,}101$. The two numbers $91$ have both gone to the large die.

## Eight cards

Can one do the same with whole hangers, for each $s$ and not only for $10$? We leave out the factor $\frac16$, so that each ticket counts faces. A usual die is $s+s^2+\dots+s^6$. All terms have a factor $s$, and in the rest we take the terms in pairs:

$$1+s+s^2+s^3+s^4+s^5=(1+s)(1+s^2+s^4)$$

The last bracket falls apart too. It is $(1+s^2)^2-s^2$, a difference of two squares. The rule $a^2-b^2=(a+b)(a-b)$ turns it into $(1+s+s^2)(1-s+s^2)$. Altogether a usual die consists of four factors:

$$s\cdot(1+s)\cdot(1+s+s^2)\cdot(1-s+s^2)$$

At $s=10$ the last three are $11$, $111$ and $91$, as before. Alice wrote each factor on a card. Two usual dice need each card twice, so eight cards lay on the table. To make two dice with the same sums, one has to share these eight cards between two heaps. The product of each heap must be the hanger of a die.

Which heaps are dice? Put $s=1$. Then each term is just its ticket, and the hanger counts the faces. There must be six.

| Card | Its value at $s=1$ | What a die needs |
|---|---:|---|
| $s$ | 1 | one, because no face shows $0$ |
| $1+s$ | 2 | one, for the factor $2$ in $6$ |
| $1+s+s^2$ | 3 | one, for the factor $3$ in $6$ |
| $1-s+s^2$ | 1 | free |

The first line needs a word. Without a card $s$ the hanger does not begin at peg $1$, and the die gets a face with $0$. There are two such cards and two dice, so each die gets one. In the next two lines the values in a heap must multiply to $6$, and with the numbers $1,1,2,2,3,3$ this works only with one $2$ and one $3$ for each die.

So six of the eight cards have no choice. Only the two cards $1-s+s^2$ are left, and their value at $1$ is $1$, so they do not change the number of faces. Either each die gets one of them, and we have two usual dice. Or one die gets both. The die without one is

$$s(1+s)(1+s+s^2)=s+2s^2+2s^3+s^4$$

These are the faces $1,2,2,3,3,4$. For the die with both we multiply by $1-s+s^2$ two times more. After the first time we have a usual die, and after the second time

$$s+s^3+s^4+s^5+s^6+s^8$$

These are $1,3,4,5,6,8$. It could have gone wrong here, because the card has a minus and a die cannot have minus one face. But all tickets that remain are $0$ or $1$.

![Figure 3. The eight cards, shared in two ways. Only the two orange cards have a choice.](figs/03-en.svg)

So the odd dice are no accident, and there is no third pair with faces from $1$ on. Two things we take on trust. The four cards cannot be cut into still smaller ones with whole numbers. And the whole product can be cut into such smallest cards in only one way, as $12$ always gives $2$, $2$ and $3$. Then every such die is a heap of these cards. The article in the note at the end has the proof.

::: {.verse}
**The Dice Behind the Plate**

| You never asked us what we were.
| You heard us roll, you heard us stir,
| You read the dial and wrote it down,
| And called us usual in the town.
| One has an eight. One has two twos.
| The door is off, and that is news.
| We told no lie. Each sum was true,
| And every one we showed to you.
:::

## What the dial could not tell

The archivist looked at the word "Proved" as one looks at a stain. What had the register shown? It had shown that the sums come as often as with two usual dice, and this is still true. But the function of the sum does not fix the two terms. Two different pairs of dice fit it. A register with a million pulls would not have found out more.

One can tell the dice apart by a question that is not about the sum. How often do both dice show the same number? With usual dice there are six such pairs, $1$ and $1$ up to $6$ and $6$. With the odd dice, $1$ and $1$ is one pair, the two $3$ of the small die meet the $3$ of the large one, and $4$ and $4$ is one more.

| | Two usual dice | The odd dice |
|---|---:|---:|
| Chance of the sum $7$ | $\frac6{36}$ | $\frac6{36}$ |
| Chance of twice the same number | $\frac6{36}$ | $\frac4{36}$ |
| Mean of the two dice | $3.5$ and $3.5$ | $2.5$ and $4.5$ |

So in a game that counts only sums, one may use the odd dice and nobody loses by it. In a game with a prize for equal numbers one may not.

![Figure 4. The pairs with equal numbers: six with the usual dice, four with the odd ones.](figs/04-en.svg)

## One curve, one law

We have used one thing all the time: the same function means the same table. For counts we know it from tale 9.1, where one takes the tickets off the hanger near $s=0$. For the curves of tale 9.4 there are no tickets to take off. But it is still true. **If two variables have the same moment generating function in a piece around $0$, and it is finite there, then they have the same law.** The proof needs other tools and comes in volume P3, chapter 6. We take it on trust here.

This makes sums short. Two small errors are independent, and each follows the hill with the mean $0$ and the variance $1$. What law has their sum? In tale 9.4 this hill had the function $e^{t^2/2}$. The product of two such functions is $e^{t^2}$. We know this one as well: it belongs to the hill with the mean $0$ and the variance $2$. So the sum has exactly this law. Two hills add up to a hill, which is $\sqrt2$ times as wide.

![Figure 5. Blue: the hill of one error. Orange: the hill of the sum of two independent errors, with the variance 2.](figs/05-en.svg)

The condition "finite around $0$" is needed. Let $Z$ follow the hill, and take $X=e^Z$. The mean of $X^j$ is the mean of $e^{jZ}$, and that is the function of the hill at $t=j$, so $e^{j^2/2}$. There is another law, with a wavy thickness, that has the same mean of $X$, of $X^2$, of $X^3$, and of all further powers. So all these means together do not fix the law. The condition fails here: $e^{tX}$ is an exponential of an exponential, and this grows so fast that its mean is infinite for each $t>0$. The calculation is in the handbook, section 9.5.

![Figure 6. The law of X, the exponential of Z, and another law. The means of X, of X squared and of all further powers are the same for both.](figs/06-en.svg)

## The road so far

![Figure 7. From a table of pairs to eight cards, and to the rule behind them.](figs/07-en.svg)

Oliver screwed the door on again, with the odd dice inside. The archivist crossed out his last word himself. Now it says: "Two dice. The sums agree with usual ones." He also put a new plate on the door, and there the faces of both dice stand for everybody to read.

By the evening the whole town knew, and a hundred letters lay on the mat. Each asked if the writer's own sum had been fair. The archivist cannot write a hundred answers in one evening. But he owns two rubber stamps, "probably" and "probably not", a coin, and for the stamp "probably" a small pad with ink for $74$ prints. Will that be enough? And how rare is an evening on which it is not?

## The mathematical secret

> **Counts:** if $G_X(s)=G_Y(s)$ for all $s$ in an interval around $0$, then $X$ and $Y$ have the same table of chances.
>
> **Uniqueness:** if $M_X(t)=M_Y(t)<\infty$ for all $t$ with $-h<t<h$, for one $h>0$, then $X$ and $Y$ have the same law. (Without proof here.)
>
> **The condition is needed:** there are two different laws whose moments $\mathbb E[X^j]$ are finite and equal for each $j=0,1,2,\dots$
>
> **How to use it:** calculate the function of a sum of independent terms as a product, and look up which law has this function. A sum of independent normal variables is normal. The means add up, and so do the variances.
>
> **Odd dice:** let two dice have six equally likely faces each, with whole numbers from $1$ on. If their sum has the law of two usual dice, then either both are usual, or they are $1,2,2,3,3,4$ and $1,3,4,5,6,8$.

How to read the signs: $<\infty$ means "is finite". If the functions of two sums are equal, the sums have the same law. The single terms may still have different laws. The waiting time until the bell has rung $n$ times has the function $\frac1{(1-3t)^n}$. The law of such a sum of waits is called the gamma law (chapter 6), and this is its function.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Same function, same law | One hanger for two pairs of dice | Compare laws without a table |
| Factor cards | Eight cards in two heaps | Find all dice with the same sums |
| Value at $1$ | The number of faces is $6$ | See which cards have no choice |
| The sum hides its terms | The dial in front of the plate | Know what a register can show |
| Recognize the product | Two hills give a hill | Find the law of a sum in one line |
| Equal moments are too little | The wavy thickness | Remember "finite around $0$" |

## Think about it

1. On a small die with four faces stand the numbers $1$ to $4$. Its hanger, without the factor $\frac14$, is $s(1+s)(1+s^2)$. Find a pair of two other dice with four faces each that has the same sums as two of these. (What are the values of the cards at $1$?)
2. If a face may also show $0$, are there more pairs that have the sums of two usual dice? Give one.
3. Oliver proposes a game with the odd dice. Each player takes one die, and the larger number wins. "It is fair," he says, "because the sums are as with usual dice." Is he right?

::: {.answers}
**Answers.** 1. The cards have the values $1$, $2$ and $2$, each card twice. Each die needs one $s$ and two cards with the value $2$. So one die can take $1+s$ two times, and the other can take $1+s^2$ two times. That gives $s(1+s)^2=s+2s^2+s^3$, the faces $1,2,2,3$, and $s(1+s^2)^2=s+2s^3+s^5$, the faces $1,3,3,5$. 2. Yes. Take $1$ away from each face of one die and add $1$ to each face of the other. The faces $0,1,1,2,2,3$ and $2,4,5,6,7,9$ have the same sums. Now both cards $s$ lie in one heap. 3. No. The large die wins in $26$ of the $36$ pairs, and the small one in $6$. The four remaining pairs are equal. The sum does not know who has won.
:::

## History notes

**The dice of Mr. Sicherman.** The pair with the faces $1,2,2,3,3,4$ and $1,3,4,5,6,8$ was first found by George Sicherman. Martin Gardner told the readers of his column in "Scientific American" about it. In 1979 the mathematicians Joseph Gallian and David Rusin wrote an article on the question, for dice with any number of faces. They cut the function of a die into its smallest factors, as we did with the cards, and shared the factors out again. For two dice with six faces they, too, find exactly one new pair with positive whole numbers.

*Source: J. A. Gallian and D. J. Rusin, "Cyclotomic polynomials and nonstandard dice", Discrete Mathematics 27 (1979), pages 245 to 259.*
