---
title: The Eighth Multiplication
form: 2
quote: "Seven of the stairs have been repaired. As for the eighth, please jump."
by: "A notice in a staircase"
---

At nine in the morning the penny came back, with a note: *You dropped this.* The clerk sent it up again. At ten it was on the counter once more, and the new note said that the office had no column for pennies that are returned. So it stayed where it was, and the clerk began to write out his bill.

The task was

$$\begin{pmatrix}1&2\\3&4\end{pmatrix}\begin{pmatrix}5&6\\7&8\end{pmatrix}=\begin{pmatrix}19&22\\43&50\end{pmatrix}$$

and Oliver did it in the usual way. The first number is $1\cdot5+2\cdot7=19$, which takes two products, and each of the other three takes two more. That makes eight. Additions were free. The office paid a penny for a product and left the adding to a boy who was paid by the day.

"Then the boy will have to work," said the clerk.

## Three in place of four

He showed them the trick first on something smaller, the product of $2+3t$ and $4+5t$. Each of the two parts on the left meets each of the two parts on the right, and the table of pairs has four squares: $2\cdot4=8$, $2\cdot5=10$, $3\cdot4=12$ and $3\cdot5=15$. So the answer is $8+22t+15t^2$.

Alice looked at the $22$. It is $10+12$, and nobody asks for the $10$ or for the $12$ by itself. Only their sum is needed. Now the sum of all four squares costs a single product, because $(2+3)(4+5)=5\cdot9=45$. From this one takes away the two corners $8$ and $15$, which one needs anyway, and $22$ is left.

![Figure 1. Four squares, three products. The sum of all four squares is one product, and the two corners are taken away.](figs/01-en.svg)

So $2\cdot4$, $3\cdot5$ and $5\cdot9$ are enough. One product was saved, and it was paid for with some additions and subtractions. It worked because the answer did not ask for each square, but only for certain sums of squares.

## Sixteen squares

For the two plates one has to look at the whole table in the same way. The left plate has the four numbers $1,2,3,4$ and the right one $5,6,7,8$, so there are sixteen pairs. The answer asks for eight of them, two and two together.

![Figure 2. All sixteen products. The eight that are needed have a colour, and squares of the same colour are added.](figs/02-en.svg)

Each colour is a card in the sense of tale 11.1, with a $1$ on its two squares and $0$ on the others.

What does one penny buy? The office pays for a product of two numbers, and each of these may first be added up from the numbers of its plate. So one penny buys a whole pattern of squares, for instance $(1+4)(5+8)=5+8+20+32$. In the words of tale 11.3, one penny buys one table that comes from a single pair, a table of rank $1$.

The question is now whether the four cards can be put together from fewer than eight such tables. This is harder than with the polynomials. Each pattern brings squares along that nobody wanted, and another pattern has to take them away again.

## The bill

The clerk put his sheet on the counter.

| Line | From the left plate | From the right plate | Product |
|:---:|:---:|:---:|:---:|
| 1 | $1+4=5$ | $5+8=13$ | $65$ |
| 2 | $3+4=7$ | $5$ | $35$ |
| 3 | $1$ | $6-8=-2$ | $-2$ |
| 4 | $4$ | $7-5=2$ | $8$ |
| 5 | $1+2=3$ | $8$ | $24$ |
| 6 | $3-1=2$ | $5+6=11$ | $22$ |
| 7 | $2-4=-2$ | $7+8=15$ | $-30$ |

"Seven lines," said Oliver, who had looked for the eighth on the back. Below the table stood the work for the boy:

$$\begin{gathered}65+8-24-30=19\qquad-2+24=22\\35+8=43\qquad65-35-2+22=50\end{gathered}$$

All four numbers were right. Oliver thought that the clerk had been lucky with these plates.

But the bill is right for all plates of size $2$. Take the $22$, which is made of lines 3 and 5 of the bill. Line 3 is $1\cdot(6-8)$. It brings the square $1\cdot6$, which is wanted, and $1\cdot8$ with a minus sign, which is not. Line 5 is $(1+2)\cdot8$, and it brings $1\cdot8$ and $2\cdot8$. The two squares $1\cdot8$ cancel, and $1\cdot6+2\cdot8$ is left. That is exactly the coloured sum, and we have only used where the numbers stand, not how large they are.

![Figure 3. Lines 3 and 5 of the bill. The rows belong to the numbers 1 to 4 of the left plate, the columns to the numbers 5 to 8 of the right plate. The square 1 · 8 comes once with minus and once with plus.](figs/03-en.svg)

