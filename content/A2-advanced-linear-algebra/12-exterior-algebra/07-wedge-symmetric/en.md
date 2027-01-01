---
title: A Bag Has No Order
form: 2
quote: "The rolls are to be eaten in the order in which they were put in."
by: "The porter, holding a torn paper bag"
---

Two rolls fell out of the bag at breakfast, and the porter wanted to know which of them had been the first. He had numbered them at the baker's, with a pencil, on the underside. But Alice had shaken the bag to hear what was in it, and then Euclid had sat on it, and now each roll had a grey smudge on its underside, and no number that one could read.

The baker sells three kinds: plain, salt and sesame. "One salt and one sesame," said Oliver, who was nearest. The porter asked whether it might not have been one sesame and one salt. For six days this question had been worth a plus or a minus. On Sunday the whole table looked at him, and Alice passed the butter.

It was a fair question all the same. How many different bags with two rolls are there, and what has become of the order that they do not have?

![Figure 1. Breakfast in the parcel room. Two rolls, and nobody knows which was the first.](figs/01-en.svg)

## Nine pairs

Let $e_1,e_2,e_3$ be plain, salt and sesame. If one takes out a first roll and then a second one, there are $3\cdot3=9$ pairs, and they fill a square table. In a bag salt and sesame is the same as sesame and salt. So fold the table along the diagonal, like a napkin: each pair above it lies on its partner below. Three pairs on the diagonal have no partner, because they are two rolls of one kind. This makes $3+3=6$ bags.

With sheets the same table gave something else. There, too, a pair and its partner count only once, since they differ only by the sign. But the pairs on the diagonal have equal edges and are $0$. This leaves $3$ sheets.

| | Partner | Diagonal | Kinds |
|---|---|---|---:|
| Bags | the same bag | two equal rolls are welcome | 6 |
| Sheets | the same with a minus | two equal edges give $0$ | 3 |

And $6+3=9$. That is the whole table again. Alice thought that this was too good to be an accident, and we shall come back to it after the second roll.

![Figure 2. Nine pairs. Orange and the diagonal are the six bags. Blue repeats them, and with sheets it repeats them with a minus.](figs/02-en.svg)

## Multiply without order

For numbers we have always done it like this. In $3\cdot5=5\cdot3$ nobody asks who was first. So one writes a bag as a product, $e_2e_3=e_3e_2$, and two plain rolls are $e_1^2$. Again the rule is to be fair to each place, and then sums can be taken apart as at school:

$$(e_1+e_2)^2=e_1^2+2\,e_1e_2+e_2^2.$$

The mixtures of all bags with $k$ rolls form a space, the **symmetric power** $S^kV$. It does for symmetric rules what the exterior power does for alternating ones. A rule is symmetric if it does not change when two places change places. Here is one with two places:

$$b(u,v)=u_1v_1+2\,u_1v_2+2\,u_2v_1+3\,u_2v_2.$$

It gives a number to each bag with plain and salt rolls. Two plain rolls have $b(e_1,e_1)=1$, a plain and a salt one have $b(e_1,e_2)=2$ in either order, and two salt rolls have $b(e_2,e_2)=3$. A mixture is read kind by kind, so $(e_1+e_2)^2$ has the number $1+2\cdot2+3=8$. In the same way each symmetric rule with $k$ places can read the bags with $k$ rolls, and it reads them in a linear way.

It is an old acquaintance. Write $x,y,z$ in place of $e_1,e_2,e_3$. Then the bag with two plain rolls and a sesame roll is $x^2z$, and a mixture of bags with three rolls is a polynomial in which each term has the degree $3$. One has multiplied in the symmetric power since one could multiply $x$ by $y$.

## Rolls and paper walls

How many bags are there with three rolls? The baker knows a way to count them that needs no list. He lays the rolls in a row, first the plain ones, then the salt ones, then the sesame ones, and puts a piece of paper between one kind and the next. Two plain and one sesame look like this: roll, roll, paper, paper, roll. Between the two papers there is nothing, for there is no salt roll in it.

Three rolls and two papers need $5$ places, and if we know which three of them have rolls, we know the bag. Three places of five can be chosen in $10$ ways. So there are $10$ bags. For $k$ rolls and $n$ kinds one needs $n-1$ papers, and the number is

$$\binom{n+k-1}{k}.$$

![Figure 3. All ten bags with three rolls. Two papers separate plain, salt and sesame.](figs/03-en.svg)

