---
title: How Many Zeros at the End
form: 2
quote: "I was paid by the digit, and I regret nothing."
by: "The mason who carved the gate"
---

The gate at stone 100 was carved by a mason who was paid by the digit, and it is thought that he chose the number himself. It is the product of all the stones up to there, $1\cdot2\cdot3\cdots100$, which is written $100!$ and has 158 digits. They go over the arch in five long rows. The rain had left the first four rows alone and had washed the end of the last one away. At the end there had been nothing but zeros, and nobody knew how many.

Tullakarr had a pot of gold paint and wanted the zeros back. Oliver was glad to help. A product ends in a zero, he said, when somebody brings a zero along. So he looked for the zeros in the factors: one in each of 10, 20, 30 and so on up to 90, and two in 100. That made eleven. He painted eleven fat golden zeros, and stood back to admire them.

![Figure 1. The number over the gate. The end of the last row has been washed away.](figs/01-en.svg)

Then Tullakarr found the mason's old bill. He had asked to be paid for twenty-four zeros. Oliver was sure that the man had cheated.

## Where the other zeros come from

Alice took a gate that was small enough for her notebook. $1\cdot2\cdots10$ is $3{,}628{,}800$. Only one of the ten factors ends in a zero, but the product ends in two. The second zero came from 2 and 5, who had nothing to show when they arrived, and made a 10 together.

So a zero at the end is a 2 and a 5 that have met. We must ask how many twos and how many fives there are in $100!$, and this is a question that a number can answer although nobody has worked it out. Each whole number is a product of primes in only one way, whatever the order. So it makes sense to say how often a prime $p$ is in the number $n$. This count is called the **exponent** of $p$ in $n$ and is written $v_p(n)$. For example, $40=2\cdot2\cdot2\cdot5$, so $v_2(40)=3$, $v_5(40)=1$ and $v_7(40)=0$.

When numbers are multiplied, their primes are poured together, and nothing is lost:

$$v_p(m\cdot n)=v_p(m)+v_p(n).$$

This is true because $p$ is prime. Try it with 6, which is not. There is no 6 in $4$ and no 6 in $9$, but there are two of them in $4\cdot9=36$. The 6 was split: its 2 was in the 4 and its 3 was in the 9. A prime cannot be split in this way.

## Two ways to count the same marks

How many twos are in $30!$, the product of the first thirty stones? Alice drew a mark above each stone for each 2 that is in it. Stone 6 got one mark, stone 12 got two, stone 16 got four, and the odd stones got none.

![Figure 2. Above each stone stand as many marks as it has twos. Whoever counts by columns must ask thirty stones. Whoever counts by rows needs four numbers.](figs/02-en.svg)

One can count the marks by columns. Then one has to ask each stone how many twos it has, and with a hundred stones this is a long afternoon. But one can also count by rows. In the lowest row there is a mark above each second stone, and there are $15$ of these. In the next row there is a mark above each fourth stone, that is $7$. Then each eighth stone, $3$, and each sixteenth, $1$. Together:

$$v_2(30!)=15+7+3+1=26.$$

Nobody had to be asked. The second mark of stone 12 is neither forgotten nor counted twice, because it stands in the second row, among the multiples of 4. Both ways count the same marks, and this is the whole reason for the rule. It is true for each prime $p$ and each $n$:

$$v_p(n!)=\Bigl\lfloor\frac np\Bigr\rfloor+\Bigl\lfloor\frac n{p^2}\Bigr\rfloor+\Bigl\lfloor\frac n{p^3}\Bigr\rfloor+\cdots$$

The brackets mean "round down". Up to stone $n$ there are exactly $\lfloor n/p\rfloor$ multiples of $p$, because each $p$-th stone is one. As soon as the power is larger than $n$, all further terms are 0, so the sum has an end. It is called the **formula of Legendre**.

Now we can go back to the gate.

| Prime | The rows | How often in $100!$ |
|---:|---|---:|
| 2 | 50 + 25 + 12 + 6 + 3 + 1 | 97 |
| 3 | 33 + 11 + 3 + 1 | 48 |
| 5 | 20 + 4 | 24 |
| 7 | 14 + 2 | 16 |
| 11 | 9 | 9 |

There are 97 twos and only 24 fives. For each zero one needs both, so the fives decide, and there are exactly 24 zeros. The mason was an honest man. Oliver had forgotten the fives that come in plain clothes, in 5, 15, 35 and so on, and he had taken 25, 50 and 75 for ordinary people, although each of them has two.

![Figure 3. The hundred stones of the gate. A blue stone has one five, an orange stone has two. Oliver had looked only at the last column.](figs/03-en.svg)

::: {.verse}
**Twos and Fives**

| Ninety-seven twos had come
|     And waited by the wall.
| "We need a five apiece," they said,
|     "To make a nought at all."
|
| The fives walked in, and there were few,
|     Just twenty-four that night.
| Each took a two and made a ten
|     And waltzed it out of sight.
|
| The seventy-three that stayed behind
|     Sat down and had a drink.
| "There are too many twos," they said,
|     "More twos than people think."
:::

