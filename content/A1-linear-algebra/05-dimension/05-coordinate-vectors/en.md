---
title: One House, Two Addresses
form: 2
quote: "The address is perfectly correct. It is only the green door that is missing."
by: "The goose on the pond, to the postman"
---

The parcel had two addresses on it, because Oliver had written one and Alice had written the other, and neither of them would let theirs be crossed out. In Oliver's round hand it said "4, 1". Below, in Alice's small one, it said "2, 1". It was for the owner of a broom cupboard, who lived behind a green door.

Thomas the postman carried it all morning. He believed that a place has a number as a man has a nose, and that a second one can only be a mistake. So he set out to discover which of the two was false. On the map in the post office he looked up the place with the numbers 2 and 1, went there, and stood in front of a pond with a goose in it. That settled the matter for him. Alice was wrong.

Then he looked up 4 and 1, and there was the green door. Beside the bell, on an enamel plate that had hung there for sixty years, it said in clear white figures: 2, 1. How can both addresses be right?

## The town has two maps

The town was built twice. First came a duke who loved straight lines. From the town hall his streets go east and north, and his map says how many blocks to go east and how many to go north. Later came the fishermen, and they needed to get to the harbour. They made streets that go slantwise, and they had a map of their own.

![Figure 1. One town and one green door. Along the duke's streets it is 4 blocks and 1 block. Along the fishermen's streets it is 2 blocks and 1 block.](figs/01-en.svg)

One block on the first slanted street, Herring Street, takes you one block east and one north, as the duke would say. One block on the second one, Rope Street, takes you two east and one south. Written as vectors these are

$$\mathbf c_1=(1,1),\qquad \mathbf c_2=(2,-1)$$

Now let us walk from the town hall as Alice wrote it: two blocks along Herring Street, and then one block along Rope Street. This is $2(1,1)+1(2,-1)=(4,1)$. The door is green. Alice had once passed the bell and copied her address from the enamel plate, and Oliver had copied his from the map in the post office, and both led to the same door.

| Map | First street | Second street | The address of the green door |
|---|---|---|---|
| The duke's | $\mathbf e_1=(1,0)$ | $\mathbf e_2=(0,1)$ | $4$ and $1$ |
| The fishermen's | $\mathbf c_1=(1,1)$ | $\mathbf c_2=(2,-1)$ | $2$ and $1$ |

## The numbers are not the place

An address is a set of directions: so many blocks along this street, so many along that one. If the streets are changed, the directions change, and the house stays where it is.

The two streets of a map are a **basis** of the town. They reach every place, and each place has only one recipe. The weights in this recipe are the **coordinates** of the place in that basis. For the vector $\mathbf x$ of the green door and the fishermen's basis $\mathcal C=(\mathbf c_1,\mathbf c_2)$ one writes

$$[\mathbf x]_{\mathcal C}=\begin{pmatrix}2\\1\end{pmatrix}$$

The brackets say "the address of", and the letter $\mathcal C$ below them says on which map. Whether the list stands upright or lies flat makes no difference. On the duke's map the address of a vector is its own list of numbers, and that is why we could write $\mathbf x=(4,1)$ without a word about streets. If somebody writes only $(2,1)$ and means the fishermen's map, he has left out the half that Thomas needed.

::: {.verse}
**The Green Door**

| A parcel came for Four and One,
|     And also Two and One.
| The postman went from street to street
|     Until the day was done.
|
| He climbed a hill, he crossed a bridge,
|     He asked a passing goose.
| He thought, "If both of them are right,
|     Then numbers are no use."
|
| The house stood where it always stood,
|     It had not moved an inch.
| The door was green, the smoke was blue,
|     And on the gate a finch.
:::

## How to find an address

Thomas had other parcels, all with the duke's numbers, and some of the old fishermen could read only their own. So he had to learn to change one kind into the other. From the slanted map to the straight one it is easy, for one has only to walk. In the other direction there is something to solve. Which numbers $a$ and $b$ lead to $(4,1)$?

$$a\begin{pmatrix}1\\1\end{pmatrix}+b\begin{pmatrix}2\\-1\end{pmatrix}=\begin{pmatrix}4\\1\end{pmatrix}\qquad\text{means}\qquad\begin{aligned}a+2b&=4\\a-b&=1\end{aligned}$$

Take the second line from the first, and $3b=3$ is left. So $b=1$, and then $a=2$. Because the streets are a basis, such a system always has a solution, and never two.

