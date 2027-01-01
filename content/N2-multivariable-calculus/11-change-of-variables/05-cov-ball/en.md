---
title: Postage for the Corners
form: 2
quote: "Contents: one globe, much straw, no cat. I have looked twice."
by: "The measurer of the ice, on the lid of the crate"
---

The winner of the race was going to travel. The measurer had a sister down in the valley, the sister's birthday was near, and she had asked for a globe since she was six. So that evening a crate stood on the table, and straw lay everywhere else.

The post from the glacier asks a price for room and not for weight. It takes the radius of the globe as the unit and charges one crown for each box with the sides $1$, $1$ and $1$. The globe is $2$ wide, so the crate was $2$ wide, $2$ deep and $2$ high, and the sticker said $8$ crowns. But the globe itself has the room $\frac43\pi$, which is $4.19$. "I send a globe for four crowns," said the measurer, "and corners for nearly four more."

Euclid had been sitting in one of the corners for some time. Alice looked at him, and she thought of her question after the race. A disc is a globe with two directions. What is a globe with four, and what would the post ask for it?

## A list instead of a picture

Begin with what one can see. A globe with one direction is a rod: all places at most $1$ away from the middle, so its length is $2$, and it fills its crate completely. With two directions it is a disc, and the crate is a square. With three it is the globe on the table.

![Figure 1. The rod, the disc and the globe, each in its crate. The more directions, the more room is left over.](figs/01-en.svg)

| Directions | Room of the ball | Room of the crate | Share |
|---:|---:|---:|---:|
| 1 | 2 | 2 | 100 % |
| 2 | 3.14 | 4 | 78.5 % |
| 3 | 4.19 | 8 | 52.4 % |

Nobody at the table could draw a fourth direction, and Oliver saw in this the end of the matter. What one cannot draw, one cannot send by post. But the drawing was never used for the calculation. A place on the floor is a list of two numbers, a place in the hut is a list of three, and the squared distance from the middle is the sum of their squares. So we simply say what we mean. A place with four directions is a list $(a,b,c,d)$. The **ball** with radius $1$ consists of all lists with

$$a^2+b^2+c^2+d^2\le1$$

Its room is measured as always. (With one direction room means a length, and with two directions an area.) A little box has as many sides as there are directions, and its room is the product of all its sides. One fills the ball with such boxes, takes them smaller and smaller, and adds. And by Chapter 10 one may add in turns: first over some of the numbers, with the others held fast, and then over the others.

Now Oliver guessed. From $2$ to $3.14$ to $4.19$ it goes up by about one each time. So four directions have about $5.2$, and ten directions about eleven.

## Standing things on a disc

Alice looked for a way to the globe that does not need three directions at once. She put the globe over its shadow on the floor, a disc with the radius $1$. Take a spot of the disc at the distance $r$ from the middle. Over and under it there is a rod of wood. Its half length $h$ has $r^2+h^2=1$, so the rod is $2\sqrt{1-r^2}$ long.

![Figure 2. Left: the globe cut through the middle, with the rods over its floor. Right: the floor from above. All spots of one ring carry rods of the same length.](figs/02-en.svg)

The rod is itself a ball with one direction. Its radius is not $1$ but $\sqrt{1-r^2}$, because the spot has already used up $r^2$ of the $1$ that is allowed. The same works with more directions. Hold $a$ and $b$ fast, with $a^2+b^2=r^2$. Then the other two numbers of the list must satisfy

$$c^2+d^2\le1-r^2$$

So on each spot of the disc there stands a second disc, with the radius $\sqrt{1-r^2}$ and the area $\pi\,(1-r^2)$.

![Figure 3. The ball with four directions as a map. On each spot of the large disc stands a small disc, drawn here beside its spot and at one third of its size.](figs/03-en.svg)

All spots of one ring carry the same area, so we add in rings, with the factor $r$:

$$2\pi\int_0^1\pi\,(1-r^2)\,r\,dr=2\pi^2\left(\frac12-\frac14\right)=\frac{\pi^2}2\approx4.93$$

That was more than the globe, but more than a quarter of a crown was missing to Oliver's guess. He said that the post would round it up.

With five directions a globe stands on each spot. It has the radius $q=\sqrt{1-r^2}$, and a globe that is stretched by $q$ in all its three directions has $q\cdot q\cdot q$ times the room. That is the factor of the first day. With $n$ directions there stands on each spot a ball with $n-2$ directions, and it has $q^{n-2}$ times the room of the ball with radius $1$. Call this room $B_{n-2}$. Then

