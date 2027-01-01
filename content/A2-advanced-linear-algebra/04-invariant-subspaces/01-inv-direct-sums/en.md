---
title: Three Corridors in One Plane
form: 2
quote: "A corridor is a room that could not make up its mind where to be."
by: "Dunmirra, forewoman of the Dark Works"
---

In the Dark Works lunch is brought by address, because nobody can see who is hungry. The Dark Works are the halls that the First Surveyors cut into the rock under the Valley of Engines. There are few lamps down there, and each one shows about three steps.

Alice and Oliver had come down with Professor Abel and a question. Is there a part of a machine that never asks the other parts anything? Dunmirra, the forewoman, thought about it with her eyes shut. She always shuts them when she listens to a machine, and she does the same with visitors. A good question, she said. But before you ask what the parts of a thing do, you must be able to say which part is which. And they could practise that while they carried the lunch.

She took them to the hall with the fire doors. It has a wide flat floor, and one lamp in the middle. Two strips of pale tiles run through the lamp and on into the dark, on both sides. They are called corridors, though they have no walls. (Walls would be wasted where nobody can see them.) Somewhere out there people sat and waited for soup. How do you tell a visitor the way to a person he cannot see?

## An address is a walk

You give him a slip of paper with two numbers. Corridor A runs along $(1,0)$, one step to the right. Corridor B runs along $(0,1)$, one step forward. A minus sign means that you go the other way. The slip "3 and 2" says: walk 3 times A, then 2 times B, and you stand at the place $(3,2)$. After the steps along A you are no longer on the tiles of B. That does not matter: you walk beside B, in the same direction. The lamp is the place $(0,0)$.

There is nothing holy about A and B. The hall has another corridor, C, which runs aslant, along $(1,1)$. Suppose that only A and C are lit today. Which slip leads to $(3,2)$? Alice looked at the second number first. A walk along A never changes it, so C must do all the work, and C must be walked 2 times. This gives $(2,2)$. One step is missing, and A supplies it:

$$(3,2)=1\cdot(1,0)+2\cdot(1,1)$$

![Figure 1. Two ways to give the place (3, 2) an address. On the left with the corridors A and B, on the right with A and C.](figs/01-en.svg)

| Place | Slip for A and B | Slip for A and C |
|---|---:|---:|
| $(3,2)$ | 3 and 2 | 1 and 2 |
| $(1,1)$ | 1 and 1 | 0 and 1 |
| $(0,1)$ | 0 and 1 | −1 and 1 |

The numbers on the slip depend on the pair of corridors. But for each pair, each place has exactly one slip, because Alice never had a choice when she looked for it.

Now the words of the handbook. A place is a vector. A corridor is a subspace: whoever adds two walks along it, or makes one walk longer, is still on it (A1, Chapter 4). The **sum** of several subspaces is the set of all places that you can reach with one walk in each of them. So the sum of the corridors A and C is the whole floor, and not only the two strips of tiles. If each place of the sum has only one address, the sum is a **direct sum**, and one writes a ring around the plus: $A\oplus C$.

## The lunch that came twice

At noon all three corridors were lit. Oliver was to write the slips, with three numbers now, one for A, one for B and one for C. Before he began, he checked the hall like a careful person. A and B have only the lamp in common. A and C have only the lamp in common, and so have B and C. From this he drew a conclusion.

"No two corridors share a place, so nothing can be mixed up. Each place has one address."

It sounds sensible. You might like to stop here and look for a hole in it.

The fitter who sat at $(1,1)$ had ordered one bowl of soup. He got two. One boy came with the slip "1, 1, 0": one step along A, one along B. The other boy came with the slip "0, 0, 1": one step along C. Each of them was sure that the other one was lost. Oliver walked both slips himself, and he arrived twice at the same astonished fitter.

::: {.verse}
**Soup for One**

| A bowl of soup, a slice of bread,
|     For one man at his bench.
| The first boy came by A and B
|     And set it by his wrench.
|
| The second boy had walked by C.
|     He bore a slip as well.
| Both slips were right in every word,
|     So far as slips can tell.
|
| "But I am one!" the fitter said.
|     "One mouth, one spoon, one place."
| The slips agreed. They only had
|     Two ways to reach his face.
:::

