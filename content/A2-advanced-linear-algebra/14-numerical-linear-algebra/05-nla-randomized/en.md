---
title: A Handful of Dice
form: 2
quote: "I have no opinion on soup. I have six sides."
by: "The die in Oliver's pocket"
---

In autumn Gilmirk had cooked two large pots of soup and filled a hundred jars from them. Into each jar went some ladles from the first pot and some from the second, just as it came. Now the jars stood on a shelf in the cabin, and he was to write a label. But what had been in the two pots? He had forgotten, and nothing is written on a jar that has no label.

One can weigh what is in a jar: so many parts of carrots, so many of peas, so many of onions, and forty things more. Each jar is a column of numbers, and a hundred jars are a table with a hundred columns. Gilmirk would rather not weigh a hundred times. But each column is a mixture of two only: the contents of pot 1 and the contents of pot 2. So the table has rank $2$, and the columns span a plane. Two good arrows in this plane would be enough to describe each jar with two numbers. Which two?

## Two jars are a bad idea

Alice wished to take two jars from the shelf and weigh them. If their columns are not multiples, they span the plane, this we know from Chapter 1. But Gilmirk remembered that towards the end of the cooking he had become lazy. Perhaps $99$ jars had come from the first pot alone, and only one from the second. Then two jars taken by chance find the odd one with the probability $\frac2{100}$. In all other cases one knows one pot and believes that there is no other.

One would need a sample in which every jar has a say. So one takes a large bowl, and from every jar a little. How much? Oliver pulled the dice out of his pocket. For each jar he threw one, and as many spoons went into the bowl.

![Figure 1. A bowl is a mixture of all jars. For each jar a die says how many spoons.](figs/01-en.svg)

To see what happens, they first took six jars, for which Gilmirk still knew the ladles. A ladle from the first pot has $1$ part carrots, $0$ peas and $2$ onions, a ladle from the second $0$, $1$ and $1$.

| Jar | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Ladles from pot 1 | 1 | 0 | 1 | 2 | 1 | 3 |
| Ladles from pot 2 | 0 | 1 | 1 | 1 | 2 | 1 |
| Dice for the first bowl | 4 | 3 | 2 | 1 | 1 | 1 |

In the bowl there is now $4\cdot1+2\cdot1+1\cdot2+1\cdot1+1\cdot3=12$ times the first pot and $3+2+1+2+1=9$ times the second. That makes $12$ parts carrots, $9$ peas and $2\cdot12+9=33$ onions. One bowl is one arrow. For a plane one needs a second.

## The same soup twice

Oliver threw again: $1,2,1,3,4,4$. He weighed the second bowl and became pale. It had $24$ parts carrots, $18$ peas and $66$ onions. That was the first bowl, exactly doubled! Two different throws, and one and the same soup.

Alice calculated how often this happens. There are $6^6=46\,656$ throws of six dice, and a little program can go through all pairs of them. Two bowls are multiples with a probability of about $0.007$, once in $144$ attempts. So it is rare, and it is possible, and today it was so. With the hundred jars of the lazy Gilmirk it would be still rarer, about three times in a thousand. Compare this with the two jars, which fail $98$ times in a hundred.

The remedy costs one more bowl. The third throw was $1,6,2,1,5,1$, and it gave $13$ times the first pot and $20$ times the second, so $13$, $20$ and $46$ parts. This is no multiple of the first bowl. Now they had two arrows in the plane, and with them they had the plane.

What does one do with it? Alice looked for a rule that holds in both bowls: onions $=a\cdot$ carrots $+\,b\cdot$ peas.

$$12a+9b=33,\qquad13a+20b=46.$$

The only solution is $a=2$, $b=1$. So in each mixture of the two bowls the onions are twice the carrots plus once the peas. If the bowls span the plane, this holds for each jar on the shelf. Then it is enough to weigh the carrots and the peas in a jar, and the onions follow. These are its two numbers.

What was in the two pots the plane does not tell. Many other pairs of arrows span the same plane, and each of them could have been the pots. But for the labels nobody needs to know it.

![Figure 2. What each bowl has from the two pots. The first and the second bowl lie on one line through 0, the third does not.](figs/02-en.svg)

Dice have only six faces, and this is why such coincidences exist. In earnest one takes **normal numbers**, chance numbers from the bell curve: each number is possible, those near $0$ are the most frequent, and no single value has a probability greater than $0$. Half of them are negative. Nobody can put $-0.7$ spoons into a bowl, but on paper one can take $0.7$ times a column away. So from now on the bowls are mixtures of columns on paper. If the first bowl is done, the second one is a multiple of it only if its numbers lie exactly on one line in the plane. A line has no area, and the probability of hitting it is $0$. In this way one sees in general: if the table has rank $k$, then $k$ bowls with normal numbers span the space of all columns, with probability $1$.

::: {.verse}
**The Soup of Chance**

