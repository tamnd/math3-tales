---
title: Two Books, One Product
form: 2
quote: "I have a page for every number, and one opinion."
by: "The book of ones, on the top shelf"
---

The key of the book room was as long as a trout, and the registrar carried it in front of her on a cushion. Alice had asked where the books came from, and for eleven years nobody at the Office of Divisors had asked about anything except the way out.

Behind the scales the door opened. There were shelves up to the ceiling, and a smell of glue. In every book stood the answers of one counter, and the answer for the number $n$ stood on page $n$. The fat book of the second counter was still where they had seen it go in, between two thin neighbours. On page 12 it said 28, because the divisors of 12 add up to 28.

![Figure 1. The book room. On each spine is the sign of the counter. The fat book of the sums stands between two thin ones.](figs/01-en.svg)

The neighbour on the left was the book $\mathrm{id}$, which gives each number back to itself, so that on page 12 there is a 12. The one on the right was the book $1$. It has a 1 on every page, and one can read it through without getting excited. No counter keeps such books, because anybody can fill them without opening a suitcase. On the back of the fat one somebody had written with a pencil: *left with right*.

"What does that mean?" whispered Alice.

"That it was mixed from these two," whispered the registrar. "Many of our books can be mixed from thin ones."

## How to mix two books

Oliver opened both neighbours at page 12 and multiplied, because that was what the scissors had taught him. Twelve times one is 12. The fat book said 28. He tried it with plus and got 13.

Here one does not ask only the number itself, one asks its divisors. The registrar cut a strip of paper, wrote the divisors of 12 on it from the smallest to the largest, and folded it in the middle.

![Figure 2. The strip of 12, folded. The two numbers that lie on each other have the product 12. At the strip of 9 the fold goes through the 3.](figs/02-en.svg)

Now the 1 lay on the 12, the 2 on the 6, and the 3 on the 4. Each time the product is 12. If $d$ divides 12, then $12/d$ is a divisor as well, and the larger the one, the smaller the other. Call the two numbers partners. If the number is a square, there is a divisor in the middle that is its own partner, like the 3 of 9.

The partners tell you which pages to open. Open the first book at a divisor $d$ and the second at its partner $12/d$, and multiply what you find there. Do this for every divisor. There are six divisors, so there are six products: the pair of 2 and 6 is read once with 2 on the left, and once with 6 on the left. Add up the six products. The sum goes on page 12 of the new book.

![Figure 3. Page 12 of the new book. Each column is one divisor d. The products in the bottom row are added.](figs/03-en.svg)

The sum is 28. The left book brings the divisors themselves. The right book says 1 each time, which means no more than "this one may join in". So what comes out is the sum of the divisors, on this page and on each other one.

This way of mixing is called the **Dirichlet convolution**, after a mathematician. Convolution is an old word for folding. One writes it with a star:

$$(f*g)(n)=\sum_{d\mid n}f(d)\cdot g\!\left(\frac nd\right)$$

The big sign is the Greek S for "sum". Below it stands what the sum runs through, here all $d$ that divide $n$. The star is not a times sign. $f\cdot g$ would be Oliver's first try, page 12 times page 12.

## Books that were made of others

There was a table in the room, with a lamp and a pot of glue. Oliver now mixed whatever he could reach. With the book of ones on the right he only had to add up.

| First book | Its answers for 1, 2, 3, 4, 6, 12 | Mixed with $1$, page 12 | The same as |
|---|---|---:|---|
| $1$ | 1, 1, 1, 1, 1, 1 | 6 | $\tau$, how many divisors |
| $\mathrm{id}$ | 1, 2, 3, 4, 6, 12 | 28 | $\sigma$, the sum of the divisors |
| $\varphi$ | 1, 1, 2, 2, 2, 4 | 12 | $\mathrm{id}$, the number itself |

The first row is counting: a 1 for each divisor. The third row is the one from the tiled rectangle, where the strangers of all divisors of a number made the number again.

## Turned round and put in brackets

Must one be careful which book is on the left? Turn the strip round. Now the 12 lies on the 1. They are still the same partners, and each pair is read there and back anyway, so the six products are the same. So $f*g=g*f$.

With three books there is a second question. One can mix the first two and then add the third, or begin with the last two. Alice tried page 6. There a product of three numbers appears for each way to write $6=a\cdot b\cdot c$, with $a$ for the first book, $b$ for the second and $c$ for the third.

![Figure 4. The nine ways to write 6 as a product of three numbers. On the left they lie in heaps with the same a · b, on the right in heaps with the same b · c.](figs/04-en.svg)

If you begin with the first two books, you make heaps with the same $a\cdot b$. If you begin with the last two, you make heaps with the same $b\cdot c$. But they are the same nine cards both times, and in the end all heaps are thrown together. So the brackets may stand where they like: $(f*g)*h=f*(g*h)$.

