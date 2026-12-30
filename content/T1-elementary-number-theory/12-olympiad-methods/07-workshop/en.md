---
title: The Workshop under the Bells
form: 2
quote: "Visitors may touch everything except the answer."
by: "Notice on the door of the bell room"
---

On the morning after the twelve bells the tower stood open. The twelve locks lay in a basket, each with its key in it, and the cat had moved into the empty bag. Quennadom had gone home to sleep. On the table under the ropes she had left three things for whoever comes up the stair: a set of wheels, a plate with one raisin, and a slip of paper with two numbers.

## The laboratory

### 1. Which wheel says no?

A sum of cubes or of squares cannot stop at each place of a wheel. If a number stops at a gap, it is no such sum, and no larger try can change that. But the right wheel must be found first. Below are five riddles and fifteen wheels, with 2 to 16 teeth.

::: {.play #pick-wheel}
![](figs/01-en.svg)

**For each riddle, find the smallest wheel that says no.** The five riddles are: Is 1,732 a sum of two cubes? Is 1,003 a sum of three cubes? Is 2,027 a sum of two squares? Is 4,007 a sum of three squares? Is 33 a sum of three cubes? Numbers below zero are allowed in all of them. Name a wheel aloud before you turn to it. The picture shows a sixth riddle as an example: is 21 a sum of two squares? The wheel of 9 says no.

On paper it goes like this. Choose a wheel with $m$ teeth and draw a circle with the places $0$ to $m-1$. Work out the cubes (or the squares) of $0$ to $m-1$ and take the remainders after division by $m$. Add two of them, or three, in every possible way, and colour each place where a sum stops. Then divide the number of the riddle by $m$. If its remainder is a coloured place, the wheel says nothing, and you take another one. If it is a white place, the wheel has said no, and you are done.
:::

Read this only after your guess. These are all the wheels up to 16 that say no.

| Riddle | It says no on the wheels of | The smallest one shows |
|---|---|---|
| 1,732, two cubes | 7, 9, 14 | It stops at 3, and two cubes reach 0, 1, 2, 5, 6 |
| 1,003, three cubes | 9 | It stops at 4, and three cubes miss 4 and 5 |
| 2,027, two squares | 4, 8, 12, 16 | It stops at 3, and two squares reach 0, 1, 2 |
| 4,007, three squares | 8, 16 | It stops at 7, the only place that three squares miss |
| 33, three cubes | none | |

The last riddle was a trap. No wheel says no to 33, and a wheel with a thousand teeth would not say it either. For 33 *is* a sum of three cubes. Andrew Booker found them in 2019, and they have 16 digits each. If there is a solution, then it stops somewhere on each wheel, and there the place is bright.

One can also see that the wheels of 14 and 12 are no new ideas. The wheel of 14 says no because the 7 is in it, and 8, 12 and 16 have the 4 in them. For 4,007 the 4 is not enough. There the wheel of 8 is needed, and it is also in 16.

### 2. The walk of the raisin

You need a plate, some paper, a pencil and one raisin. Draw a dial with $9$ places on the paper, numbered from $0$ to $8$, and put the raisin on $1$. Now double: from $1$ to $2$, from $2$ to $4$, from $4$ to $8$. From $8$ it goes to $16$, and on this dial that is $7$. Go on until the raisin comes to a place where it has been before. Then do the same with $10$ places and with $12$. On which dials does the raisin come home to $1$?

![Figure 1. The raisin on three dials. Blue places are the tail, where it comes only once. Orange places are the loop.](figs/02-en.svg)

| Places on the dial | 7 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|
| Tail | 0 | 0 | 1 | 0 | 2 |
| Loop | 3 | 6 | 4 | 10 | 2 |

On $7$, $9$ and $11$ it comes home, and the length of the loop is the order of $2$. On $10$ and $12$ it never sees the $1$ again. After a doubling the number is even, and on a dial with an even number of places it stays even, because a full turn takes away an even number. So the $1$ is lost for good. The tail is as long as the number of twos in the dial: $10=2\cdot5$ has one, and $12=2\cdot2\cdot3$ has two. For each doubling puts one more two into the number, and a full turn takes none of the twos of the dial away. On $12$ the numbers $1$ and $2$ have less than two twos. After them come only multiples of $4$, so the raisin sees $1$ and $2$ once and never again.

Try to say beforehand what will happen on $16$, which has four twos and nothing else. The walk is $1,2,4,8,0$, and at $0$ it stays, since twice $0$ is $0$. That is a tail of $4$ and a loop of $1$. After that you may eat the raisin.

### 3. The trick with two numbers

This one needs a friend and two sheets of paper. Your friend thinks of a whole number $k$ from $2$ to $5$ and does not tell you. On the hidden sheet stand first $k$ and then $k\cdot k\cdot k$. After that each new number is made from the last two: *$k\cdot k$ times the last one, less the one before it*. Your friend may stop when he likes, but there must be at least two numbers. He shows you only the last two, say $240$ and $2{,}133$. How do you find $k$?

You divide the larger number by the smaller one and round up to a whole number. That is $k\cdot k$. Here $2{,}133:240$ is about $8.9$, so it is $9$, and $k=3$.

![Figure 2. The chains for k = 2 and k = 3. Under each number stands how it is made.](figs/03-en.svg)

The numbers in the chain are the dancers of Madam Lennadom. Two neighbours $a$ and $b$ always fulfil $a^2+b^2=k^2(ab+1)$, and the next number is the twin of the one before. Two twins add up to $k^2$ times the number between them. So the larger number that you were shown, divided by the smaller, is $k^2$ less a fraction between $0$ and $1$. If the division comes out without a remainder, your friend has stopped at the first two numbers, and you need no rounding. Such a pair is $5$ and $125=5\cdot5\cdot5$.

## Puzzles

The first three need only one tool. For the last two take a chair and a pot of tea.

1. For which $n$ from $1$ to $12$ is $2^n-1$ a multiple of $5$?
2. How many times can you divide $2^{27}+1$ by $3$? And the number that is written with twenty-seven nines?
3. The numbers $2$ and $5$ solve $x^2+y^2+1=3xy$. Find two more solutions without trying numbers.
4. The number $2^{10}-1$ is $3\cdot11\cdot31$. Which of these primes divides none of $2^1-1$ to $2^9-1$? In which later $2^n-1$ do you meet it next?
5. Can $2{,}015$ be the sum of fourteen fourth powers? Try the wheel of $16$.
6. Let $n>1$ and let $n$ divide $3^n-1$. Show that $n$ is even.
7. For which whole numbers $x\ge1$ is $2^x+1$ a square?
8. We know that $171=9\cdot19$ and $2^9+1=513=3\cdot171$. Show that $171$ divides $2^{171}+1$ without a long calculation.
9. This is the riddle of 1986. Let $d$ be a positive whole number. Show that $2d-1$, $5d-1$ and $13d-1$ are never all three squares. First find out with the wheel of $8$ whether $d$ is odd or even.

::: {.answers}
**Answers.**

1. For $4$, $8$ and $12$. On the dial of $5$ the powers of $2$ stop at $2,4,3,1$, so they are at $1$ when $n$ is a multiple of $4$.
2. Four times, for the depth is $1$ and three more from $27=3^3$. The second number is $10^{27}-1$. Here $10-1=9$ has two threes already, so it is $2+3=5$ times.
3. Keep one number and change the other. The two roots add up to $3$ times the number that is kept. With $5$ kept, $2$ becomes $15-2=13$. With $13$ kept, $5$ becomes $39-5=34$. So $(5,13)$ and $(13,34)$ are solutions.
4. The $11$. The $3$ is in $2^2-1$, and the $31$ is $2^5-1$. The order of $2$ modulo $11$ is $10$, so $11$ comes back in $2^{20}-1$.
5. No. On the wheel of $16$ a fourth power stops at $0$ or $1$, so fourteen of them stop at $14$ or before. But $2{,}015=16\cdot125+15$ stops at $15$.
6. Let $p$ be the smallest prime factor of $n$. It is not $3$, because $3^n-1$ is no multiple of $3$. The order of $3$ modulo $p$ divides $n$ and is smaller than $p$, so it is $1$. Then $p$ divides $3-1=2$, so $p=2$.
7. Only for $x=3$, with $8+1=9$. From $2^x=(y-1)(y+1)$ we get two powers of $2$ at the distance $2$. These are $2$ and $4$, for with $1$ the other one would be $3$.
8. $171$ is an odd multiple of $9$, so $2^{171}+1=(2^9)^{19}+1$. On a dial of $2^9+1$ places, $2^9$ is the last place, one before $0$, so it counts as $-1$. And $(-1)^{19}+1=0$. So $513$ divides $2^{171}+1$, and $171$ divides $513$.
9. Suppose that all three are squares. The number $2d-1$ is odd, and an odd square stops at $1$ on the wheel of $8$, as $1$, $9$, $25$ and $49$ do. For $(2k+1)^2=4k(k+1)+1$, and one of $k$ and $k+1$ is even. So $2d$ stops at $2$, and $d$ is odd. Then $5d-1$ and $13d-1$ are even squares, $4u^2$ and $4w^2$. Their difference is $8d=4(w^2-u^2)$, so $w^2-u^2=2d$. This stops at $2$ on the wheel of $4$, since $d$ is odd. But squares stop at $0$ or $1$ there, so a difference of two squares stops at $0$, $1$ or $3$.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| The unknown is in the exponent. When does the power come back? | After the order $d$, and then at each multiple of $d$ | If the base and the dial have a common divisor larger than 1, there is a tail |
| How deep does an odd prime $p$ sit in $a^n-b^n$? | $v_p(a-b)+v_p(n)$ | Only if $p$ divides $a-b$ and not $a$ or $b$. The $2$ has its own rule |
| Two unknowns in squares. Is there another solution? | Keep one number and take the twin of the other | One must change the larger number to go down, and the lowest step differs |
| Is there a new prime in $2^n-1$? | Yes, for each $n$ from $2$ on except $6$ | The new prime can be a small one |
| How do I show that something never happens? | Find a wheel with a gap | A bright place proves nothing |
| A square stands beside a power. What now? | Write $y^2-1=(y-1)(y+1)$ and share out the primes | The two factors can both be even |
| Which tool does a riddle want? | Look where the unknown stands and what is asked | Many riddles want two tools, and some want none of these |

::: {.verse}
**Instructions for the Stair**

| Go up and take a riddle down
|     And listen. Nothing more.
| If something in it goes around,
|     It has been here before.
|
| If it has twins, send one away.
|     If it has threes, count on.
| And if it stops where nothing may,
|     Then all its hopes are gone.
|
| And if you've tried all this in vain
|     And none of it will do,
| Then make it smaller, start again,
|     With one, and then with two.
:::

## The next door

There is no seventh landing. The door of the bell room leads only down, and so the friends went down. The stair has a window on each landing, and from each one Alice saw a part of the Bell Hills in which she had been. There was the tower with the round tables, where bells were counted in circles. There were the dance school and the cave, and the two hills with fog between them. Further off lay the office with the two thick books, the floor of two squares, the shop with the gear wheels and the field that was almost a square. Behind them came the village without halves, and the road on which the houses stand further and further apart, up to the door with one number.

![Figure 3. The twelve chapters on one dial, and in the middle what they asked.](figs/04-en.svg)

"They all asked the same thing," she said on the third landing. Oliver wanted to see that on an example, and the example was behind the wall one floor below. There stood Karrdom's number, $2^{729}+1$, with its 220 digits. None of them had ever read it to the end. So what did they know about it?

| What we ask the giant | What it answers | How we know |
|---|---|---|
| What is your last digit? | 3 | The powers of 2 end in 2, 4, 8, 6 in turn, and 729 is one more than a multiple of 4 |
| What is left over by seven? | 2 | 729 is a multiple of 3, so the power stops at 1 |
| How many threes are in you? | Exactly 7 | One, and six more from $729=3^6$ |
| Are you a square? | No | One less is a power of 2, and only $8+1$ is a square (puzzle 7) |
| Are you a sum of two squares? | No | 3 is one less than a multiple of 4, and it sits in the number an odd number of times |

The last row comes from the floor of two squares. There it turned out that such a prime must sit in a sum of two squares an even number of times.

These were five answers about a number that nobody had worked out. For none of them did one need to know how large it is. That was the question of the whole book: what can one know about a whole number if one only asks what divides it and what is left over? One can know a great deal. One can even know that something will never happen, among endlessly many numbers, and be home for supper.

One cannot know everything in this way. Whether 114 is a sum of three cubes nobody knows, on the hills or elsewhere, as of December 2026. Quennadom had only said that it was a good number to take along on a journey.

At the foot of the tower the road went on to the station. Oliver let everything run past his wheel, the steps, the cows and the carriages of the train, and all of it stopped somewhere. Then a bell rang behind the fog. It was far away, and they did not know whose it was. Oliver put the wheel into his pocket. "When does it come back?" he asked. Alice had already begun to count.