$$B_n=B_{n-2}\cdot2\pi\int_0^1(1-r^2)^{\frac{n-2}2}\,r\,dr$$

The sum on the right is easy because of the small $r$ from the rings. Without it the sum would be much harder. With it, one knows a function that has this slope, namely $-\frac1n(1-r^2)^{\frac n2}$. At $r=1$ this is $0$ and at $r=0$ it is $-\frac1n$, so the sum is $\frac1n$:

$$B_n=\frac{2\pi}n\cdot B_{n-2}$$

One goes two steps at a time. Try it with $n=3$: $\frac{2\pi}3\cdot2=\frac43\pi$, as it came out with tilt and turn. For five directions it is $\frac{2\pi}5\cdot\frac43\pi=\frac{8\pi^2}{15}\approx5.26$.

## The long list

Alice wrote down the numbers as far as the back of the sticker went. The odd ones come from $2$, the even ones from $\pi$.

| Directions | $2\pi/n$ | Ball | Crate | Share |
|---:|---:|---:|---:|---:|
| 4 | 1.57 | 4.93 | 16 | 30.8 % |
| 5 | 1.26 | 5.26 | 32 | 16.4 % |
| 6 | 1.05 | 5.17 | 64 | 8.1 % |
| 7 | 0.90 | 4.72 | 128 | 3.7 % |
| 8 | 0.79 | 4.06 | 256 | 1.6 % |
| 10 | 0.63 | 2.55 | 1024 | 0.25 % |
| 20 | 0.31 | 0.026 | 1 048 576 | 1 in 41 million |

Oliver checked the sixth line twice. He had expected eleven for ten directions, and it was not even three.

![Figure 4. The room of the ball with radius 1, for 1 to 12 directions. It is largest with five.](figs/04-en.svg)

The reason stands in the second column. As long as $n$ is at most $6$, the number $\frac{2\pi}n$ is larger than $1$, because $2\pi$ is about $6.28$. From $n=7$ on it is smaller than $1$. So up to six each ball has more room than the one two places before it, and from seven on it has less. This leaves only five and six for the largest place, and the table decides for five: $5.26$ against $5.17$. From $n=13$ on the number in the second column is even smaller than one half. Then each two new directions take away more than half of what is left, and the numbers go to $0$.

But this five depends on the unit. It belongs to boxes whose side is the radius. Take boxes whose side is half the radius. Then the ball with $n$ directions counts $2^n$ times as many boxes, which makes $168$ for five directions and already $331$ for six. If one counts in crates instead, one gets the last column, and that falls from the beginning.

![Figure 5. The share of the crate that the ball fills, for 1 to 10 directions.](figs/05-en.svg)

## Where the cat moved in

The second column proves that the share falls. Where is the empty room? The ball touches each wall. With $n$ directions the crate has $2n$ walls, all at the distance $1$ from the middle. The corners are something else. In a corner each of the numbers is $1$ or $-1$, so there are $2^n$ corners, and the squared distance from the middle is $1+1+\dots+1=n$. The corner lies $\sqrt n$ away. In the crate on the table that is $1.73$, and $8$ corners are soon full of straw. With ten directions there are $1024$ of them, each $3.16$ away from the middle, and the ball still reaches only as far as $1$. This is a help for the eye and not a proof.

![Figure 6. The distance from the middle to a wall and to a corner. The wall stays where it is, and the corner moves away.](figs/06-en.svg)

::: {.verse}
**Euclid in the Corners**

| The globe went in, the lid came down,
| The cat looked on without a frown.
| A globe leaves corners, eight in all,
| And each, he thought, is rather small.
|
| That night he dreamed of ten, not three:
| A thousand corners, all rent-free,
| With room for tail and room for chin,
| And hardly any globe therein.
|
| He woke. The crate had eight once more,
| And none as wide as those before.
| So on the lid he made his bed
| And kept the corners in his head.
:::

The ball itself has changed too. Peel it like an orange and take off a skin that is $\frac1{20}$ of the radius thick. What remains is a ball with the radius $0.95$, so its room is $0.95^n$ times the whole. With three directions the skin is $14$ per cent of the fruit. With a hundred directions $0.95^{100}$ is about $0.006$, and the skin is $99.4$ per cent.

![Figure 7. How much of a ball lies in its outer twentieth.](figs/07-en.svg)

