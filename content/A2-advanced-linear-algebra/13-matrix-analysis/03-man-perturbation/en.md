---
title: Two Rods That Are Almost One
form: 2
quote: "I weigh next to nothing. Ask anybody."
by: "A moth, on the needle of a dial"
---

The night book of the Dark Works has a column for remarks, and it had been empty for so long that people used it for shopping lists. Alice, who likes to know why, and Oliver, who likes to be first, were allowed to read it by daylight. Under the Valley of Engines that means by the good lamp.

The book is there because of two handles. At night the watchman turns them, each so many times, and goes home before the others come. In the morning somebody must know how many times each was turned. But nobody can see that. One sees only two dials. Dunmirra, the forewoman, knows the machine by ear and had no need of the book. She gave it to old Professor Abel, who gave it to Oliver, because Oliver had already put out his hand.

## Two dials and two handles

Each dial hangs on a rod, and each rod is a fork: its two arms reach down to both handles. If the first handle got $x$ turns and the second $y$ turns, the dials show this:

$$\begin{gathered}\text{first dial}=x+y\\ \text{second dial}=x+1.01\,y\end{gathered}\qquad A=\begin{pmatrix}1&1\\1&1.01\end{pmatrix}$$

![Figure 1. Two handles, two rods, two dials. Each rod is a fork with two arms, one for each handle. The two rods do almost the same.](figs/01-en.svg)

In the night book stood $2$ and $2$. Oliver subtracted. The dials do not differ, so $0.01\,y=0$ and $y=0$. The first handle got two turns, the second none. He put the answer in to make sure: $2+0=2$, and $2+0=2$. It was perfect.

Now the watchman came back for his cap and said that last night he had given each handle one turn. Then the dials must show $2$ and $2.01$. They looked at the second dial with the lamp. On the needle sat a moth, asleep, and held it down by one hundredth.

## A moth that weighs one turn

A mistake of $0.01$ in a reading does not sound like much. One expects a mistake of about the same kind in the answer, perhaps $1.01$ in place of $1$. Oliver expected it too. But the true answer is $(1,1)$, and he had found $(2,0)$. Alice made a table of what one would conclude from other readings.

| First dial | Second dial | Turns $x$ | Turns $y$ |
|---:|---:|---:|---:|
| 2 | 2 | 2 | 0 |
| 2 | 2.005 | 1.5 | 0.5 |
| 2 | 2.01 | 1 | 1 |
| 2 | 2.02 | 0 | 2 |

The arithmetic is without fault in each row. The reason lies in the rods. Both do nearly the same, so only the small difference between the dials tells the two handles apart. This difference is $0.01\,y$, and to find $y$ one has to multiply it by $100$. The mistake in the difference is multiplied along with it. The watchman wrote into the empty column: "One moth. Weight: one turn."

Compare this with a machine in the next room, whose second dial shows $x-y$. There the dials show $2$ and $0$ for the turns $(1,1)$. If the same moth makes $-0.01$ of the $0$, one finds $x=\frac{2-0.01}2=0.995$ and $y=\frac{2+0.01}2=1.005$. The mistake has not grown.

![Figure 2. Each dial gives a line, and the answer is the point where the two lines cross. Here the hundredth is drawn as 0.3, in the rod and in the moth, because nobody could tell the true lines apart. The dashed line is the second dial with the moth. Left, its crossing runs from (1, 1) to (2, 0). Right, it hardly moves.](figs/02-en.svg)

## A number that warns in advance

Can one know this before the moth comes? Then we need one number for "how much can a mistake grow". Let us measure pushes and readings by their larger entry, without its sign. The size of a plate is then its largest row sum, as in tale 13.1, and it says how many times larger an answer can be than the push.

Call the turns $\mathbf x$ and the readings $\mathbf b$, so $A\mathbf x=\mathbf b$. To go back from the readings to the turns one needs the inverse:

$$A^{-1}=\begin{pmatrix}101&-100\\-100&100\end{pmatrix}$$

Here the hundreds can be seen. If the readings are wrong by $\mathbf e$, the turns are wrong by $A^{-1}\mathbf e$. So the mistake in the turns is at most $\lVert A^{-1}\rVert=101+100=201$ times as large as the mistake in the readings.

