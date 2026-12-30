---
title: A Question with Endless Answers
form: 2
quote: "All my prices are correct. The customer may choose which."
by: "The baker, when somebody asked for a price list"
---

The baker had never put a price on anything, because in her opinion a person who had to ask was not hungry enough. She had a stall at the corner of the market, between the umbrellas and the goose. If you wanted a cake, you pointed. She packed it, named a sum for everything together, and wrote the sum on a receipt.

Oliver had pointed twice that morning. In his pocket were two receipts and some crumbs.

| Receipt | In the box | Together |
|---|---|---:|
| First | 1 apple cake, 1 pear cake | 10 coins |
| Second | 2 apple cakes, 2 pear cakes | 20 coins |

He wanted to know the price of an apple cake and the price of a pear cake, without asking. He was sure that he could find them out, for he had eliminated ginger that week. There were two unknowns and there were two receipts. What do the receipts say about the prices?

![Figure 1. The two receipts. A is an apple cake, and P is a pear cake.](figs/01-en.svg)

## Nought is nought

Let $x$ be the price of an apple cake and $y$ the price of a pear cake. Oliver took away the first receipt two times from the second one. The apple cakes went, as they should. The pear cakes went too, which they should not. The coins also went.

$$\left[\begin{array}{cc|c}1&1&10\\2&2&20\end{array}\right]\;\longrightarrow\;\left[\begin{array}{cc|c}1&1&10\\0&0&0\end{array}\right]$$

The second row now said $0=0$. Oliver looked for his mistake, first on the paper and then under it. But there was none. The sentence $0=0$ is true. It only tells us nothing about cakes. The second box was only two first boxes under one lid, so its receipt could only repeat the first receipt in a louder voice.

Oliver did not give up. If two receipts were not enough, he would collect more. He bought another box with one apple cake and one pear cake, ate both, and wrote down $10$ coins. He did this four times. After eight cakes he had four new receipts, they were all alike, and he had to sit down.

![Figure 2. Three receipts for the same pair, as an example. Every repetition becomes a row of zeros, and the rank stays 1.](figs/02-en.svg)

A hundred such receipts would not help either. The rank tells us how many facts are left when all repetitions are struck out, and here the rank is $1$.

::: {.verse}
**The Research of Oliver**

| One apple and one pear: that's ten.
|     He ate them, and he wrote it down.
| He bought the very same again,
|     The keenest scholar in the town.
|
| Again it's ten. Again he chewed.
|     His notes grew long, his belt grew tight.
| No man had ever eaten food
|     So scientifically right.
|
| Eight cakes had gone. What had he learned?
|     Not what each kind of cake would cost,
| But that a fact, though four times earned,
|     Is still one fact. The cakes were lost.
:::

## All the answers at the same time

So there is only one equation left, $x+y=10$. If the pear cake costs $3$ coins, the apple cake costs $7$. If the pear cake costs $5$, the apple cake costs $5$. We may choose the price of the pear cake as we like, and then the price of the apple cake is fixed. An unknown that we may choose is called a **free variable**.

To show that we choose it, we give it a new letter, $t$. It stands for any number, and we call it a **parameter**. Then every answer has the form

$$y=t,\qquad x=10-t.$$

| We choose $t$ (pear) | Apple cake $10-t$ | First box | Second box |
|---:|---:|---:|---:|
| 0 | 10 | 10 | 20 |
| 3 | 7 | 10 | 20 |
| 5 | 5 | 10 | 20 |
| 10 | 0 | 10 | 20 |

There are infinitely many answers, but they are not just any numbers. Together they form a straight line. If the pear cake becomes one coin dearer, the apple cake becomes one coin cheaper. One short formula names them all, and this formula is the **general solution**. For a system like this one, the general solution is the complete answer. The answer "five and five" is only one point of the line.

![Figure 3. Every point on the line is a price list that fits both receipts.](figs/03-en.svg)

## No answer, or exactly one

Behind Oliver stood a lady with two receipts of her own. The first one was the same as his. On the second one, two apple cakes and two pear cakes cost $21$ coins. She also wanted to know the prices. Alice did the subtraction for her and got a last row that said $0=1$.

This is not the same as $0=0$. No price in the world makes nought equal to one. So no price list fits both receipts, and the system has **no solution**. That is an answer too, and a useful one: the baker has made a mistake in adding, or she has changed her prices between the two boxes. We learn it without knowing a single price.

