---
title: The Workshop of the Washed Gates
form: 2
quote: "The gates are clean now. I regret to say that what they do has come off with the dirt."
by: "The surveyor, with the strong soap"
---

The surveyor had meant it well. In the evening, when the children were asleep, he had washed all the gates in the hall, and he had used the strong soap. Now they shone, and there was not one number left on them. The professor's key still lay on the table, and beside it lay his pack of cards, his four straws and his coin.

So the numbers had to be found again. A number on a gate is its determinant. It says how many times as large a field becomes, and its sign says whether left and right have been exchanged. This page has three experiments, ten puzzles and a table to look things up in. After that, one gate remains.

## The laboratory

### A field to order

People write to the surveyor and order fields by number. A field is given by two sides, the arrows $(a,c)$ and $(b,d)$, and its number is $ad-bc$. Your task is to build a field for each of five orders. Guess the number of each field first, and only then calculate it.

::: {.play #field-maker}
![The garden of tale 7.1, with the sides (3, 1) and (1, 2)](figs/01-en.svg)

**A field to order.** The orders are the numbers $5$, $7$ and $-6$, then a field without any grass although it has two real sides, and last a field of size $1$ whose sides are both longer than $3$. On paper two players need squared paper and two pencils, and they take turns with the orders. The one whose turn it is lays the two pencils from one crossing of the lines to two others, as the two sides. The other calculates $ad-bc$. If the field fits the order, the builder gets a point. If not, the builder may move one pencil once, and you calculate again. If it does not fit then either, there is no point. After the fifth order you play all five once more, and the other player begins. The player with more points wins, and with equal points it is a draw.
:::

The last order looks impossible, because the small square has the size $1$ and sides of length $1$. But a field may lean. Its size depends on its height above the first side, and long sides can lie so close together that hardly any height is left.

### Cards and straws

For this experiment you only need things from the kitchen. Take a pack of cards, four drinking straws and a piece of string. Two straws are $10$ centimetres long and two are $6$. Pull the string through all four and tie it, so that they make a rectangle on the table. Stand the pack beside it with the thin side towards you.

Now push both. Push the pack so that each card slides a little over the one below. Then push the frame of straws until it leans, and go on until it lies flat. What stays the same in the pack, and what stays the same in the frame?

![Figure 2. Above, the pack before and after a push. Below, the frame of straws at the heights 6, 3 and 0.](figs/02-en.svg)

| What you push | What stays the same | What changes |
|---|---|---|
| The pack | Width $\times$ height of its side, so its area too | The slanted edge becomes longer |
| The frame | The four lengths $10$, $6$, $10$, $6$ | The area goes from $60$ to $30$ to $0$ |

The pack shows the second and the first law of tale 7.2 together: if a multiple of one side is added to the other side, the determinant stays the same. The frame shows why nobody can find the size of a field from the lengths of its sides alone.

### The pond behind the gate

A pond with $80$ square hands of water lies on a board of $20$ by $20$ hands. The board goes through a gate, and the pond goes with it. How much water surface does it have on the other side? Guess before you open the gate. Then lay small squares over the pond, and make them smaller.

::: {.play #pond-gate}
![The round pond on its board, and the same pond behind the gate with the number 5](figs/03-en.svg)

**The pond behind the gate.** Five gates wait for you. They send the level edge and the upright edge of the unit square to these arrows: $(3,1)$ and $(1,2)$, then $(2,0)$ and $(0,2)$, then $(1,0)$ and $(2,1)$, then $(1,2)$ and $(3,1)$, and last $(2,1)$ and $(2,1)$. On paper, choose one of them and draw round a cup on squared paper. Count the squares that lie wholly inside the ring, and then all squares that touch it. The area inside the ring lies between the two numbers. Then draw each small square as the gate makes it, and count again.
:::

Both counts are multiplied by the size of the number of the gate, so the pond between them is multiplied by it too. Look at the second gate, which makes everything twice as long and twice as wide, and at the third, which only slides the board.

## Puzzles

1. The unit matrix with a hundred rows leaves every arrow as it is. What is its determinant?
2. A gate has the number $-5$. What becomes of a field of $3$ squares?
3. A matrix with three rows and three columns has the determinant $7$. What is the determinant if you double all nine entries? And if you double only one row?
4. Four guests sit in the order $4\ 3\ 2\ 1$. The coin of tale 7.4 was at plus when they sat in the order $1\ 2\ 3\ 4$. What does it show now?
5. A matrix has the rows $(2,1,0)$, $(4,5,0)$ and $(7,9,3)$. Which column makes the determinant easy, and what is it?
6. Two gates in the plane have the numbers $3$ and $-4$. What is the number of both, one after the other? What is the determinant of the sum of their matrices?
7. A gate has the number $5$. What is the number of the way back? And if the gate has the number $0$?
8. Oliver says that a gate with the number $1$ does not change anything. Find a gate that proves him wrong.
9. A matrix has a thousand rows. On the diagonal stands $2$, and all other entries are $0$. How would you write its determinant? What happens if one single $2$ is replaced by $0$?
10. A slip of paper says $2x+4y=6$ and $3x+6y=10$. What does Cramer's rule say about it, and what is really the matter?

::: {.answers}
**Answers.** 1. It is $1$, for the unit box stays the unit box. 2. It becomes $15$ squares large, and left and right are exchanged. 3. Each of three rows brings a factor $2$, so all together make $7\times2^3=56$. One row alone makes $14$. 4. Plus. All six pairs stand in the wrong order, and six is even. 5. Expand along the last column. It has only one entry that is not $0$, and so the determinant is $3\times(2\times5-1\times4)=18$. 6. The number of both is $-12$. The number of the sum is not fixed: with the matrices of tale 7.8, $\operatorname{diag}(3,1)+\operatorname{diag}(-4,1)$ has the determinant $-2$, but $\operatorname{diag}(1,3)+\operatorname{diag}(-1,4)$ has the determinant $0$. 7. It is $\tfrac15$. With the number $0$ there is no way back. 8. For example the gate with the rows $(1,5)$ and $(0,1)$. It sends the upright arrow $(0,1)$ to $(5,1)$, which is about $5.1$ long. Only the area stays. 9. It is $2^{1000}$, and written out it has $302$ digits. With a single $0$ on the diagonal the whole product is $0$: one direction is pressed flat, and a box with no height is empty. 10. The first determinant is $2\times6-4\times3=0$, so the rule is silent. The first row says $x+2y=3$, and the second says $x+2y=\tfrac{10}{3}$. Both cannot be true, so there is no solution.

**The five fields.** There are many correct fields. The first side comes first: $5$ with $(3,1)$ and $(1,2)$, $7$ with $(3,1)$ and $(2,3)$, $-6$ with $(0,2)$ and $(3,0)$. No grass with $(2,1)$ and $(4,2)$. Size $1$ with $(4,1)$ and $(3,1)$: the sides are about $4.12$ and $3.16$ long.

**The five ponds.** The arrows say where the two edges of the board go. With $(3,1)$ and $(1,2)$ the number is $5$ and the pond $400$. With $(2,0)$ and $(0,2)$ it is $4$ and $320$. With $(1,0)$ and $(2,1)$ it is $1$ and $80$. With $(1,2)$ and $(3,1)$ it is $-5$ and $400$, as in a mirror. With $(2,1)$ and $(2,1)$ it is $0$, and the pond is a line.
:::

## The notebook of the chapter

| Tale | The idea | One example | Take care |
|---|---|---|---|
| 7.1 | The determinant is the size of the unit square or unit box behind the gate, with a sign | $(3,1)$ and $(1,2)$ give $5$ | The lengths of the sides are not enough |
| 7.2 | Three laws fix it: linear in each side, $0$ for equal sides, $1$ for the unit square | A push changes nothing | $\det(2A)$ is not $2\det A$ if there are two or more rows and $\det A\ne0$ |
| 7.3 | Elimination makes a triangular matrix, and its diagonal is multiplied | The grain store holds $4$ | An exchange of rows turns the sign |
| 7.4 | It is a sum over all permutations, with plus or minus | Three rows give six products | With $n$ rows there are $n!$ products |
| 7.5 | It can be expanded along any row or column | The tower gives $42$ each time | It is slow for a large matrix with few entries $0$ |
| 7.6 | Gates one after the other multiply their numbers | $6\times2=12$ | There is no such rule for sums |
| 7.7 | An unknown is a quotient of two determinants | The red stone is $10/5=2$ hands long | It is silent if the first one is $0$ |
| 7.8 | $\lvert\det A\rvert$ is the factor for every field with an area | The round pond becomes $2.5$ times as large | A gate that bends has a number for each place |

![Figure 4. Four ways to find the number, and when each one is good.](figs/04-en.svg)

The surveyor painted the numbers back on the gates, and this time he used paint that does not mind soap. On the last post there was room left, and he added some lines.

::: {.verse}
**What the Number Says**

| I am the number on the gate.
|     I cannot draw a line.
| Of colour and of shape and weight
|     The knowledge is not mine.
|
| But show me any field you own,
|     With corners or with none:
| I tell you how its size has grown
|     Before the paint has run.
|
| A minus sign in front of me
|     Means left and right have swapped,
| And when I'm nought, no cow will see
|     One blade that can be cropped.
:::

## The next door

One gate was still without paint, for it stood in the darkest corner. It has the matrix

$$\begin{pmatrix}2&1\\1&2\end{pmatrix}$$

and its number is $2\times2-1\times1=3$. The surveyor was content with that and went home. Oliver, who had learned by now what a number does not say, held some arrows into the gate.

| The arrow | What comes out | Its direction |
|---|---|---|
| $(1,0)$, level | $(2,1)$ | another one |
| $(0,1)$, upright | $(1,2)$ | another one |
| $(2,1)$ | $(5,4)$ | another one |
| $(1,1)$ | $(3,3)$ | the same one |

![Figure 5. Four arrows go through the last gate. Three are turned, and one only becomes longer.](figs/05-en.svg)

He tried the last one again, and again it came out three times as long and pointed exactly where it had pointed before. The number of the gate had not told him that. Is this the only arrow that keeps its direction, and how can one find such arrows without trying them all?
