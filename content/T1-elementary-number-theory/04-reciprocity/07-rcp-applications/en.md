---
title: Which Primes Come to This Door
form: 2
quote: "I asked for a chair for Eleven. That is not the same as asking for eleven chairs, as I now know."
by: "Oliver, carrying chairs back to the kitchen"
---

In the wall behind Quennadom's house there is a door, and over the door is written $n^2+1$. The bell strikes once a minute. At the first stroke she takes $1$ for $n$, at the second stroke $2$, and so on without end. Each time she calculates the number and opens to all primes that divide it. At the third stroke that is $10$, and so $2$ and $5$ come in. Then she writes their names in a book and shuts the door again.

Oliver had always been fond of the number $11$, and he wanted to see it arrive. He asked for a chair for Eleven. In a fog one does not hear every word, and Quennadom put out eleven chairs. He put a cake on one of them and waited beside it. That was in the morning. Now it was afternoon, she was at the four hundredth stroke, and Eleven had not come.

Was it late, or would it never come? And who was keeping it away?

![Figure 1. The door behind Quennadom's house. The cake is for Eleven.](figs/01-en.svg)

::: {.verse}
**A Cake for Eleven**

| Eleven chairs stand by the door,
|   a cake is on one seat.
| The one it is intended for
|   has not come in to eat.
|
| Thirteen has come, and Five, and Two,
|   and Seventeen was here.
| They would have liked a bite or two.
|   He did not let them near.
|
| The sun goes down behind the hill.
|   He tells them all to wait.
| The cat sits very full and still.
|   There's nothing on the plate.
:::

## The visitors' book

Alice asked to see the book. It begins like this:

| Stroke $n$ | $n^2+1$ | Who comes in |
|:---:|:---:|:---|
| 1 | 2 | 2 |
| 2 | 5 | 5 |
| 3 | 10 | 2, 5 |
| 4 | 17 | 17 |
| 5 | 26 | 2, 13 |
| 6 | 37 | 37 |
| 7 | 50 | 2, 5 |
| 8 | 65 | 5, 13 |
| 9 | 82 | 2, 41 |
| 10 | 101 | 101 |
| 11 | 122 | 2, 61 |

On this page there is no $3$, no $7$, no $11$, no $19$ and no $23$. But $53$ is not there either, and it does come, at stroke $23$, because $23^2+1=530=10\cdot53$. Oliver found this encouraging. The strokes go on for ever. Surely each prime must come some day.

Alice looked at the back of the house, where the dial with eleven marks lay. Whether $11$ divides $n^2+1$ is a question for this dial. The number must stop at $0$ there. And where it stops depends only on the place of $n$. At stroke $12$ the number $n$ stands at mark $1$ again, and everything is as it was at stroke $1$. So eleven strokes show all there is to see. For the places $0$ to $10$ the values $n^2+1$ stop at

$$1,\;2,\;5,\;10,\;6,\;4,\;4,\;6,\;10,\;5,\;2.$$

There is no $0$ among them, and so Eleven will never come. Oliver could have gone home at the eleventh stroke.

![Figure 2. Where the values stop on two dials. On the dial of 13 they reach the mark 0, in orange. On the dial of 11 it stays empty.](figs/02-en.svg)

## Nobody at the door

"But I send nobody away," said Quennadom. That is true. The prime $p$ divides $n^2+1$ if $n^2$ stops at the mark just before $0$, and that is $-1$. So $p$ comes if $-1$ is a square on its own dial, and otherwise it does not.

We have known the rule for $-1$ since the first day. Euler's test says that a number to the power $\frac{p-1}2$ stops at $1$ on the dial of $p$ if it is a square there, and at $-1$ if not. For $-1$ this power is $1$ if the exponent is even. So an odd prime comes if it leaves $1$ when it is divided by $4$, and it stays away if it leaves $3$. The primes $5$, $13$, $17$, $29$, $37$, $41$ and $53$ come, each of them at the latest at stroke $p-1$. And $3$, $7$, $11$, $19$ and $23$ never come.

## A second door

Beside the first door there was a smaller one, with ivy on it. Quennadom pulled the ivy away. Over it stood $n^2+n+1$.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $n^2+n+1$ | 3 | 7 | 13 | 21 | 31 | 43 | 57 | 73 | 91 | 111 |
| who comes | 3 | 7 | 13 | 3, 7 | 31 | 43 | 3, 19 | 73 | 7, 13 | 3, 37 |

Here $7$ comes, and it never comes to the first door. But $5$ is missing. What makes the rule hard to see is the $n$ in the middle. If there were only a square and a number, as before, one could ask a dial.

So let us make a square. Take $n=2$ and draw the seven little squares of $n^2+n+1$: a rectangle of two by three, and one more. Now take this four times. Four rectangles of two by three can be laid round an empty middle, and one of the four single ones fits exactly into the middle. This gives a square of five by five, and three single ones are left. Indeed $4\cdot7=25+3$. For each $n$ it goes in the same way, and the side is then $2n+1$:

$$4\,(n^2+n+1)=(2n+1)^2+3.$$

![Figure 3. Four times seven little squares: a square of five by five, and three left over.](figs/03-en.svg)

An odd prime does not divide $4$. So it divides $n^2+n+1$ if it divides the right side, and for this $(2n+1)^2$ must stop at $-3$. Every place on a dial with an odd number of marks can be written as $2n+1$. On the dial of $7$, for example, the place $4$ is also the place of $11$, and $11=2\cdot5+1$. So $p$ comes if $-3$ is a square on the dial of $p$, or if $p$ is $3$ itself. The number $2$ never comes, because $n^2+n+1$ is always odd.

Now we have one question on infinitely many dials, and for this we have the law. The question about $-3$ has two parts, one for $-1$ and one for $3$, and their signs are multiplied. The Legendre symbol $\left(\frac ap\right)$, which is not a fraction, is $1$ for a square and $-1$ for a number that is none.

| $p$ | $\left(\frac{-1}p\right)$ | $\left(\frac3p\right)$ | $\left(\frac{-3}p\right)$ | $p$ divided by $3$ leaves |
|:---:|:---:|:---:|:---:|:---:|
| 5 | $1$ | $-1$ | $-1$ | 2 |
| 7 | $-1$ | $-1$ | $1$ | 1 |
| 11 | $-1$ | $1$ | $-1$ | 2 |
| 13 | $1$ | $1$ | $1$ | 1 |
| 17 | $1$ | $-1$ | $-1$ | 2 |
| 19 | $-1$ | $-1$ | $1$ | 1 |

The first two columns of signs look disorderly, but the third agrees with the last column. The reason is this. When we swap $3$ and $p$, the sign changes exactly if $p$ leaves $3$ when it is divided by $4$, because $3$ itself leaves $3$. But for those $p$ the sign of $-1$ is a minus as well. The two minus signs cancel, and what is left is

$$\left(\frac{-3}p\right)=\left(\frac p3\right).$$

On the dial with three marks there is one square, and it is $1$. So $3$ comes to the second door, and so do all primes that leave $1$ when they are divided by $3$. The others never come.

![Figure 4. All primes on one dial with three marks. Those at 1 come to the second door.](figs/04-en.svg)

It is like this for all formulas $n^2-a$. For each $a$ there is one single dial, with four times as many marks as $a$ is large, on which one can read who comes. We take this on trust. For $n^2-2$ we know it already: the dial has eight marks, and the odd guests stand at $1$ and at $7$.

## What a guest list is good for

Are there infinitely many primes that leave $1$ when they are divided by $3$? Suppose somebody knows only one of them, the $7$. We go to the second door at stroke $3\cdot7=21$. There the number is $21\cdot21+21+1=463$. This is a multiple of $21$ and one more, so neither $3$ nor $7$ divides it. But some prime comes in, and each guest of this door except $3$ is of the kind we are looking for. So there is a new one. Here it is $463$ itself.

It is the same with every list. Multiply all its primes, call the product $P$, and go to stroke $3P$. The number $(3P)^2+3P+1$ is a multiple of $3P$ and one more. So whoever comes in is not $3$ and is not on the list, and yet it is of this kind. No list is complete. For $7$ and $13$ one goes to stroke $273$, and there come $19$, $31$ and $127$.

The law can also show that a number is not prime. Fermat thought that $2^2+1$, $2^4+1$, $2^8+1$, $2^{16}+1$ and so on, with the exponent doubled each time, are all prime. The next one is $N=2^{32}+1=4\,294\,967\,297$. It leaves $1$ when it is divided by $4$, and $2$ when it is divided by $3$. So if $N$ is prime, the law says that $3$ is no square on its dial. Then by Euler's test $3$ to the power $2^{31}$ stops at $-1$. One gets this power by squaring $31$ times, and it stops at $10\,324\,303$. So $N$ is not prime, and we know it without a single factor.

## A door without a dial

At the very end of the wall Oliver found a third door, and over it stood $n^3-2$. He looked for the dial.

All primes that leave $2$ when they are divided by $3$ come there. Of those that leave $1$, up to $160$, there come $31$, $43$, $109$, $127$ and $157$. But $7$, $13$, $19$, $37$ and eight others do not. He tried a dial with thirty-six marks. There $7$ and $43$ stand at the same mark, and only $43$ comes.

![Figure 5. The primes up to 160 that leave 1 when they are divided by 3. Blue ones come to the third door, the others never do.](figs/05-en.svg)

Professor Abel said that he could stop. It has been proved that there is no such dial, however many marks one allows. We must take this on trust. There is a rule, but it is of another kind: of the primes in the picture, those come that can be written as $a^2+27b^2$, such as $31=4+27$ and $43=16+27$. Gauss knew it. Why it is so, and what stands in place of the dial, fills thick books, and the law of the two hills is their first page.

## The road so far

![Figure 6. The road so far.](figs/06-en.svg)

::: {.verse}
**Who Comes In**

| A square and one is on the door.
|   Who will come in today?
| Divide the visitor by four:
|   the threes must stay away.
|
| You ask the dial of a prime,
|   you swap the numbers round,
| and what would take you endless time
|   on half a page is found.
|
| But put a cube where stood a square:
|   no dial tells you more.
| The guests still come from everywhere.
|   Who keeps them from the door?
:::

In the evening the fog came up, and Oliver began to carry in the chairs. On the last one somebody was sitting. He had a rope over his shoulder and a pear in his hand, and he said that he had only come to look at the bell rope, which must be worn out after eleven years.

Quennadom looked at him for some time. Seven never came to her door, she said, and Eleven never came either. Both leave three when they are divided by four. Pirrakarr nodded. He had worked it out in the spring.

"Good morning," he said. It was a quarter past eight in the evening, but they had a good many to catch up on.

They agreed about one more thing on the same evening. Nobody should believe in the field and the bell because two old people told him to. So can one do it all again at a kitchen table, with a plate, a thread and a handful of beans?

## The mathematical secret

> **The first door:** an odd prime $p$ divides $n^2+1$ for some integer $n$ if and only if $p\equiv1\pmod4$.
>
> **With a two:** an odd prime $p$ divides $n^2-2$ for some $n$ if and only if $p\equiv1$ or $p\equiv7\pmod8$.
>
> **The second door:** an odd prime $p$ divides $n^2+n+1$ for some $n$ if and only if $p=3$ or $p\equiv1\pmod3$. The reason is
> $$4(n^2+n+1)=(2n+1)^2+3\quad\text{and}\quad\left(\frac{-3}p\right)=\left(\frac p3\right)\text{ for }p>3.$$
>
> **Pépin's test:** if $F=2^{2^m}+1$ with $m\ge1$ is prime, then $3^{\frac{F-1}2}\equiv-1\pmod F$.

The sign $\equiv$ with $\pmod4$ says that both sides stop at the same mark on the dial with four marks. "If and only if" means that these primes come and that no others do. In $2^{2^m}$ the $2^m$ is the exponent, so $m=3$ gives $2^8+1=257$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Try one round only | Eleven strokes for Eleven | Tells late from never |
| A divisor is a stop at $0$ | $-1$ is a square, or it is not | Turns dividing into a question about squares |
| Make a square | Four times seven is five by five and three | Gets rid of the $n$ in the middle |
| Ask about $-3$ and swap | One dial with three marks | Answers for infinitely many primes at once |
| Go to stroke $3P$ | A new guest comes | There are infinitely many primes with remainder $1$ after division by $3$ |
| A power of $3$ | $10\,324\,303$ instead of $-1$ | Shows that $4\,294\,967\,297$ is not prime |

## Think about it

1. Does $73$ come to the first door, and to the second one? Find out without calculating a value. Then find a stroke for the second door in the table.
2. The number $2$ comes to the first door at every second stroke, and to the second door never. Why?
3. A fourth door has the formula $n^2+n-1$. Multiply by four again. Which primes come, and which dial knows it?

::: {.answers}
**Answers.** 1. It leaves $1$ when it is divided by $4$, and also when it is divided by $3$, so it comes to both. At the second door it stands at stroke $8$. At the first door it comes at stroke $27$, since $27^2+1=730$. 2. If $n$ is odd, then $n^2$ is odd and $n^2+1$ is even. But $n^2+n=n(n+1)$ is always even, because one of two neighbours is even, so $n^2+n+1$ is odd. 3. $4(n^2+n-1)=(2n+1)^2-5$, so $5$ must be a square on the dial of $p$, or $p$ is $5$. Since $5$ leaves $1$ when it is divided by $4$, one may swap without a change. The dial with five marks knows it: $5$ comes, and all primes at $1$ and at $4$. The values $1$, $5$, $11$, $19$, $29$, $41$, $55$ fit.
:::

## History notes

**Forty-nine years without a name.** In 1729 Goldbach asked Euler whether he knew Fermat's opinion that all numbers $2^{2^m}+1$ are prime. By 1732 at the latest Euler had found that $641$ divides $2^{32}+1$. For larger ones a power of $3$ is often easier to get than a factor. In 1961 Hurwitz and Selfridge calculated it for $2^{2^{14}}+1$, a number with almost five thousand digits. It did not stop at $-1$, and so the number was not prime, and at least two guests had to be there. The first of them was seen on 3 February 2010, forty-nine years later.

*Source: MacTutor History of Mathematics, "Leonhard Euler", and W. Keller, "Prime factors of Fermat numbers and complete factoring status", prothsearch.com, opened on 31 December 2026.*
