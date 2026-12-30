---
title: The King Cuts a Ribbon
form: 2
quote: "I know all the islands by heart, or a little below it."
by: "The gull that ate the list"
---

A gull had eaten the list of the islands. It sat on the rail of the royal ship and looked so satisfied that the list must have been complete. The King, who owned everything that stuck out of this part of the sea, no longer knew how many things that was. So Oliver was sent up the mast to count. He shouted down that he saw seven. Alice, who had rowed about in the dinghy, had counted five, and she had touched them all.

Oliver had counted hilltops. Two of the islands have two hills each, with a low meadow in between that one does not see from a mast in the haze. The King wished to know which of the two was right, and the gull was no help. When are two hills on one island?

## Begin anywhere

Only the land counts here. Our space is all the dry land together, and the water does not belong to it. In the map room we called a set **connected** if it cannot be cut in two parts that are both open, and a set is open if each of its residents has a little room round him that still belongs to it.

Oliver looked for the islands from above, all at once. Alice began with one place. Take any place $x$ on land, and look at all connected sets that contain $x$: the footprint you stand in, the meadow, the meadow with the hill, the whole beach walk. Put them all together. They have the place $x$ in common, and we know from the map room that connected sets with a common place make one connected set. So the result is connected too, and nothing connected that contains $x$ can be larger. It is called the **component** of $x$. That is the exact word for "island".

![Figure 1. Seven hilltops and five islands. The low meadows on A and D cannot be seen from the mast.](figs/01-en.svg)

What if Alice had begun with another place? If the component of $x$ and the component of $y$ share even one place, then together they are connected again. But neither can grow, since each is the largest already. So they are the same. Two components are either the same or have no place in common, and each place lies in one. The land falls into components by itself, and nobody needs the list.

![Figure 2. On the left the connected sets round x grow into the component of x. On the right two connected sets with a common place: together they are connected, so they cannot be two components.](figs/02-en.svg)

::: {.verse}
**How to Count an Island**

| Begin with any place you please,
|     And add what holds to it.
| Go on past houses, hills and trees,
|     And do not rest a bit.
|
| When nothing can be added more,
|     Then that is island one.
| Now find a place not reached before,
|     And do as you have done.
:::

## Bridges

The King had bridges built. A bridge is a connected strip, and it matters that its two ends belong to it and stand on land. Then the first island and the bridge have a place in common, and so do the bridge and the second island. All three become one component. A bridge that lacked its last plank, and so did not touch the shore, would be a component of its own, and a nuisance.

| Bridge | Joins | Components after it |
|---|---|---|
| none | | $5$ |
| 1 | $A$ and $B$ | $4$ |
| 2 | $B$ and $C$ | $3$ |
| 3 | $A$ and $C$ | $3$ |
| 4 | $D$ and $E$ | $2$ |
| 5 | $C$ and $D$ | $1$ |

![Figure 3. The five islands with the five bridges in the order in which they were built. Bridge 3 is grey: it joins what was joined before.](figs/03-en.svg)

Bridge 3 cost as much as the others, and the number did not change, because $A$ and $C$ were in one component before. It is a new way round, and good for walks. One bridge makes the number smaller by one or leaves it as it was. To know which, ask whether its ends stand on the same component.

## The ribbon

At the opening of the fifth bridge the King was given a pair of scissors. He took more than he should have. He cut the whole middle third out of the ribbon as a souvenir, and the two threads at the edges of the cut stayed with the parts that were left. Now there were two ribbons, and each of them had a middle. He could not stop.

Oliver has a ruler from home in his pocket, and we call the length of the whole ribbon $1$. In each round the middle third of each piece is cut out, and the two ends always stay.

| Round | Pieces | Length of each | Length together |
|---|---|---|---|
| $0$ | $1$ | $1$ | $1$ |
| $1$ | $2$ | $\frac13$ | $0.667$ |
| $2$ | $4$ | $\frac19$ | $0.444$ |
| $3$ | $8$ | $\frac1{27}$ | $0.296$ |
| $5$ | $32$ | $\frac1{243}$ | $0.132$ |
| $10$ | $1024$ | $\frac1{59\,049}$ | $0.017$ |

![Figure 4. The first five rounds. In each round every piece loses its middle third, and the two ends stay.](figs/04-en.svg)

