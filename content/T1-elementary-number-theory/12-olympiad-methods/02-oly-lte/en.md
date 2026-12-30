---
title: How Deep the Three Sits
form: 2
quote: "It is a large number, but I have made a start. I have sharpened the chalk."
by: "Karrdom, the rope maker, on the second landing"
---

On the second landing a number ran along the wall. It had 220 digits and went round the landing four times, and where it ended there was a door with a large key in it. Beside the key somebody had written in the same paint: *I am* $2^{729}+1$. *Turn the key once for each three in me. If you turn it too often or too seldom, I begin again.*

In front of the wall stood Karrdom the rope maker, on a coil of rope, so that he could reach the upper rows. He was broad and slow and wore a belt with eleven knots. He had been at it since the spring. He divided the number by three with a piece of chalk, on one strip of paper after another, and for each division that came out he tied a knot in a cord. The cord had three knots. In August the cat had slept on a digit, and he had had to start again.

Oliver was quicker. He walked once round the landing, counted every digit 3 that he could see, and turned the key 25 times. Something behind the door coughed, and the key sprang back.

What is a three *in* a number, if it is not a 3 on the wall? And must one divide a giant to find it?

![Figure 1. The whole number on the second landing. The digits 3 are printed in bold and in orange, but they are not the threes that the door means.](figs/01-en.svg)

## Knots in a rope

Karrdom showed what he meant with a rope of 513 metres. It can be cut into three equal pieces of 171 metres. Such a piece can be cut in three again, which gives 57 metres, and that again, which gives 19. Now it is over. In whole metres 19 cannot be cut in three.

![Figure 2. A rope of 513 metres can be cut in three equal parts three times. The last piece is 19 metres long.](figs/02-en.svg)

So there are three threes in 513, for $513=3\cdot3\cdot3\cdot19$. This is a depth: we go down from 513 step by step, and count the steps until the three finds no more ground. We write $v_3(513)=3$, and read it as "the depth of 3 in 513". For 20 the depth is 0, and for 6 it is 1. The digits have nothing to say in this. There is a 3 in the 513 that one can see, and it tells us nothing at all.

A giant such as $2^{729}+1$ has small sisters, so Alice asked them first. If the exponent $n$ is even, there is never a three in $2^n+1$. We saw on the dial of 3 that an even number of doublings leads back to 1, so one more makes 2, and 2 is not a multiple of 3. With the odd exponents it is different.

| Exponent $n$ | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $2^n+1$ | 3 | 9 | 33 | 129 | 513 | 2,049 | 8,193 | 32,769 |
| Threes in it | 1 | 2 | 1 | 1 | 3 | 1 | 1 | 2 |
| Threes in $n$ | 0 | 1 | 0 | 0 | 2 | 0 | 0 | 1 |

A larger number does not have more threes. There is only one in 8,193, and there are three in 513. But look at the last two rows. The upper one is always one more than the lower one, as if each number counted the threes of its exponent and added one of its own.

![Figure 3. The threes in each number of the form 2ⁿ + 1, for odd n up to 27. The lowest block is always there. Those above it are the threes of the exponent.](figs/03-en.svg)

It holds up to 27, where $2^{27}+1=134{,}217{,}729$ has four. If it holds up to 729 too, then we are done, because $729=3^6$. But a row of cases is only a row of cases. In the meantime, Alice wrote this for Karrdom's cord:

::: {.verse}
**The Long Division**

| In spring he sat down with his chalk
|     To cut it up in three.
| By June he had a single knot
|     And ninety cups of tea.
|
| In August Euclid fell asleep
|     Upon a chalky eight.
| The sum went round him, full of hope,
|     And did not come out straight.
|
| "No hurry," Karrdom told the wall.
|     "A sum is like a rope:
| You start at one end and you pull,
|     And in between you hope."
:::

## Why each step brings one three

How does one come from the exponent 3 to the exponent 9? One takes $2^3=8$ to the third power, for $8\cdot8\cdot8=2^9$. So we need to know what happens to $x+1$ when $x$ becomes $x^3$. There is an old way to split this number, and you can check it by multiplying out:

$$x^3+1=(x+1)(x^2-x+1)$$

For $x=8$ it says $513=9\cdot57$. The first bracket is the old number, $2^3+1$, with its two threes. The second bracket is what is new, and $57=3\cdot19$ brings one three. So there are three.

Why exactly one, and not two or none? Our $x+1$ is a multiple of 3. So $x$ is one less than a multiple of 3, and we can write $x=3s-1$. For $x=8$ we have $s=3$, since $8=3\cdot3-1$. Put this in the second bracket. Beside it, do the same with the 8 and the 3:

$$\begin{gathered}
x^2-x+1=(9s^2-6s+1)-(3s-1)+1\\
=9s^2-9s+3=3\,(3s^2-3s+1)
\end{gathered}$$

With $x=8$ we begin at $64-8+1=57$ and end at $3\cdot(27-9+1)=3\cdot19$. There is the new three, in front. What is behind it is $3s^2-3s$ and 1 more, and $3s^2-3s$ is a multiple of 3, whatever $s$ may be. For $s=3$ it is 18, and 1 more is 19. No second three can hide in there. So each time the exponent becomes three times as large, the depth grows by one, by exactly one.

Now the giant is a stair. The exponents 1, 3, 9, 27, 81, 243 and 729 are its steps. On the lowest one stands $2+1=3$, with one three. Six times we go up, and each time one three is added.

![Figure 4. The stair to the exponent 729. On each step the exponent becomes three times as large, and the number of threes grows by one.](figs/04-en.svg)

The key must be turned seven times. Karrdom looked at his three knots and did not say anything for a while. Then he tied four more, all at once, with the face of a man who takes off a tight pair of shoes.

## An exponent without a three

But what about 5, 7 or 13? There the exponent has no three, and the table says that nothing is added to the first one. We can see why with the exponent 5. The same way of splitting gives a longer bracket:

$$x^5+1=(x+1)(x^4-x^3+x^2-x+1)$$

On the dial of 3 our $x$ stands at $-1$, one place before $0$. So $x^2$ stands at $1$, $x^3$ at $-1$ again and $x^4$ at $1$. With the signs in the bracket, each of its five parts counts as $1$. Together they make 5, and 5 is not a multiple of 3.

![Figure 5. Each part of the second bracket leaves one pebble. With three parts the pebbles fill a heap of three. With five parts there are two left over.](figs/05-en.svg)

It is the same for each odd exponent: the bracket has as many parts as the exponent says, and each part leaves one pebble. If the exponent is not a multiple of 3, the pebbles do not make full heaps, and the bracket has no three. Each odd $n$ is made of its threes and a rest without a three. For $45=5\cdot3\cdot3$ the rest is 5. So we go up from the exponent 1 to 5, then to 15 and then to 45. We begin with the one three in $2+1$. The step with the 5 adds nothing, and each step with a 3 adds one, so $2^{45}+1$ has three threes. That is the whole rule for $2^n+1$ with an odd $n$: the threes of $n$, and one more.

## The same rule for other primes, and the trouble with two

Three is not the only prime that sits in this way. Take two numbers $a$ and $b$, and an odd prime $p$ that divides their difference, but divides neither $a$ nor $b$. Then in $a^n-b^n$ the depth of $p$ is the depth in $a-b$ plus the depth in $n$. It is called **lifting the exponent**, because the exponent lifts the depth. The proof has the same two steps: a bracket with $n$ parts, which adds nothing if $p$ does not divide $n$, and a step with exponent $p$, which adds exactly one. Our case is $a=2$ and $b=-1$. Their difference is $2-(-1)=3$, and $(-1)^n$ is $-1$ for an odd $n$.

The rule has three conditions, and each of them is needed.

