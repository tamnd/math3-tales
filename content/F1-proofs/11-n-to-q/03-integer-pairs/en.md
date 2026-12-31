---
title: The Book of Debts
form: 2
quote: "He pays me with fish that he bought from me on credit. I have stopped thinking about it."
by: "The woman of the fish shop"
---

The fish shop on the new street kept a book, and in the book the cat Euclid had a page of his own. On Wednesday morning it had two numbers on it. Under *has* stood a 2, and under *owes* stood a 5. While the clerk of the works was reading it, the woman of the fish shop gave Euclid one more fish and put it on the bill. Now the page said 3 and 6.

The clerk of the works wanted one number for the cat, because each account on her plain was to be kept at a house. Oliver knew the street by now. He started at house $2$, went back two doors, and had a foot in the air again behind house $0$.

So the street had no house for this cat, and still two numbers from the street described him well. Can one build a new kind of number from two old ones?

## Two pages, one account

On that Wednesday, the page of the cat went through the following numbers.

| What happened | has | owes |
|---|---:|---:|
| in the morning | 2 | 5 |
| one fish, on the bill | 3 | 6 |
| five more fish, on the bill | 8 | 11 |
| Euclid pays with eight fish | 0 | 3 |

A fish on the bill makes the plate fuller and the debt larger. It makes the cat neither richer nor poorer. If he brings the fish back, nothing is changed either. So all four lines are one and the same account, written in four ways.

Then a loose page fell out of the book. It said *has 4, owes 7*, and no name stood on it. Was it the same account? Oliver wanted to take away $2$ from $5$ and $4$ from $7$. But on this plain nobody had built "take away" yet. There was only plus.

Alice found a way with plus. Two pages are easy to compare when they owe the same. So she put 7 more fish on the bill of the first page, and 5 more on the bill of the second. That changes neither account.

![Figure 1. Both pages now owe 12. Then it is enough to look at what they have, and both have 9.](figs/01-en.svg)

Both pages now say 9 and 12, so the accounts are the same. On paper only one line is left of this: $2+7=5+4$. One adds along the cross. The page *has* $a$, *owes* $b$ is written $(a,b)$, and the test is this:

> $(a,b)$ and $(c,d)$ are the same account if $a+d=b+c$.

![Figure 2. The cross sums. If they agree, the two pages are one account.](figs/02-en.svg)

## The dog has more fish

The dog that the postman kept meeting had a page too: *has 4, owes 9*. Oliver compared it with the page of the cat, $(2,5)$. The dog had four fish and the cat had two. So the dog was better off, he said, and he said it loud enough for the dog to hear.

He had looked at one half of the page. Put both on the same debt again, with 9 more fish for the cat and 5 more for the dog:

| | On the page | With more fish on the bill |
|---|---|---|
| The cat | has 2, owes 5 | has $2+9=11$, owes $14$ |
| The dog | has 4, owes 9 | has $4+5=9$, owes $14$ |

With the same debt, the cat has two fish more. He is better off, although his plate is the smaller one. The order looks at the cross sums too: $(a,b)$ is at most $(c,d)$ if $a+d\le b+c$.

## The number is the whole row of dots

Alice marked the pages as dots on squared paper: *has* to the right, *owes* upwards. The pages of the cat lay on one slanting line. A fish on the bill is one step to the right and one step up.

![Figure 3. Each dot is a page. The dots on one slanting line are one account. The orange line belongs to the cat.](figs/03-en.svg)

Before one may say "the same account", three questions of Chapter 6 must be asked. Is each page the same account as itself? Yes, since $a+b=b+a$. If the first is the same as the second, is the second the same as the first? Yes, one compares the same two cross sums. And does it pass on? Take $(2,5)$, $(4,7)$ and $(0,3)$. We know $2+7=5+4$, because $(2,5)$ and $(4,7)$ are the same account. We know $4+3=7+0$, because $(4,7)$ and $(0,3)$ are. We add the two lines:

$$2+7+4+3=5+4+7+0.$$

On both sides stand a $7$ and a $4$. Tale 11.2 has shown that one may cancel them, and $2+3=5+0$ is left. So $(2,5)$ and $(0,3)$ are the same account too. With letters it goes in the same way.

