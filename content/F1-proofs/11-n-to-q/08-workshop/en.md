---
title: The Shed with Paper Walls
form: 2
quote: "You may take home whatever you like, if you can tell me what it is made of. Not the biscuits."
by: "Notice on the door of the shed"
---

The shed of the clerk of the works stands between house $4$ and house $5$, and its walls are papered with squared paper, because she likes to calculate standing up. On Monday the door was open to everybody. The postman looked in, the conductor brought his punch, and Euclid lay in a wheelbarrow. On the table stood jam jars with dried beans, a pile of new paper, and a plate of biscuits.

Oliver went straight to the wall. He wrote down where he had stopped on Sunday, $0.142857142857$, and calculated on. The wall was long, but not that long.

## The laboratory

### 1. The remainders go for a walk

To divide $1$ by $7$, one makes the $1$ into ten tenths. Seven goes into $10$ once, and $3$ are left over. So one writes the digit $1$ and carries on with the remainder $3$. The $3$ becomes $30$, seven goes into it four times, and $2$ are left over. That gives the digit $4$ and the remainder $2$.

Alice noticed that for the next digit one needs only the remainder. Whatever happened before may be forgotten. So she drew a house for each remainder that can be left over, $0$ to $6$, and let Oliver walk. He starts in house $1$. In each house he makes one step of the division: he calls out a digit, and he goes to the house of the new remainder.

*How many digits does he call out before he comes to a house where he has been already? Or does that never happen? Guess first.*

