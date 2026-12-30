---
title: Ask with a Coin
form: 2
quote: "We work very well together. I put my result on the slip, he puts his on the slip, and we never have to meet."
by: "The left machine, about the right machine"
---

On the guard's table, behind the window, two calculating machines stood back to back. They had fallen out many years ago, and since then neither had looked at the other. The left one could calculate powers. The right one could turn things over. What it turned over it did not say.

The guard needed both of them because of $561$. That number had learned each answer of his old question by heart, and then it had fallen apart on his floor. Now it had glued itself together and stood in the queue again. Whoever is fooled once, said the guard, buys a machine, and whoever is fooled for ever buys a second one. He asked Alice and Oliver to come in and close the door, because of the draught.

Is there a question that no false prime can learn by heart, whatever it does?

![Figure 1. Two machines, back to back. Each writes its result on the slip of the guard without looking at the other one.](figs/01-en.svg)

## Half of the exponent

The old question asked for the power $a^{n-1}$, and a prime says $1$. The left machine stops halfway. For the prime $13$ it does not calculate $a^{12}$ but $a^6$. We send all twelve bases to it. In the table $-1$ means the place just before $0$, here the place $12$.

| $a$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $a^6$ modulo $13$ | 1 | −1 | 1 | 1 | −1 | −1 | −1 | −1 | 1 | 1 | −1 | 1 |

Only $1$ and $-1$ come out, and each of them six times. Why nothing else? Call the result $x$. Its square is $a^{12}$, and that is $1$. So $13$ divides $x^2-1=(x-1)(x+1)$. A prime that divides a product divides one of its parts. So $x$ is $1$ or $-1$, and there is no third way.

And who gets the $1$? Look at $1,3,4,9,10,12$. These are the **squares** at the table with $13$ places: $1^2=1$, $2^2=4$, $3^2=9$, $4^2=16\equiv3$, $5^2=25\equiv12$ and $6^2=36\equiv10$. If $a=s^2$, then $a^6=s^{12}\equiv1$, as it should be. With the six squares the $1$ is used up, because on a prime table an equation of degree $6$, such as $x^6=1$, has at most six solutions. The other six bases must take the $-1$.

![Figure 2. The table with 13 places. Blue places are squares, and there the half power is 1. On the orange places it is −1.](figs/02-en.svg)

So halfway up, a prime gives away more than at the top. It tells us whether $a$ is a square. The sign for this is $\left(\frac ap\right)$, the **Legendre symbol**: it is $1$ if $a$ is a square on the table with $p$ places, $-1$ if not, and $0$ if $p$ divides $a$. It looks like a fraction, but nothing is divided in it.

## The machine that turns over

The right machine finds this symbol too, but without a power. It writes the two numbers one above the other and has three rules.

- Only the remainder counts. In $\left(\frac{577}5\right)$ the upper number may become $2$, because $577=115\cdot5+2$.
- A $2$ at the top may be taken out. It gives $1$ if the lower number leaves $1$ or $7$ when divided by $8$, and $-1$ if it leaves $3$ or $5$.
- Two odd numbers without a common divisor may be turned over. The sign changes only if both leave $3$ when divided by $4$.

The third rule is the law of quadratic reciprocity. We do not prove it here, we let it work. Take $a=5$ and the prime $577$. The $5$ leaves $1$ when divided by $4$, so the sign stays, and

$$\left(\frac5{577}\right)=\left(\frac{577}5\right)=\left(\frac25\right)=-1$$

The left machine has $5^{288}$ to do and gets the place $576$, and that is $-1$. Two ways, one result. For a prime it has to be like this, for each base.

But here is what the guard likes about it. The right machine does not ask whether the lower number is prime. It turns over whatever it gets, and it needs no divisor for that. For an odd number $n$ that is not prime its result is called the **Jacobi symbol**. It is the product of the Legendre symbols for all prime parts of $n$. One thing must be watched: there a $1$ no longer promises that $a$ is a square. It is only a result, but it is a definite one, and the left machine should say the same.

## The two disagree

$561$ stepped up to the window, straight and smooth. The guard gave the base $5$ to both machines.

![Figure 3. The base 5 for the number 561. On the right three short steps, on the left one power. The results do not agree.](figs/03-en.svg)

The right one: $\left(\frac5{561}\right)=\left(\frac{561}5\right)=\left(\frac15\right)=1$. The left one: $5^{280}$ leaves $67$. That is neither $1$ nor $-1$, and no prime does such a thing. The old question had not noticed, because $67^2$ is $1$ again at the table with $561$ places, and so $5^{560}$ was a spotless $1$. This is the new question, the **Solovay-Strassen test**: *do both machines agree?* If not, $n$ is not prime, and that is certain.

But $561$ is well prepared. For the base $2$ the left machine says $1$, and the right one says $1$ too. So this question is still fooled. The guard therefore never asks only once.

Oliver had understood that at once. He asked $561$ about the base $2$, and it was right. He asked again about the base $2$, and it was right again. After twenty times he wrote below his list that the number was as good as prime. The guard asked which bases he had taken. "The two," said Oliver. "It was so quick."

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

Whoever asks one question twenty times has asked one question.

## Never more than half

So the bases must be different, and it all depends on how many of them are fooled. We look at a small number that is not prime, $15$. Eight bases have no common divisor with it, and here are both machines for each of them.

| Base $a$ | 1 | 2 | 4 | 7 | 8 | 11 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|
| Left: $a^7$ | 1 | 8 | 4 | 13 | 2 | 11 | 7 | −1 |
| Right: $\left(\frac a{15}\right)$ | 1 | 1 | 1 | −1 | 1 | −1 | −1 | −1 |
| Do they agree? | **yes** | no | no | no | no | no | no | **yes** |

