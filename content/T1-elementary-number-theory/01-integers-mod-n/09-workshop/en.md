---
title: Domgrun's Kitchen Workshop
form: 2
quote: "I took off the hands. People kept telling the soup that it was late."
by: "Domgrun, about the kitchen clock"
---

The hands of the kitchen clock lie in a drawer with the corks. The face with its twelve numbers was still good, so it became a tray, as wide as a cartwheel. On the morning after the club evening it lay on the big table. Beside it stood thirteen cups, a ball of kitchen string, two baking tins and two jars of beans, a white sort and a red one. Domgrun said that a chair may do its guest a favour, but a cup does not. Whoever comes in may try them.

## The laboratory

### 1. Strings from cup to cup

Put a cup on each of the twelve numbers of the clock. The thirteenth is cup $0$ and stands beside it. That makes a table with thirteen places. Now choose a multiplier, for example $5$. From each cup $k$ a string goes to cup $5k$, with the rounds of $13$ taken off: from $1$ to $5$, from $5$ to $25-13=12$, from $12$ to $60-52=8$, and from $8$ to $40-39=1$. There the string is back where it began, and four cups are tied together in a loop. From cup $0$ no string leads to another cup, because $5\cdot0=0$.

::: {.play #cup-strings}
![](figs/01-en.svg)

**Can you make a loop of five cups?** The multiplier $5$ makes loops of four. Say first which other one you would try. Then choose it, here or on paper, and count the cups of one loop.

On paper it goes like this. Draw a clock face and choose a multiplier from $1$ to $12$. Begin at $1$, multiply, take off thirteens, and draw a line to the number that comes out, until the line is back at $1$. Then begin again at a number that has no line yet.
:::

This is what comes out. Read it after your guess.

| Multiplier | Cups in each loop | Number of loops |
|---|---:|---:|
| 1 | 1 | 12 |
| 12 | 2 | 6 |
| 3, 9 | 3 | 4 |
| 5, 8 | 4 | 3 |
| 4, 10 | 6 | 2 |
| 2, 6, 7, 11 | 12 | 1 |

There is no loop of five, and there are never two loops of different length on the same clock. The multiplier $5$ shows why. Its first loop is $1,5,12,8$. Multiply all four by $2$ and you get $2,10,11,3$. This is a loop too, for in it each cup is again $5$ times the one before. It also has four different cups, because the step "times $2$" can be undone at thirteen. So each loop is a copy of the loop through cup $1$. The twelve cups are shared out into equal loops, and the length of a loop must divide $12$. Five does not.

![Figure 1. Three other multipliers on the same clock: six loops of two, four loops of three, and one loop through all twelve cups.](figs/02-en.svg)

In the words of the club, the loop through cup $1$ is a subgroup, the other loops are its cosets, and the length is the order of the multiplier. If you go twelve steps, you have gone round a whole number of times on each clock. That is Fermat's little theorem, $a^{12}\equiv1\pmod{13}$.

### 2. Raisins in a baking tin

You need a baking tin for small cakes, or an egg box, or squares on paper. Lay a raisin in the hole in the upper left corner. Then go one row down and one column to the right, and lay the next one there. If you fall out at the bottom, go on at the top. If you fall out on the right, go on at the left. Stop when you come to a hole that has a raisin already. Domgrun has a tin with $3$ rows of $4$ holes and one with $4$ rows of $6$. In which one does each cake get a raisin?

![Figure 2. The raisins with their numbers. In the small tin all twelve holes are filled. In the large one the walk is back in the corner after twelve raisins, and twelve holes stay empty.](figs/03-en.svg)

| Tin | Holes | Raisins until the walk is back | Empty holes |
|---|---:|---:|---:|
| 3 by 4 | 12 | 12 | 0 |
| 4 by 5 | 20 | 20 | 0 |
| 4 by 6 | 24 | 12 | 12 |
| 6 by 9 | 54 | 18 | 36 |

Each raisin has two addresses, its number modulo the rows and its number modulo the columns. The walk is back in the corner when its number is a multiple of both, and the first time is the least common multiple. For $3$ and $4$ that is $12$, so all holes are used. This is the Chinese remainder theorem in raisins. For $4$ and $6$ it is $12$ as well, but there are $24$ holes. Count the rows and the columns from $0$. At each step row and column both change from even to odd or back, also when you fall out, because $4$ and $6$ are even. So a hole in an even row and an odd column never gets a raisin. Domgrun bakes these cakes for people who do not like raisins.

### 3. Beans on a turning tray

Set five saucers in a ring on a round tray. Lay one bean on each, white or red as you like. There are $2^5=32$ ways to do it. Now turn the tray by one saucer, and again, and write down each time what stands before you. How many different pictures does one tray give?

![Figure 3. Above: a tray with five saucers. It shows five different pictures, and the fifth turn brings back the first. Below: a tray with four saucers, white and red in turn. After two turns it looks as at the start.](figs/04-en.svg)

With five saucers there are only two possibilities. If all beans are of one sort, the picture never changes. Otherwise you get five different ones. The pictures of one tray stand in a loop, as the cups did, and five turns always bring the first picture back. Suppose that it comes back for the first time after $L$ turns. From there everything repeats itself, so it is back after $L$, $2L$, $3L$ turns and so on, and at no other time. It is back after five turns, so $5$ is one of these numbers, and $L$ divides $5$. But $5$ is a prime and has only the divisors $1$ and $5$. The two trays with one sort stand alone, and the other $32-2=30$ pictures come in groups of five.

| Saucers $n$ | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|
| $2^n-2$ | 2 | 6 | 14 | 30 | 62 | 126 |
| Divided by $n$ it leaves | 0 | 0 | **2** | 0 | **2** | 0 |

With four saucers a loop can also have length $2$, as in the picture, and then the groups are not all full. The proof needs a prime number of saucers, but there may be as many sorts of beans as you like. With $a$ sorts of beans and $p$ saucers there are $a^p$ pictures, $a$ of them stand alone, and $p$ divides $a^p-a$. This is Fermat's little theorem once more, and this time it comes from counting pictures.

## Puzzles

The first three can be done standing. For the last three sit down.

1. What is the last digit of $7^{2026}$?
2. On a slip of paper stands $11!=39{,}916{,}\blacksquare00$. Where the black square is, soup has fallen on a digit. Which digit is it? You need not multiply. Ask what the number leaves at nine, and remember that $10\equiv1\pmod9$.
3. Domgrun lays eggs in rows of three, and one is left over. In rows of four and in rows of five one is left over too. In rows of seven none is left. How many eggs has she at least?
4. At the table with eleven chairs each guest raised his number to the third power. Oliver ended on chair $2$. On which chair had he begun? Find a power that undoes the third power.
5. At nine chairs, multiply all units. Do the same at twelve chairs. Once $-1$ comes out and once $1$. Why?
6. Which tables have exactly two units?
7. Seventeen cups stand in a ring, and strings go from $k$ to $ak$. Which lengths can a loop have, if cup $0$ is left out? Find a multiplier for loops of two, and one for loops of four.
8. $25\cdot25=625$ ends in $25$. Find all numbers from $0$ to $999$ whose square ends in the number itself, on all three digits. Use $1000=8\cdot125$.
9. Karrdom drops a card and picks it up. After that he shuffles all $52$ cards in the other way: the pack is cut into halves of $26$, but now the top card comes to the second place. Count the places from $1$ to $52$. The card on place $k$ comes to place $2k$, and if that is too large, take off $53$. After how many shuffles is the pack as before? You need only a few powers of $2$.

::: {.answers}
**Answers.**

1. At ten the powers of $7$ are $7,9,3,1$, and then they begin again. Since $2026=506\cdot4+2$, the last digit is $9$.
2. Because $10\equiv1$, each number leaves at nine the same as the sum of its digits. $11!$ contains the factor $9$, so it leaves $0$. The digits that can be read add up to $28$, and the next multiple of nine is $36$. The digit is $8$.
3. The number leaves $1$ at $60$, for $60$ is the least common multiple of $3$, $4$ and $5$. Try $1$, $61$, $121$ and so on at seven. They leave $1,5,2,6,3,0$, so it is the sixth of them, $301=43\cdot7$.
4. Chair $7$. By Fermat's little theorem the tenth power of each number but $0$ is $1$, so the exponents count modulo $10$. Because $3\cdot7=21=2\cdot10+1$, the seventh power undoes the third: $2^7=128\equiv7$. Test: $7^3=343=31\cdot11+2$.
5. Each unit meets its inverse in the product and disappears with it. Only those remain that undo themselves. At nine they are $1$ and $8$, and the product is $8\equiv-1$. At twelve all four undo themselves, and $1\cdot5\cdot7\cdot11=385=32\cdot12+1$.
6. The tables with $3$, $4$ and $6$ chairs. The number $\varphi(n)$ is the product of the $\varphi(p^k)=p^{k-1}(p-1)$ for the prime powers that make up $n$. So if a prime $p$ divides $n$, then $p-1$ divides $\varphi(n)$, and for $\varphi(n)=2$ only the primes $2$ and $3$ can occur in $n$. If $8$ or $9$ divided $n$, then $\varphi(8)=4$ or $\varphi(9)=6$ would divide $2$. There remain $2,3,4,6,12$, with $1,2,2,2,4$ units.
7. The lengths are divisors of $16$, thus $1,2,4,8,16$, and all of them occur. Loops of two come from $16\equiv-1$. Loops of four come from $4$, because $4^2=16\equiv-1$ and so $4^4\equiv1$. The other one is $13$.
8. We need $x(x-1)\equiv0$ at $8$ and at $125$. Two neighbours have no common divisor, so one of them takes the whole prime power. At each dial $x$ is thus $0$ or $1$, and there are four answers. Twice $0$ gives $0$, and twice $1$ gives $1$. For $1$ at $125$ and $0$ at $8$, go through $1,126,251,376$. At eight they leave $1,6,3,0$, so it is $376$. For $0$ at $125$ and $1$ at $8$, go through $125,250,375,500,625$. They leave $5,2,7,4,1$, so it is $625$. Test: $376^2=141{,}376$ and $625^2=390{,}625$.
9. After $52$ shuffles. We look for the order of $2$ at the prime $53$. It divides $52$, so it is $1,2,4,13,26$ or $52$. $2^4=16$, $2^{13}\equiv30$ and $2^{26}\equiv30^2=900\equiv-1$. If the order were less than $52$, it would divide $4$ or $26$, and one of these powers would be $1$.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| Which chair does a sum or a product come to? | Any member of the class may be used | Exponents may not be reduced modulo $n$ |
| When can "times $a$" be undone? | When $\gcd(a,n)=1$. There are $\varphi(n)$ such $a$ | A factor that cannot be undone may not be cancelled |
| How many answers has $ax\equiv b\pmod n$? | None, or exactly $\gcd(a,n)$ | Divide $n$ too when you cancel |
| What do two dials say together? | One place modulo $mn$ | Only if $m$ and $n$ have no common divisor |
| How many roots has a polynomial of degree $d$? | At most $d$ | Only at a prime |
| Can a root at $p$ be made a root at $p^2$? | Yes, in exactly one way, if $f'(a)$ is a unit | If $f'(a)\equiv0$, there are $p$ lifts or none |
| How does one reach a very large power? | By squaring, with the binary digits of the exponent | Take the remainder after each product |
| After how many steps is one back at $1$? | After the order of $a$, a divisor of $\varphi(n)$ | Not every divisor must occur |

::: {.verse}
**The Clock without Hands**

| The clock has lost its hands, and so
|     It cannot tell the time.
| The cups that stand there do not know
|     And wait to hear it chime.
|
| A string may tie up two or four,
|     Or go through all the ring.
| But five it never ties, nor more
|     Than twelve upon a string.
|
| So wind the string up. Let it be.
|     The cups go on their shelf.
| And who wants five at once for tea
|     Must wash one up himself.
:::

## The next door

In the evening Domgrun wanted her cups back. Alice still had the list of the strings, and she stopped at the multipliers $2$, $6$, $7$ and $11$. There a single string had been enough for the whole clock. With $2$ it goes to

$$1,2,4,8,3,6,12,11,9,5,10,7$$

and home. So each number from $1$ to $12$ is a power of $2$ at thirteen, and one number has made all the others. The salt had not managed that at ninety-seven chairs. It took threes and came home after half of them.

Oliver wanted to try other tables, first seven cups and then eight. At seven the multiplier $2$ makes two loops, and $3$ makes one through all. At eight he took the units $1$, $3$, $5$ and $7$. Whatever he chose, each string was back after two cups at most.

![Figure 4. Seven cups with the multipliers 2 and 3, and the four units of eight with the multiplier 3. Only in the middle does one string go through all.](figs/05-en.svg)

Domgrun hung the clock on its nail and laid the hands back in the drawer. Oliver kept one piece of string in his pocket, for he wanted to know it exactly. If you multiply by the same number again and again, do you visit each place before you come home? And how can one see it in the number, before one has gone the whole way?
