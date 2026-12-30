---
title: The Journal with Two Clocks
form: 2
quote: "Sir, I am sending your book back. It has a first page, but after every page come two next ones."
by: "The bookbinder, to Mr Moore, for the third time"
---

"I can tell you when I wrote a page," said Mr Moore, "but not whether it was before or after the others." And he opened the journal that had two numbers on each page.

He was on his way to a lake that nobody had ever seen. He had two instruments with him, a compass and a star glass, and a clock hung on each of them. One clock struck whenever he had read the compass. The other struck whenever he had caught a star. In a week of cloud only the first one struck. In a week of frost the needle froze, and only the second one did. So the page with the number $(m,n)$ says what he knows after $m$ readings of the compass and $n$ stars. There is such a page for each two numbers, which is why no binder has ever taken the book back.

Oliver cannot bear a book without an order. He took the pages out and began to put them into one pile, as one does with pages: $(1,1)$, $(1,2)$, $(1,3)$, $(1,4)$. He wanted to begin with the second row as soon as he had finished with the first. By supper he had come to $(1,212)$, and Alice asked him the question that spoiled his soup. How can one read a book to its end when nobody can say which page comes next? And why should such a book reach a place that no list can reach?

## Which page is later

Moore calls a page **later** than another one if neither of its clocks has gone back. So $(3,3)$, $(2,4)$ and $(5,7)$ are all later than $(2,3)$. A page also counts as later than itself, which saves words.

With the pages $(2,5)$ and $(5,2)$ this does not work at all. On the first one he knows more stars, on the second one he knows the compass better. Neither is later than the other. But the page $(5,5)$ is later than both of them, and it can use everything that both of them know.

![Figure 1. The first number m goes up, and the second number n goes to the right. On the left all pages later than (2, 3) are grey. On the right the pages (2, 5) and (5, 2) have no order between them. Light grey pages are later than one of the two, and the dark corner that begins at (5, 5) is later than both.](figs/01-en.svg)

Oliver asked whether it is then enough to call anything "later" that one likes. It is not. Three rules must hold, and each of them has work to do.

| Rule for "later" | In the journal | What it is for |
|---|---|---|
| Each page is later than itself | $(2,3)$ and $(2,3)$ | "From this page on" includes this page |
| What is later than a later page is later | $(2,3)$, $(3,3)$, $(5,7)$ | One can go on and never falls back |
| Each two pages have a common later page | $(5,5)$ for $(2,5)$ and $(5,2)$ | What two pages know can be used together |

A set that is not empty and has such a "later" is called a **directed set**. The numbers $1,2,3,\ldots$ are one. There each two pages can even be compared, but nobody asked for that.

The third rule looks harmless until it is broken. The soup of the club is chosen by a committee with the members 1, 2 and 3, and their table has two chairs. So the groups that can meet have at most two members, and a group is later than another one if it contains it. Now $\{1,2\}$ and $\{3\}$ have no common later group, because three people do not fit at the table. The minutes say that from the group $\{1,2\}$ on the soup is pea soup. They also say that from the group $\{3\}$ on it is bean soup. Both are true, and the cook is in despair.

![Figure 2. An arrow goes from each group to a later one. With three chairs all groups come together at the top. With two chairs {1, 2} and {3} never meet again.](figs/02-en.svg)

## What it means to get to the lake

On the page $(m,n)$ stands a place on the map, and Moore knows how much he can be wrong there: at most $\frac1m+\frac1n$ miles. He draws a ring with the radius $\frac1{10}$ mile round the lake. From which page on are all his places in the ring?

| Page | He can be wrong by | In the ring? |
|---|---:|---|
| $(1,1)$ | $2$ miles | not sure |
| $(1,212)$ | more than $1$ mile | not sure |
| $(20,20)$ | $\frac1{10}$ | just on the edge |
| $(21,21)$ | $\frac2{21}$, about $0.095$ | yes, and so are all later pages |

One such page exists for each ring, however small. That is all one asks. But look how many pages are not later than $(21,21)$. The whole first row is among them, all of it, and there he can always be wrong by more than a mile. For a sequence "from some number on" means "all but finitely many". Here infinitely many pages may stay outside, and it does no harm. And this was what had happened to Oliver. He had taken one endless row for the book. His second clock ran, and his first clock stood still.

