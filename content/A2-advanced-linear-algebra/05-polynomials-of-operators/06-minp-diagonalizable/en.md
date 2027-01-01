---
title: A Swap on Two Clocks
form: 2
quote: "My brother and I change hats at each bell. Upstairs people notice it."
by: "One of the two porters"
---

Two brothers serve at the lift of the Dark Works, and at each bell they change hats. On this morning the draughtswoman had chalked a number on each hat, 5 on the left one and 1 on the right one. The bell rang, and now 1 stood on the left and 5 on the right.

This is a machine with two dials, and a beat of it is the **swap**:

$$S=\begin{pmatrix}0&1\\1&0\end{pmatrix}\qquad S\begin{pmatrix}5\\1\end{pmatrix}=\begin{pmatrix}1\\5\end{pmatrix}$$

The day before, Alice had asked how one sees from the recipe alone that a machine is kind: that in each of its rooms a beat is only the multiplication by one number. The draughtswoman had put two porters in front of her as an answer.

![Figure 1. Two porters at the lift. At the bell the left number goes to the right and the right number to the left.](figs/01-en.svg)

## Equal hats and opposite hats

Two bells put each hat back on its own head. So $S^2=I$, and the recipe is

$$x^2-1=(x-1)(x+1)$$

The two factors share no piece, because $(x+1)-(x-1)=2$, and half of this is 1. So by 5.5 each push has two shares: half the sum of the push and its beat, and half the difference. For $(5,1)$ the beat is $(1,5)$. Half the sum is $(3,3)$, half the difference is $(2,-2)$.

| Push | Its beat | Share for $x-1$ | Share for $x+1$ |
| --- | --- | --- | --- |
| $(5,1)$ | $(1,5)$ | $(3,3)$ | $(2,-2)$ |
| $(4,0)$ | $(0,4)$ | $(2,2)$ | $(2,-2)$ |
| $(0,2)$ | $(2,0)$ | $(1,1)$ | $(-1,1)$ |

If both hats show the same number, the swap changes nothing. Here a beat is the multiplication by 1. If the hats show opposite numbers, the swap turns both signs. Here a beat is the multiplication by $-1$. The rooms are two lines, and each push is a sum of two pushes on which the machine only multiplies.

![Figure 2. The push (5, 1) and its beat (1, 5). Both have the share (3, 3), and the other share changes its sign.](figs/02-en.svg)

::: {.verse}
**At the Lift**

| With three and three they trade, and then
| It's three and three for both the men.
| With two and minus two they trade:
| A change of sign is all they made.
:::

In Chapter 8 of A1 we called such a machine **diagonalizable**: it has a basis of eigenvectors. In this basis its plate has numbers on the main diagonal and 0 in all other places, here 1 and $-1$.

## What the recipe must look like

"Then I know what to look for," said Alice. "Each factor is $x$ minus a number, and none of them comes twice."

She tried the sentence in both directions. Let the shortest recipe of a machine be $(x-c_1)\cdots(x-c_k)$ with $k$ different numbers. Two different factors $x-c$ share no piece, so there is one room for each factor. In the room of $x-c$ this factor alone gives silence, so a beat is the multiplication by $c$. In each room one may choose any basis. Together they are a basis of eigenvectors.

Now the other way. Let a machine have a basis of eigenvectors, and let $c_1,\dots,c_k$ be the different numbers that belong to them. Take the product of all $x-c_i$, each once. Each push of the basis meets its own factor and is silent. So the whole machine is silent, and its shortest recipe divides this product. A part of a product without repeated factors has no repeated factors either.

So one may read it off. The draughtswoman pulled five cards out of the drawer.

| Machine | Shortest recipe in factors | Kind? |
| --- | --- | --- |
| the swap | $(x-1)(x+1)$ | yes |
| $(a,b)$ goes to $(a,0)$ | $x\,(x-1)$ | yes, with 0 and 1 |
| the shear $(a,b)$ to $(a+b,b)$ | $(x-1)(x-1)$ | no, one line only |
| $D$ from 5.3: 2, 2, 3 on the diagonal | $(x-2)(x-3)$ | yes |
| $J$ from 5.3: the same with a 1 above | $(x-2)(x-2)(x-3)$ | no |

