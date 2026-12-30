---
title: The Secret Method of Mr Cramer
form: 2
quote: "My secret was safe for years. Then somebody finished the sandwich."
by: "The slip of paper, with butter on it"
---

The slip of paper had once been wrapped round a sandwich, and one could read it where there had been no butter. Two red stones and one grey stone in a row are seven hands long, it said. One red stone and three grey ones are eleven hands long. A hand is as wide as the hand of the surveyor, who had no other measure since his tape lay under the lawn. All red stones are equally long, and so are all grey ones, but nobody had ever thought of measuring a single stone.

If $x$ is the length of a red stone and $y$ the length of a grey one, then the slip says

$$\begin{aligned}2x+y&=7\\x+3y&=11\end{aligned}$$

In the corner stood the words "Secret method, see the appendix". The professor knew that appendix. It belongs to a book about curves by a Mr Cramer from Geneva, and he had it on his shelf. How can one know the length of one stone if one has only seen it in company?

![Figure 1. The two rows on the slip. Only their whole lengths are known.](figs/01-en.svg)

## Three fields

Oliver could have done this by elimination, and he said so. But the appendix does something else: it makes fields out of the slip. We read the numbers by columns. The red stones stand in the two rows two times and one time, and the grey ones one time and three times. The lengths on the right side make a column too.

$$\mathbf a_1=\begin{pmatrix}2\\1\end{pmatrix},\qquad \mathbf a_2=\begin{pmatrix}1\\3\end{pmatrix},\qquad \mathbf b=\begin{pmatrix}7\\11\end{pmatrix}$$

The slip now says $x\mathbf a_1+y\mathbf a_2=\mathbf b$. We can draw this. The length of the first row goes to the right and the length of the second row goes upwards, both in hands. We walk $x$ steps of the kind $\mathbf a_1$ and $y$ steps of the kind $\mathbf a_2$, and we arrive at $\mathbf b$. Both unknown lengths have become numbers of steps.

![Figure 2. We want to reach the point (7, 11) with red steps and grey steps. How many of each? One of each kind is drawn.](figs/02-en.svg)

The appendix wants three fields. The first has the two columns as its sides. For the second we take the red column out and put $\mathbf b$ in its place. For the third we put $\mathbf b$ in the place of the grey column.

| The field | Its two sides | Its number |
|---|---|---:|
| As on the slip | $\mathbf a_1$ and $\mathbf a_2$ | $2\times3-1\times1=5$ |
| $\mathbf b$ instead of red | $\mathbf b$ and $\mathbf a_2$ | $7\times3-1\times11=10$ |
| $\mathbf b$ instead of grey | $\mathbf a_1$ and $\mathbf b$ | $2\times11-7\times1=15$ |

Then one divides, and there are the stones:

$$x=\frac{10}{5}=2,\qquad y=\frac{15}{5}=3$$

This is **Cramer's rule**. The slip agrees, for $2\times2+3=7$ and $2+3\times3=11$.

![Figure 3. Three fields with the numbers 5, 10 and 15.](figs/03-en.svg)

## What the fields have to do with the stones

Alice did not like it that the answer was correct and that she could not see why. A stone is not a field. How does the length of a red stone get into the second one?

The second field has the sides $\mathbf b$ and $\mathbf a_2$. Now $\mathbf b$ consists of $x$ red steps and $y$ grey ones. In tale 7.2 we saw that a field keeps its area if we push one side along the other. So we push $\mathbf b$ back along $\mathbf a_2$ until all its grey steps are gone. We do not know how many there were, but this does not matter, because a push costs nothing, however long it is. What is left of $\mathbf b$ is $x\mathbf a_1$.

The pushed field has the sides $x\mathbf a_1$ and $\mathbf a_2$. It is $x$ times as large as the first one. So the second field has the number $5x$, and if we find that it is $10$, then $x$ must be $2$.

