---
title: Twice This or Twice That
form: 2
quote: "I left a hat and an umbrella. They gave me back a coat, and said that it came to the same."
by: "A guest at the cloakroom"
---

Oliver came to the counter at nine o'clock and told nobody what he had. Alice came at half past nine and looked mysterious. The clerk served them one after the other, tore two tickets off his pad and laid them side by side on the counter. There was the same ticket twice.

| Who came | In the left bag | In the right bag | Introductions |
|---|---|---|---:|
| Oliver | $2$ iron and $4$ brass bolts | $3$ round nuts and $1$ square one | 24 |
| Alice | $1$ iron and $2$ brass bolts | $6$ round nuts and $2$ square ones | 24 |

A ticket, as we know from tale 11.1, is a table. The number in row $i$ and column $j$ is entry $i$ of the left bag times entry $j$ of the right bag.

$$\begin{gathered}(2,4)\otimes(3,1)=\begin{pmatrix}2\cdot3&2\cdot1\\4\cdot3&4\cdot1\end{pmatrix}=\begin{pmatrix}6&2\\12&4\end{pmatrix}\\[4pt](1,2)\otimes(6,2)=\begin{pmatrix}1\cdot6&1\cdot2\\2\cdot6&2\cdot2\end{pmatrix}=\begin{pmatrix}6&2\\12&4\end{pmatrix}\end{gathered}$$

![Figure 1. Two different pairs of bags and one ticket.](figs/01-en.svg)

## A number that crosses the counter

It is not hard to see how this came about. Oliver's bolts are twice Alice's bolts, and Alice's nuts are twice Oliver's nuts. In every square of the table a number from the left is multiplied by a number from the right. If a factor $2$ stands on the left, the square does not care. It gets the same product if the $2$ stands on the right.

$$(2\mathbf v)\otimes\mathbf w=2\,(\mathbf v\otimes\mathbf w)=\mathbf v\otimes(2\mathbf w)$$

So at this counter a number may cross from the left bag to the right bag and back. Here $\mathbf v=(1,2)$ and $\mathbf w=(3,1)$. The crossing number need not be a $2$. If both bags change their sign, a $-1$ has crossed over, and the ticket stays the same.

![Figure 2. The factor 2 crosses the counter. The three ways of writing have one table.](figs/02-en.svg)

One can also put two bags together. If a left bag is made of two smaller ones, the ticket is the sum of two tickets, because each bolt meets the same nuts as before. These are all the rules of the counter:

