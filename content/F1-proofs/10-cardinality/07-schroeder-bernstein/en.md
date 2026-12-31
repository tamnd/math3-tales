---
title: The Gate with Two Keyholes
form: 2
quote: "Both sides ask me which of them is the front. I tell each of them: you."
by: "The garden gate, in confidence"
---

The wall in the garden was so old that nobody remembered which side it was protecting from the other.

On the east side stood the little houses East 0, East 1, East 2 and so on, a row without an end. On the west side stood West 0, West 1, West 2 and so on. In each house one key hung on a nail. After lunch the four of them went from door to door and tried the keys. The key in East 3 opened West 6. The key in West 5 opened East 10. By tea time the rule was clear: each key opens the house on the other side with the double number.

| The key that hangs in number | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| on the east side opens West | 0 | 2 | 4 | 6 | 8 | 10 |
| on the west side opens East | 0 | 2 | 4 | 6 | 8 | 10 |

![Figure 1. The keys that hang in the east open only houses with even numbers in the west, and it is the same the other way round. The keys in the houses 4, 5, 6 and 7 open houses outside the picture.](figs/01-en.svg)

All the houses of the east together reach only the even numbers of the west. For West 1, West 3 and West 5 there is no key. So the west is twice as large, said Oliver. Then he walked round the wall and saw the same thing from behind, and now the east was twice as large as the west. He sat down on the grass.

What had he really seen? Each house in the east has a house of its own in the west, namely the one that its key opens. In such a case we say that the east is **at most as large** as the west. This says only that it *fits* into the west, one to one. And the west is at most as large as the east as well.

For finite numbers the matter is quickly settled. If the first is at most the second and the second is at most the first, they are equal. But on both sides houses are left over here, and endless rows have surprised us before. With the numbers on the doors it is easy: East 0 with West 0, East 1 with West 1, and so on. But most collections have no numbers on their doors. Can one also pair the houses if one uses nothing but the keys?

## The silver key

In the middle of the wall is a gate with two keyholes, one to the east and one to the west. A silver key hung beside it, with a label in small letters.

*Give the houses partners on the other side, no house more than one. In each pair, one of the two must hold the key to the other. I turn in the east lock if no house in the east is alone. I turn in the west lock if no house in the west is alone. The gate needs both.*

Oliver was quick. He paired each house in the east with the one that its own key opens, East 1 with West 2, East 2 with West 4 and so on. The silver key turned in the east lock. In the west lock it did not move, because West 1 was alone, and so was West 3. Then he used only the keys of the west. Now the west lock turned, and the other one did not.

So one must use some keys from the east and some from the west. But which? He let East 1 use its own key, so its partner was West 2. East 2 was paired with West 1, whose key opens it. And East 4? The key to East 4 hangs in West 2, but West 2 already had a partner. So East 4 had to use its own key, and it got West 8. Then the same trouble came to East 16, whose key hangs in West 8.

"One thing pulls the next one behind it," said Alice. She was right, for the keys hang together like the links of a chain.

::: {.verse}
**The Key on the Nail**

| Inside every house is a key on a nail,
| And it opens a door on the opposite side,
| And behind it a key for the next on the trail,
| And there's always one more, and the garden is wide.
|
| Now turn and walk back on the path through the grass.
| For each lock that you meet there is one key, no more.
| So the path never forks at a house that you pass,
| And where it begins there's no key to the door.
:::

## Following a chain

Take the key from East 1. It opens West 2. There hangs a key, and it opens East 4. There hangs a key, and it opens West 8. This goes on without end, for in each house there is a key.

One can also go back. Who has a key to East 12? Only West 6. Who has one to West 6? Only East 3. Who has one to East 3? Nobody. So this chain begins at East 3.

![Figure 2. Four chains and a ring. Houses of the east are square, houses of the west are round. Each chain begins at a house with no key to it.](figs/02-en.svg)

Two facts hold it all together. In each house hangs exactly one key, so there is exactly one way forward. And no two keys open the same house, so there is at most one way back. A chain never forks, and two chains never meet. So each house of the garden belongs to exactly one chain.

What can such a chain look like when one goes back as far as possible? Either one comes to a house with no key to it, in the east or in the west. Or one goes back for ever. Or one comes round to the place where one began. This is so in our garden with the number 0: the key of East 0 opens West 0, and the key of West 0 opens East 0. A chain without a beginning does not occur here, because no number except 0 can be halved for ever. In another garden there could be one, for example if each key opened the next number and the numbers below 0 had houses too.

