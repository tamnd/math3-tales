---
title: One Number on Each Peg
form: 2
quote: "We never lose a sock. We only hang it further out than anyone cares to walk."
by: "Notice in the window of the wash-house"
---

An endless row of numbers does not fit into a hand, and Oliver had tried. He had begun to write the numbers of the paver from Chapter 6 on his cuffs: $1$, $1$, $2$, $3$, $5$, $8$, each one the sum of the two before it. When the cuffs were full he had gone on to the sleeves, and now his shirt needed a wash.

The wash-house stands on the island behind the yard of the paver. Several washing lines begin at its window. They cross the yard and the canal, and then they go into the mist. Nobody has seen their other end. The laundress never hangs any washing on them. She has a drying loft for that. The lines are her account book.

That Monday the inn on the other side of the canal had ordered one parcel. It had to hold one bundle of shirts and one bundle of towels, and exactly $5$ pieces in all, because the shelf at the inn had room for five. The laundress had $6$ bundles of shirts and $4$ bundles of towels, each with its own ribbon, so that no two of them were the same.

How many different parcels could she send?

## A peg and a card

Alice looked at the two lowest lines. The pegs were numbered with paint, from the window outwards: $0$, $1$, $2$, $3$ and so on. A card hung on each peg, and on the card stood another number.

The number of the peg is the size of a bundle. The number on the card says how many bundles of this size there are. So the card $2$ on peg $1$ of the shirt line says: two bundles with one shirt in each. The card $1$ on peg $2$ says: one bundle with two shirts. On peg $4$ hung a card with $0$, and from there on a zero hung on each peg into the mist.

![Figure 1. The two lines on Monday. The peg gives the size, and the card gives the number of bundles.](figs/01-en.svg)

| Peg: the size of a bundle | 0 | 1 | 2 | 3 | 4 | 5 and more |
|---|---:|---:|---:|---:|---:|---:|
| Card: how many bundles of shirts | 0 | 2 | 1 | 3 | 0 | 0 |
| Card: how many bundles of towels | 0 | 1 | 2 | 0 | 1 | 0 |

It takes a long time to say "a card with a $2$ on peg $1$". The laundress writes $2x$ for it. She writes $x^2$ for a $1$ on peg $2$, and $3x^3$ for a $3$ on peg $3$. A plain number belongs to peg $0$. The plus signs tie the pegs together into one line, and zeros are left out:

$$A=2x+x^2+3x^3,\qquad B=x+2x^2+x^4.$$

A line that is written in this way is called the **generating function** of the numbers on its cards. The number on a card is called a **coefficient**. The word "function" is only an old habit here, for nobody will put a number in the place of $x$ today. The sign $x^n$ is only the name of peg $n$, as "Bridge Street $5$" is the name of a house. Two lines are equal if the cards agree on each peg, and only then.

## Twenty-four parcels on the floor

Two parcels count as the same only if both bundles in them are the same. Each of the $6$ bundles of shirts can go with each of the $4$ bundles of towels. So there are $6\cdot4=24$ parcels, by the product rule of Chapter 1. Not all of them have five pieces.

Oliver looked for a short way to the answer, and he found one before he had looked for long. A card says how many, so he multiplied the two cards on each peg: $0\cdot0$, then $2\cdot1$, then $1\cdot2$, then $3\cdot0$. This gave a new line with a $2$ on peg $1$ and a $2$ on peg $2$.

"Two parcels with one piece in them," read Alice. "Which piece?"

Oliver took a bundle with one shirt and a bundle with one towel, tied them together, and counted. There were two pieces. The two parcels were there, but they belonged to peg $2$, and he had hung them on peg $1$.

![Figure 2. Oliver multiplies along the pegs. But one shirt and one towel are two pieces, so this product belongs to peg 2.](figs/02-en.svg)

So they did it the long way and laid all $24$ parcels on the floor, with a row for each bundle of shirts and a column for each bundle of towels. In each square they wrote the number of pieces.

![Figure 3. All 24 parcels. The parcels with five pieces are coloured.](figs/03-en.svg)

