---
title: One Key Too Many
form: 2
quote: "I bring the pin home in one turn. Nobody asks how far it had gone."
by: "The key without teeth, beside the door"
---

Behind the library there is a street so short that the postman counts it as a corner. The last door in it belongs to Edmund. The board above the door says "Locks, keys, and the mending of things that cannot be mended", and inside, keys hang from every beam, so that a tall customer has to come in like a man who walks through a wood.

One morning somebody had left a box on the counter, with three keys and a note. The box was for a journey. The keys were heavy, and the owner wished to know whether one of them could stay at home, and which.

Oliver knew the answer at once. Three keys are better than two, just as three sandwiches are better than two, so all of them must go. Edmund said nothing. He put the box under the lamp and handed the keys to Alice.

## A lock that is a lid

The lid was a flat square, ruled like arithmetic paper, and in the middle stood a small brass pin. When Alice gave the first key one turn, the pin slid one square to the east and stopped. Half a turn pushed it half a square. When she turned the key back, the pin came back too.

![Figure 1. The lid seen from above. Each arrow shows where one turn of a key pushes the pin.](figs/01-en.svg)

Every night a clockwork inside the box chooses another place on the lid, and the box opens only when the pin stands there. So the owner must be able to bring the pin to every place. The lid goes on for as far as anybody has ever pushed a pin.

| Key | One turn pushes the pin | As a vector |
|---|---|---:|
| $\mathbf u$ | 1 square east | $(1,0)$ |
| $\mathbf v$ | 1 square north | $(0,1)$ |
| $\mathbf w$ | 1 square east and 1 square north | $(1,1)$ |

A push has a direction and a length, so each key is a vector. If we turn $\mathbf u$ twice forwards and $\mathbf v$ once back, the pin moves by $2\mathbf u-\mathbf v$. Such a sum, with a number of turns in front of each vector, is a **linear combination**. The numbers of turns are its **weights**.

## The third key brings nothing new

Oliver turned $\mathbf w$ once, and the pin went to $(1,1)$. "A new place!" he said. Alice put the pin back in the middle. Then she turned $\mathbf u$ once and $\mathbf v$ once, and the pin stood in the new place again.

![Figure 2. One turn of w does the same as one turn of u and one turn of v. So w opens nothing that u and v do not open.](figs/02-en.svg)

This is true for every use of $\mathbf w$, and not only for one turn. Each turn of $\mathbf w$ can be exchanged for one turn of $\mathbf u$ and one turn of $\mathbf v$. For example,

$$2\mathbf u+\mathbf v+3\mathbf w=5\mathbf u+4\mathbf v$$

Wherever three keys can bring the pin, the two keys $\mathbf u$ and $\mathbf v$ can bring it. Without $\mathbf w$ the owner loses no place at all.

So is $\mathbf w$ the useless one? Oliver, who had now changed sides, was ready to drop it into the bin. But Alice hid $\mathbf u$ in her sleeve, and with the other two she pushed the pin one square east.

| Hidden key | The other two do its work |
|---|---|
| $\mathbf w$ | $\mathbf w=\mathbf u+\mathbf v$ |
| $\mathbf u$ | $\mathbf u=\mathbf w-\mathbf v$ |
| $\mathbf v$ | $\mathbf v=\mathbf w-\mathbf u$ |

Any one of the three can stay at home. The trouble is in the three of them together, so we need a question that we can put to all three at the same time.

## The game of coming home

The question is a game. The pin stands in the middle. Turn the keys, at least one of them, so that the pin comes back to the middle.

With these three keys the game is easy: one turn of $\mathbf u$, one turn of $\mathbf v$, and one turn of $\mathbf w$ back.

$$\mathbf u+\mathbf v-\mathbf w=\mathbf 0$$

![Figure 3. A round trip. The pin goes east, then north, and the third key brings it home.](figs/03-en.svg)

Here $\mathbf 0$ is the vector that does not move the pin. There is always a way to have the pin at home: leave all the keys on the table. This tells us nothing about the keys, so the game does not count it. That is why it says "at least one of them".

A list of vectors is **linearly dependent** if the game can be won. There is then a round trip $c_1\mathbf v_1+\dots+c_k\mathbf v_k=\mathbf 0$ in which not all the weights are $0$. The list is **linearly independent** if the game cannot be won, so that the pin is at home only when no key has been turned.

::: {.verse}
**Three Keys Went Out**

| One key went east, one key went north,
|     And each had done its bit.
| The third key, turning back again,
|     Undid the whole of it.
|
| The pin was where it was before.
|     The keys all took a bow.
| "Then one of us," the third key said,
|     "Could be at breakfast now."
:::

