---
title: Shut the Door Quietly
form: 2
quote: "Experiments are welcome. Explosions are asked to knock first."
by: "card on the laboratory door"
---

Nobody could say any more how the two slices had lain, because Oliver had eaten them. A detective who eats the evidence must begin again with fresh toast. Dunmirra gave him a whole loaf, a pound of butter and the key to the laboratory, and asked him to shut the door quietly.

The laboratory of the Dark Works is a long table with one lamp over it. Along the wall hang plates that have lost their machines. Machines that have lost their plates are said to stand farther back, where the light does not reach. Alice cleared one end of the table for the paper, and Oliver the other end for the butter. This page tells you what they tried, so that you can try it too.

## The laboratory

### First experiment: a pencil that turns

You need squared paper, a pencil to write with and a second one to lay down. Draw two axes, with the lamp in the middle at $(0,0)$. Lay the second pencil across the paper so that it runs through the lamp. It is now a line. Turn it slowly about the lamp. After half a turn it has been every line through the lamp.

On the table lie five plates with two rows. The first is the polished plate of "A Corner Full of Zeros". The second got its cupboards in the tale after that. The third is the crate machine of "Chalk on the Floor", but only what it does on the floor. The machines of the two others are lost.

| Plate | First row | Second row | It sends $(2,1)$ to |
|---|---|---|---|
| $A$ | $2\ \ 1$ | $1\ \ 2$ | $(5,4)$ |
| $B$ | $3\ \ 1$ | $-1\ \ 1$ | $(7,-1)$ |
| $C$ | $1\ -1$ | $1\ \ 1$ | $(1,3)$ |
| $D$ | $2\ \ 0$ | $0\ \ 2$ | $(4,2)$ |
| $E$ | $1\ \ 2$ | $1\ \ 0$ | $(4,2)$ |

$D$ and $E$ give the same answer here, and $(4,2)$ lies on the line of $(2,1)$. So both keep this line. It would be rash to think that they are the same machine.

While the pencil turns, it passes over the lines that a plate keeps. *How many such lines does each plate have: none, one, two, or all of them?* Write down five guesses before you go on.

For the test you need no ruler. Take a mark $(x,y)$ on the pencil, and let $(p,q)$ be its answer. Calculate $xq-yp$. This is the determinant of the two arrows (A1, Chapter 7), and here we call it the *reading*. If it is 0, the answer lies on the line. If it is positive, the answer lies to the left of the pencil, as you see it when you look from the lamp towards the mark. If it is negative, it lies to the right.

For $A$ and $(2,1)$ the reading is $2\cdot4-1\cdot5=3$, so the answer is on the left. For $(1,2)$, which goes to $(4,5)$, it is $1\cdot5-2\cdot4=-3$, so the answer is on the right. Somewhere between these two lines the answer changes from one side to the other. At that moment it lies on the pencil, and there is a line that $A$ keeps. You know which one.

![Figure 1. The reading of plate A during half a turn of the pencil, each time for the mark at distance 1 from the lamp. For marks farther out it would rise higher and dip lower, but the sign would be the same. Where the curve meets the zero line, A keeps the line.](figs/01-en.svg)

Such a curve can cross the zero line, touch it, stay away from it, or lie on it all the way. All four happen among the five plates. Which plate does which?

