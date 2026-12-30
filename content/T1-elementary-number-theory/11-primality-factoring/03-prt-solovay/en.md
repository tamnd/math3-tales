---
title: Ask with a Coin
form: 2
quote: "We work very well together. I put my result on my slip, he puts his on his slip, and we never have to meet."
by: "The left machine, about the right machine"
---

On the guard's table, behind the window, two calculating machines stood back to back. They had fallen out many years ago. The left one could calculate powers. The right one could turn things over, and what it turned over it did not say.

The guard needed both of them because of $561$. That number had said $1$ to each fair base of his old question, and then it had fallen apart. Now it had glued itself together and stood in the queue again. The guard asked Alice and Oliver to come in.

Is there a question that no false prime can learn by heart, whatever it does?

![Figure 1. Two machines, back to back. Each writes its result on a slip of its own without looking at the other one.](figs/01-en.svg)

## Half of the exponent

The old question asked for the power $a^{n-1}$, and a prime says $1$. The left machine takes only half of the exponent. For the prime $13$ it does not calculate $a^{12}$ but $a^6$. We send all twelve bases to it. In the table $-1$ means the place just before $0$, here the place $12$.

| $a$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $a^6$ modulo $13$ | 1 | −1 | 1 | 1 | −1 | −1 | −1 | −1 | 1 | 1 | −1 | 1 |

Why do only $1$ and $-1$ come out? Call the result $x$. Its square is $a^{12}$, and that is $1$. So $13$ divides $x^2-1=(x-1)(x+1)$. A prime that divides a product divides one of its parts. So $x$ is $1$ or $-1$.

And who gets the $1$? Look at $1,3,4,9,10,12$. These are the **squares** at the table with $13$ places: $1^2=1$, $2^2=4$, $3^2=9$, $4^2=16\equiv3$, $5^2=25\equiv12$ and $6^2=36\equiv10$. If $a=s^2$, then $a^6=s^{12}\equiv1$, as it should be. Can another base get the $1$ too? No. The equation $x^6=1$, with $x^6$ as its highest power, has at most six solutions at a table with a prime number of places. That comes from earlier in this book, and here we take it on trust. The six squares are six solutions already, so the other six bases must take the $-1$.

![Figure 2. The table with 13 places. Blue places are squares, and there the half power is 1. On the orange places it is −1.](figs/02-en.svg)

So the half power tells us whether $a$ is a square. The sign for this is $\left(\frac ap\right)$, the **Legendre symbol**: it is $1$ if $a$ is a square on the table with $p$ places, $-1$ if not, and $0$ if $p$ divides $a$. It looks like a fraction, but it is none.

## The machine that turns over

The right machine finds this symbol too, but without a power. It writes the two numbers one above the other and has three rules. It stops when there is a $1$ at the top. Then the result is $1$, for $1=1^2$ is a square everywhere.

- Only the remainder counts. In $\left(\frac{577}5\right)$ the upper number may become $2$, because $577=115\cdot5+2$.
- A $2$ at the top may be taken out. It gives $1$ if the lower number leaves $1$ or $7$ when divided by $8$, and $-1$ if it leaves $3$ or $5$.
- Two odd numbers without a common divisor may be turned over. The sign changes only if both leave $3$ when divided by $4$.

The third rule is the law of quadratic reciprocity. We prove neither this rule nor the second one here, we take them on trust and let them work. Take $a=5$ and the prime $577$. The $5$ leaves $1$ when divided by $4$, so the sign stays when we turn over. Then $577$ becomes its remainder $2$, and the second rule gives $-1$, because the lower number is $5$:

$$\left(\frac5{577}\right)=\left(\frac{577}5\right)=\left(\frac25\right)=-1$$

The left machine has $5^{288}$ to do and gets the place $576$, and that is $-1$ too. For a prime both machines must agree, for each base.

The right machine does not ask whether the lower number is prime. It turns over whatever odd number it gets. For a composite odd $n$ its result is called the **Jacobi symbol**. This result is always the product of the Legendre symbols for all prime parts of $n$. The machine never sees the parts, and still its three rules give their product. This too we take on trust. One thing must be watched: for a composite $n$ a $1$ no longer promises that $a$ is a square.

## The two disagree

$561$ stepped up to the window, straight and smooth. The guard gave the base $5$ to both machines.

![Figure 3. The base 5 for the number 561. On the right three short steps, on the left one power. The results do not agree.](figs/03-en.svg)

The right one: $\left(\frac5{561}\right)=\left(\frac{561}5\right)=\left(\frac15\right)=1$, for $561$ leaves $1$ when divided by $5$. The left one: $5^{280}$ leaves $67$. That is neither $1$ nor $-1$, and no prime does such a thing. The old question had not noticed, because $67^2$ is $1$ again at the table with $561$ places, and so $5^{560}$ is $1$. This is the new question, the **Solovay-Strassen test**: *do both machines agree?* If not, $n$ is composite, and that is certain.

