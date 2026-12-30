---
title: The Visitor with the Number 360
form: 2
quote: "I was told to bring everything that divides me, so I have left my brother at home."
by: "Number 360, in the waiting room"
---

The number 1 had been in the waiting room longer than anybody else, because everybody who came in took it for a hat stand. Under its three hats and a wet umbrella it sat quite still, with a small suitcase on its knees. Along the walls sat other numbers, stout ones and thin ones, and each of them had a suitcase too. A notice on the door said: OFFICE OF DIVISORS. PLEASE WHISPER.

Alice and Oliver had not meant to visit an office at all. They had met the number 360 on the road through the Bell Hills, where it had stopped for the fourth time to rub its hand, and they had helped it to carry its suitcase up to the door. Now they wanted to know what was in there that weighed so much.

A woman in felt slippers came along the corridor without a sound. This was the registrar. She explained in a whisper that nobody was asked for a name here, since a number is its own name. Behind her there were six counters. Each counter had one question, and it put the same question to every visitor.

"And what do they do with the answers?" whispered Alice.

"They write them down," the registrar whispered back. "One visitor, one question, one answer. By the evening you know a person rather well."

## One question for every number

![Figure 1. The six counters. Each one asks a single question. Below its question is the sign that mathematicians use for the answer.](figs/01-en.svg)

The question over the first counter was: how many divisors have you? A **divisor** of a number divides it and leaves no remainder. The divisors of 12 are 1, 2, 3, 4, 6 and 12, so the visitor 12 says "six", the clerk writes 6, and the next visitor steps up. The visitor 1 says "one", the visitor 5 says "two", and it goes on like that for ever, because the queue of the numbers has no end.

A question of this kind has a name. An **arithmetic function** is a rule that gives one answer, which is a number, for each of the numbers 1, 2, 3, ... The answer of the first counter for the number $n$ is written $\tau(n)$, with the Greek letter tau. So $\tau(12)=6$.

Oliver looked for the formula on the wall and did not find one. He thought that a function without a formula was like a cake without a recipe. But the counter had never promised a formula. It had promised an answer for everybody, one for each and always the same one, and nothing more is needed.

## What is in the suitcase?

Now it was the turn of 360. Oliver offered to help. He divided 360 by 1, by 2 and by 3, wrote down what went well, and saw that he would have to go on like this up to 360. He was at 17 when Alice opened the suitcase.

A number is a product of primes, and there is only one way to take it apart. Its suitcase holds these primes, each on its own block of wood, and equal ones as often as they occur. In the suitcase of 360 there were six blocks: 2, 2, 2, 3, 3 and 5. No wonder that it was heavy.

She tried her idea on a smaller case first. The number 12 was so kind as to lend its suitcase, with the blocks 2, 2 and 3. Take any divisor of 12, for example 4. Then $12=4\cdot3$. The primes of 4 and the primes of 3, put together, must be the primes of 12, since there is only one way to take 12 apart. So a divisor cannot bring in a block of its own. It is a small bag that has been packed from the suitcase. And each bag is a divisor, because the blocks that stay behind make up the other factor.

![Figure 2. All the bags that can be packed from the suitcase of 12. Go to the right for one more 2, and down for the 3. The large number is the product of the blocks.](figs/02-en.svg)

How many bags are there? You may take no 2, one 2 or two 2s, which are three choices. You may leave the 3 or take it, which are two choices. Each of the first goes with each of the second, and $3\cdot2=6$. The bag with nothing in it is the divisor 1. It looks like a mistake, but 1 does divide everything, and an empty bag fits into every suitcase.

One caution belongs here. The two blocks with a 2 look exactly alike, so it does not matter which of them you take. Whoever decides about each block separately, in or out, counts $2\cdot2\cdot2=8$ bags for 12, and has packed the same bag twice, two times over. What counts is how many you take of each kind.

For 360 there are four choices for the 2s, three for the 3s and two for the 5:

$$\tau(360)=4\cdot3\cdot2=24$$

Oliver was still at 17. He put down his pencil with dignity and said that he had been about to say so.

## The visitor behind

Behind 360 stood the number 361. Oliver now felt that he understood the business. A larger number has more in it, so it must have more divisors. He bet his sandwich on it.

