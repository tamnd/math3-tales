---
title: No Screw Left Over
form: 2
quote: "The clock had one wheel too many. I have put that right."
by: "Oliver, beside a clock that had stopped"
---

Before Edmund sold tea he had been a locksmith, and people still sent for him when a door was in a bad temper. Alice and Oliver sent for him because of a lever. It had come off in Oliver's hand, and the machine that it belonged to stood there with 2 and 1 in the upper windows, 2 and 2 in the lower ones, and a hole in its back.

They had expected a man with a large chest and an apron. Edmund came with a cigar box. There were three tools in it. He put them on the table side by side, looked at the machine, and looked at the box again, as if he wondered whether he had brought too much.

"I shall have to take it apart," he said, "and put it together again."

Oliver knew about that. He had once taken a clock apart, and he still had the piece that was left over. Is it possible to take any machine to pieces with three small tools, until only the machine that does nothing is left, and to build it again with no screw left over?

## Three tools

Edmund works on the rows of the windows. Each of his tools does one small thing to them.

| Tool | What it does to the rows | Example for two rows | What undoes it |
|---|---|---|---|
| The first | Two rows change places | $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ | The same tool once more |
| The second | One row is multiplied by a number $c$, but not by 0 | $\begin{pmatrix}\frac12&0\\0&1\end{pmatrix}$ | The second tool with $\frac1c$ |
| The third | A multiple of one row is added to another row | $\begin{pmatrix}1&0\\-1&1\end{pmatrix}$ | The third tool with the opposite multiple |

If you have solved equations by elimination, as in Chapter 2, you know these three steps already. The new thing is in the third column of the table. Each tool is itself a machine, a square matrix. It is called an **elementary matrix**.

![Figure 1. The cigar box. Each tool differs from the identity matrix only a little.](figs/01-en.svg)

How does one get such a matrix? Edmund shows it in this way. He takes the machine that does nothing, the identity matrix $I$, and uses the tool on *that*. If the third tool takes row 1 away from row 2, then the rows $(1,0)$ and $(0,1)$ become $(1,0)$ and $(-1,1)$. What you see now is the tool.

And why does it do the same to every other machine? Multiply it from the left, and look at row 2 of the result:

$$\begin{pmatrix}1&0\\-1&1\end{pmatrix}\begin{pmatrix}2&1\\2&2\end{pmatrix}=\begin{pmatrix}2&1\\0&1\end{pmatrix}$$

The row $(-1,1)$ of the tool is a recipe: take $-1$ times the first row of the machine and 1 time the second row. That gives $(-2+2,\,-1+2)=(0,1)$. The row $(1,0)$ says: take the first row and leave it alone. Each row of the left matrix says how to mix the rows of the right one.

![Figure 2. The rows of the tool are recipes for the rows of the machine.](figs/02-en.svg)

::: {.verse}
**The Cigar Box**

| The first of my tools lets two rows change their places.
| Just use it once more, and it leaves you no traces.
| The second one stretches a row, or it squeezes.
| It turns to whatever small number one pleases,
| But never to zero, for zero's a hole,
| And no one can bring back a row that it stole.
| The third one takes this row, say three times or four,
| And adds it to that one. The box holds no more.
:::

## A zero, and then the wrong side

The second tool has a dial for the number $c$, and between 1 and $-1$ there is a pin, so that the dial cannot stand on 0. Oliver thought that this was a fault, and he had a file with him. When the pin was gone he set 0 and tried it on the first row of an old machine that nobody needed. The row became $(0,0)$. He turned the dial to 2, to 5, to 1000. The row stayed $(0,0)$.

The pin was no fault. Two times nothing is nothing, and so is a thousand times nothing. All three tools have a way back, and that is the reason why they are in the box. With $c=0$ the second tool becomes the press of the last tale, and a press has no lever.

Alice was allowed to hand Edmund the third tool, and she put it on the machine from the right side instead of the left. Something happened, but not to the rows:

$$\begin{pmatrix}2&1\\2&2\end{pmatrix}\begin{pmatrix}1&0\\-1&1\end{pmatrix}=\begin{pmatrix}1&1\\0&2\end{pmatrix}$$

The second *column* was taken away from the first one. On the right side the columns of the tool are the recipes, and they mix columns, as in every product. So the rule is short: **a tool on the left works on rows, a tool on the right works on columns.** We shall need the left side only.

![Figure 3. The same tool on the left and on the right of the same machine.](figs/03-en.svg)

## The machine comes apart

Now Edmund began. His aim was the identity, because a machine that does nothing has nothing left to repair. He first made the number below the upper left corner a zero, then the number beside the corner, and then he put the 1 in the corner.