| Rolls or edges | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Kinds of bags | 1 | 3 | 6 | 10 | 15 | 21 |
| Kinds of parcels | 1 | 3 | 3 | 1 | 0 | 0 |

The rack of Tuesday ended at the full box. The bags never end, because one may always put in one more plain roll. The porter, who has to build the shelves, was glad that it was Sunday.

![Figure 4. Three kinds of rolls and three edges. The bags grow without end, and the parcels stop at the full box.](figs/04-en.svg)

::: {.verse}
**In the Bag**

| You put in the salt roll, then plain, and then sesame.
| I put in the sesame, plain, and then salt.
| We shake, and no court in the land can say, "Let us see
| Whose bag is the first one, and whose is the fault."
|
| Two edges the same, and the parcel is zero.
| Two rolls of one kind, and the breakfast is made.
| The porter, in all things of order a hero,
| Ate both, and then wrote that the two had been weighed.
:::

## It is enough to know the diagonal

For a symmetric rule one can do something that is impossible with sheets. Give it the same vector twice. For an alternating rule this is always $0$. For a symmetric rule $b$ it is a **quadratic form**, $q(v)=b(v,v)$. With $v=(x,y)$ the rule that has read our bags gives

$$q(x,y)=x^2+4xy+3y^2.$$

These are the values on the diagonal, where both places hold the same vector. Does one get the whole rule $b$ back from them? One looks at $q(u+v)$. By the school formula, $q(u)$, $q(v)$ and twice $b(u,v)$ are in it. So

$$b(u,v)=\tfrac12\bigl(q(u+v)-q(u)-q(v)\bigr).$$

For $u=(1,0)$ and $v=(0,1)$ this is $\frac12(8-1-3)=2$, as before. A rule with two places also has a table: the number $b(e_i,e_j)$ stands in row $i$ and column $j$. The table of our rule has $1$ and $3$ on the diagonal, and the $4$ of $4xy$ is divided fairly, $2$ above and $2$ below. One must be able to halve for this. On the clock with two hours, where $1+1=0$, it fails: the rule $u_1v_2+u_2v_1$ there gives $2u_1u_2=0$ whenever $v=u$, and so does the rule that is always $0$.

## What the table is made of

After the second roll they came back to the $9$. Oliver had a table of numbers that was not symmetric, and so, he said, it was alternating.

$$M=\begin{pmatrix}1&2\\0&3\end{pmatrix}$$

But an alternating table has zeros on the diagonal, and across the diagonal the sign turns. $M$ does neither. Most tables are neither symmetric nor alternating, but if one may halve, each of them is a sum of two that are. Take $M$ and its mirror image across the diagonal. Their mean is symmetric. What is left over is alternating:

$$\begin{pmatrix}1&2\\0&3\end{pmatrix}=\begin{pmatrix}1&1\\1&3\end{pmatrix}+\begin{pmatrix}0&1\\-1&0\end{pmatrix}.$$

It works for each square table, and there is only one way. If $M=S+A$, with $S$ symmetric and $A$ alternating, then the mirror image of $M$ is $S-A$. So $S$ has to be the mean of the two, and $A$ is the rest. That is why $6+3=9$ was no accident. For three kinds each table with two places is the sum of one part from the bags, which has $6$ numbers, and one part from the sheets, which has $3$. In signs, $n^2=\binom{n+1}2+\binom n2$.

![Figure 5. The table M is the sum of its symmetric part and its alternating part.](figs/05-en.svg)

## With three places

"Then with three places it is the same," said Alice, and took a clean sheet of paper. There are $3\cdot3\cdot3=27$ triples. There are $10$ bags, and there is $1$ full box. She added them up, and then she looked under the table, as if something had fallen down.

$$27=10+1+16$$

Sixteen are missing, more than half. Two things can only be exchanged or left alone. Three things can stand in $6$ orders, and besides the symmetric and the alternating tables there is a third kind, with **mixed symmetry**. Here is an example. Each square of the table has an address of three numbers. At the address $(1,1,2)$ we write the value $5$, at $(1,2,1)$ the value $-5$, and everywhere else the value $0$. For the symmetric part one takes the mean over all six orders of the address. Then $5$ and $-5$ cancel, and this part is $0$. For the alternating part one takes the mean with signs. But each address here has the number $1$ twice. If these two are exchanged, the address stays the same and the sign turns, so this part is $0$, too. The table itself is not $0$. It belongs to the sixteen.

![Figure 6. Two places: bags and sheets fill the table. Three places: sixteen squares remain.](figs/06-en.svg)

