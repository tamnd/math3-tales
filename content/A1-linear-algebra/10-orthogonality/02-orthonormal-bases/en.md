---
title: The Perfect Rulers
form: 2
quote: "We ordered a plank. They have delivered a builder."
by: "The ducks, all eleven"
---

William the builder was standing in the duck pond, up to his knees, with a plank in his arms, and eleven ducks were looking at him as if he had come about the rent. The plank was new. It was exactly five metres long. One end should have been on the post at the edge of the pond and the other end on the doorstep of the duck house, which stands out in the water on four legs.

A tape across a pond sags into the water, so William had measured round it. From the post he went three metres along the bank, in the direction of his first ruler. There he turned, and went four metres along the old jetty in the direction of his second ruler, and that brought him to the duck house. (The ducks did not use the jetty. The cat Euclid slept on it. That was why they needed a plank.) Then he had asked Oliver how long the plank must be, and Oliver had not even slowed down. Three and four make five. He had known this for years.

Now he came through the gate with Alice and saw what his sum had done.

"I measured it with the best rulers there are," said William from the water, and he pointed to the grass, where the two rulers still lay with their ends at the post. Each had its own certificate in a frame. The first said that the ruler was exactly one metre long. The second said the same about the other one.

![Figure 1. The pond from above. Three metres along the first ruler and four along the second lead to the duck house, but a plank of five metres stops too early.](figs/01-en.svg)

## What the certificates did not say

Alice read both certificates twice. There was nothing wrong with either of them, but each spoke of one ruler only. Not a word was said about how the two lay towards each other. She borrowed a protractor from somebody who had one in his pocket, and between the rulers she found $60°$.

Write $\mathbf b_1$ and $\mathbf b_2$ for the rulers, as arrows of length $1$. The way to the duck house is $3\mathbf b_1+4\mathbf b_2$. Its length comes from its product with itself, as for the tunes of Eleanor. When a sum is multiplied by itself, every part is multiplied by every part, so $3\cdot4=12$ comes twice, once in each order:

$$\|3\mathbf b_1+4\mathbf b_2\|^2=9+16+2\cdot12\,\langle\mathbf b_1,\mathbf b_2\rangle$$

Oliver's $25$ is there, and behind it stands a third part that he had not counted. For rulers of length $1$ the product $\langle\mathbf b_1,\mathbf b_2\rangle$ is the cosine of the angle between them. At $60°$ it is $\tfrac12$, the third part is $12$, and the way is $\sqrt{37}$ metres long.

Both rulers start at the post, but on his way the second one began where the first one ended. So $60°$ is the turn that William made there, away from straight on. The corner of the triangle itself is $180°-60°=120°$. It is wider than a right angle, and a wide corner has a long side opposite to it.

| Angle between the rulers | Third part of the sum | The straight way | A plank of 5 metres |
|---:|---:|---:|---|
| 60° | +12 | √37 ≈ 6.08 m | falls into the pond |
| 90° | 0 | √25 = 5 m | fits |
| 120° | −12 | √13 ≈ 3.61 m | goes in at the door and across the room |

![Figure 2. The same three metres and the same four metres, for three different angles between the rulers. The angle is the turn away from the dashed line.](figs/02-en.svg)

So three and four do make five, but only when they meet at a right angle. Two perfect rulers can still be a bad pair.

::: {.verse}
**Three and Four**

| When three and four stand straight and square,
| You'll find that five is always there.
| But lean them close, and five's too short,
| As ducks and one wet builder taught.
| Or lean them wide, and five's too long,
| And stands where planks do not belong.
| So ask, before you saw a plank,
| How three and four stand on the bank.
:::

## A certificate for two

What should a certificate say, so that nobody falls into a pond? William dried his hands and Alice wrote. For two rulers there are four products, each ruler with itself and each with the other, and a small table holds them all.

![Figure 3. Two tables of products. On the left are the rulers of William, and on the right is a pair that one can trust.](figs/03-en.svg)

The two numbers $1$ on the diagonal say that each ruler has length $1$. The numbers $0$ beside them say that the rulers are at a right angle. Vectors with this table are called **orthonormal**: "ortho" is for the right angle and "normal" is for the length $1$. The table can be larger. Three orthonormal rulers have three numbers $1$ and six numbers $0$.

Both parts are needed. The rulers on the grass had length $1$ and leaned. The arrows $(1,1)$ and $(1,-1)$ stand at a right angle, but each of them is $\sqrt2$ long, so whoever counts three steps of them has gone more than three metres.

William took an iron square out of his shed and screwed the rulers to it. Now they formed an iron corner that kept its right angle wherever one laid it.

## Where is the frog?

A frog sat in the grass, two metres to the east of the post and one metre to the north, at $\mathbf v=(2,1)$. Alice had put the iron corner down crookedly, so its rulers pointed along

$$\mathbf q_1=\left(\tfrac35,\tfrac45\right),\qquad\mathbf q_2=\left(-\tfrac45,\tfrac35\right)$$

