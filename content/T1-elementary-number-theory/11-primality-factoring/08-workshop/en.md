---
title: The Workshop at the Window
form: 2
quote: "Back at four. If you are prime, wait. If you are not, you have had a nice walk."
by: "Notice on the closed window"
---

The guard had gone down to the factory to fetch straw, and that takes an afternoon. On his chair lay the stamp, the box of badges and a bag of dried beans, which he counts when nobody comes. Seven cups were drying on the window sill. Outside stood the queue as always. Somebody has to sit on the chair until four o'clock, and you are here. Alice and Oliver help you. She calls the visitors, and he writes the slips with the questions.

## The laboratory

### 1. The folded strip

Four visitors want a badge: $2047$, $1729$, $577$ and $1105$. Only one of them is prime. You ask a visitor $n$ with a small number, the base. With the base $2$ the machine calculates $2^{n-1}$ modulo $n$. It begins with the odd part of $n-1$ as the exponent, squares again and again, and prints every remainder on a strip of paper. For $1105$ we have $1104=16\cdot69$, so it begins with $2^{69}$ and squares four times. But the four have folded their strips, politely, so that you see only the last number.

::: {.play #folded-strip}
![](figs/01-en.svg)

**Which of the four is prime, and how many questions do you need?** Look at the folded strips for the base $2$ and make a guess. Then unfold them, and ask with another base if you need to.

On paper it is a game with somebody who has not read this page. You copy the eight strips that stand at the end of the answers, each on its own piece of paper with the visitor and the base, and fold them so that only the last number can be seen. The other one may unfold three strips and must then name the prime. If the name is right, he or she has won, and if not, you have won.
:::

Read on when you have made your guess. In a prime's strip the number before the first $1$ is $n-1$, unless the strip begins with $1$. That is the place to look at, and the fold hides it. All that a folded strip for the base $2$ shows is its length and the $1$ at the end.

Unfolded, the strip of $1729$ has $1065$ in this place, and the strip of $1105$ has $781$. Both are false roots, so both visitors are composite. If you take $1$ away from a false root, you even find parts: $\gcd(1064,1729)=133$ and $\gcd(780,1105)=65$.

$2047$ gets through with the base $2$ although its strip is unfolded. The base $3$ stops it, for there the last number is $1013$. So your strips have shown for certain that three visitors are composite. That $577$ is prime you know only because we told you that one of them is.

### 2. A hundred beans, less nine

Take $100$ beans, or coins or small biscuits, and lay them as a square, ten rows of ten. Now take away nine, a square of three times three in one corner. There are $91$ left. Can they be laid as a rectangle, with no bean left over and more than one row? You need no division, only push!

![Figure 1. The three short rows are turned and stand at the side. There are still 91 beans.](figs/02-en.svg)

Seven rows still have ten beans each. The three rows with the gap have seven each. Turn these three, so that they become three columns of seven, and put them at the side. Now there are seven rows of thirteen, so $91=7\cdot13$. No divisor was tried.

Do the same with other odd numbers. Lay the smallest square that has at least so many beans, and see whether the beans that are too many make a square themselves. If not, take the next larger square.

| Beans | Square that fits | Less the square | Rectangle |
|---:|---:|---:|---|
| 91 | $10\cdot10$ | $3\cdot3$ | $7\cdot13$ |
| 77 | $9\cdot9$ | $2\cdot2$ | $7\cdot11$ |
| 119 | $12\cdot12$ | $5\cdot5$ | $7\cdot17$ |
| 97 | $49\cdot49$ | $48\cdot48$ | $1\cdot97$ |

The last line needs $2401$ beans, so better do not lay it. It gives a single row, which every odd number has. Could $97$ have a rectangle with more rows? Two rows are impossible, because $97$ is odd. With three rows or more, each row has at most $32$ beans. The side of the square lies in the middle between the sides of the rectangle, as $10$ lies between $7$ and $13$. So here it would be at most $17$. The squares from $10\cdot10$ to $17\cdot17$ are too large by $3$, $24$, $47$, $72$, $99$, $128$, $159$ and $192$, and none of these is a square. So $97$ is prime. For a large prime this way takes much too long.

### 3. The cup that leaves nobody out

Put seven cups in a circle and number them from $0$ to $6$, with paper if you have no pen for cups. Lay a bean in cup $1$. In each move, multiply the number of the cup by $3$, take away sevens until the result is below $7$, and carry the bean there. Which cups does the bean visit before it comes back to $1$? Then do it with nine cups. Can you find any step that visits all of them except $0$?

![Figure 2. With seven cups the step "times 3" visits every cup except 0. With nine cups "times 2" leaves out 3 and 6.](figs/03-en.svg)

| Step | times 2 | times 3 | times 4 | times 5 |
|---|---:|---:|---:|---:|
| Seven cups: visited, without 0 | 3 | **6** | 3 | **6** |
| Nine cups: visited, without 0 | 6 | 2, then stuck in 0 | 3 | 6 |

With nine cups you may try every step up to $8$, and none visits all eight. The cups $3$ and $6$ hold multiples of $3$, and $9$ is one too. A bean that gets there comes only to multiples of $3$ and never to $1$ again. So a round that visits everybody and comes home is possible only if the number of cups has no such trap, and that means that it is prime.

Now take eleven cups and the step "times $2$". The bean needs ten moves for its round, and you could count them all. Or you look only three times. After ten moves the bean must be on $1$, and it is, because $2^{10}=1024=93\cdot11+1$. If the round were shorter, it would fit into the ten moves two, five or ten times. Then the bean would also be on $1$ after $5$ moves or after $2$. But after $5$ it is on $10$, and after $2$ on $4$. So the round is full, and $11$ is prime. This is the certificate of tale 5, laid with cups.

## Puzzles

The first ones are easy. For the last three it helps to sit down.

1. The guard sells $3^{100}$ modulo $101$. How many products must he do, if he squares and uses the stairs that he needs? What is the remainder?
2. $15$ comes to the window. What does it answer to the old question $a^{14}$ with the base $4$, and what with the base $2$? Does it get a badge?
3. An odd visitor $n$ is asked for $2^{n-1}$ and answers $64$. What do you know about $n$, and what do you still not know?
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
4. $1$ to any power is $1$. $90$ is $-1$ on this table, and the exponent $90$ is even, so $1$ comes out again. Every odd $n$ passes with the bases $1$ and $n-1$, so they say nothing.
5. Ten. $4^{10}=1{,}048{,}576$, and $4^9$ is still below a million. The questions must be drawn by chance each time.
6. "Take the step times $2$. $12$ is made of $2$ and $3$ only." Then one checks $2^{12}\equiv1$, and at the half $2^6\equiv12$, and at the third $2^4\equiv3$. The last two are not $1$, so the round is full and $13$ is prime.
7. $93^2=8649$ is too large by $16=4^2$. So $8633=(93-4)(93+4)=89\cdot97$.
8. The common prime is $\gcd(8633,9797)$. Divide with remainders: $9797-8633=1164$, then $8633=7\cdot1164+485$, $1164=2\cdot485+194$, $485=2\cdot194+97$, and $97$ divides $194$. So the prime is $97$, and $9797=97\cdot101$.
9. $2^3=8$ lies in it. $15=3\cdot5$, so $2\cdot4=8$ steps are full rounds, and $3\cdot3=9=8+1$. The exponent $3$ opens the box: $8^3=512$ leaves $2$. So the slip on the box tells everybody how to open it. With $15$ this happens for each exponent that can be used. Such an exponent $e$ must be odd, and $e\cdot e$ is one more than a multiple of $8$ for each odd $e$, as $9$, $25$ and $49$ show.
10. She uses her private exponent first. $4^7$ leaves $16$, and she sends $4$ together with $16$. Everybody raises $16$ to the public power $3$ and gets $16^3=4096=124\cdot33+4$, so $4$. Only somebody who knows the $7$ could have made the $16$ that fits. For $33$ anybody can find the $7$, so for a true signature the number must be long. True signatures also follow further rules, as true boxes do.

**The eight strips of the first game.** They end at the exponent $n-1$.

| Visitor | Strip for the base 2 | Strip for the base 3 |
|---|---|---|
| 2047 | 1, 1: stays | 1565, 1013: **out** |
| 1729 | 645, 1065, 1, 1, 1, 1, 1: **out** | 664, 1, 1, 1, 1, 1, 1: **out** |
| 577 | 512, 186, 553, 576, 1, 1, 1: stays | 65, 186, 553, 576, 1, 1, 1: stays |
| 1105 | 967, 259, 781, 1, 1: **out** | 1093, 144, 846, 781, 1: **out** |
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
|     Not only what comes last.
| A visitor may slip past two,
|     And yet three holds him fast.
|
| The beans can find a hidden pair,
|     The cups can prove there's none.
| So keep them both beside the chair
|     Before the day is done.
:::

## The next door

At four the guard came back with a cartload of straw. He looked at the badges and was content. Only one slip on the table was not in order. Oliver had wanted to write the old question on it, whether $n$ divides $2^{n-1}-1$. He had been in a hurry and had left something out, and now it said there: *Does $n$ divide $2^n-1$?* For $n=1$ that is so, but $1$ divides everything. The question is about the numbers above $1$. An even $n$ cannot do it, because $2^n-1$ is odd.

He had already asked some odd visitors, one after the other.

| $n$ | 3 | 5 | 7 | 9 | 11 | 13 | 15 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Remainder of $2^n$ modulo $n$ | 2 | 2 | 2 | 8 | 2 | 2 | 8 |

If $n$ divides $2^n-1$, the remainder is $1$. The primes all say $2$, and that is easy: the power before was $1$, and it was doubled once. But the others did not say $1$ either.

![Figure 3. The remainder of 2 to the power n for the odd numbers from 3 to 35. The line at 1 stays empty.](figs/04-en.svg)

Oliver went on up to $99$ and found nobody. The guard could examine any single visitor for him, at the price of one power. But the slip asked about all of them, and the queue has no end. Alice put the slip into her pocket. What does one do with a riddle that fits none of the tools?