## Which of them could be at breakfast

Why does a round trip show that a key is too many? Take a trip in which $\mathbf w$ has the weight $-1$. Bring $\mathbf w$ to the other side of the equals sign, and there it stands, made of the others: $\mathbf w=\mathbf u+\mathbf v$. If its weight were $5$, we would do the same and then divide by $5$. This works for each key whose weight is not $0$.

But we cannot divide by $0$. Edmund took three other keys from a beam: $\mathbf a=(1,0)$, $\mathbf b=(2,0)$ and $\mathbf c=(0,1)$. The game can be won, since two turns of $\mathbf a$ and one turn of $\mathbf b$ back bring the pin home:

$$2\mathbf a-\mathbf b+0\,\mathbf c=\mathbf 0$$

Oliver concluded that one key was too many, which was right, and threw away $\mathbf c$, which was not. For the rest of the morning the pin slid east and west like a tram, and nothing in the shop could make it go north.

![Figure 4. The keys a and b push along the same line. The key c is the only one that pushes north, and its weight in the round trip is 0.](figs/04-en.svg)

So a dependent list has at least one key too many, but we may not always choose freely which. Look at the weights in the round trip. One key with a weight that is not $0$ can stay at home. A key that has the weight $0$ in every round trip must be packed.

One more key hangs beside the door. It has no teeth. One turn of it moves the pin by $\mathbf 0$, so with this key alone the game is won in one turn. Each list that contains the zero vector is dependent. A list with only one vector is independent if that vector is not $\mathbf 0$.

## Different directions are not enough

Must independent keys push at right angles, as east and north do? Try the keys $\mathbf p=(2,1)$ and $\mathbf q=(1,2)$. They lean towards each other. If $c_1$ turns and $c_2$ turns bring the pin home, then $2c_1+c_2=0$ and $c_1+2c_2=0$. The first equation says $c_2=-2c_1$. Put this into the second, and it becomes $-3c_1=0$. So both weights are $0$, the game cannot be won, and $\mathbf p$ and $\mathbf q$ are independent without a right angle.

For two keys it is enough that neither is a multiple of the other. In a round trip one of the two weights is not $0$, and when we divide by it, one key becomes a multiple of the other. It is tempting to hope that three keys are independent when all three have different directions. The keys $\mathbf u$, $\mathbf v$ and $\mathbf w$ had different directions, and they failed. On a flat lid three keys always fail. The reason is in Figure 5.

![Figure 5. The keys p and q cover the lid with a slanted net. A third key r pushes to some place in the net, so p and q can do its work.](figs/05-en.svg)

Two keys with different directions cover the lid with a slanted net, and between the lines of the net there are the half turns and the other parts of a turn. So $\mathbf p$ and $\mathbf q$ already reach every place. A third key pushes the pin to some place, and $\mathbf p$ and $\mathbf q$ can go there too. For example, $\mathbf r=(4,5)$ is $\mathbf p+2\mathbf q$. And if two of the three keys have the same direction, or opposite directions, these two win the game by themselves.

## The test for keys that you cannot draw

Edmund also has boxes with a lid that rises. There the pin moves east, north and up, and each key has three numbers. You cannot see by looking whether the keys $(1,2,1)$, $(2,1,3)$ and $(4,5,5)$ are independent. So play the game with letters. If $x$, $y$ and $z$ turns bring the pin home, each of the three directions gives an equation with $0$ on the right:

$$\begin{aligned}x+2y+4z&=0\\2x+y+5z&=0\\x+3y+5z&=0\end{aligned}$$

Elimination, the method of Chapter 2, takes a multiple of one equation away from another until the system is a staircase, and the solutions stay the same. Figure 6 shows the numbers in front of the letters.

![Figure 6. Above, the third key is (4, 5, 5), and the last row disappears. Below, one number of it is different, and every column has a pivot.](figs/06-en.svg)

In the upper line the last row disappears. No equation is left to fix $z$, so we may choose it, and any number except $0$ wins the game. We take $z=-1$. Then the second row gives $y=1$, and the first gives $x=2$. The game is won, and $(4,5,5)$ is twice the first key plus the second.

In the lower line a file has touched the third key, and its last number is $6$ instead of $5$. Now each column has a pivot, the first number of a stair, in orange. The last row says $z=0$, the row above it then says $y=0$, and the first says $x=0$. Only the keys on the table bring the pin home, so these three are independent. In general, vectors are independent when elimination finds a pivot in the column of each of them.

## Edmund's account book

