---
title: The Guard Who Can Be Fooled
form: 2
quote: "I ask each of them the same question. It is a good question. By now they are practising it on the stairs."
by: "The guard, stamping a badge"
---

Beside the door was a window, and at the window stood a queue of numbers. They all wanted work. Behind the hill each lock needs two primes, so whoever wants to sit in a lock must first be tested by the guard. He had a stamp, a box of badges and one question. When it was the turn of $7$, he asked for the remainder of $2^6$. "One," said $7$, for $64=9\cdot7+1$, and got a badge.

Then came $9$, and the guard asked for the remainder of $2^8$. That is $256=28\cdot9+4$. "Four," said $9$. The guard shut the window in front of him. $9$ knocked and wanted to know which divisor had been found. None, said the guard. He had not looked for one, and he had no time for hobbies.

Alice was standing right beside them. A number above $1$ that is not prime is called **composite**. How can he know that a number is composite if he has not found anything that divides it?

![Figure 1. The window beside the door. Each number n gets one question: what does 2 to the power n − 1 leave when you divide by n?](figs/01-en.svg)

## One question for each number

For the number $n$ the guard asks for the remainder of $2^{n-1}$ modulo $n$. The exponent is always one less than the number. We know from the price list that such a power is cheap, even for long numbers. So let us send the first odd numbers to the window and write down what they say.

| $n$ | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 | 21 | 23 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Remainder of $2^{n-1}$ | 1 | 1 | 1 | **4** | 1 | 1 | **4** | 1 | 1 | **4** | 1 |

$9$, $15$ and $21$ do not say $1$, and these three are the only composite numbers in the row. All the primes say $1$. That may be an accident of small numbers. So before we believe the guard, we want to know why a prime *must* say $1$.

## The same chairs in another order

Take the prime $7$ and a round table with the places $0$ to $6$. On the places $1$ to $6$ sit six guests, and $0$ stays empty. Now each guest multiplies his place by $3$ and moves to the remainder. The guest from $1$ goes to $3$, the one from $2$ goes to $6$, and the one from $3$ goes to $2$, because $9=7+2$.

![Figure 2. Each guest at the table with 7 places goes from x to 3x. Afterwards the six chairs are full again, with other guests on them.](figs/02-en.svg)

The six guests now sit on $3,6,2,5,1,4$. These are the same six chairs. No two guests meet on one chair: if $3x$ and $3y$ were the same place, then $7$ would divide $3\cdot(x-y)$. A prime that divides a product divides one of its two parts. But $7$ does not divide $3$, and it does not divide a difference of two of the places $1$ to $6$ either. Nobody lands on $0$, for the same reason.

Now multiply all six places, once before the move and once after it. The same chairs give the same product:

$$(3\cdot1)(3\cdot2)(3\cdot3)(3\cdot4)(3\cdot5)(3\cdot6)\equiv1\cdot2\cdot3\cdot4\cdot5\cdot6\pmod7$$

On the left there are six threes too many, so $3^6\cdot720\equiv720$. May we cancel the $720$? The two sides stand on the same place, so $7$ divides their difference, $720\cdot(3^6-1)$. The prime $7$ must then divide one of the two parts. It does not divide $720$, for it divides none of the places $1$ to $6$. So it divides $3^6-1$, and that means $3^6\equiv1$. Check: $729=104\cdot7+1$. In the same way one may cancel a factor at any table with $n$ places, if the factor has no common divisor with $n$.

Neither the $7$ nor the $3$ was special here. The table may have $p$ places for any prime $p$, and the factor may be any $a$ that $p$ does not divide. The guests always find the same chairs again, and always $p-1$ factors $a$ are left over. So $a^{p-1}\equiv1\pmod p$. This is **Fermat's little theorem**.

But what if $n$ is composite? With $9$ places and the factor $3$, the guests from $1$, $4$ and $7$ sit down on the same chair, and two others land on $0$.

![Figure 3. The same game with 9 places. Eight guests share three chairs, because 3 and 9 have a common divisor.](figs/03-en.svg)

With the factor $2$ all goes well at the table with $9$ places, and each guest has his own chair. But then the product of the places is $40{,}320$, and that is a multiple of $9$. So the line above now only says $0\equiv0$, whatever the power $2^8$ is. We cannot cancel, the argument says nothing about the power, and the remainder may be $4$.

## The evening at the door

So the guard knows it like this. If $9$ were prime, it would have to say $1$. It says $4$. So it is composite, and nobody needed a divisor for that. This is the **Fermat test**, and the number $a$ in the question is called the **base**.

Alice and Oliver had bought their power the evening before, and now they knew what it was good for. For the door they had found

