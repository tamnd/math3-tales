---
title: The Rule That Runs Away
form: 2
quote: "I asked for a small catalogue. He asked me how wide my front door was."
by: "The first customer to order the book of the paths"
---

A catalogue needs a cover, and the paver began with the cover, because that was the easy part. He had decided never to count paths for City Hall again. From now on each customer was to find his path in a book, together with all the others, and point at it with his finger.

The book was about square stones, one metre long, grey ones and blue ones. (The painter had been over the wall again.) On the cover one saw the paths with a single stone, and there are two of them. On each page the paths were to be twice as long as on the page before, so page 1 had paths with two stones, page 2 with four and page 3 with eight. The paver had ten pages in mind, since that is a round number.

He had a rule for the work as well. Cut any path on a new page in the middle. Then each half is a path from the page before. For the front half one may take any of them, and for the back half any of them again. So if the last page had $a$ paths, the new one has $a\cdot a$. Let $a_n$ be the number of paths on page $n$, where the cover is page 0:

$$a_{n+1}=a_n^2,\qquad a_0=2.$$

![Figure 1. The cover, page 1, and one path from page 2. Its two halves both come from page 1.](figs/01-en.svg)

That makes 2, 4, 16, 256. On page 3 the paver ran out of ink. Before he bought more, he wanted to know what was still to come.

## Three tricks that fail

Oliver guessed a power. With the powers of $r$ one always multiplies by the same number to get from one place to the next. But here one multiplies by 2, then by 4, then by 16, that is, each time by the number that one already has. With this beginning no $r$ can keep up.

Then he wanted to mix. In the painter's cellar there was a bucket of orange, and with three colours the cover has 3 paths, page 1 has 9, and page 2 has 81. This row keeps the same rule. So he added the two rows place by place, as he had done since the painted stones, and got 5, 13 and 97. But the rule asks for the square, and $5^2$ is 25 and not 13. The square of a sum is more than the sum of the squares. Here $2\cdot2\cdot3=12$ are missing. Mixing had worked because the earlier numbers were only multiplied by fixed numbers and added.

And there was no extra that one could have taken away.

Alice did not look for a fourth trick. She counted something else. The paver counts paths, but a path has stones, and their number is 1 on the cover, then 2, 4, 8, 16. It only doubles, and so page $n$ has paths with $2^n$ stones. And with each stone one has two choices, so with $k$ stones there are $2^k$ paths. Put together, that is

$$a_n=2^{2^n}.$$

First work out $2^n$, which is the number of stones, and then 2 to that power.

| Page | Stones in a path | Paths |
|---:|---:|---:|
| 0 | 1 | 2 |
| 1 | 2 | 4 |
| 2 | 4 | 16 |
| 3 | 8 | 256 |
| 4 | 16 | 65 536 |
| 5 | 32 | 4 294 967 296 |

The rule was the same as before, and only the name of its numbers had changed. If one squares $2^k$, one gets $2^k\cdot2^k=2^{2k}$. So squaring above means doubling below.

![Figure 2. The cover and the first three pages, counted twice. Below, the stones double. Above, the paths are squared.](figs/02-en.svg)

## The number on the wall

The paver gave up drawing. If he could not show the paths, he could at least show how many they were, in chalk on the wall of his yard, with ten centimetres for each digit. The wall was twenty-five metres long, and that was plenty. The number for page 5 took up one metre.

Oliver did the multiplying. For page 8 there were 78 digits, and for page 9 there were 155. The last multiplication took him two days, and he does not like to be asked about it. It gave a number of 309 digits. The paver wrote from Saturday noon until it got dark, with his back to the street and one step to the right after each third digit. When he looked up, he was standing in front of the painter's kitchen. The last 59 digits were on the house next door, straight across a window and the front door, and the painter had already begun to colour them in.

![Figure 3. The numbers for the pages 8 to 11, in chalk, with ten centimetres for each digit. The wall ends after 25 metres.](figs/03-en.svg)

::: {.verse}
**The Guest from the Cover**

| There sat a two upon a book,
|     As quiet as a mouse.
| It squared itself ten times, and look,
|     It's on the painter's house.
|
| It covers every window pane,
|     And half the wall, and more.
| Please do not let it square again.
|     The baker lives next door.
:::

## Two more new names

The painter had a row of his own. He could not throw paint away, but he could stretch it. In his bucket there had been a litre of pure orange, and every evening he poured in a litre of water. He kept a book about it, in which he wrote the strength, that is, the litres of pure paint in one litre of the mixture. In the book he had found a rule. Divide the strength by one more than itself, and you have the strength of the next evening:

$$x_{n+1}=\frac{x_n}{1+x_n},\qquad x_0=1.$$

Nobody wanted to guess a power for this. Alice asked what was in the bucket. All the time there is one litre of paint in it. When it is spread over 3 litres, the strength is $\frac13$. So with the strength $x$ the bucket holds $\frac1x$ litres, and every evening there is one litre more:

$$\frac1{x_{n+1}}=\frac1{x_n}+1=\frac{1+x_n}{x_n}$$

Turn the first and the last fraction upside down, and there is the painter's rule. But the litres are easier to count.

| Evening | Strength | Litres in the bucket |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | $\frac12$ | 2 |
| 2 | $\frac13$ | 3 |
| 3 | $\frac14$ | 4 |

After $n$ evenings the strength is $\frac1{n+1}$. After thirty evenings it is $\frac1{31}$, and that was the colour in which the digits on his house were being filled in.

![Figure 4. The bucket on four evenings. The paint stays one litre, and only the water grows.](figs/04-en.svg)

The paver had such a rule too. He had eight sample stones with numbers on their backs, and they had fallen down in disorder. If two rows are in order already, he can join them. Say that one row is 1, 3, 6, 8 and the other 2, 4, 5, 7. He compares the two front stones, 1 and 2, and lifts the smaller one, the 1. Now 3 and 2 are in front, so the 2 is next, and after it the 3. At the end each stone has been lifted once. To sort $n$ stones, he sorts one half, then the other, and then he joins them. Let $M(n)$ be the number of times that he lifts a stone. (The place stands in brackets here, and not below.) Then

$$M(n)=2M\bigl(\tfrac n2\bigr)+n,\qquad M(1)=0.$$

Here one goes from the half to the whole, and none of the old tricks fits. Now count for one single stone. It is lifted once when it comes into a row of two, once for a row of four and once for the row of eight. That makes three times, and it is the same for each stone. So eight stones need $8\cdot3=24$ lifts. In general a row of $n=2^k$ stones needs $k\cdot2^k$. (If $n$ is not a power of 2, the halves do not always come out even, and one has to look more closely.)

![Figure 5. Eight stones are put in order. In each round every stone is lifted once, and there are three rounds. The last round joins the two rows 1, 3, 6, 8 and 2, 4, 5, 7.](figs/05-en.svg)

## One more

By now they all believed that there is always a new name. Then the stone cutter leaned over the wall. She had slabs of 1, 2, 4, 8 and 16 metres. In her shop a slab either stays whole, or it is cut in the middle, and then each half has the same choice again. Only a slab of one metre is not cut any more. How many ways are there for each slab?

If the half has $b$ ways, then the two halves together have $b\cdot b$. In addition there is the slab that nobody has cut:

$$b_{n+1}=b_n^2+1,\qquad b_0=1.$$

That is 1, 2, 5, 26, 677. There is only a 1 more than in the paver's rule. They counted stones, but one slab may give few stones or many. They turned the numbers upside down. They looked for powers of 2, and 5 is not one. That does not prove that there is no new name. But Alice tried until the evening, and she found none. At last the paver said what a tradesman does not like to say. He did not know any trick for this one. Professor Abel nodded. He did not know one either.

But one can put a fence on each side of these numbers. The upper fence is the page with the same number. The claim is that $b_n+1$ is at most $a_n$. On the cover this is right, for $1+1=2$. And if it is right on one page, it is right on the next:

$$\begin{aligned}b_{n+1}+1&=b_n^2+2\\&\le b_n^2+2b_n+1\\&=(b_n+1)^2\\&\le a_n^2=a_{n+1}\end{aligned}$$

In the second line the 2 was exchanged for $2b_n+1$, which is at least 3. In the last line the claim for page $n$ was used.

The lower fence is the page before. The number $b_1$ is 2, as on the cover, and from there each number is more than the square of the last one. So $b_n$ is always at least $a_{n-1}$.

| $n$ | Page $n-1$ | Ways for the slab, $b_n$ | Page $n$ |
|---:|---:|---:|---:|
| 1 | 2 | 2 | 4 |
| 2 | 4 | 5 | 16 |
| 3 | 16 | 26 | 256 |
| 4 | 256 | 677 | 65 536 |
| 5 | 65 536 | 458 330 | 4 294 967 296 |

This gives only the rough size, for the fences stand far apart. Since page $n$ is the square of page $n-1$, one learns that $b_n$ has at least half as many digits as page $n$, and at most as many.

![Figure 6. The five ways for a slab of four metres: whole, or in halves, and each half has two ways.](figs/06-en.svg)

