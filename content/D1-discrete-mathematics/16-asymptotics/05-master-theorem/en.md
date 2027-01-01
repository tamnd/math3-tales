---
title: Half the Work, Twice
form: 2
quote: "Nobody here does the whole work. That is why there are so many of us."
by: "A clerk of the Bureau of Halves, third storey, second door on the left"
---

The Bureau of Halves opened at nine and was full at five past. Oliver had borrowed the empty warehouse with the seven storeys and hired everybody who was waiting for the ferry. He himself was the director and sat at the top. The rule of the house hung on each door.

*Do your own part of the work. Then give one half of your bundle to one clerk below you and the other half to another. If your bundle is a single sheet, do your part and rest.*

The first order was a bundle of 64 sheets that had to be stamped. Oliver put one stamp on the bundle, because that was his own part, and sent 32 sheets each to two clerks on the storey below. They did the same. On the lowest storey sat 64 clerks with one sheet each.

![Figure 1. The seven storeys of the Bureau. Each clerk has two clerks below.](figs/01-en.svg)

The house had $1+2+4+8+16+32+64=127$ clerks and used 127 stamps. Before the Bureau was founded, one person stamped 64 sheets with 64 stamps. So the house used almost twice as many, and the ferry had left without passengers.

::: {.verse}
**The Song of the Bureau**

| I halved my work, I halved it twice,
| I halved it till each part was small.
| And then I added up the price:
| The halves had saved no work at all.
|
| "A half is less!" It is, but then
| There always is another one,
| And two halves make a whole again,
| And so the whole must still be done.
:::

And yet yesterday halving had saved the pilot most of 17 hours: merging the slips took at most 42 minutes. When does it help, and when not?

## Where the weight lies

The pilot came to complain about her passengers and stayed. She has loaded many boats in her life, and with a cargo she asks one thing first: does the weight lie at the top, at the bottom, or everywhere alike? She asked the same about the house. Three orders came that day, and each had another rule for a clerk's own part.

- **One stamp.** Each clerk stamps the bundle once, however thick it is.
- **Each sheet.** Each clerk stamps each sheet of the bundle once. (That is merging, where each round goes through all the slips.)
- **Each with each.** Each clerk draws a table with a row and a column for each sheet of the bundle, and stamps each square. For $n$ sheets that is $n^2$ stamps.

Alice counted the stamps of each storey.

| Storey, from the top | Clerks and sheets | One stamp | Each sheet | Each with each |
|---|---|---:|---:|---:|
| 1 | 1 with 64 | 1 | 64 | 4096 |
| 2 | 2 with 32 | 2 | 64 | 2048 |
| 3 | 4 with 16 | 4 | 64 | 1024 |
| 4 | 8 with 8 | 8 | 64 | 512 |
| 5 | 16 with 4 | 16 | 64 | 256 |
| 6 | 32 with 2 | 32 | 64 | 128 |
| 7 | 64 with 1 | 64 | 64 | 64 |
| together | 127 clerks | 127 | 448 | 8128 |

![Figure 2. The same house three times. The bars show the stamps of each storey, in each house on its own scale.](figs/02-en.svg)

In the first house the weight lies at the bottom. The small jobs are tiny, but there are 64 of them, and all the storeys above together have only 63 stamps.

In the second house each storey has the same weight, since the clerks of a storey have all 64 sheets between them. So one counts the storeys and multiplies.

In the third house the weight lies at the top. Half as many sheets have only a quarter of the squares, and two quarters are one half. So each storey has half the weight of the one above it. However many storeys the house gets, all of them together stay below twice the top one, because each new storey takes only half of what is still missing.

![Figure 3. A half, a quarter, an eighth and so on never fill more than one more box.](figs/03-en.svg)

If the bundle is twice as thick, the house gets one more storey. With 128 sheets the three orders cost 255, 1024 and 32 640 stamps. So the first doubles, the third becomes four times as large, and the second is a little more than doubled. That is how $n$, $n^2$ and $n\log n$ behave.

## One number decides

Not each house has two clerks below each door, and not each part is a half. So let $a$ be the number of clerks below each door. In the Bureau $a=2$. Each of them gets a bundle that is $\frac1b$ as thick. For halves $b=2$. And let the own part of a clerk with $n$ sheets be $n^d$ stamps. In the first order $d=0$, because $n^0=1$, in the second $d=1$, and in the third $d=2$.

What does the second storey weigh, compared with the first? There are $a$ clerks, and each has $\left(\frac nb\right)^d$ stamps to do. Together that is

$$a\cdot\left(\frac nb\right)^d=\frac a{b^d}\cdot n^d$$