For the base $2$ the left machine says $1$, and the right one says $1$ too. So the base $2$ is still fooled, and the guard must ask more than once.

Oliver had understood that at once. He asked $561$ about the base $2$, twenty times, and each time the machines agreed. He wrote below his list that the number was as good as prime. The guard asked which bases he had taken. "The two," said Oliver. "It was so quick."

::: {.verse}
**Twenty Times**

| He asked it once, he asked it twice,
|     He asked it all day through.
| The answer came, polite and nice,
|     And every time the two.
|
| If you should ask me for my name
|     A hundred times, or ten,
| You'd know no more than when I came,
|     And hear it all again.
:::

## Never more than half

So the bases must be different, and it all depends on how many of them are fooled. We look at a small composite number, $15$. Eight bases have no common divisor with it, and here are both machines for each of them.

| Base $a$ | 1 | 2 | 4 | 7 | 8 | 11 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|
| Left: $a^7$ | 1 | 8 | 4 | 13 | 2 | 11 | 7 | −1 |
| Right: $\left(\frac a{15}\right)$ | 1 | 1 | 1 | −1 | 1 | −1 | −1 | −1 |
| Do they agree? | **yes** | no | no | no | no | no | no | **yes** |

Two of the eight are fooled, $1$ and $14$. We call a base **honest** if the machines disagree on it, for then it tells us the truth about $15$. One honest base is $2$. Now multiply the fooled bases by it: $1\cdot2=2$ and $14\cdot2=28\equiv13$. Both of these are honest too, and that is no accident. In both machines the result for a product $ab$ is the result for $a$ times the result for $b$. Suppose now that they agreed on $a$ and also on $ab$. On $a$ both have the same result, $1$ or $-1$, and one may cancel it. Then they would agree on $b$ as well. But on $b=2$ they disagree.

![Figure 4. Each fooled base for 15 takes an honest partner by the hand, its double. So there cannot be more fooled bases than honest ones.](figs/04-en.svg)

So each fooled base $a$ gets an honest partner $ab$. Two fooled bases never share a partner: if $ab$ and $cb$ were the same place, we could cancel $b$, which has no common divisor with $n$, and $a$ and $c$ would be the same. So at least half of the bases are honest, as soon as there is *one* honest base.

At the old question $561$ had no honest base without a common divisor. So we must show that now there always is one. We build it for $15$, in three steps.

- **The base.** $15$ has the parts $3$ and $5$, each with its small table. We want a number that stands on $2$ at the table with $3$ places, for $2$ is not a square there, and on $1$ at the table with $5$ places. The number $11$ does both, because $11=3\cdot3+2$ and $11=2\cdot5+1$.
- **The right machine.** Its result is the product of the two small symbols. For the part $3$ this is $-1$, for the part $5$ it is $1$. So the right machine says $-1$.
- **The left machine.** Could it say $-1$ too? Then $11^7$ would be one place before $0$ at the table with $15$ places, and so at both small tables as well. But at the table with $5$ places $11$ stands on $1$, and each power of $1$ is $1$. So the left machine cannot say $-1$. In fact $11^7$ leaves $11$.

![Figure 5. The number 11 at the two small tables of 15. At the table with 5 places it stands on 1, and so its power can never be −1 there.](figs/05-en.svg)

So $11$ is honest. The same recipe works for each product of different odd primes, because a base with the two places that we want always exists (that is the Chinese remainder theorem). For $561$ it gives $188$. If a prime $p$ is in $n$ twice or more, already the old question has an honest base, $1+\frac np$. For $9$ this is $4$, and $4^8$ leaves $7$. For the others we take it on trust. So no odd composite number can prepare for everything.

| $n$ | Bases | Old question fooled | New question fooled |
|---|---:|---:|---:|
| 15 | 8 | 4 | 2 |
| 341 | 300 | 100 | 50 |
| 561 | 320 | 320 | 80 |
| 1105 | 768 | 768 | 192 |
| 1729 | 1296 | 1296 | 648 |

The last line shows that the bound cannot be better than half: $648$ is exactly half of $1296$.

## The coin

Now the guard draws the base by chance, with a coin or with dice, and only when the number stands at the window. If the number is composite, it gets through with a chance of at most one half, just as if it had to guess the fall of a coin. A second draw knows nothing of the first one, so the chances are multiplied.

![Figure 6. How great the chance is at most that a composite number gets through. Each new question cuts it in half.](figs/06-en.svg)

After $10$ questions the chance is at most $\frac1{1024}$, and after $20$ less than one in a million.