There are two ways to come to five. A bundle of $1$ shirt goes with the bundle of $4$ towels, and there are $2\cdot1=2$ such parcels. A bundle of $3$ shirts goes with a bundle of $2$ towels, and there are $3\cdot2=6$. The bundle of $2$ shirts asks for $3$ towels, and nobody has tied such a bundle. Together that makes $2+6=8$.

::: {.verse}
**Looking for Five**

| "We bring you one," two bundles said,
|     "So four is what we need."
| "And three are we," said three, well fed,
|     "So two will do. Agreed?"
|
| "And I want three," the last one cried.
|     They looked behind the door.
| No bundle of three towels was tied,
|     Just one and two and four.
|
| Each of the ones could take the four,
|     Each three could choose a two.
| That made two parcels, then six more,
|     Eight parcels that would do.
:::

## Turn one line round

The inn had its answer, but the floor was full, and next week there would be a hundred bundles. Professor Abel, who had come to collect a waistcoat, asked whether the two lines could do this work without the parcels.

Alice went through her sum again. She had looked at a peg of the shirt line and then at the peg of the towel line that was missing to five: $1$ with $4$, $2$ with $3$, $3$ with $2$. When the first number goes up by one, the second goes down by one. On the two lines above each other both numbers go up. So she took down the towel line, turned it round, and hung it up again with its peg $5$ under peg $0$ of the shirts.

![Figure 4. The towel line is turned round. In each column the two pegs add up to 5. Multiply the cards in each column and add the products.](figs/04-en.svg)

Now every pair of pegs, one above the other, adds up to $5$. In each pair she multiplied the cards, because each bundle on the upper card goes with each bundle on the lower card. Then she added the products, because a parcel has only one size of shirts and is counted in only one column:

$$0\cdot0+2\cdot1+1\cdot0+3\cdot2+0\cdot1+0\cdot0=8.$$

To find the parcels with $6$ pieces she pulled the lower line one peg further, so that the pairs added up to $6$, and got $2\cdot0+1\cdot1+3\cdot0=1$. In this way she filled a card for each peg of a third line.

| Pieces in the parcel | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|
| Pairs of pegs that give something | 1+1 | 1+2, 2+1 | 2+2, 3+1 | 1+4, 3+2 | 2+4 | 3+4 |
| Products | $2\cdot1$ | $2\cdot2+1\cdot1$ | $1\cdot2+3\cdot1$ | $2\cdot1+3\cdot2$ | $1\cdot1$ | $3\cdot1$ |
| Card on the third line | 2 | 5 | 5 | 8 | 1 | 3 |

The cards add up to $2+5+5+8+1+3=24$. So each parcel is on the line once.

The third line is called the **product** of the two lines. If the cards of the first line are $a_0,a_1,a_2,\dots$ and those of the second are $b_0,b_1,b_2,\dots$, then the card on peg $n$ of the product is

$$c_n=a_0b_n+a_1b_{n-1}+a_2b_{n-2}+\cdots+a_nb_0.$$

In each term the two small numbers add up to $n$. This is all that the formula says.

## The names of the pegs know the rule

The professor had only one question. Why had the laundress chosen the name $x^5$ for peg $5$, and not some honest word?

Alice multiplied out the two short lines as one multiplies two brackets at school, each part of the first with each part of the second:

$$\begin{gathered}(2x+x^2+3x^3)(x+2x^2+x^4)\\=2x^2+4x^3+2x^5+x^3+2x^4+x^6+3x^4+6x^5+3x^7\\=2x^2+5x^3+5x^4+8x^5+x^6+3x^7.\end{gathered}$$

The cards are $2,5,5,8,1,3$ again. The school rule for powers is $x^i\cdot x^j=x^{i+j}$, and here it says: a bundle from peg $i$ and a bundle from peg $j$ make a parcel for peg $i+j$. The pegs add and the cards multiply. The signs do by themselves what Alice did with the towel line, and the order of the bundles in a parcel does not matter, so $AB=BA$. For the same reason a third bundle can be tied to the first two, or the first one to the last two: the same three bundles make the same parcel.