So on the way down the weight is multiplied by $r=\frac a{b^d}$. On the next storey the same thing happens again, because the same rule hangs on each door. In the three orders $r$ was 2, 1 and $\frac12$. This one number says where the weight lies.

Take a house with $r=\frac34$. Three clerks sit below each door, each gets half of the bundle, and the order is "each with each". For 8 sheets the storeys weigh 64, 48, 36 and 27. How far can this go if the house is higher? Never to $4\cdot64=256$. After the top storey 192 are missing, and 48 is a quarter of it. Then 144 are missing, and 36 is a quarter of that. So each storey takes a quarter of what is still missing. In the same way any $r$ below 1 gives a fixed factor, namely $\frac1{1-r}$: for $\frac12$ it is 2, and for $\frac34$ it is 4.

- **$r$ below 1.** The weight lies at the top. All storeys together are the top one times a fixed factor, so the work is $\Theta(n^d)$.
- **$r$ equal to 1.** All storeys weigh the same. The work is $n^d$ times the number of storeys, that is $\Theta(n^d\log n)$.
- **$r$ above 1.** The weight lies at the bottom. Seen from below, each storey is $\frac1r$ times the one under it, and that is a factor below 1. So all together are the lowest times a fixed factor. The work is as large as the number of jobs at the bottom, up to a factor.

How many jobs are there at the bottom? On each storey there are $a$ times as many as above. If one has to divide $n$ by $b$ exactly $k$ times until 1 is left, then there are $a^k$. This rule with its three cases is called the **master theorem**.

## The dismissal

The last order was a small one. 47 boats had to pay a toll of 63 pence each. Oliver was pleased, for a number can be cut in the middle too: 47 is 40 and 7, and 63 is 60 and 3. That makes four small products for four clerks. Then come the zeros: $40\cdot60$ has two of them, $40\cdot3$ and $7\cdot60$ have one, and $7\cdot3$ has none.

$$\begin{gathered}4\cdot6=24,\quad4\cdot3=12,\quad7\cdot6=42,\quad7\cdot3=21\\2400+120+420+21=2961\end{gathered}$$

![Figure 4. The toll as a rectangle with the sides 47 and 63. The two orange fields belong together.](figs/04-en.svg)

With longer numbers it goes on like this. Two numbers with $n$ digits become four products of numbers with half as many digits, and each clerk has about $n$ steps of own work, for writing and adding. So $a=4$, $b=2$, $d=1$ and $r=2$. The weight lies at the bottom, and there sit $4^k$ clerks for $n=2^k$ digits. That is $2^k\cdot2^k=n^2$. At school one multiplies each digit with each digit and also gets $n^2$. Again the house was no better than the way from school.

"Then one of the four must go," said the director.

Oliver only meant the wages. But Professor Abel, who had been waiting for the ferry since nine o'clock, looked up from his newspaper and asked what the 12 and the 42 were needed for one by one.

For nothing. Both have one zero after them, and in the end only their sum counts, $12+42=54$. Can one find the sum of two products with fewer than two multiplications? Alice added first and multiplied afterwards: $4+7=11$ and $6+3=9$ and $11\cdot9=99$. In this one product all four small ones are hidden, since each part of 47 meets each part of 63 in it.

$$(4+7)(6+3)=4\cdot6+4\cdot3+7\cdot6+7\cdot3$$

The 24 and the 21 are known already, because one needs them anyway. What is left is $99-24-21=54$. So three products are enough: 24, 21 and 99. And $2400+540+21=2961$, as before.

![Figure 5. The house with four clerks below each door, and the house with three, for numbers with 8 digits.](figs/05-en.svg)

There are now more additions than before, but these are own work, and the own work only changes the factor in front of $n$. The number of clerks below each door is 3 instead of 4, and this counts on each storey anew. With $n=2^k$ digits one cuts $k$ times, and instead of $4^k$ jobs at the bottom there are $3^k$. The table counts only these, the products of single digits.

| Digits | Cuts | With four products | With three products |
|---:|---:|---:|---:|
| 2 | 1 | 4 | 3 |
| 8 | 3 | 64 | 27 |
| 64 | 6 | 4096 | 729 |
| 1024 | 10 | 1 048 576 | 59 049 |

Now $r=\frac32$, so the weight still lies at the bottom, and the work grows like $3^k$ for $n=2^k$. As a power of $n$ this is $n^{\log_23}$, and $\log_23\approx1.585$. Here is why. The number $\log_23$ is the one with $2^{\log_23}=3$. So $3^k=(2^{\log_23})^k=(2^k)^{\log_23}=n^{\log_23}$. With one clerk fewer below each door the power has gone from 2 down to 1.585. One thing we take on trust: a sum such as $4+7$ can have one digit more than its parts, and this does not change the result. For short numbers it is not worth the trouble, and one uses the way from school.