Two of the eight are fooled, $1$ and $14$. We call a base **honest** if the machines disagree on it, because it tells us the truth about $15$. One honest base is $2$. Now multiply the fooled bases by it: $1\cdot2=2$ and $14\cdot2=28\equiv13$. Both of these are honest too. That is no accident. In both machines a product goes through piece by piece: the power of $ab$ is the power of $a$ times the power of $b$, and with the symbols it is the same. If the machines agreed on $a$ and also on $ab$, they would have to agree on $b$. But on $b=2$ they disagree.

![Figure 4. Each fooled base for 15 takes an honest partner by the hand, its double. So there cannot be more fooled bases than honest ones.](figs/04-en.svg)

So each fooled base gets an honest partner $ab$, and different fooled bases get different partners. At least half of the bases are honest, as soon as there is *one* honest base.

As soon as there is one. That was just what $561$ did not have at the old question. So we must show that there always is one now, and we build it by hand. $15$ has the parts $3$ and $5$, each with its small table. We want a $b$ that is not a square on the table with $3$ places, so $2$, and stands on $1$ on the table with $5$ places. By the Chinese remainder theorem there is such a number, and here it is $11$. The right machine multiplies the two symbols: $-1$ times $1$ is $-1$. So the left one would have to say $-1$ too, and then it would have to be $-1$ on both small tables. But on the table with $5$ places $b$ is equal to $1$, and each power of $1$ is $1$.

![Figure 5. The number 11 on the two small tables of 15. On the right it always stands on 1, and so its power can never be −1 there.](figs/05-en.svg)

The same recipe works for each product of different odd primes, also for $561$: there it gives $188$. And if a prime $p$ is in $n$ twice or more, already the old question has an honest base, $1+\frac np$. For $9$ this is $4$, and $4^8$ leaves $7$ and not $1$. So no composite number can prepare for everything.

| $n$ | Bases | Old question fooled | New question fooled |
|---|---:|---:|---:|
| 15 | 8 | 4 | 2 |
| 341 | 300 | 100 | 50 |
| 561 | 320 | 320 | 80 |
| 1105 | 768 | 768 | 192 |
| 1729 | 1296 | 1296 | 648 |

The last line shows that the word "half" cannot be made better for this question: $648$ is exactly half of $1296$.

## The coin

Now the guard no longer chooses the base himself. He draws it by chance, with a coin or with dice, and only when the number stands at the window. Then the number cannot know what is coming. If it is composite, it gets through with a chance of at most one half, just as if it had to guess the fall of a coin. A second draw knows nothing of the first one, so the chances are multiplied.

![Figure 6. How great the chance is at most that a composite number gets through. Each new question cuts it in half.](figs/06-en.svg)

After $10$ questions the chance is at most $\frac1{1024}$, and after $20$ less than one in a million. That is also why Oliver's list was worth so little: his questions were not drawn, and they were all the same one.

But be careful with the sentence "then it is prime with $99$ per cent". No number is prime with $99$ per cent. $577$ was prime before we asked, and $561$ was composite. The chance is in our questions, not in the number. What the guard may say is this: if a composite number stood here, it would hardly have come so far.

This is how large primes are found. One takes a random odd number, asks some twenty questions, and if it fails, one takes the next one. At one power for each question, that takes a machine only moments.

## The road so far

![Figure 7. From half of the exponent to the coin.](figs/07-en.svg)

::: {.verse}
**The Two Machines**

| The left one climbs, the right one turns,
|     They sit there back to back.
| And what the one of them has learned
|     It writes there, white on black.
|
| A prime will make the two agree
|     On every base you try.
| But if no prime is there, you'll see
|     At least one half deny.
:::

$561$ went without a badge. It did not fall apart this time, for it had used good glue. Alice helped the guard to tidy up. Beside the left machine lay a strip of paper that ended in the waste basket. All the numbers on the way to the power stood on it, one below the other, each of them the square of the one before. Nobody reads that, said the guard, only the last line counts. Alice took it out again. Could it be that the best question had been lying in the waste basket all the time?

## The mathematical secret

> **Euler's criterion:** if $p$ is an odd prime and $p$ does not divide $a$, then $a^{(p-1)/2}\equiv\left(\frac ap\right)\pmod p$. The symbol is $1$ or $-1$.
>
> **Solovay-Strassen test:** let $n$ be odd and $1<a<n$. If $\gcd(a,n)>1$ or $a^{(n-1)/2}\not\equiv\left(\frac an\right)\pmod n$, then $n$ is composite.
>
> **Bound:** if $n$ is odd and composite, the test fails to notice this for at most half of the bases $a$ with $\gcd(a,n)=1$. So $t$ independent random bases all miss it with probability at most $2^{-t}$.

How to read the signs: $\left(\frac an\right)$ is a symbol, not a fraction. For a prime $n$ it is the Legendre symbol, for any odd $n>1$ the Jacobi symbol. $2^{-t}$ is $\frac12$ multiplied by itself $t$ times. "Independent" means that no draw depends on another one. The fooled bases are called **Euler liars**.

The bound rests on two steps from the tale: with one honest base $b$, the map from $a$ to $ab$ sends the liars to different honest bases, and an honest base always exists. We took two things on trust from earlier in this book: the law of quadratic reciprocity, and that an equation of degree $k$ has at most $k$ solutions on a prime table.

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
