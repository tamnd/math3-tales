---
title: The Triangle on the Landing
form: 2
quote: "A carpet that is too small is a rug. A rug that is too small is a mistake of the customer."
by: "Sign in the carpet shop in the valley"
---

There was one sardine, and there were five stones to put it on.

Oliver owed Euclid something. Since the matter with the dark lamp the cat had walked past him as one walks past a chair. Every evening Euclid came down over the stone triangle on the large landing: from the single stone at the top to one of the two below, then to one of three, always to the left or to the right, until he sat on one of the five stones of row $4$. We count the rows from $0$. There, thought Oliver, a sardine should be waiting.

![Figure 1. The stones on the landing, rows 0 to 4. From each stone Euclid goes down to the left or to the right.](figs/01-en.svg)

But on which stone? "Five stones, so it is all the same," said Oliver, and laid the sardine on the one at the left end, because he was sitting there. *Which one would you have taken?*

The keeper had watched the cat for sixteen evenings and had written down each way. No two of them were the same. After sixteen there are no new ones, for at each of the four turns there are two possibilities, and $2\cdot2\cdot2\cdot2=16$.

| Stone | Turns to the right | The ways, L for left and R for right | How many |
|---|---:|---|---:|
| $0$ | $0$ | LLLL | $1$ |
| $1$ | $1$ | RLLL, LRLL, LLRL, LLLR | $4$ |
| $2$ | $2$ | RRLL, RLRL, RLLR, LRRL, LRLR, LLRR | $6$ |
| $3$ | $3$ | LRRR, RLRR, RRLR, RRRL | $4$ |
| $4$ | $4$ | RRRR | $1$ |

A stone is fixed by the number of turns to the right. In which order they come makes no difference to the place, but it makes a different way. So a single way leads to the left end, and six lead to the middle. These numbers of ways are called **binomial coefficients**, and where the name comes from we shall see at the brackets below. The one for stone $k$ in row $n$ is written $\binom nk$ and read "n choose k", and $\binom42=6$. The stones in a row, too, are counted from $0$. Oliver moved his sardine to the middle.

## The last turn

Row $10$ has $2^{10}=1024$ ways. Nobody wants to list them, not even the keeper.

"Where was he just before?" asked Professor Abel, and he said no more.

Take the middle stone of row $4$. Euclid comes to it from the stone above on the left or from the one above on the right. Three ways lead to each of these two, and from each of the two just one turn goes to the middle. That makes $3+3=6$. At the edge a stone has only one stone above it, and there the number stays $1$.

![Figure 2. To the middle stone of row 4 there lead the three ways of its left neighbour above and the three ways of its right one.](figs/02-en.svg)

It is the last stride of 7.5 once more. The rule makes each row from the row before, and the first row is a single $1$. *Before you look at the next picture, find the row that comes after $1,4,6,4,1$.*

![Figure 3. The number of ways to each stone, rows 0 to 6. Each number inside is the sum of the two above it, as the orange 6 is the sum of the two blue threes.](figs/03-en.svg)

If one looks at it for some time, one sees more, and each thing has its reason in the ways.

The triangle is the same from both sides, because each way has a mirror way, with left and right exchanged. The sum of a row doubles from row to row, $1,2,4,8,16$, because each way can go on in two ways. And in each row after the first one there are as many ways with an even number of right turns as with an odd number: in row $4$ we have $1+6+1=4+4$. The reason is the last turn. Turn it the other way, and an even way becomes an odd one, and each odd one an even one.

::: {.verse}
**Sixteen Evenings**

| He turned to left, he turned to right,
|     And never twice the same.
| The keeper wrote down every night
|     The stone to which he came:
|
| Six times the middle; four and four
|     The stones to left and right;
| And once each end. There are no more:
|     He starts again tonight.
:::

## The carpets

The same numbers turned up a second time, and it began with a bad order. In the daytime Euclid lives in the keeper's kitchen. Its floor is a square of eight tiles by eight, and it is cold for paws. So Oliver ordered a carpet, or rather two of them, because the shop had no large ones: a square of five by five and a square of three by three. Together that is eight by eight, he said, and he wrote it on the order.

$$(5+3)^2=5^2+3^2$$

The carpets came, and they were laid in two corners. Euclid walked over both of them without a look and lay down on the bare floor. There was plenty of it. *How many tiles are bare? And in which place does the line of Oliver's order go wrong?*

![Figure 4. The kitchen floor with both carpets.](figs/04-en.svg)

The left side is $64$ and the right side is $25+9=34$. Thirty tiles are bare, two pieces of five by three. If one multiplies out the square of a sum, there are four terms:

$$(a+b)(a+b)=aa+ab+ba+bb=a^2+2ab+b^2.$$

Oliver's line is right only if $a$ or $b$ is $0$, that is, if one of the two carpets does not exist.

From the first bracket one takes $a$ or $b$, from the second one also $a$ or $b$, and one does it in all possible ways. This is just what Euclid does. At the first stone he takes left or right, at the second one also. If we write $a$ for left and $b$ for right, his sixteen ways are the sixteen products that come out of four brackets.

$$(a+b)^4=(a+b)(a+b)(a+b)(a+b)$$

The way RRLL becomes $bbaa$, the way LRLR becomes $abab$. Both are $a^2b^2$, for in a product the order does not matter. There are six ways with two turns to the right, so $a^2b^2$ comes six times:

$$(a+b)^4=a^4+4a^3b+6a^2b^2+4ab^3+b^4.$$

Let us test it with $a=2$ and $b=1$: $16+32+24+8+1=81$, and $3^4=81$. The test shows only that we have made no slip in this case. The reason lies in the ways, and it holds for any number of brackets. This is the **binomial theorem**: the numbers in row $n$ of the triangle stand in front of the terms of $(a+b)^n$. A *binomial* is a sum of two terms, such as $a+b$, and a *coefficient* is a number that stands in front of a term. So the numbers of the cat have their name from the brackets.

::: {.verse}
**The Order**

| Two carpets, five by five and three by three,
| Were laid upon the kitchen floor with care.
| The cat walked over them, for he could see
| A better place, where all the floor was bare.
|
| For five and three make eight along a side,
| But when you multiply, each term meets each,
| And so two strips, five long and three tiles wide,
| Lie bare, where neither carpet's edge can reach.
:::

## From row to row

The theorem can also be proved by induction, as the claims in 7.2. For row $0$ both sides are $1$. Now assume that the row $1,4,6,4,1$ is right for four brackets, and multiply by a fifth. How does $a^3b^2$ come about? From $a^3b$, times $b$, and from $a^2b^2$, times $a$. The first one is there four times and the second one six times. So $a^3b^2$ comes $4+6=10$ times, and this is the number below $4$ and $6$ in the triangle.

![Figure 5. A new bracket sends each number to two places in the next row: times a to the left, times b to the right.](figs/05-en.svg)

In this step nothing hangs on the number four. In each row each number goes to two places, and at each place inside two numbers meet, the two of the rule. So the step holds from each $n$ to $n+1$, and with the first row it gives the theorem for all whole numbers $n$. Even $n=0$ is good: no bracket at all gives $1$.

## Without the rows above

For $\binom{10}{3}$ one needs ten rows, if one has only the rule. Alice looked for a shorter way. *In how many ways can one choose three of the ten turns, to go right there and nowhere else?*

First she took a smaller case, two turns out of five. For one of them there are $5$ possibilities, and then $4$ for the other. That makes $5\cdot4=20$. But "first the second turn, then the fourth" gives the same way as "first the fourth, then the second". Each pair has been counted twice, and half of $20$ is $10$. This is the $10$ in row $5$.

With three out of ten one counts $10\cdot9\cdot8=720$. How often has each choice been counted now? Take the turns $2$, $4$ and $9$. They can be named in six orders: $2,4,9$ and $2,9,4$ and $4,2,9$ and $4,9,2$ and $9,2,4$ and $9,4,2$. There are three possibilities for the first, then two for the second, and one is left, $3\cdot2\cdot1=6$. So there are $\frac{720}6=120$ ways. For $k$ turns there are $k!$ orders, and one divides by $k!$.

| How to get a number of ways | What one does | Good for |
|---|---|---|
| list the ways | write L and R in all orders | small rows, and to see what it is about |
| the rule | add the two above | a whole row, and proofs by induction |
| choose the turns | multiply, then divide by the orders | a single number far down |

That all three give the same is no accident, for they count the same thing. It is also the reason for the name. To choose $k$ turns out of $n$ is the same as to choose $k$ things out of any $n$ things: two of five apples, or three of ten friends for a boat with three seats.

## The road so far

![Figure 6. What rests on what. The turns of the cat and the letters from the brackets give the same rows of letters, and the numbers of the triangle count them.](figs/06-en.svg)

For the next sixteen evenings a sardine lay on the middle stone, and Euclid took each of his ways once more. Six times he came down right on top of it. The other ten sardines he ate as well, about four seconds later, since a cat can walk sideways. But since then he has sat on Oliver's knees.