In each round two thirds of the length stay, so after $n$ rounds it is $\left(\frac23\right)^n$, and this comes as near to $0$ as you like. Imagine that the King has done all the rounds, one for each number $1,2,3,\dots$ What is left has the length $0$. Oliver expected the empty set, or a few threads at the ends of the cuts.

The ends are indeed left. But take the place $\frac14$. It lies in the left third. Enlarge this third three times, to the length $1$, and the place is at $\frac34$, in the right third. Enlarge the right third three times, and it is at $3\cdot\frac34-2=\frac14$ again. So it goes left, right, left, right for ever. It is never in a middle. And it is no end of a cut either. If you follow an end in this way, it stands at $0$ or at $1$ after some rounds, and from then on it does not move.

![Figure 5. The way of the place 1/4 through the rounds: left, right, left, right.](figs/05-en.svg)

Each place that is left has such an address, an endless word with the letters $L$ and $R$. And each word leads to a place. Its letters name pieces that lie one inside the other and get as short as you like, and such pieces close in on exactly one place, which lies in all of them. How many words are there? Suppose that somebody had them all in a numbered list. Write a new word: its first letter differs from the first letter of word $1$, its second letter from the second letter of word $2$, and so on. This word is not in the list, for it differs from each word in it at one letter. So no numbered list has them all. The dust in the King's lap has no length, and there is more of it than one can count.

What are its components? Two grains with different addresses part at some round. There a middle lies between them, which was cut out. The dust to the left of this gap is one part, the dust to the right of it is the other, and both are open, because the gap leaves room for everybody. A connected set cannot have grains on both sides. So no connected set has two grains, and each component is a single grain. Such a space is called **totally disconnected**.

## Not lonely

It is easy to think now of stepping stones, each by itself in the water. But find a grain that is alone! Take a grain and any room round it. At a late round the piece in which the grain lies is so short that the whole piece fits into the room, and in this piece at least its two ends are left. So there is always another grain in the room. No single grain is an open set.

| Space | Component of a place | Is a component open? |
|---|---|---|
| five islands | the island | yes |
| stepping stones, one point each | one point | yes |
| the King's dust | one point | no |
| all fractions on the line | one point | no |

The last line says that the fractions are dust as well, since between two fractions $a<b$ one can always cut at the number $a+\frac{b-a}{\sqrt2}$. It lies between them, and it is no fraction, because $\sqrt2$ is none. A space in which each single point is open is called discrete. The stones are discrete, and dust and fractions are not.

A component is always closed. For if each room round a place $p$ has somebody of the component in it, then $p$ may be added and the set stays connected. We saw this in the map room. But the component is the largest already, so $p$ was in it. If there are only finitely many components, each is open too. For a place in it has, for each of the other components, a room that this one does not enter, and the smallest of finitely many rooms avoids them all. With infinitely many there need not be a smallest room, and the dust shows that it can fail.

## Two nails and a missing pale

Along the harbour runs a fence, and it leads to one more surprise. Its pales are upright, all of the same height, and they stand at the distances $1,\frac12,\frac13,\frac14$ and so on from the place $0$. At $0$ itself the pale is missing. Only its two nails are left, the lower one $p$ and the upper one $q$. The space is all the pales and the two nails.

Play the game with the flags: red or blue, and round each resident a room of one colour. A pale is connected, so each pale has one colour. In a room round $p$ are the feet of all pales that are near enough, so from some pale on they all have the colour of $p$. In a room round $q$ are the heads, so from some pale on they all have the colour of $q$. Therefore $p$ and $q$ have the same flag. No division of this space ever parts them.

![Figure 6. The fence with the missing pale. The feet of the near pales are in the room round p, and their heads are in the room round q.](figs/06-en.svg)

So are $p$ and $q$ in the same component? They are not. Take any one pale. There is air on both sides of it, so this pale is one open part of the space, and all the rest is the other. A connected set cannot lie in both parts. So if it contains $p$, it contains nothing of this pale, and the same holds for every other pale. That leaves $p$ and $q$ alone, and two nails are two pieces. The component of $p$ is only $p$. All the places that no division of the whole space parts from $p$ are called its **quasi-component**, and that is $\{p,q\}$. The component always lies inside the quasi-component, but it can be smaller. This is a warning about the game with the flags. If two places can have different flags, they lie in different components. If they never can, they may still lie in different ones.