![Figure 2. Three corridors that meet in pairs only at the lamp. Two different slips lead to the place (1, 1).](figs/02-en.svg)

And two was not even the end of it. For $(3,2)$ Alice found "3, 2, 0", and "2, 1, 1", and "1, 0, 2", and "0, −1, 3". Whoever walks one more step along C saves one step along A and one along B. So the list of slips for this one place never ends.

## The walk that comes home

What had gone wrong? Alice laid the two slips of the fitter side by side and subtracted them, number by number: $1-0$, $1-0$, $0-1$. The result was a third slip, "1, 1, −1". She walked it. One step along A, one along B, then one step backwards along C, and she was at the lamp again.

![Figure 3. The slip 1, 1, −1 is a walk that does something in each corridor and still ends at the lamp.](figs/03-en.svg)

This little round walk is the whole trouble. If you add it to any slip, you get a second slip for the same place: "3, 2, 0" and "1, 1, −1" give "4, 3, −1", and that leads to $(3,2)$ too. And it works backwards. If some place has two different slips, subtract them, and you have a walk that does something and yet comes home. So we need not try all the places of the hall. One question at the lamp is enough: is there a walk that does something and still comes home? If only the slip "0, 0, 0" ends at the lamp, the sum is direct. If another slip ends there, it is not.

This also shows the hole in Oliver's reasoning. He had compared C with A, and C with B. But A and B together reach the whole floor, so C lies in what they reach *together*, and it brings nothing new. A new corridor must not be compared with each of the old ones. It must be compared with everything that the old ones reach as a team.

## Three ramps

Oliver was now ready to believe that three corridors are always one too many. Dunmirra led him to a shaft at the side of the hall, where a place has three numbers, and the third one is the height above the floor. In the shaft there are three ramps, though two of them are level. The first runs along $(1,0,0)$, the second along $(1,1,0)$, and the third along $(1,1,1)$. Is the address unique here?

They tried the place $(2,3,5)$. Only the third ramp goes up, so it must be walked 5 times. Take $(5,5,5)$ away from $(2,3,5)$, and $(-3,-2,0)$ is left. Of the two other ramps only the second one changes the second number, so it must be walked $-2$ times. Now $(-1,0,0)$ is left, and that is $-1$ times the first ramp:

$$(2,3,5)=(-1,0,0)+(-2,-2,0)+(5,5,5)$$

Each number was forced, and it would be forced for any other place too. So this time Oliver was right: each place has one address.

![Figure 4. The three ramps in space, drawn from the side. The place (3, 2, 1) is reached with each ramp once, and no other slip leads there.](figs/04-en.svg)

The reason can be seen if one lights the ramps one after another. The first reaches a line. The second leaves this line, and the two reach a flat plane. The third leaves the plane. In the hall the third corridor reached nothing new.

![Figure 5. Light the corridors one after another. In space each new one leaves what was reached before. On the floor the third one does not.](figs/05-en.svg)

It works for any number of subspaces: the sum is direct if and only if each new one shares only the vector $\mathbf 0$ with the sum of all the earlier ones. There are two directions to check. Suppose that a new corridor shares a place with the earlier ones, and that it is not the lamp. Then this place has two slips at once, one that uses the new corridor and one that uses only the earlier ones. So the sum is not direct. Now suppose that the sum is not direct. Then there is a walk home that does something. Look at the last corridor in which it moves. What it does there must be undone by the earlier ones. So this last corridor has a place, other than the lamp, that the earlier ones reach too.

## Count the sizes

Dunmirra had a quicker way. On each door of the Dark Works stands no name but a number, the size of what is behind it. This is the **dimension**. A corridor has size 1, a floor has size 2. She adds the sizes of the parts and compares the result with the size of what they reach.

