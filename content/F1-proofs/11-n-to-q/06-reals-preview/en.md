---
title: The List of Wishes
form: 2
quote: "I sent what was ordered. It is not my fault that nothing more was ordered."
by: "A maker of ropes, in a letter to a customer"
---

The rope makers on the Long River are honest people, and they do nothing that is not in the order. For this reason Oliver spent Saturday morning on two chairs, with his feet up, and played a rope maker. He had to be honest and as lazy as possible. The clerk of the works read her order to him, and he had to find the cheapest thing in the world that would fit it. If it was useful, the order was good.

The clerk of the works needed a line on which no wheel clicks. The rail could not be repaired, and nobody on the plain knew what to build instead. But one can order a pair of shoes and not know how shoes are made. One must only know what they have to do.

In her book stood *One line*, and after it the two words that she had crossed out on Friday. She read them out all the same: "One line, without gaps." Oliver thought for a moment and drew a single dot on a scrap of paper. It was a very short line, he said, with one number on it, and there was no gap. What must one write so that a lazy man sends the right thing?

![Figure 1. The first order, and what Oliver sends. There is no gap in his parcel.](figs/01-en.svg)

## The first two wishes

The clerk of the works took a red pencil. The new thing should be able to do all that the city could do already. It had no name yet. As a rope maker was going to make it, they called it the rope, and she wrote two wishes for it.

**Wish 1.** The numbers on it can be added, subtracted, multiplied and divided, except by $0$, with the usual rules. All fractions are among them, and there the sums come out as before.

**Wish 2.** Of any two different numbers one is smaller. The order stays when one adds the same number on both sides, and also when one multiplies both sides by the same positive number.

The dot was out, because there were no fractions on it. Oliver put his feet up again, and this time he did not even need a scrap of paper. He pointed out of the window. There lay the old rail, already paid for, and it kept both wishes. The fractions can be added and divided, they have their order, and it clicks as before.

So the two wishes are right, but they are not enough. They do not say what is wrong with the rail. The word "gap" would say it, but "gap" had just been fulfilled with a dot. Then one could demand that there is always one more number between two others. The rail does that too, and Oliver did not have to take his feet down.

## The third wish, and two heaps that spoil it

Alice remembered the stop at $1$. There the heap of all fractions below $1$ had many upper bounds, and one of them was the least. At the click the heap had bounds too, but no least one. So she proposed the sentence: *Each heap of numbers has a least upper bound.*

Oliver sat up and read the sentence again. Then he said that the shop was closed, because no rope maker in the world could make this. There were two heaps for which it could never be done. *Try to find them before you read on. One has too much in it, and the other has too little.*

The large one is the heap of all numbers of the rope. Suppose that $b$ were an upper bound of it. Then $b+1$ is on the rope too, by wish 1, and it is larger than $b$. So this heap has no upper bound at all.

The small one is the heap with nothing in it. Which numbers are its upper bounds? A bound is a number that no member exceeds. In the empty heap there is no member that could exceed anything, so *each* number is a bound: $5$ is one, and $-100$, and so on. "All" over nothing is true, as in Chapter 2. And among all the numbers there is no least, because $b-1$ is smaller than $b$.

![Figure 2. The two heaps that no rope can serve. Above, no number is a bound. Below, each number is one, and none of them is the least.](figs/02-en.svg)

So the wish gets two conditions, one against each heap:

**Wish 3.** Each heap of numbers that is not empty and has an upper bound has a *least* upper bound on the rope.

This property is called **completeness**. Alice tried it on the heaps that she knew.

| Heap | Not empty? | Has it an upper bound? | What wish 3 demands |
|---|---|---|---|
| below $1$ | yes | yes, $1$ or $7$ | a least bound, and $1$ is there |
| with a square below $2$ | yes, $1$ is in it | yes, $2$ | a least bound at the click |
| all numbers | yes | no | nothing |
| the empty heap | no | yes, each number | nothing |

Now Oliver looked out at the rail for a long time. The second row of the table rules it out. The heap with a square below $2$ is not empty, it has a bound, and on the rail it has no least one. For the first time he could not send the rail, and he took his feet from the chair.

::: {.verse}
**The Lazy Rope Maker**

