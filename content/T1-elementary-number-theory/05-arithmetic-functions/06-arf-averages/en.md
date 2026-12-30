---
title: How Many Divisors on an Average Day
form: 2
quote: "I came full. Nobody has asked me how I felt after page 60."
by: "A box of purple ink"
---

Purple ink is sold in boxes, and one box is good for five hundred stamps. So it says on the lid, next to a picture of an octopus who has been asked to smile. The ink man had put one box on the counter and wished to know if the registrar wanted a second. He could wait, he said, until his horse had eaten the geraniums.

That gave them about ten minutes. The registrar wants to write one of the books again, a hundred pages. On page $n$ each divisor of $n$ leaves one stamp, plus or minus or nothing. Page 12 has the divisors 1, 2, 3, 4, 6 and 12, so it takes six stamps. Is one box enough for the hundred pages?

![Figure 1. Page 12 takes six stamps out of the box, one for each divisor.](figs/01-en.svg)

Oliver began at page 1, as anybody would. One stamp, two, two, three, two, four, two, four, three, four. The numbers go up and down like a bad staircase, and before one can add the next, one has to find all the divisors of the page. At page 17 he had 52 stamps, and his chin was on the squared paper. At page 18 he was asleep.

## Ask the divisors

Alice did not wake him. She took a smaller book, with ten pages, and tried it from the other end. Oliver had asked each page how many divisors come to it. One can also ask each divisor to how many pages it goes.

| Divisor | Its pages | Stamps |
|---:|:---|---:|
| 1 | all of them | 10 |
| 2 | 2, 4, 6, 8, 10 | 5 |
| 3 | 3, 6, 9 | 3 |
| 4 | 4, 8 | 2 |
| 5 | 5, 10 | 2 |
| 6, 7, 8, 9, 10 | each only its own | 5 |

Together these are 27 stamps, and Oliver's first ten pages, $1+2+2+3+2+4+2+4+3+4$, are 27 as well. It has to be so. They are the same stamps, and only the order in which one looks at them is different.

![Figure 2. The stamps for ten pages. Counted row by row or column by column, there are 27.](figs/02-en.svg)

For a hundred pages the 1 needs 100 stamps and the 2 needs 50. The 3 goes to the pages 3, 6, 9 and so on up to 99, and that makes 33. One divides 100 by the divisor and forgets the remainder. There is a sign for this forgetting, two brackets with their upper corners cut off: $\lfloor100/3\rfloor=33$. If $D(x)$ is the number of stamps for $x$ pages, then

$$D(x)=\left\lfloor\frac x1\right\rfloor+\left\lfloor\frac x2\right\rfloor+\left\lfloor\frac x3\right\rfloor+\dots+\left\lfloor\frac xx\right\rfloor$$

What has been gained? To find the divisors of a number is work, and to divide by 3 is not.

## The sheet that folded itself

There are still a hundred divisions to do, and most of them are dull. From 51 on every divisor comes only once. Alice made a stack of stamps for each divisor and set the stacks next to each other on squared paper, the 1 on the left. In the stack of the 3, the stamps belong to the pages 3, 6 and 9 from the bottom up. So the stamp in column 3 at height 2 lies on page $3\cdot2=6$. In general the stamp in column $d$ at height $e$ lies on page $d\cdot e$.

![Figure 3. The same 27 stamps as stacks. The number on a stamp is its page, column times height. No page is larger than 10, so no stamp lies above the curve where column times height is 10.](figs/03-en.svg)

Then she pasted the stacks for a hundred pages on one big sheet, and pushed it under the sleeping Oliver as a pillow. The ink was not dry yet. He turned over and pulled a corner of the paper with him, as one does with a blanket, and the sheet folded from corner to corner. The wet stamps of one half printed themselves on the other half, as in a mirror. When he woke up and unfolded the sheet, not one stamp had landed on an empty square.

"It is the same on both sides," said Oliver.

He was right. The stamp in column 3 at height 2 lies on page 6. Its mirror image, in column 2 at height 3, lies on page 6 too, because $3\cdot2=2\cdot3$. So wherever there is a stamp, there is one at the mirror place. Then it is enough to count one side, if one is careful in the corner.

With ten pages one sees all of it. The first three stacks have $10+5+3=18$ stamps. The three lowest rows are their mirror image and have 18 too. Has any stamp been forgotten? It would have to lie in column 4 or later and at height 4 or higher, so on page 16 at least, and the book ends at 10. But the corner square of $3\cdot3$ stamps lies in the stacks and also in the rows. It has been counted twice, so 9 must go away once:

$$2\cdot18-9=27$$

![Figure 4. Three stacks and three rows. The corner square belongs to both.](figs/04-en.svg)

For a hundred pages the corner is $10\cdot10$, because $11\cdot11=121$ is already too much. The first ten stacks are quickly done:

$$100+50+33+25+20+16+14+12+11+10=291$$

And $2\cdot291-100=482$. One box is enough, and 18 stamps are left in it. The ink man took this well.

![Figure 5. All 482 stamps for a hundred pages. Ten stacks, ten rows, one corner of a hundred.](figs/05-en.svg)

This way of counting is called the **hyperbola method**, because the curve over the stamps is a hyperbola. For a million pages one needs only a thousand divisions. The clerk of the first counter, who has a small child at home, made a song of it.

::: {.verse}
**Lullaby for a Boy Who Counts**

| The One is stamped on every page,
|     The Two on every second,
| The Three on every third, until
|     The Hundred, once, is reckoned.
|
| The stacks grow low, the stacks grow thin,
|     From fifty-one they're lonely:
| One stamp, one stamp, one stamp, one stamp,
|     And each of them one only.
|
| So sleep, my boy, and fold the sheet,
|     The left side on the right one,
| And what was long and dull to count
|     Becomes a short and light one.
:::

## An average page

If one shares 482 stamps among a hundred pages, each page gets 4.82. No page has 4.82 stamps, but for buying ink it is the right number. It is the **average**.

And what about thicker books? The registrar owns some with a thousand pages. Oliver looked at the fullest page each time. Among the first ten pages it has 4 stamps, among the first hundred 12, among the first thousand 32. So it became about three times as large each time, and he expected the same from the average. He was going to order ink for many years.

| Pages $x$ | Fullest page | All stamps $D(x)$ | Average |
|---:|---:|---:|---:|
| 10 | 4 | 27 | 2.70 |
| 100 | 12 | 482 | 4.82 |
| 1000 | 32 | 7069 | 7.07 |
| 10 000 | 64 | 93 668 | 9.37 |
| 100 000 | 128 | 1 166 750 | 11.67 |
| 1 000 000 | 240 | 13 970 034 | 13.97 |

The average grows much more slowly. Each time the book gets ten times as thick, about 2.3 is added. The fullest page is the one where many divisors happen to meet. But most pages are not like that. Among the first hundred there are 25 primes, and each of them takes only two stamps.

![Figure 6. The stamps on the pages 1 to 100, and the average up to each page. The bars jump, the line hardly moves.](figs/06-en.svg)

## Where the 2.3 comes from

Ask the divisors again. The 1 brings one stamp to each page. The 2 brings a stamp to every second page, so on average half a stamp. The 3 brings a third of a stamp. Together that makes

$$1+\frac12+\frac13+\frac14+\dots+\frac1x$$

The true average is a little smaller, because a divisor makes whole stamps only. The 3 does not bring $33\frac13$ stamps to a hundred pages, it brings 33. In this way each divisor loses less than one stamp. There are $x$ divisors and $x$ pages, so the loss is less than one stamp for each page. For a hundred pages the sum is 5.19, and the true average is 4.82.

How large is such a sum? Alice drew the numbers as steps, each one wide, and laid a curve along them. At the place $t$ the curve has the height $1/t$. Then she compared two pieces of the area under it, the piece from 1 to 2 and the piece from 2 to 4. At a place twice as far away the curve is half as high. So the second piece is twice as wide as the first and half as high, and the two areas are equal. The piece from 4 to 8 has the same area again, and so on.

![Figure 7. Three pieces under the curve. Each is twice as wide as the one before and half as high. All three have the same area, about 0.69.](figs/07-en.svg)

So each time the book gets twice as thick, the same area is added, about 0.69. Each time it gets ten times as thick, the area that is added is always the one from 1 to 10, and this is 2.30.

The area under the curve from 1 to $x$ is the **natural logarithm** of $x$. In this chapter it is written $\log x$, and school books often write $\ln x$. It turns multiplying into adding, and here one can see it do so: multiply the pages by ten, and 2.30 is added.

