---
title: Plus, Minus and No i
form: 2
quote: "I have changed completely. I now look north."
by: "A weathercock, to the press"
---

Oliver made a quarter turn on the spot, and a plus became a minus. The floor layer had just entered the plus in her book, in ink.

The new meter had come that morning. It belongs under a machine whose dials do not only go forwards and back, they also turn. So under each sole lie two small discs, and on each disc is a pointer. A pointer has a length and a direction, and in this way a disc holds a complex number: $1$ points to the right, $i$ points up, $-1$ points to the left. To multiply by $i$ is to turn by a quarter. The plate is

$$A=\begin{pmatrix}2&i\\-i&2\end{pmatrix},$$

and Oliver read it as he had read every plate of this chapter. Left number times entry times right number, four products, and add. With $(1,1)$ under both feet he got $2+i-i+2=4$. A plus! The floor layer dipped her pen. Then he turned round to tell Alice, and all his pointers turned with him. Now $(i,i)$ was under both feet, and the meter showed $-4$.

The floor layer crossed out the plus. Oliver turned on by another quarter, and it was a plus again. Before he was back where he had started, there was a hole in the page.

![Figure 1. Oliver turns, and the old rule turns the reading with him, twice as fast. After an eighth of a turn it shows 4i, after a quarter −4. One disc is drawn for all four under his soles, because they point the same way.](figs/01-en.svg)

It was even worse on the way. After an eighth of a turn the meter showed $4i$, and for that the book has no column at all.

Nothing is wrong with the floor. A bilinear meter that gets the factor $c$ under both feet takes it out twice, $B(c\mathbf v,c\mathbf v)=c^2\,B(\mathbf v,\mathbf v)$. For a real number $c$ this did no harm, for $c^2$ is never negative, and in the fourth tale all the counting of pluses rested on that. But $i^2=-1$. Over the complex numbers one can turn each plus into a minus, and the old rule is of no use for lengths and signs.

## A mirror for the left foot

Alice watched the pointers. When Oliver turns, the right one brings its angle into the product, and the left one brings the same angle once more. "One of them has to turn the other way," she said. Professor Abel lent her his shaving mirror.

She laid it along the line from left to right. What points up in the disc points down in the mirror. So $i$ becomes $-i$, and $3+i$ becomes $3-i$, and a real number stays as it is. This mirrored number is the **complex conjugate** $\overline z$, and in Chapter 8 it made lengths out of complex numbers: for $z=a+bi$ we have $\overline z\,z=a^2+b^2=|z|^2$, which is real and never negative. The new rule reads: first mirror the numbers on the left, then go on as before. For $\mathbf v=(1,i)$ the left foot therefore counts as $(1,-i)$, and the four products are

$$1\cdot2\cdot1+1\cdot i\cdot i+(-i)(-i)\cdot1+(-i)\cdot2\cdot i=2-1-1+2=2.$$

| Under both feet | Old rule | New rule |
|---|---:|---:|
| (1, 1) | 4 | 4 |
| (i, i) | -4 | 4 |
| (1 + i, 1 + i) | 8i | 8 |
| (1, i) | 0 | 2 |
| (1, -i) | 0 | 6 |

If both arrows now get the factor $c$, the reading gets $\overline c\,c=|c|^2$. Oliver turned like a top, and the hand stayed at $4$.

![Figure 2. Both feet have turned by 35°. In the mirror the left one has turned by 35° the other way, and in the product the two turns cancel. All arrows have the length 1.](figs/02-en.svg)

::: {.verse}
**The Mirror on the Left**

| I made a quarter turn for fun,
| And minus four was what I won.
| The floor had never left its place,
| And yet my plus had changed its face.
|
| But mirror what the left foot shows:
| It turns back as the right foot goes.
| The two turns meet, and both are gone,
| And four stays four as I turn on.
:::

## Where the i goes

In the last column of the table there is no $i$, though there are two of them in the plate. Where do they go? Put $(2,1+i)$ under both feet. The diagonal gives $2\cdot4+2\cdot2=12$, for $|1+i|^2=2$. The two products beside it are

$$2\cdot i\cdot(1+i)=-2+2i,\qquad(1-i)\cdot(-i)\cdot2=-2-2i.$$