A third customer had bought a different second box, with two apple cakes and only one pear cake, for $16$ coins. Here the last row became $-y=-4$. There is a pivot for each unknown, nothing is left to choose, and the only answer is $6$ coins for apple and $4$ for pear.

| Second box | Last row after elimination | Solutions |
|---|---|---|
| 2 apple, 1 pear, 16 coins | $-y=-4$ | exactly one |
| 2 apple, 2 pear, 20 coins | $0=0$ | infinitely many |
| 2 apple, 2 pear, 21 coins | $0=1$ | none |

## Why never exactly two

None, one, or infinitely many: Oliver missed something in this list. He wished to discover a system with exactly two solutions, and he hoped that it would be named after him.

He took his two receipts again. Alice wrote a price list that fitted them, $7$ for apple and $3$ for pear. He wrote another one, $2$ and $8$. Two solutions! Now they only had to make sure that there was no third one.

The professor laid the two lists beside each other and took the middle of the prices: $4.5$ for apple and $5.5$ for pear. This list fitted too, and there is a reason. Half of Alice's price list makes the first box cost $3.5+1.5=5$ coins. Half of Oliver's list makes it cost $1+4=5$ coins. Together this is $10$ again. The second box works in the same way, for it also costs the same with both lists.

![Figure 4. Two price lists that fit, the list in the middle, and one that lies outside the two. They all fit.](figs/04-en.svg)

The shares need not be halves. One third and two thirds will do, or any two shares that make one whole together. A share may even be negative. Take Alice's prices $1.4$ times and then take away $0.4$ times Oliver's prices. The apple cake costs $9.8-0.8=9$ coins, the pear cake costs $4.2-3.2=1$, and the box costs $14-4=10$. This point lies on the line outside the two lists. So if a linear system has two solutions, it also has the whole line through them. The system named after Oliver does not exist. This holds only for linear equations. The equation $x^2=9$ has exactly two solutions, $3$ and $-3$.

## Who is free?

The baker had watched them for some time. She now packed a box that was meant kindly, with a third kind of cake in it, the plum cake. One apple, one pear and one plum cake cost $15$ coins. She packed another box with one apple, one pear and two plum cakes, and it cost $20$. Let $z$ be the price of a plum cake.

Oliver already knew how it would end. There were three unknowns and two equations, so the last unknown would be free, and he wrote $z=t$ before he had even begun. Then he subtracted, and the second row said $z=5$. The plum cake was not free at all.

![Figure 5. Pivots in columns 1 and 3. The second column has no pivot, so the pear cake is free.](figs/05-en.svg)

The staircase has a long step here, and the second column has no pivot. The rule has two parts. An unknown whose column has no pivot is free, for no row begins with it: here this is $y$, the pear cake. An unknown whose column has a pivot is fixed by its row, as soon as the free ones are chosen: here these are $x$ and $z$. So we put $y=t$ and get $z=5$ and $x=15-t-5=10-t$. In one line this is

$$\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}10\\0\\5\end{pmatrix}+t\begin{pmatrix}-1\\1\\0\end{pmatrix}.$$

The first column is one answer, the one with $t=0$. The second column says how we slide from this answer to all the others: apple one coin down, pear one coin up, plum stays.

It is a habit that the pear cake is free and not the apple cake. We eliminate from the left, so the apple cake got the pivot. We could also choose the price of the apple cake, $x=t$, and then the pear cake would cost $10-t$. The line is the same. But nobody can choose the price of the plum cake, because it is $5$ in every answer.

Each unknown is either fixed by a pivot or free. So with $n$ unknowns and rank $r$ there are $n-r$ free ones, provided that there is an answer at all. Here this is $3-2=1$. From this a useful fact follows. If there are fewer equations than unknowns, there cannot be a pivot for each unknown, and then there is never exactly one answer.

## What the world cuts off

The formula also accepts $t=12$. Then the pear cake costs $12$ coins and the apple cake minus $2$, and the baker would have to pay everybody who took one. She said that this was out of the question. Prices must not be below zero, so $t$ lies between $0$ and $10$. The endless line becomes a piece with two ends. And if there are no half coins, only eleven price lists remain.

![Figure 6. The prices must not be below zero, and there are only whole coins. Eleven points remain.](figs/06-en.svg)

These conditions are not in the equations. We add them at the end, because we know what the letters mean. Freedom of this kind is useful, too. An engineer who finds a free variable in a plan may choose it as he likes, for example so that the thing becomes cheap or light.

## The road so far

![Figure 7. What the staircase tells us. First look for a contradiction, then count the pivots.](figs/07-en.svg)

