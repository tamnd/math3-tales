---
title: The Smaller One
form: 2
quote: "They always tell me the big one first. People are proud of big ones. I have a small keyhole."
by: "The door in the hill"
---

Three people came up to the door that evening. Each of them had a way of his own to look for the answer, and they had made it a race: whoever had a part first was to say it to the door. Alice carried a box of square tiles. Professor Abel had a piece of paper in his pocket on which only the word "perhaps" was written. Oliver had brought two pairs of shoes.

On the door it still said $2{,}021{,}027$, and under it that the door listens to one answer each evening. From the guard's question everybody knew that this number is composite. Nobody had told them its parts. One could divide by all primes, one after the other, until something fits. For this door that would be a long evening. For a much longer number nobody would live to see the end.

Can one find a divisor without trying out the divisors?

![Figure 1. Three people before the door, and each has brought something else.](figs/01-en.svg)

## Alice lays tiles

They practised first with $91$, for which one can see everything. Alice laid a square of $10$ times $10$ tiles. That is $100$, so $9$ too many. She took a square of $3$ times $3$ out of the lower right corner. Below, a strip was left over, $3$ tiles high and $7$ tiles long. She cut it off, turned it and put it at the right side. Now there was a rectangle, $7$ tiles high and $13$ tiles long.

![Figure 2. A square of 100 tiles without a square of 9 tiles becomes a rectangle, 7 by 13.](figs/02-en.svg)

This always works. If $n=x^2-y^2$, then $n=(x-y)(x+y)$. So one looks for a square a little above $n$ that is too large by exactly a square. This is **Fermat's method**, by the same Fermat whose question the guard asks.

For the door Alice had to begin at $1422$, since $1421^2$ is still too small.

| Square of | Too large by | Is that a square? |
|---:|---:|---|
| 1422 | 1057 | no, $32^2=1024$ and $33^2=1089$ |
| 1423 | 3902 | no, $62^2=3844$ and $63^2=3969$ |
| 1424 | 6749 | no, $82^2=6724$ and $83^2=6889$ |
| ... | ... | 81 more times no |
| 1506 | 247,009 | yes, $497^2$ |

After the $85$th square she had it. And why just there? $1506$ is the middle between the two parts, and $497$ is the way from the middle to each of them. If the parts are close together, the middle lies close above the root of $n$, and one finds it at once. If one part is small and the other huge, Alice has to lay tiles for a long time.

## The professor guesses a number of steps

Professor Abel remembered the walks with the cup. At a table with a prime number $p$ of places, one can start at $1$ and multiply by $2$ again and again. After $p-1$ steps one stands on $1$, as Fermat says, and so also after twice as many, three times as many and so on.

Now $p$ is hidden in $n$, and nobody has seen its table. But one does not have to see it. We calculate at the large table with $n$ places. If you divide the place there by $p$, the remainder is the place at the hidden table. Take $n=91$ with the hidden $p=7$: whoever stands on $38$ at the table with $91$ places stands on $3$ at the table with $7$ places, because $38=5\cdot7+3$. A round of $91$ is exactly $13$ rounds of $7$, so nothing gets out of step. **Each walk at the large table is at the same time a walk at the hidden one.** Suppose we take $L$ steps, and by chance $L$ is a multiple of $p-1$. Then the cup stands on $1$ at the hidden table. So $p$ divides $2^L-1$. It also divides $n$. And a prime that divides both also divides their greatest common divisor, which we can calculate!

With $91$ he took $L=1\cdot2\cdot3=6$. $2^6-1=63$, and $\gcd(63,91)=7$. The part $7$ was caught because $7-1=6$. The part $13$ was not, since $12$ does not go into $6$. That was good luck, for if both had been caught, the gcd would have been $91$ and nobody would be any wiser.

Which $L$ should one take, if one does not know $p$? One that is a multiple of as many numbers as possible: $1\cdot2\cdot3\cdot4\cdot5$ and so on. That was the "perhaps" on his paper. For the door he got this far:

$$L=1\cdot2\cdot3\cdot4\cdot5\cdot6\cdot7=5040,\qquad 2^{5040}\equiv6055,\qquad \gcd(6054,\,2{,}021{,}027)=1009$$

![Figure 3. After 5040 steps the cup stands on 1 at the hidden table with 1009 places, but not at the one with 2003.](figs/03-en.svg)

It worked, because $1008=2\cdot2\cdot2\cdot2\cdot3\cdot3\cdot7$ is made of small primes only and goes into $5040$. The other part would have been a disappointment: $2002=2\cdot7\cdot11\cdot13$, and there are no $11$ and $13$ in $5040$. This is **Pollard's $p-1$ method**. It works if all primes in $p-1$ are small.

