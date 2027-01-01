---
title: The Label on a White Card
form: 2
quote: "It is in perfect order. There is nothing on it that could be wrong."
by: "Forsolk, about an empty card"
---

Forsolk wrote the headline first, because a headline is the easy part: *Jars for this shelf.* Then he looked at the shelf. Then he looked at the card.

For the recipes he had filled in such a card years ago, and it said $1,x,x^2,\dots$ That is a basis: each recipe can be mixed from these jars, and with one bill only. For the slips with two numbers the card said $(1,0)$ and $(0,1)$. This time it was the shelf of all endless lists, and after what had happened to Oliver nobody wanted to dictate the first word. Jars that one can number are too few for it. So are there any jars at all that will do?

![Figure 1. Two cards are filled in. The third one, for the shelf of all endless lists, has a headline and nothing below it.](figs/01-en.svg)

"If it exists, one can fetch it," said Oliver, "and if one can't fetch it, it doesn't exist." This sounds like a sentence that one could carve over a door. In this tale it goes wrong.

## Put one more in

Alice made a start from the other side. She did not ask for all jars at once. She took a few that were independent, that is, with one bill for each thing, and asked whether another one could join them.

When may a jar $v$ join? If $v$ can be mixed from the others, it may not, because then it has two bills. But if $v$ **cannot** be mixed from them, it may join without any harm. Suppose that the enlarged family had a bill for $\mathbf 0$, with the amount $a$ of $v$ in it:

$$a\,v+(\text{some of the old jars})=\mathbf 0$$

If $a$ is not 0, one divides by $a$, and $v$ comes out as a mixture of the old jars. But we supposed that it cannot be mixed from them. So $a=0$, and then only old jars are left on the bill, and they are independent, so all their amounts are 0 too.

![Figure 2. Two independent arrows reach a whole plane. An arrow v that sticks out of the plane may join them, and an arrow w in the plane may not.](figs/02-en.svg)

So there is a plan. As long as something on the shelf cannot be mixed, put it in front as a jar. And when nothing more can join? Then there is nothing left that cannot be mixed. The jars are independent, they reach all, and that is a basis. An independent family that cannot be made larger is a basis.

"Then we go on until we are finished," said Oliver. He put $e_1$ in front, then $e_2$, then $e_3$, and because he had learned something the day before, he did not go to the end himself. He imagined that he had been there. All $e_1,e_2,e_3,\dots$ were standing in a row. Was it finished?

It was not. The list $(1,1,1,\dots)$ could still join, and that would be the first step of a second day. But after a second day, and after a hundredth, all jars in front can still be numbered, and tale 1.3 has shown that such a row is too short for this shelf. So "go on for ever" is not a proof. It gives a larger family after each step, and it never gives a reason why one of them should be the last.

## Boxes in boxes

The professor had been listening with his eyes closed. He asked what they had in their hands at the end of such a day, when endlessly many steps were behind them.

Alice drew each stage as a box: the box with $e_1$, round it the box with $e_1,e_2$, round it the box with $e_1,e_2,e_3$, and so on. Take any two of these boxes: one of them lies inside the other. A collection of sets with this property is called a **chain**. A chain need not stop after one day. If the boxes of the second day are added, each round all boxes of the first, it is still a chain.

At the end one puts everything together that was in any of the boxes. Is this large family still independent? Each single box was. But the large family need not be one of the boxes, and perhaps a fault has crept in at the last moment.

![Figure 3. Some boxes of a chain, and one large box round all of them. A fault would need only a few jars, here three, and these already lie together in one of the inner boxes.](figs/03-en.svg)

It has not, and the basket is the reason. A fault would be a bill for $\mathbf 0$ with amounts that are not 0. But a bill has only finitely many lines! Each jar on it was in some box, so there are finitely many boxes, and in a chain the largest of these contains the others. So the whole bill was already in one box, and this box had been independent. What made Oliver's walk hopeless now makes the large box safe.

::: {.verse}
**Boxes in Boxes**

| Put box in box in box in box,
|     And round them all one more.
| Is there a fault that now unlocks
|     And was not there before?
|
| A fault takes jars that one can count,
|     A dozen, say, or two.
| One box holds all of that amount,
|     And it was faultless too.
:::

So whatever chain of independent families one has built, there is an independent family that contains them all, and from there one can go on. What is still missing is the word "finished".

## The sentence that does the rest

This word is supplied by a sentence that carries the name of Max Zorn.

