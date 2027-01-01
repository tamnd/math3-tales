---
title: The Shed After Hours
form: 2
quote: "Whoever hits the mark may keep the water. Whoever floods the yard may keep the mop."
by: "The sign on the pump"
---

The new wall stands, and the mason has gone to have a look at it from the inn. The shed is open. On the bench there are six jugs, a pair of scissors, a sheet of paper and five cups that nobody has washed. The donkey stands in the door and looks on. Whoever comes in may try the things out.

## The laboratory

### 1. One litre, please

The tub is empty and holds $60$ litres. There are three pairs of jugs: $4$ and $7$ litres, $6$ and $10$ litres, $9$ and $14$ litres. None of them has a mark. You may pour a full jug into the tub, or take a full jug out of it, and each of these is one step.

::: {.play #two-jugs}
![](figs/01-en.svg)

**With which pairs can you get exactly one litre into the tub?** Say your guess aloud before the first jug. After that try it, with as few steps as you can.

On paper it goes like this. Choose a pair and write down $0$. In each step you add one of the two numbers or take one away. You must never go below $0$ or above $60$. Do you come to $1$? Make a dot for each number at which you have been, on a line from $0$ to $60$, and look at the dots.
:::

This is what comes out. Read it after your guess.

| Jugs | Greatest common divisor | Smallest amount | How |
|---|---:|---:|---|
| $4$ and $7$ | $1$ | $1$ litre | $4+4-7$, three steps |
| $6$ and $10$ | $2$ | $2$ litres | $6+6-10$, three steps |
| $9$ and $14$ | $1$ | $1$ litre | $14+14-9-9-9$, five steps |

The pair in the middle looks harmless, and it is the one that never does it. $2$ goes into $6$ and into $10$, so by 8.2 it goes into each amount in the tub, and it does not go into $1$. All your dots lie on even numbers. The jugs of $9$ and $14$ are larger and look more awkward, but they have only the common divisor $1$. By 8.5 that is enough.

### 2. The sheet that is cut into squares

You need a sheet of A4 paper, a ruler and scissors. Cut the sheet so that it is $27$ centimetres long and $21$ wide. Now cut off the largest square that the sheet has room for. A strip is left. From the strip cut off the largest square again, as often as it goes, and then do the same with the next strip. How large will the last square be? Say a number first, then cut.

![Figure 1. The first cut. What happens to the strip is your job.](figs/02-en.svg)

The table shows all the cuts. Read on only after your last one.

| Sheet or strip | Squares cut off | What is left |
|---|---|---|
| $27$ by $21$ | $1$ with side $21$ | $21$ by $6$ |
| $21$ by $6$ | $3$ with side $6$ | $6$ by $3$ |
| $6$ by $3$ | $2$ with side $3$ | nothing |

These are the divisions of 8.4, $27=1\cdot21+6$, $21=3\cdot6+3$ and $6=2\cdot3+0$, and the last square has the side $\gcd(27,21)=3$. Lay the squares together again and you see the way up. The small square fits the strip, so it fits the square of $6$, so it fits the square of $21$ and the whole sheet. With $9\cdot7=63$ small squares one could cover the sheet without a gap.

![Figure 2. The sheet of 27 by 21, cut to the end. The last square fits into all the others.](figs/03-en.svg)

Now take a sheet of A4 as it comes out of the packet. It is $297$ millimetres long and $210$ wide. One square with side $210$ comes off, then two with side $87$, two with side $36$, two with side $15$, two with side $6$ and two with side $3$. Why always two? A4 is made so that half a sheet has almost the same shape as a whole one. The last puzzle shows what this has to do with the twos.

### 3. Five cups learn to count

You need nothing but five cups. Put them in a row, all of them upside down. A cup that stands counts $16$, $8$, $4$, $2$ or $1$, from left to right, and a cup that is upside down counts $0$. So the row now shows the number $0$.

To count one further, turn the last cup on the right. If it stands now, you have finished. If it is upside down now, go to the next cup on the left and do the same with that one. Try it up to $5$. Then guess: how far do five cups count? And how many times will you have turned a cup by then? Write both guesses down before you read on below the picture.

![Figure 3. One step, from 11 to 12. Three cups had to be turned.](figs/04-en.svg)

The row counts to $16+8+4+2+1=31$. For the turns look at one cup at a time. The last cup is turned at each step, the one beside it at every second step, the next at every fourth.

| The cup counts | $1$ | $2$ | $4$ | $8$ | $16$ |
|---|---:|---:|---:|---:|---:|
| How often it is turned up to $31$ | $31$ | $15$ | $7$ | $3$ | $1$ |

Together that is $57$, fewer than two for each step. Most steps are short, and only the step from $15$ to $16$ turns all five. The rule is the packing of 8.6. When the last cup already stands, one more single notch makes a pack of two. The place for the single ones becomes empty, and the pack goes one place to the left. At $31$ all the cups stand. One more step turns all five of them, and the row says $0$ again. For the number $32$ you need a sixth cup.

## Puzzles

The first ones are easy. For the last two take a chair.

1. Two lamps have just flashed together. One flashes every $12$ seconds and the other every $18$. When do they next flash together?
2. You have jugs of $9$ and $15$ litres. Which of the amounts $3$, $4$ and $6$ litres can you make?
3. Which common divisors can two neighbours such as $n$ and $n+1$ have? And $n$ and $n+2$?
4. Today is Wednesday. What day was it $1000$ days ago?
5. In which base is the number two hundred written $242$?
6. The digits of $7215$ add up to $15$. Show that a number and the sum of its digits always have the same remainder by $9$. What takes the place of the $9$ if one counts in dozens? Test it with $200=(148)_{12}$.
7. For jugs of $9$ and $14$ litres Alice has the recipe $2\cdot14-3\cdot9=1$, and Oliver has $11\cdot9-7\cdot14=1$. Both are right. How does one get from one to the other, and are there more?
8. On a balance there is a sack that weighs a whole number of kilograms, at most $13$. You have three stones of $1$, $3$ and $9$ kilograms, and you may put them on both sides, also beside the sack. Can you always find the weight?
9. A sheet has the sides $1$ and $\sqrt2$. Here $\sqrt2$ is the positive number whose square is $2$, about $1.414$. Cut off one square with side $1$. Show that from the strip one can cut two squares, and that the new strip has the same shape as the old one. What follows for $\sqrt2$?

::: {.answers}
**Answers.**

1. After $36$ seconds. The first lamp flashes after $12,24,36$ seconds and the second after $18,36$. The first number in both rows is the least common multiple of 8.5.
2. $6=15-9$ and $3=9+9-15$. $4$ is impossible, because $3$ goes into $9$ and $15$ but not into $4$.
3. A common divisor goes into the difference. For $n$ and $n+1$ this is $1$, so only $1$ and $-1$ are left. For $n$ and $n+2$ it is $2$. If $n$ is even, $2$ goes into both, and the greatest common divisor is $2$. If $n$ is odd, it is $1$.
4. A Thursday. $-1000=(-143)\cdot7+1$, so one goes back $143$ full weeks, and that is one day too far. From Wednesday one day forward is Thursday.
5. In base $9$. Try it: in base $8$ the number is $2\cdot64+4\cdot8+2=162$, too small, and in base $9$ it is $2\cdot81+4\cdot9+2=200$. A larger base gives more. One can also calculate. From $2b^2+4b+2=200$ comes $b^2+2b+1=100$, and the left side is $(b+1)^2$. So $b+1=10$.
6. $10-1$, $100-1$, $1000-1$ and so on are $9$, $99$, $999$, multiples of $9$. If one takes the sum of the digits away from the number, a digit $d$ in the place of the $100$ leaves $99d$, and the other places do the same. So the difference is $9m$ for a whole number $m$. If the number is $9q+r$, then the sum of its digits is $9q+r-9m=9(q-m)+r$, and the remainder is the same $r$. In dozens it is $11$, because $12-1$, $144-1$ and all the others are multiples of $11$. For $200$ the sum is $1+4+8=13$, and $200-13=187=17\cdot11$.
7. Alice's recipe with $14$ more jugs of $9$ and $9$ fewer jugs of $14$ is Oliver's: $-3+14=11$ and $2-9=-7$. This adds $14\cdot9$ and takes away $9\cdot14$, so the amount stays the same. One can do it again and again, in both directions, so there are infinitely many recipes.
8. Yes. Each stone lies opposite the sack, beside it, or on the bench, so it counts plus, minus or nothing. The single stone reaches $-1,0,1$. The $3$ moves this row of three by $3$ down or up. The three pieces are $-4,-3,-2$ and $-1,0,1$ and $2,3,4$, and together they are all the numbers from $-4$ to $4$. The $9$ moves this row of nine by $9$. The pieces go from $-13$ to $-5$, from $-4$ to $4$ and from $5$ to $13$, and again nothing is missing. For example $5=9-3-1$: the $9$ alone on one side, the $3$ and the $1$ beside the sack. A sack of $14$ is too heavy, because $1+3+9=13$.
9. The strip has the sides $1$ and $s=\sqrt2-1$. Two squares with side $s$ leave $1-2s=3-2\sqrt2$. But $s\cdot s=2-2\sqrt2+1$ is the same number. So the new strip has the sides $s$ and $s\cdot s$, the old one has $1$ and $s$, and each side has become smaller by the same factor $s$. So it goes on with two squares each time, and it never stops.

   For a sheet whose sides are whole numbers it always stops. If $\sqrt2$ were a fraction $p/q$, a sheet with the sides $q$ and $p$ would have the same shape as ours. So its cutting would never stop, and yet its sides are whole numbers. That cannot be. So $\sqrt2$ is not a fraction.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| What may a proof about integers use? | The rules on the board, and that nothing lies between $0$ and $1$ | An inequality turns round if one multiplies by a negative number |
| Does $a$ fit into $b$? | $a\mid b$ means $b=a\cdot k$, and then $a$ also fits into sums and differences | From $a\mid b\cdot c$ it does not follow that $a$ fits one of the two |
| And if it does not fit? | $a=qb+r$ with $0\le r<b$, in exactly one way | Below $0$ the remainder is still not negative |
| What is the longest common measure? | Replace the larger number by the remainder until it is $0$ | $\gcd(0,0)=0$ is an agreement |
| What can be made of $a$ and $b$? | The multiples of $\gcd(a,b)$, and nothing else | There are many recipes for one amount |
| How does one write a large number? | Divide by the base, and write the remainders from right to left | The digits say nothing until one knows the base |

::: {.verse}
**The Last Thing You Measured With**

| If something is left, it is less than the rod.
| Then measure the rod with it. Onward you plod,
| And do it again till there's nothing to spare:
| The last thing you measured with fits the whole pair.
|
| Two jugs and a tub, and you make, if you try,
| Each multiple of it, the low and the high.
| For all other numbers no pumping at all:
| You'd only get wet. Ask the shoes on the wall.
:::

## The next door

The mason came back from the inn and wanted to clear out the old rods. They were to become short ones for the children of the village. He has his conditions. Each rod is sawn into equal parts, and each part has a whole number of fingers. Parts of one finger do not count, because he calls that sawdust.

Alice drew the marks and Oliver sawed. Rod 12 left them a choice: two parts of $6$ fingers, three of $4$, four of $3$ or six of $2$. Rod 9 could be sawn in one way only, into three parts of $3$. At rod 13 Alice tried two, three, four, five and six parts. Each time something was left over, and with more parts than six they would be shorter than two fingers.

![Figure 4. The rods 2 to 13. The orange ones have come back whole.](figs/05-en.svg)

In the evening some rods were still whole, and Oliver hung them on a nail of their own: $2,3,5,7,11,13$. He looked at the row for a long time. The steps between them are $1,2,2,4,2$, and that is not much of a rule. Then he noticed something else. Whenever a sawn part was sawn again, and again, until no part could be sawn any more, only copies of the rods on the nail lay on the floor. What kind of rods are these, that refuse the saw and of which all the others are made?