![Figure 4. The end of the blue side slides along a rail that is parallel to the grey side. The area stays 10, and at the end two of the first fields lie in it.](figs/04-en.svg)

The laws of tale 7.2 say the same in one line:

$$\det(x\mathbf a_1+y\mathbf a_2,\ \mathbf a_2)=x\det(\mathbf a_1,\mathbf a_2)+y\det(\mathbf a_2,\mathbf a_2)$$

The last determinant has two equal columns and is $0$. That is how the grey stones leave the calculation. With ten kinds of stones, nine kinds would leave it in the same way, and only the one that we ask for would stay.

## The witness who repeats himself

Oliver now liked the appendix so much that he looked for more slips. He found one at the bottom of the box. Two red and one grey make seven, it said, and four red and two grey make fourteen. He was delighted to have two rows again. All three fields came out as $0$, and he wrote $x=\frac00$ and asked how many hands that was.

::: {.verse}
**The Witness**

| "Two red, one grey," the witness swore,
|     "Are seven. That is true."
| "And do you know of something more?"
|     "I do, and it is new:
|
| "Four red, two grey, fourteen in all."
|     The judge, who was a cat,
| Looked long and slowly at the wall
|     And said: "We know all that.
|
| "The red may measure one or three,
|     And none of us can say.
| You brought one row, not two, to me.
|     The court is closed today."
:::

The second row is the first one, laid twice. It tells nothing new. A red stone could have one hand and a grey one five, or two and three, or three and one, and the slip would be content each time. If the second row were $15$ hands long, the slip would contradict itself, and no stones would fit.

In both cases the two columns $(2,4)$ and $(1,2)$ lie on one line, and the first field is flat. We must not divide by $0$, so the rule cannot answer.

![Figure 5. Each row of a slip is a line of possible lengths. The lines meet in one point, or they are the same line, or they never meet.](figs/05-en.svg)

| The slip | First field | The other two fields | Lengths that fit |
|---|---:|---:|---|
| 7 and 11 | 5 | 10 and 15 | exactly one pair |
| 7 and 14, the same row twice | 0 | 0 and 0 | endlessly many |
| 7 and 15, a contradiction | 0 | −1 and 2 | none |

One could think that three zeros always mean endlessly many answers. For three kinds of stones this is wrong. If $x+y+z$ is $1$ in the first row, $2$ in the second and $3$ in the third, then all four determinants are $0$ and still nothing fits. So this is how to read the table. If the first field is $0$ and another one is not, no lengths fit, because $x\times0$ is never $-1$. If all of them are $0$, one has to go back to elimination, which shows which of the two cases it is.

## One table for all slips

Next day the surveyor had measured the first row again, and it was seven and a half hands long. Do we have to begin from the start? We leave the letters $b_1$ and $b_2$ in the place of the two lengths and calculate once:

$$x=\frac{3b_1-b_2}{5},\qquad y=\frac{-b_1+2b_2}{5}$$

This answers every slip with the same stones in the same rows. For $7.5$ and $11$ it gives $x=2.3$ and $y=2.9$. We also see what a mistake does. Half a hand too much in the first row makes the red stone $0.3$ longer and the grey one $0.1$ shorter. If the number below the line were much smaller than $5$ and the numbers above it stayed as they are, the same mistake would do much more harm.

The four numbers $3$, $-1$, $-1$, $2$, divided by $5$, are the inverse of the matrix, the way back of tale 7.6. They are the cofactors of tale 7.5. In the field for $x$, the column $\mathbf b$ stands where column 1 had been. If we expand along it, each $b$ is multiplied by the cofactor of its place. When one row and one column of a matrix of size 2 are crossed out, a single number is left, and it counts as a determinant of size 1. So $b_1$ is multiplied by $3$ and $b_2$ by $-1$.

The cofactors of *column* 1 have become *row* 1 of the inverse. Therefore the whole table of cofactors has to be turned, rows into columns. With our stones one cannot see this, because the table looks the same before and after. But take the rows $(2,5)$ and $(1,3)$. Their cofactors have the rows $(3,-1)$ and $(-5,2)$, and the turned table has the rows $(3,-5)$ and $(-1,2)$. The determinant is $1$, so this is already the inverse.

