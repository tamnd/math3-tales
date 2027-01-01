---
title: One Beat Too Few
form: 2
quote: "Tea is served when the hummer is silent. Nearly silent is a sound."
by: "House rule of the drawing office"
---

In the drawing office tea was served as soon as the hummer was silent, and so Oliver took a great interest in silence. The hummer is the wooden box with a wire to each dial. It hums as long as one number in front of it is not 0.

That afternoon two machines stood side by side, and each had three dials. Oliver put his head to one side and read the numbers on the main diagonals of the plates. On the left he read 2, 2, 3, and on the right 2, 2, 3. Then he went to put the kettle on.

$$D=\begin{pmatrix}2&0&0\\0&2&0\\0&0&3\end{pmatrix}\qquad J=\begin{pmatrix}2&1&0\\0&2&0\\0&0&3\end{pmatrix}$$

![Figure 1. Two machines with the same numbers on the main diagonal. The right one also has a 1 above it, and Oliver has the bell for tea.](figs/01-en.svg)

## The bell rings

The task was the same for both. Find a recipe in $x$ that gives a plate of zeros when the machine takes the place of $x$. Oliver had one at once. The 2 has to go, so $x-2$. The 3 has to go, so $x-3$. That makes $(x-2)(x-3)$, and one card would do for two machines.

On the left it worked. The plate $D-2I$ has $0,0,1$ on the diagonal, and $D-3I$ has $-1,-1,0$. In the product each place meets a 0 at least once. The hummer was silent, and Oliver rang the bell.

But the machine on the right was still humming. Alice computed its plate:

$$\begin{gathered}(J-2I)(J-3I)=\begin{pmatrix}0&1&0\\0&0&0\\0&0&1\end{pmatrix}\begin{pmatrix}-1&1&0\\0&-1&0\\0&0&0\end{pmatrix}\\=\begin{pmatrix}0&-1&0\\0&0&0\\0&0&0\end{pmatrix}\end{gathered}$$

One entry of nine was left. "That one hardly counts," said Oliver, with the teapot in his hand. But it was enough for the hummer.

Alice followed the three simplest pushes through the factors. She wrote $e_1$, $e_2$, $e_3$ for the pushes with a single 1 on the first, second and third dial.

| Push into $J$ | after $x-2$ | after $x-3$ | after $x-2$ once more |
| --- | --- | --- | --- |
| $e_1$ | $0$ | $0$ | $0$ |
| $e_2$ | $e_1$ | $-e_1$ | $0$ |
| $e_3$ | $e_3$ | $0$ | $0$ |

The 1 above the diagonal is to blame. $J-2I$ does not silence $e_2$, it moves it to $e_1$, and it needs a second time to finish with $e_1$. So the factor $x-2$ is needed twice. The recipe $(x-2)^2(x-3)$ silences $J$, and the tea was cold.

![Figure 2. The three pushes in both machines. On the left all are silent after two factors. On the right the second push needs x − 2 twice.](figs/02-en.svg)

::: {.verse}
**The Kettle**

| The box at left fell still at two.
| "The same three numbers! Tea!" he said.
| The box at right was not yet through
| And hummed while Oliver cut bread.
:::

## Is there always a silence?

Does each machine have such a recipe, or did the draughtswoman choose two kind ones?

A plate of 3 by 3 has nine entries, so it is a list of nine numbers. Take the ten plates $I$, $J$, $J^2$, up to $J^9$. Ten lists of nine numbers are never independent. So there is a mixture of them that gives the plate of zeros, and not all numbers in it are 0. The numbers in this mixture are the coefficients of a recipe, and with $J$ in the place of $x$ it gives silence. It works in the same way for $n$ dials, with $n^2+1$ plates. In the next tale we shall see that far fewer are enough.

![Figure 3. Nine entries and ten plates. One of the plates must be a mixture of those before it, and this is a recipe that ends in silence.](figs/03-en.svg)

The count needs finitely many dials. On a shelf without end a machine can hum at each recipe.

Among all recipes that silence a machine, there are some of the smallest degree. Divide one of these by its leading coefficient, so that it begins with 1 times the highest power. The draughtswoman calls it the shortest recipe. The handbook calls it the **minimal polynomial** of the operator $T$ and writes $m_T$.