| Rule | In the coupling room |
|---|---|
| $(\mathbf v+\mathbf v')\otimes\mathbf w=\mathbf v\otimes\mathbf w+\mathbf v'\otimes\mathbf w$ | Two left bags, one right bag |
| $\mathbf v\otimes(\mathbf w+\mathbf w')=\mathbf v\otimes\mathbf w+\mathbf v\otimes\mathbf w'$ | One left bag, two right bags |
| $(c\mathbf v)\otimes\mathbf w=c\,(\mathbf v\otimes\mathbf w)=\mathbf v\otimes(c\mathbf w)$ | A number crosses the counter |

If $c=0$, the third rule says that an empty bag gives the empty ticket: $\mathbf 0\otimes\mathbf w$ is the table with nothing but zeros.

::: {.verse}
**The Two That Moved**

| A Two sat in the left-hand bag
|     And longed to see the right.
| It crossed the counter on its toes
|     When nobody had light.
|
| "The bolts are half, the nuts are twice,"
|     The clerk observed, and frowned,
| Then multiplied them all again,
|     And the old ticket found.
:::

## My half, please

In the evening Oliver and Alice returned with their tickets. They had decided that the bolts need not be coupled after all, and each of them asked for the left half back.

The clerk put on his glasses and read the ticket. It said $6$, $2$, $12$, $4$. Out of this he was to tell what had lain in the left tray. For Oliver the right answer was $(2,4)$. For Alice it was $(1,2)$. The two tickets were one and the same, and the clerk, who had never in his life given a wrong answer, gave none. He went into the back room and was heard moving boxes.

A ticket stands for all the pairs that produce it. A question about the ticket makes sense only if each of these pairs gives the same answer. Then we say that the answer is **well defined**. We have met this with the quotients of Chapter 2, where a coset had many representatives. Here are four questions to the ticket, asked with both pairs:

| Question | Asked with Oliver's pair | Asked with Alice's pair |
|---|---|---|
| What was on the left? | $(2,4)$ | $(1,2)$ |
| What do left and right add up to? | $(5,5)$ | $(7,4)$ |
| What is the bill, with the fees $1,4,2,5$? | $6+8+24+20=58$ | $58$ |
| What is the ticket if the trays change places? | $\begin{pmatrix}6&12\\2&4\end{pmatrix}$ | $\begin{pmatrix}6&12\\2&4\end{pmatrix}$ |

The first two questions have failed. The other two have passed with these two pairs, but there are many more pairs with this ticket: $(\tfrac12,1)$ with $(12,4)$, for example, or $(20,40)$ with $(\tfrac3{10},\tfrac1{10})$. Nobody can try them all.

Fortunately one need not. If the question, asked of a pair, is bilinear, then by tale 11.1 its answer is a card laid on the ticket. A card sees nothing but the ticket, so it cannot tell Oliver from Alice. The bill is bilinear, and so is the ticket with the trays exchanged. "What was on the left?" is not bilinear, because if one doubles the right bag, the answer does not double. That is the whole test: ask the question of a pair, and see if it is linear in each half.

![Figure 3. Two questions that a ticket can answer, and one that it cannot.](figs/03-en.svg)

## The endless ledger

All this was done with lists of numbers. But a bag may also hold a polynomial, a machine or an endless list, and nobody has said yet which entries should be multiplied there. One could choose a basis first. The clerk did not like that: a ticket ought not to depend on somebody's choice. How do you write a ticket without any entries at all?

He reached behind him and pulled out a ledger, which was so thick that it had to be opened with a lever. It was the work of the first clerk, who had lived before the invention of squared paper. The first clerk had given a page to every possible pair of bags. The page of $\mathbf v$ with $\mathbf w$ we write as $[\mathbf v,\mathbf w]$. An order is a finite sum of pages with numbers before them, such as $3\,[\mathbf v,\mathbf w]-[\mathbf v',\mathbf w]$. At this stage nothing is equal to anything else. Oliver's page and Alice's page are two different pages, and even $[2\mathbf v,\mathbf w]$ and $2\,[\mathbf v,\mathbf w]$ have nothing to do with each other.

Then the first clerk wrote slips. Each slip is an order that shall count as nothing:

$$\begin{gathered}[\mathbf v+\mathbf v',\mathbf w]-[\mathbf v,\mathbf w]-[\mathbf v',\mathbf w]\\ [\mathbf v,\mathbf w+\mathbf w']-[\mathbf v,\mathbf w]-[\mathbf v,\mathbf w']\\ [c\mathbf v,\mathbf w]-c\,[\mathbf v,\mathbf w]\\ [\mathbf v,c\mathbf w]-c\,[\mathbf v,\mathbf w]\end{gathered}$$

These are the rules of the counter, one after the other. Two orders are the same ticket if their difference is made of slips. In the words of Chapter 2, this is a quotient: take the space of all orders and agree not to see the subspace that the slips span. Now follow Oliver's page, with $\mathbf v=(1,2)$ and $\mathbf w=(3,1)$. The third kind of slip turns $[2\mathbf v,\mathbf w]$ into $2\,[\mathbf v,\mathbf w]$, and the fourth kind turns this into $[\mathbf v,2\mathbf w]$, which is Alice's page.

![Figure 4. From the ledger to the tickets. Pages that differ only by slips are glued into one ticket.](figs/04-en.svg)

The new space is called the **tensor product** of $V$ and $W$, written $V\otimes W$, and $\mathbf v\otimes\mathbf w$ is the ticket of the page $[\mathbf v,\mathbf w]$. Its members are called **tensors**. A ticket that comes from one pair is a **pure tensor**. Each order is a finite sum of pages with numbers before them, and a number can always move into a bag. So each tensor is a finite sum of pure ones. It need not be pure itself, as the table with $1,0$ over $0,1$ in tale 11.1 has shown.

For two bags with two real numbers each, the ledger has a page for each pair of points in a plane, and nobody could ever write it. But one can watch the whole business on the clock with two hours, where the only numbers are $0$ and $1$ and where $1+1=0$. There are $4$ left bags and $4$ right bags, which makes $16$ pages and $2^{16}=65536$ orders. A small program counted the slips: they span a subspace of dimension $12$, and what remains has dimension $16-12=4$. That makes $2^4=16$ tickets, exactly as many as there are tables with four squares that hold $0$ or $1$.

## The promise on the wall

The ledger is opened once, to make sure that tickets exist for bags of any kind. After that the clerk uses only a sentence that hangs in a frame on the wall:

*Each rule that is linear in both halves of a pair is exactly one linear rule on tickets.*

This is called the **universal property**, and it sounds grander than it is. The reader has held the thing itself since tale 11.1. The bill was a bilinear rule on pairs of bags, and it became a linear rule on tables, "times the fees, then add". The sentence on the wall says that this always works. Why? A bilinear rule gives $0$ on each slip, since the slips say nothing except that things are linear in each half. So the rule cannot see the slips, and it is a rule on tickets. And there is only one such linear rule, because its answer on the pure tickets is known, and each ticket is a sum of pure ones.

![Figure 5. The universal property. The direct way and the way over the ticket give the same answer.](figs/05-en.svg)

The office upstairs has never seen squared paper. It keeps each ticket as a column of four numbers, $6$, $2$, $12$, $4$ from the top down. Do they have another tensor product up there? The tickets look different, but the office keeps the same promise. So the promise of the counter turns "make the column for this pair" into a linear map up the stairs, and the promise of the office gives a linear map down the stairs. Each pure ticket that goes up and comes down again is what it was. The pure ones span everything, so every ticket returns unchanged. The two maps undo each other, and since they must match pure with pure, there is no other way to match the two offices like this.

That is why one speaks of **the** tensor product. The ledger, the squared paper and the column upstairs are three ways to write down one thing.

![Figure 6. Two offices with one promise. There is exactly one translation that sends the ticket of each pair to the ticket of the same pair.](figs/06-en.svg)

## One number on the left

Oliver wanted to know what the least possible pair was. He had no more bolts, so he put the bare number $3$ on the left tray, and the list $(1,2)$ on the right one. The ticket had a single row:

$$3\otimes(1,2)=1\otimes(3,6)$$

The $3$ had crossed the counter at once, and only a $1$ stayed behind. With a number on the left one can always do this. So a number paired with an arrow is only an arrow again. In signs, $F\otimes V$ is the same as $V$, and $c\otimes\mathbf v$ is matched with $c\,\mathbf v$.

## The road so far

![Figure 7. The road of this tale.](figs/07-en.svg)

When they swept up in the evening, there was a ticket on the floor that belonged to nobody. It said $2$ and $4$, and below that $3$ and $6$. The clerk turned it over, but there was no name on the back. Is it possible to find out which bags made a table, or whether any did?

## The mathematical secret

> Let $V$ and $W$ be vector spaces over a field $F$, of finite dimension or not.
>
> A **tensor product** of $V$ and $W$ is a vector space $V\otimes W$ with a bilinear map $(\mathbf v,\mathbf w)\mapsto\mathbf v\otimes\mathbf w$ such that the following holds.
>
> **Universal property:** for each vector space $U$ and each bilinear map $\beta$ from pairs to $U$ there is exactly one linear map $\tilde\beta:V\otimes W\to U$ with
>
> $$\tilde\beta(\mathbf v\otimes\mathbf w)=\beta(\mathbf v,\mathbf w)\quad\text{for all }\mathbf v,\mathbf w.$$
>
> **It exists:** take the space with one basis vector for each pair, and form the quotient by the four kinds of slips.
>
> **It is unique:** between two tensor products of $V$ and $W$ there is exactly one linear map that sends each $\mathbf v\otimes\mathbf w$ to the $\mathbf v\otimes\mathbf w$ of the other, and it is an isomorphism.
>
> A tensor of the form $\mathbf v\otimes\mathbf w$ is **pure**. Each tensor is a finite sum of pure tensors.

How to read the signs: $\otimes$ stands between two vectors for a ticket and between two spaces for the space of all tables. The letter $\tilde\beta$ is the linear rule on tickets that belongs to the rule $\beta$ on pairs. If one wants to define a linear map on $V\otimes W$, one writes down a rule for pairs, checks that it is bilinear, and the property gives the map.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A number crosses | The Two on its toes | See that two pairs can be one ticket |
| Well defined | "My half, please" | Test a question before one answers it |
| The four slips | The thick ledger | Build tickets for bags of any kind |
| Pure tensor | A ticket from one pair | Build every tensor by adding |
| Universal property | The sentence in the frame | Turn bilinear rules into linear maps |
| Unique | Counter and office match in one way | Change the way of writing without fear |

## Think about it

1. Find a pair whose left bag is $(5,10)$ and whose ticket is $\begin{pmatrix}6&2\\12&4\end{pmatrix}$.
2. Write $(2,1)\otimes(1,-1)$ as a table. Then write a second pair with the same table.
3. A rule sends the pair $\mathbf v$, $\mathbf w$ to the first entry of $\mathbf v$ times the vector $\mathbf w$. Is this a question that a ticket can answer?

::: {.answers}
**Answers.** 1. A factor $5$ has moved to the left of Alice's pair, so the right bag is $(6,2)$ divided by $5$, which is $(\tfrac65,\tfrac25)$. 2. The table is $\begin{pmatrix}2&-2\\1&-1\end{pmatrix}$. A second pair is $(-2,-1)$ with $(-1,1)$, and there are many others. 3. Yes. It is linear in $\mathbf v$ for each fixed $\mathbf w$, and linear in $\mathbf w$ for each fixed $\mathbf v$. The answer is the first row of the table.
:::

## History notes

**What one cannot read off.** In 1901 E. B. Wilson published a book on vectors that was founded on the lectures of his teacher J. Willard Gibbs. Two vectors that are written side by side form a product there, and the book says plainly what gets lost in it: "Any scalar factor may be transferred from one vector to the other." Apart from this, it goes on, the two vectors are known when the product is known. This is the whole story of Oliver and Alice in two sentences. (If the product is zero, at least one of the two vectors is zero, and the other one cannot be found.)

*Source: E. B. Wilson, Vector Analysis, founded upon the lectures of J. Willard Gibbs, New York 1901, Article 102.*

**A word that changed its work.** The word "tensor" comes from the Latin for "to stretch". W. R. Hamilton used it in 1846 for the size of a quaternion, a number with four parts. This use has died out. In 1898 the physicist Woldemar Voigt in Göttingen used the word for things that describe crystals, and Einstein and Grossmann took it over in 1913. So the word is older than the space of tickets, and at first it had nothing to do with pairs.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (T)", MacTutor, University of St Andrews.*
