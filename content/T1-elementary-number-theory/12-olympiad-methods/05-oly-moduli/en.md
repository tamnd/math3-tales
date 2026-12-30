---
title: Look at It by Sevens
form: 2
quote: "My thumb cannot read, but it has never miscounted."
by: "Urradom, the gear cutter, on the fifth landing"
---

"Three over," said Urradom, and wiped her thumb. She was the gear cutter of the clock tower, a broad woman of fifty with a red knot of hair and a magnifying glass that swung from her neck. On her bench stood a tray with 1,732 brass dice, and beside it a slip of paper: *Build two full cubes from all these dice, and the door will open.*

Oliver had been building since breakfast. A cube with 12 dice along each edge takes 1,728, and one more die is a cube too, a small one. That makes 1,729, and three dice were left over. With 10 and 9 along the edges it was 1,729 again, with the same three over. With 11 and 7 there were 58. In the end he put a large cube on the floor, and beside it a small one, two dice wide and two dice high. "Done," he said.

Alice walked round it. Seen from the front it was a full cube. Behind the four front dice there was nothing at all but the cat.

Urradom had not built anything. She had only let the dice run past a wheel with seven teeth, felt with her thumb at which tooth it stopped, and laid down her tools. How can one know from three dice left over that nobody will ever do it?

