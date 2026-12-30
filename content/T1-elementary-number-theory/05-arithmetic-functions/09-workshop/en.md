---
title: The Night Shift
form: 2
quote: "By day they ask what a number is worth. By night I only ask it to lift its feet."
by: "The broom of the Office of Divisors"
---

At night the Office of Divisors belongs to the night clerk. He wears two pairs of socks, one over the other, so as not to be louder than the registrar, and he goes from counter to counter with a lamp and tries out what has been invented there during the day. He was not surprised when Alice and Oliver climbed in through the window. "Mind the coins," he said.

On the floor of the hall lay thirty of them, in three rows. On a table beside them stood a bowl of macaroni and buttons, and next to it lay a list of the number plates of all the cars in the street. Whoever is still awake may try the things out.

## The laboratory

### 1. Thirty coins

Each coin has a sun on one side and a moon on the other, and at the beginning all the suns are on top. Now thirty walkers go past, one after the other. Walker 1 turns every coin. Walker 2 turns every second coin, that is 2, 4, 6 and so on. Walker 3 turns every third one, and it goes on like this until walker 30, who turns only the coin 30.

::: {.play #night-coins}
![Figure 1. The thirty coins after the walkers 1 and 2. The moons on the even coins have gone back to suns.](figs/01-en.svg)

**First question.** Which coins show the moon when all thirty walkers have gone past? Write down your guess, and then let them go.

**Second question.** Start again. This time you choose who goes. At the end only the coin 1 may show the moon. Whom do you send?

On paper: lay thirty coins in rows of ten, heads up, and write the numbers below them. You are all the walkers yourself. For the second question begin at the left, and go to the next coin only when the coin before it is right.
:::

Read on when you have made your guess. A walker turns a coin if his number divides the number of the coin. So the coin $n$ is turned as many times as $n$ has divisors, and this is the question of the first counter.

| Coin | The walkers who turn it | Turns | On top in the end |
|---:|:---|---:|:---|
| 6 | 1, 2, 3, 6 | 4 | sun |
| 9 | 1, 3, 9 | 3 | moon |
| 12 | 1, 2, 3, 4, 6, 12 | 6 | sun |
| 16 | 1, 2, 4, 8, 16 | 5 | moon |
| 30 | 1, 2, 3, 5, 6, 10, 15, 30 | 8 | sun |

Five moons are left, on 1, 4, 9, 16 and 25. The reason is the folded strip. The divisors come in pairs, $d$ with $n/d$, and a pair of turns undoes itself. Only if $n$ is a square is there a divisor which is its own partner, and that one turn is left over.

In the second question you have no choice, once you have begun. Walker 1 must go, or else the coin 1 stays a sun. Now the coin 2 is wrong, and later walkers cannot reach it, so 2 must go. In the same way 3 must go. The coin 4 has been turned by 1 and by 2, so it shows the sun again, and 4 must stay at home. The coin 6 has been turned by 1, 2 and 3, so 6 must go. In the end these have gone:

$$1,2,3,5,6,7,10,11,13,14,15,17,19,21,22,23,26,29,30$$

They are the numbers whose suitcase has no two equal blocks, exactly those that get a plus or a minus at the fifth counter. The stamps add up to 0 at each coin after the first, so there are as many plus walkers there as minus walkers. Together that is an even number, and the coin comes back to the sun.

### 2. Rings of macaroni

This needs only the kitchen: short macaroni, buttons with large holes, and thread. Take five pieces each time and tie them to a ring. How many different rings with five pieces are there, if it does not matter where a ring begins? And how many with six?

First calculate, then thread. For five pieces there are $2^5=32$ strings. The turn by 0 leaves all of them unchanged. Each of the four other turns leaves only the two strings unchanged that are made of one kind. So there are $(32+4\cdot2)\div5=8$ rings.

![Figure 2. The eight rings with five pieces. Round ones are buttons, square ones are macaroni.](figs/02-en.svg)

With six pieces the calculation says 14. But whoever lays them on the table finds, perhaps, only 13. This is not a mistake in the sum. Look at the two rings in the next picture. One cannot turn the first one into the second as long as they lie on the table. But lift the first one up and lay it down on its other side, and it is the second.

![Figure 3. Two rings with six pieces. On the table they are different. If one may turn them over, they are the same.](figs/03-en.svg)

So before counting one must say what counts as the same. With three, four and five pieces it does not matter, because each ring there looks the same from the other side, apart from a turn. Six is the first number at which it does.

### 3. A circle in the car park

Take the number plates of two cars and from each the last two digits. If they are 00, take 100. Are the two numbers strangers? Write down yes or no and go on to the next two cars, until you have fifty pairs. How often will you have written yes?

In the orchard behind the office we found that among all pairs up to 100 there are 60.87 per cent strangers. If the last digits are as good as drawn by lot, one expects 30 times yes. Chance will not keep to it exactly. But out of a hundred people who do this, about 96 will get a number from 24 to 37.

| Yes, out of 50 | 24 | 27 | 30 | 34 | 37 |
|---|---:|---:|---:|---:|---:|
| $\sqrt{6\cdot50\div\text{yes}}$ | 3.54 | 3.33 | 3.16 | 2.97 | 2.85 |

The second row is there for those who like to be surprised. In the long run the share of the strangers is $6/\pi^2$. If you know the share, you can turn this round, and $\pi$ is about the root of 6 divided by the share. So you have measured the circle with parked cars. It is a poor way to get $\pi$. But nobody has drawn a circle, and still it was there.

## Puzzles

The first ones are easy. For the last three take a chair.

1. What is the smallest number with exactly 12 divisors?
2. Somebody tells you only $\tau(m)$, $\tau(n)$ and $\tau(mn)$. Can you say from this if $m$ and $n$ are strangers?
3. In the afternoon the fifth counter stamps by the rule $\lambda$: plus if there is an even number of blocks in the suitcase, equal ones included, and minus if there is an odd number. Add up these stamps over all divisors of 12, and of 36. What comes out for every $n$?
4. In a book of sums $g$ there is 1 on each even page and 0 on each odd page. Which book $f$ has these sums, so that $g=f*1$?
5. Take the fractions $\frac1{360},\frac2{360},\dots,\frac{360}{360}$ and keep only those that cannot be reduced. How many are they, and what is their sum?
6. How many numbers from 1 to 100 have no two equal blocks in the suitcase? Do it with hoops, one for each of the squares $2^2$, $3^2$, $5^2$ and $7^2$.
7. How many visits did even numbers make to the office in the first 100 days? On day $n$ the divisors of $n$ come.
8. Four clerks hang up their hats, and in the evening each one takes a hat in the dark. In how many of the 24 ways does nobody get his own?

::: {.answers}
**Answers.**

1. 60. The number of divisors is a product with one factor for each prime, and each factor is one larger than the number of equal blocks. $12=3\cdot2\cdot2$ gives $2^2\cdot3\cdot5=60$. The other ways are $12=4\cdot3$ with $2^3\cdot3^2=72$, $12=6\cdot2$ with $2^5\cdot3=96$, and $12$ alone with $2^{11}=2048$.
2. Yes. If they are strangers, then $\tau(mn)=\tau(m)\tau(n)$. If they share a prime, which occurs $a$ times in one and $b$ times in the other, the product has the factor $a+b+1$ for it, and this is less than $(a+1)(b+1)=ab+a+b+1$. So $\tau(mn)$ is too small.
3. For 12 the divisors 1, 2, 3, 4, 6, 12 give $1-1-1+1+1-1=0$. For 36 one gets 1. For a prime power the sum is $1-1+1-\dots$, so 1 if the prime occurs an even number of times and 0 if not. The sum is multiplicative. So it is 1 for square numbers and 0 for all others. It is the coins once more.
4. On page 2 of $f$ stands 1, and on all other pages 0. For then the sum over the divisors of $n$ is 1 just when 2 is one of them.
5. There are $\varphi(360)=96$. With $k$ also $360-k$ is a stranger of 360, and the two fractions add up to 1. That gives 48 pairs, so the sum is 48.
6. The hoops call $25+11+4+2=42$ numbers. In two hoops lie the multiples of $36$, namely 36 and 72, and the 100. The other products of two squares are too large. So $100-42+2+1=61$. The clerk had stamped nothing 39 times, and $100-39=61$.
7. The even number $2k$ comes on every day that is a multiple of $2k$, and that is as often as $k$ comes in the first 50 days. So there are as many visits as from all numbers in 50 days, $D(50)=207$. In 100 days there were 482 visits in all.
8. Take away the ways in which a certain clerk gets his own hat, $4\cdot6=24$. Give back those for two certain clerks, $6\cdot2=12$. Take away those for three, $4\cdot1$, and give back the one for all four. That is $24-24+12-4+1=9$.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| What can one ask a number? | How many divisors, their sum, the strangers, the blocks, the stamp | A larger number need not have a larger answer |
| Must one ask the whole number? | No, ask each prime power and multiply | Only cut into strangers: $12=4\cdot3$, not $2\cdot6$ |
| Can a number be its own sum? | Yes: $2^{k-1}(2^k-1)$, if $2^k-1$ is a prime | Nobody knows if there is an odd one |
| Where do the books come from? | Mix two books along the pairs $d$ and $n/d$ | Undoing works only if page 1 is not 0 |
| How does one get back from the sums? | With the stamps: $f=\mu*g$ | All divisors of $n$ must be asked |
| How many divisors on average? | About $\log x$ up to $x$ | This says nothing about tomorrow |
| What happens in the long run? | Limits, with a fence for the error | A limit need not be reached |
| How does one count without counting twice? | Take away, give back, take away | Do not stop halfway |

::: {.verse}
**The Night Shift**

| By day they come with trunk and case
|     And ask for sums and signs.
| By night the lamp goes place to place
|     Along the silent lines.
|
| What has it learned? That two and three
|     Can each be asked alone.
| That sums will set their secret free
|     When once the stamps are shown.
|
| That single days are loud and wild
|     And many days are tame,
| And he who took too much, poor child,
|     Can put it back the same.
:::

## The next door

Towards morning the night clerk made tea and showed them what the great stamp had printed on the letter. It was the plan of a floor, and he knew it well, for he had laid it himself. In front of the door of the office lie 13 square tiles, and they make two squares: a small one of 4 and a larger one of 9. He thought that this looked well, and in the spring he had wanted to do the same at the back door. There he had 11 tiles.

He had tried it through eleven nights. With a square of 1 there are 10 tiles left over, with a square of 4 there are 7, with a square of 9 there are 2, and none of these is a square. Then he had asked for other heaps of tiles, always a prime number, since these come cheap, being so hard to pack.

![Figure 4. The floor at the front door, and which prime numbers of tiles can be laid as two squares.](figs/04-en.svg)

Alice looked at the two rows for a long time. The 2 can do it, the 5, the 13, the 17 and the 29. The 3 cannot, nor the 7, the 11, the 19, the 23 and the 31. The size does not decide it. And each of them has a single block in its suitcase, so the bells, the stamps and the counter of the divisors give the same answer to them all. So one must ask a new question. But which? Why can 13 tiles be laid as two squares, and 11 tiles never?
