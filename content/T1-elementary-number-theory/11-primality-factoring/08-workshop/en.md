---
title: The Workshop at the Window
form: 2
quote: "Back at four. If you are prime, wait. If you are not, you have had a nice walk."
by: "Notice on the closed window"
---

The guard had gone down to the factory to fetch straw, and that takes an afternoon. On his chair lay the stamp, the box of badges and a bag of dried beans, which he counts when nobody comes. Seven cups were drying on the window sill. Outside stood the queue as always. Somebody has to sit on the chair until four o'clock, and you are here.

## The laboratory

### 1. The folded strip

Four visitors want a badge: $2047$, $1729$, $577$ and $1105$. Only one of them is prime. You ask a visitor $n$ with a small number, the base. The question $2$ means that the machine calculates $2^{n-1}$ modulo $n$. It begins with the odd part of $n-1$ as the exponent, squares again and again, and prints every remainder on a strip of paper. But the four have folded their strips, politely, so that you see only the last number.

::: {.play #folded-strip}
![](figs/01-en.svg)

**Which of the four is prime, and how many questions do you need?** Look at the folded strips for the question $2$ and make a guess. Then unfold them, and ask another question if you need one.

On paper it is a game for two. One of you copies the strips from the table below, each on its own piece of paper, and folds them so that only the end can be seen. The other one points at a visitor, unfolds, and says "out" or "stay". Whoever sends the prime away has lost.
:::

This is what the strips say. Read it after your guess.

| Visitor | Strip for the question 2 | Strip for the question 3 |
|---|---|---|
| 2047 | 1, 1: stays | 1565, 1013: **out** |
| 1729 | 645, 1065, 1, ...: **out** | 664, 1, ...: **out** |
| 577 | 512, 186, 553, 576, 1, 1, 1: stays | 65, 186, 553, 576, 1, 1, 1: stays |
| 1105 | 967, 259, 781, 1, 1: **out** | 1093, 144, 846, 781, 1: **out** |

Folded, all four look alike, because each strip for $2$ ends with $1$. The fold hides the place where one can see the difference. In a prime's strip the number before the first $1$ is $n-1$, unless the strip begins with $1$. At $1729$ there stands $1065$ instead, and at $1105$ there stands $781$. They even betray parts: $\gcd(1064,1729)=133$ and $\gcd(780,1105)=65$.

$2047$ gets through the question $2$ unfolded as well, so one question is not enough. Two are, for these four. Your strips have shown for certain that three visitors are composite. That $577$ is prime you know only because we told you that one of them is.

### 2. A hundred beans, less nine

Take $100$ beans, or coins or small biscuits, and lay them as a square, ten rows of ten. Now take away nine, a square of three times three in one corner. There are $91$ left. Can they be laid as a rectangle, with no bean left over and more than one row? Do not count. Push!

![Figure 1. The three short rows are turned and stand at the side. Nothing was added and nothing was taken away.](figs/02-en.svg)

Seven rows still have ten beans each. The three rows with the gap have seven each. Turn these three, so that they become three columns of seven, and put them at the side. Now there are seven rows of thirteen, so $91=7\cdot13$. No divisor was tried.

Do the same with other odd numbers. Lay the smallest square that has at least so many beans, and see whether the beans that are too many make a square themselves. If not, take the next larger square.

| Beans | Square that fits | Less the square | Rectangle |
|---:|---:|---:|---|
| 91 | $10\cdot10$ | $3\cdot3$ | $7\cdot13$ |
| 77 | $9\cdot9$ | $2\cdot2$ | $7\cdot11$ |
| 119 | $12\cdot12$ | $5\cdot5$ | $7\cdot17$ |
| 97 | $49\cdot49$ | $48\cdot48$ | $1\cdot97$ |

The last line needs $2401$ beans, so better believe it. Between $10\cdot10$ and $48\cdot48$ there is no square that fits. The first one that does gives a single row, and a single row is what every odd number has. A rectangle with more rows would have shown up earlier, for the side of its square is the middle between its own two sides, as $10$ is between $7$ and $13$. So $97$ has no other rectangle, and it is prime. This way shows it, but slowly. For primes the beans are a bad tool, and a guard with one power is a good one.

### 3. The cup that leaves nobody out

Put seven cups in a circle and number them from $0$ to $6$, with paper if you have no pen for cups. Lay a bean in cup $1$. In each move, multiply the number of the cup by $3$, take away sevens until the result is below $7$, and carry the bean there. Which cups does the bean visit before it comes back to $1$? Then do it with nine cups. Can you find any step that visits all of them except $0$?

![Figure 2. With seven cups the step "times 3" visits every cup except 0. With nine cups "times 2" leaves out 3 and 6.](figs/03-en.svg)

| Step | times 2 | times 3 | times 4 | times 5 |
|---|---:|---:|---:|---:|
| Seven cups: visited, without 0 | 3 | **6** | 3 | **6** |
| Nine cups: visited, without 0 | 6 | 2, then stuck in 0 | 3 | 6 |

With nine cups you may try every step up to $8$, and none visits all eight. The cups $3$ and $6$ hold multiples of $3$, and $9$ is one too. A bean that gets there comes only to multiples of $3$ and never to $1$ again. So a round that visits everybody and comes home is possible only if the number of cups has no such trap, and that means that it is prime.

Now take eleven cups and the step "times $2$". The bean needs ten moves, and you could count them all. Or you look only twice. $10=2\cdot5$, so a round that is too short would stand on $1$ after $5$ moves or after $2$. After $5$ it stands on $10$, after $2$ on $4$. That is enough, and it would still be enough if there were more cups than the kitchen can hold.

## Puzzles

The first ones are easy. For the last three it helps to sit down.

1. The guard sells $3^{100}$ modulo $101$. How many products must he do, if he squares and uses the stairs that he needs? What is the remainder?
2. $15$ comes to the window. What does it answer to the old question with the base $4$, and what with the base $2$? Does it get a badge?
3. A visitor $n$ answers the question $2^{n-1}$ with $64$. What do you know about $n$, and what do you still not know?
4. $91$ asks politely to be examined only with the bases $1$ and $90$. Why should you refuse?
5. A composite number passes one random Miller-Rabin question with a chance of at most $\frac14$. How many independent questions bring the chance below one in a million?
6. Write the letter for $13$: a step, and the few moments at which one must look.
7. A lock carries $8633$. Open it with beans in your head.
8. A second lock carries $9797$, and it has a prime in common with the lock of puzzle 7. Find both its primes without trying any divisor.
9. A small box has the number $15$ and says: raise to the power $3$. Somebody has locked the letter $2$ in it. What lies in the box? Which exponent opens it, and what is wrong with this box?
10. Alice has a box too, with the number $33$, the public exponent $3$ and the private exponent $7$. How can she use it to sign the number $4$, so that everybody can see that it comes from her?

::: {.answers}
**Answers.**

1. $100=64+32+4$. There are six squares and two further products, so eight. The remainder is $1$, as Fermat says, because $101$ is prime.
2. $4^{14}$ leaves $1$, for $4^2=16$ already does. With $4$ it would get a badge. $2^{14}=16{,}384$ leaves $4$, and so it gets none.
3. $n$ is composite, because a prime other than $2$ would say $1$. You know no divisor. $91$ is such a visitor, for example.
4. $1$ to any power is $1$. $90$ is $-1$ on this table, and the exponent $90$ is even, so $1$ comes out again. Every odd number passes with these two bases, so they say nothing.
5. Ten. $4^{10}=1{,}048{,}576$, and $4^9$ is still below a million. The questions must be drawn by chance each time.
6. "Take the step times $2$. $12$ is made of $2$ and $3$ only." Then one checks $2^{12}\equiv1$, and at the half $2^6\equiv12$, and at the third $2^4\equiv3$. The last two are not $1$, so the round is full and $13$ is prime.
7. $93^2=8649$ is too large by $16=4^2$. So $8633=(93-4)(93+4)=89\cdot97$.
8. The common prime is $\gcd(8633,9797)$. Divide with remainders: $9797-8633=1164$, then $8633=7\cdot1164+485$, $1164=2\cdot485+194$, $485=2\cdot194+97$, and $97$ divides $194$. So the prime is $97$, and $9797=97\cdot101$.
9. $2^3=8$ lies in it. $15=3\cdot5$, so $2\cdot4=8$ steps are full rounds, and $3\cdot3=9=8+1$. The exponent $3$ opens the box: $8^3=512$ leaves $2$. So the slip on the box tells everybody how to open it. With $15$ this happens for each possible exponent.
10. She uses her private exponent first. $4^7$ leaves $16$, and she sends $4$ together with $16$. Everybody raises $16$ to the public power $3$ and gets $16^3=4096=124\cdot33+4$, so $4$. Only somebody who knows the $7$ could have made the $16$ that fits. For $33$ anybody can find the $7$, so for a true signature the number must be long. True signatures also follow further rules, as true boxes do.
:::

Puzzle 10 is what Alice was missing on the stairs. Locking and signing are the same walk, begun at the other end.

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| What does a power cost? | Square and square again: about two products for each binary digit of the exponent, at most | Take the remainder after each product, or the numbers become endless |
| Is $n$ composite? | If $a^{n-1}$ does not leave $1$, yes, for each $a$ that $n$ does not divide | A $1$ proves nothing: $341$, and $561$ for every base without a common divisor |
| How does one ask better? | Miller-Rabin: look at the place before the first $1$ | Draw the base by chance, and ask several times |
| How does one prove that $n$ is prime? | A walk with $n-1$ steps, checked at a few moments | One must know the primes in $n-1$ |
| How does one find a part? | Tiles, hidden steps, two walkers | Each has numbers on which it is stuck |
| How does one lock with a public rule? | $c\equiv m^e$, and $c^d\equiv m\pmod{pq}$ | Two large primes, drawn by chance. That nobody can take $pq$ apart quickly is not proved |

::: {.verse}
**Before Four O'Clock**

| Unfold the strip and read it through,
|     And do not trust the end.
| A number that is good at two
|     May not be good, my friend.
|
| The beans can find a hidden pair,
|     The cup can prove there's none.
| And he who sits upon this chair
|     Must know which job is done.
:::

## The next door

At four the guard came back with a cartload of straw. He looked at the badges and was content. Only one slip on the table was not in order. Oliver had wanted to write the old question on it, whether $n$ divides $2^{n-1}-1$. He had been in a hurry and had left something out, and now it said there: *Does $n$ divide $2^n-1$?*

He had already sent visitors to it, one after the other.

| $n$ | 3 | 5 | 7 | 9 | 11 | 13 | 15 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Remainder of $2^n$ | 2 | 2 | 2 | 8 | 2 | 2 | 8 |

To divide, the remainder would have to be $1$. The primes all say $2$, and that is easy: the power before was $1$, and it was doubled once. But the others did not say $1$ either.

![Figure 3. The remainder of 2 to the power n for the odd numbers from 3 to 35. The line at 1 stays empty.](figs/04-en.svg)

Oliver went on up to $99$ and found nobody. The guard could examine any single visitor for him, at the price of one power. But the slip did not ask about one visitor. It asked about all of them, and the queue has no end. The tiles did not help, nor did the cup, nor the box. Alice put the slip into her pocket. What does one do with a riddle that fits none of the tools?