**Zorn's lemma.** Let a collection of sets be given that is not empty. Suppose that for each chain in it the collection has a member that contains all sets of the chain. Then the collection has a **maximal** member: one that lies inside no larger member.

| Word | In the store |
|---|---|
| The collection | all independent families of jars for this shelf |
| A chain | boxes, each inside the next |
| A member that contains the chain | the large box, which is still independent |
| A maximal member | an independent family that nothing more can join: a basis |

"Maximal" does not mean "the largest of all". For the recipes with powers up to $x$ the families $\{1,x\}$ and $\{1,1+x\}$ are both maximal, and neither lies inside the other.

The condition about the chains is necessary. Take the collection of all **finite** independent families of recipes. The boxes $\{1\}$, $\{1,x\}$, $\{1,x,x^2\}$ and so on are a chain, but the large box round them has endlessly many jars, so it does not belong to the collection. And indeed there is no maximal member here: to each finite family one can add a power that is higher than all in it.

![Figure 4. On the left, a member of the collection lies round each chain. On the right, only finite families are allowed, and nothing in the collection lies round the whole chain.](figs/04-en.svg)

Why is Zorn's lemma true? Here we must be honest. This tale does not prove it, and it does not follow from the other axioms, the ground rules for sets. Mathematicians accept it as an axiom of its own. It says the same as another axiom, the **axiom of choice**: if there are ever so many boxes, and none of them is empty, one may take one thing out of each, also without a rule that says which one. That the two say the same is a theorem, and we take it on trust too. Volume F1 has met the axiom of choice in its last pages about infinite sets.

For this price one gets much. **Each vector space has a basis**, whatever lies on its shelf. More than that: one can start the boxes with any independent family, so each independent family can be enlarged to a basis. And if a family reaches all, one can allow only jars from this family. A maximal independent choice among them is a basis: each other jar of the family can be mixed from the chosen ones, and so everything can. If finitely many jars reach all, one needs no lemma. Tale 1.5 will show that then no independent family is larger than these, so the plan "put one more in" must come to an end.

## What is on the card

So Forsolk could write after all. Under the headline he wrote with a firm hand: *This shelf has a basis.*

Oliver bent over the card. "And which one?" The space below stayed white. The proof says that there is a maximal family, and it says nothing about how to name a single jar beyond the first few.

![Figure 5. The card as it hangs there today.](figs/05-en.svg)

::: {.verse}
**The White Card**

| "There is a basis," says the card,
|     And not a word beside.
| So Oliver looked long and hard
|     And tried the other side.
|
| The other side was white as snow.
|     "Which jars?" he asked. "And where?"
| The card says only what we know:
|     There is a basis there.
:::

Can one do anything with a basis that nobody has seen? A ribbon seller could. Her rule is that two pieces together cost what the pieces cost one by one: $f(s+t)=f(s)+f(t)$. So a ribbon twice as long costs twice as much, because it is two equal pieces. Half a ribbon costs half, and $\frac34$ of it costs $\frac34$. Everybody would think that then the price is proportional for every length. But she asks 1 coin for 1 metre and, as a special offer, 0 coins for $\sqrt2$ metres.

Is she allowed to? The real numbers are a vector space over the fractions, because one can add lengths and stretch them by fractions. In it $1$ and $\sqrt2$ are independent, since $\sqrt2$ is not a fraction. So each length $a+b\sqrt2$ with fractions $a$ and $b$ has one bill only, and she may charge $a$ for it. No customer can ever catch her in a contradiction.

| Length | in metres, about | Price |
|---|---|---|
| $1$ | 1 | 1 |
| $2\sqrt2$ | 2.83 | 0 |
| $3-2\sqrt2$ | 0.17 | 3 |
| $3+2\sqrt2$ | 5.83 | 3 |

A piece as long as a hand costs three coins, and a piece as long as a sofa costs nothing. And other lengths, $\sqrt3$ or $\pi$? Enlarge $1,\sqrt2$ to a basis of all real numbers over the fractions, and set the price of all other members of the basis to 0. Now each length has a price, and the sums are still right. Nobody can draw up the full price list. But that it exists teaches something: "the prices of the parts add up" is not enough for a proportional price. One more condition is needed, and "no price is below 0" will do. Then a longer piece never costs less than a shorter one, and each length is squeezed between fractions, for which the price is proportional.

![Figure 6. Prices of the lengths a + b√2 for whole numbers a and b from −4 to 4. The line is the proportional price. All these points obey the rule f(s + t) = f(s) + f(t).](figs/06-en.svg)