The sum for $19$ needs four lines, and there much more has to cancel. Alice checked it with a pencil, square by square.

![Figure 4. The sum for 19, with rows and columns as in Figure 3. Of all the squares that the four lines bring, only two are left.](figs/04-en.svg)

If one checks the other two sums as well, one has a proof for all plates of size $2$. The clerk did not say how one finds such a bill. He had not found it himself. Volker Strassen published it in 1969.

::: {.verse}
**Small Change**

| For little plates it does not pay:
|     The sums take longer than the gain.
| But cut a large one the same way,
|     And cut the pieces once again.
|
| Each cut will spare us one in eight,
|     For seven products do it all.
| The boy who adds is working late
|     And writes his sums along the wall.
:::

## Plates made of plates

For plates of size $2$ nobody would calculate like this. The usual way takes $8$ products and $4$ additions. The bill takes $7$ products and $18$ additions or subtractions. The gain comes with larger plates.

In all the cancelling no product was ever turned round. The number from the left plate always stood on the left. So the bill is also right for things where the order matters, and that means for plates. We can cut a plate of size $4$ into four blocks of size $2$ and treat each block as if it were one number. The bill then asks for $7$ products of blocks. Each of these is a product of two plates of size $2$, and for that we have the bill again. In all one needs $7\cdot7=49$ products of numbers, where the usual way takes $8\cdot8=64$.

![Figure 5. Left, a plate of size 4 as four blocks. Right, each square is one product of numbers: the usual way takes 64 of them, the bill takes 49.](figs/05-en.svg)

| Size | Products, usual way | Products with the bill |
|:---:|---:|---:|
| $2$ | $8$ | $7$ |
| $4$ | $64$ | $49$ |
| $8$ | $512$ | $343$ |
| $1024$ | $1\,073\,741\,824$ | $282\,475\,249$ |

In the last line the plate was cut ten times, and $7^{10}$ is only a little more than a quarter of $8^{10}$. What about all the additions? Adding two blocks takes one addition for each square. Multiplying them in the usual way takes many more steps, and the larger the block, the greater the difference. So with large blocks it pays to give away one product for many additions.

Let us count for size $16$, with one cut into blocks of size $8$, and let products and additions cost the same. The usual product of two blocks takes $8\cdot64=512$ products and $7\cdot64=448$ additions, which makes $960$ steps. One addition of blocks takes $64$ steps. So the bill takes $7\cdot960+18\cdot64=7872$ steps. The usual way for the whole plates takes $16\cdot256=4096$ products and $15\cdot256=3840$ additions, together $7936$. For size $14$ the bill still loses, and from $16$ on it wins for each even size. On a real computer it also matters how fast the numbers are fetched, so there the border lies somewhere else.

## Could it be six?

Oliver wanted to know whether one could send back a second penny.

Each line of the bill needs three things: a gauge that reads the left plate, a gauge that reads the right plate, and a note that says to which of the four answers the product goes, and with which sign. In line 3 the first gauge shows the upper left number of the left plate, here $1$. The second gauge shows the upper right number of the right plate minus the lower right one, here $6-8$. The note says: plus to the $22$, plus to the $50$.

So there are three trays, as on the Friday in tale 11.3, and the whole task is a box with $4\cdot4\cdot4=64$ cells. A cell belongs to one number of the left plate, one number of the right plate and one answer. It holds a $1$ if the product of the two numbers is needed for this answer, and a $0$ if it is not. There are eight ones. The bill builds this box from seven triples. The least number of triples that is enough is called the rank of the box.

For a flat table one finds the rank by clearing rows. For boxes no quick method is known that always works. S. Winograd proved in 1971 that six products are not enough for plates of size $2$. We take this on trust. For size $3$ one knows a bill with $23$ lines instead of $27$, but nobody has found out yet what the least number is.

"So the second penny stays with us," said Professor Abel, and put it into the drawer before it could travel again.

## The road so far

![Figure 6. The road of this tale.](figs/06-en.svg)

The first penny still lay on the counter, and no one wanted to have it. Alice laid it on a square of her squared paper, next to a handful of beans and the lids of two jam jars. What can one find out about pairs with that?

## The mathematical secret

