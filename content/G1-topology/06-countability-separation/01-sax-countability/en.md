---
title: The Directory in Eleven Carts
form: 2
quote: "Infinitely many pages are no trouble. I only ask that they come one at a time."
by: "The bookbinder, on the ninth cart"
---

The new directory of Topolia was delivered to the post office in eleven carts, and that was only the letter A.

Edmund the postmaster had ordered it himself. He had a long moustache, a brass magnifying glass and a passion for order, and he wanted a page for each open district of the town. A district is open, in Topolia, if each resident of it can take a small step to any side and is still inside. Join two open districts, and you often have a third, and the part that two of them share is open as well. The bookbinder had bound day and night, and for each page that he finished, the town had thought of a hundred more.

Alice, Oliver and Professor Abel had only come in to buy a stamp. They found the way to the counter blocked by the letter A.

"There are infinitely many houses," said Oliver, "so there must be infinitely many pages. You need a longer wall."

The bookbinder sat down on the ninth cart. He said that he would not bind one page more until somebody told him what a page was for. It was the best question that anybody asked in the post office that year, and nobody thanked him for it.

## What a page is for

Edmund took a letter from the pile to show him. It was for a house, let us call it $x$, and the sender had added a condition: *Stay inside the district $V$, because of the dog in the next street.* So the postman looks for a page that holds the house $x$ and does not stick out of $V$ anywhere. With such a page in his hand he meets no dog. The district $V$ itself need not be in the book at all.

![Figure 1. The house x in the open district V, and a page B that holds the house and stays inside V. An open district has a dashed edge in all these pictures.](figs/01-en.svg)

Alice wrote it on the back of the letter A. The book is good enough if, for each house $x$ and each open district $V$ around $x$, there is a page $B$ with

$$x\in B\subseteq V.$$

The sign $\in$ says "lives in", and $\subseteq$ says "lies inside". All the open districts together are the *topology* of the town, and a book with this property is called a **basis** of the topology. Each open district is then the union of the pages inside it, so nothing is lost if it has no page of its own.

This changes the question. It is no longer how many districts the town has, but how few pages will do. Infinitely many, very likely. But one "infinitely many" is not like another. A list can go on for ever and still be of use, if each page on it has a number. Then a postman who turns the pages one by one comes to each of them some day. A collection that fits on such a list, finite or not, is called **countable**. The fractions fit on one: in round $n$, write down all fractions from $-n$ to $n$ whose denominator is at most $n$. Each round is finite, so each fraction has its turn. The real numbers do not fit. Whatever list you write, build a decimal from the digits $1$ and $2$ that differs from the first number in the first place after the point, from the second number in the second place, and so on. It is not on the list.

## A list for each house

Long Street has a house for each real number, and the number is painted on the door. Take the house with the number $\sqrt2=1.41421\ldots$ and write a list for this house alone. District number $n$ on the list reaches from $\sqrt2-\frac1n$ to $\sqrt2+\frac1n$, without the two ends.

Now the letter comes with $V=(1.4,\ 1.42)$, which is all the houses between $1.4$ and $1.42$. Which district on the list stays inside?

| Number $n$ | From | To | Does it stay inside $V$? |
|---:|---:|---:|---|
| 1 | 0.4142 | 2.4142 | no |
| 10 | 1.3142 | 1.5142 | no |
| 100 | 1.4042 | 1.4242 | no, it sticks out on the right |
| 173 | 1.4084 | 1.4200 | yes, with a hair to spare |

![Figure 2. The first districts on the list of the house √2. The list never ends, and there is no smallest district on it. For each V, some district on the list is small enough.](figs/02-en.svg)

It works for every other $V$ too. The house has some room in $V$ on both sides, and some day $\frac1n$ is smaller than that room. A space in which each point has a countable list like this is called **first countable**. The name does not count the houses. It says that, however many districts there are around a house, one list of them is enough.

## The postman goes for a walk