Does halving always save work, then? No. A sheet that needs a stamp needs it in each house, so a bundle of stamps has nothing to gain. Slips to be sorted have: merging costs only $n$ on each storey, and that is far less than to compare each with each. And $r$ says where one can save. If $r$ is below 1, make the own part cheaper, for the top storey decides. If $r$ is above 1, pass on fewer parts, for the bottom decides. If $r$ is 1, all storeys cost the same, and one pays for their number.

## The road so far

![Figure 6. From the Bureau to the dismissed clerk.](figs/06-en.svg)

::: {.verse}
**Where Is the Weight?**

| The work gets less from floor to floor:
| Then pay the top and little more.
| The work is equal on them all:
| Then count the floors from roof to hall.
| The work gets more on floors below:
| Then down to the last floor you go.
:::

At noon the Bureau closed, because the ferry came back for its passengers. The pilot went to the harbour kitchen, for a new order had come in. Six islands wanted soup on the next day, each a pot of its own. A bundle can be cut in the middle, and a number too. But who finds the shortest way to each of six islands, so that the soup arrives hot?

## The mathematical secret

> **Divide and conquer:** split a problem into parts, solve each part in the same way, and put the answers together.
>
> If there are $a$ parts of size $\frac nb$, and splitting and putting together take $n^d$ steps up to a fixed factor, then
> $$T(n)=a\,T\!\left(\frac nb\right)+c\,n^d$$
>
> **Master theorem:** let $r=\dfrac a{b^d}$.
> $$\begin{aligned}r<1:&\quad T(n)=\Theta(n^d)\\r=1:&\quad T(n)=\Theta(n^d\log n)\\r>1:&\quad T(n)=\Theta(n^{\log_ba})\end{aligned}$$
>
> **Three products instead of four:**
> $$pt+qs=(p+q)(s+t)-ps-qt$$

How to read the signs: $T(n)$ is the number of steps for size $n$, and $c$ is a fixed positive number. The number $\log_ba$ is the one with $b^{\log_ba}=a$, for example $\log_24=2$. Here $n$ is a power of $b$, so that each cut comes out even, and $n^{\log_ba}$ is then $a^k$, the number of jobs at the bottom. If a larger problem never needs fewer steps, the result holds for the other sizes too, since each size lies between two powers of $b$. In the last line $p$, $q$ and $s$, $t$ are the parts of the two numbers, for example 4, 7 and 6, 3. The rule does not cover everything: the own work must be a power of $n$, and all parts must have the same size.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Divide and conquer | The rule on each door | To make small jobs from a large one |
| Work of a storey | Bars in the house | To see where the time goes |
| The number $r$ | From one storey to the next | One number that tells the three cases |
| Weight at the bottom | 64 clerks with one sheet each | Then the number of parts decides |
| Three products | The dismissed clerk | To multiply long numbers faster |

## Think about it

1. A clerk does $n^2$ stamps and passes on four halves. Which case is it, and how does the work grow? And with eight halves?
2. Two square tables of numbers, called matrices, can be multiplied. You need not know how. The school way makes 8 products of tables with half the side, and its own work is $n^2$. Volker Strassen found a way with 7 products and the same kind of own work. Which $r$ has each way, and which powers come out?
3. In binary search one looks once and passes on one half. What are $a$, $b$, $d$ and $r$, and what does the master theorem say?

::: {.answers}
**Answers.** 1. $r=\frac44=1$, so all storeys weigh the same and the work is $\Theta(n^2\log n)$. With eight halves $r=2$, and the work is as large as $8^k=n^3$. 2. $r=\frac84=2$ and $r=\frac74$. The powers are $n^{\log_28}=n^3$ and $n^{\log_27}\approx n^{2.807}$. 3. $a=1$, $b=2$, $d=0$, so $r=1$. All storeys weigh the same, one look each, and the work is $\Theta(\log n)$.
:::

## History notes

**One week in autumn.** By 1956 the mathematician Andrei Kolmogorov supposed that long numbers cannot be multiplied with essentially fewer than $n^2$ steps. In the autumn of 1960 he said so in a seminar at Moscow University. Anatoly Karatsuba began to think about it, and within a week he had a way with $n^{\log_23}$ steps, up to a factor. He told Kolmogorov after the next meeting, and Kolmogorov was very agitated, because this contradicted his supposition. At the following meeting he reported on the method himself, and with that the seminar came to an end. In 1962 a short article on it was printed under the names of Karatsuba and Ofman. Kolmogorov had written it, and Karatsuba learned of it only when he was given the reprints.

*Source: A. A. Karatsuba, The complexity of computations, Proceedings of the Steklov Institute of Mathematics 211, 1995, pages 172 and 173.*
