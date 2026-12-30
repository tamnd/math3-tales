---
title: The Giraffe and the Hedgehog
form: 2
quote: "Giraffes pressed while you wait. We regret that waiting longer will not unpress them."
by: "Notice on the old press"
---

Oliver found the lever because he was looking for his sandwich. It was on the back of the machine, where nobody had looked before, and under it, in small brass letters, stood the word BACK. The sandwich was there too.

He pulled the lever. The machine gave a cough, and the belt began to run the other way. Now a picture went in at the tray and came out at the slot. Alice fetched the last house that the machine had made, a wide and lofty one, and put it on the tray. At the slot appeared the small house from the morning, with all its corners in the right places.

![Figure 1. A machine with its lever. Forwards the house grows, and with BACK it gets its old shape again.](figs/01-en.svg)

So Oliver went along the whole row and tried each lever. It was a happy quarter of an hour. Then he came to the press. The press is the machine with the windows 1, 0, 0, 0, which keeps how far a point is to the right and forgets how high it is. That morning they had pressed a giraffe. It had come out as a line on the ground, and Oliver was sorry for it. He put the line on the tray and felt for the lever.

There was no lever. There was not even a hole for one.

Why can we go back through some machines and not through others? And if we can, which numbers stand in the windows for the way back?

## The way back is a machine too

What the lever does is itself the work of a matrix. A machine that undoes the work of $A$ is called the **inverse** of $A$, and it is written $A^{-1}$. For the machines that they knew, Alice and Oliver could find it without a pencil.

| Machine | What it does | What undoes it | The inverse |
|---|---|---|---|
| $\begin{pmatrix}2&0\\0&3\end{pmatrix}$ | Twice as wide, three times as high | Half as wide, a third as high | $\begin{pmatrix}\frac12&0\\0&\frac13\end{pmatrix}$ |
| $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | A quarter turn against the clock | A quarter turn with the clock | $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ |
| $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ | Leans to the right | Leans back to the left | $\begin{pmatrix}1&-1\\0&1\end{pmatrix}$ |
| $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ | Reflects in the diagonal of the square | Reflects once more | $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ |

Forwards and then back is the same as nothing at all. The machine that does nothing is the identity matrix $I$, with 1 on the main diagonal and 0 elsewhere. So the inverse has to satisfy

$$A^{-1}A=I\qquad\text{and}\qquad AA^{-1}=I$$

The first equation says that you can undo what was done. The second one says that you may also go back first and then forwards. The small $-1$ is only a sign for "the way back". A matrix has no "one divided by", as a number has.

The first row of the table had given Oliver an idea. There the 2 had become $\frac12$ and the 3 had become $\frac13$. So he took the next machine, with 2 and 1 above and 1 and 1 below, turned each number upside down, and set $\frac12$, 1, 1 and 1. The house did not come back. It came out as a long, thin splinter, and one corner of it did not fit on the tray.

The upside-down rule works only when each direction has its own number, which must not be 0, and nothing is mixed. In Oliver's machine the two directions are mixed. The right way is to ask what the columns of an inverse are. The first column is the place to which $A^{-1}$ sends $(1,0)$. So it is the arrow that $A$ sends *to* $(1,0)$.

We can find it with a little calculation. The machine $A$ takes $x$ of its first column $(2,1)$ and $y$ of its second column $(1,1)$. The lower numbers together must give 0, so $x+y=0$, and $y$ is $-x$. The upper numbers together must give 1, so $2x+y=1$. With $y=-x$ this is $2x-x=1$, and $x$ is 1. The arrow is $(1,-1)$. For the second column we need the arrow that goes to $(0,1)$. Now $2x+y=0$, so $y=-2x$, and $x+y=1$ becomes $-x=1$. The arrow is $(-1,2)$. Here is the test:

$$\begin{pmatrix}2&1\\1&1\end{pmatrix}\begin{pmatrix}1\\-1\end{pmatrix}=\begin{pmatrix}1\\0\end{pmatrix}\qquad\begin{pmatrix}2&1\\1&1\end{pmatrix}\begin{pmatrix}-1\\2\end{pmatrix}=\begin{pmatrix}0\\1\end{pmatrix}$$