The number 361 opened its suitcase, and there were two blocks in it: 19 and 19. That gives three bags, with no block, one block or two blocks. The answer was 3, and Alice ate the sandwich.

![Figure 3. The number of divisors for each number from 349 to 371. The bars of 360 and 361 are orange.](figs/03-en.svg)

| Visitor | Blocks in the suitcase | Choices | Divisors |
|---:|---|---|---:|
| 358 | 2, 179 | $2\cdot2$ | 4 |
| 359 | 359 | $2$ | 2 |
| 360 | 2, 2, 2, 3, 3, 5 | $4\cdot3\cdot2$ | 24 |
| 361 | 19, 19 | $3$ | 3 |
| 364 | 2, 2, 7, 13 | $3\cdot2\cdot2$ | 12 |

There is no order in this row of bars. No number before 360 has as many as 24 divisors, and its neighbour on the left, 359, is a prime and has 2. The size of a number does not decide how many divisors it has. The kinds of blocks in the suitcase do, and how often each kind occurs. A great many small blocks give many choices. Two heavy blocks give hardly any.

::: {.verse}
**In the Waiting Room**

| Three hundred sixty took a chair
|     And groaned, "My case is full!
| Three 2s it has, of 3s a pair,
|     A 5 wrapped up in wool."
|
| The next in line, one number more,
|     Had blocks both fat and few.
| "You've only three? I've twenty-four!"
|     The other said, "That's true.
|
| But every time that someone cries,
|     'Divide in equal parts!'
| It's you they wake, and you who rise.
|     I sleep till supper starts."
:::

What is the answer good for? Suppose that 360 chairs must stand in equal rows. Each divisor is one length for the rows, and there are 24 ways to do it. With 361 chairs you have three ways: one long row, one long column, or a square of 19 by 19. If somebody asks for rows of any other length, one must fetch or hide a chair.

## The sum and the strangers

The second counter wants the divisors added up. The sum has the sign $\sigma$, the Greek letter sigma, so $\sigma(12)=1+2+3+4+6+12=28$. This clerk is interested in weight and has a pair of scales on the desk.

The third counter asks something else: how many strangers have you? Two numbers are **strangers** if their suitcases have no prime in common. The word in the books is **coprime**. The visitor 12 stands in a ring of 12 lamps, numbered from 1 to 12. The lamp of each stranger goes on, and the clerk counts the lights.

![Figure 4. On the left, the divisors of 12 laid end to end. On the right, the lamps from 1 to 12. The strangers of 12 have light.](figs/04-en.svg)

The lamps 1, 5, 7 and 11 are on, so $\varphi(12)=4$. This sign is the Greek letter phi. In the row of lamps for 12 all the lights except 1 happen to be primes, and one could think that "coprime" is a finer word for "prime". It is not. The numbers 8 and 9 are strangers, for one has only 2s and the other has only 3s, and neither of them is a prime. Being a prime is something that you can be by yourself. To be strangers there must be two of you. And the number 1, with its empty suitcase, is a stranger to everybody. That may be why it was taken for a hat stand.

## Two bells and three stamps

At the fourth counter there are two bells. The small one rings once for each *kind* of prime in the suitcase, and the large one rings once for each *block*. For 360 the small bell rings 3 times and the large bell 6 times. In signs, $\omega(360)=3$ and $\Omega(360)=6$, a small and a large omega. The two bells ring equally often exactly when no block occurs twice. Such a number is called **squarefree**, because two equal blocks $p$ and $p$ would make the square $p^2$ a divisor.

![Figure 5. Four suitcases. When the two bells agree, the stamp says plus or minus. When they do not agree, the stamp says nothing.](figs/05-en.svg)

The fifth clerk has three stamps: plus, minus and nothing. She looks into the suitcase. If two blocks are equal, she takes the third stamp, and the answer is $0$. If all are different, she counts them. An even number of blocks gives plus, which is $1$, and an odd number gives minus, which is $-1$. The empty suitcase has 0 blocks, and 0 is even, so $\mu(1)=1$. The sign is the Greek letter mu.