Thomas thought that one could do it faster with a ruler. He drew a line from the house to Herring Street, at a right angle, as one does it on the duke's map, and he read $2\tfrac12$ instead of $2$.

![Figure 2. The line to the first street must run parallel to the second street. Then it arrives at 2. The line at a right angle arrives at two and a half, and that is not the address.](figs/02-en.svg)

The right angle is correct on the duke's map only because the duke's streets cross at a right angle. In general one has to go from the house back along the *other* street, since this is the way by which one came.

And the order counts. Somebody read the fishermen's address as $1$ and $2$ instead of $2$ and $1$. One block on Herring Street and two on Rope Street lead to $(5,-1)$, which is in the harbour. So a basis that is used for addresses is an ordered list: this street first, that one second.

## Adding on any map

The green door sent Thomas on to the school, which lies three blocks further east. The duke says $(4,1)+(3,0)=(7,1)$. What do the fishermen say?

| Walk | The duke's numbers | The fishermen's numbers |
|---|---|---|
| Town hall to the green door | $(4,1)$ | $(2,1)$ |
| From there to the school | $(3,0)$ | $(1,1)$ |
| Both together | $(7,1)$ | $(3,2)$ |

The fishermen add as well, and they come to the school. It must be so. The first walk is $2\mathbf c_1+\mathbf c_2$, the second is $\mathbf c_1+\mathbf c_2$, and together this is $3\mathbf c_1+2\mathbf c_2$, because blocks on the same street can be counted together.

![Figure 3. The two walks on both maps. The dashed way takes the same blocks in another order, first all of Herring Street and then all of Rope Street, and ends at the same school.](figs/03-en.svg)

In the same way, a walk twice as long has twice the numbers.

This has a large consequence. When we have chosen a basis with $n$ vectors, each vector becomes a list of $n$ numbers, no two vectors have the same list (a list says the whole walk, so the same list leads to the same place), and sums and multiples of vectors become sums and multiples of lists. So we can ask the lists whether some vectors are independent, and what they span. Only lengths and right angles do not carry over, as Thomas saw with his ruler. A space of dimension $n$ may be made of walks, of pictures or of polynomials, and one can still calculate in it as in $\mathbb R^n$.

## A polynomial with three addresses

Take the polynomial $p=3+2x+x^2$. It lives in the space $\mathcal P_2$, which has dimension $3$, so an address has three numbers. On the usual map, the basis $1,x,x^2$, it is $(3,2,1)$.

For another map we take the basis $1$, $x+1$, $(x+1)^2$. Since $(x+1)^2=x^2+2x+1$, we have $p=2+(x+1)^2$, and the address is $(2,0,1)$. It is the same polynomial, but this address says something that the first one kept to itself. A square is never less than $0$, so $p$ is never less than $2$, and it is just $2$ at $x=-1$.

![Figure 4. The polynomial with three addresses. Its lowest point is at x = -1, where it has the value 2. At 0, 1 and 2 it has the values 3, 6 and 11.](figs/04-en.svg)

The third map has odd streets. Each of the three basis polynomials $\ell_0,\ell_1,\ell_2$ has the value $1$ at one of the places $0,1,2$, and the value $0$ at the other two.

![Figure 5. The three polynomials of the third basis. At each of the places 0, 1 and 2 one of them has the value 1, and the other two have the value 0.](figs/05-en.svg)

They are $\ell_0=\tfrac12(x-1)(x-2)$, $\ell_1=x(2-x)$ and $\ell_2=\tfrac12x(x-1)$. At $x=0$ only $\ell_0$ says anything, so there a combination has the weight of $\ell_0$ as its value, and in the same way at $1$ and at $2$. The zero polynomial therefore needs three weights $0$. So the three are independent, and in a space of dimension $3$ that makes them a basis. The address of $p$ is the list of its values, $(3,6,11)$.

| Basis of $\mathcal P_2$ | Address of $3+2x+x^2$ | What one sees at once |
|---|---|---|
| $1,\ x,\ x^2$ | $(3,2,1)$ | The value at $0$, and how steep the curve is there |
| $1,\ x+1,\ (x+1)^2$ | $(2,0,1)$ | The least value, and where it is |
| $\ell_0,\ \ell_1,\ \ell_2$ | $(3,6,11)$ | The values at $0$, $1$ and $2$ |

The third basis is of use to anybody who measures. Somebody reads a thermometer at noon, at one and at two o'clock, and wants a curve through the three points. With this basis there is nothing to solve: the three readings are the weights. No basis is the right one for everything. One chooses the map on which the question becomes easy.