| Step | The tool | What is left of the machine |
|---|---|---|
| Before | | $\begin{pmatrix}2&1\\2&2\end{pmatrix}$ |
| 1. Row 2 minus row 1 | $E_1=\begin{pmatrix}1&0\\-1&1\end{pmatrix}$ | $\begin{pmatrix}2&1\\0&1\end{pmatrix}$ |
| 2. Row 1 minus row 2 | $E_2=\begin{pmatrix}1&-1\\0&1\end{pmatrix}$ | $\begin{pmatrix}2&0\\0&1\end{pmatrix}$ |
| 3. Half of row 1 | $E_3=\begin{pmatrix}\frac12&0\\0&1\end{pmatrix}$ | $\begin{pmatrix}1&0\\0&1\end{pmatrix}$ |

![Figure 4. Three tools, and nothing is left of the machine except the identity.](figs/04-en.svg)

Each new tool comes in from the left, so the first tool stands next to the machine, and the whole work is one line:

$$E_3E_2E_1A=I$$

Read this line slowly, because it gives a present. The three tools together, multiplied to one matrix, undo $A$. So they *are* the way back:

$$A^{-1}=E_3E_2E_1=\begin{pmatrix}1&-\frac12\\-1&1\end{pmatrix}$$

This also tells us why the double table $[A\mid I]$ works, which we used for the inverse. On the left half the tools turn $A$ into $I$. On the right half the same tools work on $I$, and what they leave there is $E_3E_2E_1I$, which is $E_3E_2E_1$. The right half has only kept a list of the tools.

(If there is a 0 in the corner, as in $\begin{pmatrix}0&1\\1&1\end{pmatrix}$, nothing can be taken away with it. Then the quickest way is to use the first tool and let the two rows change places. Here it was not needed.)

## And together again

To build the machine, Edmund went back the same way. What he had done last he undid first. The opposite of halving is doubling, and the opposite of taking a row away is adding it:

$$A=\begin{pmatrix}1&0\\1&1\end{pmatrix}\begin{pmatrix}1&1\\0&1\end{pmatrix}\begin{pmatrix}2&0\\0&1\end{pmatrix}=\begin{pmatrix}2&1\\2&2\end{pmatrix}$$

On squared paper you can watch these three at work, from right to left. The house gets twice as wide. Then it is sheared to the right, and then upwards. The last picture is exactly what the machine $A$ does in one thump.

![Figure 5. A stretch, a shear to the right, a shear upwards. The last house is the work of the whole machine.](figs/05-en.svg)

There was no screw left over, for the last one held the lever. Oliver pulled it, very gently, and a large house went in and a small one came out.

Alice took the same machine apart on paper, in another order. She began with half of row 1, which gave $\begin{pmatrix}1&\frac12\\2&2\end{pmatrix}$. Then she took 2 times row 1 away from row 2, and at the end half of row 2 away from row 1. That was the identity again, after three tools, but not the same three. So a machine can have more than one set of pieces.

## Which machines can be built like this?

Precisely those that have a way back, and both halves of this sentence have a reason.

If a machine is a product of tools, each tool can be undone, and so can the product, the last one first.

Now take a square machine that has a way back, and start to take it apart. What could stop us? In Chapter 2 we worked on the rows until each row either began with a 1 or had only zeros, and the 1s went down like a staircase, each one further to the right than the 1 above it. If a square table has no row of zeros at the end, there is a 1 for each row and for each column, and the 1s must stand on the main diagonal. Below them are only zeros. The numbers above them can be cleared with the third tool, as Edmund cleared the 1 beside the corner. Then we have reached $I$.

The only other end is a row of zeros. A machine with such a row gives out 0 in that place, whatever goes in. So there are arrows that it can never give out, for example each arrow with a 1 in that place. But a machine with a way back can give out every arrow $\mathbf b$: put in $A^{-1}\mathbf b$, and $A$ makes $\mathbf b$ of it, because $AA^{-1}=I$. So a machine with a row of zeros has no way back. Our tools cannot be the reason, because each of them can be undone. The fault was in the machine from the beginning. This is just what happens to the press in good clothes from the last tale:

$$\begin{pmatrix}1&0\\-2&1\end{pmatrix}\begin{pmatrix}1&2\\2&4\end{pmatrix}=\begin{pmatrix}1&2\\0&0\end{pmatrix}$$

Edmund looked at the lower row, shut the box, and said that there would be no charge.

![Figure 6. On the left a machine that comes apart to the identity. On the right a press, which ends with a row of zeros.](figs/06-en.svg)

For larger machines the box is the same. A tool with three rows is the $3\times3$ identity with one small change. There are more steps, but the tools are of the same three kinds.

![Figure 7. The three tools for machines with three rows. Only the coloured numbers differ from the identity.](figs/07-en.svg)