The same question can be put to things that never saw a lock. Edmund keeps a book with three columns.

| Order | Price | Postage | Total |
|---|---:|---:|---:|
| A clock key | 10 | 2 | 12 |
| A cupboard key | 7 | 3 | 10 |
| A key for a cat door | 15 | 2 | 17 |

Each column is a vector, and price plus postage minus total is $\mathbf 0$. The columns are dependent. If the ink runs over one of them, the other two give it back, so three columns tell Edmund no more than two. People who work with large tables look for such columns first, because they fill space and tell nothing new.

Polynomials, which Chapter 4 treated as vectors, can be tested too. The list $1+x$, $x+x^2$, $1+2x+x^2$ is dependent, since the third is the sum of the first two.

## The road so far

![Figure 7. How to ask whether a list of keys has one too many.](figs/07-en.svg)

Now the note can be answered. One key can stay at home, and the owner may choose which, because in the round trip of $\mathbf u$, $\mathbf v$ and $\mathbf w$ no weight is $0$. But only one can stay. Any two of the three have different directions, so they are independent, and with a single key the pin would only run along a line.

::: {.verse}
**Before You Pack**

| The pin came home, though keys had turned?
| Then here is something we have learned:
| Of those that turned, leave one in bed.
| The others do its work instead.
| But do not drop a key that slept:
| It may be one that must be kept.
| And if the pin will not come back
| Unless each key stays in the sack,
| Then take them all, and take good care:
| There isn't one that you can spare.
:::

Alice wrote the answer on the back of the note. While the ink was drying, Edmund unlocked his large cupboard, where a new key was to be hung and every hook was taken. If one key comes in and one must go out, which of the old ones may go?

## The mathematical secret

> **Definition.** The vectors $\mathbf v_1,\dots,\mathbf v_k$ are **linearly independent** if $c_1\mathbf v_1+\dots+c_k\mathbf v_k=\mathbf 0$ holds only for $c_1=\dots=c_k=0$. Otherwise they are **linearly dependent**.
>
> **Theorem 1.** For $k\ge2$, the list is dependent if and only if at least one of the vectors is a linear combination of the others. In a combination that gives $\mathbf 0$, each vector with a weight $\ne0$ is such a vector.
>
> **Theorem 2.** The columns of a matrix $A$ are independent if and only if $A\mathbf x=\mathbf 0$ has only the solution $\mathbf x=\mathbf 0$. This is the case exactly when elimination gives a pivot in each column.

The letters $c_1,\dots,c_k$ are the numbers of turns of the keys $1$ to $k$. In Theorem 2 the keys are the columns of the table $A$, and the list $\mathbf x$ holds their turns. As in Chapter 3, $A\mathbf x$ is then the place where the pin stops.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Linear combination | Keys with a number of turns | Say how to reach a place |
| Dependent | The pin comes home though keys have turned | Know that one vector is too many |
| Independent | Only keys on the table leave the pin at home | Know that nothing can be left out |
| Weight 0 in every round trip | The key that alone goes north | See which vector must not go |
| Pivot in each column | A staircase without a missing stair | Test vectors that nobody can draw |

## Think about it

1. A list of keys is independent. Edmund takes one key away. Can the rest be dependent?
2. The keys $\mathbf u=(1,0)$ and $\mathbf v=(0,1)$ are on the counter. Which third keys would make the list independent?
3. Oliver finds two keys that are exactly alike. Is a list with both of them dependent, whatever the other keys are?

::: {.answers}
**Answers.** 1. No. A round trip of the rest would also be a round trip of the whole list, in which the key that was taken away has the weight $0$. 2. None. The two keys already reach each place on the lid, so they can do the work of any third key. 3. Yes. One turn of the first and one turn back of the second bring the pin home, and all the other keys can stay on the table.
:::

## History notes

**A chest with three keys.** In 1559 the government of Queen Elizabeth I ordered every parish in England to have a strong chest for the money of the poor. It had a hole in the top and three keys. One stayed with the priest, and the other two were for the churchwardens or for two other honest men of the parish. Such a chest guards the money only if no key can do the work of another. Edmund's customer has three keys as well, but there any two can do the work of the third.

*Source: The Injunctions of 1559, number 25, Hanover Historical Texts Project.*

**An old word.** The words "linearly independent" are found in a paper of 1841 by James Joseph Sylvester, and "linear independence" in a paper of 1846 by William Rowan Hamilton about his quaternions. Sylvester's paper was about systems of equations. This is where the question of this tale lives as well: is there a solution in which not all the numbers are zero?

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter L, MacTutor.*