| Parts | Sizes added | Size of what they reach | Direct? |
|---|---:|---:|---|
| A and B on the floor | 1 + 1 = 2 | 2 | yes |
| A, B and C on the floor | 1 + 1 + 1 = 3 | 2 | no |
| The three ramps | 1 + 1 + 1 = 3 | 3 | yes |
| The floor and the third ramp | 2 + 1 = 3 | 3 | yes |
| Lines along $(1,0,0)$, $(0,1,0)$, $(1,1,0)$ | 1 + 1 + 1 = 3 | 2 | no |

The last row is a trap. The shaft has size 3, and the three sizes add up to 3. But these lines all lie in the floor and reach nothing above it. One must compare with what the parts *reach*.

Why does the count work? Choose a basis for each part, that is, a set of rods which gives each place of the part one address. Put all the rods into one bag. The rods in the bag reach everything that the parts reach, and their number is the sum of the sizes. If this number is just the size of what they reach, no rod is wasted, and the bag is a basis (A1, Chapter 5). If there are more rods than that, one of them could be left out, and then there are two addresses. This way of counting needs finite sizes. The question at the lamp works for endless spaces too.

## The drawer of slips

In the evening the slips went into a drawer. Slips can be added and stretched, number by number, so the drawer is itself a space. One can build such a drawer for any spaces, as long as they use the same numbers, for example the real ones. The spaces need not lie in one hall. Take one entry from each of them and write a list. All these lists form a new space, the **external direct sum**. Its size is always the sum of the sizes.

The walk is a linear map from the drawer to the hall. For A, B and C the drawer has size 3 and the floor has size 2. A map from size 3 to size 2 must forget a direction (Chapter 2). Here it forgets "1, 1, −1". The sum is direct if and only if the walk forgets nothing.

![Figure 6. The walk sends slips to places. Slips that differ by a multiple of (1, 1, −1) arrive together.](figs/06-en.svg)

What is it all for? A direct sum lets you cut a large space into small ones and lose nothing: each vector falls into its parts in one way. Machines supply such cuts. An eigenvector is an arrow that a machine only stretches, by a number that is called its eigenvalue (A1, Chapter 8). Say that $\mathbf u$, $\mathbf v$ and $\mathbf w$ are stretched by 1, 2 and 3, and that $\mathbf u+\mathbf v+\mathbf w=\mathbf 0$ is a walk home. Let the machine run once:

$$\mathbf u+2\mathbf v+3\mathbf w=\mathbf 0$$

Take the first equation away, and $\mathbf v+2\mathbf w=\mathbf 0$ is left. Run the machine again: $2\mathbf v+6\mathbf w=\mathbf 0$. Take away twice the line before, and $2\mathbf w=\mathbf 0$ is left. So $\mathbf w$ is $\mathbf 0$, then $\mathbf v$ is, then $\mathbf u$ is. The only walk home is to stand still, and the same subtraction works for any finite number of different eigenvalues. If such arrows together reach the whole space, they give a basis of eigenvectors, and the machine is called diagonalizable.

## The road so far

![Figure 7. Is the sum direct? Any one of the three tests is enough.](figs/07-en.svg)

The fitter kept the second bowl warm on a pipe and had it for supper. Dunmirra hung this over the counter where the slips are written:

::: {.verse}
**For Those Who Write the Slips**

| Two paths that meet but at the light
| Leave every guest one slip to write.
| A third may meet them nowhere new
| And still be walked by using two.
| So light them up in turn, and ask:
| Can all the old ones do its task?
| Or try the lamp. If none can roam
| Through any path and still come home,
| Each guest you reach has just one slip.
| So bring the soup, and do not drip.
:::

Alice still had the slip for $(3,2)$ in her hand, the one with "1 and 2". She folded it so that only the 1 could be seen. A slip that keeps one of its numbers and throws the other away still leads somewhere. Where does it lead, and what happens if you fold it a second time?

## The mathematical secret

