---
title: The Rules of the Yard
form: 2
quote: "There used to be a ninth rule, until we found out that it was the third one in a wig."
by: "The mason, while he wiped his board"
---

At the gate of the mason's yard hangs a board with eight lines of chalk. Everything that happens to a number behind this gate, says the mason, has to happen according to the board. Oliver read it twice and was worried. Nothing on it said that a number times $0$ is $0$. Nothing said that minus times minus is plus, although he had been made to learn that by heart. And there was a third gap, which he noticed only when the morning's orders came in.

One slip said: *Please send a stone that is longer than nothing and shorter than one finger. In whole fingers, as always.*

Oliver took a ruler and went to look for it. He looked behind the shed, under the cart and in the mason's lunch. An hour later he came back with dust in his hair and said that he was nearly sure that there was no such stone. "Nearly," said the mason. "The board is sure."

How can eight lines be sure of something that they do not even mention?

## Eight lines of chalk

Stones in this yard are measured by the width of the mason's finger, and always in whole fingers. There are numbers below $0$ too, because one can owe stones. The numbers $\dots,-2,-1,0,1,2,\dots$ are the **integers**, or whole numbers, and this is what the board says about them. The letters stand for any of them.

| Rule | What it says | For example |
|---|---|---|
| 1 | The order does not matter in a sum or in a product. | $3+5=5+3$ |
| 2 | In a sum of three numbers, or in a product of three, the brackets do not matter. | $(2+3)+4=2+(3+4)$ |
| 3 | A number times a sum may be shared out: $a(b+c)=ab+ac$. | $2\,(3+4)=2\cdot3+2\cdot4$ |
| 4 | Adding $0$ changes nothing, and multiplying by $1$ changes nothing. $0$ and $1$ are different. | $7+0=7$, $\ 7\cdot1=7$ |
| 5 | For each number $a$ there is a number $-a$, so that the two add up to $0$. | $3+(-3)=0$ |
| 6 | The sum and the product of two positive numbers are positive. | $2+5$, $\ 2\cdot5$ |
| 7 | Each number is exactly one of these: positive, or $0$, or the opposite of a positive number. | $4$, $\ 0$, $\ -4$ |
| 8 | If a collection of numbers is not empty and has no number below $0$, then one of its numbers is the smallest. | $9,5,8$: the $5$ |

![Figure 1. The board at the gate. Oliver has already brought the chalk for the missing lines.](figs/01-en.svg)

Rule 8 holds for endless collections too. The even numbers above $0$ never stop, and still one of them is the smallest, the $2$.

We take these eight lines as given. Chapter 11 builds the integers from simpler things and then proves the lines too. Today the question is another one. What else is true, if they are?

A fact that is reached from the board by steps that are all allowed needs no line of its own. That is the idea of the board. It is short because **the rest can be proved from it**.

## Times nothing

Alice began with the first gap, $5\cdot0$. The board says little about $0$, only that adding it changes nothing. So begin there: $0+0=0$. Multiply both sides by $5$, and share out the left side by Rule 3.

$$5\cdot0+5\cdot0=5\cdot0$$

Whatever $5\cdot0$ may be, two of them are as much as one of them. Now take one away on each side, which means that you add its opposite, and Rule 5 says that it has one. What remains is $5\cdot0=0$.

![Figure 2. Two boxes weigh as much as one. Take one box from each side, and the last box has to be empty.](figs/02-en.svg)

The $5$ did no work of its own in this. Put any integer $a$ in its place, and each step still stands. So $a\cdot0=0$ for all of them.

## Two debts are crossed out

In his first two days in the yard Oliver broke three stones, and then three more. In the mason's book each accident is a line that says $-3$. On the third day the mason crossed out both lines. The stones had been cracked before, he said.

::: {.verse}
**Two Lines in the Book**

| I owed him three stones, and I owed him three more.
| He crossed out both lines in the book by the door.
| He gave me no stone, not a chip, not a crumb,
| But I'm richer by six than I was. That's the sum.
:::

To take away two debts of three stones is a gain of six stones. This makes $(-2)\cdot(-3)=6$ pleasant to believe. But it is a story, and a story is not on the board. Perhaps people just agreed on it one day, and could have agreed on $-6$?

They could not. First look at $(-2)\cdot3$. By Rule 3, $2\cdot3+(-2)\cdot3$ is $(2+(-2))\cdot3$. That is $0\cdot3$, and so it is $0$. So $(-2)\cdot3$ is a number that gives $0$ when $6$ is added. Only $-6$ does that, because if $x+6=0$, we may add $-6$ on both sides and find $x=-6$.

Now do the same once more, with a sum of $3$ and $-3$.

$$0=(-2)\cdot(3+(-3))=\underbrace{(-2)\cdot3}_{-6}+(-2)\cdot(-3)$$

