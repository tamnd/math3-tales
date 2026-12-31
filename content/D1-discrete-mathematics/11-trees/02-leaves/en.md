---
title: Begin at a Leaf
form: 2
quote: "All seven of us voted to go last, and the motion was carried."
by: "The minutes of the seven mayors, 1 October"
---

Dallisk never cuts a cable. A cable that has been cut, she says, has to have everything explained to it again from the beginning. So when the ice comes, she winds the cables up, one each evening, and in the shed on Fyr they sleep through the winter in six neat rolls.

The people sleep on Fyr as well, in the big house beside the tide wheel, for an island without light is no place to be in January. When the last cable of an island is wound up, its people get into the boat with their beds and their cats and come over. Then the next evening it is the turn of the next island. There is one condition, and it stands in the contract: *as long as anyone lives on an island, that island has light.*

The net has seven islands and six cables, Arn to Bor, Bor to Eld, Dun to Eld, Eld to Fyr, Cal to Fyr and Fyr to Gor. On the map the islands are dots and the cables are lines, so it is a graph. It is a net in one part and without a ring, in other words a **tree**.

## The nearest cable is the wrong one

Oliver was allowed to choose the first cable. He took the one from Eld to Fyr, because it began right behind the shed, and he wound it up himself, with much splashing. Then he turned round. Four islands had gone out.

![Figure 1. The net in October, and what is left without the cable from E to F. The wheel on F lights only C and G.](figs/01-en.svg)

On Eld they were at supper. A quarter of an hour passed before the cable lay in its place again, and all that time the mayor of Eld ate his soup with a fork.

What was wrong with this cable? Three islands got their light *through* Eld. So Alice looked for an island through which nobody else gets light, and one can see such an island on the map at once: only one cable ends there. A dot with exactly one line is called a **leaf**. In this net the leaves are Arn, Cal, Dun and Gor.

If a leaf goes, the others notice nothing. A way between two other islands cannot lead through the leaf, for in order to go through an island one needs two cables, one to come in and one to go out. So all the old ways are still there, and no ring can come into being because something is taken away. **A tree without one of its leaves, and without the cable of this leaf, is again a tree**, only smaller by one.

And the smaller tree has leaves that were not there before. On the first evening Bor has two cables and must wait. As soon as Arn has gone, Bor has only one, and it may go too.

| Evening | Who goes | Cable | Cables at this island on that evening |
|---|---|---|---:|
| 1 | Dun | D to E | 1 |
| 2 | Arn | A to B | 1 |
| 3 | Bor | B to E | 1 |
| 4 | Eld | E to F | 1 |
| 5 | Cal | C to F | 1 |
| 6 | Gor | F to G | 1 |

![Figure 2. Six evenings. The island that goes and its cable are orange. All that remain are bright on each evening.](figs/02-en.svg)

There are other good orders, and there are bad ones. Eld started with three cables, and it could leave on the fourth evening because by then two of its three neighbours were on Fyr with their cats.

::: {.verse}
**The Order of Going**

| If you have cables two or three,
|     Put back your beds and wait.
| If you have one, then wind it up
|     And lock the garden gate.
|
| Arn has to leave before Bor can,
|     And Eld when Bor has gone.
| On every island that still waits
|     The lamps go burning on.
:::

## Is there always a leaf?

Six evenings went well. But next year there may be ten islands, or a hundred, and the net may look quite different. Could Dallisk one day stand before a tree in which each island has two cables or more, and not know where to begin?

She cannot. Take any tree with at least two islands, and in it look for the **longest way** that visits no island twice. There is one, since there are only finitely many ways. (If there are several of the same length, take any of them.) In our net, from Arn by Bor, Eld and Fyr to Gor is such a way. Now stand at its end and ask whether a second cable begins there. It would have to lead somewhere, and there are only two sorts of places.

- It leads to an island that is **already on the way**. Then there is a ring, and a tree has none.
- It leads to an island that is **not yet on the way**. Then one could walk on, and the way would not have been the longest.

![Figure 3. A second cable at the end of the longest way. Left, it leads back, and there is a ring. Right, it leads on, and the way was not the longest.](figs/03-en.svg)

Neither can be. So only one cable ends at the end of the way, and this end is a leaf. The same is true of the start. **Each tree with two or more islands has at least two leaves.** The second leaf is good news for the mayor of Fyr, who wishes to go last. Even if Fyr happens to be a leaf itself, there is always another leaf, and that one can go first.

## Taking down, and putting back