Both have length $1$, because $\tfrac{9}{25}+\tfrac{16}{25}=1$, and their product is $-\tfrac{12}{25}+\tfrac{12}{25}=0$. How far must one go along each ruler to reach the frog? In other words, what are the numbers $c_1$ and $c_2$ in $\mathbf v=c_1\mathbf q_1+c_2\mathbf q_2$? These numbers are the **coordinates** of the frog for this pair of rulers. In earlier chapters we had to solve a system of equations to find them. Alice asked the frog two questions instead. She took its product with each ruler:

| Question | Place by place | Answer |
|---|---|---:|
| First ruler and frog | 3/5 · 2 + 4/5 · 1 | 2 |
| Second ruler and frog | −4/5 · 2 + 3/5 · 1 | −1 |

Two metres along the first ruler, then one metre backwards along the second, and there was the frog, who had not expected visitors from that side.

![Figure 4. The frog and the crooked corner. The shadow on each ruler is a coordinate.](figs/04-en.svg)

This is the question to the chord once more. In $\langle\mathbf q_1,\mathbf v\rangle=c_1\langle\mathbf q_1,\mathbf q_1\rangle+c_2\langle\mathbf q_1,\mathbf q_2\rangle$ the first product is $1$ and the second is $0$, so only $c_1$ is left. Nothing has to be solved, and nobody needs to know the second ruler in order to use the first.

With the leaning rulers the same question goes wrong. The duck house is at $3$ and $4$, but the first ruler answers $3+4\cdot\tfrac12=5$ and the second answers $4+3\cdot\tfrac12=5.5$. Each ruler has also counted half of what belongs to the other. If you walk $5$ along the one and $5.5$ along the other, you walk far past the house and into the next field.

![Figure 5. On leaning rulers the shadows are 5 and 5.5, although the right numbers are 3 and 4.](figs/05-en.svg)

Sometimes the vectors are at right angles but their length is not $1$. The question still works, if we divide the answer by the product of the vector with itself. For $(1,2,3)$ and the three vectors $(1,1,1)$, $(1,-1,0)$, $(1,1,-2)$, the answers are $6$, $-1$ and $-3$. Divided by $3$, $2$ and $6$ they give $2$, $-\tfrac12$ and $-\tfrac12$. Put them back to see that they are right: the first places give $2-\tfrac12-\tfrac12=1$, the second give $2+\tfrac12-\tfrac12=2$, and the third give $2+0+1=3$. With orthonormal vectors there is nothing to divide, because each product with itself is $1$.

## Nobody in the list is useless

Alice had a worry from the chapter about bricks and worlds. A list of vectors can contain one that is a mixture of the others and adds nothing new. Must one check this for orthonormal vectors too?

If one of them were a mixture of the others, we could bring everything to one side and get a mixture that gives nothing, although not all its numbers are $0$. So suppose that some mixture gives nothing: $c_1\mathbf q_1+c_2\mathbf q_2+c_3\mathbf q_3=\mathbf 0$. Ask it the question of $\mathbf q_1$. On the left only $c_1$ is left, and on the right is $0$. So $c_1=0$, and in the same way all the others are $0$. No vector of the list is a mixture of the others: they are independent. In a space with $n$ dimensions, $n$ independent vectors are a basis, which means that their mixtures reach every place in exactly one way (Chapter 5). So any $n$ orthonormal vectors there are an **orthonormal basis**, and every place has its coordinates. For vectors that are only orthogonal it is just as true, provided that none of them is $\mathbf 0$.

## The longest thing in the box

William keeps his sticks in a box in the shed. It is $1$ metre wide, $2$ long and $2$ high. What is the longest stick that fits into it, from one corner to the corner farthest away? The three edges are orthogonal, so all the mixed products are $0$, and only the squares are left:

$$1^2+2^2+2^2=9=3^2$$

![Figure 6. Pythagoras twice: first across the floor of the box, then up to the far corner.](figs/06-en.svg)

The stick is $3$ metres long. This is Pythagoras for three directions, and it works for any number of them. With orthonormal rulers you can always read a length from the coordinates. The frog shows it too: $2^2+(-1)^2=5$ on the crooked corner, and $2^2+1^2=5$ from east and north.

## A matrix that carries its certificate

If the rulers are the columns of a matrix $Q$, then the rows of the transpose $Q^{\mathsf T}$ are the same rulers lying down, because transposing makes columns into rows (Chapter 3). Each number in the product $Q^{\mathsf T}Q$ is one ruler times one ruler. So this product is just the table of the certificate, and for orthonormal columns it is the identity matrix $I$, with $1$ on the diagonal and $0$ everywhere else. The product $Q^{\mathsf T}\mathbf v$ asks all the questions about $\mathbf v$ at once.

![Figure 7. The table of products is a product of matrices, and the coordinates of the frog are one too.](figs/07-en.svg)

## The road so far

