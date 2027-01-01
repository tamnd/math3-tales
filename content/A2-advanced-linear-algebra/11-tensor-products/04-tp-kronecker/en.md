---
title: Two Hands on One Axle
form: 2
quote: "My wife's watch is slow and mine is fast. Together we are punctual twice a year."
by: "A man in a railway carriage"
---

The clerk unpacked the two hands, laid one on each tray, and waited politely for them to begin. In the end he fetched the squared paper himself. Unlike a bag, a hand has no list in it. But it has a plate, and the plates were in the parcels.

$$A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\qquad B=\begin{pmatrix}0&-1\\1&-1\end{pmatrix}$$

The first hand is a quarter turn. The second one sends $(1,0)$ to $(0,1)$, then to $(-1,-1)$, and then back to $(1,0)$. One beat is one use of the plate. The first hand is home after $4$ beats, the second one after $3$.

![Figure 1. Where the arrow (1, 0) goes, beat by beat: four places for the first hand, three for the second.](figs/01-en.svg)

If they are put on one axle, both do one beat at the same time. When will the coupled machine be home for the first time? Oliver said after seven beats, because $4+3=7$, and offered to bet a bun on it. But first somebody had to find out what the coupled machine does to a ticket.

## Each works on its own half

Let us take the pair of bags from tale 11.1, $(2,3)$ on the left and $(6,1)$ on the right. The first hand works on the left bag, the second one on the right bag, and neither looks over at the other side:

$$\begin{gathered}A\,(2,3)=(-3,2)\qquad B\,(6,1)=(-1,5)\\[4pt]\begin{pmatrix}12&2\\18&3\end{pmatrix}\ \longrightarrow\ \begin{pmatrix}3&-15\\-2&10\end{pmatrix}\end{gathered}$$

The table on the left is the old ticket, the table on the right is the ticket of the two new bags. But a ticket does not remember its bags, and most tables have no single pair at all. Can the machine go from the old table to the new one directly?

The promise on the wall says yes. The rule "turn the left bag with $A$, turn the right bag with $B$, then write the ticket" is linear in each bag. So there is exactly one linear map on tables that does this. It is called $A\otimes B$, and on each pair it does what we want:

$$(A\otimes B)(\mathbf v\otimes\mathbf w)=A\mathbf v\otimes B\mathbf w$$

A linear map has a plate. To write it down, we read each table row by row as a column of four numbers, as the office upstairs does. How does the number in square $(j,l)$ of the old table get into square $(i,k)$ of the new one? The left half goes from $j$ to $i$ and is multiplied by the entry $a_{ij}$ of $A$. The right half goes from $l$ to $k$ and is multiplied by $b_{kl}$. So the big plate contains $a_{ij}b_{kl}$, which means: in place of each entry $a_{ij}$ of $A$ stands the whole plate $B$, multiplied by $a_{ij}$.

$$\begin{pmatrix}0\cdot B&-1\cdot B\\1\cdot B&0\cdot B\end{pmatrix}=\begin{pmatrix}0&0&0&1\\0&0&-1&1\\0&-1&0&0\\1&-1&0&0\end{pmatrix}$$

The first row, applied to the column $12,2,18,3$, gives $3$. The second gives $-18+3=-15$, the third $-2$, and the last one $12-2=10$. This is the new table, and nobody has asked for the bags.

![Figure 2. Each entry of the first plate is replaced by the second plate, multiplied by this entry.](figs/02-en.svg)

"The Kronecker product," said Professor Abel, who had come for his umbrella. "But it seems that Kronecker was not the first to have it."

## Twelve and two

What happens after two beats? The left half has gone through $A$ twice, the right half through $B$ twice. Neither has disturbed the other, so

$$(A\otimes B)(A\otimes B)=A^2\otimes B^2$$

and so on for each number of beats. The first hand is home after $4,8,12,\dots$ beats, the second one after $3,6,9,12,\dots$ After twelve beats both are home for the first time, and then the ticket is home too. Could the ticket be home before its two hands are? With these two it cannot, as we shall see in a moment. Oliver paid the bun.