So the numbers for the way back are 1 and $-1$ above, and $-1$ and 2 below.

![Figure 2. The two arrows that the machine sends to the short arrows. They are the columns of the inverse.](figs/02-en.svg)

## The trouble with the giraffe

Now for the press. Oliver had a plan. The machine had no lever, so somebody had to build one, and it needed only good screws and patience. Alice said nothing. She drew a hedgehog, exactly as wide as the giraffe, and sent it through the press.

![Figure 3. The giraffe and the hedgehog under the press. The two lines are the same.](figs/03-en.svg)

::: {.verse}
**The Press**

| The giraffe had to bow as he entered the press.
| The hedgehog went in with his hat.
| And out came two lines, and you never could guess
| Which line had gone in with the hat.
|
| "Now pull us both back!" said the line on the floor.
| "I would," said the old press, "but who?
| For one little line is one line and no more,
| And I'd have to make it be two."
:::

On the tray lay two lines that were the same line. A machine for the way back would get this line and would have to give out a giraffe, because a giraffe went in. It would also have to give out a hedgehog. But a machine gives one answer to one question. So no such machine exists, and no screws in the world can help.

That is the whole secret of the missing lever: **if two different things go in and the same thing comes out, there is no way back.** A matrix with an inverse is called **invertible**. A square matrix without one is called **singular**.

The press looks suspicious from the start, with its three zeros. But some presses wear good clothes. Look at this one:

$$\begin{pmatrix}1&2\\2&4\end{pmatrix}\begin{pmatrix}2\\-1\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}$$

There is no zero in its windows. But the arrow $(2,-1)$ lands at the origin, and so does the arrow $(0,0)$, as always. Two things went in and one came out. The reason is in the columns: $(2,4)$ is twice $(1,2)$, so both short arrows land on one line, and the whole sheet is pressed onto it.

## One number tells you

It would be good to know this without a zoo. Take a machine with the windows $a$, $b$ above and $c$, $d$ below, and look at what it makes of one small square. The square becomes a leaning window, and the area of this window is $ad-bc$. (If the machine turns the sheet over, the number gets a minus sign.) For Oliver's machine, with 2 and 1 above and 1 and 1 below, it is $2\cdot1-1\cdot1=1$. For the press in good clothes it is $1\cdot4-2\cdot2=0$. Why these two products give the area, you can see with paper and scissors in the workshop of this chapter.

![Figure 4. One square, drawn with dashes, and what two machines make of it. The first window has the area 1. The second one has been pressed to a line and has the area 0.](figs/04-en.svg)

If the area is 0, the window has been squeezed to a line or to a point. Then many points of the square have come to the same place, and there is no way back. If the area is not 0, there is a formula:

$$\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac1{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$$

In words: the numbers on the main diagonal change places, the other two change their signs, and everything is divided by the area. You need not believe it. Multiply the matrix $\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$ by $\begin{pmatrix}a&b\\c&d\end{pmatrix}$, and you get $ad-bc$ twice on the main diagonal and 0 elsewhere. Then the division makes each of the two a 1. For Oliver's machine the area is 1, the 2 and the 1 on the main diagonal change places, and the other two 1s change their signs. That gives 1 and $-1$ above, $-1$ and 2 below. These are the numbers that the two arrows gave. And now you see why the area must not be zero: nobody can divide by it.

## Edmund's two bills

The way back is also of use in a shop. Edmund came in with two bills in his hand and an unhappy face. The price labels had fallen off his tins. He knew only what two customers had paid.

| | Tins of tea | Tins of biscuits | Coins |
|---|---:|---:|---:|
| First bill | 2 | 1 | 11 |
| Second bill | 1 | 1 | 7 |

The bills are a machine that turns prices into sums of money. The prices $\mathbf x$ went in, and $\mathbf b=(11,7)$ came out: $A\mathbf x=\mathbf b$. To find what went in, pull the lever:

$$\mathbf x=A^{-1}\mathbf b=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}\begin{pmatrix}11\\7\end{pmatrix}=\begin{pmatrix}4\\3\end{pmatrix}$$