But a mistake of $1$ is bad for two turns and harmless for a million. What counts is the size of the mistake compared with the size of the thing. So we need two lines. The first is the one we have just found, and the second says the same about $\mathbf b=A\mathbf x$:

$$\begin{gathered}\text{mistake in }\mathbf x\le\lVert A^{-1}\rVert\cdot\text{mistake in }\mathbf b\\ \text{size of }\mathbf b\le\lVert A\rVert\cdot\text{size of }\mathbf x\end{gathered}$$

Multiply the two left sides and the two right sides. Then divide by the size of $\mathbf x$ and by the size of $\mathbf b$:

$$\frac{\text{mistake in }\mathbf x}{\text{size of }\mathbf x}\le\lVert A\rVert\,\lVert A^{-1}\rVert\cdot\frac{\text{mistake in }\mathbf b}{\text{size of }\mathbf b}$$

The factor in front is the **condition number** of the plate, written $\kappa(A)$ with the Greek letter kappa. It is a bound for the factor by which a relative mistake can grow, and a plate with a large $\kappa$ is called **ill-conditioned**. For the two rods it is $2.01\cdot201=404.01$. The moth made a relative mistake of $\frac{0.01}{2.01}$, about half a hundredth. Times $404.01$ this is $2.01$, so the bound allows a mistake of $201$ percent. The real one was $100$ percent, because $1$ had become $2$. For the machine next door $\kappa=2\cdot1=2$, and half a hundredth can become one hundredth at most.

No plate has a condition number below $1$. The plate and its inverse together do nothing, and to do nothing has the size $1$, so $1=\lVert AA^{-1}\rVert\le\lVert A\rVert\,\lVert A^{-1}\rVert$.

## The wrong alarm

Oliver had seen the $0.01$ before anybody else. The determinant of the two rods is $1\cdot1.01-1\cdot1=0.01$. A plate with the determinant $0$ has no inverse, so a determinant near $0$ must be the warning. He wanted to paint it on the door.

Alice asked him to try two other plates first.

| Plate, by rows | Determinant | Condition number |
|---|---:|---:|
| $1$, $1$ and $1$, $1.01$ | 0.01 | 404.01 |
| the same, all entries times $100$ | 100 | 404.01 |
| $0.01$, $0$ and $0$, $0.01$ | 0.0001 | 1 |
| $1$, $1$ and $1$, $-1$ | $-2$ | 2 |

The third plate makes everything a hundred times smaller, turns and mistakes alike, and nothing is harder to read than before. Yet its determinant is the nearest to $0$. The second plate is the first one written in hundredths, and the danger is exactly the same. The determinant depends on the unit. The condition number does not, because $A$ becomes a hundred times larger and $A^{-1}$ a hundred times smaller.

Oliver was right about one thing: an ill-conditioned plate is nearly a plate without inverse. The condition number says how nearly. Change the first column to $\frac{200}{201}$ and $\frac{202}{201}$. Then $\frac{200}{201}\cdot1.01=\frac{202}{201}\cdot1$, the determinant is $0$, and the inverse is gone. The change was $\frac1{201}$ in each row, about $0.005$.

A smaller change is not enough. For if a changed plate $A+E$ has no inverse, it turns some push $\mathbf v$ of size $1$ into the vector 0. Then $A\mathbf v=-E\mathbf v$ has at most the size $\lVert E\rVert$. But $\mathbf v$ is $A^{-1}$ applied to $A\mathbf v$, so $1\le201\cdot\lVert E\rVert$, and $\lVert E\rVert$ is at least $\frac1{201}$. Divide this distance by the size $2.01$ of the plate, and you get $\frac1{404.01}$, which is $1/\kappa(A)$. This is so for every plate with an inverse, and the reason stands below the box at the end.

![Figure 3. The pushes of size at most 1 fill the square. The crossed rods of the next room make a diamond of it. The two rods make a strip so thin that it looks like a line.](figs/03-en.svg)

## An answer that passes the test

Something was still on Oliver's mind. The dials ought to have shown $2$ and $2.01$. He put his wrong answer $(2,0)$ into the machine once more, and out came $2$ and $2$. That misses the true readings by one hundredth only. How can an answer that fits so well be so wrong?

