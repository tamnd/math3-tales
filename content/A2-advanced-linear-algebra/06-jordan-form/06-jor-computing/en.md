---
title: The Last Digit
form: 2
quote: "Your scales were never broken. They were only polite. We have cured them of it."
by: "The repair shop for scales, on the back of the bill"
---

The scales came back on Friday with a bill, an apology, and four digits behind the point that they had not had before. Edmund was pleased and took the next plate of his catalogue. He laid its four entries on the scales, one after the other and each of them twice, as he does with everything. The first three said $1.0000$ both times. Then came the one at the bottom left. The scales said $0.0000$, and the second time they said $0.0001$.

In all his years two weighings had never disagreed. Edmund had weighed twice in order to be right twice, and he had no plan for this. Now there were two plates on the counter, one for each weighing:

$$A=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad B=\begin{pmatrix}1&1\\0.0001&1\end{pmatrix}$$

He had to print the stairs of this machine in the catalogue by the evening. Does it matter which of the two he takes?

![Figure 1. The same number, weighed twice. Nobody can say which of the two it is.](figs/01-en.svg)

## A ten-thousandth, and the stair is gone

Alice did not see why he was so pale. "The two differ by a ten-thousandth," she said. "So their stairs will differ by about a ten-thousandth too." This is how it goes with most things. If you cut a shelf a hair too short, you get a shelf that is a hair too short.

Plate $A$ is quickly done. Its only number is $1$. What is left of $(x,y)$ without the stretching is $(y,0)$, and then $(0,0)$. So the calls are $2,1,0$, and $A$ is one stair with two steps.

For plate $B$ we ask for the eigenvalues. The characteristic polynomial is

$$(t-1)^2-1\cdot0.0001=(t-1)^2-0.01^2,$$

and it is $0$ for $t=1.01$ and for $t=0.99$. These are two different numbers, so there are two eigenvectors. Let us test them. $B$ turns $(1,\ 0.01)$ into $(1.01,\ 0.0101)$, and that is $1.01$ times the arrow. It turns $(1,\ -0.01)$ into $(0.99,\ -0.0099)$, and that is $0.99$ times the arrow. So $B$ is diagonalizable. It has no stair of two steps at all, but two single steps.

| | First weighing, $A$ | Second weighing, $B$ |
|---|---|---|
| Bottom left | $0$ | $0.0001$ |
| The numbers | $1$ and $1$ | $1.01$ and $0.99$ |
| Arrows that keep their direction | one line, through $(1,0)$ | two lines, through $(1,0.01)$ and $(1,-0.01)$ |
| Stairs | one with two steps | two with one step |

Alice looked at the table twice. The plate had moved by a ten-thousandth. Its numbers had moved by a hundredth, which is a hundred times as much. And the stair was in two pieces.

![Figure 2. Above: the two arrows of plate B, drawn as they are. One can hardly tell them apart. Below: the same arrows with all heights fifteen times larger.](figs/02-en.svg)

## The post brings it back

Why a hundredth? We take the $1$ out of both plates and look at what is left. In $A$ it is the stair: what lies on step 2 falls to step 1, and what lies on step 1 falls to the ground and is lost. In $B$ the last part is different. Each beat turns $(x,y)$ into $(y,\ 0.0001x)$. So what falls from step 1 is not lost. A ten-thousandth of it turns up again on step 2.

"Returned to sender," said the postman. "We keep back the rest as a fee."

Follow a push twice. It falls from step 2 to step 1 and is then carried up again, or the other way round. So after two beats each part has gone round once, and all of it has become $0.0001$ times as large. Now suppose that some arrow only gets stretched by this, by the factor $s$ at each beat. Two beats stretch it by $s^2$. So $s^2=0.0001$, and that is why $s$ is $0.01$ or $-0.01$. One beat alone does not make the push ten thousand times smaller. It makes it a hundred times smaller, and the next beat does the same once more.

![Figure 3. The stair of plate B, with its return. What falls from step 1 comes back to step 2, a ten-thousandth of it. After two beats everything has gone round once.](figs/03-en.svg)

On a stair with $n$ steps it is the same, only that one round takes $n$ beats. We call the small number at the bottom left $\varepsilon$. This is the Greek letter epsilon, and it is often used for something small. After $n$ beats everything has been multiplied by $\varepsilon$. So each stretching factor $s$ has

$$s^n=\varepsilon.$$