The porter proposed to write *Various* on them. Whoever wants to know more can look up *mixed symmetry* or *Young symmetrizer*. For this week we leave the sixteen where they are.

## The road so far

![Figure 7. From a torn bag to the sixteen squares of mixed symmetry.](figs/07-en.svg)

So the count was finished. The porter wrote the last line into the book: *Rolls: two received, none found.* Then he locked the book away for a year.

::: {.verse}
**End of the Count**

| The week was for edges, with plus and with minus,
| And which had come first was the place to begin.
| On Sunday there's nothing of that to confine us:
| The bag does not care how the rolls were put in.
|
| And what of the sixteen that nobody counted,
| That are not a parcel and not in the bag?
| They sit on the shelf where the ladder is mounted,
| And "Various" is what it says on the tag.
:::

On Monday the parcel room was open to visitors. There was string on the table, and card, and a lamp, and a notice: *Please touch everything.* If somebody turns a whole row of edges round, so that the last becomes the first, can you tell the sign before you have counted the crossings?

## The mathematical secret

> **Symmetric power:** $S^kV$ has a symmetric rule $v_1v_2\cdots v_k$, linear in each place, and each symmetric rule with $k$ places is in exactly one way a linear map on $S^kV$.
>
> **Dimension:** the products of $k$ basis vectors, without regard to order and with repetition, form a basis of $S^kV$. So $\dim S^kV=\binom{n+k-1}{k}$. This is never $0$ for $n\geq1$.
>
> **Polynomials:** if one chooses a basis of $V$ and writes a letter for each of its $n$ vectors, $S^kV$ becomes the space of polynomials in these letters in which all terms have degree $k$.
>
> **Quadratic forms:** if $1+1\neq0$, a symmetric rule $b$ with two places is fixed by $q(v)=b(v,v)$, and $b(u,v)=\frac12(q(u+v)-q(u)-q(v))$.
>
> **Two places:** if $1+1\neq0$, each element of $V\otimes V$ is in exactly one way a symmetric one plus an alternating one, and $n^2=\binom{n+1}2+\binom n2$.

The first three hold over every field. For three or more places and $n\geq2$ the symmetric and the alternating elements do not fill the whole tensor power. The rest has mixed symmetry.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $S^kV$ | A paper bag with $k$ rolls | Read each symmetric rule in a linear way |
| $\binom{n+k-1}{k}$ | Rolls in a row, with papers between | Count bags without a list |
| $q$ gives back $b$ | Only the diagonal of a table | Go from a quadratic form to its table |
| $6+3=9$ | A napkin, folded along the diagonal | Split a table into two parts |
| $27=10+1+16$ | A shelf with the word *Various* | Not to expect the same for three places |

## Think about it

1. A baker has two kinds of rolls only. Which bags with three rolls are there? How many are there with two rolls if he has four kinds?
2. Which symmetric table belongs to $q(x,y)=5x^2-2xy+y^2$?
3. Split the table with the rows $0,4$ and $2,1$ into a symmetric and an alternating part.

::: {.answers}
**Answers.** 1. Four bags: $x^3$, $x^2y$, $xy^2$, $y^3$. With four kinds and two rolls one needs three papers, and there are $\binom52=10$. 2. The rows are $5,-1$ and $-1,1$, for the $-2$ is divided between two places. 3. The mean with the mirror image has the rows $0,3$ and $3,1$. What is left over has the rows $0,1$ and $-1,0$.
:::

## History notes

**Four pages to Einstein.** In 1924 Satyendranath Bose, a physicist in Dacca, had a new way to derive Planck's law for the radiation of hot bodies. His paper had four pages, and he sent it to Albert Einstein. Einstein translated it into German himself and recommended it to a journal. Today we describe what is in it like this: particles of light are counted as rolls in a bag. Nobody asks which is the first, and many of them may be of the same kind. Paul Dirac later called all particles that behave like this *bosons*, after Bose.

*Source: J. J. O'Connor and E. F. Robertson, "Satyendranath Bose", MacTutor.*

**No two alike.** One year later Wolfgang Pauli proposed the exclusion principle: no two electrons in an atom can have the same four quantum numbers. In the language of our week electrons are edges and not rolls. If two of them exchange places, the sign turns, and two equal ones give $0$. It is our rule of Monday, and the order of the chemical elements depends on it. Pauli received the Nobel Prize for it in 1945.

*Source: J. J. O'Connor and E. F. Robertson, "Wolfgang Ernst Pauli", MacTutor.*