Oliver watched 360 get its $0$ and thought that the clerk had gone to sleep. But $0$ is an answer, just as "nobody" is an answer to the question who has eaten the soup. For what purpose anyone needs these three stamps, the registrar would not say yet. She only said that one day, when somebody had taken too much away, they would be glad of them. In the afternoon the same clerk uses a second rule, $\lambda$, the Greek lambda. Then equal blocks do not trouble her: she counts all the blocks and stamps plus for even and minus for odd. So 12, with three blocks, gets $\mu(12)=0$ in the morning and $\lambda(12)=-1$ after lunch.

The last counter has the hardest hearing. It listens for one kind of prime only. A suitcase with the blocks 2, 2, 2 passes, and a suitcase with a 2 and a 3 gives $0$. For 8, though, the clerk does not write 2. He writes the logarithm of 2. A logarithm is a measure that turns multiplying into adding: since $12=2\cdot2\cdot3$, we have $\log12=\log2+\log2+\log3$. With the sign $\Lambda$, a large lambda, the divisors 2, 4 and 3 of 12 bring $\log2$, $\log2$ and $\log3$, and the other three divisors bring $0$. Together they make $\log12$. The clerk who hears only one prime at a time has heard the whole number after all.

## A page from the office

Alice asked for the answers to the first twelve visitors and put them side by side.

![Figure 6. The answers of five counters for the numbers 1 to 12. In each row, a stronger blue is a larger answer. In the last row, blue is plus, orange is minus and grey is 0. The green frames mark the primes.](figs/06-en.svg)

Do not learn this table by heart. Look at the green frames. In each of them it is the same story: 2 divisors, a sum one more than the number, strangers one fewer than the number, one ring of the bell, and a minus. A prime $p$ has only one block, so it can pack only two bags, $1$ and $p$. All the numbers before it are strangers to it, since none of them can contain $p$. Between the frames the colours jump about.

At the end of the corridor there were three small windows, and nobody stood in front of them. The clerk in the first says $1$ to everybody. The second says to each number the number itself. The third says $1$ to the visitor 1, and to all the others $0$. These functions are written $1$, $\mathrm{id}$ and $\varepsilon$. Oliver thought that the three could be sent home. The registrar was so shocked that she nearly spoke aloud. Nobody sends the number 0 home because it adds nothing, she whispered, and nobody would build an adding machine without it.

| Counter | What the clerk looks at | 12 | 360 |
|---|---|---:|---:|
| 1. $\tau$ | the bags that can be packed | 6 | 24 |
| 2. $\sigma$ | the sum of all the bags | 28 | 1170 |
| 3. $\varphi$ | the lamps of the strangers | 4 | 96 |
| 4. $\omega$ and $\Omega$ | kinds, and blocks | 2 and 3 | 3 and 6 |
| 5. $\mu$ and $\lambda$ | plus, minus or nothing | $0$ and $-1$ | $0$ and $1$ |
| 6. $\Lambda$ | one kind of prime only | 0 | 0 |

## The road so far

![Figure 7. The way through the office.](figs/07-en.svg)

The waiting room emptied. The number 360 packed its blocks for the last time and stepped out into the evening. Somebody had pinned a sheet of paper to the hat stand:

::: {.verse}
**Rules for Visitors**

| Bring your primes and bring them all,
| Twins as well, however small.
| Pack a bag, and leave the rest:
| That's a divisor, neatly dressed.
| Large or little, do not boast.
| Many kinds can pack the most.
| Have you twins? Then do not weep
| If the stamp appears to sleep.
| Take your hat, but shake its hand:
| Number 1 is not a stand.
:::

Six times on that day 360 had opened its suitcase, and six times it had put everything back. Oliver, whose hand still hurt from the carrying, found this badly arranged. The suitcase of 8 is light, and so are the suitcases of 9 and 5, and $8\cdot9\cdot5=360$. Must one ask the whole number? Or could one send the three light ones to three clerks at the same time, and put the answers together at the end?

## The mathematical secret