## The shortest one is in all the others

The stoker came in for tea, and he had found an old card in his coat: $x^3-7x^2+16x-12$. It silenced $D$ too. Was that a second secret of the machine?

The professor did what he had shown them in 5.1. He divided the old card by the shortest one, $(x-2)(x-3)=x^2-5x+6$:

$$x^3-7x^2+16x-12=(x-2)(x^2-5x+6)+0$$

Nothing was left, and the stoker's card was the shortest recipe with a detour.

It is always so. Let $k$ be any recipe that silences $T$, and divide it by $m_T$. We get $k=q\,m_T+r$, where $r$ is 0 or shorter than $m_T$. Now put the machine in. $k(T)$ is silent, and $q(T)\,m_T(T)$ is silent, because $m_T(T)$ is. So $r(T)$ is silent too. But $r$ is too short for that: no recipe shorter than $m_T$ silences $T$, except 0. So $r=0$, and $m_T$ divides $k$.

![Figure 4. A silent card divided by the shortest one. What is left would be silent and shorter still, so nothing is left.](figs/04-en.svg)

It also follows that there is only one shortest recipe. If there were two, each would divide the other. They would have the same degree, both would begin with 1 times the highest power, and so they would be equal.

With this Alice could check whether $(x-2)^2(x-3)$ is the shortest recipe of $J$. The shortest one must divide it. There are two factors of degree 2. The first is $(x-2)(x-3)$, and it left a $-1$ in the plate. The second is $(x-2)^2$, and it does not silence $e_3$, because $J-2I$ leaves $e_3$ as it is. The factors of degree 1 are contained in these two, so they do not give silence either. All three factors are needed.

::: {.verse}
**The Shortest One**

| Take any card that stops the hum,
| Divide it by the shortest one.
| The rest, if any, strikes it dumb
| And would be shorter. There is none.
:::

## What the shortest recipe knows

The roots of $m_T$ are the eigenvalues of $T$. If $v$ is not 0 and $Tv=\lambda v$, then $m_T(T)v=m_T(\lambda)v$, as we saw in 5.2. This is 0, so $m_T(\lambda)=0$.

The other way round, look at the entry that spoiled the tea. The card $(x-2)(x-3)$ makes $-e_1$ of $e_2$, which is not 0. One more factor $x-2$ silences it, so $J(-e_1)=2\,(-e_1)$, and $-e_1$ is an eigenvector for 2.

It works in this way for each root $c$. Take one factor $x-c$ out of $m_T$. The recipe that remains is too short to silence $T$, so there is a push $v$ of which it makes something that is not 0. The factor $x-c$ silences this something, and so it is an eigenvector for $c$.

But the shortest recipe knows more than the list of the eigenvalues. $D$ and $J$ have the same eigenvalues 2 and 3, and their shortest recipes are $(x-2)(x-3)$ and $(x-2)^2(x-3)$. No change of basis can make $D$ out of $J$, because it changes the plate and leaves the recipe as it is. Look at two beats: in $P^{-1}JP\,P^{-1}JP$ the two in the middle cancel, and $P^{-1}J^2P$ is left. It is the same for each power, so $p(P^{-1}JP)=P^{-1}p(J)P$ for each recipe $p$. If $p(J)=0$, this is 0 too.

## Without any plate

The draughtswoman never computes a plate of nine entries. She gives a push and writes down what the dials show. For $e_2$ in the machine $J$ this is $(0,1,0)$, then $(1,2,0)$, then $(4,4,0)$. The first two are independent. The third one is a mixture of them, $(4,4,0)=4\,(1,2,0)-4\,(0,1,0)$. So $x^2-4x+4=(x-2)^2$ is the shortest recipe for this one push.

| Push | What the dials show | Its shortest recipe |
| --- | --- | --- |
| $e_1$ | $(1,0,0)$, $(2,0,0)$ | $x-2$ |
| $e_2$ | $(0,1,0)$, $(1,2,0)$, $(4,4,0)$ | $(x-2)^2$ |
| $e_3$ | $(0,0,1)$, $(0,0,3)$ | $x-3$ |