| Condition | A case without it | What the rule would say | The truth |
|---|---|---|---|
| $p$ divides $a-b$ | the sevens in $2^{42}-1$ | it cannot begin, for $2-1=1$ | two sevens |
| $p$ divides neither $a$ nor $b$ | $6^3-3^3=189=27\cdot7$ | $1+1=2$ threes | three |
| $p$ is odd | the twos in $3^2-1=8$ | $1+1=2$ twos | three |

The first one can often be repaired. On the dial of 7 three doublings lead back to 1, so we begin with $2^3=8$ instead of 2. Then $2^{42}-1=8^{14}-1$. The difference $8-1$ has one seven, the exponent $14$ has one, and that makes two.

The last one is more serious. Why should two be different? For squares the splitting is $x^2-1=(x-1)(x+1)$. With $x=3$ the new bracket is $x+1=4$, and it brings two twos at once. After that the leap is over. From now on $x$ is the square of an odd number, and such a square is one more than a multiple of 4. Then $x+1$ is two more than a multiple of 4, and it has a single two. So the twos in $3^1-1$, $3^2-1$, $3^4-1$ and $3^8-1$ are 1, 3, 4 and 5.

![Figure 6. The threes in 2ⁿ + 1 go up by one at each step. The twos in 3ⁿ − 1 begin with a double step.](figs/06-en.svg)

## A riddle from Beijing

The key turned seven times and the door opened. On its inside there was a line in another hand: *Which whole numbers* $n>1$ *have a square* $n^2$ *that divides* $2^n+1$? It was set at the olympiad in Beijing in 1990. For $n=3$ it is true, because 9 divides 9. Are there more?

The first half of the work needs only what we have.

1. *The first prime.* If $n^2$ divides $2^n+1$, then $n$ divides it too. With the cat that brings a bun we saw that the first prime of such an $n$ is 3.
2. *The threes.* If there are $k$ threes in $n$, then there are $2k$ in $n^2$. In $2^n+1$ there are only $k+1$. So $2k$ is at most $k+1$, and $k=1$.

![Figure 7. The square asks for two threes for each three in n, and the number 2ⁿ + 1 offers only one for each, and one more. After k = 1 it is not enough.](figs/07-en.svg)

A single three, then, and $n=3m$ with an $m$ that has none. For $m=1$ this is the answer 3 that we know. Suppose that $m$ is more than 1, and let $q$ be its smallest prime. It is neither 2 nor 3.

1. *The walk on the dial of* $q$. After $n$ doublings it stands at $-1$, because $q$ divides $2^n+1$. After $2n=6m$ doublings it is back at 1. So the order of 2 divides $6m$.
2. *The order is small.* It is smaller than $q$, and each prime factor of $m$ is at least $q$. So the order has no prime factor in common with $m$, and it divides 6.
3. *Who can* $q$ *be?* Now six doublings lead back to 1, and $q$ divides $2^6-1=63=3\cdot3\cdot7$. It is not 3, so it is 7.
4. *The dial of 7.* There the walk visits only 1, 2 and 4. The place $-1$ is the place 6, and the walk never comes there. But step 1 says that it does.

So there is no such $q$, and $m$ is 1. The only answer is 3.

Neither the first prime nor the depth could have done this without the other.

## The road so far

![Figure 8. From the number on the wall to its depth.](figs/08-en.svg)

The stair behind the door had one step that was twice as high as the others, and Oliver found it with his knee.

::: {.verse}
**One More**

| A number ran around the wall,
|     Too long for any sheet.
| We left its digits where they were
|     And looked down at its feet.
|
| One three sat on the lowest step.
|     The exponent had six.
| We added, and we never touched
|     The paint upon the bricks.
|
| But if you ask it of the twos,
|     Then mind the lowest stair:
| It can be two steps built in one,
|     And Oliver fell there.
:::

They sat on the high step while he rubbed the knee, and listened. Above them somebody clapped in time, and many feet came down together. It was the dance school. Alice thought of the stair in the giant, on which one could go from each step to the next. That was a stair for one number. If a riddle asks for two numbers at once, can a pair go down a stair too, and what would wait for it at the bottom?

## The mathematical secret

