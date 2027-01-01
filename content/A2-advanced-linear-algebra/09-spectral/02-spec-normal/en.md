---
title: Forward and Back, Back and Forward
form: 2
quote: "I give back everything that I am lent. Whether it comes home in the same shape is a matter for the lawyers."
by: "The partner machine, in its letter of application"
---

The turner's bread was the only thing in the shop that ever went for a walk. It lay on the bench, on which somebody had drawn squares with chalk, one hand wide, and beside it two castings were screwed to the wood. Whatever lay on the place $(x,y)$, the first machine moved to $(x+y,\,y)$ with a small steel arm.

$$A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$$

"And the second one is its partner," said the turner. "Same casting, but the plate lies on its side."

## The partner is no undoer

Chapter 8 gives each machine a **partner**. In the plate the rows become columns, and if there are complex numbers, $i$ becomes $-i$. The partner of $A$ is written $A^{*}$, and its book name is the adjoint. It has one duty: $\langle A^{*}\mathbf u,\mathbf v\rangle=\langle\mathbf u,A\mathbf v\rangle$ for all pushes. So instead of measuring $\mathbf u$ against the answer $A\mathbf v$, one can measure $A^{*}\mathbf u$ against the push $\mathbf v$ itself. For the bench this gives

$$A^{*}=\begin{pmatrix}1&0\\1&1\end{pmatrix}$$

and $(x,y)$ goes to $(x,\,x+y)$.

Oliver was sure what a partner is for. One machine takes the bread away, and the other brings it back. The turner put the bread on $(1,0)$ and pressed the pedal. The first machine reached out, thought about it, and put the bread down on $(1,0)$, for $1+0$ is $1$ and the other number was $0$. Then the partner came. It had nothing to bring back, and brought it all the same, to $(1,1)$. There sat Euclid, the cat, and the walk of the bread was over.

![Figure 1. The bread lies on (1, 0). The machine leaves it there, and the partner takes it to (1, 1).](figs/01-en.svg)

Something that brings every push back is an inverse, and that is another thing. For this bench the inverse would send $(x,y)$ to $(x-y,\,y)$. A machine whose partner is also its inverse is called unitary, and Chapter 8 showed that these are the machines that keep all lengths. This one does not: it makes $(0,1)$ longer.

![Figure 2. The machine pushes a square over to the right. Its partner pushes the same square up.](figs/02-en.svg)

## Two orders

The turner had a new piece of bread and pressed the pedal the other way. Now the partner went first and the machine second. From $(1,0)$ the bread came to $(1,1)$ and from there to $(2,1)$. So the order makes a difference.

![Figure 3. From the same start, the two orders lead to two places.](figs/03-en.svg)

Alice took the chalk and multiplied the plates, once for each order. (The machine that works first stands on the right.)

$$A^{*}A=\begin{pmatrix}1&1\\1&2\end{pmatrix},\qquad AA^{*}=\begin{pmatrix}2&1\\1&1\end{pmatrix}.$$

With the quarter turn $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ she had less to write. Its partner turns a quarter back, and in both orders one ends where one began.

"Then there are two kinds of castings," said Alice. "Those that don't care which of the two goes first, and those that do."

Professor Abel, who had been looking at the square on its nail, said that the first kind is called **normal**. Oliver thought this was an insult to the others. But the word does not mean "usual" here. It goes back to *norma*, which is Latin for the tool on the nail. That is only where the word comes from. What these machines do with right angles must be seen from the machines themselves, and the next tale does this.

## Three knocks

The turner did not like to multiply plates. He gave the same push to the machine and to its partner and compared how long the two answers were. Pythagoras gives the squares of the lengths, and these are enough.

| Push | Machine $A$, squared length | Partner $A^{*}$, squared length |
|---|---|---|
| (1, 0) | (1, 0), so 1 | (1, 1), so 2 |
| (0, 1) | (1, 1), so 2 | (0, 1), so 1 |
| (1, 1) | (2, 1), so 5 | (1, 2), so 5 |

One of these knocks would have fooled him, the last one. But the first is enough to know that this machine is not normal, for here is what the lengths have to do with the two orders. The squared length of an answer is $\langle A\mathbf v,A\mathbf v\rangle$. Send the left $A$ over to the other side as the partner, and it becomes $\langle\mathbf v,A^{*}A\mathbf v\rangle$. In the same way the partner's answer has the squared length $\langle\mathbf v,AA^{*}\mathbf v\rangle$. If the two orders give the same plate, the two lengths are the same at every push.

![Figure 4. Give the machine and its partner every push of length 1. The distance from the middle is the length of the answer. The two curves meet in four directions only.](figs/04-en.svg)

Is the other direction true too? Suppose that all lengths agree. Look at the difference of the two plates. For the bench it is

$$S=A^{*}A-AA^{*}=\begin{pmatrix}-1&0\\0&1\end{pmatrix},$$

and in general, with real numbers, it has the form $S=\begin{pmatrix}a&b\\b&d\end{pmatrix}$. The two corners are equal because $A^{*}A$ is its own partner: the partner of a product is the product of the partners in the other order, so $(A^{*}A)^{*}=A^{*}A$, and the same holds for $AA^{*}$.