Professor Abel was asked who needs such a fruit. He pointed to the book of the measurer. Each morning she reads ten sticks in the ice and writes down by how much each of them differs from the day before. That is one list with ten numbers. The rule "each number between $-1$ and $1$" lets in the whole crate. The rule "the squares together at most $1$" lets in only the ball. With two numbers the two rules mostly agree. With ten, if each list in the crate is equally likely, one list in $402$ that pass the first rule passes the second. Whoever has to judge lists with many numbers should know which rule he has, and should not trust the picture with two directions.

## The road so far

![Figure 8. From the rod in its crate to the ball with many directions, which is nearly all skin.](figs/08-en.svg)

The measurer lifted Euclid out of his corner, filled it with straw and nailed the lid on. Then she counted eight crowns into an envelope. Alice looked out at the heap of snow beside the door. A ball can be sent because it ends at its skin. The heap did not seem to end anywhere. It was high in the middle, became lower on all sides, and at some place one simply stopped calling it a heap. How much is in a thing that gets thinner and thinner and has no edge at all?

## The mathematical secret

> **The ball.** The ball with radius $1$ in $n$ directions consists of all lists $(x_1,\dots,x_n)$ of real numbers with $x_1^2+\dots+x_n^2\le1$. Let $\omega_n$ be its volume. Then $\omega_1=2$, $\omega_2=\pi$, and for all $n\ge3$
>
> $$\omega_n=\frac{2\pi}n\,\omega_{n-2}$$
>
> **The values.** They grow up to $\omega_5=\frac{8\pi^2}{15}\approx5.26$, then they fall, and they go to $0$.
>
> **Other radii.** The ball with radius $R$ has the volume $\omega_nR^n$. Therefore its outer part, between the radii $(1-e)R$ and $R$ with $0<e<1$, is the share $1-(1-e)^n$, and for large $n$ this is nearly everything.
>
> **The box.** The box with side $2$ round the ball with radius $1$ has the volume $2^n$, and its corners have the distance $\sqrt n$ from the middle.

How to read the signs: $n$ is the number of directions, which other books call the dimension, and $x_1$ to $x_n$ are the numbers of the list, called $a,b,c,d$ in the tale. The Greek letter $\omega$ is read omega, and $\omega_n$ is the number that was called $B_n$. The letter $e$ is here the thickness of the skin as a part of the radius. In the tale it was $\frac1{20}$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A ball is a rule for lists | The list $(a,b,c,d)$ | To calculate where nobody can draw |
| Stand things on a disc | Rods on the floor of the globe | From $n-2$ directions to $n$ |
| The factor $2\pi/n$ | The row that rises and falls | Larger than 1 up to $n=6$ |
| Corners | Euclid in the straw | The crate is mostly empty |
| The peel | An orange of skin | With many directions, nearly all lists of a ball are near its edge |

## Think about it

1. A list has ten numbers, and each of them is $\frac13$. Is it in the ball with radius $1$? And if each of them is $\frac14$?
2. The sister would like a globe with twice the radius. How many boxes of the old size does it fill, and what does the post charge for its crate?
3. Which share of a ball with ten directions is nearer to the middle than half the radius?

::: {.answers}
**Answers.** 1. Ten times $\frac19$ is $\frac{10}9$, and this is larger than $1$, so the first list is outside. Ten times $\frac1{16}$ is $\frac58$, so the second list is inside. Each number for itself looks small both times. 2. Stretching by $2$ in three directions gives $2^3=8$ times the room, so the globe fills $8\cdot4.19\approx33.5$ boxes. The crate is $4$ wide, and the post charges $64$ crowns. 3. The inner ball has the radius $\frac12$, so its share is $(\frac12)^{10}=\frac1{1024}$. That is less than one tenth of a per cent.
:::

## History notes

**A book that was refused twice.** Ludwig Schläfli was a school teacher in Thun for ten years. Because he spoke many languages, Steiner, Jacobi and Dirichlet took him with them to Rome in 1843 as an interpreter. Between 1850 and 1852 he wrote a long work about a geometry with $n$ directions, in which a list of values determines a point, and the plane and space are only the cases $2$ and $3$. The Austrian Academy of Sciences rejected it, and then the academy in Berlin. Parts of it were printed in journals. The whole work was published in 1901, after his death.

*Source: J. J. O'Connor and E. F. Robertson, "Ludwig Schläfli", MacTutor.*