> **Depth.** For a prime $p$ and a whole number $N\ne0$, $v_p(N)$ is the largest $k$ with $p^k\mid N$.
>
> **Lifting the exponent.** Let $p$ be an odd prime with $p\mid a-b$ and $p\nmid ab$, and $n\ge1$. Then
>
> $$v_p(a^n-b^n)=v_p(a-b)+v_p(n)$$
>
> **With a plus.** Let $n$ be odd, $p$ an odd prime, $p\mid a+b$ and $p\nmid ab$. Then $v_p(a^n+b^n)=v_p(a+b)+v_p(n)$.
>
> **For 2.** If $a$ and $b$ are odd and $n$ is even, then
>
> $$v_2(a^n-b^n)=v_2(a-b)+v_2(a+b)+v_2(n)-1$$

How to read the signs: $p\mid ab$ would say that $p$ divides $a$ or $b$, and the stroke through the line in $p\nmid ab$ says that it divides neither. The letter $v$ comes from the word valuation, which is the formal name of the depth. The rules hold for negative numbers too, as long as the difference is not $0$, and so $b=-1$ gives the case of our wall.

In the story the step with the exponent $p$ was shown for $p=3$. For another odd prime, write $a=b+pt$ and put it into the bracket with $p$ parts. The result is $p\,b^{p-1}$ and a multiple of $p^2$, so it has exactly one $p$. This multiple contains the sum $0+1+\dots+(p-1)=p\,\frac{p-1}{2}$, and here an odd $p$ is needed, because $\frac{p-1}{2}$ must be a whole number.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Depth $v_p$ | A rope that is cut in three as often as possible | Compare two giants prime by prime |
| One block and the threes of $n$ | The columns over the exponents | Know the depth without the number |
| The new bracket | Three pebbles that fill a heap | See why each step adds exactly one |
| Exponent without $p$ | Five pebbles, two over | See when nothing is added |
| The prime 2 | The step that is twice as high | Do not use the rule where it fails |
| Two counts against each other | The stacks of $2k$ and $k+1$ | Show that a square is too large |

## Think about it

1. How many ones must a number $111\dots1$ have, at the least, so that 27 divides it? Remember that $9\cdot111\dots1=10^n-1$.
2. How many fives are there in $6^{100}-1$?
3. How many twos are there in $5^{12}-1$? Use the rule for 2.

::: {.answers}
**Answers.** 1. It must have 27. With $n$ ones the depth of 3 in $10^n-1$ is $2+v_3(n)$, and the factor 9 takes two away. So $111\dots1$ has as many threes as $n$. For three threes the smallest $n$ is 27. 2. Three. $6-1=5$ has one five, and $100=4\cdot25$ has two. 3. Four. $5-1=4$ has two twos, $5+1=6$ has one, $12$ has two, and one is taken away.
:::

## History notes

**A rule without an inventor.** Problem solvers call the rule of this tale the LTE lemma, for "lifting the exponent". Amir Hossein Parvardi wrote notes about it that went from hand to hand among them, and the sixth version is from April 2011. He says there that the lemma is well known in the folklore of the olympiads, but that its origins are hard to trace. Dickson's history mentions a remark by Gianni that is close to it: if an odd prime $p$ divides $a-1$ and $p^n$ divides $a^p-1$, then $p^{n-1}$ divides $a-1$. This is one step of our stair, seen from above.

*Source: A. H. Parvardi, "Lifting The Exponent Lemma (LTE)", version 6, April 7, 2011; L. E. Dickson, "History of the Theory of Numbers", volume I, 1919.*

**The line on the door.** The 31st International Mathematical Olympiad took place in Beijing in 1990, with 308 contestants from 54 countries. Its third problem asks for all integers $n>1$ for which $(2^n+1)/n^2$ is an integer. The problem names no method at all. One must see for oneself that the first prime of $n$ is worth a question, and that the threes must be counted afterwards. The answer is a single small number, and the largest part of the work shows that there is no other.

*Source: International Mathematical Olympiad, official site, page of the year 1990 and problems of 1990, problem 3.*