What is all this good for? A computer that counts the cells in a photograph does what Alice did: it begins with one dark dot, adds all dark dots that touch, and when nothing can be added, that was cell number one. The engineers of a power grid count components after a storm. And whoever wants to know something about a large space can study each component by itself, for a connected set never lies in two of them.

## The road so far

![Figure 7. From the count of islands to the missing pale.](figs/07-en.svg)

::: {.verse}
**The Ribbon**

| He cut the middle out for fun,
|     And two short ribbons stayed.
| He cut a middle from each one,
|     And four were what he made.
|
| He snipped till he had lost his strength,
|     And still the dust remains.
| It has, all told, no inch of length,
|     And grains, and grains, and grains.
:::

On the way home the ship left this part of the sea and called at an island that has the form of a sickle. In the post office at its middle lay two heaps of letters. An old gentleman at the one point of the sickle and an old lady at the other had written to each other for forty years, and had not met. The island is one component, and Alice had checked it. But does that mean that there is a way from the one door to the other?

## The mathematical secret

> **Component.** The component $C(x)$ of a point $x\in X$ is the union of all connected subsets of $X$ that contain $x$. It is connected and closed, and it is the largest connected set with $x$ in it. The components are a partition of $X$. If there are only finitely many, they are open.
>
> **Totally disconnected** means $C(x)=\{x\}$ for all $x$. Examples are the discrete spaces, the rational numbers $\mathbb Q$ and the Cantor set. The last two are not discrete.
>
> **Quasi-component.** $Q(x)$ is the intersection of all open and closed sets that contain $x$. Always $C(x)\subseteq Q(x)$. In a compact Hausdorff space they are equal, but not in each space. (Hausdorff means that any two points have rooms that do not meet.)

The Cantor set is the dust of the ribbon. A partition is a division into sets that have nothing in common and leave nothing out. What "compact" means is told in the next chapter; the fence is not compact, because the missing pale is missing.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Component | Begin at one place and add what holds to it | Say exactly what an island is |
| Number of components | A bridge takes away one or none | See how a network hangs together |
| Totally disconnected | The dust in the King's lap | Know a space without any connected piece of two points |
| Discrete | Stepping stones | Do not mistake it for dust |
| Address | Left, right, left, right | Name each grain, and see that no list has them all |
| Quasi-component | Two nails of the missing pale | Tell "cannot be parted" from "in one piece" |

## Think about it

1. A country consists of the numbers from $0$ to $1$ with both ends, the numbers between $2$ and $3$ without the ends, and the number $4$. What are its components, and which of them are open?
2. How many pieces are there after four rounds, and what is their length together? Is the place $\frac13$ still there after all rounds?
3. A space consists of $0$ and the numbers $1,\frac12,\frac13,\frac14,\dots$ What is the component of $0$? Is it open?

::: {.answers}
**Answers.** 1. The three parts that are named. All three are open in this country, also the first and the single point $4$, for they have room of their own and there are only finitely many. 2. $2^4=16$ pieces, each of length $\frac1{81}$, together $\frac{16}{81}$, which is about $0.198$. The place $\frac13$ is an end after the first round, and ends are never cut away. Its address is $L$ and then always $R$. 3. Only $\{0\}$, because just below each $\frac1n$ there is a gap in which one can cut, so no $\frac1n$ is in one piece with $0$. It is not open: each room round $0$ contains some $\frac1n$. The points $\frac1n$ are open, one by one.
:::

## History notes

**The dust before Cantor.** The set that is left of the ribbon bears the name of Georg Cantor, who described it in 1883. But Henry Smith, who was born in Dublin in 1826 and lived in Oxford, had described such a set eight years before, in a paper of 1875 in the Proceedings of the London Mathematical Society. This seems to be less well known than his other work, such as the normal form of a matrix that is called after him. Something is cut out of each piece, again and again, and there remains a set without any piece of ribbon and without a grain that is alone.

*Source: J. J. O'Connor and E. F. Robertson, "Henry John Stephen Smith", MacTutor History of Mathematics Archive.*
