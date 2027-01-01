---
title: The Door Stays Shut
form: 2
quote: "I have locked myself out seven times and in twice. Of the two, in is worse."
by: "A locksmith on his day off"
---

Euclid the cat sat on the mat in front of the iron door and did not get up, although three people asked him to. So they talked over his head. The door is at the far end of the pattern store. It has two hooks and one keyhole, and on the hooks hang two brass plates with four rows and four columns each. The pattern maker wants each machine only once on her shelves. If the two plates show one machine, one of them can go. The door knows it, she said. It opens when the key translates the left plate into the right plate, and she gave Oliver a silver key with sixteen bits, each of which can be set to a number.

To which numbers does he have to set them?

![Figure 1. The iron door with its two plates, one keyhole and one cat.](figs/01-en.svg)

## Two plates, two recipes

Each plate is a machine with four dials.

| | Left plate $A$ | Right plate $B$ |
|---|---|---|
| One beat makes of $(a,b,c,d)$ | $(b,0,d,0)$ | $(b,0,0,0)$ |
| Two beats make | $\mathbf 0$ | $\mathbf 0$ |
| Shortest recipe that empties every parcel | $x^2$ | $x^2$ |
| Characteristic polynomial | $x^4$ | $x^4$ |
| Stairs | 2 steps and 2 steps | 2 steps, 1 step, 1 step |

On the left the second number moves to dial 1 and the fourth one to dial 3. On the right only the second number moves, and the others are gone after one beat. Both recipes from Chapter 5, the minimal polynomial and the characteristic one, are the same for both plates. Two of two agree, said Oliver. In his school that is full marks.

![Figure 2. What one beat does. On the left two numbers survive, on the right one.](figs/02-en.svg)

## Sixteen bits

A key is a square table $S$ that turns the readings of the left machine into readings of the right one. The right key must satisfy two conditions. A beat on the left and then the translation must give the same as first the translation and then a beat on the right. In signs this is $SA=BS$. And nothing may get lost on the way, since from the right reading one wants to get back the left one. So $S$ must be invertible. Two plates with such a key are **similar**, as we know from 7.1. They are one machine on two sets of dials.

Oliver set all bits to $0$. The key turned at once, for $0$ is equal to $0$. The door stayed shut. A key that makes $\mathbf 0$ out of everything loses everything, said the pattern maker, and it would be a poor translator too.

After an hour he had one that looked better. It kept dials 1 and 2, moved dial 4 to dial 3, and did away with dial 3. It turned like butter. The door stayed shut. He oiled the lock and the hinges and looked at Euclid, who got up for a moment and sat down again with his back to him.