A list like that can do more than find pages. Suppose that some people have had a yellow letter, and Mrs Finch, at house $x$, has had none. But in each open district around her, however small, lives somebody who has. If $A$ is the set of the people with a yellow letter, Mrs Finch is in the **closure** of $A$, written $\overline A$: no open district around her can keep $A$ out.

Can the postman walk through $A$ and come closer and closer to her? He takes the list of her house. If a district sticks out of an earlier one, he keeps only the part that they share, which is open too. So he has districts $V_1\supseteq V_2\supseteq V_3\supseteq\cdots$, each inside the one before, and in each of them he visits one person with a yellow letter: $a_1$, then $a_2$, then $a_3$.

![Figure 3. One visit in each district of the list. From visit n on, the postman never leaves the district V with number n again.](figs/03-en.svg)

Now choose any district around Mrs Finch, as small as you like. Some $V_n$ fits inside it, and from visit $n$ on the postman does not leave it any more. That is what it means to say that the sequence $a_1,a_2,a_3,\ldots$ **converges** to $x$. So in a first countable space, a point is in the closure of $A$ exactly when some sequence of points of $A$ converges to it.

Oliver said that this was a lot of paper for something that everybody knew.

## The complaint from Upper Topolia

Professor Abel asked whether there was any post from Upper Topolia. Edmund went pale and brought a box. Each day for years, Mrs Finch's cousin in Upper Topolia had sent the same complaint: *There is an open district around my house in which no postman has ever been seen.* The postman swore that he had been walking towards her all that time.

Upper Topolia has more people than any list can hold, and one strange law. Only huge districts are open: the people who are left outside must fit on a list. (The empty district is open too, as everywhere.) So in each open district around the cousin there are still countless others. She is in the closure of the set of all the others.

And the postman? He visits $a_1,a_2,a_3$ and so on, and that is a list. So the district "everybody who is not on the postman's list" is open. The cousin lives in it, and he has never set foot there.

![Figure 4. In Upper Topolia, the people whom the postman visits fit on a list. All the others together are an open district, so his walk does not converge to the cousin.](figs/04-en.svg)

The complaint was true, and it would be true for each walk past other people's doors that he could ever make. She is in the closure of a set, and no sequence of that set converges to her. So her house can have no countable list, because with a list the postman would have found the way.

## One book for the whole town

Edmund wanted to know about the carts. If each house on Long Street has its own list, that is still a list for each real number, and the bookbinder was already putting on his hat.

But why should each house have its own page? Alice looked again at $\sqrt2$ and $V=(1.4,\ 1.42)$. There is a fraction between $1.4$ and $\sqrt2$, for example $1.41$, and there is one between $\sqrt2$ and $1.42$, for example $1.415$. The page $(1.41,\ 1.415)$ holds the house and stays inside $V$. The house is not in the middle of the page, and it does not mind.

![Figure 5. The page from 1.41 to 1.415 has fractions as ends. The house √2 is not in the middle, but it is on the page, and the page is inside V.](figs/05-en.svg)

Between two different real numbers there is always a fraction. So the pages with fractions as ends are enough for each house on the street, and these pages fit on one list. Take the ends from the rounds of the fractions. Round 1 has the ends $-1,0,1$, and that makes $3$ pages. Round 2 has nine ends, from $-2$ to $2$ in steps of one half, and that makes $36$. Each round is finite, and each page has its turn some day. A space with a countable basis is called **second countable**. The pages that hold one house are then also a list for that house, so a second countable space is first countable as well.

The bookbinder took his hat off again. He had not expected to be a happy man that day, and while he looked for his glue he sang:

::: {.verse}
**The Bookbinder's Song**

| I bound a page for every street,
|     I bound them by the score,
| And any two I put to bed
|     Got up as twenty more.
|
| I glued by day, I stitched by night,
|     I glued my whiskers too,
| Till someone asked the thing at last:
|     "What must a page then do?"
|
| "Keep in the house, keep out the dog."
|     Is that the whole of it?
| Then number me the pages, sir,
|     And every one will fit.
:::

