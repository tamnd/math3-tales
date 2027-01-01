---
title: Circles in the Chalk
form: 2
quote: "I was what they were betting for. Nobody asked which side I was on."
by: "A cheese sandwich"
---

The sandwich was Dunmirra's own. She is the forewoman of the Dark Works, deep under the Valley of Engines, and she had laid her lunch on the table as a stake. She bet that she could say where the three eigenvalues of a plate were before Oliver had them, with a piece of chalk, a piece of string and no calculation worth the name.

Oliver likes to be first, so he was already sharpening his pencil. Alice, who likes to know why, sat down on the floor, because that is where the chalk was going. Old Professor Abel was made the judge. He held the watch and was not allowed to help.

## Three circles in half a minute

A plate is a matrix. It takes a push, which is here a list of three numbers, and answers with another one. An eigenvalue of the plate is a number $\lambda$ for which some push $\mathbf v$, not the vector 0, comes back as $\lambda$ times itself: $A\mathbf v=\lambda\mathbf v$. In the long run the eigenvalues decide how the plate behaves, and that is why people want them.

$$A=\begin{pmatrix}10&1&1\\1&5&1\\0&1&1\end{pmatrix}$$

Oliver began as one learns it. The eigenvalues are the numbers $t$ with $\det(tI-A)=0$, and after one page he had this equation:

$$p(t)=t^3-16t^2+63t-40=0$$

Dunmirra had meanwhile drawn a long line on the floor, with a mark for each whole number. She took the rows one after the other. The number on the diagonal told her where to put her finger. The other numbers of the row, added without their signs, told her how long to make the string. Then she drew a circle and went on to the next row.

| Row | Centre | String | Reaches on the line |
|---|---:|---|---|
| $10$, $1$, $1$ | 10 | $1+1=2$ | from 8 to 12 |
| $1$, $5$, $1$ | 5 | $1+1=2$ | from 3 to 7 |
| $0$, $1$, $1$ | 1 | $0+1=1$ | from 0 to 2 |

![Figure 1. One circle for each row. The dot is the number on the diagonal, and the thick line is the string.](figs/01-en.svg)

After half a minute she stood up and wiped her hands. The eigenvalues, she said, are in there, one in each.

Oliver thought this was a guess with a round shape. He had the equation, so he could test it without solving it. He put in the ends of the circles and got $p(0)=-40$ and $p(2)=30$, then $p(3)=32$ and $p(7)=-40$, then $p(8)=-48$ and $p(12)=140$. In each circle the sign changes between one end and the other. So in each circle the curve goes through $0$, and there is an eigenvalue. Three circles, three eigenvalues, and a polynomial of degree $3$ has no more.

## The loudest voice in the push

Why does it work? Alice asked for one eigenvalue in full, and Oliver found one by trial: $p(5)=125-400+315-40=0$. A push that belongs to it is $(-1,4,1)$, since the plate turns it into $(-5,20,5)$.

Think of each entry of the push as a voice, and of its size as the loudness. The loudest voice here is the $4$, and it stands in place 2. So read row 2 of the equation $A\mathbf v=5\mathbf v$:

$$1\cdot(-1)+5\cdot4+1\cdot1=5\cdot4$$

The $4$ is multiplied by the diagonal entry. The other two voices may add something, but each is at most as loud as $4$, and they are multiplied by $1$ and $1$. So together they can push the result away from $5\cdot4$ by at most $(1+1)\cdot4$. Divide by the $4$: the eigenvalue is away from the diagonal entry by at most $2$. Here the two voices even cancel each other.

Nothing in this depends on the numbers. Take any eigenvalue $\lambda$ with a push $\mathbf v$, and let $v_i$ be the loudest voice. Row $i$ says

$$(\lambda-a_{ii})\,v_i=\text{the sum of all }a_{ij}v_j\text{ with }j\ne i$$

On the right no $v_j$ is larger in size than $v_i$. So the right side is at most $R_i\lvert v_i\rvert$, where $R_i$ is the sum of the sizes of the other numbers in the row. Divide by $\lvert v_i\rvert$, which is not $0$, and there stands $\lvert\lambda-a_{ii}\rvert\le R_i$. This is the circle with everything inside it, the **Gershgorin disc** of row $i$. Each eigenvalue lies in at least one of the discs.

![Figure 2. Row 2 for the push (-1, 4, 1). The bar of 4 is the longest, so the other two cannot move the result by more than 2 times 4.](figs/02-en.svg)