Now compare the steps with this area. The first step has the area 1. All the later ones fit under the curve, so the sum is at most $1+\log x$. The sum is also larger than $\log x$. To see this, push all the steps one place to the right, so that the first one stands over the piece from 1 to 2. Now each step is as high as the curve at its left end, and from there the curve goes down. So the steps cover the curve.

![Figure 8. Left: from the second step on, the steps fit under the curve. Right: pushed one place to the right, they cover it.](figs/08-en.svg)

The sum is above $\log x$ by at most 1, and the true average is below the sum by less than 1. So the average number of divisors of the numbers up to $x$ differs from $\log x$ by at most 1, for each $x$. For a million the logarithm is 13.82, and the average is 13.97.

## The road so far

![Figure 9. From one box of ink to the logarithm.](figs/09-en.svg)

The registrar bought the one box. The ink man wrote the bill, took the last geranium out of his horse's mouth and gave it back to her. At the door he turned round. Books with a hundred pages were all very well, he said, but he had seen the queue outside. Each day brings the next number, and there is no last one. What happens if one never stops?

## The mathematical secret

> **Definition.** $D(x)=\sum_{n\le x}\tau(n)$, the sum of the divisor counts up to $x$.
>
> **Change of order.** $D(x)=\sum_{d\le x}\left\lfloor\frac xd\right\rfloor$ is the number of pairs $(d,e)$ of positive whole numbers with $de\le x$.
>
> **Hyperbola method.** With $s=\lfloor\sqrt x\rfloor$, $\ D(x)=2\sum_{d\le s}\left\lfloor\frac xd\right\rfloor-s^2$.
>
> **Theorem.** For $x\ge1$,
>
> $$\log x<\sum_{n\le x}\frac1n\le1+\log x,$$
>
> $$x\log x-x<D(x)\le x\log x+x.$$

How to read the signs: $\sum_{n\le x}$ adds over all whole numbers from 1 to $x$. $\lfloor y\rfloor$ is the largest whole number that is not larger than $y$. In the hyperbola method each pair has $d\le s$ or $e\le s$, since otherwise $de\ge(s+1)^2>x$. The square of the pairs with both at most $s$ was counted twice.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Change the order | Ask the divisors, not the pages | Add without finding divisors |
| $\lfloor x/d\rfloor$ | Every third page gets a 3 | Count the multiples of $d$ |
| Hyperbola method | A sheet folded in one's sleep | A thousand steps for a million |
| Average near $\log x$ | Three pieces of equal area | See how slowly it grows |

## Think about it

1. How many stamps does a book with 20 pages need? Fold the sheet.
2. A book gets a thousand times as thick, from 1000 pages to a million. By how much does the average grow? Compare with the table.
3. On the sheet for a hundred pages, how many stamps lie exactly on the fold, and to which pages do they belong?

::: {.answers}
**Answers.** 1. The corner is $4\cdot4$, since $5\cdot5=25$ is too much. $20+10+6+5=41$, and $2\cdot41-16=66$. 2. By about $\log1000=6.91$, the same as from 1 to 1000. In the table it goes from 7.07 to 13.97, that is by 6.90. 3. Ten. On the fold, column and height are equal, so these are the pages $1,4,9,16$ and so on up to 100. For this reason only the square numbers have an odd number of divisors: each other stamp has a partner.
:::

## History notes

**Pocket money.** Peter Gustav Lejeune Dirichlet was the son of the postmaster of Düren. Before he was twelve years old he spent his pocket money on books about mathematics. In 1849 he folded the sheet, and with it he found the sum of the divisor counts with an error that grows no faster than $\sqrt x$. He knew well what it is like when a sum becomes too long. In 1853 he complained in a letter to his former student Kronecker that he had thirteen lectures a week to give, and other duties besides. Two years later he was offered the chair of Gauss in Göttingen, and there it was quieter.

*Source: MacTutor History of Mathematics, J. J. O'Connor and E. F. Robertson, "Johann Peter Gustav Lejeune Dirichlet"; MathWorld, E. W. Weisstein, "Dirichlet Divisor Problem".*

**A race that goes downwards.** Dirichlet's error is of the size $\sqrt x=x^{1/2}$. Can the exponent be made smaller? Voronoi reached $1/3$ in 1903, Huxley came to $131/416$ in 2003, which is about 0.3149, and since then nobody has come down much further. Hardy and Landau showed in 1916 that it cannot be brought below $1/4$. What the best exponent is, nobody knew in 2026.

*Source: MathWorld, E. W. Weisstein, "Dirichlet Divisor Problem".*