The last two have the same characteristic polynomial, $(x-2)^2(x-3)$. So this one does not decide. A factor that stands twice in it may be harmless, as in $D$. In the shortest recipe it is not.

![Figure 3. Three machines of the table and the quarter turn, which comes later in this tale. Over the real numbers they keep these lines.](figs/03-en.svg)

## Down in the cellar

Oliver had been looking at the lift. In the cellar there is a clock with only two hours, 0 and 1, and whoever works there must count on it. "If the two of them go down," he said, "they will lose one of their lines."

The professor thought that two men in a lift lose nothing. So they went down and looked. On this clock there are three pushes other than 0.

| Push | Its beat | On its line? |
| --- | --- | --- |
| $(1,0)$ | $(0,1)$ | no |
| $(0,1)$ | $(1,0)$ | no |
| $(1,1)$ | $(1,1)$ | yes, times 1 |

One line is left. On two hours $1+1=0$, and so $-1$ is the same as 1. Opposite hats are equal hats there. In the recipe one sees the same thing. On the clock with two hours

$$x^2-1=(x+1)(x+1)$$

A factor stands there twice. The way with the halves is closed too, because one would have to divide by 2, and 2 is 0. The brothers still changed hats at each bell. But 5 is odd, so on two hours it is 1. Both hats now said 1, and nobody in the cellar could tell.

Oliver was right, and the professor took off his own hat. "Diagonalizable" is no word for a plate alone. It needs the field beside it.

![Figure 4. The three pushes on the clock with two hours. Two of them change places, and only (1, 1) stays.](figs/04-en.svg)

::: {.verse}
**In the Cellar**

| The cellar clock has nought and one.
| You turn a sign, and nothing's done:
| For minus one is one below,
| And two lines into one line go.
:::

Can a machine also win lines on a clock? The quarter turn sends $(a,b)$ to $(-b,a)$. Its recipe is $x^2+1$. Over the real numbers no factor comes off, and no line stays where it is. On the clock with five hours $2\cdot2=4=-1$, and so 2 is a root, and 3 is the other. Alice tried $(1,3)$. A beat makes $(-3,1)$ of it, which is $(2,1)$ there, and twice $(1,3)$ is $(2,6)=(2,1)$ as well. In the table $i$ is the complex number with $i^2=-1$.

| Field | $x^2+1$ in factors | Lines of the quarter turn |
| --- | --- | --- |
| real numbers | whole | none |
| complex numbers | $(x-i)(x+i)$ | of $(1,-i)$ with $i$ and of $(1,i)$ with $-i$ |
| clock with 5 hours | $(x-2)(x-3)$ | of $(1,3)$ with 2 and of $(1,2)$ with 3 |
| clock with 2 hours | $(x+1)(x+1)$ | of $(1,1)$ with 1 |

On this clock a line has only five points. The line of $(1,3)$ has the multiples $(0,0)$, $(1,3)$, $(2,1)$, $(3,4)$ and $(4,2)$, and so it does not look like a line in the picture.

![Figure 5. The 25 pushes on the clock with five hours. The number in a dot says by what the quarter turn multiplies this push.](figs/05-en.svg)

## Twice, without looking for roots

The recipe of a big machine can be long, and its roots can be hard to find. Whether a factor stands there twice one can see without them. One takes the derivative $m'$ of the recipe $m$, with the rule that $x^k$ becomes $k\,x^{k-1}$. On a clock this is only a rule for coefficients, and there are no slopes. The product rule holds there too, as one sees from the products $x^i\cdot x^j$.

Let $x-c$ be a factor, so $m=(x-c)\,h$. The product rule gives $m'=h+(x-c)\,h'$. At $c$ this has the value $h(c)$. So $x-c$ is a factor of $m'$ too if and only if it is still a factor of $h$, that is, if it stands twice in $m$. For a longer factor $p$ that cannot be cut, the calculation is the same: from $m=p\,h$ comes $m'=p'h+p\,h'$. If $p$ stands twice, it is a factor of $h$ and so of $m'$. If it stands once, it is not a factor of $h$, and not of $p'$ either, because $p'$ is shorter and not 0. (That $p'$ is not 0 holds over all the fields of this chapter.) Then it is not a factor of $m'$. So one looks for a common piece of $m$ and $m'$, and repeated division from 5.1 finds it.