The difference of the two squared lengths at a push $\mathbf v=(x,y)$ is

$$\langle\mathbf v,S\mathbf v\rangle=ax^2+2bxy+dy^2.$$

The push $(1,0)$ makes $a$ of this, the push $(0,1)$ makes $d$, and $(1,1)$ makes $a+2b+d$. For the bench these are $-1$, $1$ and $0$, as in the table. If all three differences are $0$, then $a$ is $0$, $d$ is $0$, and so is $b$. Nothing is left of the plate, and the two orders agree.

So with two dials and a real plate three knocks decide everything. With more dials one knocks on each dial alone and on each pair of dials together, because each number of $S$ off the diagonal belongs to one pair. (If the plate has complex numbers, each pair also needs a second knock, such as $(1,i)$.) The turner had been knocking in this way for thirty years.

::: {.verse}
**One Knock Each**

| One knock for the engine, the same for its mate,
|     Then measure the length of reply.
| If one answer's short and the other is great,
|     You've finished; you needn't ask why.
|
| If equal, go on to the next dial, and then
|     Try two dials together, no less.
| Each pair must be equal, again and again,
|     Before you may answer with yes.
:::

## Who may have the mark

The turner wanted to put a mark on the castings that pass. Which are they? Alice put together three kinds that she knew from Chapter 8, and Oliver was content with the list.

| Kind | Rule | Example | Why the order does not matter |
|---|---|---|---|
| self-adjoint | $A^{*}=A$ | $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ | both orders are $A$ times $A$ |
| skew | $A^{*}=-A$ | $\begin{pmatrix}0&-2\\2&0\end{pmatrix}$ | both orders are $-A$ times $A$ |
| unitary | $A^{*}A=I$ | $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | both orders do nothing |

Then the turner took a casting from the shelf with the plate $B=\begin{pmatrix}1&-1\\1&1\end{pmatrix}$. It is none of the three. Its partner is neither $B$ nor $-B$, and it makes the push $(1,0)$ longer, to $(1,1)$. But the three knocks give the squared lengths $2$ and $2$, $2$ and $2$, $4$ and $4$. The machine makes each arrow $\sqrt2$ times as long and turns it by half a right angle, and the partner makes it as long and turns it back. So it is normal, and the list of three kinds was not the full list.

![Figure 5. The normal machine B and its partner. The two answers to (1, 0) are equally long, and they are turned by equal angles to the two sides.](figs/05-en.svg)

Alice wanted to know whether a line that is kept by such a machine is kept by its partner too. Among real pushes $B$ keeps none, so she tried $(1,-i)$, as with the quarter turn:

$$\begin{gathered}B\,(1,-i)=(1+i,\ 1-i)=(1+i)\cdot(1,-i),\\ B^{*}(1,-i)=(1-i,\ -1-i)=(1-i)\cdot(1,-i).\end{gathered}$$

The line is the same, and the number is the conjugate. This is so for every normal machine. Take $\lambda$ times the push away from the answer, which is the machine $B-\lambda$. Its partner is $B^{*}-\overline\lambda$, and the two orders give

$$\begin{gathered}(B^{*}-\overline\lambda)(B-\lambda)=B^{*}B-\lambda B^{*}-\overline\lambda B+|\lambda|^2,\\ (B-\lambda)(B^{*}-\overline\lambda)=BB^{*}-\lambda B^{*}-\overline\lambda B+|\lambda|^2.\end{gathered}$$

Only the first terms could differ, and for a normal $B$ they are equal. So $B-\lambda$ is normal too. Now if $B$ multiplies a push by $\lambda$, then $B-\lambda$ makes an answer of length $0$ from it. So the partner's answer has length $0$ too, and that means that $B^{*}$ multiplies the push by $\overline\lambda$. The bench cannot do this. It keeps the line of $(1,0)$, and its partner had taken the bread away from there.

Oliver had two normal castings in his hands by now, the swap $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ and the quarter turn to the right, $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$. He bolted them side by side so that their answers were added. The sum is $\begin{pmatrix}0&2\\0&0\end{pmatrix}$. On $(1,0)$ it answers with nothing at all, and its partner with $(0,2)$, so the sum is not normal. A product can fail too. Let $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ work first and the swap after it. Both are their own partners, but together they are $\begin{pmatrix}0&0\\1&0\end{pmatrix}$, which gives $(0,1)$ on the push $(1,0)$, while its partner gives nothing.

## The back of the shelf

At the back of the shelf stood a casting of **Number Eight**. That is a big machine with eight dials at the bottom of the Dark Works. A push for it is a list of eight numbers, and nobody can draw what it does. But its plate comes apart into four blocks which leave each other in peace, and so one can knock on each block for itself.

![Figure 6. The plate of Number Eight. Empty places are 0. The four blocks have nothing to do with each other.](figs/06-en.svg)