## Two presents

Whoever has one book for the whole town also gets two presents.

The first is a list of representatives. Choose one resident from each page that is not empty. Each open district that is not empty holds a whole page, so it holds a representative. A set that has a member in each such district is called **dense**, and a space with a countable dense set is called **separable**.

The second is about lamps. Suppose that the town has hung up far too many street lamps. Each lights an open district, and together they light every house. Go through the book, and for each page that lies completely in the light of some lamp, keep one such lamp. Turn off all the others. Is any house dark now? No: a house lay in the light of some lamp, so it was on a page inside that light, and this page has kept a lamp. A countable list of lamps is enough. A space where this works for every open cover is called a **Lindelöf** space. If finitely many lamps are always enough, the space is called compact. A list is a more modest wish.

![Figure 6. Below the street, six pages of the book, each with one representative. Above it, the lamps. Each page keeps one lamp that lights all of it, and the grey lamps may go out.](figs/06-en.svg)

"Then it is four names for one thing," said Oliver.

## Five o'clock

The clock on the roof struck five. The post office does not deliver at a moment but in a slot. A slot $[a,b)$ begins with its first moment $a$ and ends just before $b$. Edmund uses such slots, and all unions of them, as the open districts of time. Each moment $x$ has its own list, the slots $[x,x+\frac1n)$. The moments that are fractions are representatives, because there is one in each slot. A list of lamps is enough here too, but the proof is longer than this evening, so we only believe it.

And one book for all moments? Take the moment $x$ and the slot $V=[x,x+1)$. The page that we need must hold $x$, and it must hold nothing earlier than $x$. So $x$ is the first moment on the page. But a page has at most one first moment.

![Figure 7. The slot V begins at x. A page that begins earlier sticks out on the left, and a page that begins later has lost x. Only a page that begins exactly at x will do.](figs/07-en.svg)

So each moment needs a page that it shares with no other moment, and no list holds that many pages. Alice put the towns into a table. The Hermits are new there: they are more than any list can hold, and each lives so far from the others that his house alone is an open district.

| Town | Own list for each point | One book | A list of representatives | A list of lamps |
|---|---|---|---|---|
| Long Street | yes | yes | yes | yes |
| The slots | yes | **no** | yes | yes |
| The Hermits | yes | no | no | no |
| Upper Topolia | no | no | no | yes |

No two columns are alike, so these are not four names for one thing. Only the column "One book" pulls the others along: a yes there is a yes in the whole row. In a town with a ruler, where the open districts come from a distance, a yes in any one of the last three columns gives the other two. With representatives, for example, the districts of radius $1,\frac12,\frac13,\ldots$ around each of them make a book. The slots have representatives and no book, so no ruler in the world fits the slots.

## The road so far

![Figure 8. One book for the town gives all the other lists. Only in a town with a ruler do two of the arrows have a way back.](figs/08-en.svg)

By evening Long Street had its directory. It has a first page, a second page and no last one, and the wall for it is as long as Oliver had said. For the slots, the bookbinder sent his regrets, in verse:

::: {.verse}
**With Regret, the Bookbinder**

| A list for you, a list for me,
|     Will bring the postman round.
| One book for all is harder work,
|     And is not always found.
|
| But if you own a book like that,
|     Two presents come by post:
| A list of folk who speak for all,
|     And lamps, one list at most.
|
| The slots have lamps, the slots have folk,
|     A list at every door,
| But not one book: for every page
|     A moment wants one more.
:::

Edmund locked the door. Then somebody knocked, and it was the postman, with two letters that he had carried back from Fog Street. One was for Alfred and one was for Wilfred. In the whole new directory, he said, each page that has Alfred on it has Wilfred on it too. Which letter goes to which man?

## The mathematical secret

