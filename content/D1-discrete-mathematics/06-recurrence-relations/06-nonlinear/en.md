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

That makes 2, 4, 16, 256. On page 3 the paver ran out of ink. Before he bought more, he wanted to know what was still to come. For that one had tricks now.

## Three tricks that fail

Oliver guessed a power. With the powers of $r$ one always multiplies by the same number to get from one place to the next. But here one multiplies by 2, then by 4, then by 16, that is, each time by the number that one already has. No $r$ can keep up with that.

Then he wanted to mix. In the painter's cellar there was a bucket of orange, and with three colours the cover has 3 paths, page 1 has 9, and page 2 has 81. This row keeps the same rule. So he added the two rows place by place, as he had done since the painted stones, and got 5, 13 and 97. But the rule asks for the square, and $5^2$ is 25 and not 13. The square of a sum is more than the sum of the squares. Here $2\cdot2\cdot3=12$ are missing. Mixing had worked because the earlier numbers were only multiplied by fixed numbers and added. A rule that squares does something else.

And there was no extra that one could have taken away.

Alice did not look for a fourth trick. She counted something else. The paver counts paths, but a path has stones, and their number is 1 on the cover, then 2, 4, 8, 16. It only doubles. For a doubling one does not need a trick at all, since page $n$ has paths with $2^n$ stones. And with each stone one has two choices, so with $k$ stones there are $2^k$ paths. Put together, that is

$$a_n=2^{2^n}.$$

One reads it from the top. First work out $2^n$, which is the number of stones, and then 2 to that power.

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

The paver gave up drawing. But he did not give up the book. If he could not show the paths, he could at least show how many they were, and he wished to do it in chalk on the wall of his yard, with ten centimetres for each digit. The wall was twenty-five metres long, and that was plenty. The number for page 5 took up one metre.

Oliver did the multiplying. For page 8 there were 78 digits, and for page 9 there were 155. The last multiplication took him two days, and he does not like to be asked about it. It gave a number of 309 digits. The paver wrote from Saturday noon until it got dark, with his back to the street and one step to the right after each third digit. When he looked up, he was standing in front of the painter's kitchen. The last 59 digits were on the house next door, straight across a window and the front door, and the painter had already begun to colour them in.

![Figure 3. The numbers for the pages 8 to 11, in chalk, with ten centimetres for each digit. The wall ends after 25 metres.](figs/03-en.svg)

::: {.verse}
**The Guest from the Cover**

| There sat a two upon a book,
|     As quiet as a mouse.
| It squared itself ten times, and look,
|     It's on the painter's house.

| It covers every window pane,
|     And half the wall, and more.
| Please do not let it square again.
|     The baker lives next door.
:::

## Two more new names

The painter had a row of his own. He could not throw paint away, but he could stretch it. In his bucket there had been a litre of pure orange, and every evening he poured in a litre of water. He kept a book about it, in which he wrote the strength, that is, the litres of pure paint in one litre of the mixture. His rule was that one has to divide the strength by one more than itself:

$$x_{n+1}=\frac{x_n}{1+x_n},\qquad x_0=1.$$

This looked bad, and nobody wanted to guess a power for it. But Alice asked what was in the bucket. All the time there is one litre of paint in it. If the strength is $x$, the bucket therefore holds $\frac1x$ litres, and of these there is simply one more every evening. So one turns the numbers upside down.

| Evening | Strength | Litres in the bucket |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | $\frac12$ | 2 |
| 2 | $\frac13$ | 3 |
| 3 | $\frac14$ | 4 |

After $n$ evenings the strength is $\frac1{n+1}$. After thirty evenings it is $\frac1{31}$, and that was the colour in which the digits on his house were being filled in.

![Figure 4. The bucket on four evenings. The paint stays one litre, and only the water grows.](figs/04-en.svg)