> Let $A$ and $B$ be $2\times2$ matrices with entries $A_{ij}$ and $B_{ij}$ in a ring, which may be non-commutative, for example a ring of square matrices.
>
> **Strassen's seven products:**
>
> $$\begin{gathered}M_1=(A_{11}+A_{22})(B_{11}+B_{22})\\M_2=(A_{21}+A_{22})B_{11}\qquad M_3=A_{11}(B_{12}-B_{22})\\M_4=A_{22}(B_{21}-B_{11})\qquad M_5=(A_{11}+A_{12})B_{22}\\M_6=(A_{21}-A_{11})(B_{11}+B_{12})\\M_7=(A_{12}-A_{22})(B_{21}+B_{22})\end{gathered}$$
>
> Then $C=AB$ has the entries
>
> $$\begin{gathered}C_{11}=M_1+M_4-M_5+M_7\qquad C_{12}=M_3+M_5\\C_{21}=M_2+M_4\qquad C_{22}=M_1-M_2+M_3+M_6\end{gathered}$$
>
> **Rank of a bilinear map:** for finite-dimensional $U,V,W$ over a field, the rank of a bilinear map $\beta:U\times V\to W$ is the least $r$ with $\beta(a,b)=\sum_{k=1}^{r}u_k(a)\,v_k(b)\,w_k$ for all $a,b$, where $u_k\in U^*$, $v_k\in V^*$ and $w_k\in W$. It is the rank of a tensor in $U^*\otimes V^*\otimes W$.
>
> **Size two:** the product of $2\times2$ matrices over a field has rank exactly $7$.
>
> **Large matrices:** for $n=2^k$ the recursion needs $7^k=n^{\log_2 7}$ products of numbers, and $\log_2 7\approx2.807$. With the additions it is $O(n^{\log_2 7})$ operations. In the same way, $r$ products of this kind for $m\times m$ matrices with $m\ge2$ lead to $O(n^{\log_m r})$ operations for $n\times n$ matrices.

How to read the signs: $A_{21}$ is the entry of $A$ in row $2$ and column $1$. $U^*$ is the space of the gauges on $U$. $O(n^{c})$ means: at most a fixed number times $n^{c}$. The smallest possible exponent is called $\omega$. One knows that $2\le\omega\le\log_2 7$, and there are better upper bounds than this one, but at the end of 2026 the exact value was not settled.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Only sums are wanted | $22=45-8-15$ | One product can be saved |
| One product | A pattern of squares from one pair | What a penny buys |
| The bill | Seven lines for the clerk, sums for the boy | Plates of size $2$ |
| Nothing turned round | Left stays left | The numbers may be blocks |
| Cut again and again | $49$ of $64$ squares | Large plates |
| Rank of a box | Two gauges and a note | The least number of products |

## Think about it

1. Multiply $1+2t$ and $3+t$ with three products.
2. How many products of numbers does the bill need for plates of size $16$, if one cuts until single numbers are left? How many does the usual way need?
3. Fill in the bill for $\begin{pmatrix}1&1\\0&1\end{pmatrix}\begin{pmatrix}1&0\\1&1\end{pmatrix}$.

::: {.answers}
**Answers.** 1. $1\cdot3=3$, $2\cdot1=2$ and $(1+2)(3+1)=12$. The middle number is $12-3-2=7$, so the answer is $3+7t+2t^2$. 2. $16=2^4$, so the bill needs $7^4=2401$ and the usual way $16^3=4096$. 3. The seven products are $4,1,-1,0,2,-1,0$. The sums are $4+0-2+0=2$, $-1+2=1$, $1+0=1$ and $4-1-1-1=1$, so the answer is $\begin{pmatrix}2&1\\1&1\end{pmatrix}$.
:::

## History notes

**A proof that did not come.** Volker Strassen published the seven products in 1969. His paper is called "Gaussian elimination is not optimal" and has three pages. According to a report in Quanta Magazine, he had at first set out to prove that two matrices of size two cannot be multiplied with fewer than eight multiplications. He could not find the proof, and after a while he saw the reason: seven are enough. With the seven products he also showed that systems of linear equations can be solved with fewer operations than Gaussian elimination needs, when the systems are large. That is what the title of the paper speaks of.

*Source: V. Strassen, "Gaussian elimination is not optimal", Numerische Mathematik 13 (1969), pages 354 to 356. K. Hartnett, Quanta Magazine, 23 March 2021.*

**A game for one player.** In 2022 a group led by A. Fawzi turned the search for such bills into a game with one player. On the board lies the box of numbers. In each move the player takes away one triple of his choice, and he wins when only zeros are left. The fewer moves he needs, the better is the bill. A computer program learned the game by playing. For several sizes it found bills shorter than those known before. For plates of size four with the numbers $0$ and $1$, where $1+1=0$, it needed $47$ products, where Strassen's bill, used twice, needs $49$.

*Source: A. Fawzi and others, "Discovering faster matrix multiplication algorithms with reinforcement learning", Nature 610 (2022), pages 47 to 53.*
