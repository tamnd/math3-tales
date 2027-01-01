---
title: No Need to Go Abroad
form: 2
quote: "I have been looking for my glasses in four countries. They were on my nose, but I did see a good deal."
by: "A traveller, back at home"
---

In Oliver's suitcase were two pairs of socks, a cheese sandwich and the number $i$. He put it down in front of the iron door, next to Euclid, and said goodbye to everybody. On the hooks hung two new plates, this time with only four numbers each. Oliver had found a key for them, but it had an $i$ on its bits. The silver key of the pattern maker can be set to real numbers and to nothing else. So he had to go abroad, to the land of the complex numbers, and have a key cut there. The train left at four.

Does a key that exists abroad have to be fetched there?

![Figure 1. Two new plates, the old cat and a suitcase.](figs/01-en.svg)

## Two plates without a root

$$A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\qquad B=\begin{pmatrix}1&-2\\1&-1\end{pmatrix}$$

| | Left plate $A$ | Right plate $B$ |
|---|---|---|
| One beat makes of $(a,b)$ | $(-b,\,a)$ | $(a-2b,\,a-b)$ |
| Two beats make | $(-a,-b)$ | $(-a,-b)$ |
| Shortest recipe | $x^2+1$ | $x^2+1$ |

The left machine is the quarter turn. The right one goes from $(1,0)$ to $(1,1)$ and on to $(-1,0)$. That does not look like a turn, and yet two beats change every sign here, too. For both $x^2+1$ is the recipe, and with real numbers it cannot be split. So at home neither of them has a stair or a diagonal plate. Abroad both have one, and it is the same for both, with $i$ and $-i$ on the diagonal. Two machines with the same plate are one machine, said Oliver, so these two are one machine abroad, and the key must contain $i$, or else where would the $i$ come from?

![Figure 2. Two beats of each machine, starting from (1, 0). After two beats both show (−1, 0).](figs/02-en.svg)

The rule of the door is the old one. A key $S$ turns if $SA=BS$, and it opens if in addition it loses nothing, so if its determinant is not $0$. Oliver's key had the columns $(1,\,i)$ and $(1-2i,\,1-i)$. The second is what the right machine makes out of the first in one beat. This key turns, and its determinant is $(1-i)-i\,(1-2i)=-1-2i$. That is not $0$. Abroad there is nothing wrong with it.

## The key in two halves

Alice asked to see the key before it went into the suitcase. Each number on it has a real part and a part with $i$. She sorted them.

$$S=\begin{pmatrix}1&1-2i\\i&1-i\end{pmatrix}=\begin{pmatrix}1&1\\0&1\end{pmatrix}+i\begin{pmatrix}0&-2\\1&-1\end{pmatrix}$$

She called the two halves $S_1$ and $S_2$. The equation $SA=BS$ now says that $S_1A+i\,S_2A$ is equal to $BS_1+i\,BS_2$. On the plates $A$ and $B$ there are only real numbers. So nothing can pass from one half to the other, and the real parts must agree by themselves, and so must the parts with $i$:

$$S_1A=BS_1\qquad\text{and}\qquad S_2A=BS_2$$

Each half turns in the lock. And each half has only real numbers on it. The first has the determinant $1$, the second $2$. So both would open the door, and no $i$ is needed. Oliver had been carrying the home key in his foreign key all the time.