Three yes answers sort the pages into guilds, as the mayor of Chapter 6 did with his town. The learned word for such a guild is **class**. The clerk of the works did not look for *the* right page of the cat. She took them all. **The number is the class, the whole slanting row of pages.** We write $[(2,5)]$ for the class in which the page $(2,5)$ lies. A number that is made in this way is an **integer**.

With this comes a duty. A question to a class must get the same answer from each of its pages. "How many fish stand on the page in all?" is a bad question. The page $(2,5)$ says 7 and the page $(4,7)$ says 11. The account itself has no such number.

## Two pages in one

In the afternoon the painter of the street came in. His page said *has 6, owes 2*, and he wanted to know how he and the cat would stand if they put their pages together. The woman of the fish shop added what they had, and she added what they owed.

$$(2,5)+(6,2)=(2+6,\ 5+2)=(8,7)$$

Professor Abel had one question. The two could have shown other pages of the same accounts. Would the result be the same account?

They tried $(0,3)$ for the cat and $(4,0)$ for the painter. The sum is $(4,3)$, and $8+3=7+4$. It is the same.

![Figure 4. Other pages of the same two accounts, and the sum lands on the same slanting line.](figs/04-en.svg)

One case is no proof, but the reason is near. Two pages of one account differ only by some fish on the bill (the secret below says why). If one of the two pages gets one fish more on both sides, the sum gets one fish more on both sides. So the sum stays on its slanting line. Now we may add whole classes, and not only pages.

Turn a page round, and *has* and *owes* change places. The page $(5,2)$ is the **opposite** account of $(2,5)$. Together they make $(7,7)$, which is the same account as $(0,0)$: nothing at all.

The old numbers have not been lost. Who has $3$ and owes nothing has the page $(3,0)$, and $(2,0)+(3,0)=(5,0)$ is the old $2+3=5$. So we write $3$ for the account of $(3,0)$, and $-3$, "minus three", for its opposite, the account of $(0,3)$. That is the number of the cat.

![Figure 5. The street now goes on behind house 0. Under each house stands one page of its account.](figs/05-en.svg)

And the step into the air is allowed. Which account becomes $2$ when it gets $5$ more? It is $-3$, since $(0,3)+(5,0)=(5,3)$, and that is the account of $(2,0)$. We write $2-5=-3$. To take $5$ away means to add the opposite of $5$.

::: {.verse}
**The Page of the Cat**

| Two fish he had, and five he owed.
|     He took one on the bill.
| Now three and six the ledger showed,
|     And he was three down still.
|
| He took five more: now eight, eleven,
|     And still was three behind.
| A plate with eight is nearly heaven
|     For cats of every kind.
|
| He paid with every fish he had,
|     Till none and three it read.
| The cat was neither glad nor sad
|     And went, three down, to bed.
:::

## Two bills are torn up

In the evening the woman of the fish shop found a mistake on the page of the dog. Two bills of three fish each belonged to somebody else. She tore them up. Something had been taken away from the dog, and Oliver was sorry for him.

He need not have been. A bill of three fish is the page $(0,3)$. To take it away is to add its opposite, $(3,0)$. She did this twice, so the account of the dog moved by $(3,0)+(3,0)=(6,0)$. Two debts of three were taken away, and the dog was better off by six fish:

$$(-2)\cdot(-3)=6.$$

![Figure 6. The page of the dog. Two bills of three are torn up, and he owes 3 in place of 9. For the account this is the same as six fish more.](figs/06-en.svg)

The same thought gives the product of any two pages. The page $(a,b)$ times the page $(c,d)$ means: take the second page $a$ times, and take it $b$ times turned round. That is $(ac,ad)$ and $(bd,bc)$, and together

$$(a,b)\cdot(c,d)=(ac+bd,\ ad+bc).$$

And if we show other pages? For $-2$ take $(1,3)$, and for $-3$ take $(2,5)$. We get $1\cdot2+3\cdot5=17$ and $1\cdot5+3\cdot2=11$. The page $(17,11)$ is the account of $(6,0)$, since $17+0=11+6$. The reason is short again. One fish more on both sides of $(a,b)$ adds the second page once and once turned round, so it adds $(c+d,\ d+c)$. That page is the account $0$. For the second page it goes in the same way.

## The shop closes

At the end of the day the woman of the fish shop wanted to know how the whole street stood with her. She added each column by itself:

| Page | has | owes | account |
|---|---:|---:|---:|
| the cat | 0 | 3 | $-3$ |
| the dog | 4 | 3 | $1$ |
| the painter | 6 | 2 | $4$ |
| together | 10 | 8 | $2$ |