With three kinds of stones it goes the same way. Let the rows of a new slip be $5$, $5$ and $2$ hands long. In the first there are one red stone and two grey ones, in the second one grey and three white, and in the third one red and one white. For the place in row 1 and column 2 we cross out that row and that column. The minor is $0\times1-3\times1=-3$, the square is black, and the cofactor is $3$. The three cofactors of row 1 are $1$, $3$ and $-1$, so the determinant is $1\times1+2\times3+0\times(-1)=7$. All nine of them, turned and divided by $7$, make the inverse:

$$A=\begin{pmatrix}1&2&0\\0&1&3\\1&0&1\end{pmatrix},\qquad A^{-1}=\frac17\begin{pmatrix}1&-2&6\\3&1&-3\\-1&2&1\end{pmatrix}$$

The first row gives the red stone: $(1\times5-2\times5+6\times2)/7=1$. In the same way the grey stone is $2$ hands long and the white one $1$.

![Figure 6. Three kinds of stones. The table of cofactors is turned, multiplied by the rows 5, 5, 2 of the slip and divided by 7. The lengths of the stones are 1, 2 and 1.](figs/06-en.svg)

The turned table of cofactors is called the **adjugate**, $\operatorname{adj}A$. It contains no fractions if $A$ contains none. So if all numbers in $A$ are whole numbers and the determinant is $1$ or $-1$, the inverse has only whole numbers too. Teachers look for such a matrix when they want an exercise with whole answers.

## A hundred kinds of stones

Oliver had a last idea. He wanted to do all his homework by this method from now on, and also the homework of a shipyard that he had read about, with a hundred unknowns.

For a hundred unknowns the rule needs $101$ determinants: the first one, and one more for each unknown. Done by elimination, each of them costs about $670{,}000$ steps, together $67$ million. But if one eliminates in the system itself, all hundred unknowns come out for little more than a single $670{,}000$. And if the numbers are rounded, the rule can also lose more digits than a careful elimination, because the two determinants of a fraction are rounded separately.

![Figure 7. The work for 100 unknowns. Each small square is one elimination.](figs/07-en.svg)

| What we want | What to take |
|---|---|
| Two or three unknowns | The rule |
| Letters instead of numbers | The rule, for it is one formula for all cases |
| How an answer moves when a length moves | The rule |
| Many unknowns, all numbers known | Elimination |

## The road so far

![Figure 8. The way of the appendix.](figs/08-en.svg)

So the method had never been a secret. The book is about curves, and Mr Cramer did not want to stop in the middle of a curve to explain equations. That is what an appendix is for. The surveyor laid his red and grey stones round the lawn. Alice copied the page, a little shorter, for the back of the slip:

::: {.verse}
**From the Appendix**

| First take the columns, one and all,
| And write their number on the wall.
| If it is nought, then shut the book
| And find another place to look.
| If not, one column leaves its place
| And lets the right side fill the space.
| Now measure this one too. Divide,
| And one stone has no more to hide.
| Put back the column. Do the same
| For every stone that has a name.
| For two or three it takes no time.
| A hundred will not fit this rhyme.
:::

When the professor put the book back, he opened the wrong door of his cupboard. Behind it stood a town. It had a church, a baker, a round pond and, on the side of its board, a knob with the numbers from 1 to 3. The surveyor had measured many fields with two sides, but he had never seen a pond with sides. What would happen to the pond if somebody turned the knob?

## The mathematical secret