## The road so far

![Figure 7. The road of this tale. The step from the chain to the maximal member is taken on trust.](figs/07-en.svg)

The card was hung up. Oliver walked round it once more, and then he said that he could live with "exists", but that he would like to know at least how many jars it was. That is a good question, and there is a trap in it. If two people choose different jars for the same shelf, must they need the same number?

## The mathematical secret

> **Enlarging:** if $S$ is a linearly independent set in $V$ and $v$ is not in the span of $S$, then $S\cup\{v\}$ is linearly independent. So a maximal linearly independent set is a basis.
>
> **Chain:** a collection of sets such that for any two of them $A\subseteq B$ or $B\subseteq A$.
>
> **Zorn's lemma** (an axiom, equivalent to the axiom of choice): if in a non-empty collection $\mathcal C$ of sets each chain has a member of $\mathcal C$ that contains all sets of the chain, then $\mathcal C$ has a maximal member.
>
> **Theorem.** Let $V$ be a vector space over a field $F$.
>
> 1. $V$ has a basis.
> 2. Each linearly independent set is contained in a basis.
> 3. Each set whose span is $V$ contains a basis.
> 4. For each subspace $W$ there is a **complement**: a subspace $U$ such that each $v$ in $V$ is $v=w+u$ for exactly one $w$ in $W$ and one $u$ in $U$.

How to read the signs: $S\cup\{v\}$ is the set $S$ with $v$ put in, and $A\subseteq B$ means that each member of $A$ is in $B$. For line 4 one takes a basis of $W$ and enlarges it to a basis of $V$. The members that were added have the span $U$. It is a choice: in the plane each line through $\mathbf 0$ except $W$ itself is a complement of the line $W$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A jar may join | An arrow that sticks out of the plane | To make a family larger without a fault |
| Chain | Boxes, each inside the next | To describe what has been reached after endlessly many steps |
| The large box | A bill has finitely many lines | The proof that nothing breaks at the end |
| Maximal | Nothing more can join | It is a basis |
| "Exists" | A white card with one true sentence | To prove things about all vector spaces |

## Think about it

1. The family $(1,1,0)$, $(0,1,1)$ of lists of three fractions is independent. Enlarge it to a basis.
2. Look at the collection of all subsets of the whole numbers $1,2,3,\dots$ that do not contain **all** of them. Does it have a maximal member? Does the condition of Zorn's lemma hold?
3. What does the ribbon seller charge for $5-\sqrt2$ metres and for $\sqrt2-1$ metres?

::: {.answers}
**Answers.** 1. One needs a list that cannot be mixed from the two. The mixtures are $(a,a+b,b)$, so the middle number is the sum of the outer ones. For $(1,0,0)$ this is not so, and it may join. The three are a basis, because from them one gets $(0,1,0)$ and then $(0,0,1)$. 2. There are many maximal members: all numbers except one of them, for example all except 7. But the condition does not hold. The sets $\{1\}$, $\{1,2\}$, $\{1,2,3\}$ and so on are a chain, and only the set of all whole numbers contains all of them. So the lemma says "if", and a maximal member can exist without it. 3. For $5-\sqrt2$ she charges 5. For $\sqrt2-1$ she charges $-1$: she pays one coin to everybody who takes that piece away.
:::

## History notes

**A name that Zorn did not choose.** Max Zorn was born in Krefeld in 1906. In 1935 he published the paper "A remark on method in transfinite algebra". He called his sentence a "maximum principle", and he wanted it to be used in algebra as an axiom. Felix Hausdorff and Kazimierz Kuratowski had stated similar principles earlier. The name "Zorn's lemma" stands in print in a book by John Tukey of 1940. Zorn himself said later that the name was already going round before the paper was out. For years he also published a newsletter of one sheet, which called itself the world's smallest newspaper.

*Source: J. J. O'Connor and E. F. Robertson, "Max August Zorn", MacTutor, University of St Andrews; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (Z)".*

**A basis for all real numbers.** Georg Hamel used such a basis in 1905 for the question of the ribbon seller: which functions satisfy $f(s+t)=f(s)+f(t)$? For this he took a basis of the real numbers over the fractions, and it was one of the first papers that used the axiom of choice openly. To this day a basis of this kind is called a Hamel basis.

*Source: J. J. O'Connor and E. F. Robertson, "Georg Karl Wilhelm Hamel", MacTutor, University of St Andrews.*