This does not mean that a number is "prime with $99$ per cent". $577$ was prime before we asked, and $561$ was composite. The chance is in the draw of our questions. What the guard may say is this: if a composite number stood here, it would hardly have come so far.

In this way one looks for large primes. One takes a random odd number, asks some twenty questions, and if it fails, one takes another one. At one power for each question, that takes a machine only moments. A number that passes has no proof that it is prime. A small doubt stays.

## The road so far

![Figure 7. From half of the exponent to the coin.](figs/07-en.svg)

::: {.verse}
**The Two Machines**

| The left one climbs, the right one turns,
|     They do not say a word.
| Each writes its slip. The guard then learns
|     If both of them concurred.
|
| A prime will make the two agree
|     On every base you try.
| If it is none, then half will see,
|     Or more, that it's a lie.
:::

$561$ went without a badge. Beside the left machine lay a strip of paper that ended in the waste basket. All the numbers on the way to the power stood on it, one below the other, each of them the square of the one before. Nobody reads that, said the guard, only the last line counts. Alice took it out again. Could it be that the best question had been lying in the waste basket?

## The mathematical secret

> **Euler's criterion:** if $p$ is an odd prime and $p$ does not divide $a$, then $a^{(p-1)/2}\equiv\left(\frac ap\right)\pmod p$. The symbol is $1$ if $a$ is a square at the table with $p$ places, and $-1$ if not.
>
> **Solovay-Strassen test:** let $n$ be odd and $1<a<n$. If $\gcd(a,n)>1$ or $a^{(n-1)/2}\not\equiv\left(\frac an\right)\pmod n$, then $n$ is composite.
>
> **Bound:** if $n$ is odd and composite, the test fails to notice this for at most half of the bases $a$ with $\gcd(a,n)=1$. So $t$ independent random bases all miss it with probability at most $2^{-t}$.

How to read the signs: $\left(\frac an\right)$ is a symbol, not a fraction. For a prime $n$ it is the Legendre symbol, for any odd $n>1$ the Jacobi symbol. $2^{-t}$ is $\frac12$ multiplied by itself $t$ times. "Independent" means that no draw depends on another one. The fooled bases are called **Euler liars**: the number fools them, and then they tell us that it is prime.

The bound rests on two steps from the tale: with one honest base $b$, the map from $a$ to $ab$ sends the liars to different honest bases, and an honest base always exists. What we took on trust: the rule for the $2$ and the law of quadratic reciprocity, that the rules for turning over give the product of the Legendre symbols also for a composite lower number, that an equation with the highest power $x^k$ has at most $k$ solutions at a table with a prime number of places, the Chinese remainder theorem, and the base $1+\frac np$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Euler's criterion | Blue and orange places at the table with $13$ places | See whether $a$ is a square, by a power |
| Jacobi symbol | A machine that turns over | Find the symbol without a divisor of $n$ |
| Solovay-Strassen test | Two machines that do not talk to each other | Unmask also $561$ |
| Half is honest | Fooled bases, each with an honest partner | Know that no number can prepare for everything |
| Random base | A coin that falls only at the window | Cut the chance of an error in half each time |

## Think about it

1. $341$ fools the old question with the base $2$, and $2^{170}$ leaves $1$. What does the right machine say to $\left(\frac2{341}\right)$, and what follows from it?
2. Oliver draws twenty bases by chance, writes them down, and from then on uses the same list for each number. Why does the bound no longer hold if somebody knows the list?
3. For $15$ the pairs were made with $b=2$. What would happen if one took $b=14$ instead?

::: {.answers}
**Answers.** 1. $341=42\cdot8+5$, so the symbol is $-1$. The machines disagree, and $341$ is composite, this time with the base $2$. 2. The bound counts bases that are drawn when the number is already fixed. Whoever knows the list can look for a composite number that fools just these twenty. 3. $1\cdot14=14$ and $14\cdot14=196\equiv1$. The fooled ones would only be led to each other. The partner must be honest, or the argument has no beginning.
:::

## History notes

**Fast, but perhaps wrong.** In 1977 Robert Solovay and Volker Strassen printed a short article with the title "A fast Monte-Carlo test for primality". Monte Carlo is a town with a famous casino, and in mathematics it stands for calculations with chance. They compare the half power with the symbol for a random base. If $n$ is composite, a wrong decision has a probability of at most one half, and if one repeats it $m$ times, less than $2^{-m}$. In the article on their RSA lock Ronald Rivest, Adi Shamir and Leonard Adleman had to say where its large primes would come from, and they recommended just this test. In 2003 Solovay and Strassen received the Kanellakis award of the ACM together with Gary Miller and Michael Rabin, whose question we shall find on the strip of paper.

*Source: R. Solovay and V. Strassen, "A fast Monte-Carlo test for primality", SIAM Journal on Computing 6 (1977), 84 to 85.*