> **Cramer's rule.** Let $A$ be an $n\times n$ matrix with $\det A\ne0$, and let $\mathbf b$ be a vector with $n$ entries. Then $A\mathbf x=\mathbf b$ has exactly one solution, and $x_i=\dfrac{\det A_i}{\det A}$ for $i=1,\dots,n$. Here $A_i$ is the matrix $A$ with $\mathbf b$ in the place of column $i$.
>
> **Inverse.** The entry of $\operatorname{adj}A$ in row $i$ and column $j$ is the cofactor $C_{ji}$. For every $n\times n$ matrix $A$, $A\operatorname{adj}A=(\det A)\,I$. If $\det A\ne0$, then $A^{-1}=\dfrac{1}{\det A}\operatorname{adj}A$.
>
> **Zero.** If $\det A=0$, then $A\mathbf x=\mathbf b$ has no solution or infinitely many.

The small $i$ in $x_i$ counts the unknowns, and in $A_i$ it says which column has been replaced. In $C_{ji}$ the two indices stand in the other order, and this is the turning of the table. Why is $A\operatorname{adj}A=(\det A)\,I$? Row 1 of $A$ times column 1 of the turned table is the expansion along row 1, and it gives $\det A$. Row 1 times column 2 is the expansion of a matrix in which row 2 is a copy of row 1, and it gives $0$. In the last statement there are never exactly two solutions: if two points fit, every point on the line through them fits as well.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Two rows as steps | Red steps and grey steps to one point | See a system as a question about arrows |
| Cramer's rule | One side leaves the field, and $\mathbf b$ takes its place | Get one unknown without the others |
| The reason | The blue side slides along its rail | See why the other unknowns fall out |
| First field 0 | The witness with the same row twice | Know when to go back to elimination |
| Adjugate | The turned table of cofactors | Write the inverse as one formula |
| Cost | 101 small squares beside one | Not use the rule for large systems |

## Think about it

1. Solve $x+2y=4$ and $3x-y=5$ with Cramer's rule.
2. A matrix has the rows $(4,3)$ and $(1,1)$. Find its inverse. Why are there no fractions in it?
3. A slip says $x+2y=3$ and $2x+ty=6$, and the number $t$ has disappeared under a spot of butter. What does the rule say, and for which $t$ does it say nothing?

::: {.answers}
**Answers.** 1. The first field is $1\times(-1)-2\times3=-7$. The other two are $4\times(-1)-2\times5=-14$ and $1\times5-4\times3=-7$. So $x=2$ and $y=1$. 2. The determinant is $4\times1-3\times1=1$, and the inverse has the rows $(1,-3)$ and $(-1,4)$. The cofactors are whole numbers, and we divide by $1$. 3. The first field is $t-4$, the other two are $3t-12$ and $0$. For $t\ne4$ we get $x=3$ and $y=0$, whatever $t$ is. For $t=4$ the first field is $0$. Then the second row is the first one laid twice, and there are endlessly many answers.
:::

## History notes

**Two professors on one chair.** In 1724 three men wanted to be professor in Geneva, and two of them, Gabriel Cramer and Giovanni Ludovico Calandrini, were very young. The magistrates gave these two one chair of mathematics together, and they shared the work and the salary. Each was allowed to travel for two or three years while the other did all the work and took all the salary. Their friends called them Castor and Pollux. In 1750 Cramer's book about curves came out. In it he looks for a curve through five given points. This leads to five equations with five unknowns, and he sends the reader to an appendix, where the rule stands.

*Source: J. J. O'Connor and E. F. Robertson, "Gabriel Cramer" and "Matrices and determinants", MacTutor.*

**He was not the first.** Colin Maclaurin had proved the rule for two and for three unknowns in his "Treatise of Algebra". He wrote the book in the 1730s, but it was printed only in 1748, two years after his death. In 1745 an army was marching on Edinburgh, and Maclaurin had to prepare the walls. He "laboured night and day" and was promised hundreds of workers, but he could hardly get dozens. The city opened its gates, and he fled to England. Two years after Maclaurin's book Cramer gave the rule for any number of unknowns, and it has his name.

*Source: J. J. O'Connor and E. F. Robertson, "Colin Maclaurin" and "Matrices and determinants", MacTutor.*
