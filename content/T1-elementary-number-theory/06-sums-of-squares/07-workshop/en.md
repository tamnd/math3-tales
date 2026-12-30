---
title: The Box with a Hundred and Twenty-Six Sugar Cubes
form: 2
quote: "He was walking backwards. I was standing still. Draw your own conclusions."
by: "The goose, about the old affair with Rennagrun"
---

Rennagrun's wife allowed tiles on the stairs, chalk on the wall and a cat in the bread basket, but she did not allow knees on the kitchen table.

It was Sunday, and no village was waiting. On the table lay everything that had collected in the shed since the load of eleven: the tray for four, a box of windmills, a wheel that was not round, a parcel with an address on it, and three ropes. (The fourth one was in use.) In the middle she had put a box of sugar.

"There are a hundred and twenty-six cubes in it," she said. "I have counted them. I am only mentioning it."

A sugar cube has a square on each side, like a tile, and it costs less. So Alice, Oliver and Rennagrun sat down properly on chairs and tried everything once more. You can do it too. How much of the chapter fits on a kitchen table?

## The laboratory

### First experiment: a handful of sugar

You need a box of sugar cubes, a second player, and a pencil for each of you. Dry beans will not do, because they do not lie in squares.

1. One of you takes a good handful. Count the cubes together.
2. Now each of you writes down in secret the smallest number of square floors that will hold this load: $1$, $2$, $3$ or $4$.
3. Lay the floors. Whoever was right gets a point. Then the other one takes a handful.

Oliver played against Rennagrun's wife. He had a plan, and it was not a stupid one. On the map of tale 6.6, $42$ of the first $100$ loads need three floors, which is more than for any other number. So he wrote down $3$ each time, and with that he had both hands free for the biscuits. She took her time and looked at the number.

| Handful | What she saw | Floors | One way to lay it |
|---:|---|---:|---|
| 25 | a square | 1 | $25$ |
| 26 | $2\cdot13$, no prime that leaves $3$ | 2 | $25+1$ |
| 27 | $3\cdot3\cdot3$, one three is alone | 3 | $25+1+1$ |
| 28 | $4\cdot7$, and $7$ needs four | 4 | $25+1+1+1$ |
| 29 | a prime that leaves $1$ | 2 | $25+4$ |
| 30 | $2\cdot3\cdot5$, the three is alone | 3 | $25+4+1$ |
| 31 | leaves $7$ by $8$ | 4 | $25+4+1+1$ |
| 32 | $2\cdot2\cdot2\cdot2\cdot2$, only twos | 2 | $16+16$ |

It was eight to two. She asks three questions, always in the same order, and she stops at the first *yes*.

![Figure 1. Three questions decide how many floors a handful needs. The first yes counts.](figs/01-en.svg)

Watch out at $32$. Whoever puts down the largest floor first lays $25+4+1+1+1$ and then swears that it cannot be done with fewer than five. Among the first $100$ loads, this habit costs too many floors $29$ times. The questions tell you how many floors there must be, and only then is it worth looking for them with patience.

### Second experiment: the walk of the windmills

For this you need squared paper, or $29$ sugar cubes and a table that nobody bumps into. In tale 6.2 there were two dances for windmills. In the first one, each sail makes a quarter turn at its corner. In the second one, all tiles stay where they are, and you find the other mill with the same outline.

Begin at the cross, the mill with the middle $1$ and sails that are one tile wide. *Get from there to a mill with square sails.* Below there are eight loads. For two of them it cannot be done. Which two? Guess before you begin, and guess too how many dances you will need for $41$.