Only the keeper has a worry left. The people in the valley do not want to believe Alice, nor the Professor, that each lamp will burn. They want a paper with a stamp on it, from the window at the foot of the stairs. Behind it sits a clerk who knows two words, *yes* and *no*. He has never seen a lamp. What must one push through the window so that he says yes for all the steps at once?

## The mathematical secret

> **Binomial coefficients.** For whole numbers $n$ and $k$,
> $$\binom n0=1,\qquad \binom0{k+1}=0,\qquad \binom{n+1}{k+1}=\binom nk+\binom n{k+1}.$$
>
> **Choosing.** $\binom nk$ is the number of ways to choose $k$ things out of $n$. If $0\le k\le n$, then
> $$\binom nk=\frac{n!}{k!\,(n-k)!}\qquad\text{and}\qquad \binom nk=\binom n{n-k}.$$
>
> **Binomial theorem.** For all real numbers $a$, $b$ and each whole number $n$,
> $$(a+b)^n=\sum_{k=0}^{n}\binom nk a^{n-k}b^k.$$
>
> **Sums of a row.** $\sum_{k=0}^{n}\binom nk=2^n$, and for $n\ge1$ also $\sum_{k=0}^{n}(-1)^k\binom nk=0$.

The box says with signs what the cat has done. The sign $\binom nk$ is not a fraction. It says row $n$, stone $k$. The first line begins with the left end, to which one way leads. Then it says that row $0$ has no stones but one, and last comes the rule with the two stones above. If $k$ is larger than $n$, the number is $0$, for one cannot choose six things out of five.

In the formula with the factorials, $n!$ divided by $(n-k)!$ leaves just the first $k$ factors, as $\frac{5!}{3!}=5\cdot4$, and $k!$ is the number of orders. The first sum of a row is the theorem with $a=b=1$. The second one is the theorem with $a=1$ and $b=-1$. There $(-1)^k$ is $1$ for an even $k$ and $-1$ for an odd one, so the line says that the even ways are as many as the odd ones. It needs $n\ge1$, because only then is $0^n=0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Ask for the last turn | Two stones above each stone | The rule that makes each row |
| A way is a choice | Which turns go to the right? | $\binom nk$, "n choose k" |
| Each term meets each | The bare floor between the carpets | $(a+b)^2=a^2+2ab+b^2$ |
| One letter from each bracket | RRLL becomes $bbaa$ | The binomial theorem |
| Each number goes to two places | A new bracket | The step of the induction |
| Divide by the orders | Second and fourth, fourth and second | One number without the rows above |

## Think about it

1. Write down row $7$ and row $8$. Test both with the sum of the row.
2. Calculate $(x+2)^3$ with the triangle. Test your result with $x=1$.
3. Six friends, three seats: how many choices are there? And how many if the number of seats may be anything from $0$ to $6$?

::: {.answers}
**Answers.** 1. Row $6$ is $1,6,15,20,15,6,1$. So row $7$ is $1,7,21,35,35,21,7,1$ with the sum $128=2^7$, and row $8$ is $1,8,28,56,70,56,28,8,1$ with the sum $256=2^8$. 2. Row $3$ gives $x^3+3x^2\cdot2+3x\cdot2^2+2^3=x^3+6x^2+12x+8$. For $x=1$ it is $1+6+12+8=27=3^3$. 3. $\binom63=\frac{6\cdot5\cdot4}6=20$. With any number of seats each friend goes along or not, so there are $2^6=64$ choices, the sum of row $6$.
:::

## History notes

**Six rows in the year 1261.** The Chinese mathematician Yang Hui wrote a book in 1261 with explanations of an older classic of calculation. In it stands the triangle, down to the sixth row. Yang Hui says plainly where he had it from: from a treatise of Jia Xian, who had lived before him. Today it is mostly called after the Frenchman Blaise Pascal, who came some four hundred years later. With the last turn of the cat each person who can add finds them again.

*Source: J. J. O'Connor and E. F. Robertson, "Yang Hui", MacTutor History of Mathematics Archive.*

**Infinitely many cases, a short proof.** In his treatise on the arithmetical triangle Pascal has a statement about neighbours in a row. It has, he says, an infinity of cases, and still he will give a very short proof, by supposing two lemmas. The first one: the statement is true in the second row. The second one: if it is true in any row, then it is necessarily true in the next. From this one sees, he goes on, that it is necessarily true in all rows. These are the first lamp and the arm, written down for a triangle.

*Source: Blaise Pascal, "Traité du triangle arithmétique", Conséquence douzième, French Wikisource.*