![Figure 3. A filled place means "home after this beat".](figs/03-en.svg)

He won it back in the afternoon. He put two equal quarter turns on the axle, and asked Alice when this pair would be home. After four beats, she said, naturally. The clerk tried it with the old bags and wrote each ticket row by row:

| Beats | Left bag | Right bag | Ticket |
|---:|---|---|---|
| 0 | $(2,3)$ | $(6,1)$ | $12,2,18,3$ |
| 1 | $(-3,2)$ | $(-1,6)$ | $3,-18,-2,12$ |
| 2 | $(-2,-3)$ | $(-6,-1)$ | $12,2,18,3$ |

The ticket was home after two beats, and each hand had gone only half way round.

After two beats a quarter turn has become a half turn, which changes the sign of each entry. So the left bag has a $-1$ and the right bag has a $-1$, and at this counter two such numbers cross and cancel. In signs, $(-\mathbf v)\otimes(-\mathbf w)=\mathbf v\otimes\mathbf w$. The ticket is home before the bags are.

The number need not be $-1$. If the left machine doubles every bag and the right one halves every bag, each ticket stays as it is. Two pairs with the same ticket, if it is not the zero ticket, differ only by a number that has crossed the counter. So the couple is home exactly when the left plate only multiplies every bag by one number, the right plate does so too, and the two numbers have the product $1$.

Now look at the hands of $4$ and $3$ beats again. The left one only multiplies after each second beat, by $-1$ or by $1$ in turn. The right one only multiplies after $3,6,9,12,\dots$ beats, and always by $1$. So the left number must be $1$ as well. That happens after $4,8,12,\dots$ beats, and twelve is the first beat that is in both lists.

::: {.verse}
**Twelve O'Clock**

| One hand comes home at four, at eight,
|     And finds an empty chair.
| The other comes at nine: too late,
|     For nobody is there.
|
| At twelve they both are at the door,
|     And so the meal can start.
| They eat, they rise, and then once more
|     They go their ways apart.
:::

## Coupled, or only neighbours

At the bottom of the Dark Works stands Number Eight, a machine with eight dials. At each beat every dial gets a new number, which is calculated from what the dials showed before. On its dials $5$ and $6$ sits our first hand, on its dials $7$ and $8$ the second one. Has Number Eight coupled them?

No. There they are neighbours. Two dials belong to one hand, two to the other, and the plate has the two small plates on its diagonal and zeros in the corners. It has size $2+2=4$. The coupled plate has size $2\cdot2=4$. The two sizes are equal only because $2+2$ happens to be $2\cdot2$. With plates of size $2$ and $3$ the neighbours have $5$ dials, and the coupled machine has $6$.

![Figure 4. Left of the line: plates of size 2 and 2, as neighbours and coupled. Right of the line: plates of size 2 and 3.](figs/04-en.svg)

The eigenvalues show the difference as well. An eigenvector keeps its line, and the machine only multiplies it by its eigenvalue. Take two plates for which this is easy to follow:

$$P=\begin{pmatrix}2&1\\0&3\end{pmatrix}\qquad Q=\begin{pmatrix}1&0\\4&5\end{pmatrix}$$

$P$ has the eigenvalues $2$ and $3$, with the vectors $(1,0)$ and $(1,1)$. $Q$ has $1$ and $5$, with $(1,-1)$ and $(0,1)$. Neighbours keep their four eigenvalues $2,3,1,5$. In the couple, take an eigenvector on the left and one on the right. The left half is multiplied by $2$, say, and the right half by $5$. Both numbers move in front of the ticket, and the ticket is multiplied by $10$.

| | $1$ | $5$ |
|---|:---:|:---:|
| $\mathbf2$ | $2$ | $10$ |
| $\mathbf3$ | $3$ | $15$ |

So the eigenvalues of the couple are the table of all products once again. Their sum is $30$, and that is the trace of $P$ times the trace of $Q$, $5\cdot6$. Their product is $900$. Since each of $2$ and $3$ occurs twice in it, and each of $1$ and $5$ as well, it is $(2\cdot3)^2(1\cdot5)^2=6^2\cdot5^2$, made from the determinants of $P$ and $Q$.

