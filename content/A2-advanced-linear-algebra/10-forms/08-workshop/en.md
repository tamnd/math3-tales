---
title: The Practice Floor
form: 2
quote: "I was invited as an example of a saddle. Nobody mentioned the tea."
by: "A crisp"
---

The floor layer had gone home and left the light on. On the workbench lay her practice floor, a sheet of squared paper, a pencil, a tube of crisps and a plate of cold tea. Beside them was a note: "All of this may be used. Do not drink the tea."

## The laboratory

### 1. Two pluses, please

Oliver wants two rods that are orthogonal for the floor and that both read plus. Here are three floors, and for each of them you can choose a first rod. The second rod then has no choice left, with one exception that you will meet. It lies in the one direction that reads $0$ with the first, and we take the shortest arrow with whole numbers in it. So the whole hunt consists of finding a good first rod.

On the web page there is a button for each floor and for each first rod, and the second rod is laid down for you. In the book you do the same on paper.

::: {.play #two-pluses}
![Figure 1. The eight first rods, and the formulas of the three floors.](figs/01-en.svg)

**On which of the three floors can you find two pluses?** Say your guess for each floor aloud before you try the first rod.

On paper it goes like this. Choose a floor $ax^2+bxy+cy^2$ and a first rod $(p,q)$ from the picture. A second rod $(s,t)$ must read $0$ with the first. Two times this reading is $2aps+b(pt+qs)+2cqt$, or sorted, $(2ap+bq)\,s+(bp+2cq)\,t$. It is $0$ for $(s,t)=(-bp-2cq,\ 2ap+bq)$. Divide these two numbers by what they have in common. The rod may also point the other way. If both numbers are $0$, then every arrow reads $0$ with the first rod, and you may take any second one that has another direction. Put both rods into the formula of the floor and write down the two signs. Then take the next first rod.
:::

All cases stand in a table at the end of the laboratory, before the puzzles. Look there after your guess.

### 2. A crisp in the tea

You need a crisp of the kind that comes in a tube and is bent like a saddle, a small bowl and a plate of cold tea. Lay the crisp on your palm. From the middle the ground rises in one direction and falls in the other, so there is one plus and one minus. The bowl stands for two pluses.

Now guess twice. What is the shape of the wet place if you hold the crisp level and lower it slowly into the tea? And which of the two things is still of the same kind if you turn it over?

Write down both guesses, and a third one for a sheet of paper that is bent like a gutter. Then lower the crisp, and do it quickly, for it soon becomes soft. What comes out stands at the end of the laboratory too.

### 3. Zeros on squared paper

Draw a square of $11$ by $11$ boxes, and number the columns and the rows from $0$ to $10$. In the box of column $x$ and row $y$ belongs the remainder of $x^2+y^2$ when it is divided by $11$. You need not write them all. Colour only the boxes with the remainder $0$. One of them is certain, the box $(0,0)$. Do the same with $13$ by $13$ boxes and the remainders by $13$.

Guess first: how many boxes do you colour on each sheet? It saves work to write down the remainders of the squares before you begin. By $11$ they are only $0,1,3,4,5,9$, and by $13$ only $0,1,3,4,9,10,12$.

The two finished sheets come next, below the results of the first two experiments. If you still have paper, try $3$, $5$, $7$ and $17$. Which of them have only the corner box?

### What the laboratory shows

**1. Two pluses, please.** Here are all the cases. Each box shows the second rod and then the two readings, first rod first.

| First rod | $x^2+4xy+y^2$ | $x^2+xy+y^2$ | $x^2+2xy+y^2$ |
|---|---|---|---|
| (1, 0) | (-2, 1): 1, -3 | (-1, 2): 1, 3 | (-1, 1): 1, 0 |
| (2, 1) | (-5, 4): 13, -39 | (-4, 5): 7, 21 | (-1, 1): 9, 0 |
| (1, 1) | (-1, 1): 6, -2 | (-1, 1): 3, 1 | (-1, 1): 4, 0 |
| (1, 2) | (-4, 5): 13, -39 | (-5, 4): 7, 21 | (-1, 1): 9, 0 |
| (0, 1) | (-1, 2): 1, -3 | (-2, 1): 1, 3 | (-1, 1): 1, 0 |
| (-1, 2) | (0, 1): -3, 1 | (1, 0): 3, 1 | (-1, 1): 1, 0 |
| (-1, 1) | (1, 1): -2, 6 | (1, 1): 1, 3 | any arrow, such as (1, 0): 0, 1 |
| (-2, 1) | (1, 0): -3, 1 | (0, 1): 3, 1 | (-1, 1): 1, 0 |

On the practice floor each first rod gives one plus and one minus, on the second floor two pluses, and on the third a plus and a zero. Eight rods are no proof. But in the plane there is a short one. In other rods the determinant of the plate is multiplied by $(\det P)^2$, so its sign stays. After clearing, the determinant is the product of the two readings. On the practice floor it was $1\cdot1-2\cdot2=-3$ at the start, so the product of the two readings is negative for each choice of rods. So it is always one plus and one minus, and Oliver may go to supper.

**2. A crisp in the tea.** The wet places look like this.

![Figure 2. The wet places seen from above, calculated for a crisp and for a bowl.](figs/02-en.svg)

| Thing | Signs | The edge of the wet place | Turned over |
|---|---|---|---|
| Crisp | one plus, one minus | Two separate arcs. They meet when the middle touches the tea | Again one plus and one minus |
| Bowl | two pluses | One closed curve, from the first drop on | A hill, two minuses |
| A sheet of paper bent like a gutter | one plus, one zero | Two parallel lines | A roof, one minus and one zero |

Turning over changes all signs. The crisp exchanges its plus for its minus and is a saddle as before. If you lower a level crisp, it gets wet at its two low ends first, and the edges there are the two branches of a hyperbola.

**3. Zeros on squared paper.** These are the two sheets.

![Figure 3. The coloured boxes for 11 and for 13 hours. The columns are x, the rows are y, counted from below. For 13 the two colours show two lines, and the corner box lies on both.](figs/03-en.svg)

With $11$ hours the corner box is alone. For a second one, two remainders of squares other than $0$ would have to add up to $11$, and from $1,3,4,5,9$ no two do. With $13$ hours there are $25$ boxes, and at first sight they look like a garland. But go from the corner one box to the right and five up, again and again, and when you leave the sheet at the top, come in again from below. You step on thirteen coloured boxes, and that is one straight line on this clock, the orange one. The blue boxes lie on the line with eight up. The reason is that $5^2=25$ leaves $12$, which is $-1$ on this clock. So $1^2+5^2=0$, and all multiples of $(1,5)$ and of $(1,8)$ give $0$ too.

Of the numbers $3$, $5$, $7$ and $17$, the first and the third have only the corner box. A prime number of hours that leaves the remainder $3$ when it is divided by $4$ has the corner only, and one that leaves $1$ has two lines. You can check it with the sheets that you have drawn. That it holds for all such primes is proved in number theory, and here we take it on trust.

## Puzzles

The first ones are easy. The last three want a pencil and a quiet table.

1. A meter reads $x_1y_1+3x_1y_2+x_2y_1+2x_2y_2$. What is its plate? What is the plate for the rods $(1,1)$ and $(1,-1)$? Compare the two determinants.
2. Clear the floor $xy+yz+zx$ in space. There is no square to begin with. How many pluses and minuses are there?
3. Which whole numbers can be written as $x^2-y^2$ with whole numbers $x$ and $y$? Look at the remainders by $4$. And which ones with fractions?
4. Find the signature of the plate $\begin{pmatrix}2&1&0\\1&-1&1\\0&1&3\end{pmatrix}$. The three corner determinants are enough.
5. Which curve is $x^2-4xy+4y^2=1$? Which surface is $xy+yz+zx=1$?
6. Find the places of rest of $f(x,y)=x^3+y^3-3xy$. Is there a bowl among them, or a saddle?
7. An alternating meter has the plate $\begin{pmatrix}0&1&0&1\\-1&0&1&0\\0&-1&0&1\\-1&0&-1&0\end{pmatrix}$. Sort the four rods into pairs. What is the rank? And what is it on the clock with two hours?
8. Take the Hermitian plate $\begin{pmatrix}t+x&y-iz\\y+iz&t-x\end{pmatrix}$ with four real numbers $t,x,y,z$. Calculate its determinant. It is a quadratic form in these four numbers. Which signature does it have?

::: {.answers}
**Answers.**

1. The plate is $\begin{pmatrix}1&3\\1&2\end{pmatrix}$. With the new rods it is $\begin{pmatrix}7&-3\\1&-1\end{pmatrix}$. The determinants are $-1$ and $-4$. The matrix $P$ has the determinant $-2$, and $(-2)^2\cdot(-1)=-4$.
2. Begin with the sum of two rods. The rods $(1,1,0)$, $(-1,1,0)$ and $(-1,-1,1)$ read $1$, $-1$ and $-1$ with themselves and $0$ with each other. So there are one plus and two minuses: $\frac14(x+y+2z)^2-\frac14(x-y)^2-z^2$.
3. A square leaves $0$ or $1$ when it is divided by $4$, so a difference of two squares leaves $0$, $1$ or $3$. The numbers $2,6,10,\dots$ never come. All others do: $2k-1=k^2-(k-1)^2$ and $4k=(k+1)^2-(k-1)^2$. With fractions each number $c$ comes. Take $x+y=c$ and $x-y=1$. For $c=2$ this is $\frac94-\frac14$.
4. The corner determinants are $2$, $-3$ and $-11$. In $1,2,-3,-11$ the sign changes once, and no corner is $0$. So there is one minus, and the signature is $(2,1,0)$.
5. The left side is $(x-2y)^2$, and so the curve is two parallel lines, $x-2y=1$ and $x-2y=-1$. The surface has one plus and two minuses at the height $1$. With all signs changed, it has two pluses and one minus at the height $-1$: a hyperboloid of two sheets.
6. The slopes are $3x^2-3y$ and $3y^2-3x$. Both are $0$ only at $(0,0)$ and at $(1,1)$. Near $(0,0)$ the form is $-3xy$, a saddle. Near $(1,1)$ it is $3h^2-3hk+3k^2$, where $h$ and $k$ are the steps along $x$ and $y$. Its plate $\begin{pmatrix}3&-\frac32\\-\frac32&3\end{pmatrix}$ has the corner determinants $3$ and $\frac{27}4$, so it is a bowl.
7. The first two rods read $1$ and are a pair. The third one becomes $(1,0,1,0)$ and the fourth one $(0,-1,0,1)$. These two read $2$ with each other, so they are a pair after one of them is halved, and the rank is $4$. On the clock with two hours $2=0$. There the last two rods are left without a partner, and the rank is $2$.
8. $(t+x)(t-x)-(y-iz)(y+iz)=t^2-x^2-y^2-z^2$, with the signature $(1,3,0)$. Physicists use this form to measure in space and time together.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| What changes with the rods? | $P^{-1}AP$ for a mover, $P^{\mathsf T}AP$ for a meter, $P^*AP$ for a Hermitian one | Equal plates in one basis need not be equal in the next |
| Can one remove the cross terms? | Yes, with rods that are orthogonal for the form | The form must be symmetric, and $1+1$ must not be $0$ |
| Which values does the form take? | That depends on the numbers one may use | Many trials without success prove nothing, unless you have tried all cases, as on a clock |
| What do two ways of clearing share? | The numbers of plus, minus and zero | The sizes are free, and this law needs real readings |
| What is a place of rest? | Plus and minus decide between bowl, hill and saddle | If there is a zero and the other signs are all alike, the form does not decide |
| And if each arrow reads $0$ with itself? | The rods form pairs, and the rank is even | There are no signs to count |
| And over the complex numbers? | Conjugate the left arrow, then count as before | With the old rule a turn can make each plus into a minus |

::: {.verse}
**The Floor Layer's Farewell**

| Take longer rods, the numbers grow,
| Take other rods, and off they go.
| But count how many pluses came:
| For every hand it is the same.
|
| Two pluses hold a marble tight,
| One minus lets it out of sight.
| And should the numbers start to spin,
| Put one foot's mirror image in.
:::

## The next door

On the last page of her book the floor layer had left some room. Alice used it to compare. She took two arrows, $\mathbf u=(1,2)$ and $\mathbf v=(3,4)$, and tried three rules on them that take two arrows and give one number. The dot product is $3+8=11$. The signed area is $4-6=-2$. The first meter of the chapter, with the plate $\begin{pmatrix}2&1\\1&2\end{pmatrix}$, shows $2\cdot3+4+6+2\cdot8=32$.

The results differ, but again and again the same four numbers turned up: $1\cdot3=3$, $1\cdot4=4$, $2\cdot3=6$ and $2\cdot4=8$, each number of the left arrow times each number of the right one. A bilinear form takes these products, multiplies them by the numbers of its plate and adds.

![Figure 4. Four products on one table, and three rules that take from it what they need.](figs/04-en.svg)

Then one could lay out the four products once, and the rules could stand in a queue. So far all of them wanted one number. Others take two arrows and want an arrow back, or a whole plate. A form takes two arrows and gives one number. Can one table serve every rule that takes two arrows and is linear in each of them?
