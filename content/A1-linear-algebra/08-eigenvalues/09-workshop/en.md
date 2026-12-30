---
title: Eigenvectors in the Kitchen Drawer
form: 2
quote: "I have lost every round, and I still have all my beans."
by: "The second pot, with twenty-five beans"
---

In the kitchen of the red brick shed there is a drawer that has not been closed since Easter. It holds an old stocking, a felt pen, a bag of dried beans, some string, and a spoon that belongs to nobody. Professor Abel says that it is the best equipped laboratory in town. Three experiments wait in it, and ten puzzles after them. For the first experiment a pencil is enough, and you need not even wash your hands.

## The laboratory

### Experiment 1. Find the lines that stay

Here are five machines. A blue arrow goes in and an orange arrow comes out. Turn the blue arrow until the orange one lies on the same line. Then you have found an eigenvector, its number appears below the picture, and a dashed line marks the place.

Before you touch anything, make a guess: how many such lines does the machine have?

::: {.play #rubber-sheet}
![](figs/play-still-en.svg)

**The rubber sheet.** Choose a machine, guess the number of its lines, and look for them by turning the blue arrow. The button "One more pass" puts the orange arrow in again. On paper: draw a cross with east and north, choose an arrow $(x,y)$, and draw the arrow that the table below makes of it. Try the eight directions of a compass first: east, north-east, north, and so on all the way round. Then try some in between. The picture shows the start $(1,\ 0.5)$ on the rubber map.
:::

| Machine | What it makes of $(x,y)$ |
|---|---|
| The rubber map | $(2x+y,\ x+2y)$ |
| The sideways push | $(x+y,\ y)$ |
| The mirror | $(x,\ -y)$ |
| The crooked press | $(2x,\ x+y)$ |
| The quarter turn | $(-y,\ x)$ |

When you have found all the lines you can, look at three things more closely. Do the two lines of the crooked press stand at a right angle? What happens in the mirror to an arrow that points straight up, and does it count? And where does the button "One more pass" take you on the rubber map, if you press it again and again? The answers stand below the puzzles.

### Experiment 2. The stocking

You need an old thin stocking, a felt pen, a plate, a ruler, and somebody who holds the other end.

1. Lay the stocking flat on the table, without pulling. Draw round the plate, or a cup if the stocking is narrow. Mark the middle, and draw eight arrows from the middle to the rim, like the spokes of a wheel.
2. Now each of you takes one end and pulls, slowly and evenly. The circle becomes long.
3. Which arrows still point where they pointed before? Which ones lean over, and to which side?

![Figure 1. The stocking before and after the pull, if it becomes 1.5 times as long and 0.8 times as wide. The dashed lines are the old directions of the blue arrows.](figs/01-en.svg)

The arrows along the pull only become longer, and the arrows across it only become shorter. The four others lean towards the pull. So the stocking has two lines that stay, and you can measure their eigenvalues: divide the new length by the old one. In the picture an arrow of 8 centimetres became 12 centimetres along the pull and 6.4 centimetres across it. The eigenvalues are $12:8=1.5$ and $6.4:8=0.8$. For the matrix we need two axes. Let the first one run along the pull and the second one across it. Then the matrix is

$$A=\begin{pmatrix}1.5&0\\0&0.8\end{pmatrix}$$

Your own numbers will be different. Use them to predict something that you have not measured. An arrow at $45^\circ$ goes from $(1,1)$ to $(1.5,\ 0.8)$, and that is an angle of $28^\circ$. Pull again and check it with the pen on the cloth.

The rule is not perfect. Near your hands the stocking is gathered into folds, and there it stretches in a different way. A matrix describes only a stretch that is the same everywhere, so keep your circle in the middle.

### Experiment 3. Three pots of beans

You need three pots, a bag of dried beans, and a sheet of paper. Put 25 beans in each pot. In every round do this:

- First pot: count the beans, and add one bean for every five.
- Second pot: do nothing.
- Third pot: count the beans, and take one away for every five.

If the number cannot be divided by five, divide all the same and round to the nearest bean. With 43 beans you get $43:5=8.6$, so nine beans go in, and there are 52. What do you think, how many beans will be in each pot after six rounds? Cover the table, and write your guess down before you start.

| Round | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| First pot, times 1.2 | 25 | 30 | 36 | 43 | 52 | 62 | 74 |
| Second pot, times 1 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| Third pot, times 0.8 | 25 | 20 | 16 | 13 | 10 | 8 | 6 |

![Figure 2. The beans in the three pots after each round.](figs/02-en.svg)

The three pots together are one arrow with three numbers, and the round is a machine with the eigenvalues $1.2$, $1$ and $0.8$. A part with an eigenvalue above $1$ grows, with $1$ it stays as it is, and with a positive number below $1$ it dies out. (Real beans are rounded, so a very small heap stops getting smaller: two beans have no fifth to give away.) At the start the first pot had 33 % of all beans, and after six rounds it has 70 %. If you had the patience and enough beans, its share would come as near to 100 % as you like, although nobody ever took a bean from the second pot. This is the power method, made of beans.

Now begin once more with the first pot empty. One bean for every five of nothing is nothing, and the first pot stays empty for ever. This time the second pot wins, with the eigenvalue $1$. A part that is missing at the start never comes in.

## Puzzles

The first five are short. For 6, 7 and 8 have tales 8.4, 8.6 and 8.7 at hand, and for 10 tale 8.8.

1. A machine makes the east number three times as large, and it multiplies the north number by $-2$. Which of the arrows $(1,0)$, $(0,1)$ and $(1,1)$ are eigenvectors, and what are their eigenvalues?
2. A machine has the rows $(4,1)$ and $(2,3)$. Test the arrows $(1,1)$, $(1,0)$ and $(1,-2)$.
3. On the plate of a machine with two rows you can still read the trace $7$ and the determinant $10$. Find the eigenvalues.
4. A machine has the rows $(5,1)$ and $(0,5)$. How many independent eigenvectors has it? Can it be diagonalized?
5. A machine with two rows has the eigenvalue $4$ twice, and it can be diagonalized. Which machine is it?
6. Take the machine of puzzle 2 and put $(2,-1)$ through it three times. Split the arrow into eigenvectors first, so that you need no matrix at all.
7. A machine has the rows $(1,-1)$ and $(1,1)$. By how much does it stretch, and by which angle does it turn? What has become of $(1,0)$ after eight passes?
8. A list begins with $1,3$, and each next number is three times the last one minus twice the one before. Find a formula.
9. When a certain machine is used twice, the result is the same as if it had been used once. Which eigenvalues can it have?
10. A locked machine has the eigenvalues $2$ and $-3$. Which one does the power method find, and what does the arrow do on the way? How do you find the other one without opening the machine?

::: {.answers}
**Answers.** First the three questions of Experiment 1, with all the lines.

- The rubber map keeps two lines, the one at $45^\circ$ with $\lambda=3$ and the one at $-45^\circ$ with $\lambda=1$. "One more pass" takes you to the line at $45^\circ$, unless you start exactly on the other one.
- The sideways push keeps only the east line, with $\lambda=1$.
- The mirror keeps the east line with $\lambda=1$ and the north line with $\lambda=-1$. The arrow that points up comes out backwards, but on its own line, so it counts.
- The crooked press keeps the line at $45^\circ$ with $\lambda=2$ and the north line with $\lambda=1$. These two are not at a right angle.
- The quarter turn keeps none.

And now the puzzles.

1. $(1,0)$ with $3$ and $(0,1)$ with $-2$. The arrow $(1,1)$ goes to $(3,-2)$ and is not one.
2. $(1,1)$ goes to $(5,5)$, so $\lambda=5$. $(1,-2)$ goes to $(2,-4)$, so $\lambda=2$. $(1,0)$ goes to $(4,2)$ and has turned.
3. Two numbers with the sum $7$ and the product $10$ are $5$ and $2$.
4. Only one: $(1,0)$ and its multiples. Two would be needed, so it cannot be diagonalized.
5. It can be diagonalized, so it has two independent eigenvectors, both with the $4$. Every arrow is a sum of a part along the one and a part along the other, and both parts become four times as large. So every arrow becomes four times as large. The rows are $(4,0)$ and $(0,4)$.
6. $(2,-1)=(1,1)+(1,-2)$. After three passes this is $125\,(1,1)+8\,(1,-2)=(133,109)$.
7. The eigenvalues are $1\pm i$. The machine stretches by $\sqrt2$ and turns by $45^\circ$. Eight times $45^\circ$ is a full turn, and $(\sqrt2)^8=16$, so the arrow is $(16,0)$.
8. The equation $\lambda^2-3\lambda+2=0$ has the solutions $1$ and $2$. The list is $1,3,7,15,31,\dots$, and $a_k=2^{k+1}-1$ if we begin to count at $k=0$.
9. Take an eigenvector, $A\mathbf v=\lambda\mathbf v$. One pass makes $\lambda\mathbf v$ of it and two passes make $\lambda^2\mathbf v$. Both are to be the same and $\mathbf v$ is not the zero vector, so $\lambda^2=\lambda$. Only $0$ and $1$ do that. The shadow at noon has both.
10. It finds $-3$, because $3$ is greater than $2$ and the sign does not count. The arrow turns to face the other way in each pass, and its line comes to rest. For the other one add twice the arrow that went in to the arrow that came out. This is $A+2I$, with the eigenvalues $4$ and $-1$. Now $4$ wins, and $4-2=2$.
:::

## The notebook of the chapter

![Figure 3. How the eight tales hang together. In the middle stands the question that decides between three of them.](figs/03-en.svg)

| Tale | Question | Answer |
|---|---|---|
| 8.1 Eigenvector and eigenvalue | Does any arrow keep its line? | $A\mathbf v=\lambda\mathbf v$ with $\mathbf v\ne\mathbf 0$ |
| 8.2 Characteristic polynomial | How do you find the numbers? | Solve $\det(\lambda I-A)=0$ |
| 8.3 Eigenspace | How many arrows belong to one number? | All solutions of $(A-\lambda I)\mathbf v=\mathbf 0$, a line or more |
| 8.4 Diagonalization | What does the machine do along its eigenvectors? | One multiplication for each of them, $A=PDP^{-1}$ |
| 8.5 Multiplicities | When is there no such form? | When a number has fewer independent eigenvectors than its multiplicity |
| 8.6 Complex eigenvalues | What if everything turns? | $a\pm bi$ gives a stretch $r$ and an angle $\theta$ |
| 8.7 Recurrences | What will be in month 100? | Powers of the eigenvalues, mixed as the start demands |
| 8.8 Power method | What if the matrix is unknown or very large? | Put the result in again until the line comes to rest |

::: {.verse}
**What Was in the Drawer**

| I went to the drawer for a spoon and some string
|     And came on an arrow instead.
| I pulled at a stocking. Most arrows would swing,
|     But two of them went straight ahead.
|
| Each of those two has a number to wear.
|     Subtract it: the square will go flat.
| Two lines of that kind, and you're rid of all care:
|     You multiply twice, and that's that.
|
| If there is but one, then a $k$ joins the crew.
|     If none, it is $i$ at the wheel.
| The soup has gone cold while I looked these things through,
|     And still there's no spoon for my meal.
:::

## The next door

When the last bean was counted it was evening, and Oliver and Alice climbed the clock tower. From the top you can see three squares with a lamp in each. Every hour, when the clock strikes, half of the people in each square stay where they are, and the other half walk on to the next square. Nobody comes and nobody leaves.

![Figure 4. The three squares, and where 800 people are if all of them start in the first one.](figs/04-en.svg)

Oliver wanted to follow one man with a suitcase, and lost him at once. Alice did not look at single people. She counted how many stood in each square, wrote the three numbers into one arrow, and saw that the clock did the same thing to it each hour. It was a machine again, with halves in it. And she already knew an arrow that this machine would leave alone: a third of the people in every square.

Will the crowd come to rest there, even if it starts at one lamp? What happens in a city where the same machine runs every hour?