## A circle with nobody in it

But Dunmirra had said "one in each", and that is more than we have proved. Every eigenvalue has a disc. Does every disc have an eigenvalue? Oliver, who was losing, looked for a plate that says no, and found one:

$$\begin{pmatrix}1&-1\\2&-1\end{pmatrix}\qquad\det(tI-A)=t^2+1$$

No real number solves $t^2+1=0$. The eigenvalues are the complex numbers $i$ and $-i$. This is also the reason why one draws circles and not only pieces of a line: a complex number $a+bi$ is a point of the plane, $a$ to the right and $b$ up, and $\lvert\lambda-a_{ii}\rvert$ is the distance between two points.

Now the discs. The first has the centre $1$ and the radius $1$, the second the centre $-1$ and the radius $2$. From $1$ to $i$ the distance is $\sqrt2$, which is more than $1$. So neither $i$ nor $-i$ is in the first disc. It is empty, and the second one holds both.

![Figure 3. Two discs that overlap. Both eigenvalues are in the large one, and the small one is empty.](figs/03-en.svg)

The judge now had to say when "one in each" is right. He asked everybody to imagine that the numbers off the diagonal are turned up slowly, like the flame of a lamp. At $0$ there is only the diagonal, the eigenvalues are the centres themselves, and each disc is a point. Then the discs grow, and the eigenvalues begin to walk. They walk without a jump, which we take on trust here: the roots of a polynomial change without a jump if its coefficients do. At each moment every eigenvalue must be in some disc. If a disc stays apart from all others up to the end, its eigenvalue cannot get out, because it would have to cross a gap where no disc is. And no other can get in.

![Figure 4. The numbers off the diagonal at 0, at one half and at full strength. The discs grow, and each eigenvalue (orange) stays in its own.](figs/04-en.svg)

The same holds for a group: if $k$ discs together touch none of the others, there are exactly $k$ eigenvalues in the group. Which disc of the group holds how many, the rule does not say. For the plate of the bet the three discs are apart, so Dunmirra was right, for this plate.

## Shorter strings

One string can be made shorter for nothing. A plate and the plate with rows and columns exchanged have the same eigenvalues, so one may also go down the columns. The first column has only $1+0$ beside the $10$. Its disc reaches from $9$ to $11$. The other two columns have $1+1=2$ beside the $5$ and $1+1=2$ beside the $1$, so their discs end at $7$ and at $3$. The disc of $10$ stands apart, and the largest eigenvalue is in there.

There is a second way. Let the third dial count in pairs, so that the push $(x,y,z)$ is written as $(x,y,w)$ with $w=\frac z2$. Row 3 gave $y+z$. In pairs this is half as much, and $z$ is $2w$, so the third dial now shows $\frac12(y+2w)=\frac12y+w$. Row 1 gave $10x+y+z$, and this is now $10x+y+2w$. The machine is the same and so are its eigenvalues, but the plate reads

$$\begin{pmatrix}10&1&2\\1&5&2\\0&\frac12&1\end{pmatrix}$$

A larger unit makes the string of its own row shorter and the strings of the other rows longer. The third row has a string of $\frac12$ now. The other two have grown, with $3$ each, and reach from $7$ to $13$ and from $2$ to $8$. They overlap, but the third disc stands alone. So the smallest eigenvalue lies between $0.5$ and $1.5$.

This answers a question that matters in every workshop: does the plate have an inverse? It has none exactly if it turns some push into the vector 0, that is, if $0$ is an eigenvalue. In the first drawing the number $0$ was on the edge of a circle, and one could not say. Now it is outside of all discs, so the inverse exists. If in each row the diagonal entry is larger in size than all others together, $0$ is always outside. Such a plate is called **strictly diagonally dominant**, and it has an inverse.

![Figure 5. The discs after the change of unit. Two have grown, the third is small, and 0 is outside of all.](figs/05-en.svg)

For three rows this is a game. But take a thousand rooms in a row. Each dial shows three times the push of its own room, less the pushes of the rooms next door. The plate has $3$ at each place on the diagonal, $-1$ beside it for each neighbour, and $0$ elsewhere. Nobody wants the polynomial of degree $1000$. Yet all discs have the centre $3$ and at most the radius $2$, so no eigenvalue is more than $2$ away from $3$, and the plate has an inverse.

## The grain

