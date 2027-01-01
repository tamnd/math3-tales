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

Oliver's bolts are twice Alice's bolts, and Alice's nuts are twice Oliver's nuts. In every square of the table a number from the left is multiplied by a number from the right. If a factor $2$ stands on the left, the square does not care. It gets the same product if the $2$ stands on the right.

$$(2\mathbf v)\otimes\mathbf w=2\,(\mathbf v\otimes\mathbf w)=\mathbf v\otimes(2\mathbf w)$$

So at this counter a number may cross from the left bag to the right bag and back. Here $\mathbf v=(1,2)$ and $\mathbf w=(3,1)$. The crossing number need not be a $2$. If both bags change their sign, a $-1$ has crossed over, and the ticket stays the same.

![Figure 2. The factor 2 crosses the counter. The three ways of writing have one table.](figs/02-en.svg)

One can also put two bags together. If a left bag is made of two smaller ones, the ticket is the sum of two tickets, because each bolt meets the same nuts as before. So there are three rules at the counter:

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
|     In the middle of the night.
|
| "The bolts are half, the nuts are twice!"
|     He called each one by name,
| And multiplied them all again.
|     The ticket was the same.
:::

## My half, please

In the evening Oliver and Alice returned with their tickets. They had decided that the bolts need not be coupled after all, and each of them asked for the left half back.

The clerk put on his glasses and read the ticket. It said $6$, $2$, $12$, $4$. Out of this he was to tell what had lain in the left tray. For Oliver the right answer was $(2,4)$. For Alice it was $(1,2)$. The two tickets were one and the same, and the clerk, who had never in his life given a wrong answer, gave none. He went into the back room and was heard moving boxes.

A ticket stands for all the pairs that produce it. A question about the ticket makes sense only if each of these pairs gives the same answer. Then we say that the answer is **well defined**. We have met this with the quotients of Chapter 2, where a coset had many representatives. Here are five questions to the ticket, asked with both pairs:

| Question | Asked with Oliver's pair | Asked with Alice's pair |
|---|---|---|
| What was on the left? | $(2,4)$ | $(1,2)$ |
| What do left and right add up to? | $(5,5)$ | $(7,4)$ |
| Is the ticket empty, with nothing but zeros? | no | no |
| What is the bill, with the fees $1,4,2,5$? | $6+8+24+20=58$ | $58$ |
| What is the ticket if the trays change places? | $\begin{pmatrix}6&12\\2&4\end{pmatrix}$ | $\begin{pmatrix}6&12\\2&4\end{pmatrix}$ |

The first two questions have failed, because two pairs with the same ticket gave two answers. One such case is enough. The other three have passed with these two pairs, but there are many more pairs with this ticket: $(\tfrac12,1)$ with $(12,4)$, for example. Nobody can try them all.

There is a test that saves the trying. If the question, asked of a pair, is bilinear, then by tale 11.1 its answer is a card laid on the ticket. A card sees nothing but the ticket, so it cannot tell Oliver from Alice. The bill is bilinear, and so is the ticket with the trays exchanged. These questions are safe for every ticket, and their answers are linear in the ticket.

The test works in one direction only. "Is the ticket empty?" is not bilinear, for it is answered with yes or no. It is safe all the same, because one only has to look at the ticket. So if a question is not bilinear, nothing is decided yet, and one has to compare pairs.

![Figure 3. Two questions that a ticket can answer, and one that it cannot.](figs/03-en.svg)

## The endless ledger

A bag may also hold a polynomial, a machine or an endless list, and nobody has said yet which entries should be multiplied there. One could choose a basis first. The clerk did not like that: a ticket ought not to depend on somebody's choice. How do you write a ticket without any entries at all?

