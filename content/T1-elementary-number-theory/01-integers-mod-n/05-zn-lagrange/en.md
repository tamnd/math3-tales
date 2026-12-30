---
title: Two Plates for Four Guests
form: 2
quote: "Two plates, I said. The question had a little two on top, and I believed it."
by: "Domgrun, the cook, up to her elbows in the sink"
---

A plate that nobody has used must be washed all the same, because it has stood on the tray and somebody may have breathed on it. That is Domgrun's opinion. She is the cook of the tower, she divides all that she sees, and she would never carry one plate too many up the stairs.

On Sundays there is plum cake, but only for some of the guests. The rule for it is old. *Multiply the number of your chair by itself. If you come to chair 1, you get cake.* In the signs of this chapter, it is for the chairs $x$ with $x^2\equiv1$. At the round table with seven chairs these are chair $1$ and chair $6$, for $6\cdot6=36=5\cdot7+1$. Domgrun had tried it with five chairs, with eleven and with thirteen. Each time there had been two guests.

That Sunday they ate at a table with eight chairs. She came up with two plates, and four guests looked at her. How can a question with $x^2$ have four answers, and where can one be sure that it has at most two?

## The third guest

Alice went round the table and calculated for each chair.

| Chair $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $x^2$ | 0 | 1 | 4 | 9 | 16 | 25 | 36 | 49 |
| on chair | 0 | 1 | 4 | 1 | 0 | 1 | 4 | 1 |

![Figure 1. Who gets cake? Left: seven chairs, two guests. Right: eight chairs, four guests. The numbers outside are the squares.](figs/01-en.svg)

Chair $1$ and the last chair always get cake, since the last one is one step back, and $(-1)\cdot(-1)=1$. But what do the guests on $3$ and $5$ want here? Look at chair $3$. To say that $x^2$ is on chair $1$ is to say that $x^2-1$ is on chair $0$. And $x^2-1$ is a product:

$$x^2-1=(x-1)\cdot(x+1)$$

For $x=3$ this is $2\cdot4=8$, one whole round. Neither the $2$ nor the $4$ is a whole round, and together they make one. They are zero divisors, as in the first tale. At seven chairs there are none, because $7$ is a prime number. There a product is $0$ only if one of its factors is $0$. So $x-1$ or $x+1$ is $0$, and this leaves two chairs and no third one.

## Taking out one root after the other

The cake was only the beginning. An expression such as $x^2-1$ or $5x^3+x+2$, made of powers of $x$ and fixed numbers, is called a **polynomial**. The highest power in it is its **degree**. One writes $f(x)$ for it, said "f of x", and $f(2)$ is the number that comes out if $2$ is put in for $x$. The numbers at which it is $0$ are its **roots**. The question of Domgrun's plates is this: how many roots can a polynomial of degree $d$ have?

Take $x^3-1$ at seven chairs. It has three roots, $1$, $2$ and $4$, because $1$, $8$ and $64$ all leave $1$. The root $1$ can be taken out as a factor, for

$$x^3-1=(x-1)(x^2+x+1)$$

is true for all numbers. Now let $x$ be another root. The product is $0$ and the first factor is not. At seven chairs the second factor must then be $0$. So all other roots are roots of $x^2+x+1$, and the degree has gone down by one.

Can the next root be taken out in the same way? Alice did it slowly with $f(x)=x^2+x+1$ and the root $2$. First, $f(2)=4+2+1=7$, and that is on chair $0$. So nothing changes at seven chairs if one takes $f(2)$ away from $f(x)$. Second, she did this part by part, and the $1$ fell away:

$$f(x)-f(2)=(x^2-4)+(x-2)$$

Third, $x^2-4=(x-2)(x+2)$. So both parts contain $x-2$, and together they are $(x-2)(x+3)$. At seven chairs $x+3$ is the same as $x-4$. That is what remains, and its root is $4$. After that comes the number $1$, which has no roots.

![Figure 2. Taking out the roots of a polynomial at seven chairs. Each root takes one degree with it. After three roots only the number 1 is left.](figs/02-en.svg)

With any other polynomial $f(x)$ and any root $a$ the three steps are the same. One takes $f(a)$ away, which is $0$. The fixed number falls away, and what is left are parts such as $x^2-a^2$ or $x^3-a^3$, perhaps with a number in front. Each of them contains $x-a$, for example $x^3-a^3=(x-a)(x^2+ax+a^2)$. So $f(x)\equiv(x-a)g(x)$, with a polynomial $g$ of one degree less.