Each is the mirror image of the other. Their sum is $-4$, the parts with $i$ cancel, and the meter shows $12-4=8$. This is no accident. The plate itself has mirror images on the two sides of its diagonal, $i$ and $-i$, and real numbers on the diagonal. So each product with an $i$ comes together with its mirror image.

![Figure 3. The two products beside the diagonal, drawn as arrows. One is the mirror image of the other, so their sum lies on the line of the real numbers.](figs/03-en.svg)

Now we can say what we have. A **Hermitian form** $H$ takes two arrows and gives a complex number. It is linear in the right place, and if the two arrows change places, the reading is mirrored: $H(\mathbf v,\mathbf u)=\overline{H(\mathbf u,\mathbf v)}$. It is named after Charles Hermite.

Two things follow at once. If both arrows are the same, the reading is its own mirror image, so $H(\mathbf v,\mathbf v)$ is real for each $\mathbf v$. And a factor on the left comes out mirrored, $H(c\,\mathbf u,\mathbf v)=\overline c\,H(\mathbf u,\mathbf v)$. So the form is no longer linear in the left place, and is called **conjugate linear** there. The inner products of Chapter 8 are the Hermitian forms that give a plus for every arrow except $\mathbf 0$.

And the question on the delivery note? One enters an $i$ in neither column. In the book stand only readings of an arrow with itself. An $i$ can appear only between two different arrows: here $(1,0)$ on the left and $(0,1)$ on the right give $i$, and if they change feet, they give $-i$.

Yet the $i$ is not lost to somebody who knows only the book. Put $(1,1)$, $(i,1)$, $(-1,1)$ and $(-i,1)$ under both feet. The readings are $4$, $6$, $4$ and $2$, all real. Multiply them by $1$, $i$, $-1$ and $-i$, add, and take a quarter:

$$\tfrac14\,(4+6i-4-2i)=i.$$

There is the entry of the plate. Why does it work? Put $c\mathbf u+\mathbf v$ under both feet, where $c$ is one of the four factors, and write $h$ for $H(\mathbf u,\mathbf v)$. The reading is $H(\mathbf u,\mathbf u)+H(\mathbf v,\mathbf v)+\overline c\,h+c\,\overline h$. Times $c$, the part with $h$ becomes $h$ itself, and all the others get the factor $c$ or $c^2$. The four values of $c$ add up to $0$, and so do their squares. Only $4h$ remains. So for any two arrows $\mathbf u$ and $\mathbf v$ the same four readings, of $\mathbf u+\mathbf v$, $i\mathbf u+\mathbf v$, $-\mathbf u+\mathbf v$ and $-i\mathbf u+\mathbf v$, give back $H(\mathbf u,\mathbf v)$.

## The floor layer counts again

What happens to the plate if one takes other rods? As in the first tale, both arrows must be translated, and now the left one must be mirrored as well. So the plate $P^{\mathsf T}$ on the left becomes the mirrored $P^{\mathsf T}$, which is written $P^*$ as in Chapter 8.

| What the plate belongs to | It takes | With new rods $P$ |
|---|---|---|
| A mover | one arrow, gives one | $P^{-1}AP$ |
| A bilinear form | two arrows | $P^{\mathsf T}AP$ |
| A Hermitian form | two arrows, the left one mirrored | $P^*AP$ |

Try it with the rods $(1,i)$ and $(1,-i)$. They read $2$ and $6$ with themselves, as the first table says. And with each other? We have $A\,(1,-i)=(3,-3i)$, and with the mirrored left arrow $(1,-i)$ this gives $1\cdot3+(-i)(-3i)=3-3=0$. So

$$P=\begin{pmatrix}1&1\\i&-i\end{pmatrix},\qquad P^*AP=\begin{pmatrix}2&0\\0&6\end{pmatrix}.$$

Two pluses. The floor layer had cleared the floor in the meantime by completing squares, only that her squares are now squares of sizes. Under both feet lay $(x,y)$. The plate gives $2|x|^2+2|y|^2$, the product $\overline x\cdot i\cdot y$ and its mirror image. Half of $i$ makes this product: in $2\,|x+\frac i2\,y|^2$ there is $2\cdot\overline x\cdot\frac i2\,y=\overline x\cdot i\cdot y$, with its mirror image, and besides $2|x|^2$ also $2\cdot\frac14|y|^2=\frac12|y|^2$. Of the $2|y|^2$ there remain $\frac32|y|^2$, and the whole reading is

