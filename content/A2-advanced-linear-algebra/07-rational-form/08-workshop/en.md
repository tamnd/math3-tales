---
title: Open Day in the Pattern Store
form: 2
quote: "I only wanted to see how it works. Now it doesn't."
by: "A young visitor, holding a screw"
---

Once a year the pattern maker lets visitors into her store without a slip. She puts the lamp on her hat, hides the big shears on top of a cupboard and stands next to the drawers. On the bench are a machine with three dials, a muffin tin with dried peas, and a slate. Everything may be touched. Only Oliver has been asked not to sit on anything.

## The laboratory

### 1. One knock for three dials

On the bench lie two plates that differ in a single number. We know the **room** of a knock from 7.2: all that one can mix from the knock and its beats. If the room has as many dimensions as there are dials, the knock has woken the whole machine.

$$\begin{pmatrix}2&1&0\\0&2&0\\0&0&3\end{pmatrix}\qquad\begin{pmatrix}2&1&0\\0&2&0\\0&0&2\end{pmatrix}$$

::: {.play #one-knock}
![](figs/01-en.svg)

**Which knock wakes all three dials?** Choose a plate, set each dial to 0 or 1, and guess how many dimensions the room has. Only then do the beats appear.

On paper it goes like this. Write the knock as a column, and let the machine work twice. Three columns stand side by side. If all of them are multiples of one, the room has one dimension. If they lie in one plane, it has two. If their determinant is not $0$, it has three. There are seven knocks with $0$ and $1$ for each plate, so two people can share the work.
:::

All fourteen cases are printed at the end of this page, and so are the results of the other two experiments. From 7.2 we know that $(0,1,1)$ wakes the first machine. Is there another knock that does, and is a push on one dial enough? Then look for one that wakes the second machine, and do not give up too early.

### 2. Peas in a muffin tin

You need a muffin tin with $3$ rows of $4$ cups and a handful of dried peas. Twelve cups drawn on paper will do as well. Put a pea into the cup at the top left. From then on go one cup down and one to the right each time, and put in a pea. Whoever walks over the edge comes in again on the opposite side, so after the lowest row comes the top one. Stop when you get to a cup that already has one.

How many cups will have a pea? Guess first. After that, cover one row with a tea towel, so that $2$ rows of $4$ cups are left, and do it again. What is your guess this time?

![Figure 1. The first steps of the walk in both tins. After that it is your turn.](figs/02-en.svg)

### 3. The messed up table

A game for two. One player writes a tidy table of two rows on a slate, for example with $2$ and $6$ on the diagonal. Then, without being watched, the player makes a mess of it with allowed moves: add a multiple of a row to another row, or the same with columns. After three or four moves the other player gets the slate and has to name the two numbers from the start. One can tidy it again with such moves, but that takes a while. There is a quicker way, and it does not need a single move. Which two numbers would you calculate from the mess?

![Figure 2. A tidy table, and what three moves make of it.](figs/03-en.svg)

## Puzzles

The first ones are easy. Number 8 is a proof and much harder than the others, and number 9 needs some patience.

1. Which slip of the form $a+bx$ makes $(-4,9)$ out of $(1,0)$ on the quarter turn? Find a second slip that delivers the same.
2. Write the companion matrix of $(x-1)^3$. Knock on dial 1 and check with three beats that the recipe is on the plate.
3. Three dials stand in a ring, and at each beat each one hands its number to the next. Can one knock wake this machine? Is there a knock that is not $\mathbf 0$ and does not get beyond one dimension?
4. Which of these four plates belong in one drawer?

   $$\begin{pmatrix}1&1\\0&1\end{pmatrix}\quad\begin{pmatrix}1&0\\0&1\end{pmatrix}\quad\begin{pmatrix}2&1\\-1&0\end{pmatrix}\quad\begin{pmatrix}0&-1\\1&2\end{pmatrix}$$

5. A label says $x+1,\ (x+1)(x-2),\ (x+1)(x-2)^2$. How many dials does the machine have? What are its minimal and its characteristic polynomial? How many knocks does it need, and what pieces do the shears make of it?
6. Tidy the table with the rows $x,\ x^2$ and $x^3,\ x^5$ by two moves.
7. How many different machines with four dials have the characteristic polynomial $(x^2+1)^2$, with real numbers? And how many have $x^2(x-1)^2$?
8. A machine $A$ is woken by one knock $v$. A second machine $S$ does not mind the order: first $S$ and then a beat of $A$ is the same as first the beat and then $S$. Show that $S$ is a recipe in $A$, a mixture of standing still and of beats. Hint: $v$ reaches every arrow, so it also reaches $Sv$.
9. In a very small home there are only the numbers $0$ and $1$, and $1+1=0$. The pattern maker wants one drawer for each machine with three dials. How many drawers does she need? Count labels, not plates.

::: {.answers}
**Answers.**

1. One beat makes $(0,1)$ out of $(1,0)$. So the slip is $-4+9x$. Because $x^2+1$ gives $\mathbf 0$, one may add it, and $x^2+9x-3$ delivers the same.
2. $(x-1)^3=x^3-3x^2+3x-1$. The last column is $1,-3,3$, and the ones stand below the diagonal. After the knock the dials show $(1,0,0)$, $(0,1,0)$, $(0,0,1)$, and then $(1,-3,3)$. That is once the knock, minus three times the first beat, plus three times the second.
3. Yes, a knock on dial 1 goes to dial 2 and dial 3 and so reaches everything. After three beats it is back, and the label is $x^3-1$. The knock $(1,1,1)$ does not change at all and stays on its line.
4. The first, the third and the fourth. All four have the characteristic polynomial $(x-1)^2$. The second leaves everything in its place, so its label is $x-1,\ x-1$. The others do not do that, so their shortest recipe is $(x-1)^2$, and that is the whole label.
5. The degrees are $1+2+3=6$, so six dials. The minimal polynomial is the last entry, $(x+1)(x-2)^2$. The characteristic polynomial is the product, $(x+1)^3(x-2)^3$. It needs three knocks, one for each entry. The pieces are $x+1$ three times, $x-2$ and $(x-2)^2$.
6. Subtract $x^2$ times row 1 from row 2, which leaves $0$ and $x^5-x^4$ there. Then subtract $x$ times column 1 from column 2. On the diagonal are $x$ and $x^5-x^4$, and $x$ divides the second one. The product $x^6-x^5$ is the determinant from the start.
7. Two and four. For $x^2+1$ the exponent $2$ can be one piece or two, so the labels are $(x^2+1)^2$ and $x^2+1,\ x^2+1$. In the second case this choice is there for $x$ and for $x-1$, independently, and $2\cdot2=4$.
8. Since $v$ wakes $A$, every arrow is a recipe $q$ applied to $v$. So $Sv$ is one too, say $p$ applied to $v$. Now take any arrow, $q$ applied to $v$. Since $S$ does not mind the order, $S$ makes of it $q$ applied to $Sv$, which is $q$ and $p$ applied to $v$. The order of two recipes does not matter, so this is $p$ applied to the arrow. Therefore $S$ does to each arrow what $p$ does.
9. Fourteen. One entry of degree $3$ has three free coefficients, which makes $2\cdot2\cdot2=8$ labels. With two entries the first is $x$ or $x+1$, and the second is the first times $x$ or $x+1$, which makes $4$. With three entries all are equal, $x$ or $x+1$, which makes $2$. There are $512$ plates, and $8+4+2=14$ drawers.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| What is $x$ times an arrow? | One beat of the machine | A product can be $\mathbf 0$ without a factor $0$ |
| How far does one knock reach? | Until a beat is a mixture of the earlier ones | At most as many dimensions as $m$ has degree |
| How does one tidy a table? | With moves that can be taken back, until each entry divides the next | Only with exact numbers |
| When are two plates one machine? | When their labels are equal | Equal $m$ and $\chi$ are enough only up to three dials |
| What is on the tidy plate? | One block for each entry of the label | The entries must divide each other |
| How does one hear what the machine does? | Cut the blocks into pieces | The pieces depend on the field |
| Must one look for a key abroad? | No, the label is the same at home | Home must be a field |

![Figure 3. What one reads from a label.](figs/04-en.svg)

::: {.verse}
**One Drawer Each**

| A slip can order more than ten,
| It counts in beats as well.
| One knock runs on and on, and then
| It has no more to tell.
|
| Now tidy till each recipe
| Divides the next one there.
| The list is written down, and we
| Need only to compare.
|
| Two plates that carry equal lists
| Are one machine, no more.
| With different ones no key exists
| To open up the door.
:::

## The next door

At six the last visitors had gone. Alice picked up peas. Under the bench, next to Oliver's empty suitcase, she found an arrow that he had brought after all, without ever having been on the train. It belongs to the quarter turn $A$ of the iron door, and its entries are $1$ and $-i$. One beat multiplies the whole arrow by $i$.

An arrow that is to be sent back needs a parcel, and a parcel needs a length. Alice knew how one gets that from the entries. One squares each of them, adds, and takes the root. She wrote down the first square, and then the second. Then she looked at the arrow, and at the slate, and at the arrow again.

To multiply by $i$ is to turn the plane of the complex numbers by a quarter. How long is an arrow if its entries are numbers that turn?

## What comes out of the experiments

Read this after your guesses.

### The fourteen knocks

The table gives the dimensions of the room.

| Knock | Plate with $2,2,3$ | Plate with $2,2,2$ |
|---|---:|---:|
| $(1,0,0)$ | 1 | 1 |
| $(0,1,0)$ | 2 | 2 |
| $(0,0,1)$ | 1 | 1 |
| $(1,1,0)$ | 2 | 2 |
| $(1,0,1)$ | 2 | 1 |
| $(0,1,1)$ | **3** | 2 |
| $(1,1,1)$ | **3** | 2 |

On the first plate one may leave out dial 1, because dial 2 passes something on to it at each beat. Dials 2 and 3 get nothing from others, so they must be pushed. On the second plate no knock reaches three dimensions, whatever numbers one takes, and not only with $0$ and $1$. The recipe $(x-2)^2$ makes $\mathbf 0$ of each arrow there, and it has degree $2$. The labels say the same: $(x-2)^2(x-3)$ has one entry, and $x-2,\ (x-2)^2$ has two.

### The peas

In the large tin the walk fills all $12$ cups. In the small one it is back at the start after $4$ peas, and half of the cups stay empty. You may also choose other steps, for example always one to the right only. In the small tin no step that stays the same reaches more than $4$ cups. For after four steps one has gone four times down, which changes nothing with $2$ rows, and four times to the right, which changes nothing with $4$ columns.

This is the tidying of 7.3, with peas. The table with $3$ and $4$ on the diagonal becomes $1$ and $12$: one walk is enough, and it has $12$ steps. The table with $2$ and $4$ is already tidy, because $2$ divides $4$. Two numbers that are not $1$ are left, so one needs two kinds of steps, and the longest walk has $4$.

Most tins lie in between. A tin with $4$ rows of $6$ cups has the table with $4$ and $6$, and tidied it is $2$ and $12$. The longest walk there has $12$ steps and fills half of the $24$ cups. So $a$ and $b$ become their greatest common divisor and their least common multiple. With recipes in place of numbers it is the same.

### The two numbers under the mess

The greatest common divisor of the four numbers is the first number, and the determinant without its sign, divided by it, is the second. In the picture $2$ divides all of $8,6,22,18$, and no larger number does. The determinant is $8\cdot18-6\cdot22=12$, and $12:2=6$. The determinant alone would not be enough, for $1$ and $12$ give the same. And nobody can hide the common divisor, because no allowed move changes it.