![Figure 3. Each square is a page. On the orange pages he can be wrong by less than 1/10. All pages later than (21, 21) are orange. The first row, which Oliver read, has no orange page however far one goes.](figs/03-en.svg)

A journal of this kind is called a **net**: a directed set of pages, and on each page $\alpha$ a point $x_\alpha$ of the space. The net **converges** to $p$ if for each neighbourhood $U$ of $p$ there is a page from which on all entries lie in $U$. Each sequence is a net, with the page numbers $1,2,3,\ldots$

::: {.verse}
**The Two Clocks**

| One clock strikes when the stars are clear,
| One when the needle finds the north.
| Two pages sometimes will appear
| Where neither brings the other forth.
|
| Yet turn the leaves, and there will be
| A page that both of them precede.
| It sees what each of them could see,
| And from that page on you may read.
:::

## Page numbers for the red card

For Moore's lake one could still have saved the old lists, with the pages $(1,1),(2,2),(3,3)$ and so on. For the box in the smoking room one cannot. There one may take out as many cards as fit on a list, and no sequence of white cards converges to the red one. A journal with the page numbers $1,2,3,\ldots$ has too few pages, for all its entries together are only one more list. Alice thought about what else the page numbers could be, and she found it on the lid. They are the lists themselves.

So she made a journal whose page number is a list of white cards. A page is later than another one if its list contains all cards of the other list. Two lists have a common later page, because one can shuffle them into one. And on the page with the list $L$ she wrote a white card that is *not* on $L$. There always is one.

Now fence off the red card as you like. You take out a list $L_0$, and what is left is your neighbourhood. From the page $L_0$ on, each entry is a card that is not on $L_0$, so it still lies in the box. The journal converges to the red card. It is still the same box, but now there are enough pages.

