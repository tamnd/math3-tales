---
title: The Club of Those Who Have Not Arrived
form: 2
quote: "I said I was nearly there. That was a minute ago, and it has been truer every second since."
by: "The tired ant"
---

The Club of Those Who Have Not Yet Arrived has one rule that matters: whoever arrives must give back the key. The members are explorers. They spend the winter in the club, because the chairs are deep and the soup is hot, and each of them is on the way to somewhere. In forty years not one key has been given back.

The kitchen of the club is so warm that ants live there all winter. Oliver had put a lump of sugar on the stone table, and an ant had set out for it. She was a tired ant. In each second she managed only half of the way that was still left. After a minute you could not have pushed a hair between her and the sugar, and she was still walking.

Mr Moore, an explorer who had been on the road longer than anybody else, watched her over the rim of his soup plate. He wanted to know whether she must give back her key. "She is as good as there," said Oliver. "She will never touch the sugar," said Alice. Professor Abel, who came to the club for the soup, said that one ought to know what "arrive" means before one takes a key away from an ant.

So there were two questions on the table, beside the sugar. How can one say where a trip leads, if it never gets there? And can one get near to every place in this way, with a first step, a second step and a third?

## Rings of thread

Oliver still had the ruler from home in his pocket, the only one in Topolia. The ant had started one metre from the sugar. So her distances, second after second, were

$$1,\ \tfrac12,\ \tfrac14,\ \tfrac18,\ \tfrac1{16},\ \ldots$$

Alice looked for a way to test such a list. She laid rings of thread round the sugar, each smaller than the last, and asked of each ring: does the ant come in, and does she stay?

| Ring with this radius | The ant is inside from second | Her distance then |
|---|---:|---:|
| $\frac1{10}$ metre | 4 | $\frac1{16}$ |
| $\frac1{100}$ metre | 7 | $\frac1{128}$ |
| $\frac1{1000}$ metre | 10 | $\frac1{1024}$ |

![Figure 1. The first five places of the tired ant. The ring round the sugar has the radius 1/10. Its dashed edge does not belong to it.](figs/01-en.svg)

For each ring, however small, there is a second from which on the ant is inside. No ring can keep her out for good. That is what the list has instead of an arrival, and it does not matter that no second is the last.

Oliver thought that a visit should be enough. But there was a second ant on the table, a forgetful one. She went half of the way, remembered something, and went back to her start. The next time she came as near as a quarter of a metre, and again she went back: $1,\frac12,1,\frac14,1,\frac18,1,\ldots$ She visits each ring, but the small rings do not hold her, and nobody would say that her trip leads to the sugar.

![Figure 2. The distances of the two ants from the sugar, second by second. The grey band is the ring with the radius 1/10. One ant stays in it, and the other one leaves it each time.](figs/02-en.svg)

A ring needs a ruler, and in Topolia nobody but Oliver has one. But everybody there knows the neighbourhoods of a place. A **neighbourhood** of $p$ is a set in which $p$ has room on all sides, which means that it contains an open set with $p$ in it. So one can say the same thing without a ruler. A list $x_1,x_2,x_3,\ldots$ with one place for each number is a **sequence**. It **converges** to $p$ if for each neighbourhood $U$ of $p$ there is a number $N$ such that $x_n$ lies in $U$ for all $n\ge N$. Then $p$ is a **limit** of the sequence.

::: {.verse}
**The Tired Ant**

| "Each second, half the way is done,
|     And half is left to do.
| I'll not be there by set of sun,
|     Nor when the year is through.
|
| But lay a ring, however small:
|     I'll be inside it soon,
| And shan't come out again at all,
|     Not for a silver spoon."
:::

## One crumb from each ring

Now turn the question round. There is a place $p$ on the table, and there is a set $A$ of crumbs. Suppose that each neighbourhood of $p$, however small, has a crumb of $A$ in it. One cannot fence $p$ off from the crumbs. In the language of Topolia, $p$ lies in the **closure** of $A$, which is written $\overline A$. Is there then always a sequence of crumbs that converges to $p$?

Oliver said yes, and he had a method. He lays rings with the radii $1,\frac12,\frac13,\ldots$ round $p$ and takes one crumb from each. The crumb from ring $n$ and all later crumbs lie in ring $n$. So his crumbs form a sequence, and it converges to $p$.

![Figure 3. The dots are the crumbs of A. The rings have grey numbers. Oliver takes crumb 1 from the largest ring, crumb 2 from the next one, and so on. The crumbs lead to p.](figs/03-en.svg)

This is a good method. It works because the rings stand on a list, ring 1, ring 2, ring 3, and because this list is enough: whatever neighbourhood of $p$ you name, some ring of the list lies inside it. A space in which each point has such a list of neighbourhoods is called **first countable**. (Countable means that it fits on a list with the numbers $1,2,3,\ldots$) Each world with a ruler is first countable. Oliver was sure that every other world is too. To reach a place, he said, one only needs patience, and he had plenty of it.

## The box with one red card