::: {.play #turning-line}
![Figure 2. Plate A and the pencil along (2, 1). The blue arrow is the mark, the orange one is its answer. Both are shortened in the same way, so that they fit.](figs/02-en.svg)

On paper: sixteen positions of the pencil are enough to see it. Use the marks $(1,0)$, $(3,1)$, $(2,1)$, $(3,2)$, $(1,1)$, $(2,3)$, $(1,2)$, $(1,3)$, then $(0,1)$, $(-1,3)$, $(-1,2)$, $(-2,3)$, $(-1,1)$, $(-3,2)$, $(-2,1)$, $(-3,1)$. Calculate the reading for each and look for a 0, or for two neighbours with different signs. And one more question, for a long cup of tea: can a plate keep exactly three lines?
:::

### Second experiment: toast

You need two square slices of toast, with butter on the upper side. Lay both before you in the same way, and bite the same corner off both, the one at the upper right. Do not leave out the bite. Two things are now done to each slice. Left and right are always yours, as you sit at the table, and not those of the toast.

- *Turn:* give it a quarter turn to the left.
- *Flip:* turn it over like the page of a book, so that left and right change places.

Turn the first slice, then flip it. Flip the second slice, then turn it. Where are the two bites? Guess before you touch the toast, for afterwards there will be butter on everything.

Both slices lie on their butter. But on the first the bite is at the upper right again, and on the second it is at the lower left. The numbers say the same. The turn sends $(x,y)$ to $(-y,x)$, and the flip sends $(x,y)$ to $(-x,y)$. So on the first slice the corner $(1,1)$ goes to $(-1,1)$ and back to $(1,1)$. On the second it goes to $(-1,1)$ and on to $(-1,-1)$. Turn and flip do not commute.

![Figure 3. Two slices and two orders. The side with the butter is yellow, the other side is brown.](figs/03-en.svg)

Without the bite you would see two square slices, both with the butter down, and swear that the order does not matter. A whole slice is too regular to show the difference.

::: {.verse}
**The Bitten Slice**

| I turned a slice and flipped it then,
|     I flipped and turned another.
| They lay there, butter side to plate,
|     And each was like its brother.
|
| So next I bit a corner off
|     And did it all once more.
| One bite lay close to me this time,
|     The other by the door.
|
| The cook came in and saw the floor.
|     "What is all this?" he said.
| "The order matters, Sir," said I.
|     "You see it from the bread."
:::

Now fill in the rest of this table. *Flip forward* means: over the upper edge, so that the upper and the lower side change places.

| First | Then | At the end the bite is | In the other order it is |
|---|---|---|---|
| quarter turn | flip | upper right | lower left |
| half turn | flip | ? | ? |
| three quarter turns | flip | ? | ? |
| flip | flip forward | ? | ? |

If you have no more bread, the tale of the lever and the crank tells you which rows give the same corner twice. The flip has two eigenspaces. On the upright axis every mark stays, and on the level axis every mark goes to its opposite. A machine that commutes with the flip must keep both axes. And a machine that keeps both has a diagonal plate, as the flip has, so it commutes with the flip. So ask each time only this: does it keep the upright axis and the level one?

### Third experiment: who may sit in front?

You need four strips of paper, one for each of the rods $\mathbf e_1,\mathbf e_2,\mathbf e_3,\mathbf e_4$. Here are two plates with four rows:

$$K=\begin{bmatrix}3&0&4&0\\0&2&7&6\\0&0&1&0\\1&0&0&5\end{bmatrix},\qquad L=\begin{bmatrix}1&3&0&-1\\0&4&1&0\\0&0&6&0\\1&0&0&1\end{bmatrix}$$

A column tells whom its rod needs for its answer. The first column of $K$ has a 3 in the first row and a 1 in the fourth, so $\mathbf e_1$ needs itself and $\mathbf e_4$. Write on each strip whom its rod needs. Then put the strips in a row from left to right. The left end is the front. No rod may need one that sits behind it, farther to the right. With such an order the plate is upper triangular, and the cupboards stand one inside the other.

![Figure 4. Who needs whom on the plate K. That a rod needs itself is not drawn.](figs/04-en.svg)

In $K$ there is only one number below the main diagonal that is not 0, the 1 in the lower left corner. Oliver wanted to rub it out. That is not allowed, and one cannot move it alone either. One can move only a rod, and a rod takes its whole row and its whole column along.

There are $4\cdot3\cdot2\cdot1=24$ orders. You need not try them all. *Find an order for $K$, and then one for $L$. If you think that there is none, say why in one sentence.*

::: {.play #four-rods}
![Figure 5. The plate K with the rods in their first order. The framed cells lie below the main diagonal, and all of them should become 0.](figs/05-en.svg)

On paper: copy the numbers into the new order with the strips. The number in the row of $\mathbf e_i$ and the column of $\mathbf e_j$ stays the same, wherever this row and this column now are. Then count the numbers below the main diagonal that are not 0.
:::

## Puzzles

1. A plate has the rows $1\ 6$ and $2\ 5$. Write it as a sum of two plates. The first is its own mirror image in the main diagonal. The second turns into its opposite when one mirrors it. Why is there only one way?
2. A machine has the diagonal plate with 1, 2, 3. How many rooms does it have, if one counts $\{\mathbf 0\}$ and the whole space? And how many has the machine with 1, 1, 2?
3. Alice's machine keeps the first three of five numbers and sets the two others to 0. Oliver's keeps the third and the fourth and sets the others to 0. Both are projections. Does the order matter if both work one after the other? Is the result a projection? And is the sum of the two plates one?
4. Ink has run over the plate of a projection with four rows. One can read only the main diagonal: $\frac34,\frac12,\frac14,\frac12$. What is the dimension of the room onto which it projects?
5. A machine sends $(x,y)$ to $(y,\,x+y)$. Show that it keeps no line through the lamp if only fractions are allowed. What changes if all real numbers are allowed?
6. A plate with three rows has 0 on the main diagonal and 1 everywhere else. Find a line and a plane that it keeps, and all eigenvalues, without a polynomial.
7. Oliver says: "For a projection the kernel and the image together give the whole space, and they meet only in the lamp. Surely this is so for every machine." Test it with the plate that has the rows $1\ {-1}$ and $1\ {-1}$.
8. A plate has the rows $2\ 1\ 7\ 8$, then $1\ 2\ 5\ 6$, then $0\ 0\ 0\ 1$, then $0\ 0\ 1\ 0$. Find the four eigenvalues and the determinant. Which four numbers did you never need?
9. A machine $T$ on a real space has the rule $T^2=I$: after two beats everything is as before. Show that each mark is the sum of a mark that stays and a mark that goes to its opposite. What has this to do with puzzle 1?

::: {.answers}
**Answers.**

1. The first plate has the rows $1\ 4$ and $4\ 5$, the second $0\ 2$ and $-2\ 0$. The plates of each kind form a room. A plate that lies in both is equal to its own opposite, so it is the plate of zeros. So the sum of the two rooms is direct, and no plate splits in two ways.
2. Eight. If a mark lies in a room, its parts for the different eigenvalues lie in the room too, as in the tale of the lever and the crank. So each room is spanned by some of the three axes, and there are $2\cdot2\cdot2$ choices. With 1, 1, 2 there are infinitely many, because every line through the lamp in the floor stays.
3. The order does not matter. In both orders only the third number is left, and this is a projection too. The sum is none: it doubles the third number, so the second time changes something.
4. Two. With a basis of the image and then one of the kernel, the plate is diagonal. It has a 1 for each rod of the image and a 0 for each rod of the kernel. So the trace is the dimension of the image, and the trace is the same in every basis. Here it is $\frac34+\frac12+\frac14+\frac12=2$.
5. $(0,1)$ goes to $(1,1)$, so the upright line is not kept. Every other line has a mark $(1,r)$, which goes to $(r,1+r)$. The line is kept if $1+r=r\cdot r$, and this is the same as $(2r-1)^2=5$. No fraction has the square 5. With real numbers there are two lines, for $r=\frac{1+\sqrt5}2$ and $r=\frac{1-\sqrt5}2$.
6. Each number is replaced by the sum of the two others. So $(1,1,1)$ goes to $(2,2,2)$, and its line is kept, with 2. In the plane $x+y+z=0$ the sum of the two others is the opposite of the number, so there each mark goes to its opposite. The eigenvalues are 2, $-1$ and $-1$.
7. $(x,y)$ goes to $(x-y,\,x-y)$. So the image is the line of $(1,1)$, and the kernel is the line of $(1,1)$ too. They do not meet only in the lamp, and together they give only this line. Only the count of the dimensions is right, $1+1=2$.
8. The block of zeros says that the first two rods span a room. In it works plate $A$, with 3 and 1. On the slats works the swap, with 1 and $-1$. The determinant is $3\cdot1\cdot1\cdot(-1)=-3$. The numbers 7, 8, 5 and 6 were never needed.
9. $\mathbf v=\frac12(\mathbf v+T\mathbf v)+\frac12(\mathbf v-T\mathbf v)$. Since $T(T\mathbf v)=\mathbf v$, the first part stays and the second goes to its opposite. In puzzle 1 the marks are the plates, and $T$ mirrors a plate in its main diagonal. To mirror it twice changes nothing.

*The pencil that turns.* The readings of $(x,y)$ are $x^2-y^2$ for $A$, $-(x+y)^2$ for $B$, $x^2+y^2$ for $C$, 0 for $D$, and $(x-2y)(x+y)$ for $E$. So $A$ keeps two lines, along $(1,1)$ and $(-1,1)$. $B$ keeps one, along $(-1,1)$. There its curve only touches the zero line, and the answer is never on the left. $C$ keeps none, $D$ keeps all, and $E$ keeps two, along $(2,1)$ and $(-1,1)$.

*Three lines.* No plate keeps exactly three. For the plate with the rows $a\ b$ and $c\ d$ the reading is $cx^2+(d-a)xy-by^2$. If $c\ne0$, the level line is not kept. On every other line we take the mark with $y=1$, and a quadratic equation has at most two roots.

If $c=0$, the reading is $y\,((d-a)x-by)$. This is 0 on the level line and on at most one more line, unless $d=a$ and $b=0$. Then the plate stretches everything by the same number and keeps all lines.

*Toast.* Half turn and flip: lower right, and lower right. Three quarter turns and flip: lower left, and upper right. Flip and flip forward: lower left both times. There the butter is on top again, and the two flips together are a half turn. The half turn keeps every line, the flip forward keeps both axes, and three quarter turns exchange the axes.

*Who may sit in front?* For $K$ there is just one order, $\mathbf e_2,\mathbf e_4,\mathbf e_1,\mathbf e_3$. Only $\mathbf e_2$ needs nobody else, $\mathbf e_4$ needs $\mathbf e_2$, $\mathbf e_1$ needs $\mathbf e_4$, and $\mathbf e_3$ needs $\mathbf e_1$ and $\mathbf e_2$. On the diagonal stand 2, 5, 3, 1. For $L$ there is none, because $\mathbf e_1$ needs $\mathbf e_4$ and $\mathbf e_4$ needs $\mathbf e_1$. These two span a room of dimension 2, and in it works plate $C$ of the first experiment. Other rods do not help either. By the block rule the characteristic polynomial of $L$ has the factor $x^2-2x+2$, which belongs to $C$. It is $(x-1)^2+1$, so it has no real root. But a triangular plate with real numbers needs a real root for each place on the diagonal.
:::

## The notebook of the chapter

When the bread was finished, Alice copied the whole chapter on one page. Oliver held the page flat for her, and that is why there is a grease spot on the word "flag".

| Tale | The question | What one writes down | What becomes of it | Take care |
|---|---|---|---|---|
| The corridors | Has each place only one address? | $V_1\oplus\dots\oplus V_k$ | Each vector splits in one way only | Three lines can meet two by two only in the lamp, and still fail |
| The tidying machine | What does the second time change? | $P^2=P$ | $V=\operatorname{im}P\oplus\ker P$, wall and rails | The push need not be at a right angle |
| The chalk | Which door may be closed? | $T\mathbf u\in U$ for all $\mathbf u\in U$ | $T$ is a smaller machine on $U$ | One good mark is no proof, test a spanning set |
| The polished plate | Where does one see the room? | The rods of $U$ first, then the others | Zeros in the lower left corner | The upper right corner need not be 0 |
| The cupboards | What if there is only one line? | $V_1\subset V_2\subset\dots\subset V_n$, a flag | An upper triangular plate | Over the real numbers there may be none |
| The lever and the crank | Who was first? | $ST=TS$ | Each keeps the eigenspaces of the other | One common line is not enough |

Under the table she wrote what the six tales have in common. Look for a part of the space that the machine keeps, and take your first rods from it. Then the large machine falls into smaller ones, and one can question each of them by itself.

## The next door

On the last evening Dunmirra took them to Number Eight, the machine with eight dials. They had knocked on two of its dials and had found a part that, as far as a dial can show it, keeps to itself. Now they could do much more. They could look for lines, choose rods and put them in order.

But for all this one needs the plate. Dunmirra had asked the office for it in writing, three times. The third time the office answered, and sent her a bill for lamp oil.

![Figure 6. Number Eight from the front: eight dials and a button for one beat.](figs/06-en.svg)

Oliver looked behind the machine for the plate and found a glove. Alice laid her finger on the button, shut her eyes, as Dunmirra does, pressed it, and listened. Then she pressed it again. A plan would show the rooms. They had no plan, only a button for one beat. Can one find the rooms by pressing it?