Oliver painted thirteen more zeros. They had to be a little thinner.

## The same number, seen in its digits

There is a shorter way through the same rows. Take 30 apart into powers of 2: $30=16+8+4+2$. What does each piece give to the rows? The piece 16 gives $8$ to the first row, $4$ to the second, $2$ to the third and $1$ to the fourth, together $15$. That is one less than 16. The piece 8 gives $4+2+1=7$, again one less. The piece 4 gives 3, and the piece 2 gives 1.

![Figure 4. Each piece of 30 gives itself less one. So 30 gives 30 less the number of its pieces.](figs/04-en.svg)

Each piece keeps 1 for itself. There are four pieces, so $30-4=26$ twos.

We can read the pieces from the digits. Our usual numbers are written in base 10, where the places are worth 1, 10, 100 and so on. In **base 2** the places are worth 1, 2, 4, 8, 16 and so on, and the only digits are 0 and 1. So $30=16+8+4+2$ is written $11110$, and the sum of its digits is the number of pieces. In **base 5** the places are worth 1, 5, 25 and so on, and the digits are 0 to 4. So $100=4\cdot25$ is written $400$, and the digit 4 says that there are four pieces of 25.

For another prime it is similar. A piece $p^j$ gives $p^{j-1}+\dots+p+1$, and this is $\frac{p^j-1}{p-1}$: again one is kept back, and then the rest is divided by $p-1$. If $s_p(n)$ is the sum of the digits of $n$ in base $p$, then

$$v_p(n!)=\frac{n-s_p(n)}{p-1}.$$

At the gate $n$ is 100 and $p$ is 5. In base 5 the number is $400$ with the sum of digits 4, and $(100-4)/4=24$. These are the same 24 fives as before, with less work.

## A choice, and what it carries

What is this good for, apart from gold paint? Suppose that Tullakarr has 30 lamps and oil for only 10 of them. Put all 30 in a line, in one of $30!$ orders, and light the first ten. The order among the ten makes no difference, and the order among the other twenty makes none either. So the number of choices is the binomial coefficient

$$\binom{30}{10}=\frac{30!}{10!\cdot20!}=30{,}045{,}015.$$

It is odd. Could one have known this without working it out? The twos above the line are 26. Below the line there are $10-2=8$ in $10!$ and $20-2=18$ in $20!$, since $10=8+2$ and $20=16+4$ have two pieces each. That is 26 as well, and nothing is left over.

Look at what has happened here. If we split $m+n$ lamps into $m$ to light and $n$ to leave dark, we subtract the twos of $m!$ and $n!$ from those of $(m+n)!$. In the digit formula $(m+n)-m-n$ is 0, and only the sums of the digits stay. For each prime $p$:

$$v_p\binom{m+n}{m}=\frac{s_p(m)+s_p(n)-s_p(m+n)}{p-1}.$$

So the question is this: how much smaller does the sum of the digits become when one adds two numbers? If no column overflows, not at all. If a column does overflow, one **carries**: it gives away $p$ and the next column gets 1. The sum of the digits has become smaller by $p-1$. So each carry stands for one factor $p$.

![Figure 5. Two additions in base 2. On the left nothing is carried, and the choice is odd. On the right three columns carry, and the choice has three twos.](figs/05-en.svg)

This is the **theorem of Kummer**: the exponent of $p$ in $\binom{m+n}m$ is the number of carries when one adds $m$ and $n$ in base $p$.

| The parts | Prime | Carries | The choice | Exponent of the prime |
|---|---:|---:|---:|---:|
| 10 and 20 | 2 | 0 | 30,045,015 | 0 |
| 5 and 3 | 2 | 3 | 56 | 3 |
| 16 and 16 | 2 | 1 | 601,080,390 | 1 |
| 9 and 9 | 3 | 0 | 48,620 | 0 |

A large number need not have many twos. The third one has nine digits, and only one 2 in it, because $16+16$ carries only once.

Alice drew all the choices with up to 31 lamps, a row for each number of lamps, and coloured a cell if the choice was odd. She expected a sort of pepper. What came out was a large triangle with smaller copies of itself inside. The marked cell is the choice of 3 lamps from 8, with 3 to light and 5 to leave dark. It has the number 56, so it stays white.

![Figure 6. Row 0 to row 31 of the triangle of binomial coefficients. A cell is blue if the number is odd, so if nothing is carried in base 2. The marked cell in row 8 is the choice with the parts 3 and 5.](figs/06-en.svg)

The reason is in the digits. No carry means that the two parts never have a 1 in the same column. Take the parts 1 and 4 in row 5. They carry nothing, so their cell is blue. Row 21 is $16+5$, and the new 16 can go to one of the two parts: 17 and 4, or 1 and 20. The digits behind it stay as they were, so both cells are blue again. In the same way each cell of the first sixteen rows comes back twice, and this is why two copies of them stand below, one on the left and one on the right.

## The road so far