In the smoking room of the club stands a box that holds one card for each real number. They are too many for any list. Cantor proved that whoever writes down real numbers one after another, for ever, leaves some of them out. The card with the number $0$ is red, and all others are white.

On the lid is written what a neighbourhood is in this box. *You may take cards out, as many as fit on a list, but no more. What stays in the box is an open set.* (The empty set is open too.) This is a proper list of open sets. If two people take out their lists one after the other, the two lists can be shuffled into one, so the overlap of two open sets is open.

Can one fence off the red card from the white ones? Take out any list you like. There are too many white cards for a list, so white cards are still in the box. Each neighbourhood of the red card has white cards in it, and the red card lies in the closure of the white ones.

Oliver took out his notebook, and with great patience he wrote a list of white cards that was to lead to the red one: $1,\frac12,\frac14,\frac18,\ldots$, the numbers of the ant herself. Then the professor took out exactly the cards that were on Oliver's list. That is allowed, because it is a list. What stayed in the box was a neighbourhood of the red card, and Oliver's trip was not inside from the tenth step on, nor from the millionth. It was never inside at all.

![Figure 4. On the left a list has been taken out of the box, and there are still white cards round the red one. On the right it was exactly Oliver's list, and none of his cards is left in this neighbourhood.](figs/04-en.svg)

He began a new list, and the professor took out the new list. After that Oliver put his pencil away. Patience was no help, for *each* list of white cards can be taken out. So no sequence of white cards converges to the red card. The only sequences that go there are those that finally stay on it, such as $5,3,0,0,0,\ldots$ With every other card $p$ it is the same. If a sequence goes to $p$, take out all of its cards that are not $p$. What stays is a neighbourhood of $p$, so from some step on the sequence is in it, and there it can only be on $p$ itself.

| | A world with a ruler | The box |
|---|---|---|
| Does each neighbourhood of $p$ meet $A$? | yes | yes, white cards are always left |
| Is a list of neighbourhoods enough for $p$? | yes, the rings $1,\frac12,\frac13,\ldots$ | no, or else Oliver's method would work |
| Does a sequence in $A$ go to $p$? | yes, one crumb from each ring | no, one can take out the whole sequence |

## The road with a gate

Oliver said that such things happen only in a box that somebody has made for the purpose. Mr Moore shook his head. "I have been walking on a road like that for forty years," he said.

On this road the stones have the numbers $0,1,2,3,\ldots$, and after all of them comes a stone $\omega$, which is read "omega". Then come $\omega+1$, $\omega+2$ and so on, and after all of these again a stone. That there is a road like this was found by Cantor too, and we have to believe him here. Two things are true of it. Before each single stone there are only so many stones as fit on a list. But all the stones of the road together do not fit on a list.

At the end of the road stands a gate with the name $\omega_1$. A neighbourhood of the gate contains the gate and everything from some stone on. Behind each stone there are more stones, so one cannot fence the gate off from the road.

Moore had put up a camp on stone $\alpha_1$, then one on $\alpha_2$, then one on $\alpha_3$, and so on. Before each camp there is only a list of stones, and endlessly many lists still make one list: take the first entry of list 1, then the second of list 1 and the first of list 2, then the third of list 1, the second of list 2 and the first of list 3, and so on. But the whole road does not fit on a list, so there must be a stone $\gamma$ behind all of his camps. The neighbourhood of the gate that begins after $\gamma$ contains not one of them.

![Figure 5. The long road. Before each stone there is only a list of stones. Behind all camps there is a stone γ, and the neighbourhood of the gate that begins after γ contains no camp.](figs/05-en.svg)

The gate lies in the closure of the road, and no sequence of stones converges to it. That was why Mr Moore still had his key.

## A machine that passes every test

One may shrug at this and stay at home. But whoever builds machines has to care. A machine $f$ is **continuous** if it does not tear anything: for each open set of results, the set of all inputs that lead into it is open too. One can say this with closed sets as well. A set is **closed** if everything outside it is an open set, or, which is the same, if it contains its own closure. So for each closed set of results the inputs that lead into it are closed: look at what is outside. Somebody who is used to a ruler would test the machine with sequences. If $x_n$ converges to $p$, then $f(x_n)$ must converge to $f(p)$.

Here is a machine with two lamps, a red one and a white one. Put in the red card, and the red lamp lights. Put in any other card, and the white lamp lights. Each lamp alone is an open set of results. Now test it with sequences. Those that converge in the box finally stay on one card, so the lamps finally stay as they are too. The machine passes each test that can be made with a sequence.

And yet it tears. The red lamp alone is an open set. The only card that leads to it is the red one, and the red card alone is not open, because to be left with it you would have to take out all the white cards, and they are no list.

![Figure 6. The machine with two lamps. Each sequence that goes to a card also goes to the right lamp. But the red lamp alone is open, and the red card alone is not.](figs/06-en.svg)

So in which worlds may one trust a test with sequences? A space is called **sequential** if a set is already closed when no sequence in it converges to a point outside it. In such a space the test for machines is a true test. (Take a closed set $C$ of results and a sequence of inputs $x_n$ that lead into $C$. If it converges to $p$, then $f(x_n)$ converges to $f(p)$, and $f(p)$ lies in $C$ because $C$ is closed. So $p$ leads into $C$ too. No limit falls outside the set of these inputs, and therefore it is closed.) Oliver's method shows that each first countable space is sequential. The converse is false: the handbook shows a sequential space that is not first countable. In the box the white cards are not closed, because the red card lies in their closure, and still no sequence of them has a limit outside. So the box is not sequential. Nor is the long road with its gate, for the same reason: the gate lies in the closure of the stones, and no list of stones goes there.

![Figure 7. Three kinds of spaces, one inside the other, with an example of each.](figs/07-en.svg)

## The road so far

![Figure 8. From the ant to the gate.](figs/08-en.svg)

Oliver tore the list out of his notebook, and Alice wrote something on the back of it.

::: {.verse}
**The Red Card**

| You made a list without an end,
|     You wrote it day and night.
| I took those cards away, my friend,
|     And still the rest was white.
|
| So bring another, thick or thin,
|     From one to who knows where.
| The card is red. No list gets in.
|     And yet the white is there.
:::

The tired ant was allowed to keep her key, but the club wrote her new address in its book, because one knew now where she was going. Mr Moore had finished his soup. He went to fetch his journal and laid it beside the sugar. It was as thick as a loaf, and its pages did not have the numbers $1,2,3$. They had two numbers each. What kind of numbers would be enough for a place that no list can reach?

## The mathematical secret

> **Convergence.** A sequence $(x_n)$ in a space $X$ converges to $p$ if for each neighbourhood $U$ of $p$ there is $N$ with $x_n\in U$ for all $n\ge N$.
>
> **Sequences and the closure.** If a sequence in $A$ converges to $p$, then $p\in\overline A$. If $X$ is first countable, the converse holds too: each $p\in\overline A$ is the limit of a sequence in $A$.
>
> **It can fail.** Let the real numbers have as open sets the empty set and all sets whose complement is countable. Then only sequences that are constant from some number on converge, but $0$ lies in the closure of the set of all other numbers. In $[0,\omega_1]$ the point $\omega_1$ lies in the closure of $[0,\omega_1)$, and no sequence in $[0,\omega_1)$ converges to it.
>
> **Continuity.** A continuous map takes a sequence with limit $p$ to a sequence with limit $f(p)$. If $X$ is sequential, a map with this property is continuous. Each first countable space is sequential.

Here $x\in U$ means that $x$ lies in $U$. The complement of a set consists of everything that is not in it. The box is the first example, and the long road with its gate is the second. $[0,\omega_1]$ contains the gate, and $[0,\omega_1)$ is the road without it.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Limit of a sequence | An ant that no ring can keep out for good | Say where a trip leads that never ends |
| Closure | A place that one cannot fence off from the crumbs | Find the places that belong to a set although they are not in it |
| First countable | One ring for each number, and that is enough | Know when Oliver's method works |
| The box | Whatever list you write, it can be taken out | See that some places have no list that leads there |
| The long road | A stone behind all camps | The same trouble, without a box |
| Sequential | No list leaves the set, so the set is closed | Know when a test with sequences can be trusted |

## Think about it

1. Why does the list $1,\frac12,\frac14,\ldots$ converge to $0$ on the table, but not in the box? The numbers are the same.
2. Which of these sequences converge to the red card in the box: $7,0,7,0,\ldots$ and $4,2,1,0,0,0,\ldots$?
3. What if the lid allowed you to take out only finitely many cards? Where does the list $1,\frac12,\frac14,\ldots$ go then?

::: {.answers}
**Answers.** 1. Convergence depends on the neighbourhoods and not only on the numbers. On the table each neighbourhood of $0$ contains a ring, and the list gets into it. In the box there is a neighbourhood from which exactly these numbers have been taken out. 2. Only the second one. From its fourth card on it stays on $0$. The first one is on card $7$ again and again, and one may take out card $7$. 3. Then it converges to the red card, because you can take out only finitely many of its cards, and all others stay. But for the same reason it converges to each other card too, so in that box a limit does not tell you much.
:::

## History notes

**Numbers after all the numbers.** The long road was built by Georg Cantor, and so was the proof that the real numbers do not fit on a list. In the 1880s he published a paper that is known by one word of its long title, the *Grundlagen*. In it numbers go on after $1,2,3$ and so on, as a system of their own. Cantor knew that many would not like it. He wrote in the paper that he was placing himself in opposition to views that were widely held about the infinite in mathematics. Today $\omega_1$ is the set of all finite and countable numbers of this kind, and it is not countable itself. This is why Moore has no list that leads to the gate.

*Source: J. J. O'Connor and E. F. Robertson, "Georg Ferdinand Ludwig Philipp Cantor", MacTutor History of Mathematics Archive; J. Bagaria, "Set Theory", Stanford Encyclopedia of Philosophy.*