![Figure 5. Forwards the machine makes sums of money from prices. Backwards it finds the prices.](figs/05-en.svg)

The tea costs 4 coins and the biscuits cost 3. It is the only answer, because a machine with a way back never sends two inputs to one place. If other sums are paid next week, the lever stays the same, and only $\mathbf b$ is new. But if the second bill had been for 4 tins of tea and 2 of biscuits, it would have told Edmund nothing that he did not know from the first one. That matrix is singular.

## Paper and ribbon

Oliver had kept the fat candle from the last tale, the one that people took for a cheese. It had been turned first and stretched afterwards. He wanted to undo both, and he began with the turn, because the turn had come first.

You would not open a present like that. First comes the paper and then the ribbon, so the ribbon must go first. In the same way, we must undo the stretch first and then the turn:

$$(SR)^{-1}=R^{-1}S^{-1}$$

![Figure 6. What was done last is undone first. The cheese becomes a candle again.](figs/06-en.svg)

You can check it on the belt. In $R^{-1}S^{-1}SR$ the two machines in the middle, $S^{-1}$ and $S$, make nothing together. Then $R^{-1}$ and $R$ stand side by side and make nothing as well. The candle came back, square and lying on its side, and did not seem to have suffered.

For a sum there is no such rule. Two machines are added window by window. The machine $I$ has an inverse, and so has $-I$, with $-1$ in the two windows where $I$ has 1. It makes a half turn. But $1+(-1)=0$, so their sum has only zeros, and a machine with only zeros forgets everything.

## The same work on two tables

For larger tables there are formulas too, but they grow so long that people seldom calculate with them. There is a shorter way, and it uses the row steps from Chapter 2, which change the equations but not their solutions: let two rows change places, multiply a row by a number that is not 0, or subtract a multiple of one row from another. Write $I$ beside the matrix. Work on the rows until the left half is $I$, and do each step on the whole row. Then the right half is the inverse.

![Figure 7. Two steps on a double table. The left half becomes I, and the right half becomes the inverse.](figs/07-en.svg)

This is no trick. The columns on the right are $(1,0)$ and $(0,1)$. We are looking for the two arrows that the machine sends there, so there are two sets of equations with the same left side, and we solve them at the same time. If a row of zeros appears on the left, stop: the machine is a press, and it has no inverse.

## Machines that are not square

Edmund's scales take in three numbers, tea, sugar and flour, and give out two, the weight and the price. Eleven tins of tea and five sacks of flour weigh 36 kilograms and cost 54 coins. So do eighteen bags of sugar. From weight and price alone nobody can find the order. Two different things went in and one came out, as with the giraffe.

![Figure 8. Two different orders with the same weight and the same price. The scales have no lever.](figs/08-en.svg)

This happens to every matrix with more columns than rows. Ask which $\mathbf x$ it sends to 0. That gives more unknowns than equations, and then, as Chapter 2 showed, at least one unknown is free. So besides $\mathbf x=\mathbf 0$ there is another arrow that is sent to 0, and two inputs have the same result.

With more rows than columns nothing needs to be lost. Take the machine with the rows $(1,0)$, $(0,1)$ and $(0,0)$. It sends $(3,2)$ to $(3,2,0)$, so it lays a drawing on the floor of a room. A second machine, which drops the third number, brings each drawing back. But try it the other way round, with the lamp at $(3,2,5)$. The second machine makes $(3,2)$ of it, and the first one makes $(3,2,0)$. The lamp lies on the floor. So this machine can be undone from one side only. An inverse that works on both sides needs a square matrix.

## The road so far

![Figure 9. From the lever to the way back for tables of any size.](figs/09-en.svg)

The machines with a lever are those that forget nothing. Oliver put the line from the press into his notebook and wrote beside it, to be fair: "Giraffe, or hedgehog."

::: {.verse}
**Paper and Ribbon**