Dallisk's evenings are also a way to prove things. Suppose that someone claims something about *all* trees. Each tree can be taken down leaf by leaf until a single island is left. So it is enough to check two things. Is the claim true for a single island? And if it is true for a tree without one of its leaves, is it still true when this leaf comes back? If both answers are yes, the claim is true for every tree. This is an induction, the way of proof from the volume F1.

Here is a small one. Claim: there is one cable less than islands. A single island has no cable, so it is true there. And a leaf that comes back brings one island and one cable, so the difference stays one.

And here is a larger one. In spring the islands are to have lamps on their harbour walls, red ones and white ones, and Dallisk asks for this: *each cable shall have a red lamp at one end and a white one at the other*, because then she will know in the fog which end she has got hold of. Can this always be done? Alice lets the islands come back in the opposite order. Fyr is there already and takes red. Then comes Gor. It has one cable, and that goes to Fyr, so it takes white. In the same way each island that comes back finds just one neighbour who is there already, and takes the other colour.

| Comes back | Fyr | Gor | Cal | Eld | Bor | Arn | Dun |
|---|---|---|---|---|---|---|---|
| Its neighbour | | Fyr | Fyr | Fyr | Eld | Bor | Eld |
| Lamp | red | white | white | white | red | white | red |

![Figure 4. The lamps in spring. Each cable has a red and a white end.](figs/04-en.svg)

No island ever has to listen to two neighbours at once. So there can be no quarrel, neither in this tree nor in any other. In a ring of three islands it goes wrong: red, white, and the third one has a red neighbour on one side and a white one on the other.

Oliver liked this so much that he proved something at once. "Every net in one part has a leaf," he said. "I begin with two islands and a cable. There are leaves. Now I add an island with a cable of its own. This new island is a leaf. And so on, for ever." Alice drew three islands in a ring, each joined with both of the others. It is a net in one part, and it has no leaf at all.

![Figure 5. Left: the nets that Oliver can build by adding islands. Right: a net that he never builds.](figs/05-en.svg)

So Oliver's claim is false, although each net that he had built really has a leaf. He had spoken only of the nets that *he can build* in this way, and a ring is never among them.

But Alice had also built upwards, when she let the islands come back. Why was she allowed to do it? Because she had begun with a finished tree, and it could have been any tree at all. This tree she had first taken down, leaf by leaf. Her order for coming back was the order of going, read backwards, so at the end the same tree stood there again. Oliver started from two islands and never asked whether *every* net can be reached from there. In such a proof you begin with the whole net, whatever it is, and take it down first.

## Two coins short

How many leaves does a tree have? For this Alice laid one coin at each end of each cable. Six cables have twelve ends, so there were twelve coins on the map.

![Figure 6. A coin at each cable end. The number beside an island says how many coins lie there.](figs/06-en.svg)

Suppose that each island wanted two of them. Seven islands would need fourteen, and there are twelve. Two are missing. It is the same in every tree: with $n$ islands there are $n-1$ cables and $2(n-1)=2n-2$ coins, and $2n$ are wanted. So two are always missing, however large the tree is. Who goes short? With two or more islands each one has at least one coin, so only the leaves have too few, and each of them lacks exactly one. An island with three cables has one coin too many, an island with four has two too many. Let us call them *extra coins*. The leaves must make up for all of them, and for the missing two as well:

$$\text{leaves}=2+\text{extra coins}.$$

In our net Eld and Fyr have three coins each, so there are $2+1+1=4$ leaves. In a tree with twelve dots, of which three have three lines, one has four lines and the others have at most two, there are $2+1+1+1+2=7$ leaves.

![Figure 7. Seven dots in a row, twelve dots with 7 leaves, and a star with seven dots. An orange number says how many extra coins a dot has.](figs/07-en.svg)

| Tree with $n\ge3$ dots | Extra coins | Leaves |
|---|---|---:|
| A row, or **path**: no dot has more than two lines | none | $2$ |
| A **star**: one dot in the middle, all others joined to it | $n-3$ in the middle | $n-1$ |
| Every other tree | between these two | between $2$ and $n-1$ |

More than $n-1$ leaves there cannot be. The neighbour of a leaf is not a leaf itself as soon as there is a third island, for otherwise these two would hang together with each other and with nobody else.

The same sum works in a camping stove. The gas in it is propane, and a molecule of propane is a tree: three carbon atoms in a row, with hydrogen atoms around them. The chemists say that a carbon atom has four arms and a hydrogen atom has one. So the hydrogen atoms are the leaves, and each carbon atom has two extra coins. That makes $2+2+2+2=8$ hydrogen atoms, and the chemists write $\mathrm{C}_3\mathrm{H}_8$. In the same way $k$ carbon atoms take $2k+2$ hydrogen atoms, if nothing else is in the molecule, if it has no ring, and if no two atoms hold each other with two arms.

