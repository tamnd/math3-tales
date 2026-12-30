---
title: Why the Box Stayed Shut
form: 2
quote: "A good lock is one that I can explain to a burglar over tea. He usually goes home early."
by: "The guard, pouring a second cup"
---

On the underside of the iron box Alice found a slip with instructions for use. They were short. "Write your letter as a number that is smaller than mine. Raise it to the power $65537$. Put the remainder in the slit. Anybody may do this."

Oliver thought it careless. If everybody knows how to lock something, then everybody also knows how to unlock it. With his front door it was like that. One turned the key to the right to close it, and to the left to open it.

The guard brought four cups of tea and sat down with them. He said that they had been looking at the finest product of the factory all night, and that he would explain it, with everything that was secret about it. It would not help them.

How can a rule be known to all, and the way back only to one?

![Figure 1. The box. Anybody may lock a letter with its number, and one single person can open it.](figs/01-en.svg)

## A small box to look into

For practice there was a small box with the number $33$. Its instructions said: raise to the power $3$. Alice's letter was the $7$. She calculated $7^3=343=10\cdot33+13$, so she put $13$ into the slit.

How does one get back from $13$ to $7$? She looked at the walk with the step "times $7$" on the table with $33$ places. After one step it stands on $7$, that is the letter. After three steps it stands on $13$. And it goes on: $25$, $10$, $4$, and with the tenth step it is on $1$. With the eleventh it is on $7$ again.

![Figure 2. The walk "times 7" on the table with 33 places. After 3 steps the letter is locked, after 21 steps it is open again.](figs/02-en.svg)

So one does not go back at all. One goes on, forward, until the round is full and the letter comes along once more! The owner of the box raises $13$ to the power $7$. $13$ was three steps, and seven times three steps are $21$, two full rounds and one step. $13^7$ leaves $7$. It is open.

But why did he know that $7$ is the right power, although he had never seen the letter? Because $33=3\cdot11$. At the hidden table with $3$ places each round is full after $2$ steps, and at the one with $11$ places after $10$ steps, as Fermat says. After $2\cdot10=20$ steps both are full, and with them the round at the large table, **whatever the letter is**. $3\cdot7=21$ is one more than $20$. If a letter happens to stand on $0$ at a hidden table, it stays there in any case, and so nothing goes wrong there either.

## The same with larger numbers

The next box had the number $3233$ and the power $17$. Alice wanted to send $65$. The left machine squared four times and multiplied once more by $65$.

| Exponent | 1 | 2 | 4 | 8 | 16 | 17 |
|---|---:|---:|---:|---:|---:|---:|
| Remainder modulo $3233$ | 65 | 992 | 1232 | 1547 | 789 | **2790** |

She put $2790$ into the slit. Who wants to open it needs a number $d$, so that $17\cdot d$ steps are full rounds and one step more. The owner knows that $3233=61\cdot53$. So the rounds are full after $60\cdot52=3120$ steps. A division with remainders, the same as for the greatest common divisor, gives him $d=2753$, since

$$17\cdot2753=46\,801=15\cdot3120+1$$

And $2790^{2753}$ leaves $65$. That is how **RSA** works, named after Ron Rivest, Adi Shamir and Leonard Adleman. The pair $3233$ and $17$ is the **public key**, and it stands on the box. The $2753$ is the **private key**. An ordinary key is one piece of metal for both. Here there are two numbers, and with the one for locking you cannot open.

Oliver asked why he should not calculate the $2753$ himself. He knew the $17$. He knew the $3233$ too. He was missing only the $3120$, and for that he would have needed the $61$ and the $53$. With $3233$ that is a matter of minutes. With $617$ digits he was standing where he had been standing all night: in front of a product that nobody could take apart.

![Figure 3. Everybody can go from the letter to the locked number. For the way on, one needs the two primes.](figs/03-en.svg)