What is this good for? Alice mixed the book $\varphi$ with the book $\tau$. On page 12 she had to add $6+4+6+4+4+4$, and she got 28. That is the number in the fat book. Is $\varphi*\tau$ the same as $\sigma$? She could have mixed page after page without ever being sure of the next one. Instead she looked at the two books. The book $\tau$ is itself a mixture, $1*1$. So

$$\varphi*\tau=\varphi*(1*1)=(\varphi*1)*1=\mathrm{id}*1=\sigma.$$

One line, and it holds for all pages, also for those that nobody has ever opened. Whole books can be moved about here like numbers in a product.

## An hour with a thin book

Oliver had found one more thin book. It is called $\varepsilon$, with the Greek e. On page 1 there is a 1, and on all other pages there is a 0. He took it for a book that somebody had not finished. Out of pity he mixed it with the fat one.

::: {.verse}
**An Hour with a Thin Book**

| He took the fat book from the shelf
|     And mixed it with the thin.
| He multiplied till half past four
|     And put the answers in.
|
| Page six said twelve, as twelve it was.
|     Page seven still said eight.
| He turned the new book upside down
|     And shook it. It was late.
|
| "An hour of work," he said, "and look,
|     It's just the book I had!"
| "Then it was done without a fault,"
|     She whispered, "and I'm glad."
:::

![Figure 5. Page 6 of the mixture with ε. The 0s delete everything except the last column, where the partner is 1.](figs/05-en.svg)

Why does nothing change? The book $\varepsilon$ has something to say only on page 1. The partner of $d$ is 1 only if $d$ is the number itself, and so just the page itself is left over. For the mixing, $\varepsilon$ is what 1 is for multiplication: $f*\varepsilon=f$. It is the sign for "nothing has happened".

## The way back

A drop of ink in a glass of water does not come out again. If somebody has mixed a book $f$ with the book of ones, so that only sums are left, is $f$ lost?

Suppose there were a book $g$ that cancels the ones, so that $1*g=\varepsilon$. Then the brackets would do the rest:

$$(f*1)*g=f*(1*g)=f*\varepsilon=f$$

So one needs a single undoing book, and it works for every $f$. Is there such a book? Alice took an empty one and a pencil. When it is mixed with $1$, page $n$ is the sum of all $g(d)$ for the divisors $d$ of $n$. It has to be 1 on page 1, and 0 after that.

Page 1 has only the divisor 1, so $g(1)=1$. On page 2 we need $g(1)+g(2)=0$, so $g(2)=-1$. Page 3 goes the same way. On page 4 we need $g(1)+g(2)+g(4)=0$. The first two already cancel, and so $g(4)=0$.

![Figure 6. How the undoing book is filled in. In row n stand the values at the divisors of n, and together they must make the number on the right. The orange cell is the only one that is new.](figs/06-en.svg)

In each row only one cell is new, the last one. All other divisors are smaller, and so they have had their turn. The new cell must be whatever is still missing. In this way one can fill the whole book, with no choice on any page. So the undoing book exists, and there is only one.

What if there is another book $f$ in the place of the ones? Then on each page the unknown $g(n)$ is multiplied by $f(1)$, and one has to divide by $f(1)$. That works if $f(1)$ is 3 or $-5$. It does not work if it is $0$. Then the mixture has a 0 on page 1 whatever one does, and never the 1 that is needed. The small bell of the fourth counter rings $0$ times for the number 1, so there is no undoing book for $\omega$.

## Prime powers are enough

The second and the third counter are multiplicative: one may cut the suitcase between strangers and multiply the answers. If two books have this property, their mixture has it too. Look once more at page 12 of the fat book, and cut 12 into 4 and 3. Each divisor of 12 is a divisor of 4 times a divisor of 3, so the six products can be written in a rectangle:

| | from 4: 1 | from 4: 2 | from 4: 4 | Sum |
|---|---:|---:|---:|---:|
| from 3: 1 | 1 | 2 | 4 | 7 |
| from 3: 3 | 3 | 6 | 12 | 21 |

The sum of all six is $(1+2+4)\cdot(1+3)=7\cdot4$, page 4 times page 3. So to compare two multiplicative books, one needs to look at the prime powers only.

If one of the books is not multiplicative, this fails. The book $\omega$ of the small bell has a 1 on page 2, 3, 4, 5, 7, 8, 9, on each prime power, and so has the book of ones. But on page 6 the bell rings twice. The two books agree on all prime powers, and still they are different.

## The road so far

![Figure 7. From a strip of paper to a book that undoes the mixing.](figs/07-en.svg)

The registrar pinned the recipe to the inside of the door:

::: {.verse}
**To Mix Two Books**