![Figure 4. Three pages of Alice's journal. The number of a page is a list, and the entry is a white card that is not on it. The page below is later than both pages above.](figs/04-en.svg)

The same works for each point $p$ of each space. If $p$ lies in the closure of $A$, each neighbourhood $U$ of $p$ contains a point of $A$. Let the neighbourhoods themselves be the page numbers, smaller is later, and write on page $U$ some point of $A$ that lies in $U$. (Two neighbourhoods have their overlap as a common later page.) This net converges to $p$. And if a net of points of $A$ converges to $p$, then each neighbourhood of $p$ contains entries, so $p$ is in the closure. Nets find the closure in each space.

To be fair, something has been borrowed here. On each of these pages one has to choose a point, and there is no rule that says which. That one may make all these choices at once is the **axiom of choice**. For the gate at the end of the long road one does not need it. There the page numbers are the stones, and on the page of a stone one writes that stone.

## The machine and the two limits

The machine with the two lamps had passed each test with a sequence. Alice now fed it with her journal. The cards were white, so the white lamp stayed on, page after page. But the journal converges to the red card, and for this card the red lamp lights. She had caught it. Whenever a machine is not continuous at a point $p$, some net shows it. For this means that there is a neighbourhood $V$ of $f(p)$ such that each neighbourhood $U$ of $p$ has a point that $f$ does not send into $V$. Write such a point on page $U$, and the results never come near $f(p)$.

Can a journal have two limits? In a **Hausdorff** space, where two different points always have two neighbourhoods that share no point, it cannot. From some page on the entries would lie in the first one, from another page on in the second one, and on a common later page in both. Here the third rule does its work. In the box it is different. Take the cards $3$ and $8$. After each two lists there are still cards that belong to both neighbourhoods. So use pairs of neighbourhoods as page numbers and write on each page a card from both. This net converges to $3$ and also to $8$. In general a space is Hausdorff exactly when no net has two limits. Sequences do not see this: in the box no sequence has two limits, and still the box is not Hausdorff.

![Figure 5. A neighbourhood of card 3 and a neighbourhood of card 8 are both the box without a list. They always share cards, and a net of shared cards goes to both.](figs/05-en.svg)

## A journal that is copied out

The forgetful ant of the kitchen comes back to her start again and again, and each time she also comes nearer to the sugar. She has no limit. But after each second there is a later one at which she is in the ring you have named. A place $p$ with this property, for each neighbourhood, is called a **cluster point** of the journal. The ant has two, the sugar and her start.

For a cluster point one can make a new journal that does go there. Oliver copied the journal of the forgetful ant and left out each second at which she was at her start. From $1,\frac12,1,\frac14,1,\frac18,\ldots$ he got the distances $\frac12,\frac14,\frac18,\ldots$, and his copy goes to the sugar. Such a copy has pages of its own and a "later" of its own, and on each new page is a pointer to the old page that was copied. It is called a **subnet** if it gets beyond each old page for good: name any old page, and from some new page on all pointers go to pages later than that one. The pointers may repeat a page, and they may go back a little, as in the picture.

![Figure 6. Oliver's copy points to the old pages 3, 1, 7, 5, 11, 9, 15, 13. It goes back each second time, but from new page 7 on all pointers are beyond 10. The copied distances go to 0.](figs/06-en.svg)

::: {.verse}
**Oliver Copies the Journal**

| He copied three, he copied one,
|     Then seven and then five.
| "You're going backwards!" "That is fun,
|     And still I shall arrive.
|
| So name a page, and name it late:
|     I'll get beyond it yet,
| And after that you need not wait,
|     For back I shall not get."
:::

A point is a cluster point of a net exactly when some subnet converges to it. To make the subnet, one has to choose the new page numbers well. A new page is a pair $(\alpha,U)$: an old page $\alpha$, and a neighbourhood $U$ of $p$ in which the entry of $\alpha$ lies. Its pointer goes to $\alpha$. A pair is later than another one if its old page is later and its neighbourhood lies inside the other. Do two pairs have a common later one? Take the overlap of the two neighbourhoods. Because $p$ is a cluster point, some page later than both old pages has its entry in there. So the pairs are directed, and going on one gets beyond each old page and into each neighbourhood. If one admits only subsequences, the theorem is false. The handbook has a sequence with a cluster point to which no subsequence goes.

## Bills in a bag

What does one do with such journals, if one is not looking for a lake? Moore turned out a bag with the bills of his journey, in no order at all, and he had to add them. Here a page number is a heap of finitely many bills, a heap is later if it contains the other one, and the entry is the sum of the heap. If the bills are $\frac12,\frac14,\frac18,\ldots$, then from the heap of the first four on each sum lies between $\frac{15}{16}$ and $1$. The net converges to $1$, and nobody has ever said which bill comes first.

In his second bag there were bills and refunds: $1,-\frac12,\frac13,-\frac14,\ldots$ One after another they have a limit, about $0.693$. In a bag they have none. For take any heap, say the first ten papers with the sum $0.646$. Add the bills $\frac1{11},\frac1{13},\ldots,\frac1{75}$, only the bills, and the sum goes up by more than $1$. This can be done after each heap, so no page is late enough. A sum without an order has a limit exactly when the sum of the sizes, with all signs plus, is finite.

![Figure 7. Two bags. On the left all later sums stay in the narrow band. On the right one can always go up by more than 1, whatever is already in the heap.](figs/07-en.svg)

| Journal | Page number | Later | Entry |
|---|---|---|---|
| The tired ant | a second | a greater number | her place |
| Moore | two numbers | no number is smaller | place of the lake |
| Alice's box | a list of cards | contains the other list | a card that is not on it |
| The gate | a stone | further along the road | the stone itself |
| The bag | a heap of bills | contains the other heap | its sum |

## The road so far

![Figure 8. From two clocks to a bag of bills.](figs/08-en.svg)

Oliver put his pile back into the book, page $(1,212)$ on top. Then somebody rang the bell at the kitchen door, and it was Victor, the painter, who wanted to borrow a sieve. He looked over Moore's shoulder and praised the lake. But he did not see why anybody should write down when he had thought what. A painter needs to know where a thing is. He asked for a rubber and wanted to rub out all the page numbers. What is left of a journey if one forgets the when and keeps only the where?

## The mathematical secret

> **Directed set.** A set $D$ that is not empty, with a relation $\preceq$ such that $\alpha\preceq\alpha$, such that $\alpha\preceq\beta$ and $\beta\preceq\gamma$ give $\alpha\preceq\gamma$, and such that for all $\alpha,\beta\in D$ there is $\gamma\in D$ with $\alpha\preceq\gamma$ and $\beta\preceq\gamma$.
>
> **Net.** A net in $X$ is a map $D\to X$, written $(x_\alpha)_{\alpha\in D}$. It converges to $p$ if for each neighbourhood $U$ of $p$ there is $\alpha_0$ with $x_\alpha\in U$ for all $\alpha\succeq\alpha_0$.
>
> **Closure, continuity, limits.** In each space: $p\in\overline A$ exactly when a net in $A$ converges to $p$. A map $f$ is continuous at $p$ exactly when $x_\alpha\to p$ always gives $f(x_\alpha)\to f(p)$. A space is Hausdorff exactly when no net has two different limits.
>
> **Subnet and cluster point.** The point $p$ is a cluster point if for each neighbourhood $U$ of $p$ and each $\alpha_0$ there is $\alpha\succeq\alpha_0$ with $x_\alpha\in U$. A subnet is $y_\beta=x_{\varphi(\beta)}$ with $\varphi\colon E\to D$, where $E$ is directed and for each $\alpha_0$ there is $\beta_0$ with $\varphi(\beta)\succeq\alpha_0$ for all $\beta\succeq\beta_0$. A point is a cluster point exactly when a subnet converges to it.

Read $\alpha\preceq\beta$ as "$\beta$ is later than $\alpha$", and $\beta\succeq\alpha$ says the same. The arrow in $x_\alpha\to p$ means "converges to". $D$ is the set of the page numbers of the old journal, $E$ that of the new one, and $\varphi$ is the pointer.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Directed set | Two clocks, and a page that is later than both pages | Go on without one single order |
| Net | A journal with an entry on each page | Reach places that no sequence reaches |
| Convergence of a net | From some page on all entries are in the ring | Say where the journal leads, though infinitely many pages are outside |
| Neighbourhoods as page numbers | The list of cards taken out is the number of the page | Find each point of a closure, and each point where a machine tears |
| Hausdorff | Pea soup and bean soup cannot both win | Know that a limit is the only one |
| Subnet | A copied journal with pointers | Go to a cluster point |
| Sum without an order | A bag of bills | See when the order of a sum does not matter |

## Think about it

1. Find a page later than both $(7,2)$ and $(4,9)$. Which is the first one?
2. From which page $(m,m)$ on is Moore's possible error, $\frac1m+\frac1n$, smaller than $\frac12$ mile? Is it also smaller on the page $(3,100)$?
3. The numbers $\ldots,-2,-1,0,1,2,\ldots$ with "greater is later" are a directed set. The entry on page $n$ is $2^{-n}$, so it is $\frac12$ on page $1$, $1$ on page $0$, $2$ on page $-1$ and $4$ on page $-2$. Does the net converge? What are its entries far back?

::: {.answers}
**Answers.** 1. $(7,9)$ is the first one, and each other common later page is later than it. 2. On $(4,4)$ the possible error is $\frac14+\frac14=\frac12$, which is just too much. On $(5,5)$ it is $\frac25$, and from there on it is smaller than $\frac12$. On $(3,100)$ it is $\frac13+\frac1{100}$, about $0.343$, so there it is smaller too, although this page is not later than $(5,5)$. 3. It converges to $0$, because from some page on all entries are as small as you like. Far back the entries $2,4,8,16,\ldots$ grow without bound, and this has no influence on the limit.
:::

## History notes

**The word that was nearly a way.** The real E. H. Moore was no explorer. From 1896 to 1931 he was the head of the mathematics department in Chicago. A gentle man, it is said, who could show impatience in class. In 1922 he and H. L. Smith published "A General Theory of Limits", and a paper of 1952 still has "Moore-Smith Limits" in its title. Its author, E. J. McShane, proposed the word stream, because what is later lies downstream. The short name net is by J. L. Kelley. He had also thought of calling the thing a way, and then a subnet would have been a subway. A page with two clocks is a good place to think of all three words.

*Source: J. J. O'Connor and E. F. Robertson, "Eliakim Hastings Moore", MacTutor History of Mathematics Archive; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (N)"; E. H. Moore and H. L. Smith, "A General Theory of Limits", American Journal of Mathematics 44 (1922); E. J. McShane, "Partial Orderings and Moore-Smith Limits", American Mathematical Monthly 59 (1952).*