Something is added to $-6$ and the result is $0$. That something is $6$. Whoever wants a different answer has to wipe out one of Rules 1 to 5. Rule 3, the sharing out, was used in both steps.

![Figure 3. The number −2 times 3, 2, 1, 0, −1, −2, −3. Each step to the right adds 2. By Rule 3 the steps keep their size when the factor goes below 0.](figs/03-en.svg)

The same steps with $a$ and $b$ in place of $2$ and $3$ give $(-a)\,b=-(ab)$ and $(-a)(-b)=ab$ for all integers. With $1$ in place of $a$ the first one says $(-1)\cdot b=-b$. And since $-a$ and $a$ add up to $0$, the opposite of $-a$ is $a$ again.

## What turns round in a mirror

Rules 6 and 7 speak about "positive". From them one gets "less than": $a<b$ means that $b-a$ is positive. So $2<5$, because $3$ is positive. Now multiply both numbers by $-1$. They change sides like people in a mirror, and the one that was behind is in front: $-5<-2$.

![Figure 4. Multiplying by −1 is a mirror that stands at 0. The order turns round.](figs/04-en.svg)

Why does this happen? Look at the difference. In $2<5$ it is $5-2=3$. Multiply by $4$, and the new difference is $4\cdot5-4\cdot2=4\cdot3$. That is positive by Rule 6, so $8<20$, and the order stays. In the same way $cb-ca=c\,(b-a)$ is positive whenever $a<b$ and $c$ is positive, so $ca<cb$.

If $c$ is negative, $-c$ is positive. Then $(-c)(b-a)=ca-cb$ is positive, and that means $cb<ca$. **A positive factor keeps the order, and a negative factor turns it round.** If you do not know the sign of your factor, you do not know which of the two you have.

This is where Oliver went wrong. He wanted to show that each number whose square is larger than itself is larger than $1$.

| Line | What Oliver wrote | |
|---|---|---|
| 1 | Suppose $x\cdot x>x$. | |
| 2 | That is the same as $x\cdot x>1\cdot x$. | Rule 4 |
| 3 | Leave out the $x$ on both sides: $x>1$. | |

Can you find the line that fails? Try $x=-3$. Its square is $9$, and $9>-3$, but $-3$ is not larger than $1$. It is line 3. To leave out a factor on both sides is allowed in an inequality only if the factor is positive, and nobody has said that $x$ is.

In an equation the sign of the factor does no harm, but the factor must not be $0$. From $0\cdot2=0\cdot5$ nobody should learn that $2=5$. If $a$ is not $0$, however, $ab=ac$ does give $b=c$. For then $a(b-c)=0$, and by Rules 6 and 7 a product is $0$ only if one of its factors is $0$.

One more thing falls out of the mirror. The square of an integer that is not $0$ is positive. If $a$ is positive, Rule 6 says so. If not, $-a$ is positive, and $(-a)(-a)$ is the same as $a\cdot a$. So $1$ is positive, since it is $1\cdot1$ and not $0$.

## The stone that nobody can send

Now for the order. Suppose that there are integers between $0$ and $1$. Then Rule 8 gives us the smallest of them. Call it $s$. We have

$$0<s<1.$$

Multiply all three by $s$. It is positive, so nothing turns round: $0<s\cdot s<s$. But look at $s\cdot s$. We multiply numbers here, so this is a number again, and a stone can have that length. It is an integer, it is larger than $0$, and it is smaller than $s$. So it lies between $0$ and $1$ as well, and $s$ was not the smallest. This cannot be. **There is no integer between $0$ and $1$.**

![Figure 5. Between 0 and 1, drawn very large. If s were the shortest length there, the number s times s would be a shorter length.](figs/05-en.svg)

Is Rule 8 needed for this? Think of a yard next door in which fractions are allowed. There Rules 1 to 7 hold too. But there $\frac12$ lies between $0$ and $1$, and so do $\frac14$, $\frac18$ and $\frac1{16}$, each half as long as the one before. In this row there is no shortest stone. So from Rules 1 to 7 alone nobody can ever prove that the gap is empty, because in the yard next door it is not. The last line of the board is the one that keeps the integers apart from the fractions.

![Figure 6. In the yard next door each stone has one that is half as long. There Rule 8 fails, and the gap is full.](figs/06-en.svg)

The other gaps are empty as well. A number between $7$ and $8$, less $7$, would lie between $0$ and $1$. So an integer that is larger than $7$ is at least $8$, and we shall lean on this again and again.

Oliver still held the chalk. He was allowed to write the answer to the customer on the back of the slip: *Not in stock. Cannot come into stock. For the reason, please multiply the stone by itself.*

## The road so far

![Figure 7. What lies on what. Each arrow says "is used for". Rule 8 is needed only for the orange box.](figs/07-en.svg)

The board does not mention everything that is true. It is a place from which one can go there, and each step can be checked.