| Write down the divisors from smallest to great,
| And fold the strip over, so each finds its mate.
| The one meets the twelve, and the two meets the six,
| And three meets with four, and that's all you can mix.
|
| Then read in both books what the partners have said,
| And multiply that, with a pen or your head,
| And add up the lot, going there and then back,
| And put the new volume up there on the rack.
|
| But if you should want an undoing one too,
| Look first at page one. If a nought looks at you,
| Then put down your pencil and go home to tea,
| For nought times a number is nought, you'll agree.
:::

The lamp was put out. Alice had copied the first six pages of the undoing book on a slip of paper and laid it as a bookmark into the book that Oliver had mixed. On the way to the door she looked at it once more. Where have we seen 1, $-1$, $-1$, 0, $-1$, 1?

## The mathematical secret

> **Definition.** The **Dirichlet convolution** of two arithmetic functions $f$ and $g$ is
>
> $$(f*g)(n)=\sum_{d\mid n}f(d)\,g(n/d)=\sum_{de=n}f(d)\,g(e).$$
>
> **Rules.** $f*g=g*f$, $(f*g)*h=f*(g*h)$, $f*\varepsilon=f$ and $f*(g+h)=f*g+f*h$.
>
> **Theorem.** There is a function $f^{-1}$ with $f*f^{-1}=\varepsilon$ if and only if $f(1)\neq0$. Then there is only one: $f^{-1}(1)=1/f(1)$, and for $n>1$
>
> $$f^{-1}(n)=-\frac1{f(1)}\sum_{d\mid n,\ d>1}f(d)\,f^{-1}(n/d).$$
>
> **Theorem.** If $f$ and $g$ are multiplicative, then so are $f*g$ and $f^{-1}$.
>
> **Examples.** $\tau=1*1$, $\ \sigma=\mathrm{id}*1$, $\ \mathrm{id}=\varphi*1$.

How to read the signs: $d\mid n$ means "$d$ divides $n$", and the second sum runs through all pairs of positive integers $d$, $e$ with the product $n$. $f^{-1}$, "f inverse", is the undoing book. It is not $1/f$. The last formula is Alice's work with the empty book: everything that is known already goes to the other side, and then one divides by $f(1)$. The rule with $g+h$ says that it does not matter if one adds two books page by page before the mixing or afterwards.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Convolution $f*g$ | A folded strip of divisors | Make a new function from two old ones |
| $\tau$, $\sigma$, $\mathrm{id}$ as mixtures | A fat book between two thin ones | See what they are made of |
| Order and brackets are free | Nine cards in different heaps | Prove one line for all pages |
| $\varepsilon$ changes nothing | An hour of work for a copy | Know what "undone" means |
| Inverse, if $f(1)\neq0$ | One new cell in each row | Get back what was summed up |
| Mixtures of multiplicative functions | Divisors of 4 and of 3 in a rectangle | Check prime powers only |

## Think about it

1. Mix the book $\mathrm{id}$ with itself. What is on page 12? What is on page $n$?
2. Which of the books $\varphi$, $\mu$, $\omega$ have an undoing book?
3. Mix the book $\tau$ with the undoing book $g$ of the ones. Which book do you get? Find it without any page, and then check page 4.
4. The book $\lambda$ says 1 if there is an even number of blocks in the suitcase, equal ones included, and $-1$ if the number is odd. Mix it with the book of ones and find the pages 1 to 10. What does the new book tell you? Test your idea on the pages $p$, $p^2$, $p^3$ and $p^4$ of a prime $p$.

::: {.answers}
**Answers.** 1. Each product is $d\cdot(12/d)=12$, and there are six of them, so 72. On page $n$ there is $n\cdot\tau(n)$. 2. $\varphi(1)=1$ and $\mu(1)=1$, so these two have one. $\omega(1)=0$, so $\omega$ has none. 3. $\tau*g=(1*1)*g=1*(1*g)=1*\varepsilon=1$, the book of ones. Page 4: $\tau(4)\cdot g(1)+\tau(2)\cdot g(2)+\tau(1)\cdot g(4)=3-2+0=1$. 4. The pages are 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, so it seems to say 1 to squares and 0 to all others. On $p^k$ the sum is $1-1+1-1+\ldots$, which is 1 for an even $k$ and 0 for an odd one. Both books are multiplicative, so this proves it for all pages.
:::

## History notes

**No good English word.** Such mixing also exists for curves and for chances. In 1906 David Hilbert used the German word *Faltung* for it, which means folding. English had trouble with that. In 1932 Aurel Wintner wrote "folding expression". In 1933 Norbert Wiener kept the German word in his book and explained that "there is no good English word". There was one, rare and rather formal, and Wintner used it a year later: convolution. It has stayed.

*Source: John Aldrich, "Convolution", in Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics", MacTutor.*