| A spoon from here, three spoons from there,
|     As many as they say.
| I do not taste, I do not choose,
|     The dice decide today.
|
| One bowl will only give a line,
|     Two bowls will give a plane.
| And if the two should taste the same,
|     I throw the dice again.
:::

## Who can lay a trap for the dice?

Professor Abel, who had been tasting, objected. The probability of what? The jars do not stand there by chance. Somebody had filled them, and perhaps with malice.

Just so, said Gilmirk. But whoever wants to lay a trap must fill the jars first, and the dice fall afterwards. For the rule "take jar $1$ and jar $2$" there is a shelf on which it always fails. For the dice there is none. On each shelf, whatever somebody has prepared, they fail seldom. The chance is in the method, and not in the jars.

But seldom is not never. The answer is right with high probability, and the dice promise no more. So one must be able to check it.

## The bowl that only checks

Here is how. The rule says: onions are twice the carrots and once the peas. Oliver mixed one more bowl, which had not been used to find the rule. His dice were $3,6,1,4,2,5$, and the bowl had $29$ parts carrots, $20$ peas and $78$ onions. And $2\cdot29+20=78$. Nothing is left over.

Why does one bowl say something about all jars? Suppose the rule were wrong for some jar, say by $m\ne0$ with each spoon from it. Hold the dice of all other jars fixed. Each face of this one die changes the error of the bowl by another multiple of $m$. So at most one face of the six can make the error exactly $0$. The false rule passes the test with a probability of at most $\frac16$, whatever is in the other jars. With five such bowls this is at most $\left(\frac16\right)^5=\frac1{7776}$. With normal numbers a single bowl is enough, with probability $1$, if one calculates exactly.

![Figure 3. One jar does not obey the rule. All other dice are fixed, and this one goes through its six faces. At most one of them hides the fault.](figs/03-en.svg)

| What one takes | It can fail | A test bowl of the same kind notices it |
|---|---|---|
| Jar $1$ and jar $2$ | On some shelves always | With dice, with probability at least $\frac56$ |
| Two bowls with dice | On each shelf seldom | With probability at least $\frac56$ |
| Two bowls with normal numbers | With probability $0$ | With probability $1$ |

If the test fails, one throws again. For the jars this is no help: jar $1$ and jar $2$ are the same tomorrow.

For a table with any number of rows the test looks like this. From the bowls one makes, as in the last tale, arrows $\mathbf q_1,\dots,\mathbf q_\ell$ of length $1$ at right angles, and puts them as columns into $Q$. Then $QQ^{\mathsf T}$ takes each column to its shadow in their space. One mixes a new bowl $\mathbf y$ and looks at the rest, $\mathbf y-QQ^{\mathsf T}\mathbf y$. If it is large, something is missing, and one adds the new bowl to the others.

![Figure 4. The test for any table. What stands out of the space of the old bowls is the rest.](figs/04-en.svg)

## Dust in the jars

Real jars are not as clean as that. The ladle dripped, dust fell in, and the scale rounds. Strictly speaking, the table then has the full rank, and two arrows are no longer enough. How near can one come? The singular values $\sigma_1\ge\sigma_2\ge\cdots$ of a table say how much it stretches in its best directions. Chapter 13 of A1 showed: if one may keep only $k$ arrows, the best choice leaves an error of $\sigma_{k+1}$, the first singular value that one has lost. But to find this best choice, one must work through the whole table. Chance gets near to it for much less, if one allows it a few bowls more than $k$.

Alice took a large table with singular values that fall slowly, each $0.85$ of the one before. She wanted $k=10$ arrows. For each number of extra bowls she took normal numbers twenty times and wrote down the mean of the error, with $\sigma_{11}$ as the unit.

| Extra bowls | Mean error | With one more pass | The best that so many arrows can do |
|---:|---:|---:|---:|
| 0 | 2.27 | 1.25 | 1 |
| 2 | 1.68 | 0.92 | 0.72 |
| 5 | 1.28 | 0.54 | 0.44 |
| 10 | 0.66 | 0.25 | 0.20 |

![Figure 5. The mean error of the bowls. The unit is the smallest error that ten arrows can have.](figs/05-en.svg)

With no extra bowl the error is a little more than twice the best one. With ten extra bowls it is smaller than $1$, but then twenty arrows are compared with the best ten; the best twenty would reach $0.20$. Halko, Martinsson and Tropp proved how large the mean error can be at most. For $k=10$ and ten extra bowls their bound for this table is $4.4\,\sigma_{11}$, so Alice was well below it. We take their formula on trust; it stands below in the box.

The column with one more pass uses the power method. One sends the bowls back and through the table once more, so one mixes with $AA^{\mathsf T}A$ in place of $A$. This reads the whole table twice more. Its singular values are $\sigma_j^3$, so the small ones become much smaller beside the large ones, and the dust has hardly a say in the bowls.