Two small lines are good to know. The line $1$, with a $1$ on peg $0$ and nothing else, changes no line in a product. The line $x^2$ moves each card two pegs further. That is right too, for whoever puts two pieces of soap into each parcel makes each parcel larger by two.

![Figure 5. The shirt line, and the same line times x². Each card moves two pegs, and the first two pegs get a zero.](figs/05-en.svg)

## A line that does not stop

These lines had zeros from some peg on. On other lines the cards go on for ever, and Oliver feared that a sum for them would go on for ever too.

Take shirts that are white or blue, and let a bundle be known only by how many of each colour it has. A bundle of $n$ shirts can have $0,1,2,\dots,n$ white ones, so there are $n+1$ kinds. The line of the shirts is $1+2x+3x^2+4x^3+\cdots$. The $1$ on peg $0$ is the bundle without shirts. It is only a ribbon, but the laundress counts it. The towels are all alike, so there is one kind of each size, and their line is $1+x+x^2+x^3+\cdots$.

Parcels with $3$ pieces need the pegs $0$ to $3$ of both lines and no others, because a parcel of three has no room for four shirts. So the sum has four terms, $1\cdot1+2\cdot1+3\cdot1+4\cdot1=10$, whatever hangs out there in the mist.

![Figure 6. Shirts times towels, for the endless lines. The pegs of the coloured squares add up to 3, and their products add up to 10.](figs/06-en.svg)

It is the same for each peg $n$: only the pegs $0$ to $n$ take part, and the sum has $n+1$ terms. This is the reason why nobody has to walk to the end of the line. The cards may even grow as fast as $1,1,2,6,24,120$ and so on. Since $x$ is only a name and no number, nobody adds up the whole line, and nobody asks today what this endless sum "comes to".

A line of this kind, with or without an end, is called a **formal power series**. "Formal" means that we work with the written signs and put in no number.

## Two dice on the ironing table

The product does not care whether the things are towels. Throw two dice. Each number from $1$ to $6$ stands once on a die, so a die is the line

$$D=x+x^2+x^3+x^4+x^5+x^6.$$

A throw is a pair of faces, and we want to know the sum. Pairs and sums are what a product counts. The cards of $D\cdot D$ on the pegs $2$ to $12$ are

$$1,\ 2,\ 3,\ 4,\ 5,\ 6,\ 5,\ 4,\ 3,\ 2,\ 1.$$

![Figure 7. The line D times D. The card on peg 7 is the largest: 6 of the 36 throws give 7.](figs/07-en.svg)

If all $36$ throws are equally likely, the chance of a sum is its share of the throws. For $7$ this is $\tfrac{6}{36}$, and for $12$ it is only $\tfrac1{36}$.

Chapter 3 is on the line too. A thing that you may take or leave is the line $1+x$: one way to take nothing, one way to take one. For two things the product is $(1+x)(1+x)=1+2x+x^2$, and for four things

$$(1+2x+x^2)(1+2x+x^2)=1+4x+6x^2+4x^3+x^4.$$

The card $6$ comes from $1\cdot1+2\cdot2+1\cdot1$, and it is $\binom42$, the number of ways to choose $2$ of $4$ things. It is the same for $n$ things. To get $x^k$ from the $n$ brackets of $(1+x)^n$ one chooses the $k$ brackets that give their $x$, and all others give their $1$. So the card on peg $k$ is $\binom nk$.

## The road so far

![Figure 8. From two accounts to one product.](figs/08-en.svg)

The laundress tied a ribbon round the parcel for the inn and hung the third line above the two others. Alice wrote on the back of a card:

::: {.verse}
**Peg and Card**

| Look at the peg to know the size,
|     The card for the amount.
| Though more may hang beyond all eyes,
|     For five, just six pegs count.
|
| Now turn one line and let it slide
|     Until the pegs make five.
| Then add what you have multiplied,
|     And watch the eight arrive.
:::

But the endless lines troubled Oliver again. On paper he had written $1+x+x^2+x^3$ and then three dots, and he did not trust the dots. Beside the peg $0$ of the towel line hung a paper label no larger than a stamp. The laundress said that the whole line was written on it, down to the last peg. How can a line without an end stand on a stamp?