## Oliver walks in a circle

Oliver's rule was simple. Take a number, square it, add $1$, and always calculate the remainder modulo $n$. From $2$ that gives $5$, then $26$, and then it goes wild. At the hidden table there are only $p$ places. So the walk must at some time come to a place where it has already been, and from there on it runs in a circle. The large table does not show that, because there the two places are different. But their difference is a multiple of $p$. The gcd once more!

How do you notice a circle that you cannot see? You send two walkers, and that is why there were two pairs of shoes. The slow one takes one step in each round, the quick one two. When both are in the circle, the quick one is some places behind the slow one. In each round the slow one goes one place on and the quick one two, so the gap gets one place smaller, until they stand on the same place. So after each round one asks for the gcd of $n$ and the difference of the two.

With $91$ the slow one stands on $5$ after the first round, and the quick one on $26$. The difference is $21$, and $\gcd(21,91)=7$. Done, in a single round.

![Figure 4. Oliver's walk at the hidden table with 2003 places: 38 places on the way in, then a circle of 15.](figs/04-en.svg)

At the hidden table with $2003$ places, one might fear, it takes about $2003$ steps before a place comes twice. It is much sooner. In a class of $23$ children it is already a little more likely than not that two have the same birthday, although the year has $365$ days. For a walk that jumps about at random, some number near the root of $p$ is usually enough, and the root of $2003$ is almost $45$. That Oliver's rule jumps about like chance is something one observes, and nobody has proved it properly. The picture of the walk has a tail and a circle, like the Greek letter $\rho$, and so this is called **Pollard's rho method**.

After $45$ rounds the slow walker stood on $505{,}057$ and the quick one on $280{,}721$. The difference is $224{,}336=112\cdot2003$. At the hidden table with $1009$ places the two would have met only after $49$ rounds, so the larger part came first. Oliver saw the $2003$, ran up to the door and shouted it, so loudly that a lamp went on in the factory.

The door was silent. Then it coughed. "The smaller one," it said, and said no more that evening.

::: {.verse}
**One Answer Each Evening**

| He ran with two pairs of old shoes round the bend,
|     He had it, he had it, he shouted it, too.
| The door gave a cough. It was all at an end.
|     "Tomorrow," it said, "and the small one will do."
|
| They sat on the stairs and they looked at the sign.
|     It asked for the smaller, as plain as could be.
| The others said nothing. Each thought: I had mine,
|     The small one. But somebody ran before me.
:::

Alice and Professor Abel had just finished too, and each of them had $1009$ on the paper. On that evening it was of no more use.

## Which way for which number?

They had all night to compare.

| Way | Quick if | Stuck if | For the door |
|---|---|---|---|
| Tiles (Fermat) | the parts are close together | one is much larger than the other | 85 squares |
| Hidden steps ($p-1$) | $p-1$ has small primes only | $p-1$ has a large prime | $L$ up to $7$ |
| Two walkers (rho) | one part is not too large | both are huge | 45 rounds |

None of the three knows beforehand whether it will be quick. To know that, one would have to know the parts. That is why one tries them all, and in this order of patience: a few squares, a few powers, then the walkers. By dividing they would have needed $169$ primes up to $1009$. On this door that would have been possible as well. But if the smaller part has $20$ digits, there are far too many primes to try, while the walkers need some ten thousand million rounds, and a computer can manage that.

For parts of $100$ digits none of them helps, unless the parts have one of these weaknesses. There one goes back to Alice's tiles, with a trick. Take $1649$. The first squares do not fit: $41^2=1681$ is too large by $32$, and $43^2=1849$ by $200$. Neither $32$ nor $200$ is a square, but their product is one:

$$32\cdot200=6400=80^2$$

![Figure 5. Two leftovers that are not squares give one together.](figs/05-en.svg)

At the table with $1649$ places $41^2$ stands on $32$ and $43^2$ on $200$. So $(41\cdot43)^2$ stands on $32\cdot200$, the same place as $80^2$. And $41\cdot43=1763$ leaves $114$. So $1649$ divides $114^2-80^2=34\cdot194$, but neither $34$ nor $194$. Its parts are spread over both, like those of $561$ on the strip of paper, and $\gcd(34,1649)=17$. The quickest known ways for large numbers without a special weakness build on this idea. A computer collects millions of such leftovers that have small primes only, and looks for some that give a square together. For a well chosen number with $600$ digits even that is far too slow.

## The road so far

![Figure 6. Three ways to a divisor, and one idea for large numbers.](figs/06-en.svg)

::: {.verse}
**The Hidden Table**

| There is a table none can see
|     Inside the one we know.
| Each step the cup takes here with me
|     It also takes below.
|
| And when below it comes to stand
|     Where it has stood before,
| The gap up here puts in my hand
|     The number for the door.
:::

The next evening Alice stepped forward and said: "One thousand and nine." She said it in a normal voice. There was a click, and the door opened without a creak, as if it had only been waiting for good manners. Behind it was a small, dry room with a table, and on the table an iron box with a slit for letters. On its lid there was a number too, but it had $617$ digits and went three times round the edge.

They tried all three ways until it was light. Alice found no square, Professor Abel's gcd remained $1$, and Oliver's walkers came back with holes in their soles. Nothing that had worked on the door worked on the box. Was that number only longer, or had somebody chosen it with care?

## The mathematical secret

> **Fermat's method:** if $n$ is odd and $n=ab$ with $a\ge b$, then $n=x^2-y^2$ with $x=\frac{a+b}2$ and $y=\frac{a-b}2$. One tries $x$ upwards from $\sqrt n$ until $x^2-n$ is a square.
>
> **Pollard's $p-1$ method:** let $p$ be a prime divisor of $n$ that does not divide $a$. If $p-1$ divides $L$, then $p$ divides $\gcd(a^L-1,n)$.
>
> **Pollard's rho method:** let $x_0=2$ and $x_{i+1}\equiv x_i^2+c\pmod n$. If $x_i\equiv x_{2i}\pmod p$ for a prime divisor $p$ of $n$, then $p$ divides $\gcd(x_i-x_{2i},n)$.
>
> **Two squares:** if $x^2\equiv y^2\pmod n$ and $x\not\equiv\pm y\pmod n$, then $\gcd(x-y,n)$ is a divisor of $n$ that is neither $1$ nor $n$.

How to read the signs: $L$ is the number of steps that one guesses. $x_i$ is the place of the slow walker after $i$ rounds, and $x_{2i}$ that of the quick one. $c$ is the number that is added after squaring, for us $1$. If the gcd in the second or third method is $n$ itself, all parts were caught at once. Then one begins again with another $a$ or another $c$.

Why does the second one hold? By Fermat $a^{p-1}\equiv1\pmod p$. If $L=(p-1)m$, then $a^L=(a^{p-1})^m\equiv1^m=1\pmod p$. So $p$ divides $a^L-1$ and it divides $n$, and therefore their greatest common divisor.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Fermat's method | A square of tiles with a square missing | Find parts that lie close together |
| Hidden table | Each step at the large table is also one at the small | Calculate with $p$ without knowing it |
| $p-1$ method | A guessed number of steps ends on $1$ | Find $p$ if $p-1$ has small primes only |
| Rho method | Two walkers in a circle | Find a part that is not too large |
| Two squares | $32$ and $200$ make $80^2$ | Take large numbers apart, slowly |

## Think about it

1. Take $8051$ apart with tiles. How many squares do you need, and what does that tell you about the two parts?
2. $4087=61\cdot67$. Why does the $p-1$ method already find something with $L=1\cdot2\cdot3\cdot4\cdot5=120$, and which part?
3. What would happen in the rho method if the slow and the quick walker set out in the same shoes, one step each in every round?

::: {.answers}
**Answers.** 1. One: $90^2=8100$ is too large by $49=7^2$. So $8051=(90-7)(90+7)=83\cdot97$, and the parts are close together. 2. $60=2\cdot2\cdot3\cdot5$ goes into $120$, so at the hidden table with $61$ places the cup stands on $1$. $66$ has the prime $11$ and does not go into $120$. The part found is $61$. 3. They would always stand on the same place, at the large table as well. The difference would be $0$, and the gcd of $0$ and $n$ is $n$. That does not tell us anything about the parts.
:::

## History notes

**Twenty-one digits.** In 1903 Frank Nelson Cole published how to take $2^{67}-1$ apart. It is the number $147{,}573{,}952{,}589{,}676{,}412{,}927$, and he was the first who could write it as a product: $193{,}707{,}721\cdot761{,}838{,}257{,}287$. He used remainders of squares for it, so he was a relative of Alice with her tiles. We let two walkers run on his number, with Oliver's rule and from the same start. They found the smaller part after $5528$ rounds, which takes a computer less than a second. The answer is one line long, and everybody can check it by multiplying.

*Source: MacTutor History of Mathematics, "Frank Nelson Cole". The rounds were counted by the program of this chapter.*
