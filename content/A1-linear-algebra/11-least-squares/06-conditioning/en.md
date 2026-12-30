---
title: The Small Number That Made a Big Mistake
form: 2
---

The letter from beyond the mountains said where to dig. Thirty years ago, when the observatory was opened, Henry and a friend had buried a birthday cake in a tin box, and had promised each other to eat it on this day. A pole had marked the place. The pole had fallen down long since, and Henry had forgotten where it stood. But his friend had moved away that same summer, to a house ten kilometres off, and from there he had looked back at the pole. He was a careful man, so he had looked twice, once from the balcony and once from the kitchen window. Each look gives a straight line on the map. Where the two lines cross, there is cake.

Let $x$ be the kilometres to the east of the observatory door, and $y$ the kilometres to the north. These were the two lines:

$$\begin{aligned}x+y&=2\\x+1.001\,y&=2.001\end{aligned}$$

Alice took the first equation from the second. That left $0.001\,y=0.001$, so $y=1$ and $x=1$. Oliver was out of the door with the spade before she had put down her pencil.

He stood in the hole up to his belt when the others brought him the second page. In the kitchen, it said, he had been at the left half of the window and not at the right, and so the last number ought to be $2.002$. Oliver did the sum again on the handle of the spade. $0.001\,y=0.002$, so $y=2$ and $x=0$. One number had grown by a thousandth, and the cake had moved by $1.4$ kilometres.

![Figure 1. The map with the two answers. The two lines lie so close together that they look like one.](figs/01-en.svg)

Nobody had made a mistake in the sum. So where did the $1.4$ kilometres come from?

## Two looks from one house

Oliver blamed the arithmetic first and the spade afterwards. A small change in the numbers, he thought, makes a small change in the answer. One more grain of salt does not spoil a soup.

Mostly this is so. But look at where the lines come from. The balcony and the kitchen window are five metres apart, and the pole was ten kilometres away. So the two lines of sight have almost the same direction. The angle between them is $0.03$ degrees. The other half of the window pushes the second line $70$ centimetres to the side, and when two such lines are pushed apart a little, the point where they cross slides along them for more than a kilometre. If they crossed at a right angle, the same push would move the point by $70$ centimetres and no more.

![Figure 2. The same push, twice. On the left the crossing runs away, on the right it hardly moves.](figs/02-en.svg)

The second equation says nearly the same as the first. The friend had looked twice, but he had not learned much the second time. As a table the problem is $A\mathbf x=\mathbf b$, where $\mathbf x$ is the place and $\mathbf b$ holds the two numbers on the right:

$$A=\begin{bmatrix}1&1\\1&1.001\end{bmatrix},\qquad \mathbf b=\begin{bmatrix}2\\2.001\end{bmatrix}$$

The rows of $A$ are almost parallel, and so are its columns. A problem of this kind, in which a small error in the data can become a large error in the answer, is called **ill-conditioned**. The word blames the problem and not the person who solves it.

At school one tests an answer by putting it into the equations. Alice did so with five places along the lines, and with the numbers of the first page.

| Place $(x,y)$ | (3, −1) | (2, 0) | (1, 1) | (0, 2) | (−1, 3) |
|---|---:|---:|---:|---:|---:|
| Residual of $x+y=2$ | 0 | 0 | 0 | 0 | 0 |
| Residual of $x+1.001y=2.001$ | 0.002 | 0.001 | 0 | −0.001 | −0.002 |

The first place is almost six kilometres from the last, and none of them misses by more than two thousandths. A small residual proves that a place fits the letter. It does not prove that the cake is near.

## The dough and the noodle

There was dough left over from the party, and Professor Abel sent for it. How bad is a problem, he asked, and can one say it with a single number?

He pressed out a round piece. It stood for all places that are at most one kilometre from the observatory. For each place one can work out the two numbers that the letter would have had for it, and mark them as a point on a second map. This is what $A$ does. It takes a place and gives a letter. The round piece of places becomes a long and thin piece of letters, and Professor Abel made it with the rolling pin: a noodle, four kilometres long and one metre wide.