::: {.verse}
**Look at the Last Row**

| If nought is one, go home again:
|     No price will ever do.
| If nought is nought, strike out the row,
|     It tells you nothing new.
|
| Then count the stairs. What has no stair
|     Is free: choose what you please.
| The rest depend on what is free
|     And come from it with ease.
:::

Oliver could have collected receipts for the pair until winter. What he needed was a receipt that did *not* follow from the first one. A single apple cake was enough. So Alice went to the stall and asked what an apple cake cost. Six, said the baker. She was astonished that nobody had asked her before.

Thus the pear cake costs $4$ coins, and all of Oliver's receipts are right. But Alice kept thinking about the second column of the formula, one coin down and one coin up. When you slide like this, the prices change, and still no box with as many apple cakes as pear cakes becomes dearer or cheaper. Where does such a direction come from, and can one find it without the receipts?

## The mathematical secret

> Bring $[A\mid\mathbf b]$ to echelon form. Let $n$ be the number of unknowns and $r$ the rank of $A$.
>
> **No solution:** there is a row $0=c$ with $c\ne0$.
>
> **Exactly one solution:** there is no such row, and $r=n$.
>
> **Infinitely many solutions:** there is no such row, and $r<n$. The $n-r$ unknowns whose columns have no pivot are **free variables**. The other unknowns are expressed by them, and this is the **general solution**.
>
> **Never exactly two:** if $A\mathbf p=\mathbf b$ and $A\mathbf q=\mathbf b$, then for each number $s$
>
> $$A\big((1-s)\mathbf p+s\mathbf q\big)=(1-s)A\mathbf p+sA\mathbf q=(1-s)\mathbf b+s\mathbf b=\mathbf b.$$

The sign $<$ means "is less than". Here $\mathbf p$ and $\mathbf q$ are two price lists, and $s$ is the share of the second one. With $s=0$ the mixture is $\mathbf p$, with $s=1$ it is $\mathbf q$, and with $s=\tfrac12$ it is the list in the middle. The first equals sign holds because each entry of $A\mathbf p$ is a sum of numbers times prices: when the prices are mixed, the sums are mixed with the same shares.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Row $0=0$  | Two first boxes under one lid | Notice that a fact is only repeated |
| Row $0=1$ | 20 coins and 21 coins for the same box | Find a contradiction before you calculate on |
| Free variable  | A column without a pivot | See what we may choose |
| General solution | One price list, and a slide along the line | Name infinitely many answers in one line |
| None, one, or infinitely many | The mixture of two good lists is a good list | Know which results are possible at all |
| Conditions from the world | Eleven whole points on a piece of line | Throw out answers that make no sense |

## Think about it

1. Find the general solution of $x+2y=8$, $3x+6y=24$. Which answer has $y=3$?
2. The staircase of a system with four unknowns is $x_1+2x_2+x_4=4$ and $x_3+3x_4=5$. Which unknowns are free, and what are the others?
3. A friend says that his linear system has exactly seven solutions. What do you answer him?

::: {.answers}
**Answers.** 1. The second row becomes $0=0$. With $y=t$ we get $x=8-2t$. For $y=3$ this is $x=2$. 2. The pivots are in columns 1 and 3, so $x_2=s$ and $x_4=t$ are free. Then $x_3=5-3t$ and $x_1=4-2s-t$. 3. He should look again. Two solutions are enough to get the whole line through them, so seven solutions are never alone. Perhaps he has only counted whole numbers.
:::

## History notes

**A hundred birds for a hundred coins.** In the fifth century, Zhang Qiujian in China asked this question. A cock costs five coins, a hen costs three, and three chicks together cost one. For exactly a hundred coins you buy exactly a hundred birds. There are three unknowns and only two equations, so one unknown is free. But birds are whole, and only three answers have all three kinds: 4 cocks, 18 hens, 78 chicks; or 8, 11 and 81; or 12, 4 and 84. The book gives all three. We do not know whether he had a method.

*Source: J. J. O'Connor and E. F. Robertson, "Zhang Qiujian", MacTutor.*

**Two equations that are one.** Mathematicians had commonly taken it for granted that $n$ equations are enough for $n$ unknowns. In a paper that appeared in 1748, Leonhard Euler gave a small example against this: $3x-2y=5$ and $4y=6x-10$. The second equation is only the first one, doubled and arranged differently. He needed this for a puzzle about curves that was called the paradox of Cramer.

*Source: E. Sandifer, "Cramer's Paradox", How Euler Did It, Mathematical Association of America, August 2004.*