> Let $V_1,\dots,V_k$ be subspaces of a vector space $V$ over a field $F$. Their **sum** $V_1+\dots+V_k$ is the set of all $\mathbf v_1+\dots+\mathbf v_k$ with $\mathbf v_j\in V_j$.
>
> The sum is **direct**, written $V_1\oplus\dots\oplus V_k$, if each of its vectors has only one such splitting. The following say the same:
>
> 1. the sum is direct;
> 2. $\mathbf v_1+\dots+\mathbf v_k=\mathbf 0$ with $\mathbf v_j\in V_j$ is possible only if all $\mathbf v_j=\mathbf 0$;
> 3. $V_j\cap(V_1+\dots+V_{j-1})=\{\mathbf 0\}$ for $j=2,\dots,k$.
>
> If the $V_j$ have finite dimension, two more say the same:
>
> 4. $\dim(V_1+\dots+V_k)=\dim V_1+\dots+\dim V_k$;
> 5. bases of $V_1,\dots,V_k$, joined to one list, are a basis of the sum.
>
> **External direct sum:** all lists $(\mathbf v_1,\dots,\mathbf v_k)$ with $\mathbf v_j\in V_j$, added entry by entry. It can be built for any vector spaces over the same field $F$. For subspaces of $V$ the map $\sigma(\mathbf v_1,\dots,\mathbf v_k)=\mathbf v_1+\dots+\mathbf v_k$ is one-to-one if and only if the sum is direct.
>
> **Eigenspaces** of an operator for different eigenvalues have a direct sum. On a finite-dimensional $V$ the operator is diagonalizable if and only if this sum is all of $V$.

Read $\in$ as "lies in" and $\cap$ as "what both have in common". The set $\{\mathbf 0\}$ has one member, the vector $\mathbf 0$, which is the lamp. The field $F$ is the set of numbers that one may use, for example the real numbers.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Sum of subspaces | All places that one can reach with a walk in each corridor | To say what several parts do together |
| Direct sum | One slip for each place | To cut a vector into parts and lose nothing |
| Test at $\mathbf 0$ | The only way home is to stand still | One question in the place of endlessly many |
| Test one by one | Each new ramp leaves what the others reach | To find the part that is one too many |
| Counting | The sizes on the doors add up to the size of what is reached | The quickest test, if the sizes are finite |
| External direct sum | The drawer in which the slips lie | To build a large space from small ones |

## Think about it

1. Someone lights the lines along $(1,0,0)$, $(0,1,0)$ and $(1,1,0)$ in the shaft. Find a walk that comes home, and a second address for $(1,1,0)$.
2. Two planes through the lamp lie in the shaft, which has size 3. Can their sum be direct? Count.
3. The corridors run along $(3,1)$ and $(1,2)$. Which slip leads to $(4,3)$? Why is there no second one?

::: {.answers}
**Answers.** 1. One step along the first line, one along the second, one backwards along the third: $(1,0,0)+(0,1,0)-(1,1,0)=\mathbf 0$. The place $(1,1,0)$ has the slips "0, 0, 1" and "1, 1, 0". 2. No. The sizes add up to $2+2=4$, but what they reach lies in the shaft and has size 3 at most. 3. The slip "1 and 1", because $(3,1)+(1,2)=(4,3)$. A walk home $a(3,1)+b(1,2)=(0,0)$ needs $a+2b=0$, so $a=-2b$. Then $3a+b=-5b$ must be 0 too, so $b=0$ and $a=0$. The only way home is to stand still.
:::

## History notes

**A schoolteacher with too many directions.** Hermann Grassmann, a schoolteacher in Stettin, printed his theory of extension in 1844, and in 1862 a new version of it. In this work one finds subspaces, independence, dimension, and also the sum of two subspaces and what they have in common. He also saw that nothing forces us to stop at three directions. In space, he wrote, there are only three independent ones, but in the pure theory of extension "their quantity can increase up to infinity". August Möbius did not see what the book was worth, and he declined to write a review of it.

*Source: J. J. O'Connor and E. F. Robertson, "Hermann Günter Grassmann", MacTutor, University of St Andrews.*

**A second trade.** The book of 1844 was largely ignored, and the version of 1862 fared no better. Disappointed, he turned again to Sanskrit and Gothic. For his work on languages he was elected to the American Oriental Society, and the University of Tübingen gave him an honorary degree. The count of sizes in this tale is his as well: he proved that the size of a sum of two subspaces is the sum of their sizes less the size of what they have in common.

*Source: the same page.*