By evening there was a label on all hundred jars: carrots, peas and a good many onions. The newspaper of Professor Abel had been read to the last page. Then the bell rang, and in the shaft the rope began to move. The lift was on its way up, and this time it was not full of wheels and screws. There was room in it for two children and a professor. What is left of all this if one goes up?

## The road so far

![Figure 6. The way of the tale. The upper row finds the arrows, the lower row makes sure of them.](figs/06-en.svg)

Whoever picks two jars can be deceived by the shelf. Whoever mixes all jars by chance cannot, except in rare cases that depend on the dice alone. A new bowl shows whether one of these cases has happened. And if the jars are only nearly a plane, some extra bowls bring the error close to the best one.

::: {.verse}
**Before You Trust the Dice**

| The dice were thrown, the work was small,
|     The answer looks all right.
| Now mix a bowl it never saw
|     And hold it to the light.
|
| If something in that bowl is left
|     That yours cannot supply,
| Then put it with the ones you have
|     And give it one more try.
:::

## The mathematical secret

> **Exact rank.** Let $A$ be an $m\times n$ matrix of rank $k$, and let $\Omega$ be an $n\times k$ matrix whose entries are independent normal numbers. Then with probability $1$ the columns of $A\Omega$ span the column space of $A$.
>
> **Nearly rank $k$.** Take $k+p$ columns in $\Omega$, with $p\ge2$ extra ones, and let the columns of $Q$ be an orthonormal basis of the span of $A\Omega$. Then the mean of the error $\lVert A-QQ^{\mathsf T}A\rVert$ is at most
>
> $$\Bigl(1+\sqrt{\tfrac k{p-1}}\Bigr)\sigma_{k+1}+\frac{e\sqrt{k+p}}p\Bigl(\sum_{j>k}\sigma_j^2\Bigr)^{1/2}.$$
>
> **The test.** If $QQ^{\mathsf T}A\ne A$, and $\boldsymbol\omega$ is a new column of independent normal numbers, then $A\boldsymbol\omega-QQ^{\mathsf T}A\boldsymbol\omega\ne\mathbf 0$ with probability $1$.

Each column of $\Omega$ (read "omega") is the list of numbers for one bowl, so $A\Omega$ holds the bowls. The error is the largest factor by which $A-QQ^{\mathsf T}A$ stretches an arrow. The letter $e$ is the number $2.718\ldots$ The first statement has nothing to do with a good or bad $A$: the probability comes from $\Omega$ only. It does not say that the result is certain. In practice one calculates with rounding, so one asks whether the rest in the test is small, and one makes the test several times.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $A\Omega$ | A spoonful from each jar | To hear every column at once |
| Probability $1$ | A point that should hit a line | To know that $k$ bowls are enough |
| Chance in the method | The dice fall after the jars are filled | No shelf can be a trap |
| Test with a new $\boldsymbol\omega$ | The bowl that only checks | To trust the answer for a reason |
| Extra bowls | Ten more for the dust | To come near to $\sigma_{k+1}$ |

This is how one makes large tables small: a million pictures, or the temperatures of fifty years, or who has bought what. One reads the whole table only a few times.

## Think about it

1. A table has $10^6$ rows, $10^4$ columns and the rank $30$. How many bowls with normal numbers does one need? How many numbers does one store for the bowls, compared with the whole table?
2. Somebody throws one die once and takes this number for all jars, and for the second bowl he does the same again. What goes wrong?
3. Four test bowls with dice leave nothing over. Your friend says: "So the rule is proved." What do you answer, and with which number?

::: {.answers}
**Answers.** 1. Thirty are enough with probability $1$. They have $30\cdot10^6$ numbers in place of $10^{10}$, that is $0.3$ per cent. 2. Both bowls contain the same number of spoons from each jar, so both are multiples of the sum of all columns. They always lie on one line. Each jar in each bowl needs its own throw. 3. It is not proved. But a false rule would pass four test bowls with a probability of at most $\left(\frac16\right)^4=\frac1{1296}$. If that is not enough for him, he may mix a fifth one.
:::

## History notes

**Chance has a bad name.** In their work of 2011 Nathan Halko, Per-Gunnar Martinsson and Joel Tropp write that many people who calculate see chance as "a desperate and final resort". The old Monte Carlo methods, they say, give results of low accuracy, and with no certificate of success. The methods of this tale are different. Here one can choose the probability of failure, for example less than $10^{-15}$, and it costs little more.

*Source: N. Halko, P.-G. Martinsson and J. A. Tropp, Finding structure with randomness, SIAM Review 53 (2011), arXiv 0909.4061.*

**An early one.** The same authors think that the first method for large tables that depends on chance was probably the one of Dixon, for estimating norms and condition numbers. John von Neumann and Herman Goldstine had used chance before him, but for another purpose: as a model for the rounding errors of a machine.

*Source: N. Halko, P.-G. Martinsson and J. A. Tropp, Finding structure with randomness, SIAM Review 53 (2011), arXiv 0909.4061.*