So $A$ pulls one direction to $2.0005$ times its length, and it presses another to $0.0005$ times its length. One can test this with two places. The place $(1,1)$ is $1.414$ long as an arrow, and its letter $(2,2.001)$ is $2.829$ long, about $2.0005$ times as much. The place $(-1.0005,1)$ is almost equally long, but its letter is $(-0.0005,0.0005)$, only $0.0007$ long. That no other direction is pulled more or pressed more is shown in Chapter 13. The largest stretch is called $\sigma_{\max}$ and the smallest $\sigma_{\min}$, with a Greek s. Their ratio is the **condition number** of $A$, written with a Greek k:

$$\kappa(A)=\frac{\sigma_{\max}}{\sigma_{\min}}\approx4002$$

![Figure 3. What a matrix makes of a round piece of dough. The noodle of the letter would be thinner than any line in this picture.](figs/03-en.svg)

Why this ratio? Whoever reads the letter has a point of the noodle in his hand and must go back to the round dough. On the way back the width of one metre is pulled out to two kilometres, and an error in the letter is pulled out with it, up to $1/\sigma_{\min}$ times, which is about $2000$. The letter itself, on the other hand, is at most $\sigma_{\max}$ times as long as the place it tells. Now measure each error as a part of the whole: the error of the letter as a part of the letter, and the error of the place as a part of the place. Then the small stretch and the large one meet in one fraction, and we have

$$\frac{\lVert\Delta\mathbf x\rVert}{\lVert\mathbf x\rVert}\le\kappa(A)\,\frac{\lVert\Delta\mathbf b\rVert}{\lVert\mathbf b\rVert}$$

The bars mean a length, and $\Delta$, a Greek D, means "the change of". The sign $\le$ is important, for $\kappa$ is the worst case, and the worst case need not come. Here are three changes of the letter, each by a metre:

| Change of the two numbers | The place becomes | It moves by | Times larger, as a part of the whole |
|---|---:|---:|---:|
| $+0.001$ and $+0.001$ | $(1.001,\ 1)$ | 1 m | 1.4 |
| $0$ and $+0.001$ | $(0,\ 2)$ | 1.4 km | 2,829 |
| $-0.001$ and $+0.001$ | $(-1.001,\ 3)$ | 2.8 km | 4,002 |

If both lines are pushed the same way, the crossing goes along with them. It runs away only if they are pushed against each other, across the noodle.

The best condition number is $1$. Then all directions are stretched alike, and round dough stays round. If the columns are dependent, the noodle has no width at all and nobody can go back. That was the cat who never left the basket. The determinant is a poor warning, by the way. Here it is $0.001$. Multiply both equations by a thousand, and it is $1000$, but the lines still cross where they crossed before. In a ratio such a factor cancels.

As a rule of thumb, count the zeros. A condition number of $1000$ can cost three figures, one of $4002$ between three and four. The letter had four figures to begin with. After that there is nothing left, and Oliver was standing in it with his spade.

## The question or the method?

Tables with many rows have a largest and a smallest stretch too, and so least squares has the same trouble. It even has a second one. The normal equations use $A^{\mathsf T}A$, and that means rolling twice, first with $A$ and then with $A^{\mathsf T}$, which presses the same direction again. The stretches are squared, and therefore

$$\kappa(A^{\mathsf T}A)=\kappa(A)^2$$

A condition number of $1000$ becomes a million, and six figures are in danger where it was three. For this reason Henry's machine put out its tongue at $A^{\mathsf T}A$. The way of $A=QR$ works with the columns themselves and does not make this square.

![Figure 4. A computer keeps about sixteen figures. The orange ones can be lost.](figs/04-en.svg)

Oliver asked at once for the letter to be solved by $QR$. But there was nothing wrong with the way they had solved it. If the friend does not know at which half of the window he stood, the most careful sum in the world gives only a careful wrong place. Two things must be kept apart:

| | The question | The method |
|---|---|---|
| Its name | conditioning | stability |
| It asks | What do errors in the data do, if the sum is done without any error? | How much does the sum itself spoil by rounding? |
| A bad case | two looks from one house | the loaves in $A^{\mathsf T}A$ |
| What helps | measure something else | calculate in another way, with $QR$ |

## One look from the side

By noon there was a second hole, at the place $(0,2)$, as empty as the first. How does one cure such a problem?

Sometimes the cure is cheap. If $x$ is written in kilometres and $y$ in millimetres, one column is a million times longer than the other, and $\kappa$ is at least a million, however well the lines cross. Then it is enough to choose better units. But in the letter both were kilometres already. More decimal places in the sum do not help either, and more looks from the same kitchen help very little. One must look from somewhere else.

Alice went to the mill, because it lies to the side. The miller's wife remembered the day well. She had been hanging out her washing, and from there the pole had stood exactly in front of the church tower. The mill and the tower were on the map, and the line through them was $-x+y=1$. It crosses the other two at nearly a right angle.

![Figure 5. The third line comes from the side. All three meet between Oliver's two holes.](figs/05-en.svg)

Now there were three equations for two unknowns, and no place that obeys them all. Nobody was afraid of that any more. They took the least squares solution, and to be safe they took it twice, for both pages of the letter.

| Last number of the letter | From two lines | From all three lines |
|---|---:|---:|
| 2.001 | $(1,\ 1)$ | $(0.4999,\ 1.4999)$ |
| 2.002 | $(0,\ 2)$ | $(0.5001,\ 1.5001)$ |

The new table has the condition number $1.4$. The other half of the window, which had moved the cake by $1.4$ kilometres, now moved it by $35$ centimetres, and that is less than the width of a hole. For the place $(0.5,\ 1.5)$ the last number of the letter should have been $2.0015$. With three decimal places the friend could not have written it, on whichever page.

::: {.verse}
**The Careful Man**

| He saw the pole from his front door
| And wrote down where it stood.
| He took five steps and looked once more,
| For twice, he thought, is good.
|
| But five steps on, the world had not
| Changed more than by a hair.
| He sent two lines to mark the spot,
| And neither told us where.
|
| The miller's wife looked from the side
| Just once, and dropped a sheet.
| One look was all her line supplied,
| And there the two lines meet.
:::

A captain does the same when he takes his bearings from two lighthouses in different directions, and not from two that stand side by side. And a doctor who nearly always gives two medicines together has two columns that are nearly parallel. She can say that the patients got better, but hardly from which medicine.

## The road so far

![Figure 6. What to do when the lines are nearly parallel.](figs/06-en.svg)

::: {.verse}
**The Noodle Rule**

| When two lines run almost the same,
| A hair's breadth spoils the place they name.
| Divide the greatest stretch by least
| To see how much a slip's increased.
| The square of that is what you pay
| When $A$ transposed comes in the way.
| The sum was never at a loss.
| Go, find a line that runs across.
:::

They dug halfway between the two holes, and the spade struck tin. The cake was thirty years old and hard to tell from the box. On the inside of the lid the careful friend had painted the exact place where it was buried, to six figures, so that nobody would ever have to search for it.

Alice had kept a piece of the dough. The direction that the pin had pulled the most and the direction that it had pressed the most stood at a right angle. They had stood so before the rolling, and they stood so afterwards, although $A$ had turned and slanted almost everything else. Nobody had ordered that. Does every matrix have such a right angle hidden in it?

## The mathematical secret

> **Condition number.** Let the columns of the $m\times n$ matrix $A$ be independent. Let $\sigma_{\max}$ and $\sigma_{\min}$ be the largest and the smallest value of $\lVert A\mathbf x\rVert/\lVert\mathbf x\rVert$ for all $\mathbf x\ne\mathbf 0$. Then $\sigma_{\min}>0$, and
> $$\kappa(A)=\frac{\sigma_{\max}}{\sigma_{\min}}\ge1.$$
>
> **Errors in the data.** Let $\hat{\mathbf x}$ be the least squares solution for $\mathbf b$, and let the fit $\mathbf p=A\hat{\mathbf x}$ not be $\mathbf 0$. If $\mathbf b$ changes by $\Delta\mathbf b$ and $A$ stays as it is, then
> $$\frac{\lVert\Delta\hat{\mathbf x}\rVert}{\lVert\hat{\mathbf x}\rVert}\le\kappa(A)\,\frac{\lVert\Delta\mathbf b\rVert}{\lVert\mathbf p\rVert}.$$
> If $A$ is square, then $\mathbf p=\mathbf b$.
>
> **The square.** $\kappa(A^{\mathsf T}A)=\kappa(A)^2$.

The fraction $\lVert A\mathbf x\rVert/\lVert\mathbf x\rVert$ says how many times longer $\mathbf x$ becomes. The second rule is the way back from the noodle in two lines. The fit of $\Delta\mathbf b$ is its shadow and not longer than $\Delta\mathbf b$, so $\sigma_{\min}\lVert\Delta\hat{\mathbf x}\rVert\le\lVert\Delta\mathbf b\rVert$. And $\lVert\mathbf p\rVert\le\sigma_{\max}\lVert\hat{\mathbf x}\rVert$. Divide the first by $\sigma_{\min}$ and the second by $\sigma_{\max}$, and put them together. How one finds the two stretches of a given matrix is a matter for Chapter 13, and so is the proof of the square.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Ill-conditioned | Two looks from one house | Know when a small error is dangerous |
| Small residual | Five places, six kilometres long, that all fit | Not take a good fit for the truth |
| $\sigma_{\max}$ and $\sigma_{\min}$ | The length and the width of the noodle | See what a matrix does to directions |
| $\kappa(A)$ | Long stretch divided by short stretch | Know how many figures can be lost |
| $\kappa(A^{\mathsf T}A)=\kappa(A)^2$ | Dough that is rolled twice | Choose $QR$ and not $A^{\mathsf T}A$ |
| Conditioning and stability | The letter, and the machine with its tongue | Find out whether to measure or to calculate better |
| The cure | The washing line beside the mill | Look from another side |

## Think about it

1. The friend lives a hundred times nearer, and the second line is $x+1.1y=2.1$. A window shifts the last number to $2.101$. Where was the crossing, where is it now, and by how much did it move?
2. $A$ has the columns $(2,0,0)$ and $(0,0.01,0)$. Find $\kappa(A)$. What can one do with the second unknown so that it becomes $1$?
3. A program reports $\kappa(A)=1{,}000{,}000$, and the data have four reliable figures. The residual is tiny. What do you tell the owner of the data?

::: {.answers}
**Answers.** 1. First $0.1y=0.1$, so the place is $(1,1)$. Then $0.1y=0.101$, so $y=1.01$ and $x=0.99$. It moved by $14$ metres, a hundredth of the distance in the story, because the angle between the lines is about a hundred times larger. 2. $\lVert A\mathbf x\rVert^2=4x_1^2+0.0001x_2^2$. So $\sigma_{\max}=2$, $\sigma_{\min}=0.01$ and $\kappa(A)=200$. Measure the second unknown in a unit that is $200$ times larger. Its numbers become $200$ times smaller and the column $200$ times longer, $(0,2,0)$. 3. In the worst case six figures are lost, and there were only four. The answer may be far from the truth, and the tiny residual says nothing against that. A better program does not help. New measurements are necessary, or fewer unknowns.
:::

## History notes

**A term of abuse.** The word "ill-conditioned" was already well known when Alan Turing set out to measure what it means. In 1948 he published an article about rounding errors in work with matrices, "Rounding-off Errors in Matrix Processes". The expression, he remarks there, is sometimes used "merely as a term of abuse applicable to matrices or equations". Mostly, however, it seems to mean something like what he was about to define, and the measures that he defined he called condition numbers. It was the year in which he left the National Physical Laboratory for a post in Manchester, where a computing machine was being built.

*Source: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (C)", MacTutor. MacTutor History of Mathematics, "Alan Mathison Turing".*