Each such $s$ does occur, and its arrow is $(1,\ s,\ s^2,\ldots,\ s^{n-1})$. One beat moves these numbers one place to the left and brings $\varepsilon\cdot1=s^n$ in at the end, and that is $s$ times the arrow. Over the complex numbers there are $n$ different roots, and they lie on a circle around $0$. So a stair with $n$ steps falls apart into $n$ single steps.

![Figure 4. Eight numbers where there was one. The stair has eight steps for the number 0, and the small number in the corner is a hundred-millionth. The circle has the radius 0.1.](figs/04-en.svg)

The longer the stair, the worse it gets. Many computer programs keep about sixteen digits, so an entry near $1$ can be wrong by about $10^{-16}$. This is what such a fault does if it sits in the corner of a stair:

| Steps $n$ | Fault in the plate | Its numbers move by |
|---:|---:|---:|
| 2 | $10^{-16}$ | $10^{-8}$ |
| 4 | $10^{-16}$ | $10^{-4}$ |
| 8 | $10^{-16}$ | $0.01$ |
| 16 | $10^{-16}$ | $0.1$ |

Check the last line: $0.1$ multiplied by itself sixteen times is $10^{-16}$.

![Figure 5. How far the numbers move if the fault is ten to the power −16. Each line up is a hundred times more. The shortest stair moves least.](figs/05-en.svg)

## Better scales

"Then I shall need more digits," said Edmund, and he was already writing to the repair shop.

Suppose that the scales had eight digits. They would say $0.00000000$ and then $0.00000001$, and the numbers of the second plate would be $1.0001$ and $0.9999$. With sixteen digits they would differ from $1$ by $10^{-8}$. So the numbers come nearer and nearer to $1$. But the stair does not come back little by little. However small the fault is, if it is not $0$, there are two single steps.

Could the $1$ above the diagonal at least become smaller, until nobody minds? It cannot. In a Jordan block there is a $1$, or there is no stair. Even $\begin{pmatrix}1&0.0001\\0&1\end{pmatrix}$ has a whole stair with two steps. Without the stretching it turns $(0,1)$ into $(0.0001,\ 0)$, and that falls to $0$. Take just these two vectors as the steps. Then each falls exactly onto the next one, and in this basis the entry is $1$. So between one stair and two steps there is nothing in the middle. One says: the Jordan form is **not continuous**. A change of the plate that is as small as you like can make it jump.

::: {.verse}
**Finer Scales**

| Nought the needle showed, and so
| Edmund had a stair.
| Then a one stood in the row,
| And it was not there.
|
| Buy a finer pair, and try:
| Seven noughts, and then
| In the last place, small and shy,
| Sits a one again.
:::

Oliver had not said a word all morning. "Then we cannot know," he said now. "Not with these scales and not with better ones. If a dial shows $0.0000$, there can always be something behind the last digit."

He waited for somebody to correct him. Nobody did. Professor Abel turned to a new page and wrote down the sentence, with Oliver's name beside it.

In one direction, however, one can sometimes know. Suppose that no fault of the size that the scales allow can make two numbers of the plate equal. Then there is surely no stair with two steps. But this has to be worked out from the entries, as in question 3 below. It is not enough that the numbers look well apart. A stair with $52$ steps for the number $0$ and the fault $2^{-52}$ in its corner has $0.5$ and $-0.5$ among its numbers, and that fault is smaller than a thousandth of a millionth of a millionth. So measured entries can sometimes prove that there is *no* stair. They can never prove that there is one. Each plate with a stair has plates without one as close to it as you like: change the numbers on the diagonal of its Jordan form by a few different grains, and they are all different.

## Two drawers

So were the last five tales for nothing? Edmund's counter has two drawers, and they answer this.

In the upper drawer lie **exact** plates. Their entries are whole numbers, fractions or letters, and nobody has measured them. The plate behind the curtain was of this kind, and Number Eight is. So is the plate that takes the derivative of a polynomial, and each plate in a proof. Here one counts ranks exactly and gets the stairs, and there is no last digit. If somebody says that the entry *is* $0.0001$, this is exact too, and then there are two single steps.

In the lower drawer lie **measured** and **rounded** plates. Here one does not ask for the stairs but asks another question: how far is it to a plate that loses a direction? That can be answered, and the answer changes only a little if the plate does. The singular values tell it (A1, Chapter 13). Which number does one take away first? The eigenvalues $1.01$ and $0.99$ both carry a large fault, but in their mean it cancels, and the mean is $1$. For $B-I$ the singular values are $1$ and $0.0001$. So at the distance $0.0001$ there is a plate of rank 1, namely $A-I$. Then you must say yourself which distance still counts as $0$ for you. That is called a **tolerance**, and it belongs in the answer. Programs that compute eigenvalues mostly leave the stairs alone. They turn the axes, and keep them at right angles, until there are only zeros below the diagonal. This is the Schur form, and it has its place in Chapter 9.

