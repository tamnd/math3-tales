---
title: Two Dice, One Product
form: 2
quote: "I pulled the handle four times, and then I had forgotten why I was angry. I want my anger back."
by: "The baker, in the book of complaints of the archive"
---

Nobody in the town had ever seen the two dice. They sat inside the door of the cupboard, behind an iron plate, and one knew them only by the dial. A pull at the handle shook them, the hand of the dial went to their sum, and at the sum $7$ the door opened. Everybody took them for two usual dice, with the numbers from $1$ to $6$.

On Tuesday Alice wanted to know what lay in the cupboard. She pulled and got a $4$. She pulled again and got a $9$. The archivist wrote both sums into a thick register, as he had done with every pull for years.

How often should each sum come? The archivist had a hanger for one die, since the evening before. Must somebody now work out a new table for the sum, ticket by ticket, or can one make its hanger from the hangers of the two dice?

![Figure 1. The cupboard after the first pull of Alice. The dice are behind the plate, and only their sum can be seen.](figs/01-en.svg)

## Oliver adds two hangers

A usual die has six numbers, and each has the chance $\frac16$. On the hanger the number of the peg is the exponent of $s$, and the ticket stands before it (tale 9.1). So the hanger of one die is

$$D(s)=\tfrac16\left(s+s^2+s^3+s^4+s^5+s^6\right)$$

The dial adds two numbers, so Oliver added two hangers. He tied them together with string, peg by peg. Now $\frac16+\frac16=\frac13$ hung on each peg from $1$ to $6$.

The archivist walked around it once. All tickets together made $2$, so the hanger was twice as sure as sure. And it had no peg $7$, so the cupboard would stay shut for ever. Oliver had added the chances. The dial adds the numbers on the dice, and that is something else.

## Two days of umbrellas

We take a smaller case first. The archivist counts the umbrellas that people leave behind. For the number on one day we know the chances: $0.2$ for none, $0.4$ for one, $0.1$ for two and $0.3$ for three. Each evening he sends the umbrellas home. Let $X$ be the number on Monday and $Y$ the number on Tuesday. How likely is it that the two days together give three?

There are four ways: $0+3$, $1+2$, $2+1$ and $3+0$. We assume that the two days are independent: if we hear of Monday, the chances for Tuesday stay as they are. Then the chance of a pair is the product of the two chances (chapter 2), for example $0.2\cdot0.3=0.06$ for $0+3$. All four together give

$$0.06+0.04+0.04+0.06=0.20$$

There are sixteen pairs of days, and here are all of them:

| Monday, then Tuesday | 0 (0.2) | 1 (0.4) | 2 (0.1) | 3 (0.3) |
|---|---:|---:|---:|---:|
| **0** (0.2) | 0.04 | 0.08 | 0.02 | 0.06 |
| **1** (0.4) | 0.08 | 0.16 | 0.04 | 0.12 |
| **2** (0.1) | 0.02 | 0.04 | 0.01 | 0.03 |
| **3** (0.3) | 0.06 | 0.12 | 0.03 | 0.09 |

The cells with the same sum lie on one slanted line. In chapter 7 we added two winds in this way. For each slanted line one multiplies pair by pair and then adds up. The name of this work is **convolution**. It is correct, and one has to do it seven times here, for the sums $0$ to $6$.

![Figure 2. The sixteen pairs. Each slanted line is one sum, and the orange line has the sum 3.](figs/02-en.svg)

## The pegs sort for us

Now look at two tickets with their pegs. One umbrella on Monday is $0.4\,s$. Two umbrellas on Tuesday are $0.1\,s^2$. Multiply them:

$$0.4\,s\cdot0.1\,s^2=0.04\,s^3$$

In front stands $0.04$, the chance of the pair. In the exponent stands $1+2=3$, the sum of the pair. The chances are multiplied, and the exponents are added.

If we multiply two whole hangers, each ticket of the first one meets each ticket of the second one. That makes sixteen products, one for each cell of the table. Terms with the same power come together, so each pair goes by itself to the peg of its sum:

$$\begin{aligned}G(s)\cdot G(s)&=0.04+0.16\,s+0.20\,s^2+0.20\,s^3\\&\quad+0.25\,s^4+0.06\,s^5+0.09\,s^6\end{aligned}$$

At peg $3$ hangs our $0.20$, and the other six sums came with it.

This is the rule of the tale. **If two counts are independent, the generating function of their sum is the product of their generating functions:**

$$G_{X+Y}(s)=G_X(s)\cdot G_Y(s)$$

![Figure 3. Two hangers in, one hanger out. The tickets are the chances for both days together.](figs/03-en.svg)

The two readings at $s=1$ agree with it. The value is $1\cdot1=1$. For the slope we use the product rule of derivatives: slope times value plus value times slope, $1.5\cdot1+1\cdot1.5=3$. The mean of one day is $1.5$, so the mean of two days is $3$, as it must be.

## What the dial should show