## Cutting it into pairs

Now each chain is treated alone. Its houses lie in turn in the east and in the west. So one can cut it into pieces of two, and each piece is a pair with a key.

One must only cut in the right place. Suppose that a chain begins in the east with East 1, West 2, East 4, West 8. If one begins with the first house, the pairs are East 1 with West 2, East 4 with West 8 and so on, and nobody is left over. But if one takes West 2 and East 4 together, then East 1 stands alone, and nobody else has a key to it.

![Figure 3. The same chain, cut in two ways. Above, the cut begins with the first house. Below, the first house is left alone.](figs/03-en.svg)

So one begins with the house that has the fewest possibilities. If the chain begins in the east, the houses of the east use their own keys. If it begins in the west, the houses of the west use theirs. If it has no beginning or is a ring, both ways are good, and we agree on the keys of the east.

| The chain begins | Which side uses its own keys? | Example |
|---|---|---|
| in the east | the east | East 1 with West 2, East 4 with West 8 |
| in the west | the west | West 1 with East 2, West 4 with East 8 |
| nowhere, it comes from endlessly far away | the east | not in this garden |
| nowhere, it is a ring | the east | East 0 with West 0 |

![Figure 4. The four kinds of chains and their pairs. The grey frames show which two houses belong together.](figs/04-en.svg)

Alice went along the row and wrote down the partners.

| East | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Partner in the west | 0 | 2 | 1 | 6 | 8 | 10 | 3 | 14 | 4 |

It is not a beautiful row. But each house of the east has a partner, and each house of the west has one too, since each house lies in a chain and each chain is cut without a rest. The silver key turned in the first lock, and it turned in the second. The gate opened with a long complaint, and behind it lay the other half of the garden, where they had been walking about all afternoon.

Nothing in the reason speaks of doubling. We have used only that each house has one key and that no two keys open the same house. So this holds for all collections. If each of two collections fits one to one into the other, then they have the same size. This is the **Schröder-Bernstein theorem**. Nobody had to choose anything on the way: one only follows the keys.

## What it is good for

It is often hard to find a pairing, and easy to find two ways of fitting in. Three examples show it.

**Two ribbons.** One ribbon goes from 0 to 1 with both ends, the other is the same without its two end points. Which numbers should be the partners of the ends? That is a hard question. Now ask in the new way. The ribbon without ends lies in the other one as it is. And the ribbon with ends, made half as long, lies in the middle of the other one, from $\frac14$ to $\frac34$. Both fit, so they have the same size.

![Figure 5. The ribbon with both ends, made half as long, fits into the ribbon without ends. The number x goes to one half of x plus one quarter.](figs/05-en.svg)

**Fractions.** Give each positive fraction in lowest terms a whole number: $\frac23$ gets $2^2\cdot3^3=4\cdot27=108$. A number can be taken apart into primes in one way only, so no two fractions get the same number. And the whole numbers fit into the positive fractions: 0, 1, 2 go to $\frac11,\frac21,\frac31$. So both have the same size, and the cat need not walk at all.

**Numbers and drums.** From each drum pattern Oliver's digits make a number between 0 and 1: a rest gives a 4, a strike gives a 5. Different patterns give different numbers. For the way back we take the queue of all fractions, with those below 0 too. A number $x$ becomes the pattern that strikes at beat $k$ if fraction $k$ in the queue is smaller than $x$. Between two different numbers there is always a fraction (this we take on trust, and volume N1 proves it in Chapter 1). For example, $\frac{101}{200}=0.505$ lies between $0.5$ and $0.51$. At the beat of this fraction the pattern of $0.5$ rests and the pattern of $0.51$ strikes, so the two patterns are different. So there are as many numbers on the line as drum patterns.

Be careful with one thing. One needs a way *there* and a way *back*. The whole numbers fit into the line, as $0,1,2,\dots$ and also as $0,-1,-2,\dots$ But both ways go in the same direction, so they do not show that the sizes are the same.

## The road so far

![Figure 6. What rests on what. From the two rules about the keys we get the chains, and we cut these into pairs.](figs/06-en.svg)

The porter oiled the gate and hung the silver key round his neck, although nothing had to be locked any more.

::: {.verse}
**How to Cut a Chain**

