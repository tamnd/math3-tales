---
title: Two Bowls and a Button
form: 2
quote: "The bowls are equal now. Press again if you like. It makes no difference, and I am hungry."
by: "The stoker"
---

The stoker had put the beans for his soup on the table of the drawing office, just for a moment. When he came back from the coal, they were a machine.

On this page you do by yourself what the chapter did. First two machines of beans, for the kitchen. Then come five machines, and you silence each of them with as few factors as possible. The last is Number Eight itself. You need two bowls, some beans and a pencil. The second and the third experiment also run on a screen.

## The laboratory

### First experiment: the recipe of two bowls

The push is two numbers, the beans in the left bowl and in the right one. Take 10 and 4. One beat: pour all beans together and share them equally.

| Beats | Left | Right |
| --- | --- | --- |
| 0 | 10 | 4 |
| 1 | 7 | 7 |
| 2 | 7 | 7 |

The second beat changes nothing any more, and it is so with each start. So two beats are the same as one, and the recipe is $x^2-x=x\,(x-1)$. By 5.5 the push has two shares, $(10,4)=(7,7)+(3,-3)$. The first stays, the second is gone after one beat. (You can't put $-3$ beans into a bowl, but you can write it in a table.)

![Figure 1. One beat of the first machine. Pour together, then share equally.](figs/01-en.svg)

Now a gentler machine. Put 32 beans on the left and none on the right. One beat: take a quarter of the beans out of each bowl, both at the same time, and put each quarter into the other bowl. Before you begin, guess. After how many beats are the bowls equal? Then do three beats, and compare with the table.

| Beats | Left | Right | Difference |
| --- | --- | --- | --- |
| 0 | 32 | 0 | 32 |
| 1 | 24 | 8 | 16 |
| 2 | 20 | 12 | 8 |
| 3 | 18 | 14 | 4 |

For the next beat you need a knife, because 18 has no whole quarter. It is better to look for the recipe now, and to do it as if you did not know what goes on in the bowls. Two dials mean degree 2 at most, so look for $x^2+bx+c$. The readings after two beats, one beat and no beat must cancel, in the left bowl and in the right one:

$$20+24\,b+32\,c=0\qquad 12+8\,b+0\cdot c=0$$

The second equation gives $b$, and then the first gives $c$. Test your recipe with the beats 1, 2 and 3. Then cut it into two factors. They tell you if the bowls will ever be equal.

![Figure 2. The beans in the two bowls of the second machine. The dashed line is at 16.](figs/02-en.svg)

### Second experiment: as few factors as possible

Each of these five machines has three dials. You may feed it the factors $x-1$, $x-2$ and $x-3$, each as often as you like.

| Machine | Row 1 | Row 2 | Row 3 |
| --- | --- | --- | --- |
| 1 | $1,0,1$ | $0,1,0$ | $0,0,2$ |
| 2 | $1,1,0$ | $0,1,0$ | $0,0,2$ |
| 3 | $1,1,1$ | $0,1,0$ | $0,0,1$ |
| 4 | $1,1,0$ | $0,2,1$ | $0,0,3$ |
| 5 | $2,1,0$ | $1,2,0$ | $0,0,3$ |

*How many factors does each machine need until the hummer is silent, and which? Guess first, and write your five guesses down.*

::: {.play #fewest-factors}
![Figure 3. Machine 2 has been given x − 1 and x − 2. One place still hums.](figs/03-en.svg)

On paper: subtract the number $c$ from each place of the main diagonal, and you have the plate of $x-c$. Multiply two such plates. If a place is not 0, multiply by a third one. For machine 2 the plates of $x-1$ and $x-2$ give a product with a single $-1$, at the top in the middle. So these two are not enough.
:::

If a machine is silent after three factors, take one of them away and try again. You are looking for the shortest way.

### Third experiment: a push that comes back

Nobody may open Number Eight, but the draughtswoman has found out from outside what one beat does to the eight dials. It is the rule from 5.5. If the dials show $d_1$ to $d_8$, they show this after one beat:

| Dial | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| shows | $d_2$ | $d_3$ | $0$ | $0$ | $-d_6$ | $d_5$ | $-d_8$ | $d_7-d_8$ |

*Find a push that is back for the first time after 3 beats, one that is back after 4, and one that is back after 12. Is there also one for 6 beats? Guess first.*

::: {.play #number-eight}
![Figure 4. Number Eight before the first beat, with 1 on dials 3, 5 and 7.](figs/04-en.svg)

On paper: write the eight numbers in a row, and the next row below it by the table. The push $0,0,1,0,1,0,1,0$ gives $0,1,0,0,0,1,0,1$ and then $1,0,0,0,-1,0,-1,-1$. It is enough to try pushes with 0 and 1.
:::

## Puzzles

1. Find the greatest common divisor of $x^4+x^3+2x^2+x+1$ and $x^3-1$.
2. On the clock with two hours, $x^4+x^2+1$ has no root. Is it irreducible there?
3. The plate $A=\begin{pmatrix}0&1\\-2&3\end{pmatrix}$ has the recipe $x^2-3x+2$. Write $A^{10}$ as a mixture of $A$ and $I$, without ten products. (Write $x^{10}=q\cdot(x^2-3x+2)+ax+b$, and put in the two roots 1 and 2 for $x$.)
4. A machine has the shortest recipe $(x-1)(x+1)(x-2)$. The stoker looks only at each second beat, so for him one beat is $T^2$. What is the shortest recipe of $T^2$?
5. Two machines stand side by side in one box and do not touch each other. The first has the shortest recipe $x^2-1$, the second $x^2-3x+2$. What is the shortest recipe of the box?
6. Cut $\begin{pmatrix}5&4\\-1&1\end{pmatrix}$ into $S$ and $N$, and find its third power.
7. Oliver says three things. (a) Two machines with three dials and the same shortest recipe have rooms of the same sizes. (b) If a machine is silenced by a recipe whose constant term is not 0, it has an inverse. (c) The sum of two diagonalizable plates is diagonalizable. Which of them are true?

::: {.answers}
**Answers.** 1. $x^2+x+1$. The first is $(x+1)(x^3-1)+2\,(x^2+x+1)$, so the remainder is $2\,(x^2+x+1)$. A greatest common divisor is written with the leading coefficient 1, so divide by 2. And $x^3-1=(x-1)(x^2+x+1)$, with no remainder. 2. No. It is $(x^2+x+1)^2=x^4+2x^3+3x^2+2x+1$, because 2 is 0 there, and 3 is 1. That there is no root settles the question only up to degree 3. 3. At the roots the product with $q$ is 0. So $ax+b$ must be 1 at $x=1$, and 1024 at $x=2$. So $a=1023$, $b=-1022$ and $A^{10}=1023A-1022I$. 4. $(x-1)(x-4)$. There are three rooms, and in them $T$ multiplies by 1, by $-1$ and by 2. So $T^2$ multiplies by 1, by 1 and by 4. The first two rooms have become one. 5. The least common multiple of $(x-1)(x+1)$ and $(x-1)(x-2)$, which is $(x-1)(x+1)(x-2)$. 6. Its characteristic polynomial is $x^2-6x+9=(x-3)^2$. So $S=3I$ and $N=\begin{pmatrix}2&4\\-1&-2\end{pmatrix}$ with $N^2=0$. The third power is $27I+27N=\begin{pmatrix}81&108\\-27&-27\end{pmatrix}$. 7. (a) is false: the plates with 2, 2, 3 and with 2, 3, 3 on the diagonal both have $(x-2)(x-3)$. (b) is true: bring the constant term to the other side and divide, as in 5.4. (c) is false: $\begin{pmatrix}1&1\\0&2\end{pmatrix}+\begin{pmatrix}1&0\\0&0\end{pmatrix}=\begin{pmatrix}2&1\\0&2\end{pmatrix}$.

*The two bowls.* $b=-\tfrac32$ and $c=\tfrac12$, so the recipe is $x^2-\tfrac32x+\tfrac12=(x-1)(x-\tfrac12)$. The start is $(16,16)+(16,-16)$. The first share stays, the second becomes half as large in each beat and never 0. So the bowls are never quite equal.

*The five machines.* Machine 1: $x-1$, $x-2$. Machine 2: $x-1$ twice, $x-2$. Machine 3: $x-1$ twice. Machine 4: all three. Machine 5: $x-1$, $x-3$. The machines 1, 4 and 5 are diagonalizable.

*Number Eight.* For 3 beats a push on dials 7 and 8 only, for 4 beats one on dials 5 and 6 only, for 12 beats one on both pairs. For 6 beats there is none. After six beats dials 5 and 6 show the other sign, so they must be 0. But then the push is back after 3 beats already. And a push with a number on dials 1 to 4 never comes back.
:::

## The notebook of the chapter

The stoker got his beans back, all but one, and Euclid looked out of the window. Alice wrote the chapter on one page.

| Tale | The question | What one does | Take care |
| --- | --- | --- | --- |
| 5.1 | How does one cut a recipe? | Divide, take the greatest common divisor | Coefficients count, not values |
| 5.2 | How does a machine go into a recipe? | $x^k$ is $k$ beats, $c$ is $cI$ | Two factors that are not 0 can give 0 |
| 5.3 | What is the shortest way to silence? | For each push of a basis the first sum that is 0, then the least common multiple | The diagonal does not decide |
| 5.4 | How long can it be? | $\det(xI-A)$, degree $n$ at most | First the determinant, then the plate |
| 5.5 | Where are the rooms? | One for each power of an irreducible factor | The power is not the width |
| 5.6 | Does the machine only multiply? | Look for different factors $x-c$ | Name the field |
| 5.7 | And if it is not? | $S$ multiplies, $N$ dies | The recipe must split, and $SN=NS$ |

::: {.verse}
**From Outside**

| Press, and write the numbers down,
| Press again, and write once more.
| When a sum of them is nought,
| You need not open any door.
|
| Cut the recipe in parts,
| Parts that do not share a thing.
| Every part will show a room
| Where you push and hear it ring.
:::

![Figure 5. The chapter on one page. Begin with one push on each dial, for these pushes are a basis.](figs/05-en.svg)

## The next door

In the evening the draughtswoman hung the three curtains in front of Number Eight. Two of the rooms she could have drawn with closed eyes: in one of them a push goes round in four beats, in the other in three.

Before the widest curtain she stopped, with one pencil in her hand and one behind her ear. There the recipe says only $x\cdot x\cdot x$. She put a push on dial 3 and listened. One beat, two beats, three beats, then silence. She put a push on dial 4, and it was gone after the first.

![Figure 6. What one hears behind the first curtain. A push on dial 3 lasts longer than one on dial 4.](figs/06-en.svg)

"It is the same factor each time," said Alice, "and it is the same room." One factor of the recipe stands there three times. What stands in its room, and why does it take three beats?