For $x^2-1$ the derivative is $2x$, and there is no common piece. In the cellar $2x$ is 0, and each recipe is a factor of 0. So there the common piece is the whole of $x^2-1$. For the shear $(x-1)^2$ it is $2\,(x-1)$, with the piece $x-1$. The test says only whether a factor comes twice. For the quarter turn over the real numbers it finds nothing, and still there are no lines, because $x^2+1$ does not fall into factors $x-c$.

## The road so far

![Figure 6. Two questions to the shortest recipe. Both need the field.](figs/06-en.svg)

The kind machines are those whose shortest recipe falls into different factors $x-c$, over the field in which one counts. In each room a beat is then the multiplication by a number, and ten beats are its tenth power.

The brothers came up again, and upstairs the hats said 1 and 5 as before. On the table were the two cards that had failed, the shear and $J$. In both it is a single 1 beside the diagonal that spoils everything. Oliver asked if one could not cut it off. What does one have to look out for when one cuts?

## The mathematical secret

> **Diagonalizable.** An operator $T$ on a space $V$ of finite dimension over $F$ is diagonalizable if $V$ has a basis of eigenvectors of $T$.
>
> **Theorem.** $T$ is diagonalizable over $F$ if and only if its minimal polynomial is a product
>
> $$m_T=(x-c_1)(x-c_2)\cdots(x-c_k)$$
>
> with different $c_i$ in $F$.
>
> **The test for repeated factors.** Let $c$ be a root of $m$ in $F$. Then $(x-c)^2$ divides $m$ if and only if $m'(c)=0$.

The numbers $c_i$ are the eigenvalues of $T$, each written once, however large its room is. Both conditions are needed: $x^2+1$ has no repeated factor over the real numbers, but it does not split there.

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |
| Diagonalizable | Equal hats and opposite hats | In each room a beat only multiplies |
| Different factors $x-c$ | Five cards from the drawer | Decide without eigenvectors |
| The characteristic polynomial is not enough | $D$ and $J$ | Ask the shortest recipe |
| The field decides too | The porters in the cellar | Write the field beside the plate |
| $m$ and $m'$ | $x^2-1$ and $2x$ | Find repeated factors without roots |

## Think about it

1. The plate $\begin{pmatrix}0&1\\4&0\end{pmatrix}$ has the recipe $x^2-4$. Which two lines does it keep over the fractions?
2. A machine does in three beats the same as in one, so $T^3=T$. Is it diagonalizable over the real numbers? And on the clock with two hours?
3. Three people sit at a round table and pass their hats one place to the left at each bell. Is this machine diagonalizable over the real numbers? Over the complex numbers?

::: {.answers}
**Answers.** 1. $x^2-4=(x-2)(x+2)$. The line of $(1,2)$ goes to $(2,4)$, twice as much, and $(1,-2)$ goes to $(-2,4)$, times $-2$. 2. The shortest recipe divides $x^3-x=x(x-1)(x+1)$. Over the real numbers these are three different factors, so yes. On the clock with two hours: not always. There $x^3-x$ is $x(x+1)^2$, and the swap is a machine with $S^3=S$ that is not diagonalizable. 3. Three beats bring everything back, and the recipe is $x^3-1=(x-1)(x^2+x+1)$. The second factor has no real root, so it is not diagonalizable over the real numbers. The derivative $3x^2$ shares no piece with $x^3-1$, so over the complex numbers there are three different factors, and it is diagonalizable.
:::

## History notes

**An engineer and a finite field.** Camille Jordan had been trained as an engineer and worked as one, and in those years he did most of his research. In 1870 his *Traité des substitutions et des équations algébriques* appeared, the first book about groups. In it he brings each matrix into a simple form that shows how far it is from a diagonal one. Today this form is taught first over the complex numbers. Jordan had it over a finite field. The clocks with a prime number of hours are the simplest fields of this kind. It seems that he did not know of a similar result by Karl Weierstrass.

*Source: J. J. O'Connor and E. F. Robertson, "Marie Ennemond Camille Jordan", MacTutor History of Mathematics Archive.*