She had to compare *has* and *owes* only once, in the last line. The last column agrees, for $-3$ and $1$ and $4$ make $2$. In the morning the cat would have shown the page $(2,5)$, and the last line would have been $12$ and $10$, which is $2$ again.

## The road so far

![Figure 7. What lies on what. The new numbers lie on pairs of old ones, on the cross sums and on the cancelling of tale 11.2.](figs/07-en.svg)

The painter made a plate with a $-3$ on it, and Euclid moved in on the same evening. He turned round three times on the mat, and as far as anybody could see, he was content with a house on the other side of nothing.

At the end of the street, men were laying rails for a tram. A sign was already standing there: *One ride, one coin. Children half fare.* Oliver looked at the coin in his hand, and then along the street, first to the right and then to the left. Which house is the half of $1$?

## The mathematical secret

> For pairs of natural numbers let $(a,b)\sim(c,d)$ mean $a+d=b+c$. This is an equivalence relation. Its classes $[(a,b)]$ are the **integers**, and the set of all of them is $\mathbb Z$. The answers of
>
> $[(a,b)]+[(c,d)]=[(a+c,\ b+d)]$ and $[(a,b)]\cdot[(c,d)]=[(ac+bd,\ ad+bc)]$
>
> do not depend on the pairs that one shows. The two operations are **well defined**.
>
> The opposite of $[(a,b)]$ is $[(b,a)]$. For all integers $x$ and $y$, exactly one integer $z$ has $z+y=x$, and it is $x-y=x+(-y)$.
>
> **Order.** $[(a,b)]\le[(c,d)]$ means $a+d\le b+c$. This does not depend on the pairs either.
>
> Each integer is $m=[(m,0)]$ or $-m=[(0,m)]$ for a natural number $m$, and only $0$ is both.

How to read the signs: $(a,b)$ is a pair, and the order counts. Read $\sim$ as "is the same account as", and $[(a,b)]$ as "the class of the pair". The letter $\mathbb Z$ comes from the German word "Zahlen", which means "numbers".

Why do two pages of one account differ only by fish on the bill? Let $a+d=b+c$, and let $c$ be the larger one, so $c=a+k$. Then $a+d=b+a+k$, and we cancel $a$. This leaves $d=b+k$. So the second page is $(a+k,b+k)$. For the last line of the box, take $k$ fish back until one side is $0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A pair as an account | Has 2, owes 5 | Speak about debts with old numbers |
| The cross sums | $2+7=5+4$ | Compare without "take away" |
| The class | A slanting row of dots | Make one number from many pages |
| Well defined | Other pages, same line | Be allowed to calculate with classes |
| The opposite | The page turned round | Take away by adding |
| Debt times debt | Two bills are torn up | See why the result is above $0$ |

## Think about it

1. Which of the pages $(3,8)$, $(8,3)$, $(10,15)$ and $(0,5)$ are the same account?
2. Calculate $(1,4)\cdot(5,2)$ with the rule for pages. Which integer is it?
3. Somebody asks for the larger of the two numbers on a page. Is this a good question to an account?

::: {.answers}
**Answers.** 1. $(3,8)$, $(10,15)$ and $(0,5)$ are the same account, $-5$. The cross sums are $3+15=8+10$ and $3+5=8+0$. The page $(8,3)$ is their opposite, $5$. 2. $1\cdot5+4\cdot2=13$ and $1\cdot2+4\cdot5=22$. The page $(13,22)$ is the integer $-9$, and this fits, because $(-3)\cdot3=-9$. 3. No. The pages $(2,5)$ and $(4,7)$ are one account, and the first says $5$ and the second says $7$.
:::

## History notes

**Nonsense or jargon.** Francis Maseres, born in 1731, was a lawyer in London and for some years Attorney General for Quebec. He went about in a three-cornered hat, a wig and ruffles, and he would have no numbers below zero. In 1758 he published a *Dissertation on the use of the negative sign in algebra*. If somebody says that the product of $-5$ into $-5$ is equal to $+25$, he writes there, then either this means no more than $5\cdot5=25$, or it "must be mere nonsense or unintelligible jargon". His books had an influence on the teaching of algebra in Britain for several decades.

*Source: J. J. O'Connor and E. F. Robertson, "Francis Maseres", MacTutor History of Mathematics, University of St Andrews.*
