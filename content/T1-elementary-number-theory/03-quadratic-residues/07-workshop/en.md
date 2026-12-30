---
title: The Workshop in the Cave
form: 2
quote: "Please do not feed the echo. It comes back for more."
by: "Sign at the entrance of the cave"
---

Gunnakarr had to go down to the valley and buy salt, for he has 76 bowls now. He gave Alice the key of the cave, a bag of beans and the advice not to shout anything that she did not want to hear twice.

So the cave is empty this evening. The goats lie on the grass behind the last gate, and nobody is counting anything. Three experiments and ten puzzles are waiting here. For two of the experiments you do not need a cave, only a kitchen.

![Figure 1. The key, the beans and the entrance. Everybody may come in.](figs/01-en.svg)

## The laboratory

### A hall of your own size

In the halls of the six tales somebody else had chosen the size. Now you choose it. A goat calls, her number is squared, the gate with the remainder opens, and all callers of this gate raise their horns.

::: {.play #own-hall}
![Figure 2. The hall of 13. Goat 5 calls, 25 leaves 12, and gate 12 opens. Its callers are 5 and 8.](figs/02-en.svg)

**A hall of your own size.** Find a hall in which one gate has four callers. Then find the one in which a gate has eight. There is exactly one such size from 5 to 30. On paper: choose a size from 5 to 30, write its numbers in a circle, square each number and draw an arrow from it to its remainder. Then count the arrows that arrive at each gate. The number 0 has no gate.
:::

Guess before you begin: are the sizes with four callers rare? Here are all the halls from 5 to 30.

| Most callers of one gate | Sizes of the halls |
|---|---|
| 2 | 5, 6, 7, 9, 10, 11, 13, 14, 17, 19, 22, 23, 25, 26, 29 |
| 3 | 18 |
| 4 | 8, 12, 15, 16, 20, 21, 28, 30 |
| 6 | 27 |
| 8 | 24 |

All odd primes stand in the first row, as the first tale promised. The hall of 24 is $8\cdot3$, and gate 1 has $4\cdot2=8$ callers there. But 18 and 27 do not look like anything from the tales.

The reason is that this table looks at all gates, also at those whose number has a common divisor with the size. In the hall of 18 the crowded gate is gate 9, and its callers are $3$, $9$ and $15$. Cut $18$ into $2$ and $9$. In the hall of 2 there is one caller for it. In the hall of 9 gate 9 is the number $0$, and the squares of $0$, $3$ and $6$ all leave $0$ there. So there are $1\cdot3=3$ callers. In puzzle 9 you will see the same thing in the hall of 27.

### Beans on a strip

You need a strip of paper and at least six beans. Write the numbers from 1 to 12 on the strip, side by side, all with the same width. This is the hall of 13. Fold the strip in the middle, between 6 and 7, and open it again.

Choose a gate, for example gate 5. Walk in steps of 5 round the hall and put a bean on each of the first six places: 5, 10, 2, 7, 12, 4. Between 12 and 1 lies the place 0. It has no field on the strip, but you must count it. So five steps from 10 are 11, 12, 0, 1, 2. Count the beans beyond the fold. There are three, and three is odd, so gate 5 stays shut. That is the lemma of Gauss from the third tale.

![Figure 3. Six beans for gate 5. Three of them lie beyond the fold.](figs/03-en.svg)

| Gate | Places of the six beans | Beyond the fold | The gate is |
|---|---|---|---|
| 2 | 2, 4, 6, 8, 10, 12 | 3 | shut |
| 3 | 3, 6, 9, 12, 2, 5 | 2 | open |
| 4 | 4, 8, 12, 3, 7, 11 | 4 | open |
| 5 | 5, 10, 2, 7, 12, 4 | 3 | shut |

Now close the strip carefully, so that each bean beyond the fold comes to lie on its partner in the lower half. Will two beans ever share a place? Try it with any gate from 1 to 12. In the end there is always one bean on each number from 1 to 6. If you find two on one number, you have made a mistake, perhaps at the place 0.

### Which row is the coin?

Here are three rows. Two of them come from the gates of halls, one full field for each open gate and one empty field for each shut one. The third comes from a coin. In all three about one half is full. Row C has 30 fields and the other two have 28, but that does not help you, for a coin can be thrown as often as one likes.

![Figure 4. Three rows. Which one was thrown with a coin?](figs/04-en.svg)

Do not count. Write down your guess first. Then read each row from the left, and after that from the right, and compare. The answer stands at the end of the answers to the puzzles.

Here is why it works. The gates $a$ and $p-a$ differ by the factor $-1$. If the last gate is open, both are open or both are shut. If the last gate is shut, one of them is open and the other is shut. So the row of a prime hall is always one of two kinds, and a coin knows nothing of this.

Take a coin from the kitchen, throw it 28 times and write down your own row. Can it be the same from both ends by accident? Yes, but for this 14 pairs must agree, and the chance is $1$ in $2^{14}=16\,384$. If your row does it, show it to somebody quickly, for you will not see it again soon.

## Puzzles

1. Who opens gate 10 in the hall of 13?
2. Is gate 5 open in the hall of 17? Use only three squarings.
3. The hall of 29 is large and dark. Which of the gates $-1$, $2$ and $-2$ are open? You may divide 29 by 8, and nothing else.
4. The hall of 11 has the size $4\cdot2+3$. Find a caller of gate 3 with one power, and then the other caller.
5. How many goats stand in front of gate 1 in the hall of 105? Goat 34 is one of them. Which factors of 105 does she give away? (Goat 1 stands there too.)
6. A slip of paper says $x^2+4x+1\equiv0$ in the hall of 13. Who wrote it?
7. In a prime hall the gates 2 and 3 are shut. What about the gates 6, 12 and 18?
8. In the hall of 97 Gunnakarr carries his bed from gate 1. At which gate does he stop at the latest, if you know only the bound, and that the number of the gate is a prime? And where does he stop?
9. In the hall of 27, six goats stand in front of gate 9. Find them. Why is this no contradiction to the rule that a power of an odd prime gives two callers or none?
10. Find the smallest prime hall in which the gates 2 and 3 and the last gate are all open.

::: {.answers}
**Answers.**

1. Goats $6$ and $7$, for $6^2=36=2\cdot13+10$, and $7=13-6$.
2. No. $5^2=25\equiv8$, $5^4\equiv64\equiv13$ and $5^8\equiv169\equiv16$, which is $-1$. By Euler's criterion the gate stays shut.
3. $29$ leaves $5$ by $8$. So it leaves $1$ by $4$, and $-1$ is open. Gate $2$ is shut, because only the remainders $1$ and $7$ open it. And $-2$ is open times shut, so it is shut.
4. $\frac{11+1}4=3$ and $3^3=27\equiv5$. The callers are $5$ and $6$, for $5^2=25\equiv3$.
5. $105=3\cdot5\cdot7$, so $2\cdot2\cdot2=8$ goats. Goats $34$ and $1$ are no pair. $34-1=33$ shares the factor $3$ with $105$, and $34+1=35$ gives the factor $35$.
6. Goat $2$ or goat $7$. $D=16-4=12\equiv-1$, and the callers of the last gate are $5$ and $8$. From $2x+4\equiv5$ we get $x=7$, from $2x+4\equiv8$ we get $x=2$.
7. $6=2\cdot3$ is shut times shut, so it is open. $12=2^2\cdot3$ is shut, and $18=2\cdot3^2$ is shut too, for a square changes nothing. The hall of 29 is an example.
8. $(n-1)n<97$ allows $n$ up to $10$, and $n$ must be a prime. So it is gate 7 at the latest. In the hall he stops at gate 5.
9. $3$, $6$, $12$, $15$, $21$ and $24$. The rule needs a gate whose number the prime does not divide, and $3$ divides $9$.
10. The hall of 73. For $2$ and $-1$ the size must leave $1$ by $8$. The first such primes are $17$, $41$ and $73$. In the halls of 17 and 41 gate 3 is shut. In the hall of 73, goat 32 opens gate 2, goat 21 opens gate 3 and goat 27 opens gate 72.

**The three rows.** The coin is row B. Row A is the same from both ends. It is the hall of 29, where the last gate is open. In row C, read from the right, each full field has become empty and each empty one full. It is the hall of 31, where the last gate is shut. Row B does neither.
:::

## The notebook of the chapter

| Tale | Idea | What it is for |
|---|---|---|
| 1 | $x$ and $-x$ have the same square, so half of the gates open | To count the squares modulo $p$ |
| 2 | The power $\frac{p-1}2$ gives $1$ or $-1$ | To test a gate without looking for a caller |
| 3 | $p$ modulo $4$ decides for $-1$, and $p$ modulo $8$ for $2$ | To answer for endlessly many halls at once |
| 4 | A shut gate makes a small dial, and the try goes half of the missing steps | To find the caller |
| 5 | The parts of the size answer one by one | To count callers in every hall, and to find factors |
| 6 | The sum of the signs is $-1$, and the first shut gate is near | To know something about the whole row |

::: {.verse}
**Closing Time**

| The goats have gone up where the grass is still wet,
|     The beans have gone back in the bag,
| The bed has been carried to where it is quiet,
|     The key has been found, with its tag.
|
| And if you call in from the door of the cave,
|     It squares what you said and replies.
| But whether you called with a plus or a minus
|     It cannot find out, though it tries.
:::

## The next door

One evening Alice stood in the hall of 41 and called 13. Gate 5 opened, for $169=4\cdot41+5$. Then she went to the hall of 5 and asked for gate 41. There is no such gate, but $41$ leaves $1$, and gate 1 opens. So gate 5 is open in the hall of 41, and gate 41 is open in the hall of 5. She tried other pairs of primes.

| Two primes | Does the gate of the first open in the hall of the second? | Does the gate of the second open in the hall of the first? |
|---|---|---|
| 5 and 41 | yes | yes |
| 3 and 13 | yes | yes |
| 5 and 13 | no | no |
| 3 and 7 | no | yes |
| 3 and 11 | yes | no |

The first three pairs agree, and the last two do not. The two halls have nothing to do with each other: other gates, other goats, another echo. How can one of them know what the other one answers?

![Figure 5. Two hills with fog between them. Each one has its own answer, and nobody can see from one to the other.](figs/05-en.svg)

For this one must leave the cave. Outside there are two hills, and between them lies fog. On each hill somebody waits for an answer from the other side. If gate 5 opens in the hall of 41, must gate 41 open in the hall of 5?
