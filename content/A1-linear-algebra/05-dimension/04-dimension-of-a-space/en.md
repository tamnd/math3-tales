---
title: The Price of a World
form: 2
quote: "I own one broom. What do I want with three dimensions?"
by: "The owner of the broom cupboard, on reading the bill"
---

"Worlds, by the key," says the price list on Edmund's door, and under it there are three lines. A railway line that never ends costs one key. The top of a small table costs two. The cupboard for the brooms costs three.

The railway company has paid, and is quietly pleased. The owner of the broom cupboard has not paid. He comes every morning to say that a man could cross his cupboard in one step, and that a railway to the edge of the earth should cost a little more than that.

On a Tuesday there came also the rival locksmith, with a tall hat and a small case. The list was nonsense, he said, but for another reason. How many keys a world needs is a question of skill. A clumsy man needs two for a table top, and he himself needed only one. If he was wrong, Edmund could have the hat. Does the number of keys belong to the world, or to the locksmith?

## One very good key

A complete set, which misses no place and gives each place only one recipe, is called a **basis**. Edmund's basis for the table top was $\mathbf e_1=(1,0)$ and $\mathbf e_2=(0,1)$, one key for the east and one for the north.

The rival opened his case. On blue silk lay one key with teeth on both sides, and it pushed the pin $17$ squares east and $4$ squares south in a single turn. He turned it left, then right, and then by such small parts of a turn that he had to hold his breath. The pin ran up and down one line. It was a very long line, and none of the crumbs on the rest of the table was ever touched.

He was not a bad locksmith, and the next day he came back with a second key. The pin now went everywhere, but that made two keys, the same number as Edmund's. On the third day he added a third key, for he had begun to enjoy it, and then there were places with two recipes.

::: {.verse}
**The Locksmith's Hat**

| "I'll do it with one key, or eat
| My hat," he said, and took a seat.
| He turned it left, he turned it right,
| He turned it half the summer night.
| The pin ran up, the pin ran down
| One line, as trains run into town.
|
| Said Edmund, "Let your keys replace
| The keys of mine that held their place:
| No more of yours can come than go.
| Now let us change about, and so
| No more of mine. The sets agree.
| Now hang your hat up next to me."
:::

## Why the hat was lost

The second half of the poem is a proof in a few words, and here it is again more slowly. Suppose that the rival has any basis of the table top, with $m$ keys, and that Edmund has one with $n$ keys. We know the rule of the board with hooks: independent keys can drive out the keys of a set that spans, one for one, so there are never more independent keys than keys that span.

Now use it twice. The rival's keys are independent, and Edmund's span the table, so $m\le n$. But Edmund's keys are independent too, and the rival's span the table, so $n\le m$. Two numbers of which neither is larger than the other are equal.

![Figure 1. The same rule, used in both directions. First the rival's keys replace Edmund's, so m ≤ n. Then Edmund's keys replace the rival's, so n ≤ m.](figs/01-en.svg)

So all bases of one space have the same number of vectors, whoever makes them, and however long, crooked or expensive they are. The number is called the **dimension** of the space and written $\dim$. The table top has $\dim=2$.

## Not the size

The dimension is $1$ for the railway line, $2$ for the table top and $3$ for the cupboard, and it says nothing about how large a thing is. It counts the choices that a person must make to say where he is.

![Figure 2. On the line one number says where the pin is. On the table top it takes two numbers, and in the cupboard three.](figs/02-en.svg)

On the railway one choice is enough: how far from the station. In the cupboard we choose how far in, how far to the side, and how high, even if there are only a few inches of each. (To a mathematician the line, the table top and the cupboard go on for ever in their directions. We must be able to turn a key as often as we like, and end nowhere outside. The owner of the cupboard was told that this was included in the price.)

One must also not count the numbers that are written down. The roof of Edmund's shop is a tilted plane, and a cat on it has three numbers: so far east, so far north, so high. But the cat has only two choices. For each point of the floor below there is one height of the roof, $z=\tfrac12x+\tfrac12y$, and the third number follows from the other two.

