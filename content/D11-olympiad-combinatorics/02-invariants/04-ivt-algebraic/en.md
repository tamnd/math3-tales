---
title: The Sum with a Product in It
form: 2
quote: "I never overcharge. I only let the bills get to know each other."
by: "The till of the tea stall"
---

The till had been built for a bank, and nobody had told it that it now worked for a tea stall. It was made of brass, it had a handle as long as an arm, and it took bills only in pairs. That was why Alice and her friend Oliver were standing in front of it with four bills in their hands and thinking hard. The tea and the toast had cost $1$ crown, half a crown, a third of a crown and a quarter of a crown. The man with the cups, who owned the stall, the kettle and unfortunately also the till, was very sorry. "It adds," he said, "and then it helps itself. But you may choose in which order you feed it."

Which order is the cheapest?

## A till that helps itself

Put two bills $a$ and $b$ into the till and pull the handle. Out comes one bill, with the sum and on top of it the product:

$$
a+b+ab
$$

The bills $1$ and $\frac12$ become $1+\frac12+\frac12=2$. The new bill goes back to the others, and then the till takes two bills again, any two. After three pulls one bill is left, and that one must be paid. Without the till the four bills would cost $\frac{25}{12}$ crowns together, a little over two.

![Figure 1. The till takes two bills, a and b, and gives back one, with the sum and the product.](figs/01-en.svg)

For the first pull there are $6$ pairs to choose from, for the second $3$ and for the third $1$, which makes $18$ orders. Take a pencil and try two of them that are as different as possible. Who finds the cheaper one?

Oliver had thought about it. The product is what makes it dear, and a product is small when both bills are small. So he said that one should feed the small bills first. Alice took the other way, the big ones first, so that the worst would soon be over.

| Order | First extra | Second extra | Third extra | Last bill |
|---|---:|---:|---:|---:|
| Alice: $1$ with $\frac12$, then $\frac13$, then $\frac14$ | $\frac12$ | $\frac23$ | $\frac34$ | $4$ |
| Oliver: $\frac13$ with $\frac14$, then $\frac12$, then $1$ | $\frac1{12}$ | $\frac13$ | $\frac32$ | $4$ |

Oliver began wonderfully, with an extra of only a twelfth. Then the till took back in the third pull what it had forgotten in the first. In both rows the extras together are $\frac{23}{12}$, and $\frac{25}{12}+\frac{23}{12}=4$. A gentleman in the queue told them to feed the bills in upside down. They tried that too, and it was $4$.

![Figure 2. Two orders. The bills on the way are different, and the last one is 4 each time.](figs/02-en.svg)

## The missing corner

If different ways always lead to the same end, then something has been standing still on all of these ways. But what? The sum of the bills did not stand still, for it went from $\frac{25}{12}$ to $4$. Nor did the product, which began with $\frac1{24}$.

Alice drew the joined bill. A product is the area of a rectangle, so $ab$ is a rectangle with the sides $a$ and $b$. The number $a$ is a strip of length $a$ and width $1$, and $b$ is a strip too. She pushed the three pieces together. They nearly made a large rectangle, with the sides $a+1$ and $b+1$. Only one corner was missing, a square with side $1$.

![Figure 3. The pieces a, b and ab, drawn for the bills 2 and 1/3. With the corner 1 they make a rectangle with the sides 3 and 4/3. Its area is 4, and without the corner it is 3.](figs/03-en.svg)

So give the corner to it:

$$
a+b+ab+1=(a+1)(b+1)
$$

This is what the strange till does all day. It lends each of the two bills a crown and multiplies. Then it takes one crown off the result and prints the rest as the new bill. So the new bill has no crown, and for the next pull it must borrow one again. If we look at every bill together with its borrowed crown, the till only multiplies. And in a product the order makes no difference.

Let us test that on Alice's order. In the last column each bill on the counter gets its borrowed crown, and then we multiply them all.

