---
title: Every Way to Pack Three Hats
form: 2
quote: "One head is plenty, if one is careful in doorways."
by: "The gentleman with three hats"
---

The gentleman had come up to the attic in all three hats at once: on his head a nightcap, on the nightcap a straw hat, and on the straw hat a top hat. "At home I could not decide," he said. "So I shall decide on Friday, at the station."

That is why he needed the boxes. For each choice that he might make on Friday, a box was to stand ready. Then he would only have to say one word to the porter.

But one hat cannot lie in two boxes at once. So Oliver took a pencil and drew small cards, each with one hat on it. A card in a box means: this hat comes along. Then he packed. Three boxes with one hat. Three boxes with two hats. One box with all three. That made seven, he had left nothing out, and he tied a bow round the last one.

The gentleman went along the row and bowed to each box. Then he asked for the eighth. Which one?

![Figure 1. The gentleman, his three hats, and the seven boxes of Oliver. The hats in the boxes are only drawn on cards.](figs/01-en.svg)

## The box for no hat

"Suppose," said the gentleman, "that on Friday I want to take none."

"Then you need no box," said Oliver.

"But the porter will stand there with empty hands, and he will think that he has forgotten something."

It was a fair point. "No hat" is a choice like the others. It also needs its box, and in this box there is no card. Quonna went to the kitchen and came back with the flat grey box that Oliver had packed on Monday. Now there was a use for it.

So there are eight boxes. To write less, let $1$ be a short name for the top hat, $2$ for the straw hat and $3$ for the nightcap. Then the eight boxes look like this:

$$
\begin{gathered}
\varnothing\\
\{1\},\quad\{2\},\quad\{3\}\\
\{1,2\},\quad\{1,3\},\quad\{2,3\}\\
\{1,2,3\}
\end{gathered}
$$

Each box is a part of the set of hats $A=\{1,2,3\}$, and no part is missing. The set of all parts of $A$ is called the **power set** of $A$ and is written $\mathcal P(A)$.

![Figure 2. The eight boxes. The empty one is the one that is easy to forget.](figs/02-en.svg)

::: {.verse}
**The Gentleman's Song**

| I have three hats, I have one head,
|     And so I must decide.
| The tall one likes a city street,
|     The straw, the countryside.
|
| The nightcap only likes the bed.
|     And if they don't agree,
| I take the box with nothing in:
|     It's light enough for me.
:::

## One more hat

How can one be sure that there is not a ninth box? Seven had looked complete as well.

Alice asked the hats, one after the other: are you coming, yes or no? The top hat has two answers. For each of them the straw hat has two, and for each of these the nightcap has two again. That makes $2\cdot2\cdot2=8$ rows of answers. Each row gives a box, and two different rows give two different boxes, for they disagree about at least one hat. And no box is left over, because every box answers all three questions itself.

Then the gentleman remembered that he had a fourth hat at home, a small green one with a feather. One hat more, one box more, Oliver thought, and he went to get a ninth. But each of the eight old boxes can stay as it is, or it can get the green hat as well. So every box becomes two, and there are sixteen.

![Figure 3. Each new hat doubles the number of boxes: 1, 2, 4, 8.](figs/03-en.svg)

| Hats | How one gets there | Boxes |
|---|---|---|
| $0$ | only the empty box | $1$ |
| $1$ | $2\cdot1$ | $2$ |
| $2$ | $2\cdot2$ | $4$ |
| $3$ | $2\cdot4$ | $8$ |
| $4$ | $2\cdot8$ | $16$ |
| $10$ | ten times doubled | $1024$ |

With $n$ hats there are $2^n$ boxes. For $n=0$ this gives $2^0=1$, and that is right: whoever owns no hat at all still has one choice, the empty box. A pizza baker with ten toppings can write $1024$ different pizzas on his menu, and the first of them has nothing on it.

The eight boxes can also stand at the corners of a cube. If you go along an edge, just one hat comes in or goes out. In the workshop there will be a walk along these edges.

![Figure 4. The eight boxes at the corners of a cube. Along an edge one hat goes in or out.](figs/04-en.svg)

The gentleman did not want to have the green hat packed. He kept to three.

## A crate full of boxes

Quonna put the eight boxes into a large crate. "Is the top hat in the crate?" asked Professor Abel, who was holding the lid.

Of course, Oliver wanted to say, and then he thought of the button in the tin. The crate holds eight things, and each of them is a box. The top hat is not one of them. In the crate there is $\{1\}$, the box that has only the card of the top hat in it, and a box is not a hat. So $\{1\}\in\mathcal P(A)$, but $1\notin\mathcal P(A)$.

The signs $\in$ and $\subseteq$ must never be mixed up. But this crate makes a bridge between them:

$$S\in\mathcal P(A)\iff S\subseteq A$$

To be a *thing in the crate* is the same as to be a *part of the hats*. And what is in the crate of somebody without hats? One box, and it is empty: $\mathcal P(\varnothing)=\{\varnothing\}$. The crate itself is not empty.

![Figure 5. On the left the three hats. On the right the crate. In it there are only boxes, and no hat lies loose between them.](figs/05-en.svg)

## First the day, then the night

The box $\{2,3\}$ gave trouble even before Friday. The gentleman tried it out. He wanted to wear one of the two hats by day and one by night. But the box says only which hats, not which one is for the day. So he came to breakfast in the nightcap, and at night he slept in the straw hat, and it scratched. The box had done nothing wrong, for $\{2,3\}=\{3,2\}$.

For such a case one needs an **ordered pair**. It has a first and a second place and is written with round brackets. $(2,3)$ means: the straw hat by day, the nightcap by night. $(3,2)$ is the other pair. Two pairs are equal only if they agree in the first place *and* in the second. The pair $(1,1)$ exists too: it is the top hat, day and night. (Take care: in 4.1 the same sign $(2,3)$ was an interval. Only the sentence around it tells which of the two is meant.)