::: {.verse}
**Not in Stock**

| "Please send a stone," the order read,
| "Less than one, more than none."
| If stones like that lay in the shed,
| We'd pick the shortest one.
|
| But multiply it by itself:
| It's shorter than before,
| Yet more than none. So on that shelf
| There's nothing. Look no more.
:::

There is no whole number between $2$ and $3$ either. So a rod of five fingers can be laid along a stone of twelve fingers twice, but not three times, and two fingers are left over. Along a stone of fifteen it fits without a rest. Can one see what fits into a stone without laying it down each time?

## The mathematical secret

> The **integers** $\mathbb Z=\{\dots,-2,-1,0,1,2,\dots\}$ with $+$ and $\cdot$ obey Rules 1 to 8 of the table. For all integers $a,b,c$ it follows that:
>
> **Zero and signs.** $a\cdot0=0$, $\ (-1)\cdot a=-a$, $\ -(-a)=a$, $\ (-a)(-b)=ab$.
>
> **Order.** $a<b$ means that $b-a$ is positive. If $a<b$ and $c>0$, then $ac<bc$. If $a<b$ and $c<0$, then $ac>bc$. If $a\ne0$, then $a\cdot a>0$.
>
> **Cancelling.** If $ab=0$, then $a=0$ or $b=0$. If $ab=ac$ and $a\ne0$, then $b=c$.
>
> **No gap.** No integer lies between $0$ and $1$. So $a<b$ is the same as $a+1\le b$.
>
> **Absolute value.** $\lvert a\rvert$ is $a$ if $a\ge0$, and $-a$ if $a<0$. It is the distance from $0$, and $\lvert ab\rvert=\lvert a\rvert\,\lvert b\rvert$.

How to read the signs: $\mathbb Z$ is the set of all integers. The minus in $-a$ says "the opposite of $a$", which is a positive number if $a$ is negative: $-(-3)=3$. $\lvert -3\rvert=3$ is read "the absolute value of minus three is three". A sign changes only the side of $0$, so $\lvert(-2)\cdot3\rvert=6=2\cdot3$. Rules 1, 2 and 3 are called the commutative, the associative and the distributive law. Rule 8 is called the well-ordering principle, and Chapter 7 has shown that it does the same work as induction.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A short list of rules | The board at the gate | Know what a proof may use |
| $a\cdot0=0$ | Two boxes weigh as much as one | Drop everything that is multiplied by $0$ |
| $(-a)(-b)=ab$ | Two debts are crossed out | Calculate with debts and with things that go backwards |
| Inequalities turn round | The mirror at $0$ | Ask for the sign before you multiply |
| Nothing between $0$ and $1$ | The stone that is shortened by itself | Get from "more than $7$" to "at least $8$" |

## Think about it

1. A friend says: "$-a$ is a negative number, because it has a minus." Is this right?
2. The proof about the shortest stone multiplies $0<s<1$ by $s$. What would go wrong with $s<1$ alone, if $s$ could be $0$?
3. In the yard next door, with all fractions, which numbers $x$ have $x\cdot x>x$?

::: {.answers}
**Answers.** 1. Not always. If $a=-3$, then $-a=3$. The minus says "opposite", and the opposite of a negative number is positive. For $a=0$ it is $0$. 2. With $s=0$ the product is $0$ on both sides, and $s\cdot s<s$ is false. The step needs a positive $s$, and we have that because $s$ is larger than $0$. 3. The negative ones and those above $1$. If $x$ is negative, the square is positive and so larger. If $x$ is positive, we may leave out $x$ and get $x>1$. For $0$ and $1$ the two sides are equal.
:::

## History notes

**Fortunes and debts.** In the year 628 the Indian mathematician Brahmagupta finished a book with rules for zero and for numbers below it. He called a positive number a fortune and a negative number a debt. Among his rules are these: a debt minus zero is a debt, a debt taken from zero is a fortune, and the product of two debts is a fortune. He also said what comes out when a debt or a fortune is multiplied by zero, namely zero. He tried to divide by zero as well, and wrote that zero divided by zero is zero. Today this case is left without a value. The other rules in this list follow from the board.

*Source: MacTutor, University of St Andrews, "Brahmagupta".*

**A number that is untouched.** The Latin word *integer* means untouched, and for a long time it was one of several words for a number without a fraction. Leonardo of Pisa, called Fibonacci, wrote *numerus sanus*, a healthy number. The Italian writers Piero della Francesca and Luca Pacioli used *numero sano* in the same sense, and so did Pietro Cataneo in 1567. Counted from Fibonacci, writes Heinz Lüneburg, the healthy name was in use for at least 350 years. In English, "whole number" stands in the title of a book of arithmetic that was printed in St Albans in 1537. A healthy number is one with nothing broken off, as in the mason's yard.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter I, MacTutor.*
