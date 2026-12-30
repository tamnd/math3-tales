---
title: The Workshop of the Scales
form: 2
quote: "It is forbidden to ask a bag what is in it. It is allowed to ask three bags and work it out behind their backs."
by: "The rules of the bean game"
---

Professor Abel had put five paper bags beside the kitchen scales in the laboratory and gone away, which he considered a form of teaching.

Beside the bags lay a cake receipt, a town map without a town, and a tin of beans. Oliver looked into the tin, was disappointed, and put the lid back. There are three experiments here, and for the second and the third you need another person. After them come ten puzzles.

## The laboratory

### How many price lists?

You know such receipts from tale 2.4. These come from another shop, and nobody has asked this baker for a price yet. One apple cake and one pear cake cost $10$ coins together. That is the first receipt, and it stays. For the second one you have a choice of three:

- two apple cakes and two pear cakes for $20$ coins,
- two apple cakes and two pear cakes for $21$ coins,
- one apple cake and two pear cakes for $13$ coins.

Which prices fit both receipts?

::: {.play #cake-receipts}
![Figure 1. The first receipt with the third of the choices. Both receipts are lines. The point is a price list: 7 coins for an apple cake and 3 for a pear cake. It lies on both lines, so it fits both receipts.](figs/01-en.svg)

**The baker's receipts.** Choose a second receipt. Guess first how many price lists fit: none, one, or infinitely many. Then move the point along the blue line and collect the lists that fit. On paper, draw the line $x+y=10$ on squared paper, with $x$ for the apple cake and $y$ for the pear cake. One player draws the line of a second receipt. The other player says how many points lie on both, and names one if there is one.
:::

With the first choice there are infinitely many price lists, because the second receipt only doubles the first. With the second choice there is none, for twice $10$ is not $21$. With the third there is exactly one: the second box has one pear cake more and costs $3$ coins more. So a pear cake costs $3$ and an apple cake $7$.

The point can also walk below nought. There a cake has a negative price, and the baker would pay you for taking it away. The equations have nothing against this.

### Five bags of beans

You need five paper bags, a pencil, some dry beans and a second person. Mark two bags with an $R$ for red, two with a $B$ for blue, and one with a $W$ for white. While you look out of the window, the other person fills the bags. Bags with the same letter must get the same number of beans, and on the kitchen scales you can test whether they weigh the same. Let $x$ be the number of beans in a red bag, $y$ in a blue one and $z$ in the white one.

Now you may ask for three totals, for example "How many beans are in all the red bags together with the white one?" But each question must take in at least two colours, so that nobody can simply ask what is in a bag. Alice asked for these three.

| Bags in the question | Equation | Beans |
|---|---|---:|
| One red, one blue, one white | $x+y+z$ | $12$ |
| Two red, one blue, one white | $2x+y+z$ | $16$ |
| One red, two blue, one white | $x+2y+z$ | $17$ |

![Figure 2. The three questions. The second one has one red bag more than the first, and the third one has one blue bag more.](figs/02-en.svg)

The second question contains the first one and one more red bag. So the red bag has $16-12=4$ beans. In the same way the blue bag has $17-12=5$. For the white one $12-4-5=3$ are left. Alice had chosen her questions so that the elimination was nearly done before it began.

Then it was Oliver's turn, with the same bags. He asked for one red and one blue bag, which was $9$. He asked for one blue and one white, which was $8$. Then he asked for one red, two blue and one white. That was $17$, and he could have known it, for his third question was his first two questions put together. It was a row of zeros before anybody had counted a bean. If the blue bag has $t$ beans, the red one has $9-t$ and the white one $8-t$. This fits for each whole number $t$ from $0$ to $8$, so Oliver was left with nine possibilities.

Play it a few times, and try to find three questions as useless as his. Then try something else: put one bean too many into one of the red bags, and see what the totals say. Sometimes they cannot all be true, or a bag gets half a bean or fewer than none. Then you know that something is wrong. Sometimes they still give whole numbers, and nobody notices.

### A town on paper

Draw this map on a large sheet. It has five squares and six streets with arrows. Twenty beans walk in at $A$, and twenty walk out at $E$. No bean stays in a square.

![Figure 3. The town with six streets. Each letter is the number of beans that walk along that street.](figs/03-en.svg)

First the second person needs numbers that fit at every square. For this, walk the beans one after the other along the arrows from $A$ to $E$, each on any way you like, and make a mark at each street that it uses. Say that $5$ beans take the way $a,c,e$, that $7$ take $a,d,f$ and that $8$ take $b,e$. Then $5+7=12$ beans have used street $a$, and $5+8=13$ have used street $e$. The numbers fit by themselves, because each bean that comes into a square also leaves it.

The second person writes each number on its street and covers it with a strip of paper. You want to know all six numbers. How many strips must you lift?

There are six unknowns, and each square gives an equation:

| Square | Beans that walk in | Beans that walk out |
|---|---:|---:|
| $A$ | $20$ | $a+b$ |
| $B$ | $a$ | $c+d$ |
| $C$ | $b+c$ | $e$ |
| $D$ | $d$ | $f$ |
| $E$ | $e+f$ | $20$ |

One of the five equations follows from the other four, as in the city of pipes. So the rank is $4$, and $6-4=2$ unknowns are free. One strip is never enough, and two can be.

But not any two. Suppose that $a=12$ is under the first strip. If you now lift $b$, you find $8$, and that was known, because $a+b=20$. Lift $c$ instead and find $5$. Then $d=12-5=7$, $e=8+5=13$ and $f=7$, and the town has no more secrets.

Take $d$ and $e$, for example. The squares $A$, $B$ and $C$ lie on one side of these two streets, and $D$ and $E$ lie on the other. All twenty beans must cross over, so $d+e=20$, and after the first strip the second one tells you nothing new. Or take $d$ and $f$. What walks into the square $D$ walks out again, so $d=f$. There are four such bad pairs: $a$ and $b$, $e$ and $f$, $d$ and $f$, $d$ and $e$. In each of them the two streets are the only ways between one part of the town and the rest.

## Puzzles

1. In a yard there are hens and dogs, $36$ heads and $100$ legs. How many hens are there?
2. Two numbers have the sum $15$ and the difference $3$. Which numbers are they?
3. A book and two pens cost $12$ coins. Two books and two pens cost $20$ coins. What does each thing cost?
4. How many solutions has each of these systems? First: $x+y=7$ and $3x+3y=21$. Second: $x+y=4$ and $x+y=6$. Third: $x+y=4$ and $x-y=6$.
5. You may only go steps of the kind $(1,2)$ and of the kind $(3,1)$. How do you get from $(0,0)$ to $(9,8)$?
6. In the system $x+2y=3$, $2x+cy=7$ somebody has spilt ink on the number $c$. For which $c$ is there no solution? What happens for $c=5$?
7. A linear system has the solutions $(1,3)$ and $(3,7)$. More you are not told. Name three more solutions.
8. A camping stove burns propane. One piece of it has $3$ carbon and $8$ hydrogen atoms. With pairs of oxygen atoms it becomes carbon dioxide, with $1$ carbon and $2$ oxygen, and water, with $2$ hydrogen and $1$ oxygen. How many pairs of oxygen does one piece of propane need?
9. A machine solves a large system without noughts. How many times as long does it need, about, for three times as many unknowns?
10. Oliver says that he has found a linear system with two equations and three unknowns that has exactly one solution. Why has he made a mistake?

::: {.answers}
**Answers.** 1. With $x$ hens and $y$ dogs we have $x+y=36$ and $2x+4y=100$. Two times the first equation, taken away from the second, leaves $2y=28$. So there are $14$ dogs and $22$ hens. Or let all the dogs stand on two legs. Then there are $72$ legs on the ground, and the other $28$ belong to $14$ dogs.

2. From $x+y=15$ and $x-y=3$ we get $2x=18$ by adding. The numbers are $9$ and $6$.

3. The second purchase has one book more, and it costs $8$ coins more. So the book costs $8$ coins and a pen costs $2$.

4. The first has infinitely many, because the second equation is three times the first. The second has none, because one sum cannot be $4$ and $6$. The third has exactly one: $x=5$, $y=-1$.

5. With $x$ steps of the first kind and $y$ of the second we need $x+3y=9$ and $2x+y=8$. This gives $x=3$ and $y=2$. It is the column picture of tale 2.1.

6. Two times the first equation, taken away from the second, leaves $(c-4)y=1$. For $c=4$ this says $0=1$, and there is no solution. For $c=5$ it says $y=1$, and then $x=1$.

7. If two points solve all the equations, the whole line through them does. From the first point to the second the step is $(2,4)$. So $(5,11)$, $(-1,-1)$ and the middle $(2,5)$ are solutions too.

8. Let $a$ pieces of propane and $b$ pairs of oxygen give $c$ pieces of carbon dioxide and $d$ of water. Carbon says $3a=c$, hydrogen says $8a=2d$, and oxygen says $2b=2c+d$. For $a=1$ we get $c=3$, $d=4$ and $b=5$. It needs five pairs.

9. About $3\cdot3\cdot3=27$ times as long.

10. Two equations give at most two pivots. So at least one of the three unknowns has no pivot and is free, if there is a solution at all. Then there are infinitely many. With two equations and three unknowns there are none or infinitely many, and never exactly one.
:::

## The notebook of the chapter

| Idea | Picture to remember | The question that it answers |
|---|---|---|
| Row picture | Two chalk lines that cross | Which numbers fit all the equations at once? |
| Column picture | Some steps of each arrow, up to the target | How much of each thing do we need? |
| Elimination | The same goods go away from both pans | How do we get rid of one unknown after the other? |
| Row operations | Each step can be taken back | Are the answers still the old ones? |
| Rank | A fourth note that only repeats | How many equations say something new? |
| Free unknown | The point that slides along the line | How do we write down all the answers? |
| Homogeneous system | Balloons and iron weights that hold each other in the air | In which direction do the answers slide? |
| Network | Water that runs round and round | Which pipes must be measured? |
| Cost | A tower of square layers of tiles | How long will it take? |
| Pivot and condition | A letter weighed with a horse, and two nearly equal pencil lines | Can we trust the answer? |

::: {.verse}
**Good Night to the Scales**

| Take equal loads from left and right:
|     The scales will never mind.
| Go on like that from morn to night,
|     And see what's left behind.
|
| One sack alone? Then you are done,
|     Its weight is plain to see.
| But nought and nought? Then look for one
|     Whose weight may still be free.
|
| And nought upon the left-hand side
|     With seven on the right?
| Then someone slept, or someone lied.
|     Put out the lamp. Good night.
:::

## The next door

Mr Edmund has his iron weights back, and he now weighs in one way only: first one sack of tea with one of cinnamon, and then two of tea with one of cinnamon. A sack of tea does not weigh the same in every delivery. So each ship brings him a new pair of numbers, and he works out the two sums again.

The professor had watched this for a week. From a cupboard he took a small wooden box with four dials, and he set them to $1$, $1$, $2$ and $1$, the numbers of the sacks. Alice wrote $(6,4)$ on a slip of paper and pushed it in at one side. On the other side came out $(10,16)$, because the upper dials give $1\cdot6+1\cdot4=10$ and the lower ones $2\cdot6+1\cdot4=16$. The box did what Mr Edmund did, only without sighing.

Then Oliver pushed in a drawing of a square, because he wanted to see what would happen. Each point of a drawing is a pair of numbers too, and the box worked on all of them. The corner $(1,1)$ went to $(1+1,\,2+1)=(2,3)$. Out came a slanting square, a parallelogram. He turned the last dial from $1$ to $2$ and pushed the square in again. This time there was only a thin line on the paper, and the whole square had gone into it.

![Figure 4. The box with four dials. The first one makes a parallelogram from the square. In the second one only the last dial is different, and the square becomes a line.](figs/04-en.svg)

One and one, two and two: Alice knew these numbers from the cake receipts that said the same thing twice. So the four numbers of a system could do something to a whole sheet of paper at once, and not only to one pair. What else could such a box do, and could it be turned backwards?