| The paper goes on, and the ribbon goes after.
| My cousin undid it the same way, with laughter.
| He pulled at the paper, the ribbon held tight,
| He pulled and he puffed for the half of the night.
| The present had been a blue cup with a spoon.
| It was thirty-two pieces that same afternoon.
| So first goes the ribbon, the last to be tied,
| And next goes the paper, and then what's inside.
:::

By then Oliver had pulled so many levers that one of them came off in his hand. Alice looked into the hole. There were wheels inside, and behind them more wheels. Is a large machine made of small ones, and how small are the smallest? We shall have to ask a locksmith.

## The mathematical secret

> A square matrix $A$ is **invertible** if there is a matrix $A^{-1}$ with $A^{-1}A=I$ and $AA^{-1}=I$. There is at most one such matrix. If there is none, $A$ is **singular**.
>
> **When there is no way back:** if $A\mathbf x=A\mathbf y$ for two different vectors $\mathbf x$ and $\mathbf y$, then $A$ is singular.
>
> **Two rows, two columns:** $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ is invertible exactly if $ad-bc\ne0$, and then $A^{-1}=\dfrac1{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$.
>
> **Equations:** if $A$ is invertible, then $A\mathbf x=\mathbf b$ has exactly one solution, $\mathbf x=A^{-1}\mathbf b$.
>
> **Products:** if $A$ and $B$ are invertible, then $(AB)^{-1}=B^{-1}A^{-1}$.
>
> **Two tables:** if row steps change $[A\mid I]$ into $[I\mid B]$, then $B=A^{-1}$.

The sign $\ne$ means "is not equal to". In $[A\mid I]$ the bar only separates the two halves of one wide table. "Exactly if" says two things: with $ad-bc\ne0$ there is an inverse, and with $ad-bc=0$ there is none. There is at most one inverse, because if $B$ and $C$ both undo $A$, then $B=B(AC)=(BA)C=C$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $A^{-1}$ | The lever with the word BACK | Undo a change |
| Invertible | Each picture has its own result | Know that nothing was lost |
| Singular | A giraffe and a hedgehog that became one line | Stop the search for a way back |
| $ad-bc$ | The area of the leaning window | Test a $2\times2$ matrix in one line |
| $\mathbf x=A^{-1}\mathbf b$ | From two bills back to two prices | Solve equations with many right sides |
| $(AB)^{-1}=B^{-1}A^{-1}$ | Ribbon first, then paper | Undo several steps |
| $[A\mid I]$ | One table with two halves | Find the inverse of any size |

## Think about it

1. Find the inverse of $\begin{pmatrix}3&1\\5&2\end{pmatrix}$, and check it with a product.
2. Which of these two is a press in good clothes: $\begin{pmatrix}1&3\\2&6\end{pmatrix}$ or $\begin{pmatrix}1&3\\2&7\end{pmatrix}$?
3. A friend sends you a secret message. She turns the letters into pairs of numbers and multiplies each pair by a matrix that you both know. What must be true for this matrix, and what do you do with the message?

::: {.answers}
**Answers.** 1. Here $ad-bc=3\cdot2-1\cdot5=1$, so the inverse is $\begin{pmatrix}2&-1\\-5&3\end{pmatrix}$. Row times column gives $I$. 2. The first one, because $1\cdot6-3\cdot2=0$. Its second column is three times its first. The second one has $1\cdot7-3\cdot2=1$ and is invertible. 3. The matrix must be invertible. If it were singular, two different pairs could become the same pair, and you could not know which one she meant. You multiply each pair that you receive by the inverse matrix.
:::

## History notes

**What an X-ray picture forgets.** An ordinary X-ray picture is a press. A whole body goes in and a flat picture comes out, and the depth is lost. In 1979, Allan Cormack and Godfrey Hounsfield received the Nobel Prize in medicine for computer assisted tomography. In their method the rays go through the body in many directions. Each measurement gives an equation, and a computer solves a large number of equations with as many unknowns. The answer is a picture of the slice, made of small squares. No single picture from one side could give it.

*Source: The Nobel Assembly at Karolinska Institutet, press release on the 1979 Nobel Prize in Physiology or Medicine, 11 October 1979.*