::: {.play #remainder-walk}
![Figure 1. The seven remainders of a division by 7. The walk starts in house 1.](figs/01-en.svg)

On paper: draw the seven houses. In house $r$ calculate $10\cdot r$, divide by $7$, call out the digit and go to the remainder. In house $1$ that is $10=1\cdot7+3$, so you call "one" and go to house $3$. Then divide by $8$, with eight houses, and by $12$, with twelve houses.
:::

What the other numbers do stands after the third experiment, so that you can walk by yourself first.

### 2. The cup that settles its debts

You need a cup, eleven black beans and eleven white ones. Begin with nine black ones and five white ones in the cup. A black bean is a fish that one has, and a white bean is a fish that one owes. So the cup is a page in the book of debts, *has 9, owes 5*. Shut your eyes and take out two beans. If they have different colours, both go into the saucer, because one fish pays for one fish that is owed. If they have the same colour, both go back. Shake, and go on until the cup has beans of only one colour, or none at all. What will be left? Ask everybody at the table for a guess, and do it three times. Then try the other two cups of the table.

![Figure 2. One draw from the cup. Two different colours leave together, and two of the same colour go back.](figs/02-en.svg)

| In the cup | Black | White | What is left in the end |
|---|---:|---:|---|
| first cup | $9$ | $5$ | $4$ black |
| second cup | $2$ | $6$ | $4$ white |
| both poured together | $11$ | $11$ | nothing |

The beans come out in another order each time, and the end is always the same. Whoever takes away one black and one white bean goes from the page $(9,5)$ to $(8,4)$, then to $(7,3)$, and so on. All these pages are the same account. It stops as soon as one of the two numbers is $0$, and for this account that is the page $(4,0)$. So each debt and each number of Wednesday has one shortest page, and the cup finds it. The drawer at the small window has one ticket for each fare in just this way.

And the last row? $4$ fish too many and $4$ fish too few make $0$. The cup has added.

### 3. A sheet of paper for the diagonal

Take two sheets of A4 paper. Lay the first one down and fold it so that its short edge lies exactly on its long edge. The crease is the diagonal of a square, and its side is the short edge. Now lay the long edge of the second sheet along the crease. What do you see?

![Figure 3. The crease in the first sheet is the diagonal of a square. The long edge of the second sheet lies along it.](figs/03-en.svg)

They fit, as well as one can see. The paper is $297$ millimetres long and $210$ wide, so the long edge is $\frac{297}{210}=\frac{99}{70}$ of the short one. On Friday the diagonal was the place where the wheel clicks. Is the gap filled, then, with a sheet of paper?

| Number | Square of the upper number | Twice the square of the lower number |
|---|---:|---:|
| $\frac75$ | $7\cdot7=49$ | $2\cdot5\cdot5=50$ |
| $\frac{99}{70}$ | $99\cdot99=9801$ | $2\cdot70\cdot70=9800$ |

No. One is missing in one row, and in the other row one is too much. The crease is about $296.98$ millimetres long, and no eye sees a difference of less than a fiftieth of a millimetre. By the way, one roll from $\frac75$ leads to $\frac{99}{70}$: the partner is $\frac{10}7$, and the middle of $\frac{49}{35}$ and $\frac{50}{35}$ is $\frac{99}{70}$.

The paper makers did not choose this number to please the railway. They want the half of a sheet to have the same shape as the whole sheet. If the long edge is $a$ and the short edge is $b$, then the half has the edges $b$ and $\frac a2$. The same shape means $\frac ab=b:\frac a2=\frac{2b}a$, and so $a\cdot a=2\cdot b\cdot b$. No two whole numbers of millimetres do this. The half of $297$ is $148.5$, and in the shop the half sheet, A5, is $148$ wide.

### The answer to the first experiment

![Figure 4. Three walks of remainders. The first one is a ring, the second one ends in house 0, and the third one is a loop.](figs/04-en.svg)

| Fraction | The walk | The digits |
|---|---|---|
| $\frac17$ | $1,3,2,6,4,5$ and back to $1$ | $142857$, again and again |
| $\frac18$ | $1,2,4,0$ | $125$, and then only $0$ |
| $\frac1{12}$ | $1,10,4$ and $4$ again | $083$, and then only $3$ |
| $\frac1{13}$ (not in the picture) | $1,10,9,12,3,4$ and back to $1$ | $076923$, again and again |

After six digits Oliver was back in house $1$. From the same house the walk goes on in the same way, so the digits repeat, and he could put down his pencil. With $7$ there are only seven houses. After at most seven steps he must be in a house where he has been before. The same holds with $12$ houses or with a million of them. So the digits of a fraction either stop or, from some place on, go round and round.

The clerk of the works looked at Figure 4 with one eyebrow up. There were the ring and the loop, the wrong streets that she had forbidden a week ago. They cannot be a street for the numbers, but the remainders walk on them every day.

## Puzzles

The first four are good for the way home. For 5, think of the fraction in lowest terms. For 6, calculate with the two fares first, and only then with letters. For 7, compare the number with a hundred times the number. The last three are the hardest, and there one may take a biscuit.

1. The painter has put new plates on the street: $5$, $8$, $11$, $14$, $17$ and so on. The first plate is $5$, and "next" means three more. On this street the two lines of plus are built anew, with these plates as the numbers. What is $11$ plus $11$?
2. Build "double" from "next" with two lines, without plus. Then calculate the double of $3$ step by step.
3. Which of these pages are the same account? $(3,8)$, $(7,2)$, $(0,5)$, $(6,11)$, $(5,0)$.
4. Two rules for a page $(a,b)$. Rule A: multiply $a$ by $b$. Rule B: take the smaller number from the larger one. Which of the two gives an answer about the *account*, whichever page one shows?
5. What does the drawer of the small window keep for $\frac05$, and what for $\frac{-6}{-9}$?
6. Oliver's way with two fares, top plus top over bottom plus bottom, did not give their sum. But try it on $\frac35$ and $\frac23$. Where does the result lie? Show that this is always so, if both fares have a lower number above $0$ and the first is the smaller one.
7. Which fraction is $0.272727\ldots$?
8. For which numbers $q$ from $2$ to $12$ do the digits of $\frac1q$ stop?
9. Is there a fraction whose square is $8$? Use what you know from Friday.
10. Look at $0.101001000100001\ldots$, where after each $1$ there is one $0$ more than before. Is it a fraction?

::: {.answers}
**Answers.**

1. $17$. The plate $11$ hangs on the house that one reaches with two steps from the first house. So "plus $11$" means two steps on, and two steps from $11$ lead to $17$. The first plate, $5$, now does what $0$ did.
2. Write $d(n)$ for the double. The two lines are $d(0)=0$ and $d(s(n))=s(s(d(n)))$. So $d(1)=2$, $d(2)=4$ and $d(3)=6$.
3. $(3,8)$, $(0,5)$ and $(6,11)$ are the debt of $5$, because $3+5=8+0$ and $0+11=5+6$. $(7,2)$ and $(5,0)$ are the number $5$, because $7+0=2+5$.
4. Only rule B. Rule A gives $10$ for $(2,5)$ and $18$ for $(3,6)$, and that is one account. For rule B, another page of the account has the same amount more in both places, or less, and the difference stays.
5. For $\frac05$ it keeps $0$ and $1$, since $5$ divides both $0$ and $5$. For $\frac{-6}{-9}$ it keeps $2$ and $3$.
6. One gets $\frac58$, and $\frac35<\frac58<\frac23$, for $3\cdot8=24$ is less than $5\cdot5=25$, and $5\cdot3=15$ is less than $8\cdot2=16$. In general, let $\frac ab<\frac cd$, that is, $ad<bc$. Then $a(b+d)=ab+ad$ is less than $ab+bc=b(a+c)$, so the result is above $\frac ab$. In the same way $(a+c)d=ad+cd$ is less than $bc+cd=(b+d)c$, so it is below $\frac cd$.
7. Call it $x$. Then $100x=27.2727\ldots=27+x$. So $99x=27$, and $x=\frac{27}{99}=\frac3{11}$. As on Saturday, one takes on trust here that an endless row of digits is a number and may be multiplied by $100$ in this way.
8. For $2,4,5,8,10$. The digits stop if $q$ divides one of the numbers $10,100,1000$ and so on. For example $1000=125\cdot8$, so $\frac18=\frac{125}{1000}=0.125$. And if they stop, for example after three places, then $\frac1q=\frac k{1000}$ with a whole number $k$. So $1000=k\cdot q$, and $q$ divides such a number. The others, $3,6,7,9,11,12$, divide none of them, because each of them has a prime factor other than $2$ and $5$.
9. No. If $q\cdot q=8$, then $\frac q2\cdot\frac q2=\frac84=2$. But no fraction has the square $2$.
10. No. If it were a fraction, its digits would stop or repeat a block from some place on. They do not stop, because another $1$ always comes. And if a block repeated, one could go so far out that a row of zeros is longer than two blocks. A whole block lies in this row, so the block is made of zeros, and after it no $1$ could come. (The second labels of Saturday do not help. They end in nines, and these repeat too.)
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| What are whole numbers made of? | An empty box and the step "next" | Three rules forbid the ring, the loop and the row behind |
| What is plus made of? | Two lines: no step, and one step more | That $m+n=n+m$ needs a proof. A rule that looks much like plus does not have it |
| What is a number below $0$? | A class of pages *has a, owes b* | A question to a class must not depend on the page |
| What is a fraction? | A class of tickets *a coins for b children* | The lower number is never $0$ |
| Are the fractions enough for a line? | No. A wheel clicks where the square is $2$ | Between two different fractions there is always another one, and that does not close the gap |
| How does one say what is missing? | Order a least upper bound for each heap that is not empty and has an upper bound | Nobody has built the rope in this chapter |
| What is a "yes" at the small window worth? | The proof fits the claim on the paper | The man at the window does not know what one meant |

::: {.verse}
**What the City Is Made Of**

| A box with nothing in it came.
|     "And next," somebody said.
| The houses all were built the same,
|     And each had one ahead.
|
| One debt has pages by the score,
|     And any page will do.
| One fare has tickets, more and more,
|     And each of them is true.
|
| The fractions lie on every side,
|     As close as you may care,
| And still the wheel clicks on its ride:
|     There is no fraction there.
:::

In the afternoon the clerk of the works took the board down. HERE A CITY OF NUMBERS WILL STAND was no longer true, because it stood. Oliver asked if he might take the board home, and she asked him what it was made of. This time he knew. It was made of wood, and the back was still empty.

## The next door

He carried the board under his arm along the street, past the fish shop and the tram stop, to the end of the rail. Behind the last sleeper there was a gate that they had not seen before. It was old, older than the city, and somebody had covered it with chalk from top to bottom: line under line, small signs, and at the bottom a box that was neatly drawn.

Alice read the first line. *No fraction has the square 2.* This was the reason why the wheel had clicked on Friday.

![Figure 5. The last gate behind the rail, with a proof in old chalk. Some of the lines can hardly be read any more.](figs/05-en.svg)

"Good that it is proved," said Oliver. She nodded, but she did not look away from the gate. The whole city rested on proofs. On Sunday the man at the window had read some of them line by line, but he reads only what is written in his own language. This proof was in chalk, and somebody had written it for people. She put her finger on a line in the middle, and it left a white spot on her fingertip. Who had ever read it from the first line to the last? And how does one person check a proof of another?