| Go back to where the chain begins,
| A door no key will fit,
| And cut it into twos, like twins
| That no one wants to split.
|
| But if there is no door like this,
| It turns, or has no start.
| Then cut it where you like. You miss
| No house in any part.
:::

Now all sizes can be put on a shelf, said Alice, the smaller ones below and the larger ones above. First come the sizes 0, 1, 2 and all the finite ones. Then comes the size of the rooms. Somewhere above it stands the size of the drum patterns, and the line has the same one. But is there something between the rooms and the drums? The porter stopped oiling. That question, he said slowly, had been asked in this hotel before.

## The mathematical secret

> **At most as large.** We write $A\preceq B$ if there is a one-to-one map from $A$ into $B$.
>
> **Schröder-Bernstein theorem.** If $A\preceq B$ and $B\preceq A$, then $A$ and $B$ have the same size: $A\approx B$.
>
> **The pairing.** Let $f$ be a one-to-one map from $A$ into $B$, and $g$ one from $B$ into $A$. Follow the chain back from $x$ in $A$. Then
> $$h(x)=\begin{cases}g^{-1}(x)&\text{if the chain begins in }B,\\ f(x)&\text{in all other cases}\end{cases}$$
> is a pairing of $A$ with $B$.
>
> **The line.** We have $[0,1]\approx(0,1)\approx\mathbb R\approx\mathcal P(\mathbb N)$.

Here $A$ is the east and $B$ is the west. The key in $x$ opens $f(x)$, and $g^{-1}(x)$ is the house in which the key to $x$ hangs. If the chain begins in $B$, then $x$ is not its first house, so there is such a key, and $g^{-1}(x)$ makes sense.

In the last line $[0,1]$ is the ribbon with both ends and $(0,1)$ the one without them. Tale 10.1 has shown that an interval has the size of the whole line $\mathbb R$, and $\mathcal P(\mathbb N)$ is the collection of all clubs in the hotel, or of all drum patterns.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| At most as large | A key for each house, no two for one door | To compare without a pairing |
| Chain | One way forward, at most one way back | To put each house in exactly one row |
| Cut into pairs | Begin with the house that has no key to it | To leave nobody alone |
| Schröder-Bernstein | The silver key turns in both locks | To get "the same size" from two easy maps |
| Both directions | One way there and one way back | To avoid a proof that shows nothing |

## Think about it

1. Go back along the chains from East 12 and from East 10. Who are their partners?
2. In another garden each key opens the next number: East $n$ opens West $n+1$, and West $n$ opens East $n+1$. Which chains are there? Who are the partners of East 0, 1, 2 and 3?
3. Suppose that both sides have only finitely many houses, and the two rules about the keys hold. Why is each chain a ring?
4. Somebody hangs up the keys so that two of them open the same house. Which step of the reason breaks?
5. Show without a hard pairing that a round plate and a square plate have the same number of points.

::: {.answers}
**Answers.** 1. East 12 comes from West 6, and West 6 from East 3, where the chain begins. So East 12 uses its own key, and its partner is West 24. East 10 comes from West 5, where the chain begins, so its partner is West 5. 2. Two chains: East 0, West 1, East 2, West 3, ... and West 0, East 1, West 2, East 3, ... The partners are West 1, 0, 3 and 2. 3. A chain goes on for ever, but there are only finitely many houses. So some house comes twice. The first house that comes twice must be the one where we began, since each house has at most one way back. 4. The step "at most one way back". Two chains can meet in that house, and then the pairs get into each other's way. 5. A small copy of the round plate fits into the square one, and a small copy of the square plate fits into the round one. Making a copy smaller is one to one. The theorem does the rest.
:::

## History notes

**The student who read the proofs.** Georg Cantor stated the theorem without a strict proof. In 1896 Felix Bernstein, who was still at school in Halle and went to Cantor's seminar, offered to correct the printed sheets of Cantor's new work. In this way he came to the theorem, and he found a proof in 1897. It appeared in 1898 in a book by Émile Borel. In the same year Ernst Schröder published a proof of his own, in which an error was found later.

*Source: MacTutor History of Mathematics, "Felix Bernstein".*

**A proof with chains.** Richard Dedekind studied chains of a map in his small book about the numbers. With their help he could prove the same theorem.

*Source: Stanford Encyclopedia of Philosophy, "The Early Development of Set Theory".*