::: {.play #cross-walk}
![Figure 2. The cross with 29 tiles. The walk begins here, and with four dances it comes to square sails.](figs/02-en.svg)

On paper: write down the three numbers of the mill, middle, along and out, for $29$ they are $(1,1,7)$. The first dance makes $(x,z,y)$ from $(x,y,z)$. For the second dance, draw the outline and look for the other square in the middle, or use the table of tale 6.2. Dance the first, the second, the first, and so on: $(1,1,7)$, $(1,7,1)$, $(3,1,5)$, $(3,5,1)$, $(5,1,1)$. The sails are square, and $29=5^2+2^2$. The other loads are $13$, $17$, $37$, $41$, $21$, $33$ and $65$.
:::

| Load | Mills | Dances from the cross | The walk stops at | Floors |
|---:|---:|---:|---|---|
| 13 | 3 | 2 | $(3,1,1)$ | $9+4$ |
| 17 | 5 | 4 | $(1,2,2)$ | $1+16$ |
| 29 | 5 | 4 | $(5,1,1)$ | $25+4$ |
| 37 | 7 | 6 | $(1,3,3)$ | $1+36$ |
| 41 | 11 | 10 | $(5,2,2)$ | $25+16$ |
| 21 | 4 | 3 | $(3,3,1)$, a cross | none |
| 33 | 10 | 9 | $(3,3,2)$, a cross | none |
| 65 | 16 | 8 | $(1,4,4)$ | $1+64$ |

The two are $21$ and $33$. But look at $65=5\cdot13$. It is not a prime, it has two crosses just like $21$, and yet the walk comes to square sails. Alice could not leave this alone, and she started a second time, from the other cross.

![Figure 3. The sixteen mills with 65 tiles. Two walks begin at the two crosses, and each ends at square sails of its own.](figs/03-en.svg)

There were the other two floors, $49+16$. Two crosses and two mills with square sails make four ends, and two walks. For $21$ there are only the two crosses, so they are the two ends of one walk. The proof of tale 6.2 says nothing about $65$, because the number of mills is even. But it does not forbid anything either.

You may have noticed that for each prime in the table the walk calls at every single mill. That would make a fine rule. It holds for all primes below $229$ that leave $1$, and at $229$ it breaks: there are $29$ mills, and the walk has seen only $15$ of them when it stops. The other $14$ dance in closed rings and never get to see a cross.

### Third experiment: a parcel for the goose

You need squared paper and a pencil. This is the cart with the bent wheel. It starts at the well and looks along the street. One turn of the wheel takes it two crossings forward and one to the left. After that you may pull it round by a quarter turn, to the left or to the right, as often as you like. (A chess player will know this step. But the knight can also bend to the right, and that is why he gets everywhere.)

Today there are four parcels: for the bakery at $3+4i$, for the school at $1+3i$, for the mayor at $5$, and for the goose, who lives at $3+i$, right beside the place where the cart arrives after its first turn. *One of the four will not get a parcel, however long you drive. Who is it?*

::: {.play #bent-cart}
![Figure 4. The yard with the well and the four houses. The arrow is the first turn of the wheel.](figs/04-en.svg)

On paper: draw the crossings from $-4$ to $6$ along the street and from $-4$ to $5$ up the lane. For the school drive one turn, left, one turn. For the bakery drive two turns, left, one turn. For the mayor drive two turns, right, one turn. For the last house you can drive as long as the pencil holds.
:::

It is the goose. Here is a way to know it without driving. For each crossing calculate *along minus twice up*. At the well this is $0$. A turn of the wheel in the first direction adds $2-2=0$. After a quarter turn to the left the step is one back and two up, and it adds $-1-4=-5$. The two other directions add $0$ and $5$. So the number is always a multiple of $5$, wherever the cart may stand. For the goose it is $3-2=1$.

Conversely, each crossing with a multiple of $5$ can be reached. These crossings are the multiples of $2+i$ from tale 6.4. They are the corners of a tilted grid, its tiles have area $5$, and so the cart reaches just one crossing in five.

![Figure 5. The blue crossings are the ones that the cart can reach. The goose lives between them.](figs/05-en.svg)

The best thing about the goose is her norm. It is $3^2+1^2=10$, and that *is* a multiple of $5$. So the plain numbers do not see why she gets no parcel. The address does: $3+i=(2-i)(1+i)$. There is a piece of $5$ in it, but it is the other one, $2-i$. It belongs to a cart whose wheel is bent to the right. The carter was very willing to drive on until he had such a wheel.

## Puzzles

1. Three villages with $74$, $75$ and $76$ people have written on the same day. Which of them can have two floors? Does any of them need four?
2. The mayor would like four villages with consecutive numbers, such as $72$, $73$, $74$ and $75$, all of them with two floors. Can he find any? And what about three in a row?
3. Rennagrun wants to lay $n$ tiles as one full rectangle, and he writes down all the possible lengths of the front side. For $12$ these are $1$, $2$, $3$, $4$, $6$, $12$. For which $n$ is the number of lengths odd? Think of the gloves.
4. Find two different right triangles with whole sides whose long side is $65$. The rope from tale 6.1 and the crate from 6.3 will help.
5. How many different pairs of floors does the load $1105=5\cdot13\cdot17$ have?
6. Break the house $7+i$ into Gaussian primes. Begin with its norm. Can the cart with the bent wheel deliver there?
7. Put a plate with radius $5$ on squared paper, with its middle on a crossing. How many crossings are under it or on its edge? What does that say about $\pi$?
8. Grandmother makes a condition: four floors, and none of them may be empty. With $7$ it works. Show that it does not work with $8$, and also not with $32$, $128$ and so on for ever.
9. The village behind the quarry sends $23$ blocks and needs nine cubes. What happens if one more person moves in? And if one moves out?

![Figure 6. The plate with radius 5 on squared paper, for puzzle 7.](figs/06-en.svg)

::: {.answers}
**Answers.**

1. Only $74=2\cdot37$ can, with $49+25$. In $75=3\cdot25$ the three is alone, and in $76=4\cdot19$ the nineteen. None needs four: $75$ leaves $3$ by $8$, and $76$ divided by $4$ is $19$, which leaves $3$ as well. For example $75=49+25+1$ and $76=36+36+4$.
2. Four in a row never work, because one of them leaves $3$ when it is divided by $4$. Three in a row do occur, for example $8=4+4$, $9=9+0$, $10=9+1$, or $72=36+36$, $73=64+9$, $74=49+25$.
3. Exactly for the squares. The partner of a front side $d$ is the other side, $n/d$, and the partner of the partner is $d$ again. A length is alone only if $d=n/d$, that is $n=d^2$. So there is one lonely length if $n$ is a square, and otherwise there is none.
4. From $65=8^2+1^2$ come the sides $8^2-1^2=63$ and $2\cdot8\cdot1=16$. From $65=7^2+4^2$ come $49-16=33$ and $2\cdot7\cdot4=56$.
5. Four. All eight divisors leave $1$, so there are $4\cdot8=32$ points on the circle, and each pair of floors takes eight of them. The pairs are $33^2+4^2$, $32^2+9^2$, $31^2+12^2$ and $24^2+23^2$.
6. The norm is $50=2\cdot5\cdot5$. So one piece has norm $2$ and two have norm $5$: $7+i=(1-i)(2+i)(2+i)$. The cart can deliver, because $2+i$ is a factor. The test agrees: $7-2\cdot1=5$.
7. Count by columns. The middle one has $11$ crossings. On each side of it there are columns with $9$, $9$, $9$, $7$ and $1$. That makes $11+2\cdot35=81$, and $81/25=3.24$. A plate with radius $20$ has $1257$ crossings, and $1257/400=3.1425$.
8. Suppose that $8$ divides $a^2+b^2+c^2+d^2$. By $4$, the number of odd sides must be $0$ or $4$. Four odd squares leave $4$ by $8$, so there are none, and all four sides are even. Halve them, and the load is divided by $4$. Thus $128$ leads to $32$, to $8$ and to $2$. But $2=1+1+0+0$ has two empty floors, and doubling does not fill them.
9. With $24=8+8+8$ only three cubes are needed. With $22=8+8+6\cdot1$ it is eight.
:::

## The notebook of the chapter

After the washing-up (Oliver had lost another bet) Alice wrote the chapter on one page.

| Tale | The question | What one does | What comes out | Take care |
|---|---|---|---|---|
| The load | Can I lay a prime on two floors? | Divide by $4$, then guests and chairs | Yes, if it leaves $1$ | A load that leaves $1$ may still be bad: $21$ |
| The windmills | Can one see it? | Two dances in pairs | One lonely cross, so there are square sails | It needs a prime |
| The crate | And if it is no prime? | Look at the primes that leave $3$ | Each must come an even number of times | One must know the primes |
| The address | Why is it so? | Multiply with a turn, $i^2=-1$ | $p=(x+yi)(x-yi)$ | Unique factors need short remainders |
| Four floors | Is there a floor for everybody? | Euler's rule and a descent | Four are always enough | Three have no product rule |
| The fourth rope | When are three enough? | Divide by $4$, then look by $8$ | Always, but for $4^a(8b+7)$ | The obstacle is proved here, the rest is not |

Under it she put a line for herself: a small remainder is good for saying *no*. For a *yes* one has to build something, with chairs, dances, a grid or a staircase.

Rennagrun asked for the pencil. He held it as he holds a trowel, and it took him until supper.

::: {.verse}
**The Floor Layer's Sunday**

| A tray that tells me what's no use,
|     A mill with equal sails,
| A crooked wheel that, once let loose,
|     Will multiply its trails.
|
| A street, a house with i in it,
|     Four floors for one and all,
| Three ropes (five times in six they fit)
|     And socks along the wall.
|
| My father told me: "Patience, son,
|     And any load will lie."
| I'm patient still. But, number one,
|     I count before I try.
:::

Before they went, his wife looked into the sugar box. She did it slowly.

"A hundred and twenty-six," said Rennagrun. "That is twice sixty-three, there is a lonely seven in it, so it needs three floors."

"A hundred and twenty-five," said his wife.

"Two floors!" cried Oliver, with his mouth full. "A hundred and twenty-one and four!"

## The next door

The cart had not yet left the yard when the postman came with a letter from two villages. They have twenty-five people each and have always danced on two equal floors, five by five. Now there had been a wedding, and they wanted to be one village with one single square floor, no band, no cake, nothing.

Rennagrun laid it out in his head. Fifty tiles. A floor of seven by seven takes forty-nine. One person would be left on the cart, and at a wedding too.

![Figure 7. Two floors of five by five make one floor of seven by seven, and one tile is left over.](figs/07-en.svg)

"Perhaps other numbers," said Alice. Two villages of $144$ have $288$ tiles together, and seventeen by seventeen takes $289$. This time one was missing. It was so close, both times, that Oliver wanted to go on until it fitted. But Alice thought of the primes in the crate. In a square each prime comes an even number of times. In two equal squares together there is one more two than there should be. So it will never fit, for no two villages in the world.

And yet $7$ to $5$ almost does it, and $17$ to $12$ does it even better. In the next valley, said the carter, there was a man who cut teeth into wheels and had the same trouble all day long: he was told a ratio that no two whole numbers have, and he had to deliver on Friday. Which fraction with a small denominator comes nearest to a number that is no fraction?