| You asked for one thing and no more:
|     A line without a gap.
| I put one dot before your door
|     And went to take a nap.
|
| You asked for numbers one can add,
|     Can multiply and share.
| I sent the rail you always had.
|     It clicks. That's your affair.
|
| You want least bounds for every heap,
|     The empty and the tall?
| That is a promise none can keep,
|     And I won't sell at all.
|
| But say: a heap with something in,
|     And bounds above it, too.
| Then I must sit down and begin
|     To twist a rope for you.
:::

## What stands at the click

Does the wish give what they need? It says only that there is a least bound at the click. Call it $b$. It is at least $1$, because $1$ is in the heap. Alice wanted to know whether $b\cdot b$ is really $2$, or only something near it. They took the heap of all numbers on the rope with a square below $2$. The wish says nothing about squares, but yesterday's rolling does. It uses nothing but adding, multiplying and dividing, so by wish 1 it works on the rope too.

- If the square of $b$ were *more* than $2$, one could roll from $b$ to a smaller number that still has a square above $2$. That number would be a bound as well, and $b$ would not be the *least* one.
- If the square of $b$ were *less* than $2$, the partner $\frac2b$ would have a square above $2$. One could roll from there to a smaller number $c$, whose square is still above $2$. So $c$ is not in the heap, but its partner $\frac2c$ is. It is larger than $b$, because $c$ is smaller than $\frac2b$. Then $b$ would not be a *bound*. (Yesterday it was the way from $\frac43$ to $\frac32$, to $\frac{17}{12}$ and to $\frac{24}{17}$.)

By wish 2 there is only one case left: $b\cdot b=2$.

![Figure 3. The least bound b at the click. If its square were more than 2, one roll would give a smaller bound. If its square were less than 2, the way partner, roll, partner would give a larger number of the heap.](figs/03-en.svg)

So on the rope the diagonal of the square has a number. It is written $\sqrt2$, and one reads it "the root of two". Nobody has built it here. If somebody makes a line with the three wishes, then this number is on it.

## How a heap becomes a number

In the end the clerk of the works asked what she always asks: what will it be made of? Professor Abel answered that he knew of three workshops, and that all of them start with fractions.

| Workshop | What stands for a number | At the click |
|---|---|---|
| the cut | the heap itself | all fractions below $0$, and all with a square below $2$ |
| the closing in | a row of fractions that come closer and closer together | $2,\ \frac32,\ \frac{17}{12},\ \frac{577}{408}$ and so on |
| the decimals | an endless row of digits | $1.41421356\ldots$ |

On Wednesday a debt became a number, because they took a whole class of pages for it. On Thursday a class of tickets became the half of $1$. The first workshop does the same with the gap. If there is no number at the edge of a heap, then one takes the heap as the number.

In the third workshop one has to be careful, as with the tickets. One number can have two labels. The labels $0.999\ldots$ and $1$ belong to the same number, as $\frac36$ and $\frac12$ are one fare. The mathematical secret gives the reason.

![Figure 4. Three workshops for the same rope: a heap that goes on to the left without end, a row that closes in, and a row of digits.](figs/04-en.svg)

How this is done in detail is told in Chapter 1 of the volume N1. There it is also said that all ropes that fulfil the three wishes are the same, up to the names of the numbers. We take both on trust here. So whatever the rope makers send, if it fits the order, it is the right thing.

## What each step has cost

Before she signed, the clerk of the works made up the bill for the whole week. The first kind had to be taken on trust. Each later kind can do something that the last one could not, and each time something was lost.

| Numbers | What one gains | What one pays |
|---|---|---|
| Whole numbers from $0$ | plus and times | a street without an end, on trust |
| With debts | one can always subtract | there is no first number any more |
| Fractions | one can divide, except by $0$ | no number has a next one |
| The numbers of the rope | wish 3 | they fit on no list (Chapter 10) |

![Figure 5. Each kind of number lies in the next one. The rope is still an order, so its frame is dashed.](figs/05-en.svg)

So the later numbers are not better for each purpose. If you want to know how many eggs are left, it is good that there is a next number and a first one, and a list is quite handy too.

## The road so far

![Figure 6. What lies on what. The number at the click lies on all three wishes and on the rolling.](figs/06-en.svg)

The postman took the order along in the evening. Oliver was allowed to lick the stamp, since he had done nothing else all day, and the clerk of the works thanked him for it. Nobody had worked harder on her order than he.

Then she went out and looked at the city: the street, the book of debts, the fares, the rail. Everything had been checked by the same few people, who all wanted it to be right. Would somebody who believes nothing say yes to it, too?

## The mathematical secret