![Figure 3. Oliver's key and its two halves. Both halves turn, and both lose nothing.](figs/03-en.svg)

::: {.verse}
**The Suitcase**

| Two pairs of socks, a piece of cheese,
| The number i on top.
| "I'm off abroad to cut some keys!"
| The cat did not say stop.
|
| She took his key and broke it through,
| One half with i, one plain.
| Each half could turn, and both would do,
| And he unpacked again.
:::

## Two broken halves

"Wait," said the pattern maker, before he could put it into the lock. Was this luck? If it does not work each time, there will be a suitcase in her store every week.

A fair question. Take a machine that doubles dial 1 and triples dial 2, and hang its plate on both hooks. The key with $1$ and $i$ on the diagonal turns and opens, abroad. Its halves are

$$S_1=\begin{pmatrix}1&0\\0&0\end{pmatrix}\qquad S_2=\begin{pmatrix}0&0\\0&1\end{pmatrix}$$

Both of them turn. But the first forgets dial 2, and the second forgets dial 1. So neither of them opens the door. What would you do with them?

Alice put them together again, but without the $i$. She took the first half and added $t$ times the second, with a real number $t$. Since each half turns, such a mixture turns too. Its determinant is $t$. So with $t=1$ one gets the key with $1$ and $1$, and any other $t$ will do as well, but not $0$.

Can it happen that no $t$ works at all? The determinant of $S_1+t\,S_2$ is a polynomial in $t$. For $t=i$ it is not $0$, for there it is the determinant of the foreign key. So it is not the polynomial $0$, and a polynomial that is not $0$ has only a few roots, at most as many as its degree. The real numbers are many more. So some real $t$ is left, and it gives a key for home. For the plates on the door the polynomial is $(1-t)^2+t^2$, and it has no real root at all.

![Figure 4. The determinant of the mixture for the pair on the door and for the broken halves. For the broken halves it is a straight line, and only t = 0 gives a bad key.](figs/04-en.svg)

## The list stays at home

This is one reason, and it has a weak spot. Oliver found it at once, for he wanted to go on his journey after all. What if there are not enough numbers at home? There are fields with two numbers only, and with two numbers one has soon tried every $t$.

But for this there is the label. How did one get it? One tidied $xI-A$ with plus, minus, times and divided by. Whoever starts with numbers from home and uses only these four gets numbers from home again. There is no step at which an $i$ could come in. Abroad one may tidy in the same way, move by move, and we know from 7.3 that the result does not depend on the way. So the label abroad is the label at home.

The rest is a short chain. If two plates have a key abroad, they have the same label abroad. Then they have the same label at home. And plates with the same label at home have a key at home, as we saw in 7.5. This holds for each field and each larger field around it, however few numbers there are.

| | At home, in $\mathbb R$ | Abroad, in $\mathbb C$ |
|---|---|---|
| Label of $A$ and of $B$ | $x^2+1$ | $x^2+1$ |
| Shortest recipe | $x^2+1$ | $x^2+1$ |
| Pieces under the shears | $x^2+1$ | $x-i,\ x+i$ |
| Arrows that stay on their line | none | such as $(1,-i)$ for $A$, $(1+i,1)$ for $B$ |
| Are $A$ and $B$ one machine? | yes | yes |

So a journey does show something new. Abroad one can cut $x^2+1$, and one finds eigenvectors. To decide whether two plates are one machine, nobody has to leave.

![Figure 5. What changes at the border and what does not.](figs/05-en.svg)

This is useful when one calculates. If there are only fractions on two plates, one can answer the question with fractions alone. One needs no root, and so one need not round a root either. In 7.3 we saw what one wrong digit can do.

## Where it goes wrong

Home must be a field, a place where one may divide. Oliver asked about a smaller home, with whole numbers only. There he was right at last.

Take the plate with $1$ and $-1$ on the diagonal. It changes the sign of dial 2. And take the plate that exchanges the two dials. Both have the recipe $x^2-1$, and with fractions both are one machine. A key must have the columns $(a,a)$ and $(b,-b)$, since the exchange has to leave the first one as it is and turn the sign of the second. Its determinant is $-2ab$. If the way back $S^{-1}$ had whole numbers only, both determinants would be whole numbers, and their product is $1$. So each would be $1$ or $-1$, but $-2ab$ is even. No key of this kind has a way back without fractions. With $a=b=1$ the reading $(1,0)$ on the right would be $(\tfrac12,\tfrac12)$ on the left.

![Figure 6. The key with a = b = 1 turns whole readings into whole readings, but it reaches only every second point.](figs/06-en.svg)

But in 7.3 we tidied tables of whole numbers, and it worked. Why not here? There each entry was a number, and one whole number can be divided by another with a smaller remainder. In $xI-A$ the entries are recipes. To divide $x^2$ by $2x$ with a shorter remainder one needs $\tfrac12$, and that is not at home here.

## The road so far

![Figure 7. From a suitcase to an open door.](figs/07-en.svg)

::: {.verse}
**At Home**

| The list is made with plus and times,
| With minus and divide.
| Start out with numbers found at home:
| No others get inside.
|
| Abroad the shears cut what was whole,
| And eigenlines come through.
| But if a key will open there,
| One here will open too.
:::

Oliver set the four bits to $1,1,0,1$. The key turned, and the iron door swung open. They all went through it, with the suitcase.

They were standing in the pattern store. It was the same one, seen from the other end. There was the bench machine, and on the wall hung the shears. Far at the back stood an open iron door, and on the mat in front of it sat a black cat with his back to them. He had not moved. Oliver sat down on his suitcase and ate the sandwich.

On the bench somebody had laid out a few small plates for visitors, and the notice about the one knock had not come back. Which of them will you wake with a single knock?

## The mathematical secret

> Let $F$ be a field inside a larger field $K$, and let $A$ and $B$ be $n\times n$ matrices over $F$.
>
> 1. The invariant factors of $A$ over $K$ are the same as over $F$. So the minimal polynomial is the same, too.
> 2. If there is an invertible $S$ over $K$ with $SA=BS$, then there is also one over $F$.
>
> **Reason.** Tidying $xI-A$ over $F$ uses only calculations in $F$. The result is a Smith normal form over $K$ as well, and there is only one. So equal lists over $K$ are equal lists over $F$, and these give a key over $F$.
>
> **Direct reason for $\mathbb R$ and $\mathbb C$.** Let $S=S_1+i\,S_2$ with real $S_1$, $S_2$. Then $S_1A=BS_1$ and $S_2A=BS_2$. The polynomial $\det(S_1+t\,S_2)$ is not $0$ for $t=i$, so it has only finitely many roots, and some real $t$ gives an invertible key.
>
> **Warning.** What depends on the field is the factorization, and with it the elementary divisors, the eigenvectors and the Jordan form. For whole numbers in place of a field, statement 2 is false.

How to read the signs: $F$ is home and $K$ is abroad, for example $\mathbb R$ and $\mathbb C$, or the fractions $\mathbb Q$ and $\mathbb R$. "Over $F$" means that all numbers, also those of $S^{-1}$, come from $F$. The number $i$ has the square $-1$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Two halves of a key | The suitcase unpacked | Get rid of the $i$ |
| Mixture $S_1+t\,S_2$ | Two broken halves make a whole | Repair a key with a good $t$ |
| The label stays | Four tools, no way over the border | Decide at home |
| What does change | The shears abroad | Cutting and eigenvectors need the field |
| Whole numbers | Every second point | Without dividing it can fail |

## Think about it

1. Find another key for the plates on the door. Take $w=(0,1)$ as the first column and one beat of the right machine as the second.
2. Two plates with fractions on them have a key with $\sqrt2$ on its bits. Is there a key with fractions only?
3. The plate with the rows $0,2$ and $1,0$ has the recipe $x^2-2$. Does it have a diagonal plate over the fractions? And over the real numbers?

::: {.answers}
**Answers.** 1. One beat makes $(-2,-1)$ out of $(0,1)$. The key has the columns $(0,1)$ and $(-2,-1)$, and its determinant is $0\cdot(-1)-(-2)\cdot1=2$. It is the second half of Oliver's key. 2. Yes. Home is $\mathbb Q$, abroad is $\mathbb R$, and the label does not change at the border. 3. Over the fractions no, for no fraction has the square $2$. Over the real numbers yes, with $\sqrt2$ and $-\sqrt2$.
:::

## History notes

**Abroad and back.** Rafael Bombelli lived in Italy in the sixteenth century. He wrote down the rules for calculating with square roots of negative numbers. At first he did not trust them himself. To many it would seem an extravagant thing, he wrote, and to him, too, it had once appeared "more sophistic than true". But then he showed what they are good for. The formula for equations of degree three sometimes gives an expression with such roots, and with his rules one still gets the right real solution out of it. The calculation leaves the real numbers and comes back to them.

*Source: MacTutor History of Mathematics, "Rafael Bombelli".*