$$2^{2021026}\equiv414{,}493\pmod{2{,}021{,}027}$$

That is not $1$. So the number on the door is composite, and nobody should knock. This is certain, although we have no divisor in our hands. The plate asks for the smaller part, and the power is silent about it. A base that proves in this way that $n$ is composite is called a **witness**. In court a witness has seen who did it. This one swears that something is wrong with the number, but not what.

![Figure 4. Two answers and what they are worth. Whoever does not say 1 is certainly not prime. Whoever says 1 may be prime.](figs/04-en.svg)

## A badge for 341

Oliver was already reading the rule backwards. Whoever says $1$ is prime, he said, and he offered to hold the stamp.

The next one in the queue was $341$. The remainder of $2^{340}$? "One," said $341$, and Oliver stamped. But $341=11\cdot31$. How does it get to $1$? It has a short cut: $2^{10}=1024=3\cdot341+1$. After ten steps the power of $2$ is back at $1$, so after $340=34\cdot10$ steps it is at $1$ again.

Fermat's theorem says that primes answer $1$. It does not say that nobody else does. A composite number that still says $1$ for the base $a$ is a **pseudoprime** to the base $a$. The guard has been fooled by one before, and so he has a second question. He asks $341$ about $3^{340}$, and it says $56$. The badge has to be given back.

How often does this happen? Here are all the odd numbers from $3$ to $9999$, each asked with the base $2$.

| Odd numbers from $3$ to $9999$ | How many |
|---|---:|
| Primes that say $1$ | 1,228 |
| Pseudoprimes that say $1$ | 22 |
| All others, sent away | 3,749 |

So $22$ out of $1250$ badges are false, fewer than two in a hundred. And Oliver now had a plan: if one question is good, all questions together must be perfect.

## 561 has learned everything

The next one was $561$. It was a well-brought-up number. $2^{560}$? One. $4^{560}$? One. $5^{560}$? One. The guard asked it with each base from $1$ to $560$ that has no common divisor with $561$. There are $320$ of these, and it said $1$ each time and got $320$ badges. The other bases, such as $3$, do give it away, for $3^{560}$ leaves $375$. But whoever asks with $3$ has a divisor in his hand already, and then no power is needed. When $561$ had its last badge it made a bow, a deep one, with all that tin on its chest, and fell into three parts.

::: {.verse}
**The Best Pupil**

| It had an answer, clear and quick,
|     For every question there.
| It wore its badges, three rows thick,
|     And bowed with modest air.
|
| The guard looked down. Across the floor
|     He saw three numbers stray:
| Eleven, three, and by the door
|     The seventeen rolled away.
:::

![Figure 5. 561 after its bow. The parts are 3, 11 and 17.](figs/05-en.svg)

How can a number do that? Look at the parts, each at its own small table. Take a base $a$ that has no common divisor with $561$. Start on $1$ and multiply by $a$ again and again. At the table with $3$ places Fermat's theorem says that after $2$ steps we stand on $1$ again. With $11$ places this happens after $10$ steps, and with $17$ places after $16$. And now the exponent: $560=280\cdot2=56\cdot10=35\cdot16$. After $560$ steps all three tables are at $1$ at the same moment.

![Figure 6. The powers of a on the three small tables inside 561. Each dot is one step, and the orange dot is the place 1, where we start. After 560 steps each walk has made whole rounds, so all three stand at 1.](figs/06-en.svg)

So for each such base $a$ the number $a^{560}-1$ is divisible by $3$, by $11$ and by $17$. These are three different primes, so it is divisible by their product $561$. And $1$ is the answer. A composite number $n$ that says $1$ for each base without a common divisor with $n$ is called a **Carmichael number**. The recipe is Korselt's rule: take different primes, multiply them, and for each part $p$ the number $p-1$ must divide $n-1$. Here are the three smallest.

| $n$ | Parts $p$ | $p-1$ | $n-1$ |
|---:|---|---|---|
| 561 | 3, 11, 17 | 2, 10, 16 | 560 = 280 · 2 = 56 · 10 = 35 · 16 |
| 1105 | 5, 13, 17 | 4, 12, 16 | 1104 = 276 · 4 = 92 · 12 = 69 · 16 |
| 1729 | 7, 13, 19 | 6, 12, 18 | 1728 = 288 · 6 = 144 · 12 = 96 · 18 |

If one of the numbers $p-1$ does not fit, the trick fails: at $341$ the $31$ needs $30$ steps, and $30$ does not divide $340$. Below $10{,}000$ there are only seven Carmichael numbers. But since 1994 it is proved that they never end.