The paver had such a rule too. He had sixteen sample stones with numbers on their backs, and they had fallen down in disorder. He sorts in his own way. If two rows are in order already, he joins them. He always lifts the smaller one of the two front stones and puts it at the end of the new row. So each stone is lifted once. To sort $n$ stones, he sorts one half, then the other, and then he joins them. If $M(n)$ is the number of times that he lifts a stone, then

$$M(n)=2M\bigl(\tfrac n2\bigr)+n,\qquad M(1)=0.$$

Here one goes from the half to the whole, and none of the old tricks fits. Now count for one single stone. It is lifted once when it comes into a row of two, once for a row of four, once for eight and once for sixteen. That makes four times, and it is the same for each stone. So sixteen stones need $16\cdot4=64$ lifts. In general a row of $n=2^k$ stones needs $k\cdot2^k$. (If $n$ is not a power of 2, the halves do not always come out even, and one has to look more closely.)

![Figure 5. Eight stones are put in order. In each round every stone is lifted once, and there are three rounds.](figs/05-en.svg)

## One more

By now they all believed that there is always a new name. Then the stone cutter leaned over the wall. She had slabs of 1, 2, 4, 8 and 16 metres. In her shop a slab either stays whole, or it is cut in the middle, and then each half has the same choice again. How many ways are there for each slab?

If the half has $b$ ways, then the two halves together have $b\cdot b$. In addition there is the slab that nobody has cut:

$$b_{n+1}=b_n^2+1,\qquad b_0=1.$$

That is 1, 2, 5, 26, 677. There is only a 1 more than in the paver's rule. They counted stones, but one slab may give few stones or many. They turned the numbers upside down. They looked for the power of 2 in them, and 5 is not one. Alice tried until the evening. The paver was looking at the orange number on the painter's house, and at last he said what a tradesman does not like to say. He did not know any trick for this one. Professor Abel nodded. He did not know one either.

But they were not left with nothing. Each number is at least the square of the one before, so it grows at least as fast as the catalogue. And it does not grow much faster. If $b+1$ is at most $a$, then the next number with 1 added is $b^2+2$, and that is at most $(b+1)^2$, because $2b$ is at least 1. So it is at most $a^2$. On the cover this is right, because $1+1=2$, and therefore it goes on for ever. On the other side, $b_1$ is 2, just like the cover. So the slab always lies between two pages that follow each other.

| $n$ | Page $n-1$ | Ways for the slab, $b_n$ | Page $n$ |
|---:|---:|---:|---:|
| 1 | 2 | 2 | 4 |
| 2 | 4 | 5 | 16 |
| 3 | 16 | 26 | 256 |
| 4 | 256 | 677 | 65 536 |
| 5 | 65 536 | 458 330 | 4 294 967 296 |

![Figure 6. The five ways for a slab of four metres: whole, or in halves, and each half has two ways.](figs/06-en.svg)

If one needs the number itself, one climbs. And with such a rule one is soon there: after five steps one is already at 458 330. The paver wiped the wall, his own part of it, and in the place of the number he wrote for his customers: *Paths of all kinds. We count while you wait.*

## The road so far

![Figure 7. From a cover with two paths to a rule without a trick.](figs/07-en.svg)

::: {.verse}
**Another Name**

| A rule may square, a rule may split,
|     And mixing lets you down.
| Then ask what else is meant by it
|     And count another noun.

| Not paths, but stones: they only double.
|     Not strength, but what's to pour.
| Not all the lifts, which gave us trouble:
|     One stone, and one lift more.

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

**A quarter of an hour.** The exponent as a new name for a number is called its logarithm. John Napier published a table of logarithms in 1614. In the next summer Henry Briggs travelled for days from London to Edinburgh to see him. When they stood face to face, it is told, they admired each other for almost a quarter of an hour before one of them spoke. Afterwards Briggs calculated for years. His book of 1624 has the logarithms of 30 000 numbers with 14 digits behind the point.

*Source: J. J. O'Connor and E. F. Robertson, "Henry Briggs", MacTutor History of Mathematics.*