| Dials | What the block does | Knock | Squared lengths, machine and partner | Normal? |
|---|---|---|---|---|
| 1, 2, 3 | a stair: 3 to 2, 2 to 1, 1 is gone | dial 1 | 0 and 1 | no |
| 4 | what is there is gone | dial 4 | 0 and 0 | yes |
| 5, 6 | quarter turn | 5; 6; both | 1, 1; 1, 1; 2, 2 | yes |
| 7, 8 | plate 0 −1 over 1 −1 | 7; 8; both | 1, 1; 2, 2; **1, 5** | no |

Look at the last line. Dial 7 alone sounds right, dial 8 alone sounds right, and only the two together tell that something is wrong. The knock $(1,1)$ gives $(-1,0)$ on one side and $(1,-2)$ on the other.

So Number Eight as a whole is not normal, and one failing knock was enough to know this. To say yes instead, one would have needed every knock inside a block: $6$ for the block with three dials, $1$ for dial 4, and $3$ for each block with two, which makes $13$. A plate with eight dials that does not come apart needs more, namely $8$ single dials and $28$ pairs.

![Figure 7. Squared lengths for the knocks on dials 7, 8 and both. The first two knocks see no difference.](figs/07-en.svg)

## The road so far

![Figure 8. What the three knocks decide.](figs/08-en.svg)

The turner took the chalk and put a small right angle on each casting that had passed. There were not many. Then he did something that he had not done for years. He clamped one of them, put his mug of tea on the bed of the lathe, and switched on.

The knocks show only that two lengths are always equal. Why should a machine of this kind have a set-up with nothing but right angles, and why should the others have none?

## The mathematical secret

> **Normal:** an operator $T$ on an inner product space of finite dimension is normal if $T^{*}T=TT^{*}$.
>
> **The test of lengths:** $T$ is normal if and only if $\|T\mathbf v\|=\|T^{*}\mathbf v\|$ for each vector $\mathbf v$.
>
> **Kept lines:** if $T$ is normal and $T\mathbf v=\lambda\mathbf v$, then $T^{*}\mathbf v=\overline\lambda\,\mathbf v$.
>
> **Kinds:** self-adjoint, skew ($T^{*}=-T$) and unitary operators are normal, and there are others.
>
> **Two parts:** $T=X+iY$ with the self-adjoint operators $X=\tfrac12(T+T^{*})$ and $Y=\tfrac1{2i}(T-T^{*})$, and $T$ is normal if and only if $XY=YX$.
>
> **A warning:** the sum and the product of two normal operators need not be normal.

How to read the signs: $T^{*}$ is the adjoint, the partner in the tale. In an orthonormal set-up its matrix is that of $T$ with rows and columns exchanged and each number replaced by its conjugate. The two bars $\|\ \|$ mean the length of a vector, and $\overline\lambda$ is the conjugate of $\lambda$. The first three statements hold over the real and over the complex numbers. The fifth needs $i$, so it is for complex spaces. One sees it by multiplying out: $T^{*}T=(X-iY)(X+iY)$ and $TT^{*}=(X+iY)(X-iY)$ differ by $2i(XY-YX)$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Partner | The bread at the place of the cat | Listen at the push instead of the answer |
| Normal | Forward and back, back and forward, the same place | Know the castings for the square |
| Test of lengths | The same knock on two machines | Test without multiplying plates |
| Pairs of dials | 7 is right, 8 is right, both together are not | Do not stop too early |
| Conjugate number | The same line, turned to the other side | Know the partner's kept lines for free |

## Think about it

1. Is $\begin{pmatrix}1&i\\i&1\end{pmatrix}$ normal? Is it one of the three kinds?
2. A real plate has the rows $1\ 2$ and $c\ 1$. For which numbers $c$ is it normal?
3. A machine is normal and sends some push to the vector $0$. What does its partner do with this push? What does the stair of Number Eight say to that?

::: {.answers}
**Answers.** 1. The partner is $\begin{pmatrix}1&-i\\-i&1\end{pmatrix}$, and both orders give $\begin{pmatrix}2&0\\0&2\end{pmatrix}$. So it is normal. It is not self-adjoint, not skew, and not unitary, since it makes $(1,0)$ longer. 2. The push $(1,0)$ gives the squared lengths $1+c^2$ and $1+4$, so $c$ must be $2$ or $-2$. The push $(0,1)$ then agrees as well. The push $(1,1)$ gives $9+(1+c)^2$ and $(1+c)^2+9$, which is always equal. So both numbers do it. 3. It sends the push to $0$ too, because the two answers have the same length. The stair sends the push on dial 1 to $0$, and its partner sends it to dial 2. So the stair is not normal.
:::

## History notes

**A word from the tool box.** In Noah Webster's American dictionary of 1828 the adjective *normal* comes with a note on its origin: "Latin a square, a rule". The first meaning in the entry is "According to a square or rule; perpendicular; forming a right angle." The second is "According to a rule or principle." The third is about teaching first principles, "as normal schools in France". The sense of "usual", the one that Oliver thought of, does not stand in the entry. In mathematics the oldest of these senses has stayed alive: a line that stands at a right angle to a curve is still called its normal.

*Source: Noah Webster, "An American Dictionary of the English Language", 1828, entry "normal", online edition webstersdictionary1828.com.*