$$2\,\bigl|x+\tfrac i2\,y\bigr|^2+\tfrac32\,|y|^2.$$

Here the rod $(1,0)$ reads $2$, and the rod $(-\tfrac i2,1)$, for which the first square is zero, reads $\frac32$. The numbers differ from $2$ and $6$, but again there are two pluses. That the numbers of plus, minus and zero are the same with all rods, **Sylvester's law of inertia**, holds here again, and for the old reasons. Stretching or turning a rod multiplies its reading by $|c|^2$, and no minus turns into a plus in this way. And suppose that one person found more pluses than another. Then the space of her plus rods and the space of the other's minus and zero rods would be too big to meet only in $\mathbf 0$. They would share another arrow. In the first space it reads more than $0$, and in the second it does not. That cannot be. One can compare like this only because all these readings are real.

![Figure 4. One form with three pairs of rods. The plates differ, but the two cleared ones both have two pluses.](figs/04-en.svg)

Is there also a floor with a minus? Take the plate $\begin{pmatrix}0&i\\-i&0\end{pmatrix}$. Both rods read $0$, so there is no square to begin with. In the second tale the sum of the two rods helped, but $(1,1)$ reads $i-i=0$. Alice turned the second rod by a quarter before she added it. Then $(1,i)$ reads $-2$, and $(1,-i)$ reads $2$, and with each other they read $0$. One plus, one minus.

![Figure 5. The reading of (1, c) while the pointer c goes once around. On the first floor it stays between 2 and 6. On the second it crosses 0 and takes both signs.](figs/05-en.svg)

## Two meters in one box

Professor Abel was curious and opened the lid of the smallest Hermitian meter, one with a single disc under each foot. Its rule is $H(u,v)=\overline u\,v$. He put $u=3+i$ on the left and $v=1+i$ on the right:

$$(3-i)(1+i)=3+3i-i-i^2=4+2i.$$

Now forget the discs and take the two pointers as arrows in the plane, $(3,1)$ and $(1,1)$. Their dot product is $3\cdot1+1\cdot1=4$. Their area with a sign, as in the last tale, is $3\cdot1-1\cdot1=2$. Both old meters were sitting in the box, one in the part without $i$ and one in the part with it.

![Figure 6. One complex reading, two real ones. Left, the dot product 4. Right, the area 2. The dashed arrow is u after a quarter turn, and its dot product with v is 2.](figs/06-en.svg)

It had to be like this. If the two arrows change places, the reading is mirrored: the real part does not notice, and the part with $i$ changes its sign. For an arrow with itself this part is $0$, because the reading is real. So for each Hermitian form the real part is a symmetric form and the imaginary part is an alternating one. The two even know each other. Turn $u$ by a quarter: $iu=-1+3i$. The dot product of this arrow with $v$ is $-1+3=2$, the area. The alternating meter is the symmetric one with the left foot turned by a quarter.

What is all this for? In the physics of atoms each quantity that one can measure, such as the energy, has a Hermitian plate. The state of a thing is a complex vector $\mathbf v$ of length $1$, and $H(\mathbf v,\mathbf v)$ is the mean of many measurements in this state. Such a mean must be a real number, for nobody reads $4i$ from an instrument. That nature follows this rule is a result of measurements, and we take it from the physicists.

## The road so far

![Figure 7. The mirror makes the readings real, so the floor layer can count, and each Hermitian form holds two real ones.](figs/07-en.svg)

The floor layer pasted a new sheet over the hole. She wrote "two pluses" on it, and under it "one plus, one minus", and let Oliver turn round three times before she trusted the ink. Then she packed her rods, the chalk and the level.

On the table of the workshop she had left a floor for practice, $x^2+4xy+y^2$. By her count it has one plus and one minus. Oliver has nothing against counting, but he has two hands and a whole afternoon. Will he find two rods, orthogonal for this floor, that both read plus?