![Figure 3. The tilted roof. Two arrows are enough for it: p goes two east and one up, q goes two north and one up. The point over (3, 1) has the height 2, and it has no other.](figs/03-en.svg)

The two arrows $\mathbf p=(2,0,1)$ and $\mathbf q=(0,2,1)$ reach the whole roof, so the roof has dimension $2$. Here home is a point of the roof, the one with the numbers $(0,0,0)$. A roof that does not go through home would not be a space in our sense, because the pin must be able to stay at home.

## Three handles and one curve

A machine in the window of the shop draws curves on a sheet of paper. It has three handles, for the numbers $a$, $b$ and $c$, and it draws the curve $y=a+bx+cx^2$. The sheet is flat, and so Oliver wrote "dimension 2" on it.

![Figure 4. One machine and three handles. The first moves the curve up and down. The second changes how steeply it crosses the y axis, as the short black lines show. The third bends it more. The blue curve is the same in all three pictures.](figs/04-en.svg)

He had counted the wrong thing. The question is not where the curve lies, but how many choices there are when we pick a curve. There is one for each handle. Every such polynomial is one combination of $1$, $x$ and $x^2$, and the space of them, which is called $\mathcal P_2$, has dimension $3$.

A condition can take a choice away. If all curves must go through the point $(1,0)$, then $a+b+c=0$. We choose $b$ and $c$, and $a=-b-c$ is fixed. Each free choice gives one key: set this choice to $1$ and the others to $0$. With $b=1$ and $c=0$ we get $x-1$, with $b=0$ and $c=1$ we get $x^2-1$. All the other curves are $b(x-1)+c(x^2-1)$, so the choices are just the weights of the two keys, and the dimension is $2$.

| Space | What we may choose | $\dim$ |
|---|---|---:|
| $\mathcal P_{10}$, polynomials up to $x^{10}$ | The numbers in front of $1,x,\dots,x^{10}$ | $11$ |
| Matrices with $10$ rows and $10$ columns | Each number | $100$ |
| Symmetric matrices with $3$ rows and $3$ columns | The diagonal and the three numbers above it | $6$ |
| Photographs with $1920\times1080$ dots in colour | Red, green and blue of each dot, any numbers | $6{,}220{,}800$ |
| Only the zero vector | Nothing | $0$ |

A symmetric matrix is its own mirror image in the diagonal, the line from the upper left corner to the lower right, so what is below is fixed by what is above. For the photographs we must allow all numbers, also negative ones, or sums and multiples would lead out of the space. In the last row the basis is the empty list, a box without any key. The pin has to stay at home, and for that no key is needed. The key $\mathbf 0$ is no use either, since a list with $\mathbf 0$ in it is never independent.

## A world inside a world

The table top fits in the cupboard, and the railway line could lie on the table top. How large can the dimension of a space be that lies in another one?

A basis of the inner space is an independent list in the outer one, so it has at most as many keys. In our space of three dimensions we find the zero vector alone, lines through home, planes through home, and the whole space. There is nothing between them, and a world of dimension $2\tfrac12$ is not on the list.

![Figure 5. All the kinds of spaces inside the space of three dimensions. Each of them goes through home.](figs/05-en.svg)

If the inner space has the dimension $3$ too, it is the whole. For suppose that a place were left outside. A key that goes to that place could be added to the three, and the four would be independent, in a space where three keys span. That cannot be.

The same thought saves half of the work when we test a basis. If we know that the dimension is $n$, and we have a list of just $n$ vectors, one of the two tests is enough.

| What we know of the $n$ vectors | Why they are a basis of a space of dimension $n$ |
|---|---|
| They are independent | If they missed a place, we could add a vector. Then $n+1$ would be independent, and that is too many. |
| They span | If they were dependent, we could take one out. Then $n-1$ would span, and that is too few. |

For example, $1$, $x-1$ and $(x-1)^2$ are independent, since each contains a power of $x$ that the ones before it do not have, and so is no recipe of them. There are three of them in $\mathcal P_2$. So they are a basis, and nobody has to show that they reach each polynomial.

The number of vectors must be right for this. One key alone is independent, and it is still no basis of the table top.

## The world without a price