> The **real numbers** are a set $\mathbb R$ that contains $\mathbb Q$, with an addition, a multiplication and an order that agree on $\mathbb Q$ with those of $\mathbb Q$, such that
>
> 1. $\mathbb R$ is a **field**: the usual rules for sums and products hold, and one can divide by each number except $0$,
> 2. $\mathbb R$ is an **ordered field**: the order is total, from $x<y$ follows $x+z<y+z$, and from $x<y$ and $z>0$ follows $xz<yz$,
> 3. $\mathbb R$ is **complete**: each nonempty subset of $\mathbb R$ with an upper bound has a least upper bound in $\mathbb R$.
>
> $\mathbb Q$ has the properties 1 and 2, and it does not have property 3.
>
> **On trust.** There is such an $\mathbb R$, and any two of them are the same up to a bijection that keeps sums, products and order.

How to read the signs: $\mathbb R$ is read "the real numbers", and "real" is only their name. It does not mean that the other numbers are less real. A total order is an order in which any two elements can be compared, as in Chapter 6.

A heap that serves as a number is called a **Dedekind cut**: a nonempty set of fractions, not all of them, that holds with each fraction all the smaller ones too, and that has no greatest element. The last condition is there so that $1$ is one cut and not two. A row of fractions that close in on each other is called a **Cauchy sequence**. There one takes classes again, because many rows close in on the same place.

**Why $0.999\ldots$ is $1$.** Take the heap $0$, $0.9$, $0.99$, $0.999$ and so on. It is not empty, and $1$ is a bound, so by property 3 it has a least bound $s$. This number is what $0.999\ldots$ means. Now multiply each member by $10$ and subtract $9$. Then $0.9$ becomes $0$, $0.99$ becomes $0.9$, and $0.999$ becomes $0.99$. The new heap is the old one, with $-9$ added at the lower end, so it has the same bounds. But its least bound has moved in the same way, to $10s-9$. So $10s-9=s$, and then $9s=9$, and $s=1$.

The bill goes on in a later volume of the handbook. The complex numbers have a number whose square is $-1$, and they pay with the order. For in an ordered field no square is below $0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Say what it must do | The lazy rope maker | Order a thing that one cannot build yet |
| Wishes 1 and 2 | The rail is sent once more | See that the usual rules do not close a gap |
| Completeness | Something in it, and a bound above it | Close each gap with one sentence |
| Two conditions | The heap of all, the empty heap | Not demand what nobody can deliver |
| Three workshops | The heap itself is the number | Make a number out of a gap |

## Think about it

1. Somebody orders: "Each heap that is not empty has a least upper bound." Which of the two heaps does the lazy rope maker send back with a complaint?
2. Which number is the least upper bound of the heap $0$, $0.3$, $0.33$, $0.333$ and so on? Use the way of $0.999\ldots$ in the mathematical secret: multiply by $10$ and subtract a number that fits.
3. Take the whole numbers from $0$ on. Has each nonempty heap of them that has an upper bound a least one? Is wish 3 then enough without wish 1?

::: {.answers}
**Answers.** 1. The heap of all numbers. It is not empty, and it has no upper bound. The empty heap makes no trouble in this order. 2. Take ten times the member and subtract $3$. Then $0.33$ becomes $0.3$, and $0.3$ becomes $0$. So $10s-3=s$, and $s=\frac39=\frac13$. 3. Yes. A nonempty heap of whole numbers with an upper bound has only finitely many members, and its largest member is the least bound. So the street of houses fulfils wish 3, but there one cannot even subtract. Wish 3 is not enough without wish 1, and the rail shows that wish 1 is not enough without wish 3. Wish 2 is needed too, because without an order the word "bound" in wish 3 would mean nothing.
:::

## History notes

**What one requires of numbers.** In 1872 Heine, Cantor and Dedekind each published a way to make the real numbers out of the rational ones. Johannes Thomae had been a colleague of Heine and Cantor in those years. In 1880 he gave a similar definition in a book, and the second edition of 1898 says what kind of question he wanted to answer. The formal conception of numbers, he wrote, "does not ask, what are and what shall the numbers be, but it asks, what does one require of numbers in arithmetic." Gottlob Frege attacked this view. He wanted to know how one can be sure that such a system contains no contradiction, and in 1903 he wrote that this task had never been approached seriously.

*Source: J. J. O'Connor and E. F. Robertson, "The real numbers: Stevin to Hilbert", MacTutor History of Mathematics, University of St Andrews.*