Oliver had his three numbers in the end: $5$ and, from the rest $t^2-11t+8=0$, about $0.78$ and $10.22$. The judge gave the sandwich to Dunmirra. But it had been lying beside the chalk all the time, and now it was white. A little dust does no harm, said Oliver, who was hungry, and he offered to eat it all the same.

Dunmirra led him to a small plate by the door. It is a stair with three steps. What is on the third dial goes to the second, what is on the second goes to the first, and what is on the first is gone. After three beats nothing is left, and all three eigenvalues are $0$. Then she blew a grain of chalk into the lower left corner, where a $0$ had been. It weighed a thousandth:

$$\begin{pmatrix}0&1&0\\0&0&1\\\frac1{1000}&0&0\end{pmatrix}$$

What do the eigenvalues do? One would say that they move by a thousandth or so. Try the push $(1,\frac1{10},\frac1{100})$. Each dial takes what the next one has, and the third takes a thousandth of the first. The answer is $(\frac1{10},\frac1{100},\frac1{1000})$. This is exactly a tenth of the push. So $\frac1{10}$ is an eigenvalue now. The dust has moved it by a hundred times its own weight.

And the other two? In three beats a number travels through all three dials and passes the grain once. So three beats multiply every push by $\frac1{1000}$, and each eigenvalue has $\lambda^3=\frac1{1000}$. In fact the characteristic polynomial is $t^3-\frac1{1000}$. It has three complex roots. All have the size $\frac1{10}$, and they stand at equal distances on a circle.

![Figure 6. The three eigenvalues were all at 0. A grain of 0.001 moves them out to the circle with radius 0.1. The arrows show the way. The tiny dark dot in the middle is as large as the grain.](figs/06-en.svg)

| Dust in the corner | Size of the eigenvalues | How many times the dust |
|---:|---:|---:|
| $10^{-3}$ | $10^{-1}$ | 100 |
| $10^{-6}$ | $10^{-2}$ | 10 000 |
| $10^{-9}$ | $10^{-3}$ | 1 000 000 |

Is every plate so nervous? If a plate has only its diagonal and dust falls on it, the discs answer at once: each centre moves by the dust on it, each radius is the dust beside it, and no eigenvalue moves further than the largest row sum of the dust. Now let a plate $A$ have a full set of eigenvectors, so that they can serve as coordinates. Write them as the columns of a plate $V$. This is a change of unit again, only with new directions as well. In these coordinates $A$ has only its diagonal, as in the case just now. The dust $E$ is written as $V^{-1}EV$, and its size is at most $\lVert V^{-1}\rVert\,\lVert E\rVert\,\lVert V\rVert$, where the double bars mean the largest row sum. So every new eigenvalue is at most this far from an old one:

$$\kappa(V)\,\lVert E\rVert\qquad\text{with}\quad\kappa(V)=\lVert V\rVert\,\lVert V^{-1}\rVert$$

This is the **theorem of Bauer and Fike**. The factor $\kappa(V)$ is the condition number of tale 13.3, taken for the eigenvectors. An example: the plate with the rows $1$, $1$ and $0$, $1.1$ has the eigenvalues $1$ and $1.1$, with the eigenvectors $(1,0)$ and $(1,\frac1{10})$. So

$$V=\begin{pmatrix}1&1\\0&\frac1{10}\end{pmatrix}\qquad V^{-1}=\begin{pmatrix}1&-10\\0&10\end{pmatrix}\qquad\kappa(V)=2\cdot11=22$$

A grain of $0.001$ moves no eigenvalue by more than $0.022$. In the lower left corner it moves both by about $0.009$. The more nearly the eigenvectors point in one direction, the larger $\kappa(V)$ becomes. The stair does not have three of them. All its eigenvectors lie on one line, there is no $V$, and the theorem promises nothing.

## The road so far

![Figure 7. From a bet to a grain of chalk.](figs/07-en.svg)

::: {.verse}
**The Grain**

| A grain of chalk came down to rest
|     Upon a stair of three.
| "A thousandth part," it said, "at best.
|     Who would take note of me?"
|
| They struck the stair. An hour ago
|     Beat three had left it dumb.
| Now each third beat, though faint and low,
|     A thousandth part will come.
:::

Oliver looked at the white sandwich and decided that he was not hungry. Alice was thinking of the thousand rooms. Somebody has to dust them, and nobody can do it perfectly. Is there a kind of plate whose eigenvalues no dust can move further than its own weight?

## The mathematical secret