If one needs the number itself, one climbs, and five steps lead to 458 330. The paver wiped the wall, his own part of it, and in the place of the number he wrote for his customers: *Paths of all kinds. We count while you wait.*

## The road so far

![Figure 7. From a cover with two paths to a rule without a trick.](figs/07-en.svg)

::: {.verse}
**Another Name**

| A rule may square, a rule may split,
|     And mixing fails you then.
| Look for another name for it,
|     And start to count again.
|
| The stones of every path will double,
|     The litres grow by one,
| And for one stone it is no trouble
|     To count what has been done.
|
| And if no other name is found,
|     Then climb, and hold on tight.
| Two fences can be put around
|     A number out of sight.
:::

Professor Abel had one more row in his pocket. It began with 1, 2, 4, 8, 16. Oliver knew at once how it went on, and the paver knew it, and the painter called it out over the wall. The professor asked for a round plate and some thread. What if five numbers are not enough to know a rule?

## The mathematical secret

> A rule is **not linear** if the earlier numbers are not only multiplied by fixed numbers and added, but squared, for example. Then a mixture of two answers is in general no answer, and there is no method that always helps. Sometimes a **new name** (a substitution) helps, so that the new numbers obey an easy rule.
>
> $$\begin{aligned}a_{n+1}&=a_n^2,&a_0&=2:&a_n&=2^{2^n}\\x_{n+1}&=\frac{x_n}{1+x_n},&x_0&=1:&x_n&=\frac1{n+1}\\M(n)&=2M\bigl(\tfrac n2\bigr)+n,&M(1)&=0:&M(2^k)&=k\cdot2^k\end{aligned}$$

In the first line the new name is the exponent, in the second it is $\frac1{x_n}$, and in the third it is the work for one stone, $M(n):n$. The first doubles, and the two others grow by 1.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Squares are doublings of the exponent | Paths above, stones below | To tame a rule that squares |
| Upside down | One litre of paint, more and more water | To tame $\frac x{1+x}$ |
| Per stone | Each stone is lifted once in each round | To tame a rule with halves |
| No mixing | $5^2$ is 25 and not 13 | To know when the old tricks end |
| Two fences | The slab between two pages | To know the size without a formula |

## Think about it

1. Another book has a cover with 2 paths, and each new page has the cube of the last number, $a_{n+1}=a_n^3$. What is $a_n$?
2. The painter pours in two litres of water each evening instead of one. What is the rule for the strength now, and what is the strength after $n$ evenings?
3. The row 1, 3, 15, 255 has the rule $c_{n+1}=c_n^2+2c_n$. Find a new name for its numbers. A hint: look at the numbers on the pages.

::: {.answers}
**Answers.** 1. The exponent is multiplied by 3 each time, because $(2^k)^3=2^{3k}$. So $a_n=2^{3^n}$, which is 2, 8, 512 and 134 217 728. 2. With the strength $x$ the bucket holds $\frac1x$ litres, and in the evening $\frac1x+2$. So the rule is $x_{n+1}=\frac{x_n}{1+2x_n}$, and after $n$ evenings the strength is $\frac1{2n+1}$. 3. Take $d_n=c_n+1$. Then $d_{n+1}=c_n^2+2c_n+1=(c_n+1)^2=d_n^2$, and $d_0=2$. That is the catalogue, and so $c_n=2^{2^n}-1$. Here an added piece could be hidden in a square. In the rule of the slab, $b^2+1$, this does not work.
:::

## History notes

**The formula that needs its own answer.** The row 1, 2, 5, 26, 677 has something like a formula after all. In 1973 Alfred Aho and Neil Sloane of Bell Laboratories showed that there is a number $k$, about $1{.}502837$, for which $b_n$ is always the whole part of $k^{2^n}$. But they added how one gets the digits of $k$: the only way that they knew was to calculate the numbers of the row. So one has to climb first, and then one can jump.

*Source: A. V. Aho and N. J. A. Sloane, "Some Doubly Exponential Sequences", The Fibonacci Quarterly 11 (1973).*

**A quarter of an hour.** The exponent as a new name for a number is called its logarithm. One has to say of which number the powers are taken. In this tale it was 2, and for Briggs it was 10. John Napier published a table of logarithms in 1614. In the next summer Henry Briggs travelled for days from London to Edinburgh to see him. When they stood face to face, it is told, they admired each other for almost a quarter of an hour before one of them spoke. Afterwards Briggs calculated for years. His book of 1624 has the logarithms of 30 000 numbers with 14 digits behind the point.

*Source: J. J. O'Connor and E. F. Robertson, "Henry Briggs", MacTutor History of Mathematics.*
