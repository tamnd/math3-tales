---
title: The Machines That Bring the Books Home
form: 2
quote: "Please stand in a line. I see that you already are one."
by: "Notice on the library door, half past nine"
---

Only one of the four machines could be trusted to bring the books home, and on the first evening nobody would have guessed which. They stood in the cellar of the library, and all four had the same work. On the endless line lives one reader at each number. The reader at $x$ throws a book into the machine, and the machine puts it on the shelf at the place $f(x)$. The shelf is an endless line too.

The first machine squares, the second takes $2$ to the power of $x$, the third puts the book at $\frac{1}{1+x^2}$, and the fourth, a machine of simple tastes, puts every book at the place $5$. All of them are continuous: who lives near to one another, finds the books near to one another.

Now sometimes Bernard wants a piece of the shelf empty again. He writes an order: he names a compact piece, say from $0$ to $9$, and each book on it must go home to its owner. Then Oliver must go out with the books and ring at the doors. For the squaring machine the owners are the people from $-3$ to $3$, for $3\cdot3=9$ and $(-3)\cdot(-3)=9$. That is again a compact piece. It has infinitely many doors, but the street has two ends, and Oliver was back for tea.

![Figure 1. The squaring machine. The piece from 0 to 9 of the shelf belongs to the readers from -3 to 3.](figs/01-en.svg)

For the doubling machine Bernard ordered the piece from $0$ to $1$. The reader at $0$ has a book there, for $2^0=1$. The reader at $-1$ has one at $\frac12$, the reader at $-2$ has one at $\frac14$, the reader at $-10$ has one at $\frac{1}{1024}$, and it never stops. Oliver walked west with his list. On the third day a postcard came from him, from about $-40\,000$, with the news that they were all very friendly.

## Whom one has to visit

A machine for which this cannot happen has a name. **A continuous machine is called proper if for each compact piece of the shelf the owners of its books form a compact piece too.** So Oliver never has to walk without end, whatever is ordered.

Whoever hears the word thinks of a tidy shelf, and there it misleads. The squaring machine throws the books of $3$ and $-3$ onto the same place, and it is proper. The doubling machine never puts two books in one place, and it is not. A machine is proper because the walk to the owners has an end, and not because the shelf looks neat.

| Machine | Ordered piece | Owners of the books | Back for tea? |
|---|---|---|---|
| $x^2$ | from $0$ to $9$ | from $-3$ to $3$ | yes |
| $x^2$ | from $1$ to $4$ | from $-2$ to $-1$ and from $1$ to $2$ | yes |
| $2^x$ | from $0$ to $1$ | everybody from $0$ to the west | no |
| $\frac{1}{1+x^2}$ | from $0.1$ to $1$ | from $-3$ to $3$ | yes |
| always $5$ | only the place $5$ | everybody | no |

The fourth row needs a warning, and it cost Bernard a night. He had tried the third machine with this one order, from $0.1$ to $1$, and had praised it. The next morning he ordered the piece from $0$ to $1$. All books of this machine lie there. This time Oliver did not walk, he hung a notice on the door. At half past nine the endless line stood before the library, with all its people, and each wanted one book. As with the rugs, **one good order proves nothing: the question is asked of every compact piece.**

![Figure 2. The third machine. The order from 0.1 to 1 is answered by the readers from -3 to 3, the order from 0 to 1 by everybody.](figs/02-en.svg)

Nor is it enough to try each single place. For the doubling machine a place has at most one owner, and one house is quickly visited. Only the order from $0$ to $1$ shows what is wrong.

::: {.verse}
**Oliver's List**

| "Just nought to nine," the message ran.
|     I walked from three to three,
| And home I came, a happy man,
|     And sat me down to tea.
|
| "Just nought to one," it says today.
|     I ring at door on door,
| The road goes west and west away,
|     And always there is more.
:::

## The knot goes to the knot

What has all this to do with the knot? Give each of the two lines, the one with the readers and the one with the books, its knot $\infty$. Now let a reader move away, farther and farther, to the east or to the west. Where do the books of such a reader go?