> **Definition.** An **arithmetic function** gives a number $f(n)$ for each positive integer $n=1,2,3,\ldots$
>
> Let $n=p_1^{a_1}p_2^{a_2}\cdots p_r^{a_r}$ with different primes $p_1,\ldots,p_r$ and $a_i\ge1$.
>
> **Number of divisors:** $\tau(n)=(a_1+1)(a_2+1)\cdots(a_r+1)$.
>
> **Sum of divisors:** $\sigma(n)=\displaystyle\sum_{d\mid n}d$. **Euler's function:** $\varphi(n)$ is the number of $k$ with $1\le k\le n$ that are coprime to $n$.
>
> **Prime counts:** $\omega(n)=r$ and $\Omega(n)=a_1+\cdots+a_r$.
>
> **Möbius function:** $\mu(1)=1$, $\mu(n)=(-1)^r$ if all $a_i=1$, and $\mu(n)=0$ if some $a_i\ge2$. **Liouville function:** $\lambda(n)=(-1)^{\Omega(n)}$.
>
> **Von Mangoldt function:** $\Lambda(n)=\log p$ if $n=p^a$ with $a\ge1$, and $\Lambda(n)=0$ otherwise.
>
> **The small windows:** $1(n)=1$, $\mathrm{id}(n)=n$, and $\varepsilon(1)=1$, $\varepsilon(n)=0$ for $n>1$.

How to read the signs: $p_1^{a_1}$ says that the prime $p_1$ lies in the suitcase $a_1$ times. The little number $r$ is the number of kinds. A tall line as in $d\mid n$ means "$d$ divides $n$", and $\sum_{d\mid n}$ means "add over all the divisors $d$ of $n$". The $+1$ in $a_1+1$ is the choice to take none. The power $(-1)^r$ is $1$ for an even $r$ and $-1$ for an odd $r$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Arithmetic function | A counter with one question | Give each number one answer |
| Divisor | A small bag from the suitcase | Count without trying each number |
| $\sigma$ | Bags on the scales | Compare a number with its divisors |
| Coprime | Two suitcases with no block in common | Count the strangers, $\varphi$ |
| $\omega$ and $\Omega$ | A small and a large bell | Find numbers with equal blocks |
| $\mu$ | Three stamps | Correct what was counted twice |

## Think about it

1. The number 175 has the suitcase 5, 5, 7. Which answers does it share with 12, and why? Name one counter where the two get different answers.
2. Oliver wants a visitor with exactly 2 divisors, one with 3, and one with 1. What do their suitcases look like?
3. Most numbers have an even number of divisors, because the divisors come in pairs: 3 goes with 4 in $12=3\cdot4$. Which numbers have an odd number of divisors?

::: {.answers}
**Answers.** 1. Both have one kind twice and another kind once. So the count of the divisors is 6, the bells ring 2 and 3 times, and the stamps are $0$ and $-1$ for both. These clerks look at the pattern of the blocks and not at the primes. The sum of the divisors is different: it is 248 for 175 and 28 for 12. 2. Two divisors: a single block, so the number is a prime. Three divisors: two equal blocks, as in 9 or 361. One divisor: the empty suitcase, which only 1 has. 3. The squares. A divisor is its own partner only when it is multiplied by itself, as 6 in $36=6\cdot6$, and then one divisor is left over. So 361 has three.
:::

## History notes

**A city with 5,040 houses.** In the *Laws* of the philosopher Plato, the speakers plan a city. It is to have 5,040 land-holders, because that number contains so many divisions. It can be divided by each number from 1 to 10, and that is useful in war for the parts of the army, and in peace for taxes and contracts. In all it has 60 divisors. Of the numbers up to 12, only 11 fails. Even that is easily healed, says the speaker: take two houses away. And 5,038 is indeed $11\cdot458$. The first counter of the office would have liked this city.

*Source: Plato, "Laws", Book 5, 737e to 738b, and Book 6, 771c, translated by R. G. Bury, Perseus Digital Library.*

**A right angle of 100 parts.** In the 1790s, France made new measures with tens and hundreds. A right angle was to have 100 degrees and the full circle 400. The mathematician Laplace had a watch changed to decimal time and used the new units in his great book on the sky. Hardly anybody followed him. The number 360 has 24 divisors, and 400 has 15. Whoever has to cut a circle into three, six, nine or twelve equal parts is glad of a 3 in the suitcase, and 400 has none.

*Source: MacTutor History of Mathematics, J. J. O'Connor and E. F. Robertson, "Decimal time and angles".*