This is worth having for a second reason. If you want to know something about *all* machines with a way back, it is often enough to look at three tools. Take the area of a figure on the paper. The first tool turns the sheet over and leaves each area as it is. The second one multiplies each area by $c$ (without its sign). The third one is a shear, and a shear changes no area, just as a pile of cards has as much paper when you push it to one side. So $A$, which is made of two shears and one doubling, makes each area twice as large. And in fact $ad-bc=2\cdot2-1\cdot2=2$.

## The road so far

![Figure 8. From three tools to every machine with a way back.](figs/08-en.svg)

So Oliver's question has its answer. Three tools are enough for each machine that can be undone, and nothing is left over, provided that you go back by the way you came.

::: {.verse}
**No Screw Left Over**

| My uncle took his clock apart
| And cleaned each wheel, and knew by heart
| The place of every single one,
| And had three left when he was done.
| It ticks, and says that noon is two.
| But Edmund, when his work was through,
| Had gone the same way back in line,
| The last tool first, and all was fine.
| He looked for screws upon the floor
| And found a button. Nothing more.
:::

The button was his own. While he sewed it on, Alice laid two of the pieces side by side, the shear to the right and the shear upwards. They had the same numbers, and only the rows of one were the columns of the other. What does it mean when rows and columns change places? In Edmund's shop two clerks were quarrelling about this at that moment.

## The mathematical secret

> An **elementary matrix** $E$ is what one row step makes of the identity matrix $I$. The three kinds of row step are: two rows change places, one row is multiplied by a number $c\ne0$, a multiple of one row is added to another row.
>
> **Left and right:** $EA$ is the matrix $A$ after this row step. $AE$ is the matrix $A$ after the matching column step.
>
> **The way back:** each elementary matrix has an inverse, and it is an elementary matrix of the same kind.
>
> **Taking apart:** if $E_k\cdots E_2E_1A=I$, then $A^{-1}=E_k\cdots E_2E_1$ and $A=E_1^{-1}E_2^{-1}\cdots E_k^{-1}$.
>
> **Which matrices:** a square matrix is invertible exactly if it is a product of elementary matrices. If row steps lead to a row of zeros, it is singular.

Here $E_1$ is the first tool that was used, $E_2$ the second one, and $E_k$ the last one. The three dots stand for the tools between them. A singular matrix is one without an inverse, and $\ne$ means "is not equal to".

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Elementary matrix | One of three tools in a cigar box | Write a row step as a matrix |
| Use the tool on $I$ | The machine that does nothing shows the tool | Find the numbers of a tool |
| Left and right | Rows on the left, columns on the right | Put the tool on the correct side |
| $E_3E_2E_1A=I$ | The first tool stands next to the machine | Find the inverse on the way |
| $A$ as a product | A stretch and two shears | Build a machine from small pieces |
| Row of zeros | Edmund shuts his box | See that a matrix is singular |

## Think about it

1. Take the machine $\begin{pmatrix}0&2\\1&3\end{pmatrix}$ apart. Which tool do you take first?
2. What do you get if you use $\begin{pmatrix}1&0\\3&1\end{pmatrix}$ and then $\begin{pmatrix}1&0\\2&1\end{pmatrix}$? Guess first and then multiply.
3. Oliver says: "Two rows can change places without the first tool. The other two tools are enough." Try it with the rows $u$ and $v$: add row 2 to row 1, then take row 1 away from row 2, then add row 2 to row 1. What is still missing?

::: {.answers}
**Answers.** 1. The corner is 0, so the quickest way is to let the rows change places first. That gives $\begin{pmatrix}1&3\\0&2\end{pmatrix}$. Then take half of row 2, and then subtract 3 times row 2 from row 1. 2. Both add multiples of row 1 to row 2, first 3 and then 2. Together that is 5: $\begin{pmatrix}1&0\\5&1\end{pmatrix}$. 3. The rows go from $u$, $v$ to $u+v$, $v$, then to $u+v$, $-u$, and then to $v$, $-u$. They have changed places, but one of them has the wrong sign. Multiply row 2 by $-1$ with the second tool, and it is done. Oliver is right, but the first tool is quicker.
:::

## History notes

**A turn made of three shears.** How does a computer turn a picture? One way uses only the third tool. A shear is easy for a picture made of small dots, because each row of dots is only pushed to the side. Three shears, sideways, up and down, and sideways again, can turn a picture. Alan Paeth wrote about this in the book *Graphics Gems* of 1990. If the dots were infinitely small, the turn would be perfect. Real dots have a size, so the edges become a little jagged.

*Source: "Rotation by Sampling and Shear", course notes on image processing, which refer to A. W. Paeth, "A Fast Algorithm for General Raster Rotation", Graphics Gems, 1990.*