What is missing when one puts an answer in is called the **residual**. Here it is $(0,\,0.01)$. It is small because the plate hardly notices the difference between the two answers. From $(1,1)$ to $(2,0)$ one goes by $(1,-1)$, and the plate turns $(1,-1)$ into $(0,-0.01)$. One turn more here and one turn less there: the dials almost keep still. So a small residual proves a small mistake only if the condition number is small too.

But the residual tells the truth about another question. Take the plate with the rows $1$, $1$ and $1.005$, $1.01$. For the readings $2$ and $2.01$ it has the exact answer $(2,0)$, because $1.005\cdot2=2.01$. So Oliver had given the right answer to a neighbour of the question, and the neighbour lives only $0.005$ away. How far one must move the plate at least, to make an answer exact, is called its **backward error**. It is the size of the residual divided by the size of the answer, here $\frac{0.01}2$.

![Figure 4. The plate of the two rods and two of its neighbours, with the changed entries in orange. One has no inverse, and for the other one the wrong answer is exact.](figs/04-en.svg)

This divides the blame fairly. If a method of calculation always gives the exact answer to a very near question, one cannot ask more of it. Everything else is the fault of the question, and $\kappa$ measures it.

## How many digits are left

An ordinary computer keeps about sixteen digits of a number. The first mistake sits in the last of them. A condition number of $1000$ can move it three places to the front, and $10^8$ can move it eight places. As a rule of thumb, one loses as many digits as $\kappa$ has zeros. The two rods, with $\kappa=404$, cost between two and three digits. With $\kappa=10^{16}$ none is left.

![Figure 5. Sixteen digits, and how many of them one can still trust for three condition numbers.](figs/05-en.svg)

For large plates one does not calculate the inverse for this, because that would cost more than the answer itself. There are methods that estimate the size of $A^{-1}$ from a few test pushes, and we take them on trust here.

And what does one do against a large $\kappa$? More digits help, or better readings. But the best remedy is another question. Nobody can forbid moths. So Dunmirra had the second dial taken off its rod and hung where it shows $x-y$. Since then a moth weighs half a hundredth of a turn, and the column for remarks has the shopping lists back.

## The road so far

![Figure 6. From a moth to a number that warns.](figs/06-en.svg)

::: {.verse}
**The Moth**

| A moth sat down to rest a wing
|     Upon a needle made of brass.
| She did not mean to do a thing
|     To anyone behind the glass.
|
| The needle dipped by half a hair.
|     The sum was done, and on the spot
| A handle that had turned with care
|     Was told in writing it had not.
:::

The moth was carried out in a glass and flew off, not aware of any guilt. Alice held on to one word. The moth had changed a reading. The plate itself they had changed only in thought. But a plate has numbers of its own, its eigenvalues, which decide how it sounds in the long run. If somebody leans against the plate, do the eigenvalues move as far as that?

## The mathematical secret

> **Condition number.** For a square matrix $A$ with an inverse and an operator norm, $\kappa(A)=\lVert A\rVert\,\lVert A^{-1}\rVert$. Always $\kappa(A)\ge1$.
>
> **Wrong readings and a wrong plate.** Let $A\mathbf x=\mathbf b\ne\mathbf 0$ and $(A+E)\mathbf y=\mathbf b+\mathbf e$, with $q=\kappa(A)\frac{\lVert E\rVert}{\lVert A\rVert}<1$. Then
> $$\frac{\lVert\mathbf y-\mathbf x\rVert}{\lVert\mathbf x\rVert}\le\frac{\kappa(A)}{1-q}\left(\frac{\lVert E\rVert}{\lVert A\rVert}+\frac{\lVert\mathbf e\rVert}{\lVert\mathbf b\rVert}\right)$$
>
> **Distance.** If $\lVert E\rVert<1/\lVert A^{-1}\rVert$, then $A+E$ has an inverse. There is an $E$ with $\lVert E\rVert=1/\lVert A^{-1}\rVert$ for which $A+E$ has none.
>
> **Residual.** For $\mathbf r=\mathbf b-A\mathbf y$ we have $\frac{\lVert\mathbf y-\mathbf x\rVert}{\lVert\mathbf x\rVert}\le\kappa(A)\frac{\lVert\mathbf r\rVert}{\lVert\mathbf b\rVert}$. For $\mathbf y\ne\mathbf 0$ the smallest $E$ with $(A+E)\mathbf y=\mathbf b$ has the norm $\lVert\mathbf r\rVert/\lVert\mathbf y\rVert$.