| On the counter | Sum | Product | Product with a borrowed crown for each bill |
|---|---:|---:|---|
| $1,\frac12,\frac13,\frac14$ | $\frac{25}{12}$ | $\frac1{24}$ | $2\cdot\frac32\cdot\frac43\cdot\frac54=5$ |
| $2,\frac13,\frac14$ | $\frac{31}{12}$ | $\frac16$ | $3\cdot\frac43\cdot\frac54=5$ |
| $3,\frac14$ | $\frac{13}4$ | $\frac34$ | $4\cdot\frac54=5$ |
| $4$ | $4$ | $4$ | $5$ |

Only the last column stays the same. A quantity that no allowed move changes is called an **invariant**. This one was hidden, because nobody had written the borrowed crowns on the bills. At the end one bill $x$ is left, and $x+1=5$. So it is $4$, in all $18$ orders, and no cheaper order is waiting anywhere.

::: {.verse}
**The Greedy Till**

| Two bills went in, and one came out,
|     Their sum, and something more.
| I turned the order all about,
|     And every time paid four.
|
| Now lend each bill one crown to wear
|     And multiply, my friend.
| It comes to five, and you may swear
|     It's five until the end.
|
| When only one bill's left to pay,
|     Take back the crown you lent.
| It's four. It would be four all day,
|     Whatever way you went.
:::

## Ten bills, and no pencil

Now look at the product $2\cdot\frac32\cdot\frac43\cdot\frac54$ once more. In each fraction the number above is cancelled by the number below in the next one. Only the last number above is left, the $5$. If the bills went on with $\frac15$, $\frac16$ and so on to $\frac1{10}$, the product would climb to $11$, and the last bill would be $10$.

![Figure 4. We begin with 1, before any bill is there. Each bill with its crown then takes the product one step higher, to 2, 3, 4 and 5.](figs/04-en.svg)

So whoever feeds in $1,\frac12,\frac13,\dots,\frac1n$ pays $n$ crowns. For ten bills there would be more than two and a half billion orders, and we have not tried a single one of them.

## When the order does matter

Would that go with every till? At the next stall stood a fair one. It takes two bills and gives back the number in the middle, half of their sum. Feed it with $1$, $2$ and $3$.

| First pull | New bill | Second pull with | Last bill |
|---|---:|---:|---:|
| $1$ and $2$ | $1\frac12$ | $3$ | $2\frac14$ |
| $1$ and $3$ | $2$ | $2$ | $2$ |
| $2$ and $3$ | $2\frac12$ | $1$ | $1\frac34$ |

![Figure 5. The fair till and the bills 1, 2, 3. Three orders lead to three different ends.](figs/05-en.svg)

Here there are three ends. So there cannot be any hidden quantity that fixes the last bill, and we do not need to look for one. That is a good first test. Take a small case and play it in two orders. If the ends differ, the order matters, and one has to think about the best order. If they agree, that proves nothing yet, but it is a sign that a hidden sum or a hidden product may be there.

And how does one find it? The borrowed crown made $x+1$ out of each bill $x$. For another till it may be something else, so let us have a name for it: each number $x$ puts on a *dress*. In their dresses the numbers do something simple, they are added or multiplied. A hint is the number that changes nothing. In our till a bill of $0$ changes nothing, since $a+0+0=a$. In a multiplication it is $1$ that changes nothing. So the dress must make a $1$ out of a $0$, and $x+1$ is the simplest dress that does it.

| The rule makes of $a$ and $b$ | Dress of $x$ | The dresses are |
|---|---|---|
| $a+b$ | none | added |
| $ab$ | none | multiplied |
| $a+b+ab$ | $x+1$ | multiplied |
| $\frac{ab}{a+b}$ | $\frac1x$ | added |

The last row is at work in every bathroom. One tap fills the tub in $3$ hours and another one in $6$ hours. How long do both need together? One cannot add the hours. But in one hour the first tap fills $\frac13$ of the tub, and the second $\frac16$. Together that is $\frac12$, so they need $2$ hours, and $\frac{3\cdot6}{3+6}=2$. Hours are hard to join, and shares for one hour are simply added. That is why the dress of $x$ is $\frac1x$, and it fits for all $a$ and $b$, since $\frac1a+\frac1b=\frac{a+b}{ab}$. Here the hint from above would not have helped, for this rule has no number that changes nothing. What helped was to ask what the numbers mean.

![Figure 6. Two taps. The shares of one hour can be added: a third and a sixth make a half.](figs/06-en.svg)