## The mathematical secret

> **Formal power series:** $A(x)=a_0+a_1x+a_2x^2+\cdots$ is another way to write the endless row of numbers $a_0,a_1,a_2,\dots$ The sign $x^n$ marks place $n$. Here $x$ is not a number.
>
> **Coefficient:** $[x^n]A(x)=a_n$. Read this as "the card on peg $n$ of the line $A$ is $a_n$". Two series are equal exactly when all their coefficients are equal. $A(x)$ is also called the **ordinary generating function** of the numbers $a_n$.
>
> **Sum:** $[x^n](A+B)=a_n+b_n$.
>
> **Product:** $[x^n](AB)=a_0b_n+a_1b_{n-1}+\cdots+a_nb_0$, a sum with $n+1$ terms.
>
> **Counting:** if $a_n$ things of the first kind have size $n$ and $b_n$ things of the second kind have size $n$, then $[x^n](AB)$ is the number of pairs with one thing of each kind whose sizes add up to $n$.

The product obeys the rules of school: $AB=BA$, $(AB)C=A(BC)$, $A(B+C)=AB+AC$ and $1\cdot A=A$. A sum of two lines counts something else than a product. It counts single things that are of the first kind or of the second.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Generating function | One card on each peg of a line | Hold a whole row of numbers as one thing |
| $x^n$ | The painted name of peg $n$ | Remember the place of a number |
| Coefficient $[x^n]$ | Read the card on peg $n$ | Get one answer out of the line |
| Product | One line turned round and pulled along | Count pairs by the sum of their sizes |
| Finite sums | A parcel of three has no room for four shirts | Work with endless lines without fear |
| $(1+x)^n$ | $n$ things to take or to leave | Find $\binom nk$ on a line |

## Think about it

1. The laundress ties one more bundle with one shirt. How does the shirt line change, and how many parcels with five pieces are there now?
2. Oliver says that the two lines $1+x$ and $x+x^2$ are the same, because both have two ones. What do you say to him, and what must one multiply to get from the first to the second?
3. How can you see from the line $D$ how many throws of three dice have the sum $4$?

::: {.answers}
**Answers.** 1. The card on peg $1$ becomes $3$, so $A=3x+x^2+3x^3$. Now $3\cdot1+3\cdot2=9$ parcels have five pieces. 2. The ones hang on other pegs: $0$ and $1$ on the first line, $1$ and $2$ on the second. On peg $0$ the cards are $1$ and $0$, so the lines are not equal. The second line is $x\cdot(1+x)$. 3. Read the card on peg $4$ of $D\cdot D\cdot D$. The line $D\cdot D$ has $1$ on peg $2$ and $2$ on peg $3$. With the third die this gives $1\cdot1$ for $2+2$ and $2\cdot1$ for $3+1$, so there are $3$ throws: $1,1,2$ and $1,2,1$ and $2,1,1$.
:::

## History notes

**The first sentence of a book.** Herbert Wilf wrote a book on generating functions and gave it the title *generatingfunctionology*, with a small letter at the start. Its first sentence says that a generating function is a clothesline on which we hang up a sequence of numbers for display. The washing line of this chapter comes from there. Wilf then asks what it means to know a sequence. The best answer is a formula for each number. If there is none, or only a bad one, there may still be a short formula for the whole line. As an example he takes the prime numbers, for which it would be unreasonable to expect a simple formula.

*Source: Herbert S. Wilf, "generatingfunctionology", Academic Press, 1990, Chapter 1.*

**Laplace comes back to the lines.** Pierre-Simon Laplace printed his great book on chance, the *Théorie analytique des probabilités*, in 1812. Its first part treats generating functions and approximations. A second edition came two years later. The book grew by supplements for more than ten years. A fourth supplement came with the edition of 1825. In it Laplace went back to generating functions once more. He was then $76$ years old, and he presented the supplement together with his son.

*Source: J. J. O'Connor and E. F. Robertson, "Pierre-Simon Laplace", MacTutor History of Mathematics.*