![Figure 7. From the zeros to the carries.](figs/07-en.svg)

The mason had left a few lines about his giant of a number at the foot of the gate, where only children and cats can read them. Euclid sat in front of the last one for a long time.

::: {.verse}
**How to Ask a Giant**

| Don't work the giant out at all.
|     Go down the road instead.
| Each p-th stone lays a p for him,
|     Or so the mason said.
|
| Each p-squared stone lays down one more,
|     Each p-cubed stone the same,
| And when a power has passed the gate,
|     There's nothing more to claim.
|
| And should you choose some lamps from all,
|     In base p write and add:
| For every time you carry one,
|     There's one p to be had.
|
| So ask him what divides him, child,
|     And let his digits be.
| You'll know how many p's he has
|     Before you've finished tea.
:::

Now we can look into a number that nobody has worked out. The product over the gate has all the houses up to 100 in it, but many of them so often that they are in each other's way. For counting houses one would like a number that has each of them just once. Alice tried a choice with two equal halves, 10 lamps from 20, and looked for its primes. Between stone 10 and stone 20 there are the houses 11, 13, 17 and 19. All four were in it, and each exactly once. Was that good luck?

## The mathematical secret

> **Exponent:** for a prime $p$ and $n\ge1$, $v_p(n)$ is the largest $k$ such that $p^k$ divides $n$. It satisfies $v_p(mn)=v_p(m)+v_p(n)$.
>
> **Formula of Legendre:** $v_p(n!)=\displaystyle\sum_{k\ge1}\Bigl\lfloor\frac n{p^k}\Bigr\rfloor=\frac{n-s_p(n)}{p-1}$, where $s_p(n)$ is the sum of the digits of $n$ in base $p$.
>
> **Theorem of Kummer:** $\displaystyle v_p\binom{m+n}m$ is the number of carries when $m$ and $n$ are added in base $p$.

How to read the signs: the sum over $k\ge1$ looks endless, but as soon as $p^k>n$ the terms are 0. From the second form one sees at once that $v_p(n!)$ is smaller than $\frac n{p-1}$. So a factorial has fewer than $n$ twos, fewer than $n/2$ threes and fewer than $n/4$ fives.

Why does one carry cost $p-1$ each time, also when the carry itself starts the next one? Suppose that a column holds the digits $a$ and $b$ and perhaps a 1 from the right. If the total is at least $p$, we write the total less $p$ and send 1 to the left. The written digits together lose $p$, the 1 on the left is added, and it makes no difference where the total came from. It can never be as large as $2p$, because it is at most $(p-1)+(p-1)+1=2p-1$. So a column never sends more than 1.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $v_p(n)$ | Primes poured together | Ask a product about its factors |
| Zeros at the end | Twos who wait for a five | Know the end of $n!$ |
| Formula of Legendre | The same marks, by columns and by rows | Find $v_p(n!)$ with a few divisions |
| Sum of the digits | Each piece keeps 1 for itself | Find $v_p(n!)$ with one subtraction |
| Theorem of Kummer | One carry, one factor $p$ | See whether a prime divides a choice |

## Think about it

1. How many zeros are at the end of $1000!$? And why does $24!$ have four, but $25!$ six?
2. The choice of $n$ lamps from $2n$ is always even, for $n\ge1$. How do the carries show it?
3. How many odd numbers are in row 5 of Figure 6, and what has this to do with $5=101$ in base 2?

::: {.answers}
**Answers.** 1. There are $200+40+8+1=249$ fives and many more twos, so 249 zeros. The stone 25 brings two fives at once, and twos are waiting for both. 2. We add $n$ to itself in base 2. Somewhere $n$ has a digit 1, and there $1+1$ overflows. So there is at least one carry, and at least one 2. 3. The row is 1, 5, 10, 10, 5, 1, with four odd numbers. Each digit 1 of the 5 must go to one of the two parts, without a carry. Two digits 1 with two possibilities each make $2\cdot2=4$.
:::

## History notes

**A sum and its digits.** Adrien-Marie Legendre gave the exact power of a prime that divides $n!$ in 1808, both as the sum with the brackets and with the digits. Ernst Kummer took the next step in 1852 and saw that the exponent in a binomial coefficient is a number of carries. So something that each child learns to do at the edge of the paper, with a small 1, has a meaning in the theory of numbers. It counts how often a prime is in a choice, just as in Figure 5.

*Source: A. Granville, "Arithmetic Properties of Binomial Coefficients I", introduction.*

**The rows that count in powers of two.** In 1899 James Glaisher noticed that the number of odd entries in any row of Pascal's triangle is a power of 2. Row 5 has 4 of them, and row 31 has 32. Nothing in the numbers themselves looks like this: row 5 is 1, 5, 10, 10, 5, 1. The reason is in the binary digits of the number of the row, where each digit 1 can go to the left or to the right. With Alice's blue cells one can see it before one can prove it.

*Source: A. Granville, "Arithmetic Properties of Binomial Coefficients I", section on elementary number theory.*