![Figure 3. Oliver's best key. It respects the beat, but it forgets the number on dial 3.](figs/03-en.svg)

## It is not the oil

Alice meanwhile did not turn anything. She asked what a key must do if it turns at all.

Let $s_1,s_2,s_3,s_4$ be the columns of $S$. The column $s_1$ says what becomes of the arrow of dial 1, and so on. On the left, a beat makes the arrow of dial 1 out of the arrow of dial 2. If one then translates, one gets $s_1$. On the other road one translates first and gets $s_2$, and then comes a beat on the right. But this beat makes $(b,0,0,0)$ out of $(a,b,c,d)$. So $s_1$ has the form $(r,0,0,0)$, where $r$ is the second number of $s_2$. With dial 4 and dial 3 it is the same: $s_3$ has the form $(t,0,0,0)$, where $t$ is the second number of $s_4$.

![Figure 4. The bits of each key that turns. Columns 1 and 3 have room in the first row only, and what stands there is copied from columns 2 and 4.](figs/04-en.svg)

Two columns that lie on one line are not independent. So the determinant is $0$, and the key loses something. This is so for each key that turns, no matter how one sets the other bits. There is no key, however long Oliver tries.

One can say the same without bits. After a beat, the readings on the left fill a plane, the $b$ and the $d$, and on the right a line. In the language of ranks: $A$ has rank $2$ and $B$ has rank $1$. A translation that loses nothing carries the readings after a beat to the readings after a beat, and a plane does not fit into a line.

::: {.verse}
**The Key With Sixteen Bits**

| He tried it left, he tried it right,
| He oiled it, and he swore.
| For one whole hour he turned it tight,
| And then he turned some more.
|
| She drew two columns on the wall:
| "They lie on just one line.
| There is no key that fits at all.
| The oil," she said, "is fine."
:::

## The label

Still, the pattern maker cannot have such a clever thought for each pair of plates. She wants a label. A label must not depend on the dials, or it would be of no use, and it must tell apart what the two old recipes do not tell apart.

In 7.3 they had tidied tables, and there was something left that did not depend on the way. So Alice wrote $xI-A$ on the slate and tidied, and then $xI-B$. In 7.3 a stair of two steps for the number $2$ left $1$ and $(x-2)^2$, and a single step left $x-2$. For the number $0$ these are $1$ and $x^2$, and $x$. That gives, put in order:

$$A:\ \ 1,\ 1,\ x^2,\ x^2\qquad\qquad B:\ \ 1,\ x,\ x,\ x^2$$

The entries that are not $1$ are called the **invariant factors** of the machine. The left plate gets the label $x^2,x^2$, and the right one $x,x,x^2$. The labels differ. Are they allowed to, if it is one machine? Suppose there were a key. Then $xI-B=S\,(xI-A)\,S^{-1}$. In A1 we saw that an invertible matrix is a chain of row moves, one after the other. So a table is multiplied from the left by row moves and from the right by column moves, and with such moves the result of tidying does not change. Plates with a key have the same label. Plates with different labels have no key.

![Figure 5. The two labels. Each entry divides the next one, the degrees add up to four, and only the last entries agree.](figs/05-en.svg)

The label also contains the old recipes. The product of all entries is the characteristic polynomial, since the moves leave the determinant alone, up to a number: $x^2\cdot x^2=x^4$ and $x\cdot x\cdot x^2=x^4$. The last entry is the minimal polynomial. Each entry stands for a knock and is the recipe that empties its parcels. All of them divide the last one, so the last one empties everything. And nothing shorter does. For the tidy columns give all empty orders, as in 7.3, so the last knock is emptied by the multiples of the last entry and by no other recipe. Here the last entry is $x^2$ on both sides. So the two old recipes tell what the product is and what stands at the end. They do not tell what stands in between.

## Is it a rare accident?

Oliver thought that the pattern maker had searched for years for such a nasty pair. She had not. One only has to have four dials.

We write $m$ for the minimal polynomial and $\chi$, read "chi", for the characteristic one. With two dials $m$ has degree $2$ or $1$. If it is $2$, the list is $m$ alone. If it is $1$, it is $m,m$. In both cases there is only one choice. In the table $p$ is $\chi$ divided by $m$, and $q$ is a divisor of $m$ with degree $1$.

| Dials | Degree of $m$ | Possible labels |
|---|---|---|
| 2 | 2 | $m$ |
| 2 | 1 | $m,\ m$ |
| 3 | 3 | $m$ |
| 3 | 2 | $p,\ m$ |
| 3 | 1 | $m,\ m,\ m$ |
| 4 | 4 | $m$ |
| 4 | 3 | $p,\ m$ |
| 4 | 2 | $m,\ m$ or $q,\ q,\ m$ |
| 4 | 1 | $m,\ m,\ m,\ m$ |

So with up to three dials $m$ and $\chi$ fix the label. With four dials and an $m$ of degree $2$ a rest of degree $2$ is left, and there may be two ways to fill it: with one entry of degree $2$, or with two of degree $1$. For the plates on the door these are $x^2$ in one piece, or $x$ and $x$.

![Figure 6. All stairs with two, three and four steps for one number. Only with four steps do two of them have an equally long longest stair.](figs/06-en.svg)

One must not write just anything on a label. Oliver suggested $x$ and $x+1$ for a machine with two dials. But $x$ does not divide $x+1$. If one goes on tidying, as with $2$ and $3$ in 7.3, a $1$ and $x\,(x+1)$ come out, and the label is $x^2+x$.

And what does it cost, compared with trying keys? For the label one needs to tidy each plate once. After that one compares two lists. When the next plate arrives, one does not have to try it against every other plate in the store.

## The road so far

![Figure 7. From a key that turns to a label that is enough to say no.](figs/07-en.svg)

::: {.verse}
**On a Label**

| Two plates may share both recipes
| And not be one machine:
| The product and the last in line
| Don't tell what stands between.
|
| But write the whole of it in rows,
| Where each divides the next,
| Then choose what dials you like for it,
| You never change the text.
:::

Oliver put the key back into the pattern maker's hand. Euclid stayed on the mat.

If the lists differ, the door stays shut. That is settled. But one thing Alice wrote on the back of her slip, to ask next time: if two lists are equal, does the door then open in any case?

## The mathematical secret

> Let $A$ be an $n\times n$ matrix over a field $F$. Tidy $xI-A$ into the Smith normal form $\operatorname{diag}(1,\dots,1,d_1,\dots,d_s)$. The polynomials $d_1,\dots,d_s$ with leading coefficient $1$ and degree at least $1$ are the **invariant factors** of $A$.
>
> 1. Each $d_i$ divides $d_{i+1}$, and the degrees add up to $n$.
> 2. $d_1\,d_2\cdots d_s=\chi_A$ is the characteristic polynomial, and $d_s=m_A$ is the minimal polynomial.
> 3. If $SA=BS$ with an invertible $S$, then $A$ and $B$ have the same invariant factors.
>
> **Reason for 3.** $xI-B=S\,(xI-A)\,S^{-1}$, and $S$ and $S^{-1}$ are products of elementary matrices. The Smith normal form does not change under such multiplications.
>
> **Warning.** $m_A=m_B$ and $\chi_A=\chi_B$ are not enough for a key if $n=4$. For $n\le3$ they fix the label, and by section 7.5 equal labels give a key.

How to read the signs: here $d_1$ is the first entry after the ones, so the numbering begins later than in 7.3. The number $s$ is the least number of knocks. $\chi_A$, read "chi of $A$", is $\det(xI-A)$. A matrix $S$ is invertible if it has an inverse $S^{-1}$, a way back. For the plates on the door, $s=2$ on the left and $s=3$ on the right.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Key $SA=BS$ | Translate and beat, in either order | Say when two plates are one machine |
| Invertible | Zero bits turn, but open nothing | A key must not forget a dial |
| Rank | A plane does not fit into a line | A quick proof that there is no key |
| Invariant factors | The label on the drawer | Compare lists instead of trying keys |
| Four dials | $x^2$ or $x,x$ in the middle | Remember that two recipes are too few |

## Think about it

1. A machine with four dials has a stair with three steps and one with one step, for the number $0$. What is its label? Is there a key from it to the left plate?
2. A machine doubles dials 1 and 2 and multiplies dial 3 by $5$. Write its label, and check that the degrees add up to $3$.
3. Can $x-1,\ x-2$ be a label?

::: {.answers}
**Answers.** 1. The label is $x,x^3$. The left plate has $x^2,x^2$, so there is no key. Here the minimal polynomials $x^3$ and $x^2$ already differ. 2. $x-2$ and $(x-2)(x-5)$, with the degrees $1+2=3$. 3. No, for $x-1$ does not divide $x-2$. The machine with $1$ and $2$ on the diagonal has the label $(x-1)(x-2)$.
:::

## History notes

**Fifty-one hours.** For many years a padlock lay in the window of Messrs Bramah in Piccadilly. A label promised two hundred guineas to the artist who could make an instrument to open it. In 1851 the American A. C. Hobbs tried. The lock was enclosed in a block of wood and screwed to a door. He began on 24 July and showed it open on 23 August. The arbitrators counted sixteen days of work and fifty-one hours in the room, and Bramah paid. Hobbs could only find out by trying.

*Source: A. C. Hobbs and G. Dodd, "Rudimentary Treatise on the Construction of Locks", edited by C. Tomlinson, Project Gutenberg.*