![Figure 1. The bench on the fifth landing. Oliver's second cube has a front and no back.](figs/01-en.svg)

## Seven teeth are enough

The next slip was already on the wall. It asked the same for a crate that stands in the cellar, and the number of dice in it was a 7, then thirty zeros, then a 3. With the tray, Oliver could still have tried all sizes up to 12. With the crate nobody can. "Three over again," said Urradom.

Her wheel has seven teeth, with the numbers 0 to 6. If one lets a heap of dice run past it, one for each tooth, then the full turns do not count, and all that remains is the place where the wheel stops. It is the remainder after division by 7. The 1,732 dice make 247 full turns and three teeth more. So the tray stops at 3.

Where does a full cube stop? For the edges 0 to 6 we can count it.

| Edge $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Dice $x^3$ | 0 | 1 | 8 | 27 | 64 | 125 | 216 |
| Stops at | 0 | 1 | 1 | 6 | 1 | 6 | 6 |

Only 0, 1 and 6 turn up. And the longer edges need no table of their own. An edge of 7, 8 or 9 stops where 0, 1 and 2 stop, for on the wheel only the remainder of the edge counts, in multiplying as well as in adding. So these seven columns speak for all cubes there are.

![Figure 2. Each edge on the wheel of 7 is sent to the place of its cube. All seven arrows end at 0, 1 or 6.](figs/02-en.svg)

Now take two cubes. Each stops at 0, 1 or 6, so we add two of these numbers, and 7 is a full turn: $0+0=0$, $0+1=1$, $0+6=6$, $1+1=2$, $1+6=7$, which is 0 again, and $6+6=12$, which is 5. That is the whole list. Two cubes reach 0, 1, 2, 5 and 6. They never reach 3, and they never reach 4.

The tray stops at 3. So it cannot be two cubes, and neither can the crate in the cellar, nor any other heap that leaves 3 or 4. We have not tried one single large cube, and yet we know about all of them.

![Figure 3. The disc in the lock. Two cubes can only stop at the bright places. At 3 and 4 there is a gap, and the bolt slides through it.](figs/03-en.svg)

In the lock of the door sat a brass disc with seven places, and at five of them there was a pin. Urradom turned it until the 3 was at the top. There was no pin there, and the bolt slid through. The door was opened by an answer that did not exist.

::: {.verse}
**The Front of a Cube**

| He built a cube two high, two wide,
|     And then he stood before it.
| It had a front, it had no back.
|     The cat went to explore it.
|
| "It's full," he said, and beamed with pride.
|     The cat lay down in there.
| A cube is full with dice inside,
|     And not with cat and air.
:::

## Not every wheel can speak

Oliver was impressed and wanted a wheel of his own. He took one with ten teeth, because that is easy: the place is just the last digit. But cubes end in 0, 1, 8, 7, 4, 5, 6, 3, 2 and 9. Every place turns up. The wheel of 10 says nothing about cubes, however long one turns it.

![Figure 4. Where cubes can stop on six wheels. The wheels of 5, 10 and 11 let them stop anywhere. Those of 7, 9 and 13 leave places empty.](figs/04-en.svg)

Why is 7 so good? We know from an earlier evening that on the dial of a prime $p$ the power $x^{p-1}$ stops at 1, unless $x$ stops at 0. That was Fermat's little theorem. Here $p-1=6$, so $x^6$ is at 1. But $x^6$ is the square of $x^3$. So the cube stops at a place whose own square stops at 1. On the wheel of 7 the squares of 1 to 6 stop at 1, 4, 2, 2, 4 and 1, so there are only two such places, 1 and 6. This works because 6 is a multiple of 3, so that $x^6$ is a power of $x^3$. On the wheels of 5 and 11 it does not work, for 4 and 10 are no multiples of 3, and there the cubes reach every place. That gives a recipe: for cubes, take a prime that is one more than a multiple of 3, for instance 7 or 13. For fifth powers take 11.

The wheel of 9 is no prime, but it is just as good, and for this one can see the reason with dice. Cut a cube with the edge 4 into 3 and 1. This gives a cube of 27, three slabs of 9, three rods of 3 and one single die. All of it except the last die can be counted in nines: $27+27+9=63$. So it stops at 1.

![Figure 5. A cube with the edge 4, cut at 3. The three slabs together are 27 dice, the three rods are 9, and only the single die is not counted in nines.](figs/05-en.svg)

Try the edge 5, cut into 3 and 2. The slabs are now 2 dice thick, so each has $3\cdot3\cdot2=18$ dice, and each rod has $3\cdot2\cdot2=12$. In the corner is a small cube of 8. Together that is $27+54+36+8=125$. The first three are multiples of 9, so the cube stops at 8.

It is the same for each edge. Cut it into a multiple of 3 and a remainder $r$. The large cube has the factor $3\cdot3\cdot3$. Each slab has the factor $3\cdot3$. Each rod has the factor 3, and there are three of them. So all of these are multiples of 9, and only the small cube $r^3$ in the corner counts. Since $r$ is 0, 1 or 2, a cube stops at 0, 1 or 8.

## Three cubes, and what a wheel cannot say

What about *three* cubes? On the wheel of 7 the gap closes, for $1+1+1=3$ and $6+6+6=18$, which stops at 4. But on the wheel of 9 it stays open. With three numbers out of 0, 1 and 8 one never reaches 4 and never reaches 5. So 1,003, which stops at 4, is not the sum of three cubes. And because the places are the same for negative numbers, this is true even if one may take cubes away.

Now Oliver had the machine he had always wished for. "Then it is simple. If the wheel shows a gap, it is impossible. If it doesn't, it works." Urradom put 1,730 dice in front of him. On the wheel of 7 they stop at 1, on the wheel of 9 at 2, and two cubes can reach both. Oliver built until noon, with every edge up to 12. It cannot be done.

A wheel can say *no*, and then it is no for ever. It can never say *yes*. It has forgotten how large the numbers are, and it only knows where they stop.

| What the wheel shows | What it means |
|---|---|
| The heap stops at a gap | It is impossible, whatever the size |
| The heap stops at a bright place | We know nothing yet |
| There is a solution | No wheel will ever show a gap |

![Figure 6. The numbers 1 to 99 in rows of nine. The two dark columns stop at 4 and 5, and none of them is a sum of three cubes. All the others are, if cubes of negative numbers are allowed, and 33 and 42 were the last to be found.](figs/06-en.svg)

How far apart *not forbidden* and *found* can be is shown by the number 33. No wheel forbids it. Yet for more than sixty years people looked for three cubes that give 33, where negative ones are allowed. In 2019 Andrew Booker found them, with numbers of 16 digits. The 42 followed in the same year. For 114 nobody knows, as of December 2026, whether there is an answer.

## A wheel that opens a door

At the back of the shop hung one more riddle. Which powers of 3 and 2 are neighbours, $3^x-2^y=1$, with $x$ and $y$ at least 1? There are answers, for $3-2=1$ and $9-8=1$. So no wheel can say no. But it can still help.

If $y=1$, then $3^x=3$, and that is the first answer. If $y$ is 2 or more, then $2^y$ is a multiple of 4. On the wheel of 4 it stops at 0, so $3^x$ must stop at 1. The powers of 3 stop at 3, 1, 3, 1 in turn, and they are at 1 only for even exponents. So $x=2t$, and $3^x$ is a square. And a square less one can be split:

$$2^y=3^{2t}-1=(3^t-1)(3^t+1)$$

Two numbers whose product is a power of 2 are powers of 2 themselves. The smaller one is at least $3-1=2$, so it is not 1. And the two differ by only 2. But on the ladder 2, 4, 8, 16 the rungs are further and further apart, and only 2 and 4 are at that distance. So $3^t=3$, and we are at $9-8=1$. There is no third answer.

![Figure 7. The powers of 2 on a line. Only 2 and 4 are at the distance 2.](figs/07-en.svg)

Here the wheel has not given the answer. It has told us that $x$ is even, and this was the handle by which the equation could be pulled apart.

## The road so far

![Figure 8. From three dice left over to the wheel that says no.](figs/08-en.svg)

::: {.verse}
**What the Wheel Said**

| "I do not know how large you are,"
|     The wheel said to the heap.
| "I only know the place you stop,
|     And that is all I keep.
|
| If there's a gap where you have stopped,
|     Then go. It can't be done.
| If there is none, then don't thank me:
|     You have not yet begun."
:::

Urradom gave Oliver the wheel of 7 as a present, and he hung it round his neck. Five landings lay below them now. Above there was only the last piece of stair, and through a hole in the ceiling hung twelve bell ropes. Oliver turned his wheel and was ready for anything. Alice counted what they had learnt: a dial, a depth, a twin, a share, a wheel. If a riddle does not say which of them it wants, how does one know?

## The mathematical secret

> **The no of a modulus.** Let $F(x,y,\dots)=N$ be an equation with integer coefficients. If it has an integer solution, then for each $m\ge1$ the congruence $F(x,y,\dots)\equiv N\pmod m$ has a solution. So if there is one $m$ for which the congruence has none, the equation has no integer solution.
>
> **Cubes.** For each integer $x$ we have $x^3\equiv0,\,1,\,-1\pmod7$ and $x^3\equiv0,\,1,\,-1\pmod9$. Hence
>
> $$\begin{gathered}
> x^3+y^3\not\equiv3,\,4\pmod7\\
> x^3+y^3+z^3\not\equiv4,\,5\pmod9
> \end{gathered}$$
>
> **Squares.** $x^2\equiv0,1\pmod4$, so $x^2+y^2\not\equiv3\pmod4$. Also $x^2\equiv0,1,4\pmod8$, so $x^2+y^2+z^2\not\equiv7\pmod8$.

How to read the signs: $a\equiv b\pmod m$ says that $a$ and $b$ stop at the same place of the wheel of $m$, that is, $m$ divides $a-b$. The stroke through $\not\equiv$ says "not". On the wheel of 7 the place 6 is the same as $-1$, and on the wheel of 9 it is the place 8.

The converse of the first statement is false. An equation can have solutions modulo every $m$ and still have no solution in integers.

Which modulus should one choose for $k$-th powers? If $p$ is a prime with $p\equiv1\pmod k$, the $k$-th powers reach only $1+\frac{p-1}{k}$ of the $p$ places. For $k=3$ and $p=7$ this is $1+2=3$, for $p=13$ it is $1+4=5$, and for $k=5$ and $p=11$ it is $1+2=3$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The place on a wheel | 247 turns and three teeth | To forget the size and keep the remainder |
| Few places for cubes | Seven arrows, three targets | To find gaps |
| The gap | A disc with no pin at 3 and 4 | To say no for all numbers at once |
| The choice of the wheel | The wheel of 10 with all places bright | To take a prime that is one more than a multiple of the exponent |
| No, but never yes | 1,730 dice until noon | To stop in time with the wheel |
| The even exponent | The rungs 2 and 4 | To split an equation into two factors |

## Think about it

1. Can 2,027 be the sum of two squares? Choose the wheel yourself.
2. Oliver says: "The number 9 stops at 2 on the wheel of 7, and two cubes can stop at 2. So 9 is a sum of two cubes." What is right, and what is wrong?
3. Find all whole numbers $x\ge1$ and $y\ge0$ with $2^x-3^y=1$. Try the wheel of 8.

::: {.answers}
**Answers.** 1. No. On the wheel of 4 a square stops at 0 or 1, so two of them stop at 0, 1 or 2. But $2{,}027=4\cdot506+3$ stops at 3. 2. The result is right, since $9=8+1$. The reason is wrong: 1,730 dice also stopped at a bright place, and it did not work. 3. On the wheel of 8 the powers of 3 stop only at 1 and 3, so $3^y+1$ stops at 2 or 4. But $2^x$ with $x\ge3$ stops at 0. So $x$ is 1 or 2, and the answers are $2-1=1$ and $4-3=1$.
:::

## History notes

**The neighbours 8 and 9.** In 1342 Levi ben Gerson, who lived in the south of France, wrote a treatise on the harmony of numbers at the request of the bishop of Meaux. The question came from music, and it was about numbers whose only prime factors are 2 and 3. He proved that the only such neighbours are 1 and 2, 2 and 3, 3 and 4, 8 and 9. In 1844 Eugène Catalan supposed that 8 and 9 are the only neighbours among all powers. Preda Mihăilescu proved it in 2002. In two such neighbours one is a power of 2 and the other a power of 3. So this tale has found all four pairs: two of them with the wheel of 4, the splitting and the ladder, and the other two in question 3.

*Source: J. J. O'Connor and E. F. Robertson, "Levi ben Gerson" and "Eugène Charles Catalan", MacTutor History of Mathematics; E. W. Weisstein, "Catalan's Conjecture", MathWorld.*

**Thirty-three and forty-two.** In 1954 Miller and Woollett let an early computer in Cambridge look for sums of three cubes up to 100. Some numbers remained open, and no wheel said no to them. In 2019 Andrew Booker found three cubes for 33. The largest of them has an edge of $8{,}866{,}128{,}975{,}287{,}528$. For 42 he worked with Andrew Sutherland, and the owners of some 500,000 home computers lent them their idle hours. The numbers there have 17 digits. A wheel can forbid in a minute what a computer could seek in vain for ever, but it could not help with these two.

*Source: A. R. Booker, "Cracking the problem with 33", 2019; A. R. Booker and A. V. Sutherland, "On a question of Mordell", 2020.*