## Leave the large plate in the drawer

For two plates of size $40$ the big plate has $1600$ rows and $1600$ columns. One use of it takes $1600\cdot1600=2\,560\,000$ multiplications.

The clerk never writes it. He leaves the ticket as a table $X$. The left machine works on each column of the table, and that is $AX$. The right machine has to work on each row. But a plate that stands in front of a table works on columns. So one turns the table over, applies $B$ and turns the result back. Turning a product over exchanges its two factors, and $B(AX)^{\mathsf T}$ becomes $AXB^{\mathsf T}$, with $B$ itself turned over:

$$(A\otimes B)\ \text{does}\ X\ \longmapsto\ AXB^{\mathsf T}$$

With the two hands and the old table this gives:

$$\begin{gathered}AX=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\begin{pmatrix}12&2\\18&3\end{pmatrix}=\begin{pmatrix}-18&-3\\12&2\end{pmatrix}\\[4pt]AXB^{\mathsf T}=\begin{pmatrix}-18&-3\\12&2\end{pmatrix}\begin{pmatrix}0&1\\-1&-1\end{pmatrix}=\begin{pmatrix}3&-15\\-2&10\end{pmatrix}\end{gathered}$$

This is the new table from above. For size $40$ these are two ordinary products with $40\cdot40\cdot40=64\,000$ multiplications each, together $128\,000$. That is a twentieth of the work, for the same result.

![Figure 5. The work for one use of the couple. Each tile stands for 128 000 multiplications.](figs/05-en.svg)

Many books put the columns of $X$ below each other in place of the rows, and then the two factors stand in the other order. One has to look which way a book reads.

With this one can also solve an equation whose unknown is a table $X$, once to the right of a plate and once to the left of another:

$$\begin{pmatrix}1&1\\0&2\end{pmatrix}X+X\begin{pmatrix}1&0\\0&2\end{pmatrix}=\begin{pmatrix}3&4\\3&4\end{pmatrix}$$

The left side is a linear machine that is fed with tables, so these are four ordinary equations for the four squares of $X$. Each plate has the eigenvalues $1$ and $2$. Try the table with a single $1$, in the upper right corner. The first plate gives it back once, the second one twice, and the two are added:

$$\begin{pmatrix}0&1\\0&0\end{pmatrix}\ \longmapsto\ \begin{pmatrix}0&1\\0&0\end{pmatrix}+\begin{pmatrix}0&2\\0&0\end{pmatrix}=(1+2)\begin{pmatrix}0&1\\0&0\end{pmatrix}$$

So the eigenvalues of this machine are the sums of an eigenvalue of the first plate and one of the second: $1+1$, $1+2$, $2+1$ and $2+2$. None is $0$, so for each right side there is exactly one $X$. Here it is the table with four ones. If the second plate had the eigenvalue $-1$ in place of $1$, there would be a sum $1+(-1)=0$, and the machine would swallow some table that is not $0$. Then a right side would have either no solution or many.

## The road so far

![Figure 6. The road of this tale.](figs/06-en.svg)

Behind the wrapping paper lay a third parcel, long and narrow, with a gauge in it and an arrow. The gauge shows one number when it is given a push, and the arrow is a push. The clerk looked from one tray to the other. Could a gauge be coupled with an arrow?

## The mathematical secret