For the dial we need $D(s)\cdot D(s)$, that is, $\frac1{36}$ times the square of $s+s^2+\dots+s^6$. Alice asked for the large calculator of the archive, which shows twelve digits. She put $s=10$. The sum in the bracket was then $1{,}111{,}110$. The digits run from peg $6$ on the left down to peg $0$ on the right. Peg $0$ is empty, so she left out the last $0$ and squared the rest:

$$111{,}111^2=12{,}345{,}654{,}321$$

There stand the numbers of ways, from the sum $12$ on the left down to the sum $2$ on the right: one, two, three, up to six, and down again to one. This works because no count here is larger than $9$, so each one fits into its own digit. For the sum $7$ there are six ways of $36$. This is the chance $\frac16$ that we took from the archivist in tale 9.1.

![Figure 4. The law of the sum of two usual dice as blocks: one block for each of the 36 pairs.](figs/04-en.svg)

Then they opened the register. It had $3{,}600$ pulls, and this makes the comparison short, because each way should come about $100$ times.

| Sum | Ways of 36 | We expect | In the register |
|---:|---:|---:|---:|
| 2 | 1 | 100 | 105 |
| 3 | 2 | 200 | 211 |
| 4 | 3 | 300 | 308 |
| 5 | 4 | 400 | 420 |
| 6 | 5 | 500 | 494 |
| 7 | 6 | 600 | 568 |
| 8 | 5 | 500 | 513 |
| 9 | 4 | 400 | 389 |
| 10 | 3 | 300 | 303 |
| 11 | 2 | 200 | 189 |
| 12 | 1 | 100 | 100 |

The largest gap is at $7$, with $32$ too few. Is that much? The number of sevens is a binomial count (chapter 5), and its standard deviation is the square root of $3{,}600\cdot\frac16\cdot\frac56=500$, about $22$. A gap of $32$ is about one and a half times as large. For one sum such a gap is common, and this is the largest of eleven gaps. So the register agrees with two usual dice. The archivist wrote under it: "Two usual dice. Proved." Alice looked at the last word for some time, but she said nothing.

::: {.verse}
**The Angry Baker**

| The baker came to fetch a note
| And sharpen something that he wrote.
| He pulled an eight, a ten, a nine,
| And by the nine his mood was fine.
| A seven came. The door swung wide.
| There lay the note he wrote, inside.
| He read it twice. He shook his head:
| "Who is this angry man?" he said.
:::

## A third die, and a whole week

What if there were three dice? Then we multiply once more. Take the sum $10$. The third die shows a number from $1$ to $6$, so the first two must give $9$, $8$, $7$, $6$, $5$ or $4$. The table has the ways: $4+5+6+5+4+3=27$. For the sum $9$ the first two must give $8$ down to $3$, and we get $5+6+5+4+3+2=25$. Both are out of $6\cdot6\cdot6=216$. So $10$ comes a little more often than $9$. Players noticed this long before anybody had a hanger, and the note at the end of this tale tells how they asked for help.

![Figure 5. Three usual dice. The sums 9 and 10 look alike, but 10 has two ways more.](figs/05-en.svg)

If $n$ independent counts have the same table, their hangers are equal, and the product is a power, $G(s)^n$. For a week of umbrellas it is $G(s)^7$. At $s=0$ we read the chance of a week without any umbrella: $0.2^7=0.0000128$. A coin with the chance $\frac14$ for heads has the hanger $\frac34+\frac14s$, since it gives no head or one. Ten such coins have $\left(\frac34+\frac14s\right)^{10}$, and this is the whole binomial table of chapter 5 in one line.

It also works for tables without an end. The archive gets letters from the town, on average $2$ a day, and letters from across the sea, on average $3$ a day. Let both numbers be Poisson counts, the law of rare things from chapter 5, and independent. For the mean $2$, the tickets on the pegs $0$, $1$, $2$ and $3$ are $e^{-2}$ times $1$, $2$, $\frac{2^2}{2!}$ and $\frac{2^3}{3!}$, and so on. With the factors of the pegs the hanger is

$$e^{-2}\left(1+2s+\frac{(2s)^2}{2!}+\frac{(2s)^3}{3!}+\cdots\right)$$

The bracket is the series of the exponential function, $e^x=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots$, with $x=2s$. So the hanger is $e^{-2}\cdot e^{2s}=e^{2(s-1)}$. In the same way the mean $3$ gives $e^{3(s-1)}$. Now multiply:

$$e^{2(s-1)}\cdot e^{3(s-1)}=e^{5(s-1)}$$

This is the hanger of a Poisson count with the mean $5$. The same function has the same table (tale 9.1). So all letters together are again a Poisson count.

## The night when nobody sent the umbrellas home

We assumed one thing, that the two days are independent. Once, years ago, the archivist fell asleep over the register on a Monday evening, and no umbrella went home. On Tuesday it was dry and nobody came. He counted what stood there, and wrote down the same number again.