> **Gershgorin.** Let $A$ be a complex $n\times n$ matrix and $R_i=\sum_{j\ne i}\lvert a_{ij}\rvert$. Each eigenvalue lies in at least one of the discs $\lvert z-a_{ii}\rvert\le R_i$.
>
> **Counting.** If $k$ of the discs together meet none of the other $n-k$, they hold exactly $k$ eigenvalues, counted with multiplicity.
>
> **Dominance.** If $\lvert a_{ii}\rvert>R_i$ for every $i$, then $A$ has an inverse.
>
> **Bauer and Fike.** Let $A=V\Lambda V^{-1}$ with a diagonal $\Lambda$. For each eigenvalue $\mu$ of $A+E$ there is an eigenvalue $\lambda$ of $A$ with $\lvert\mu-\lambda\rvert\le\kappa(V)\lVert E\rVert$.
>
> **A stair.** For the Jordan block of size $n$ for $0$, with $\varepsilon\ne0$ in the lower left corner, all $n$ eigenvalues have the size $\lvert\varepsilon\rvert^{1/n}$.

How to read the signs: $a_{ij}$ is the number in row $i$ and column $j$, and $\sum_{j\ne i}$ adds over all places of the row but the diagonal. A disc is the circle with its inside. With multiplicity means that a double root of the characteristic polynomial counts as two. $\Lambda$ is a plate with the eigenvalues on the diagonal and $0$ elsewhere. The size in Bauer and Fike is the largest row sum, as in the story. It may also be the largest column sum or the norm that belongs to the length.

The discs hold for the columns too, because $A$ and its transpose have the same characteristic polynomial. A real matrix may have complex eigenvalues, and they are in the discs as well.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Gershgorin disc | A finger on the diagonal, a string as long as the rest | See where the eigenvalues are, without a polynomial |
| The proof | The loudest voice in the push | Know why no eigenvalue escapes |
| Separate discs | Islands that nobody can leave | Count eigenvalues |
| Dominant diagonal | 0 lies outside | Know that there is an inverse |
| Dust on a stair | A thousandth becomes a tenth | Do not trust equal eigenvalues without eigenvectors |
| Bauer and Fike | The condition number of the eigenvectors | Know how far dust can move them |

## Think about it

1. Draw the discs of the plate with the rows $4$, $1$, $0$ and $1$, $0$, $1$ and $0$, $1$, $-4$. How many eigenvalues does each hold?
2. Does the plate with the rows $3$, $1$, $1$ and $1$, $-4$, $2$ and $0$, $1$, $2$ have an inverse? Do not calculate the determinant.
3. A stair with two steps has the rows $0$, $1$ and $0$, $0$. What are the eigenvalues if $\frac1{10\,000}$ falls into the lower left corner?

::: {.answers}
**Answers.** 1. The centres are $4$, $0$, $-4$ and the radii $1$, $2$, $1$. The discs reach from $3$ to $5$, from $-2$ to $2$ and from $-5$ to $-3$. They are apart, so each holds one. 2. Yes. The rest of the rows gives $2$, $3$ and $1$, and the diagonal has the sizes $3$, $4$ and $2$. It wins in each row, so $0$ is outside of all discs. 3. Two beats multiply each push by $\frac1{10\,000}$, so $\lambda^2=\frac1{10\,000}$, and the eigenvalues are $\frac1{100}$ and $-\frac1{100}$.
:::

## History notes

**Circles in German.** Semyon Gershgorin worked in Leningrad on elasticity, vibrations and mechanisms. His papers of 1925 and 1926 were in Russian, but the one with the circles came out in 1931 in German, as "Über die Abgrenzung der Eigenwerte einer Matrix". Ludwig Elsner thinks it safe to guess that this is one of the reasons why Olga Taussky-Todd and Alfred Brauer studied it and made it known in the West in the 1940s. Gershgorin did not live to see it. He died in 1933, at the age of 31.

*Source: J. J. O'Connor and E. F. Robertson, "Semyon Aranovich Gershgorin", MacTutor History of Mathematics, University of St Andrews.*

**Rods that multiply.** Gershgorin knew complex numbers from the workshop as well. In a paper of 1926 he described linkages, mechanisms of joined rods, which add, subtract, multiply and divide complex numbers. Others form the square and the cube of a number. These could also serve to find square roots and cube roots.

*Source: J. J. O'Connor and E. F. Robertson, "Semyon Aranovich Gershgorin", MacTutor History of Mathematics, University of St Andrews.*