By the way, the owner has a further advantage. He can calculate at the two hidden tables separately and put the results together. By the price list a power at a table with half as many digits costs an eighth, and two eighths are a quarter.

## Oliver builds a lock

By noon Oliver had made a lock of his own. He had taken two excellent primes with letters from the shelf, $1009$ and $1013$, and stamped the product on it: $1{,}022{,}117$. He had chosen neighbours because he thought that they would hold together better.

Alice looked at the number, laid one square of tiles, and gave him back both primes. $1011^2$ is too large by $4$, and $4$ is a square. So $1{,}022{,}117=(1011-2)(1011+2)$. The lock was still warm from the stamp.

::: {.verse}
**Good Neighbours**

| He took two primes from side by side,
|     He thought: They have one heart.
| One tile too much, one look inside,
|     And there they were, apart.
|
| So if you want a lock to last,
|     Then do not choose a pair
| That holds its hands. Go wide and fast,
|     And draw them anywhere.
:::

Now it was clear why the night had been so long. The factory knows Alice's tiles, the "perhaps" and the two pairs of shoes. It builds its locks so that each of them gets stuck.

| What opens a lock | A lock that falls to it | How the factory avoids it |
|---|---|---|
| The two primes are close together | $1{,}022{,}117=1009\cdot1013$ | draw both by chance, then they lie far apart |
| $p-1$ has small primes only | $2{,}021{,}027$, since $1008\mid5040$ | a large prime drawn by chance hardly ever has this |
| One prime is small | $2{,}021{,}027$ again, $45$ rounds | both primes have more than $300$ digits |
| Two locks have the same prime | $3233$ and $4087$ | draw afresh for each lock |

The last line is the most annoying. One does not have to take either of the two apart. $\gcd(3233,4087)=61$, and both are open, by a calculation that Euclid could have done.

![Figure 4. Two boxes that have one prime in common betray each other.](figs/04-en.svg)

And the old door? It was the first work of the factory, the guard said, made when digits were still expensive.

## Easy in one direction

To make a lock, the factory needs two primes with more than $300$ digits. Where do they come from? One draws an odd number by chance and brings it to the window. At this size about one in $355$ odd numbers is prime. The guard asks each of them, and almost all of them fall at the first question. A computer does this in a moment.

So everything they had learned since the first evening was in this box. A power is cheap, even with a huge exponent. Whether a number is prime can be found out quickly, without finding a divisor. To multiply two primes is a line of work. But to get the two back from the product is, as far as anybody knows, so much work that nobody has ever managed it with a number like the one on the box.

![Figure 5. Asking is quick, multiplying is quick, taking apart is slow.](figs/05-en.svg)

"As far as anybody knows" is a small remark with a large meaning. Nobody has proved that there is no quick way. There is only the experience that many clever people have looked for one, for a long time. The largest number of this kind whose factorization we have read of has $250$ digits. It was finished in February 2020, after a computing time of $2700$ years for a single processor core. One had used many at once.

And there is a machine that could do it, only not yet. In 1994 Peter Shor found a method for a quantum computer that finds the length of a round quickly, and with it the parts. To this day, at the end of 2026, nobody has a quantum computer large enough for such a box. But the factories are already changing their locks. In August 2024 the American office for standards published a new rule for exchanging keys, called ML-KEM. It does not use products of primes any more.

## The road so far

![Figure 6. From the price of a multiplication to a lock that anybody may close.](figs/06-en.svg)

::: {.verse}
**Instructions for Use**

| Go round and round, and never back.
|     The letter comes again
| When all the steps along the track
|     Make rounds, and one more then.
|
| The rule for locking hangs outside
|     For all the world to see.
| Two primes are all I have to hide,
|     And they are all the key.
:::

In the evening Alice wrote a letter to the owner of the box, whoever he was. She thanked him for the good lock. She changed it into numbers, raised them to the power $65537$, one after the other, and pushed the slip through the slit. It fell softly on other slips. Nobody on this side of the hill could read it any more, not even Alice.