Each root therefore costs one degree, and a polynomial of degree $d$ can pay for at most $d$ roots. This is **Lagrange's theorem** on polynomials. It is true at a prime number of chairs. At eight chairs a root can still be taken out. But the next root need not be a root of what remains, because a product may be $0$ there although no factor is.

::: {.verse}
**Two Plates**

| Two plates are right when seven dine,
|     For one and six are fed.
| At eight she saw four faces shine.
|     "And two of you?" she said.
|
| Then three stood up, and five stood too,
|     And each had done his sum:
| "We come to one, so cake is due."
|     She wished they had not come.
:::

## At most does not mean exactly

Oliver concluded that at a prime there are two plates for each question with $x^2$. Alice sent every number of the seven chairs to its square.

![Figure 3. Seven chairs, and an arrow from each number to its square. Two arrows come to 1, to 2 and to 4. No arrow comes to 3, 5 or 6.](figs/03-en.svg)

The question $x^2\equiv2$ has the two answers $3$ and $4$. The question $x^2\equiv0$ has one. And $x^2\equiv3$ has none, although $7$ is a prime. The theorem says "at most". So Domgrun need never carry more than two plates up. She may have to carry both of them down again.

A second trap is the degree itself. At seven chairs $7x^3+x^2-1$ is the same as $x^2-1$, since $7x^3$ is always on chair $0$. The degree is the highest power whose number does not vanish at the modulus.

The theorem can also repair damaged messages. Suppose that Alice wants to send Domgrun two numbers, $3$ and $2$, down the speaking tube. The two have agreed on a way to do it. Two numbers $a$ and $b$ are made into the rule $ax+b$, which has degree $1$ at most, and Alice calls down its values at $x=0,1,2,3,4$, reckoned at seven. For $3x+2$ these are $2,5,1,4,0$. The tube crackles, and Domgrun hears $2,5,6,4,0$.

![Figure 4. The five values that Domgrun heard. Four of them lie on the rule 3x + 2 at seven, and one does not. The dashed ring is the place where it belongs.](figs/04-en.svg)

At most one of the five has gone wrong, so Domgrun looks for a rule $ax+b$ that goes through four of them. Could there be two such rules? Each of them misses only one value, so they would go through three values together. But their difference has degree $1$ at most, and so it has at most one root. Two different rules share one place, not three. So only $3x+2$ fits, and she has her two numbers. Compact discs and the square codes on tickets are read in a similar way when they have a scratch.

## The product of all chairs

After the cake Domgrun had the table with thirteen chairs to clear. "Multiply all the numbers from $1$ to $12$," she said to Oliver, "and tell me what is left over at thirteen." The product is written $12!$ and called "twelve factorial", and it is $479{,}001{,}600$. Oliver had started. Alice was only looking for pairs that undo each other.

![Figure 5. Thirteen chairs. Lines join two numbers with the product 1. Only 1 and 12 have no partner but themselves.](figs/05-en.svg)

There are $2\cdot7=14$, $3\cdot9=27$, $4\cdot10=40$, $5\cdot8=40$ and $6\cdot11=66$, and each of these is $1$ more than a multiple of $13$. Who is left? A number that undoes itself has $x^2\equiv1$. That is the question of the cake, and at a prime only $1$ and $12$ can have it. So $12!\equiv1\cdot12=12\equiv-1\pmod{13}$. In the same way $(p-1)!\equiv-1\pmod p$ for each prime $p$. This is **Wilson's theorem**.

| Chairs $n$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| What $(n-1)!$ leaves | 2 | 4 | 0 | 6 | 0 | 0 | 0 | 10 | 0 | 12 |

"Then it is a test," said Oliver. "If the last chair is left, the number is prime, and otherwise it is not." He was right, in both directions. If $n$ has a divisor $d$ between $1$ and $n$, this $d$ is one of the factors of $(n-1)!$. So the product is a multiple of $d$. If the last chair were left, the product would be $1$ less than a multiple of $n$. Now $n$ is a multiple of $d$, so it would also be $1$ less than a multiple of $d$. Both cannot be true.

He went off to test $101$. That takes nearly a hundred multiplications. Alice divided $101$ by $2$, $3$, $5$ and $7$, found no divisor, and knew it was prime, since two numbers with the product $101$ cannot both be $11$ or more. Oliver had got as far as $14$ by then, and his tea was cold.

## The road so far