| Reader | $x^2$ | $2^x$ | $\frac{1}{1+x^2}$ |
|---:|---:|---:|---:|
| $-100$ | $10000$ | less than $10^{-30}$ | about $0.0001$ |
| $-10$ | $100$ | about $0.001$ | about $0.01$ |
| $0$ | $0$ | $1$ | $1$ |
| $10$ | $100$ | $1024$ | about $0.01$ |
| $100$ | $10000$ | more than $10^{30}$ | about $0.0001$ |

With the squaring machine, whoever goes far away sends the books far away. With the doubling machine that is right only in the east. The readers in the far west put their books close to the place $0$, in the middle of the shelf. The third machine draws the books from both sides to $0$.

Now let the machine send the knot to the knot as well. If it is still continuous then, we say that it **respects the knot**. Continuous means that each rug of the shelf, carried back through the machine, is a rug of the readers. For the old rugs this is so already, and only the rugs over the knot are new. Such a rug leaves only a compact piece $K$ of the shelf bare. Carried back, it leaves the owners of $K$ bare. It is a rug over the knot of the readers exactly if these owners form a compact piece. So the two questions are one question. **A machine between two such lines is proper if and only if it respects the knot.** What runs away on the one side has to run away on the other.

![Figure 3. With the knots tied on, the squaring machine sends the far west and the far east to the same places near the knot. The doubling machine sends the far west to the place 0.](figs/03-en.svg)

## No place is lost at the edge

What is a proper machine good for? The first gift concerns closed sets. All readers together are a closed set, for the whole line is always closed. With the doubling machine their books lie at all places above $0$. The place $0$ itself is empty, though there are books as close to it as you like. So a closed set of readers has a set of books that is not closed. The place at the edge was lost.

A proper machine loses nothing: **it carries each closed set of readers to a closed set of places.** Try it with the squaring machine and with all readers from $2$ on to the east. Their books begin at the place $4$, so the place $3$ has none of them. We look for a rug over $3$ that touches none of these books. The place $3$ has hand luggage, as in the tale of the ribbon: the open piece between $1$ and $9$ lies in the compact piece from $1$ to $9$. Who has books in this compact piece? Only a compact set of people, for the machine is proper. Our readers among them, here those from $2$ to $3$, are a closed part of it, so they are a compact set as well. The machine makes a compact set of places out of them, here from $4$ to $9$, and in a Hausdorff world that is closed.

We take these places out of the open piece. What is left lies between $1$ and $4$, and it is open: it is what the open piece shares with the open set outside the places. That is the rug over $3$. No step needed the numbers. It goes the same way for every proper machine, every closed set of readers and every place without their books, if the shelf is Hausdorff and has hand luggage everywhere.

![Figure 4. The doubling machine loses the place 0. The squaring machine keeps its edge.](figs/04-en.svg)

## The lowest place of a valley

The second gift is for people who look for the lowest or the cheapest or the shortest thing. Must there be one at all? In the world of the doubling machine the numbers sink from $1$ to $\frac12$ to $\frac14$ and on, all of them stay above $0$, and none is the lowest.

Now let the height of the land at the place $x$ be $x^2-6x+11$ metres. The house stands at the place $0$, at a height of $11$ metres. In both directions the land finally climbs above every height. Far away goes far away, so this machine is proper. Who lives no higher than the house? That is the answer to the order "from $0$ to $11$", so it is a compact piece. Here it goes from $0$ to $6$. On a compact piece a continuous machine has a lowest value, just as the string with both its ends has a warmest place and a coldest one. And outside this piece everybody lives higher than the house. So the lowest place in the piece is the lowest of all. It is the place $3$, at a height of $2$ metres.

Nothing in this was special to the formula. **If a proper machine never goes below some fixed number, there is a lowest value of all, and some place has it.** One can know that a lowest place exists before one has seen it, and then it is worth while to go and look for it.

![Figure 5. All places no higher than the house form the piece from 0 to 6. The lowest place of all must lie in it. The doubling machine has no lowest place.](figs/05-en.svg)

Two proper machines one behind the other are again a proper machine. Ask a compact piece back through the second machine, and you get a compact piece. Ask this one back through the first, and you get a compact piece again. And in the plane it is just as on the line. For the machine $x^2+y^2$ and the order from $0$ to $9$, the owners form a disc of radius $3$ with its edge. The shadow machine forgets the height: it sends the point $(x,y)$ to $x$, and one writes $(x,y)\mapsto x$. There a single place belongs to a whole endless column.