Is the pair a new kind of thing, for which Quonna must buy new boxes? Alice did not want to buy any. She put two boxes into one box. In the first she put only the card for the day, in the second both cards:

$$(2,3)\quad\text{becomes}\quad\{\{2\},\{2,3\}\}$$

Now the order can be read, although no box knows any order. The hat that is in *each* of the inner boxes is the first: here it is the straw hat $2$. The other one is the second.

What happens with $(1,1)$? The first inner box is $\{1\}$. The second is $\{1,1\}$, and that is $\{1\}$ again, because a thing that is named twice is still one thing. So the big box is $\{\{1\},\{1\}\}=\{\{1\}\}$, with only one box in it. Whoever finds just one inner box knows that the same hat has both places. In each case the first and the second place can be read again, so two different pairs never give the same box.

Why should one want this? With it, a pair is a set like all others. All rules of this chapter hold for pairs too, and nobody has to write new ones.

![Figure 6. A box with two hats does not say which is first. Two boxes in a box do.](figs/06-en.svg)

## Hats and coats

The gentleman also owned two coats, a grey one and a red one. In how many ways can he go out with one hat and one coat? Three and two make five, said Oliver. Then he drew the table.

| | top hat | straw hat | nightcap |
|---|---|---|---|
| **grey coat** | (top hat, grey) | (straw hat, grey) | (nightcap, grey) |
| **red coat** | (top hat, red) | (straw hat, red) | (nightcap, red) |

Each coat has a row with three pairs, and there are two rows: $2\cdot3=6$. The set of all these pairs is the **Cartesian product** $A\times B$, where $A$ is the set of the hats and $B$ the set of the coats. $B\times A$ also has six pairs, but others, for in them the coat stands first. And when both coats are at the cleaner's, there is no pair at all, however many hats he has: $A\times\varnothing=\varnothing$.

![Figure 7. The table of hats and coats. Every place in it is one pair.](figs/07-en.svg)

You use such pairs whenever you look for your seat in the theatre: row first, then number. And each point on squared paper is a pair of two numbers. The whole plane is $\mathbb R\times\mathbb R$.

## The road so far

![Figure 8. From one question for each hat to the crate and to the table.](figs/08-en.svg)

::: {.verse}
**Doubling**

| With no hat there is just one box,
|     And nothing is inside.
| A hat comes in, and every box
|     Is asked and must divide:
|
| One stays the same, one takes the hat,
|     And so the one is two.
| And two are four, and four are eight:
|     That's all three hats can do.
|
| A box forgets which one came first,
|     A pair does not forget:
| The straw hat first, the nightcap next,
|     And so the day is set.
:::

In the evening everything was packed except the lists. There was a whole folder full of them, and Quonna needed a list for the folder. Some of the lists were rather odd: there was one that had its own name on it. Quonna turned it over and over. May a list do that, and what happens if one collects all the lists that do *not* do it?

## The mathematical secret

> **Power set:** $\mathcal P(A)$ is the set of all subsets of $A$. So $S\in\mathcal P(A)$ exactly when $S\subseteq A$. If $A$ has $n$ elements, $\mathcal P(A)$ has $2^n$.
>
> **Ordered pair:** $(a,b)=(c,d)$ exactly when $a=c$ and $b=d$.
>
> **Cartesian product:** $A\times B$ is the set of all pairs $(a,b)$ with $a\in A$ and $b\in B$. If $A$ has $m$ elements and $B$ has $n$, then $A\times B$ has $m\cdot n$.

The curly $\mathcal P$ is read "the power set of", and the name fits the powers of two. $A\times B$ is read "A times B", and the numbers of elements are multiplied too. And remember: $\{2,3\}=\{3,2\}$, but $(2,3)\neq(3,2)$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\mathcal P(A)$ | The crate with eight boxes | All parts at once |
| $\varnothing\in\mathcal P(A)$ | The flat grey box, needed at last | Do not forget "nothing" |
| $2^n$ | Each hat says yes or no | Counting parts |
| $(a,b)$ | One hat by day, one by night | When the order counts |
| $A\times B$ | Hats and coats in a table | Counting pairs, points of the plane |

## Think about it

1. How many boxes does a lady with five hats need? How many of them hold the whole collection?
2. How many elements does $\mathcal P(\mathcal P(\{1\}))$ have?
3. Write down all pairs of $\{0,1\}\times\{0,1\}$. How many triples $(x,y,z)$ are there with $x,y,z\in\{0,1\}$, and what do they have to do with the three hats?

::: {.answers}
**Answers.** 1. $2^5=32$, and just one of them holds all five. 2. $\mathcal P(\{1\})=\{\varnothing,\{1\}\}$ has two elements, so its power set has $2^2=4$. 3. $(0,0),(0,1),(1,0),(1,1)$. There are $2\cdot2\cdot2=8$ triples. If one reads $1$ as "comes" and $0$ as "stays at home", each triple is one of the eight boxes.
:::

## History notes

**Two boxes in a box.** That an ordered pair can be put together from sets only, as $\{\{a\},\{a,b\}\}$, was written by Kazimierz Kuratowski in 1921. As a young man he wanted to become an engineer, and in October 1913 he began his studies in Glasgow. In the register there he appears as Casimir Kuratov. At the end of the first year he won the class prize in mathematics. He went home to Poland for the holidays, the war broke out in August 1914, and he could not go back.

*Source: Zermelo's Axiomatization of Set Theory, Stanford Encyclopedia of Philosophy; biography of Kazimierz Kuratowski, MacTutor, University of St Andrews.*