![Figure 6. From the cake to Wilson's theorem.](figs/06-en.svg)

Domgrun fetched two more plates. She washed them twice before she did so, out of vexation.

::: {.verse}
**The Ones Who Were Left**

| The three took nine, the four took ten,
|     The five went off with eight,
| The two chose seven. It was then
|     Eleven found six, though late.
|
| And one and twelve were left alone
|     With nobody to hold.
| They have a partner of their own:
|     Themselves, if truth be told.
:::

The guest from chair $3$ did not want to lose his cake when the table with seven chairs came back. So he asked for it with $x^2\equiv2$, and there he is right, for $9$ is $2$ and one round. "And if the table had forty-nine chairs?" asked the professor, who was only passing through. There $9$ is $9$, and the guest is wrong by seven. But he is not wrong by much. Can an answer that is nearly right be made right?

## The mathematical secret

> **Degree.** The degree of a polynomial modulo $n$ is its highest power whose coefficient is not $0$ modulo $n$.
>
> **Taking out a root.** If $f(a)\equiv0\pmod n$, there is a polynomial $g$ of one degree less with $f(x)\equiv(x-a)g(x)\pmod n$.
>
> **Lagrange's theorem on polynomials.** Let $p$ be a prime. A polynomial of degree $d$ modulo $p$ has at most $d$ roots modulo $p$.
>
> **All chairs at once.** By Fermat's little theorem $x^{p-1}-1$ has the roots $1,2,\dots,p-1$, as many as it can have. If one takes them out one after the other, only the number $1$ is left. So $x^{p-1}-1\equiv(x-1)(x-2)\cdots(x-(p-1))\pmod p$. With $x=0$ this gives Wilson's theorem once more.
>
> **Wilson's theorem.** For $n\ge2$, $(n-1)!\equiv-1\pmod n$ exactly when $n$ is a prime.

How to read the signs: $f(x)$ is said "f of x" and stands for a polynomial, and $f(a)$ is its value when $a$ is put in for $x$. A coefficient is the number in front of a power. The sign $n!$ is the product $1\cdot2\cdots n$, and the dots say that all numbers between are factors too.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| At most $d$ roots | Domgrun and the two plates | Know when no more answers can come |
| Take out a root | Each root takes a degree with it | See why the count ends |
| Zero divisors | The third guest at the table of eight | See where the theorem stops |
| Few values fix a rule | The crackling speaking tube | Repair a message |
| Wilson's theorem | One and twelve without a partner | Know the product of all chairs |

## Think about it

1. Find all roots of $x^2+x$ at seven chairs and at six chairs. Why are there more than two at six?
2. At six chairs, for which $x$ is $x^3\equiv x$? Does this contradict Lagrange's theorem?
3. What does $18!$ leave at $19$? And what does $17!$ leave?

::: {.answers}
**Answers.** 1. $x^2+x=x(x+1)$. At seven it is $0$ for $0$ and $6$. At six it is $0$ for $0$, $2$, $3$ and $5$, because $2\cdot3=6$ and $5\cdot6=30$ are whole rounds, and also $3\cdot4=12$. Six is not a prime, so a product can be $0$ without a factor $0$. 2. For all six. The polynomial $x^3-x$ has degree $3$ and six roots. There is no contradiction, because the theorem speaks of primes only. 3. $19$ is a prime, so $18!\equiv-1\equiv18$. Since $18!=17!\cdot18$ and $18\equiv-1$, we have $-17!\equiv-1$, and $17!\equiv1$.
:::

## History notes

**A theorem and a judge.** John Wilson was the best student of his year at Cambridge. Later he went to the law and became a judge. His theorem was first published by Edward Waring, who named him as its author and gave no proof. Wilson had almost certainly guessed it from a number of examples. Lagrange gave the first proof in 1773, and he also showed the other direction, which Oliver had seen: if the last chair is left, the number is a prime. Leibniz seems to have known the result before all of them.

*Source: J. J. O'Connor and E. F. Robertson, "John Wilson", MacTutor History of Mathematics Archive.*

**When it fits twice.** At a prime $p$, the number $(p-1)!+1$ is a multiple of $p$. Now and then it is even a multiple of $p\cdot p$, and then $p$ is called a Wilson prime. The first is $5$, for $4!+1=25$. The next are $13$ and $563$. In 2012 Edgar Costa, Robert Gerbicz and David Harvey reported a search through all primes up to $20{,}000{,}000{,}000{,}000$. They found no fourth one. Whether there is one, nobody knew at that time, and a search up to a limit cannot tell.

*Source: Edgar Costa, Robert Gerbicz and David Harvey, "A search for Wilson primes", arXiv 1209.3436, 2012.*