Let $k$ silence the whole machine. Then it also silences $e_2$. Divide $k$ by $(x-2)^2$: the remainder silences $e_2$ and is shorter than the shortest recipe of $e_2$, so it is 0. In this way all three recipes of the table are factors of $k$. And a recipe that silences the three pushes of a basis silences each mixture of them. So one needs the shortest recipe in which all three are contained, their **least common multiple** $(x-2)^2(x-3)$. She has the recipe from a few readings and has not opened the box.

![Figure 5. The push on the second dial of J. The third reading is a mixture of the first two, and this mixture is the recipe (x − 2)².](figs/05-en.svg)

## The road so far

![Figure 6. How one comes to the shortest recipe.](figs/06-en.svg)

In a space of finite size each machine has one shortest recipe. It divides all others that silence the machine, and its roots are the eigenvalues. The power of a factor says how often this factor is needed.

Oliver made new tea, and this time he waited for the hummer. While the water was getting hot, he did a sum. For ten dials the proof needs 101 plates with 100 entries each, and it says nothing about where to look. Is there a recipe that one can read off the plate at once?

## The mathematical secret

> **Existence.** Let $T$ be an operator on a space $V$ of finite dimension $n\geq1$ over a field $F$. There is a polynomial $p\neq0$ over $F$ with $p(T)=0$.
>
> **The minimal polynomial.** Among these polynomials exactly one has the smallest degree and leading coefficient 1. It is $m_T$.
>
> **Division.** For each polynomial $p$ over $F$: $p(T)=0$ if and only if $m_T$ divides $p$.
>
> **Roots.** A number $\lambda$ in $F$ is a root of $m_T$ if and only if it is an eigenvalue of $T$.
>
> **Similar matrices** $A$ and $P^{-1}AP$ have the same minimal polynomial.

The notation $p(T)=0$ means that $p(T)$ is the operator that sends each vector to 0. Two matrices are similar if they belong to the same operator in two bases.

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |
| Existence | Ten plates with nine entries | Know that the search ends |
| $m_T$ | Silence, and then tea | Describe a machine by one card |
| $m_T$ divides $p$ | The stoker's old card | Test only a few recipes |
| Remainder | Silent and too short, so 0 | The step in the proof |
| Roots | The push $-e_1$ that was left is an eigenvector | Find eigenvalues |
| A power of a factor | $e_2$ goes to $e_1$ and then to 0 | See the 1 above the diagonal |

## Think about it

1. What are the shortest recipes of $\begin{pmatrix}3&0\\0&3\end{pmatrix}$ and of $\begin{pmatrix}3&1\\0&3\end{pmatrix}$?
2. In the plate $E$ of 3 by 3 each entry is 1. Compute $E^2$ and find the shortest recipe.
3. The derivative is a machine on the endless shelf of all polynomials in $x$ over the fractions. Why does no recipe other than 0 silence it?

::: {.answers}
**Answers.** 1. $x-3$ and $(x-3)^2=x^2-6x+9$. In the second one $A-3I$ has a 1 in the corner, and its square is 0. 2. Each entry of $E^2$ is $1+1+1=3$, so $E^2=3E$, and $x^2-3x=x(x-3)$ silences $E$. A recipe $x-c$ is not enough, because $E$ is not a multiple of $I$. 3. Let $a_jx^j$ be the lowest term of a recipe that is really there. Give it the push $x^j$. After $j$ beats this is $1\cdot2\cdots j$, a number that is not 0, and more beats give 0. So the result is $a_j$ times this number, and the machine hums.
:::

## History notes

**A shipbuilder counts swings.** Aleksei Krylov was a Russian naval engineer. In 1898 he received the gold medal of the Institution of Naval Architects in London. As a naval officer he was once reprimanded, because in a speech he had asked the others to join his fight against "the rut in shipbuilding". In 1931 he published a paper on the frequencies of small oscillations. The usual way was to write out a determinant with an unknown in it. For more than five variables, he said, this was completely unrealizable in a direct way. So one should use methods that avoid the full determinant, and he gave one. It starts with one push, notes the readings beat after beat and looks for the mixture that gives 0, as the draughtswoman did with $e_2$.

*Source: J. J. O'Connor and E. F. Robertson, "Aleksei Nikolaevich Krylov", MacTutor History of Mathematics Archive.*