## The road so far

They paid four crowns, and the till rang its bell and put out its drawer like a tongue. Oliver asked whether it had ever given anybody one crown less. Only once, said the man, when somebody had fed it with a bill for nothing at all, and it had been offended for a week.

![Figure 7. From the greedy till to the right dress.](figs/07-en.svg)

::: {.verse}
**Two Taps**

| One tap needs three hours for the tub,
|     The other one needs six.
| To add the hours, there's the rub,
|     Would get you in a fix.
|
| But add what every hour brings:
|     It's half the tub, no more.
| So in two hours the bather sings
|     And shuts the bathroom door.
:::

On the way out they passed the stand of Edmund & Sons, where lamps are given away as prizes. On the counter lay a flat box with fifteen numbered tiles and one empty place. Everything in it was in order, except that $14$ and $15$ had changed places. Who puts them right gets a lamp, said the card. Two tiles! How long can that take?

## The mathematical secret

> **If a rule for two numbers becomes an addition or a multiplication as soon as every number puts on the right dress, then the sum or the product of all the dresses is an invariant. If, besides, two different numbers never wear the same dress, one can read the last number from its dress, and the end does not depend on the order.**

For the greedy till the dress is $x+1$, and whoever knows $x+1$ knows $x$. Let the bills be $x_1,x_2,\dots,x_n$, and let $x$ be the last bill. Then

$$
x+1=(x_1+1)(x_2+1)\cdots(x_n+1)
$$

One reads it so: give each bill a crown, multiply them all, and take one crown back at the end. The dots mean that the product goes on in the same way up to the last bill. For $1,\frac12,\dots,\frac1n$ the whole product is

$$
\frac21\cdot\frac32\cdot\frac43\cdots\frac{n+1}n=n+1
$$

Each number above the line is cancelled by the same number below the next line, and only $n+1$ is left.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Hidden product | The rectangle without its corner | To see that $a+b+ab$ is a multiplication |
| Dress of a number | A borrowed crown on each bill | To make a simple rule out of a strange one |
| The number that changes nothing | A bill of $0$ in the till | To guess the dress |
| Two orders as a test | The fair till with three ends | To know early whether the order matters |
| Shares instead of hours | Two taps and one tub | To join things that cannot be added |

## Think about it

1. The greedy till gets the bills $1$, $2$ and $3$. What is the last bill? Say it before you pull the handle.
2. On Mondays the till is in a better mood and gives back $a+b-ab$. Which dress fits now? And what becomes of $\frac12$, $\frac13$ and $\frac14$?
3. On a slip stand the numbers $3$, $4$ and $12$. In a move one wipes out two numbers $a$ and $b$ and writes $\frac35a-\frac45b$ and $\frac45a+\frac35b$ for them. Can one ever get $4$, $6$ and $12$? Square the numbers and add.

::: {.answers}
**Answers.**

1. $2\cdot3\cdot4=24$, and without the borrowed crown it is $23$.
2. The dress is $1-x$, since $1-(a+b-ab)=(1-a)(1-b)$. So $\frac12\cdot\frac23\cdot\frac34=\frac14$, and the last bill is $1-\frac14=\frac34$.
3. No. The two new squares have the same sum as the two old ones. For $3$ and $4$ the new numbers are $-\frac75$ and $\frac{24}5$, and $\frac{49}{25}+\frac{576}{25}=25=9+16$. In general the terms with $ab$ cancel, and $\frac9{25}+\frac{16}{25}=1$. So the sum of the three squares stays $9+16+144=169$. For $4$, $6$, $12$ it would be $16+36+144=196$.
:::

## History notes

**A dress for multiplication.** In 1614 John Napier published a book with the title *Mirifici logarithmorum canonis descriptio*. In the preface he complains that nothing is so troublesome to those who calculate as the multiplications and divisions of great numbers. So he sets other numbers in their place, which do the same work by addition and subtraction alone. He called them logarithms. In 1616 the book appeared in the English translation of Edward Wright. Here too each number puts on a dress, and a multiplication becomes an addition.

*Source: J. J. O'Connor and E. F. Robertson, "John Napier", MacTutor History of Mathematics Archive, University of St Andrews.*