Then somebody asked for the space of all polynomials, with no limit for the powers. Edmund took a sheet and began to list the keys: $1$, $x$, $x^2$. After supper he was at $x^{40}$. However long a list he makes, there is a highest power in it, say $x^N$, and $x^{N+1}$ cannot be made from the list. So no finite list spans this space, and we say that it has **infinite dimension**. On the door, under the broom cupboard, there is now a fourth line: "Please ask tomorrow."

## The road so far

![Figure 6. One number and four ways to use it.](figs/06-en.svg)

The rival's hat hangs next to the board with the hooks. The number of keys belongs to the world, and the skill of a locksmith can only change which keys they are.

::: {.verse}
**Edmund's Price List**

| A railway line that has no end
| Costs just one key to hire, my friend.
| A table top, though it be small,
| Costs two, to run about it all.
| The cupboard where the brooms are kept
| Costs three, although it's never swept.
| And if your world is but a dot,
| Keep all the money that you've got,
| And leave the keys upon the shelf:
| A dot is open by itself.
:::

The owner of the broom cupboard paid at last, and wanted his three keys sent to his house. Oliver wrote on the parcel where the house was. It was two numbers, since a town, like a table top, has dimension $2$. Alice looked over his shoulder and said that the numbers were wrong. Oliver said that they were right. If a place in the town needs two numbers, which two numbers are they?

## The mathematical secret

> **Theorem.** If a space $V$ is spanned by finitely many vectors, all its bases have the same number of vectors. This number is the **dimension** $\dim V$. The space $\{\mathbf 0\}$ has dimension $0$.
>
> **Subspaces.** If $U$ is a subspace of $V$ and $\dim V$ is finite, then $\dim U\le\dim V$. If $\dim U=\dim V$, then $U=V$.
>
> **Shortcut.** If $\dim V=n$, then $n$ independent vectors in $V$ are a basis, and so are $n$ vectors that span $V$.

A subspace is a space inside another one: it contains $\mathbf 0$, and sums and multiples of its vectors stay in it. The sign $\{\mathbf 0\}$ means the space with only one vector, the zero vector. If no finite list spans $V$, one says that $V$ has infinite dimension.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Dimension | The number of keys in any complete set | Give each space one number that nobody can bargain about |
| Always the same number | Two boxes of keys, each driving out the other | Compare two bases without looking at the keys |
| Free choices | A cat on the roof, with three numbers and two choices | Find the dimension quickly |
| Subspaces | Dot, line, plane, all | Know which sizes are possible |
| The shortcut | $n$ keys on $n$ hooks | Do one test in place of two |

## Think about it

1. What is the dimension of the space of all lists $(x,y,z,w)$ with $x=y$ and $z=w$?
2. Can five polynomials from $\mathcal P_3$ be independent?
3. Two planes through home lie in space, and one contains the other. What do we know about them?

::: {.answers}
**Answers.** 1. It is $2$. We choose $x$ and $z$, and the rest is fixed. A basis is $(1,1,0,0)$ and $(0,0,1,1)$. 2. No. The space $\mathcal P_3$ has the basis $1,x,x^2,x^3$, so its dimension is $4$, and more than four vectors are dependent. 3. They are the same plane. Both have the dimension $2$, and a subspace with the full dimension is the whole.
:::

## History notes

**He saw it, but he did not believe it.** One could think that a plane has a larger dimension than a line because it has more points. In 1877 Georg Cantor wrote to his friend Richard Dedekind that this is not so. The points of a short line can be paired off with the points of a square, or of a cube, or of a space with more dimensions, so that no point is left over. "I see it, but I don't believe it!" he wrote. The dimension counts keys, and for that one needs the sums and multiples that a mere heap of points does not have.

*Source: "Georg Ferdinand Ludwig Philipp Cantor", MacTutor.*

**As many as can be independent.** In 1888 Giuseppe Peano wrote down the rules of a linear space in a book on Grassmann's theory. He defined the dimension as the largest number of independent objects in it. He also noted that the polynomials of degree at most $n$ form a space of dimension $n+1$, and that without a limit for the powers there are infinitely many.

*Source: "Abstract linear spaces", MacTutor.*