On the stairs she stopped. Anybody may put something into this box. So how was the owner to know that it came from her? She had forgotten to sign it, and she did not know how one signs a number.

## The mathematical secret

> **RSA keys:** let $p\ne q$ be primes, $n=pq$, and let $e$ and $d$ be positive with $ed\equiv1\pmod{(p-1)(q-1)}$. Then $(n,e)$ is the public key and $d$ is the private key.
>
> **Lock and open:** a letter is a number $m$ with $0\le m<n$. Locked it is $c\equiv m^e\pmod n$, and it is opened by $c^d\equiv m\pmod n$. This holds for each such $m$.
>
> **Security:** whoever knows $p$ and $q$ can calculate $d$. No quick method is known for finding $p$ and $q$ from $n$ on the computers of today if the primes are large and drawn by chance. That there is none has not been proved.

How to read the signs: $n$ is the number on the box, $e$ the power for locking and $d$ the power for opening. $1008\mid5040$ means that $1008$ divides $5040$.

Why does one get back exactly $m$? Write $ed=1+k(p-1)(q-1)$. If $p$ does not divide $m$, then $m^{p-1}\equiv1\pmod p$, and so $m^{ed}=m\cdot(m^{p-1})^{k(q-1)}\equiv m\pmod p$. If $p$ divides $m$, both sides are $0$ modulo $p$. The same holds for $q$. So $p$ and $q$ both divide $m^{ed}-m$, and since they are different primes, $n$ divides it too.

One warning belongs to it. What we have shown is the bare lock. If somebody guesses that your letter is "yes" or "no", he locks both himself and compares. That is why real programs mix chance numbers into each letter before they lock it, by fixed rules, and one should not build such a program oneself.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| RSA | Do not go back, go on until the round is full | Lock with a rule that everybody may know |
| Public and private key | The slip on the box and the number in the owner's head | Get letters from people one has never met |
| Weak locks | Two neighbours who hold hands | Know how one must not choose primes |
| Common prime | Two boxes that betray each other | Check keys with one gcd |
| Easy there, hard back | A minute to multiply, longer than a life to take apart | Understand what the safety rests on, and that it is not proved |

## Think about it

1. A box has the number $55=5\cdot11$ and the power $3$. Which power opens it?
2. In the small box with $33$, somebody sends the letter $3$. It has a common divisor with $33$. Does it come out right all the same, and why?
3. What if the factory stamped not only $n$ on the box, but also $(p-1)(q-1)$, as a service to the customers?

::: {.answers}
**Answers.** 1. The rounds are full after $4\cdot10=40$ steps. We look for $3d$ that is one more than a multiple of $40$: $3\cdot27=81=2\cdot40+1$. So $d=27$. 2. Yes. $3^3=27$, and $27^7$ leaves $3$. At the hidden table with $3$ places the letter stands on $0$ and stays there, and at the one with $11$ places Fermat's rule holds as usual. 3. Then everybody could calculate $d$ exactly as the owner does, and the box would be open to all. One would even get the primes: $(p-1)(q-1)=n-(p+q)+1$ gives the sum $p+q$, and from sum and product one finds both.
:::

## History notes

**Three thousand eight hundred million years.** Rivest, Shamir and Adleman sent in their paper in April 1977. In it stands a table of how long it would take to take a number apart, with the best method they knew and one step in each millionth of a second. For $200$ digits it gives $3.8\cdot10^9$ years, and that is the length they recommend. In February 2020 a number with $250$ digits was taken apart, by many computers and with a better method. The authors had written honestly that they had no proof for their lock, only the long experience of others. That is still how it stands, and that is why the number on the box is longer today.

*Source: R. L. Rivest, A. Shamir and L. Adleman, "A Method for Obtaining Digital Signatures and Public-Key Cryptosystems". P. W. Shor, "Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer" (first version 1994). Notice "Factorization of RSA-250" of 28 February 2020. NIST, FIPS 203, 13 August 2024.*