![Figure 6. Two drawers. Above, the plates that one knows exactly. Below, the plates that one has measured.](figs/06-en.svg)

Edmund printed: "One stair with two steps, as far as we can weigh." Professor Abel would let this pass only with the tolerance beside it, so Edmund added that a ten-thousandth counts as nothing in this house. Then he weighed the entry a third time, to be fair to both sides. It said $0.0000$. He went to bed content, with two votes against one.

## The road so far

![Figure 7. The road so far.](figs/07-en.svg)

There was a letter under the door the next morning, and this time it had not come by post. The neighbour from the floor below had pushed it through himself. Edmund had sold him a stair with the number $0.9$ and had promised in writing that at each beat only nine tenths of the noise are left. "It gets *louder*," wrote the neighbour. Can something grow if at each beat a tenth is taken away?

## The mathematical secret

> **A stair with a fault.** Let $n\geq2$ and $\varepsilon\neq0$. Take the block $J_n(\lambda)$ and put $\varepsilon$ in the corner at the bottom left. The new matrix has the characteristic polynomial $(t-\lambda)^n-\varepsilon$.
>
> **How far the numbers move.** Over the complex numbers it has $n$ different eigenvalues, all at the distance $|\varepsilon|^{1/n}$ from $\lambda$. So it is diagonalizable.
>
> **Not continuous.** So the Jordan form of a matrix can jump although its entries change as little as you like. From rounded entries one cannot prove that there is a block of size $2$ or more.
>
> **What one does instead.** For exact entries one computes the Jordan form with exact numbers. For rounded ones one uses singular values and the Schur form, together with a tolerance.

$|\varepsilon|^{1/n}$ is the positive number that gives $|\varepsilon|$ if one multiplies it by itself $n$ times. If $\varepsilon$ is less than $1$ and $n$ is large, it is much greater than $|\varepsilon|$. Over the real numbers some of the $n$ eigenvalues are missing as soon as $n$ is $3$ or more. With $-0.0001$ in place of $0.0001$ they are missing already for $n=2$, because $(t-1)^2=-0.0001$ has no real solution.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A fault in the corner | The post carries a little of it back to the top step | One round takes $n$ beats, so $s^n=\varepsilon$ |
| $\varepsilon^{1/n}$ | Eight numbers on a circle where there was one | It says how far the numbers of a stair move |
| Not continuous | One stair or two steps, and nothing in the middle | No scales can prove that there is a stair |
| Two drawers | Exact plates above, measured ones below | One knows which question to ask |

## Think about it

1. The scales say $1$, $1$ and $1$, and at the bottom left $0.0004$. Which eigenvalues does this plate have, and which directions does it keep?
2. A stair with three steps for the number $0$ gets $0.001$ in its corner. How far do its eigenvalues move? How many of them are real?
3. Somebody has measured the plate $\begin{pmatrix}2&5\\0&3\end{pmatrix}$. Each entry may be wrong by up to $0.0001$. Can the true plate have a stair with two steps?

::: {.answers}
**Answers.**

1. $(t-1)^2=0.0004=0.02^2$, so they are $1.02$ and $0.98$. The directions are those of $(1,\ 0.02)$ and $(1,\ -0.02)$.
2. $s^3=0.001$, so all three are at the distance $0.1$ from $0$. Only one of them is real, $0.1$ itself. The other two lie on the circle with radius $0.1$.
3. No. For the plate with the rows $a,b$ and $c,d$ the two eigenvalues are equal only if $(a-d)^2+4bc=0$. Here $a-d$ lies between $-1.0002$ and $-0.9998$, so its square is at least $0.9996$. And $4bc$ is at least $-4\cdot5.0001\cdot0.0001$, which is greater than $-0.0021$. The sum stays positive.
:::

## History notes

**A hard question for a computer.** In October 1976 Gene Golub and James Wilkinson published an article of forty-two pages in the SIAM Review. Its title is "Ill-Conditioned Eigensystems and the Computation of the Jordan Canonical Form". They write that in the presence of rounding errors one cannot even determine whether or not a matrix is defective, that is, whether it has a stair with more than one step. They discuss several methods all the same. Beside these they set another way: compute for the rooms of the matrix a basis that is well defined, usually one with right angles, and leave the stairs alone.

*Source: G. H. Golub and J. H. Wilkinson, SIAM Review 18 (1976), pages 578 to 619, abstract.*