Oliver asked whether the guard could not take a base like $3$ then, one that shares a part with the number. With $561$ such a base is easy to find. But if a Carmichael number has only parts with a hundred digits, nobody can hope to hit one of them by chance.

## The road so far

![Figure 7. From one question to the numbers that know every answer.](figs/07-en.svg)

::: {.verse}
**Two Answers**

| "Not one," it said. So shut the door,
|     It is no prime, and that is all.
| We need not ask it any more
|     Nor find the part that made it fall.
|
| "It's one," it said. Then wait and see,
|     For primes say one, but others may.
| A badge is not a guarantee:
|     One hung on three-four-one today.
:::

The guard swept $561$ together and set it at the end of the queue. The test is still a good one, he said. If a number does not say $1$, that is a proof. If it says $1$, that is a good reference. Most composite numbers fall at the first question, and it costs only one power. It annoyed him only that some numbers know each answer by heart. Alice thought that perhaps the question was not sharp enough, for it hears only the last word of a long calculation. Is there a question for which even $561$ cannot prepare?

## The mathematical secret

> **Fermat's little theorem:** if $p$ is prime and $p$ does not divide $a$, then $a^{p-1}\equiv1\pmod p$.
>
> **Fermat test:** let $1<a<n$. If $a^{n-1}\not\equiv1\pmod n$, then $n$ is composite, and $a$ is a witness. If $a^{n-1}\equiv1$, the test decides nothing. If $n$ is composite and still $a^{n-1}\equiv1$, then $n$ is a pseudoprime to the base $a$, and $a$ is called a liar for $n$.
>
> **Carmichael number:** a composite $n$ with $a^{n-1}\equiv1\pmod n$ for each $a$ with $\gcd(a,n)=1$.
>
> **Korselt's rule:** a composite $n$ is a Carmichael number if and only if it is a product of different primes and $p-1$ divides $n-1$ for each prime $p$ that divides $n$.

How to read the signs: $\not\equiv$ means that the remainders are different. $\gcd(a,n)$ is the greatest common divisor of $a$ and $n$. If it is $1$, the two numbers have no common part. "Composite" means above $1$ and not prime.

The tale showed one half of Korselt's rule: numbers built like this say $1$ each time. The other half says that there are no other Carmichael numbers. We take it on trust here. It needs a walk that visits all places except $0$ of a table with $p$ places, and such a walk will come back later in this chapter.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Fermat's little theorem | The same six chairs with other guests | Know what a prime must answer |
| Fermat test | One question at a window | Send away composite numbers without a divisor |
| Witness | Somebody who swears that something is wrong, but not what | Prove that a number is composite |
| Pseudoprime | $341$ with a badge | Not to mistake a yes for a proof |
| Carmichael number | Three small tables that stop at $1$ together | See why this question is not enough, whichever bases one takes |

## Think about it

1. The number $15$ says $4$ to the base $2$. What does it say to the base $4$, and why was that to be expected before a long calculation?
2. $2821=7\cdot13\cdot31$. Is it a Carmichael number? What if one puts $29$ in place of $31$?
3. Can a product of only two different primes be a Carmichael number? Try to fit $q-1$ into $n-1$ for the larger part $q$.

::: {.answers}
**Answers.** 1. It says $1$. For $4^2=16$ leaves $1$, so each even power of $4$ leaves $1$, and $14$ is even. 2. Yes: $2820=470\cdot6=235\cdot12=94\cdot30$. With $29$ one gets $2639$, and $2638$ divided by $28$ leaves $6$. Each part must fit. 3. No. Let $n=p\cdot q$ with $p<q$. Then $n-1=p\cdot(q-1)+(p-1)$. If $q-1$ divided this, it would also divide $p-1$, and that is a smaller number and not $0$. So a Carmichael number has at least three parts.
:::

## History notes

**A list without an end.** On 18 October 1640 Pierre de Fermat wrote to Bernard Frenicle that a prime $p$ always divides $a^p-a$. For us this is the same as the $1$ at the window, if $p$ does not divide $a$. In 1899 Alwin Korselt wrote down the rule for the numbers that share this property without being prime. In 1910 Robert Carmichael pointed to $561$ and wrote that the list of such numbers might be continued without end. "Might" was the right word, for nobody could prove it. Computers found $105{,}212$ of them up to $10^{15}$, but a count is no proof. In 1994 the proof of William Alford, Andrew Granville and Carl Pomerance appeared: they never end.

*Source: W. R. Alford, A. Granville and C. Pomerance, "There are infinitely many Carmichael numbers", Annals of Mathematics 139 (1994), page 703.*