He reached behind him and pulled out a ledger, which was so thick that it had to be opened with a lever. It was the work of the first clerk, who had lived before the invention of squared paper. The first clerk had given a page to every possible pair of bags. The page of $\mathbf v$ with $\mathbf w$ we write as $[\mathbf v,\mathbf w]$. An order is a finite sum of pages with numbers before them, such as $3\,[\mathbf v,\mathbf w]-[\mathbf v',\mathbf w]$. At this stage all pages are different, and even $[2\mathbf v,\mathbf w]$ and $2\,[\mathbf v,\mathbf w]$ have nothing to do with each other.

Then the first clerk wrote slips. Each slip is an order that shall count as nothing:

$$\begin{gathered}[\mathbf v+\mathbf v',\mathbf w]-[\mathbf v,\mathbf w]-[\mathbf v',\mathbf w]\\ [\mathbf v,\mathbf w+\mathbf w']-[\mathbf v,\mathbf w]-[\mathbf v,\mathbf w']\\ [c\mathbf v,\mathbf w]-c\,[\mathbf v,\mathbf w]\\ [\mathbf v,c\mathbf w]-c\,[\mathbf v,\mathbf w]\end{gathered}$$

These are the rules of the counter. The third rule needs two kinds of slips, one for each bag. Take $\mathbf v=(1,2)$ and $\mathbf w=(3,1)$. Then $[2\mathbf v,\mathbf w]$ is Oliver's page and $[\mathbf v,2\mathbf w]$ is Alice's page, and here are two slips in numbers, one of the third kind and one of the fourth:

$$\begin{gathered}[(2,4),(3,1)]-2\,[(1,2),(3,1)]\\ [(1,2),(6,2)]-2\,[(1,2),(3,1)]\end{gathered}$$

Take the second slip away from the first. What remains is Oliver's page minus Alice's page. This difference is made of slips, so it counts as nothing, and the two pages are one ticket. In general two orders are the same ticket if their difference is made of slips. In the words of Chapter 2, this is a quotient: the space of all orders, divided by the subspace that the slips span.

![Figure 4. From the ledger to the tickets. Pages that differ only by slips are glued into one ticket.](figs/04-en.svg)

The new space is called the **tensor product** of $V$ and $W$, written $V\otimes W$, and $\mathbf v\otimes\mathbf w$ is the ticket of the page $[\mathbf v,\mathbf w]$. Its members are called **tensors**. A ticket that comes from one pair is a **pure tensor**. In an order the numbers before the pages can always move into a bag. So each tensor is a finite sum of pure ones. It need not be pure itself, as the table with $1,0$ over $0,1$ in tale 11.1 has shown.

For two bags with two real numbers each, nobody could ever write the ledger. But one can watch the whole business on the clock with two hours, where the only numbers are $0$ and $1$ and where $1+1=0$. There are $4$ left bags and $4$ right bags, which makes $16$ pages and $2^{16}=65\,536$ orders. A small program counted the slips: they span a subspace of dimension $12$, and what remains has dimension $16-12=4$. That makes $2^4=16$ tickets, exactly as many as there are tables with four squares that hold $0$ or $1$.

## The promise on the wall

The ledger is opened once, to make sure that tickets exist for bags of any kind. After that the clerk uses only a sentence that hangs in a frame on the wall:

*Each rule that is linear in both halves of a pair comes from exactly one linear rule on tickets.*

This is called the **universal property**. You know an example since tale 11.1. The bill was a bilinear rule on pairs of bags, and it became a linear rule on tables, "times the fees, then add". The sentence on the wall says that this always works. Why? Take a bilinear rule $\beta$. It is made for pairs, and so it has one answer for each page. First we let it work on orders: for $3$ times a page minus another page, it gives $3$ times the first answer minus the second. What does it then say to a slip? For the slip $[2\mathbf v,\mathbf w]-2\,[\mathbf v,\mathbf w]$ the answer is $\beta(2\mathbf v,\mathbf w)-2\,\beta(\mathbf v,\mathbf w)$, and this is $0$, since $\beta$ is linear in the left half. With the other kinds of slips it is the same. So two orders that differ by slips get the same answer, and $\beta$ is a rule on tickets. There is only one such linear rule, because its answer on the pure tickets is known, and each ticket is a sum of pure ones.

![Figure 5. The universal property. The direct way and the way over the ticket give the same answer.](figs/05-en.svg)

The office upstairs has never seen squared paper. It keeps each ticket as a column of four numbers, $6$, $2$, $12$, $4$ from the top down. Do they have another tensor product up there? The tickets look different, but the office keeps the same promise, because each card can also be written as a column of fees. So the promise of the counter turns "make the column for this pair" into a linear map up the stairs, and the promise of the office gives a linear map down the stairs. Each pure ticket that goes up and comes down again is what it was. The pure ones span everything, so every ticket returns unchanged. The two maps undo each other, and since they must match pure with pure, there is no other way to match the two offices like this.

That is why one speaks of **the** tensor product.

![Figure 6. Two offices with one promise. There is exactly one translation that sends the ticket of each pair to the ticket of the same pair.](figs/06-en.svg)

## One number on the left

Oliver had no more bolts, so he put the bare number $3$ on the left tray, and the list $(1,2)$ on the right one. The ticket had a single row:

$$3\otimes(1,2)=1\otimes(3,6)$$

The $3$ had crossed the counter at once, and only a $1$ stayed behind. With a number on the left one can always do this, so every ticket has the form $1\otimes\mathbf v$. And no two of these are equal. The rule "number times arrow" is bilinear, so by the promise it is a linear rule on tickets, $c\otimes\mathbf v\mapsto c\,\mathbf v$. It sends $1\otimes\mathbf v$ to $\mathbf v$, so different arrows have different tickets. In signs, $F\otimes V$ is matched with $V$: a number paired with an arrow is an arrow again.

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
>
> A question about pure tensors is **well defined** if all pairs with the same ticket give the same answer. This is so if the question is bilinear in the pair. Other questions can be well defined too.

How to read the signs: $\otimes$ stands between two vectors for a ticket and between two spaces for the space of all tables. The letter $\tilde\beta$ is the linear rule on tickets that belongs to the rule $\beta$ on pairs. If one wants to define a linear map on $V\otimes W$, one writes down a rule for pairs, checks that it is bilinear, and the property gives the map.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A number crosses | The Two on its toes | See that two pairs can be one ticket |
| Well defined | "My half, please" | If a question is bilinear, it is safe. If not, compare pairs |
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

**What one cannot read off.** In 1901 E. B. Wilson published a book on vectors that was founded on the lectures of his teacher J. Willard Gibbs. Two vectors that are written side by side form a product there, and the book says plainly what gets lost in it: "Any scalar factor may be transferred from one vector to the other." Apart from this, it goes on, the two vectors are known when the product is known. (If the product is zero, at least one of the two vectors is zero, and the other one cannot be found.)

*Source: E. B. Wilson, Vector Analysis, founded upon the lectures of J. Willard Gibbs, New York 1901, Article 102.*

**A word that changed its work.** The word "tensor" comes from the Latin for "to stretch". W. R. Hamilton used it in 1846 for the size of a quaternion, a number with four parts. This use has died out. In 1898 the physicist Woldemar Voigt in Göttingen used the word for things that describe crystals, and Einstein and Grossmann took it over in 1913. So the word is older than the space of tickets, and at first it had nothing to do with pairs.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (T)", MacTutor, University of St Andrews.*