> Let $X$ be a topological space.
>
> **Basis:** a family of open sets such that, for each open $V$ and each $x\in V$, some $B$ of the family has $x\in B\subseteq V$.
>
> **First countable:** each point $x$ has a countable list $V_1,V_2,\ldots$ of open sets around $x$ such that each open set around $x$ contains one of them. **Second countable:** $X$ has a countable basis.
>
> **Separable:** some countable $D\subseteq X$ has $\overline D=X$. **Lindelöf:** each open cover has a countable subcover.
>
> **Theorem.** If $X$ is first countable and $A\subseteq X$, then $x\in\overline A$ exactly when some sequence of points of $A$ converges to $x$.
>
> **Theorem.** Second countable gives first countable, separable and Lindelöf. For a space whose open sets come from a distance, second countable, separable and Lindelöf are the same.

How to read the signs: $x\in V$ says that the point $x$ is in the set $V$. $B\subseteq V$ says that each point of $B$ is in $V$. The bar in $\overline A$ makes the closure of $A$: all points $x$ such that each open set around $x$ meets $A$. An open cover is a family of open sets that together contain all of $X$, and a subcover keeps some of them and still covers.

In the first theorem, one half is free. If a sequence of $A$ converges to $x$, then each open set around $x$ holds points of $A$, in every space. Only the other half needs the list, and Upper Topolia shows that it can fail without one.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Basis | A page that keeps the dog out | Describe all open sets with few |
| First countable | The list of the house √2 | Reach each limit point with a sequence |
| Second countable | One book, each page with a number | Do the work of all open sets on one list |
| Separable | One representative from each page | Speak for everybody with a countable set |
| Lindelöf | One lamp kept for each page | Cut an open cover down to a list |
| The slots | A page has only one first moment | See that the last two do not give a book |

## Think about it

1. Why does it matter that the ends of the pages of Long Street are fractions? What happens if Edmund allows all real numbers as ends?
2. A town has only finitely many people, whatever its open districts are. Is it second countable?
3. In the slots, does the sequence $\frac12,\frac13,\frac14,\ldots$ converge to $0$? And $-\frac12,-\frac13,-\frac14,\ldots$?

::: {.answers}
**Answers.** 1. With all real numbers as ends the book is still a basis, but it does not fit on a list. The fractions lie close enough together to put an end between any two real numbers, and there are few enough of them for a list. 2. Yes. A finite town has only finitely many districts, so the full directory is already a finite list. 3. The first one does: each slot that begins at $0$ holds all $\frac1n$ from some $n$ on. The second one does not: the slot $[0,1)$ holds $0$ and not a single one of these moments. In the slots one can come to a moment only from later moments.
:::

## History notes

**A list out of any cover.** The space of the lamps is named after Ernst Lindelöf, who spent almost his whole life at the university of Helsinki. In 1903 he proved that, from any family of open sets in ordinary space, one can choose a countable part that covers just as much. He also worked on differential equations and on functions of a complex number. Later in his life he gave up research and wrote textbooks for his students. Today his name stands on every space in which each open cover can be cut down to a list. The proof with one lamp for each page works wherever there is a numbered book.

*Source: J. J. O'Connor and E. F. Robertson, "Ernst Leonard Lindelöf", MacTutor History of Mathematics; Encyclopedia of Mathematics, "Lindelöf space"; Math 3.0 Handbook, G1, notes to Chapter 6.*

**Two axioms of counting.** The numbers "first" and "second" come from a book of 1914, the *Grundzüge der Mengenlehre* of Felix Hausdorff. He built the theory of topological spaces from a few laws about neighbourhoods, and he put two laws of counting beside them: a list for each point, and one list for the whole space. Hausdorff had begun with astronomy, and under the name Paul Mongré he had published philosophy, poems and a play that was a success on the stage. We still count the two laws in his order, although a book for the whole town always contains the lists for its houses.

*Source: J. J. O'Connor and E. F. Robertson, "Felix Hausdorff", MacTutor History of Mathematics; Math 3.0 Handbook, G1, notes to Chapter 6.*