How to read the signs: $\mathbf x$ is the true answer, $\mathbf y$ the one that was found. $E$ is the change of the plate, $\mathbf e$ the change of the readings, and a fraction such as $\lVert E\rVert/\lVert A\rVert$ is a relative change. If the plate itself is right, then $E=0$ and $q=0$, and the formula is the one of the story.

Where the $1-q$ comes from: subtract the two equations, and $A(\mathbf y-\mathbf x)=\mathbf e-E\mathbf y$ is left. So $\lVert\mathbf y-\mathbf x\rVert\le\lVert A^{-1}\rVert\,(\lVert\mathbf e\rVert+\lVert E\rVert\,\lVert\mathbf y\rVert)$, and $\lVert\mathbf y\rVert$ is at most $\lVert\mathbf x\rVert+\lVert\mathbf y-\mathbf x\rVert$. Now $q\,\lVert\mathbf y-\mathbf x\rVert$ stands on the right. Bring it to the left, where $(1-q)\,\lVert\mathbf y-\mathbf x\rVert$ remains, and divide.

Where the smallest $E$ comes from, for the largest entry as the ruler: $E\mathbf y=\mathbf r$ demands $\lVert E\rVert\ge\lVert\mathbf r\rVert/\lVert\mathbf y\rVert$. If $y_j$ is the largest entry of $\mathbf y$, put $\mathbf r$ divided by $y_j$ into column $j$ of $E$ and $0$ everywhere else. This $E$ does it, with equality. The same trick gives the nearest plate without inverse. Take a push $\mathbf v$ of size $1$ for which $\mathbf y=A^{-1}\mathbf v$ is as large as possible, and make $E\mathbf y=-\mathbf v$ in this way. Then $(A+E)\mathbf y=\mathbf 0$. For other operator norms both are true as well, on trust here.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Condition number | A moth that weighs one turn | Know how much a relative mistake can grow |
| Two lines that almost agree | A crossing that slides away | See why the plate is bad |
| Determinant | A number that changes with the unit | No warning at all |
| Distance to a plate without inverse | One part in 404 | Another meaning of $\kappa$ |
| Residual | What is missing when one puts the answer in | Small is good only if $\kappa$ is small |
| Backward error | The right answer for a neighbour | Judge a method, not the question |

## Think about it

1. A plate has the rows $1$, $2$ and $2$, $3$, and its inverse has the rows $-3$, $2$ and $2$, $-1$. What is its condition number for the largest entry?
2. The readings on this plate are $3$ and $5$, and the answer is $(1,1)$. By how much can the answer change at most, compared with its size, if one reading is wrong by $0.01$? How much does it change if the second one is $5.01$?
3. Find a plate with the determinant $0.000001$ and the condition number $1$.

::: {.answers}
**Answers.** 1. The largest row sums are $5$ and $5$, so $\kappa=25$. 2. The relative mistake of the readings is $\frac{0.01}5=0.002$, so at most $25\cdot0.002=0.05$, and that is five hundredths. For the second reading $5.01$ the inverse gives the change $(0.02,\,-0.01)$, so two hundredths. 3. Take $0.001$ in both places on the diagonal and $0$ in the other two. The determinant is $0.001\cdot0.001$. The plate has the size $0.001$, its inverse has the size $1000$, and the product is $1$.
:::

## History notes

**A talk on a railway platform.** In the summer of 1944 Herman Goldstine met John von Neumann by chance on a railway platform in Aberdeen, Maryland, and told him about a computing machine that could do 333 multiplications in a second. In 1947 the two published "Numerical inverting of matrices of high order". They wished, they wrote, to determine the precision and stability of a long computation "with respect to the round off errors".

*Source: J. J. O'Connor and E. F. Robertson, "Herman Heine Goldstine", MacTutor History of Mathematics, University of St Andrews.*

**The man with the handle.** In the war James Wilkinson solved equations on a mechanical calculating machine that he worked by turning a handle. In May 1946 he became the assistant of Alan Turing at the National Physical Laboratory in London. In his later work with electronic computers he developed the analysis of backward errors, and in 1963 his book "Rounding Errors in Algebraic Processes" appeared.

*Source: J. J. O'Connor and E. F. Robertson, "James Hardy Wilkinson", MacTutor History of Mathematics, University of St Andrews.*