![Figure 8. Propane, and two gases with four carbon atoms. Black is carbon, white is hydrogen. The leaves are the hydrogen atoms.](figs/08-en.svg)

On the sixth evening Gor came over. Then Fyr was the only island in the net, and the mayor of Fyr was last, as he had voted.

## The road so far

![Figure 9. The way of this tale.](figs/09-en.svg)

::: {.verse}
**Two Coins Short**

| Lay down a coin at every end
|     Each island wants a pair.
| But two are missing, so two leaves
|     At least are standing there.
|
| And if a fork takes more than two,
|     For every coin you see
| Above its pair, one further leaf
|     Is growing on the tree.
:::

Over the winter eleven bridges are built between the islands, and in spring the cables are to hang under them, out of reach of the ice. Six cables are enough for seven islands. So five bridges get none. Which five may it be?

## The mathematical secret

> The **degree** of a vertex is the number of edges that end there. A **leaf** is a vertex of degree $1$.
>
> **Two leaves.** Each tree with $n\ge2$ vertices has at least two leaves.
>
> **Taking a leaf away.** If $T$ is a tree with $n\ge2$ vertices and $v$ is a leaf, then $T$ without $v$ and its edge is a tree with $n-1$ vertices. The other way round: if a new vertex is joined by one edge to a tree, the result is a tree.
>
> **Induction on trees.** A claim is true for all trees if it is true for the tree with one vertex, and if for each tree $T$ with $n\ge2$ vertices it follows from the claim for $T$ without a leaf.
>
> **Two colours.** The vertices of each tree can be coloured with two colours so that each edge joins two different colours. Such a graph is called **bipartite**.
>
> **The number of leaves.** In a tree with $n\ge2$ vertices, the sum of the numbers $\deg v-2$ over all vertices $v$ is $-2$. So the number of leaves is $2$ plus the sum of $\deg v-2$ over all vertices of degree at least $3$.

Read $\deg v$ as "the degree of $v$", the number of coins on the island $v$. The number $\deg v-2$ is $-1$ for a leaf and $0$ for a vertex in the middle of a row.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Leaf | An island through which nobody gets light | The place where one can begin |
| The longest way ends at a leaf | A second cable leads back or leads on | There are always at least two leaves |
| A tree without a leaf is a tree | The boat with the beds and the cats | Proves a claim about all trees, leaf by leaf |
| Two colours | Islands that come back one by one | Lamps, chess boards, two teams |
| Begin with the whole net | Oliver builds, and never gets a ring | Saves you from a false proof |
| Coins at the cable ends | Two are always missing | Counts the leaves, and hydrogen atoms |

## Think about it

1. A tree has three dots with three lines, two dots with four lines, and all others are leaves. How many leaves has it, and how many dots?
2. In how many ways can the red and white lamps be given to the seven islands, if each cable must have two different ends? Why is it the same number for a tree with a hundred islands?
3. What if the net of the islands had one ring, with a few cables hanging on it? Does the plan with the leaves still bring all people to Fyr, one island each evening?

::: {.answers}
**Answers.**

1. There are $1+1+1+2+2=7$ extra coins. So there are $2+7=9$ leaves, and $9+5=14$ dots.
2. In two ways. As soon as Fyr has its colour, red or white, each island that comes back has no choice. The number of islands does not matter.
3. No. One can take away leaves until only the ring is left (and perhaps the cables on the way from the ring to Fyr). On a ring each island has two cables, so there is no leaf any more. One must first wind up one cable of the ring. Then a tree is left, and it goes on as before.
:::

## History notes

**Molecules as trees.** How many different molecules can one build from carbon and hydrogen without a ring? In 1875 Arthur Cayley turned this into a question about trees in which no dot has more than four lines, and he printed a table up to thirteen carbon atoms. The last two totals in it were wrong. For twelve atoms he had 357, and it should be 355. For thirteen he had 799, and it should be 802. The wrong table was printed again in a book of 1965. In 1999 Eric Rains and Neil Sloane wrote that they had corrected and extended it, possibly for the first time in 124 years.

*Source: E. M. Rains and N. J. A. Sloane, "On Cayley's Enumeration of Alkanes (or 4-Valent Trees)", Journal of Integer Sequences 2 (1999), Article 99.1.1, cs.uwaterloo.ca, opened on 31 December 2026.*