> Let $S:V\to V'$ and $T:W\to W'$ be linear maps over a field $F$.
>
> **Tensor product of maps:** there is exactly one linear map $S\otimes T:V\otimes W\to V'\otimes W'$ with $(S\otimes T)(\mathbf v\otimes\mathbf w)=S\mathbf v\otimes T\mathbf w$.
>
> **Kronecker product:** if $S$ and $T$ have the matrices $A$ and $B$, the matrix of $S\otimes T$ consists of the blocks $a_{ij}B$. The basis is read in the order $\mathbf e_1\otimes\mathbf f_1,\mathbf e_1\otimes\mathbf f_2,\dots,\mathbf e_2\otimes\mathbf f_1,\dots$
>
> **Rules:** $(A\otimes B)(C\otimes D)=AC\otimes BD$ if the sizes fit, $(A\otimes B)^{-1}=A^{-1}\otimes B^{-1}$ if both inverses exist, and $(A\otimes B)^{\mathsf T}=A^{\mathsf T}\otimes B^{\mathsf T}$.
>
> **Numbers**, for $A$ of size $n$ and $B$ of size $m$: $\operatorname{tr}(A\otimes B)=\operatorname{tr}A\cdot\operatorname{tr}B$ and $\det(A\otimes B)=(\det A)^m(\det B)^n$. Over $\mathbb C$, with multiplicities, the eigenvalues of $A\otimes B$ are the products $\lambda_i\mu_k$, and those of $A\otimes I+I\otimes B$ are the sums $\lambda_i+\mu_k$.
>
> **Home:** for $V$ and $W$ other than $\{\mathbf 0\}$ and $V'=V$, $W'=W$, the map $S\otimes T$ is the identity if and only if $S=c\,I$ and $T=c^{-1}I$ for a number $c\ne0$.
>
> **On tables:** $A\otimes B$ does $X\mapsto AXB^{\mathsf T}$. Over $\mathbb C$, the equation $AX+XB=G$ has exactly one solution $X$ for each right side $G$ if and only if no sum $\lambda_i+\mu_k$ is $0$.

How to read the signs: $\otimes$ now stands between two machines. $I$ is the plate of the machine that changes nothing. $\operatorname{tr}$ is the trace, the sum of the diagonal. The proof for the eigenvalues in the story needs enough eigenvectors. In general one brings both plates to triangular form first, as in Chapter 5. $B\otimes A$ is another plate than $A\otimes B$, with the same numbers in other places.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $A\otimes B$ | Two hands on one axle | Each works on its own half |
| Kronecker product | A plate in each entry of a plate | Write the machine down |
| $(A\otimes B)^k=A^k\otimes B^k$ | Dinner at twelve | Count beats half by half |
| Home together | Two quarter turns, home after 2 | Both only multiply, by $c$ and $1/c$ |
| Neighbours | Number Eight, dials 5 to 8 | $m+n$ against $mn$ |
| $AXB^{\mathsf T}$ | The plate stays in the drawer | Save most of the work |

## Think about it

1. Write the plate $\begin{pmatrix}1&2\end{pmatrix}\otimes\begin{pmatrix}3\\4\end{pmatrix}$.
2. What does $I\otimes B$ look like for the plates of size $2$ in this tale?
3. One hand is home after $4$ beats, another after $6$. Before that, neither of them has at any beat only multiplied every bag by one number. After how many beats is the couple home?

::: {.answers}
**Answers.** 1. In place of $1$ and $2$ stand the column $(3,4)$ and its double, so the plate is $\begin{pmatrix}3&6\\4&8\end{pmatrix}$. 2. It has $B$ twice on the diagonal and zeros in the corners. The machine turns each row of the ticket with $B$. 3. Both hands must only multiply at the same beat, and here that means that both are home. So it is after $12$ beats, the least common multiple of $4$ and $6$. After the product $24$ both are home for the second time.
:::

## History notes

**A product with the wrong name.** Johann Georg Zehfuss taught at Heidelberg when he published a short paper "On a certain determinant" in 1858. It contains the rule $\det(A\otimes B)=(\det A)^m(\det B)^n$. The paper was overlooked for more than fifty years, until Thomas Muir found it again and spoke of the "Zehfuss determinant". By then textbooks had begun to link the product with Leopold Kronecker, and his name has stayed. The matrix specialists Horn and Johnson write that no evidence for Kronecker's priority is known.

*Source: "Johann Georg Zehfuss", MacTutor, University of St Andrews, with quotations from Horn and Johnson and from Henderson, Pukelsheim and Searle.*