## The mathematical secret

> **Hermitian form:** on a complex vector space $V$, a rule $H$ that gives a complex number for two vectors, is linear in the second place, and has $H(\mathbf v,\mathbf u)=\overline{H(\mathbf u,\mathbf v)}$. Then $H(\mathbf v,\mathbf v)$ is real, and $H(c\,\mathbf u,\mathbf v)=\overline c\,H(\mathbf u,\mathbf v)$.
>
> **Matrix:** the entries are $a_{jk}=H(\mathbf b_j,\mathbf b_k)$ for a basis, and $A^*=A$. A new basis with the matrix $P$ gives $P^*AP$.
>
> **Law of inertia:** if $V$ has finite dimension, there is a basis with $H(\mathbf b_j,\mathbf b_k)=0$ for $j\neq k$ and $H(\mathbf b_k,\mathbf b_k)$ equal to $1$, $-1$ or $0$. The number of each does not depend on the basis.
>
> **Real and imaginary part:** $H=S+i\,\omega$, where $S$ is symmetric, $\omega$ is alternating, both are bilinear over the real numbers, and $\omega(\mathbf u,\mathbf v)=S(i\,\mathbf u,\mathbf v)$.

The star means transpose and conjugate. The numbers of plus, minus and zero together are the signature, as before: $(2,0,0)$ for the first floor of this tale and $(1,1,0)$ for the one with $0$ on its diagonal. The signs of the eigenvalues of $A$ give the same count, here $1$ and $3$, two pluses.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The old rule fails | A quarter turn makes $4$ into $-4$ | See why a conjugate is needed |
| Hermitian form | A mirror for the left foot | A real reading for each arrow with itself |
| $P^*AP$ | Translate both, mirror the left | Change the rods |
| Inertia | Plus, minus, and no $i$ | Sort the Hermitian forms |
| $S$ and $\omega$ | Two meters in one box | Dot product and area in one number |

## Think about it

1. A floor has the plate $\begin{pmatrix}1&2i\\-2i&1\end{pmatrix}$. What do $(1,1)$, $(1,i)$ and $(1,-i)$ read with themselves? What is the signature?
2. Calculate $\overline u\,v$ for $u=1+2i$ and $v=3+i$. Which dot product and which area do you see?
3. Oliver finds a plate with $1$ and $i$ on the diagonal and zeros beside it. Can it be the plate of a Hermitian form?

::: {.answers}
**Answers.** 1. $2$, $-2$ and $6$. The last two arrows read $0$ with each other, for the plate makes $(3,-3i)$ out of $(1,-i)$, and $1\cdot3+(-i)(-3i)=0$. So there is one plus and one minus, the signature is $(1,1,0)$. 2. $(1-2i)(3+i)=5-5i$. The dot product of $(1,2)$ and $(3,1)$ is $5$. Their area is $1\cdot1-2\cdot3=-5$, with a minus, because one turns to the right. 3. No. The second rod would read $i$ with itself, and $i$ is not its own mirror image.
:::

## History notes

**Sent away and called back.** Charles Hermite was born with a defect in his right foot and could walk only with difficulty. He is said to have borne it with a cheerful smile. In the entrance examination of the École Polytechnique he came sixty-eighth. After one year the school refused to let him go on because of his foot. Important people spoke up for him, and the decision was reversed, but with conditions that he did not accept, and he left without a degree of the school. In 1848 the same school appointed him to examine the applicants. In 1873 he published the first proof that the number $e$ is not a root of any polynomial with whole coefficients. His paper of 1855 is given as the source of the plates that are equal to their own conjugate transpose.

*Source: J. J. O'Connor and E. F. Robertson, "Charles Hermite", and J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", MacTutor.*

**Matrices without the name.** In 1925 Werner Heisenberg found a way to calculate with atoms. He put quantities into it whose product depended on the order, and he did not think of matrices. Max Born and Pascual Jordan in Göttingen recognised that his tables were matrices, and in 1926 a paper by all three followed. The theory was given the name matrix mechanics. In it each measured quantity has a plate that does not change when it is mirrored and transposed.

*Source: J. J. O'Connor and E. F. Robertson, "Werner Karl Heisenberg", MacTutor.*