Now the plank. William laid the iron corner at the post, with its first ruler along the bank as before. Even now nobody had to hold a tape over the water. The four metres of the jetty go $4\cdot\tfrac12=2$ metres along the bank and $\sqrt{4^2-2^2}=\sqrt{12}\approx3.46$ metres straight out. So the new numbers of the duck house were $3+2=5$ and $3.46$. Their squares are $25$ and $12$, their sum is $37$, and the plank must be $\sqrt{37}\approx6.08$ metres long. He sawed a new one, with a hand's breadth more for the doorstep. It lay there without a sound, and the ducks went over it one after another, as if it had always been there.

![Figure 8. The same duck house, measured with rulers at a right angle. Now Pythagoras gives the true length.](figs/08-en.svg)

![Figure 9. From two good rulers to coordinates without a system of equations.](figs/09-en.svg)

Oliver put the certificate for two on Professor Abel's desk, because he wanted a signature. The professor signed it, laid his pencil on the sheet of paper, and then stood the pencil on its end. Two rulers were enough for the whole sheet. But the pencil pointed to a place that neither of them could reach. What is there outside a sheet of paper, and how large is it?

## The mathematical secret

> The vectors $\mathbf q_1,\dots,\mathbf q_k$ are **orthonormal** when $\langle\mathbf q_i,\mathbf q_i\rangle=1$ for each $i$, and $\langle\mathbf q_i,\mathbf q_j\rangle=0$ for $i\ne j$.
>
> **They are independent.** If there are $n$ of them in $\mathbb R^n$, they are an orthonormal basis.
>
> **Coordinates:** if $\mathbf v=c_1\mathbf q_1+\dots+c_k\mathbf q_k$, then $c_i=\langle\mathbf q_i,\mathbf v\rangle$.
>
> **Pythagoras:** then also $\|\mathbf v\|^2=c_1^2+\dots+c_k^2$.
>
> **Only orthogonal, and none is zero:** $c_i=\dfrac{\langle\mathbf w_i,\mathbf v\rangle}{\langle\mathbf w_i,\mathbf w_i\rangle}$.
>
> **As a matrix:** if the columns of $Q$ are orthonormal, then $Q^{\mathsf T}Q=I$, and the coordinates are $Q^{\mathsf T}\mathbf v$.

The small letters $i$ and $j$ are the numbers of the rulers, so $\mathbf q_i$ is "ruler number $i$". The sign $\mathbb R^n$ is the space of all lists of $n$ real numbers. The raised $\mathsf T$ means that the rows and the columns of the matrix change places.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Orthonormal | A table with 1 on the diagonal and 0 beside it | Know which rulers one can trust |
| Coordinate | The shadow of the frog on one ruler | Find a place without solving equations |
| Orthogonal, not of length 1 | The same question, then a division | Use longer vectors too |
| Independent | Each vector answers for itself only | Be sure of a basis |
| Pythagoras | The long stick in the box | Read a length from the coordinates |
| $Q^{\mathsf T}Q=I$ | A matrix that carries its certificate | Do all the checks in one product |

## Think about it

1. Are $(1,1)$ and $(1,-1)$ orthonormal? If not, how can one repair them?
2. The iron corner with $\mathbf q_1=(\tfrac35,\tfrac45)$ and $\mathbf q_2=(-\tfrac45,\tfrac35)$ still lies on the grass. A duck sits at $(5,0)$. What are its coordinates, and does Pythagoras agree?
3. A vector has the coordinates $1$, $2$, $2$ and $4$ for four orthonormal vectors in a space that nobody can draw. How long is it?

::: {.answers}
**Answers.** 1. No. They are at a right angle, since $1-1=0$, but each has the length $\sqrt2$. Divide both by $\sqrt2$. 2. The answers are $\tfrac35\cdot5=3$ and $-\tfrac45\cdot5=-4$. And $3^2+(-4)^2=25=5^2$, so Pythagoras agrees. This time three and four do make five. 3. $1+4+4+16=25$, so its length is $5$.
:::

## History notes

**A normal corner.** The Latin word "norma" could mean the square with which carpenters and masons make right angles. It could also mean the right angle itself, or a standard, something that others must follow. Mathematics has kept both sides. A "normal" line stands at a right angle, and a "normal" vector in the word "orthonormal" has the standard length $1$. The iron square of William and the certificates of his rulers come from one word.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter N, MacTutor, University of St Andrews.*

**A metre in the wall.** In 1791 the Academy of Sciences in Paris chose a new unit: one ten-millionth of the distance from the North Pole to the equator. People had to get used to it, so between 1796 and 1799 sixteen metres of marble were put up in public places in Paris. Anybody could compare a ruler with them. One of the two that remain is in the wall at 36, rue de Vaugirard. Such a stone can promise the length of one ruler, and the angle between two rulers is left to the builder.

*Source: E. Sheridan, "The Last Meter: A Hidden Monument in Paris", Bonjour Paris.*