Each day alone had the same table as always. But the sum of the two entries was now twice Monday's number. Two equal whole numbers never add up to $3$.

| Sum of the two entries | 0 | 2 | 3 | 6 |
|---|---:|---:|---:|---:|
| Two independent days | 0.04 | 0.20 | 0.20 | 0.09 |
| The same umbrellas twice | 0.2 | 0.4 | 0 | 0.3 |

The table shows only four of the sums. The whole hanger of this sum is $0.2+0.4\,s^2+0.1\,s^4+0.3\,s^6$, and it is not the product. The mean is $3$ in both cases, because means add up also without independence (chapter 4). The product, however, stands on the step where we multiplied the chances of a pair. Where one may not do that, one may not multiply the hangers.

![Figure 6. Blue: two independent days. Orange: the same umbrellas counted twice. The mean is 3 both times.](figs/06-en.svg)

## The road so far

![Figure 7. From a pair of tickets to the hanger of a sum.](figs/07-en.svg)

Late in the afternoon the hand of the dial stood at $7$. Alice opened the door. Inside lay three angry letters, a jar of plum jam, and a book with covers as thick as bricks. It was the family book of the Quinces. Each generation has one page in it, with the names of all children who carry the name on. The last page was empty, and between the leaves lay a note to the archivist: "How many more pages shall we bind?"

He knew how to make a hanger for the children of one Quince. But will there always be a next page, or will one page stay empty for good?

## The mathematical secret

> Let $X$ and $Y$ be random variables with values in $0,1,2,\dots$, and let them be **independent**.
>
> **Product rule:** $G_{X+Y}(s)=G_X(s)\,G_Y(s)$ for $|s|\le1$, that is, from $-1$ to $1$. The reason in one line is $s^{X+Y}=s^X\cdot s^Y$, and the mean of a product of independent factors is the product of the means.
>
> **Many terms:** if $X_1,\dots,X_n$ are independent and all have the function $G$, then $X_1+\dots+X_n$ has the function $G(s)^n$.
>
> **Two families of laws:** the binomial law with $n$ trials and the chance $p$ has $\big(1-p+ps\big)^n$. The Poisson law with the mean $a$ has $e^{a(s-1)}$, and independent Poisson counts with the means $a$ and $b$ have a Poisson sum with the mean $a+b$.

How to read the signs: $X_1,\dots,X_n$ are $n$ counts with a number each, such as the umbrellas on day $1$ to day $n$. The small letters under $G$ say whose hanger it is. For the independent terms of a longer sum one more step is needed: the sum of the first terms is independent of the next one. This is so if all $n$ counts are independent together (chapter 7).

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Product rule | Two hangers in, one hanger out | Find the law of a sum |
| Exponents add | Each pair walks to the peg of its sum | Know why the rule is true |
| Convolution | Slanted lines in the square of pairs | Calculate one ticket of the sum by hand |
| Power $G^n$ | A week of umbrellas | Add many equal and independent counts |
| Poisson plus Poisson | Letters from the town and from the sea | Recognize a law by its function |
| Independence | The umbrellas that nobody sent home | See when one must not multiply |

## Think about it

1. Three coins are fair and independent. The hanger of one coin is $\frac12+\frac12s$. Multiply it by the hanger of the other two, $\frac14+\frac24s+\frac14s^2$. What do you get?
2. A die with four faces, $1$ to $4$, and a usual die with six faces are thrown together. How many of the $24$ pairs give the sum $5$, and how many give the sum $10$?
3. A single letter comes from the sea with the chance $\frac12$, and otherwise it comes from the town. Oliver counts the letters from the sea ($0$ or $1$) and from the town ($0$ or $1$), and multiplies the two hangers. What does the product say about two letters, and why is it wrong?

::: {.answers}
**Answers.** 1. $\frac18+\frac38s+\frac38s^2+\frac18s^3$. This is the hanger for the heads of three fair coins. 2. The sum $5$ has four pairs, because the die with four faces can show $1$, $2$, $3$ or $4$ and the other die has the matching number each time. The sum $10$ has one pair, $4+6$. 3. The product is $\left(\frac12+\frac12s\right)^2$, so it gives two letters the chance $\frac14$. But there is one letter, and the sum is always $1$. The two counts are not independent: if one is $1$, the other is $0$.
:::

## History notes

**Nine or ten.** Players with three dice had noticed that $10$ comes more often than $9$, although each of the two sums can be made from three numbers in six ways, such as $1+3+6$. Somebody whom he had to obey asked Galileo for the reason, and he wrote a short paper about it. He counted throws and not kinds of sums: $1+3+6$ can fall in six orders, and $3+3+3$ in one only. His table gives $27$ throws for $10$ and $25$ for $9$, out of $216$. These are the numbers from the third die in our tale.

*Source: Galileo Galilei, "Sopra le scoperte dei dadi", Opere, volume 8, Florence 1898, pages 591 to 594, in the English translation at the University of York.*