## Too many streets, or too few

Why must the streets be a basis? The town council wanted to be fair, and proposed one map with three streets: the duke's two and Herring Street. Then the green door is $4\mathbf e_1+\mathbf e_2$, and also $3\mathbf e_1+\mathbf c_1$, and Thomas would have a parcel with two addresses again, this time on a single map. On a map with only Herring Street the green door has no address at all. Streets that are independent give no place two addresses, and streets that span leave no place without one.

## The road so far

![Figure 6. A vector, a basis, and the list of numbers that belongs to both.](figs/06-en.svg)

Thomas now writes the name of the map on each parcel. The enamel plate and the map in the post office were both right, and only the question "What is the number of this house?" had been wrong, because it does not say on which map.

::: {.verse}
**Advice to Those Who Write Letters**

| Before you tell us where you live,
| Say first which streets you mean to give,
| And which comes first and which comes next,
| Or else the postman will be vexed.
| Then count your steps on each. Those two
| Will bring the postman straight to you.
| Another map, another pair
| Of numbers, but the house stands there.
| And if you make two walks in one,
| Add street by street, and it is done.
:::

The last thing on the cart that evening was a heavy crate for the college. In it was a machine with three levers and two dials, and on the lid was a table of numbers with two rows and three columns. Three numbers go in at the levers and two come out at the dials. What does a table of numbers do with a list of numbers that goes in?

## The mathematical secret

> **Coordinates.** Let $\mathcal B=(\mathbf b_1,\dots,\mathbf b_n)$ be an ordered basis of $V$. Each $\mathbf v$ in $V$ is $\mathbf v=c_1\mathbf b_1+\dots+c_n\mathbf b_n$ with exactly one list of weights, and
>
> $$[\mathbf v]_{\mathcal B}=\begin{pmatrix}c_1\\\vdots\\c_n\end{pmatrix}$$
>
> is the **coordinate vector** of $\mathbf v$ in the basis $\mathcal B$.
>
> **Theorem.** $[\mathbf v+\mathbf w]_{\mathcal B}=[\mathbf v]_{\mathcal B}+[\mathbf w]_{\mathcal B}$ and $[c\,\mathbf v]_{\mathcal B}=c\,[\mathbf v]_{\mathcal B}$. Each list in $\mathbb R^n$ is the coordinate vector of exactly one $\mathbf v$.
>
> If $V=\mathbb R^n$ and $B$ is the matrix with the columns $\mathbf b_1,\dots,\mathbf b_n$, then $B\,[\mathbf v]_{\mathcal B}=\mathbf v$.

The sign $[\mathbf v]_{\mathcal B}$ is read "the coordinates of $\mathbf v$ in the basis $\mathcal B$". The last line is the system that Thomas had to solve: the known vector is on the right, and the address is unknown.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Coordinates | So many blocks on this street, so many on that | Turn a vector into numbers |
| Another basis | A green door on two maps | Change the numbers, but not the vector |
| Solve for them | From the house back along the other street | Find an address on a slanted map |
| Order | The harbour, where $1,2$ stands for $2,1$ | Say which vector is the first |
| Sums stay sums | Two walks, added on each map | Calculate in any space as in $\mathbb R^n$ |
| A good basis | Three thermometer readings that are weights already | Make a question easy |

## Think about it

1. On the fishermen's map a house has the address $(3,-1)$. Where is it on the duke's map?
2. A house has the address $(0,3)$ on the duke's map. What do the fishermen write?
3. Which vector has the same coordinates in every basis?

::: {.answers}
**Answers.** 1. At $3(1,1)-(2,-1)=(1,4)$. 2. From $a+2b=0$ and $a-b=3$ we get $3b=-3$, so $b=-1$ and $a=2$. They write $(2,-1)$. 3. The zero vector. It is reached by not walking at all, and then all the weights are $0$ on any map.
:::

## History notes

**A word that came later than the thing.** Coordinates are often connected with the name of René Descartes, but he did not use the word. It was brought in by Gottfried Wilhelm Leibniz. It stands in a paper that he printed in 1692, and it was later found in one of his manuscripts from 1673. Hermann Grassmann, nearly two centuries after that manuscript, went on to the question that kept Thomas busy. He found the rule by which the coordinates change when one basis is exchanged for another. It is the rule for a house that has two addresses.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter C, and "Hermann Grassmann", MacTutor.*