| Machine | Proper? | Reason in one line |
|---|---|---|
| $x^2$ and $x^2-6x+11$ | yes | far away is sent far away |
| $2^x$ | no | the west is drawn to $0$ |
| $x^2+y^2$ on the plane | yes | the owners form discs with their edges |
| Shadow $(x,y)\mapsto x$ | no | one place has an endless column |
| Any continuous machine from a compact world to a Hausdorff world | yes | owners of a closed piece form a closed part of a compact world |

![Figure 6. In the plane: an order is answered by a disc, or by a column without end.](figs/06-en.svg)

## The road so far

![Figure 7. From an order to the lowest place.](figs/07-en.svg)

::: {.verse}
**The Muddler and the Tidy One**

| It mixes the books and it muddles the lists,
| It puts two in one place, on top.
| But order a piece of the shelf, it insists:
| Your errand will come to a stop.
|
| The other is tidy, each book has its row,
| It never puts two on one spot.
| But order from nought up to one, and you go
| For ever, believe it or not.
:::

On the fourth day Oliver came back. He had met the knot out there, he said, and had asked it the way. Bernard switched off three machines and left the first one running. Then he closed the suitcase. In it lay a string with both its ends, a ring, a wall, a disc with its edge and an endless line with a knot, and the lid went down without anybody sitting on it. Only a few rugs were left over, and a piece of string. Can one try it on a kitchen table?

## The mathematical secret

> **Proper.** A continuous map $f:X\to Y$ is proper if for each compact set $K$ in $Y$ the set $f^{-1}(K)$ is compact.
>
> **Knot.** Let $X$ and $Y$ be locally compact Hausdorff spaces, and let $f:X\to Y$ be continuous. Then $f$ is proper if and only if the map $X^*\to Y^*$ that equals $f$ on $X$ and sends $\infty$ to $\infty$ is continuous.
>
> **Closed.** A proper map into a locally compact Hausdorff space carries closed sets to closed sets.
>
> **Lowest value.** If $X$ is not empty and $a$ is a number, a proper function $f:X\to[a,\infty)$ has a smallest value.

Here $f^{-1}(K)$ is the set of all $x$ with $f(x)$ in $K$, so it is the set of the owners. The sign $[a,\infty)$ stands for all numbers from $a$ on. And $X^*$ is $X$ with its knot.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $f^{-1}(K)$ | The owners of the books in a piece of the shelf | Ask a machine backwards |
| Proper | Oliver is always back for tea | Carry packable things back as well |
| Every compact piece | The queue at half past nine | Never trust one good order |
| The knot | Far away goes far away | Test a machine by looking at the far ends |
| Closed map | No place lost at the edge | Know that limits stay in the picture |
| Lowest value | The valley below the house | Know that a best solution exists |

## Think about it

1. Which readers answer the order from $0$ to $8$ for the machine $x^3$? Is this machine proper?
2. The machine $x^3-x$ puts three books at the place $0$. Whose are they? Is that a sign against being proper?
3. A machine puts the book of $x$ at $x+\frac{1}{x}$, but only readers above $0$ take part. Is there a lowest place on the shelf with a book? Which is it?

::: {.answers}
**Answers.** 1. The readers from $0$ to $2$. The machine is proper, for far in the east it sends to the far east and far in the west to the far west. 2. Those of $-1$, $0$ and $1$. No, for three people are a compact set, and far away goes far away here too. 3. Yes. Near $0$ the part $\frac1x$ becomes large, and far in the east the part $x$ does. So an order is always answered by a compact piece, and a lowest value exists. It is $2$, for the reader at $1$.
:::

## History notes

**A lowest value that nobody had checked.** Riemann used a method in his thesis of 1851 that looks for a function with the smallest value of a certain quantity. He had learned it in the lectures of Dirichlet and named it after him. Weierstrass showed that nothing guarantees such a smallest value. Many people then began to doubt the methods of Riemann. Weierstrass believed his results all the same and asked his student Schwarz for other proofs. In 1901 Hilbert mended the method.

*Source: J J O'Connor and E F Robertson, "Georg Friedrich Bernhard Riemann" and "Karl Theodor Wilhelm Weierstrass", MacTutor History of Mathematics Archive.*
