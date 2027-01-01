---
title: Paid Twice for One Place
form: 2
quote: "The second time round I met nobody but my own footprints, and they were going my way."
by: "Oliver, on the back of a bill"
---

On the second morning a bill lay on the table in the wooden hut. Oliver had got up early and had swept the snow from the round pond in front of the door, and he asked to be paid for $628$ square metres. The measurer of the ice put on her glasses. She knew this pond. From its middle to the shore it was $10$ metres in every direction, so it had $\pi\cdot10^2$ square metres, about $314$. She had even charged people for it.

"I used your own rule," said Oliver, a little hurt. "The one in the book for bent nets."

The book was fetched. The rule stood there, and Oliver had added up everything correctly. Yet the pond had paid twice. So either the rule was wrong, or there was a word in it that Oliver had not read. To find it, they had to go up to the rocks, where the cracks are bent, and learn the rule from the beginning.

## A net that is different at each spot

Up there the field between four flags had bent sides. The measurer had its rule in the book, and the book gave it the other way round than yesterday: it began with the two numbers $u$ and $v$ of the flags, and told how many metres $x$ to go to the east and how many metres $y$ to the north.

$$x=u^2-v^2,\qquad y=2uv$$

The field goes from $u=1$ to $u=2$ and from $v=0$ to $v=1$. On the paper it is a square with side $1$. On the ice its four corners are these:

| Corner | $u$ | $v$ | $x=u^2-v^2$ | $y=2uv$ |
|---|---:|---:|---:|---:|
| A | 1 | 0 | 1 | 0 |
| B | 2 | 0 | 4 | 0 |
| C | 2 | 1 | 3 | 4 |
| D | 1 | 1 | 0 | 2 |

The flags on the edges were not enough to see what happens inside. So Alice also drew the lines between them. A piece between two neighbouring lines of each kind is called a **mesh**, as in a fishing net.

![Figure 1. Sixteen equal small squares on the paper and the sixteen meshes that they become on the ice. The largest mesh, at C, is coloured.](figs/01-en.svg)

Yesterday each square of the paper had the same factor, whether it lay here or there. Today the mesh at C was large and the mesh at A was small, and Alice's one determinant was of no use. "Then we take the factor in the middle," Oliver proposed, "and hope that the rest evens out." But what is the factor in the middle, if each mesh is crooked?

## Almost a leaning box

Alice chose one place and stayed there, the middle with $u=\frac32$ and $v=\frac12$. On the ice this is the place $(2,\frac32)$. Now let only $u$ grow a little. How fast do $x$ and $y$ change here? This is what a partial derivative tells, which Chapter 4 cut out of a mountain: the slope in one direction while the other number waits. The same can be done for $v$.

| At the spot $(u,v)$ | When only $u$ grows | When only $v$ grows |
|---|---:|---:|
| $x$ changes at the rate | $2u$ | $-2v$ |
| $y$ changes at the rate | $2v$ | $2u$ |

In the middle these are the numbers $3$, $-1$, $1$, $3$. So a small step of length $s$ in the direction of $u$ moves the place on the ice by about $3s$ to the east and $s$ to the north. A small step in the direction of $v$ moves it by about $s$ to the west and $3s$ to the north. These two arrows are the sides of a leaning box, and the crooked mesh lies almost exactly on it.

![Figure 2. The mesh around the place (2, 3/2), made by a square with side 1/2, and the leaning box of the two arrows. The sides of the mesh are bent, those of the box are straight.](figs/02-en.svg)

A leaning box is yesterday's work. Its area is $s^2$ times the size of the determinant of the table. This table of slopes is the **Jacobian matrix** of Chapter 4, and its determinant is the **Jacobian determinant**:

$$\det\begin{pmatrix}2u&-2v\\2v&2u\end{pmatrix}=4u^2+4v^2$$

It is a number that one has to ask for anew at each spot. In the middle it is $9+1=10$. At A it is $4$, at B $16$, at C $20$ and at D $8$. So each spot has its own factor, and far out at C the ice is five times as generous as at A.

![Figure 3. The factor in the middle of each small square, on the paper. The darker the square, the more ice it stands for.](figs/03-en.svg)

## What happens to the mistakes

Oliver's proposal can now be tested. The factor in the middle is $10$, the square has the area $1$, so the field should have $10$ square metres. Alice went on. She cut the paper into $4$ squares, and then into $16$, took the factor in the middle of each, multiplied it by the area of the small square, and added.

![Figure 4. One box, four boxes, sixteen boxes over the same bent field. The gaps and the overlaps become thin.](figs/04-en.svg)

| Small squares | Sum of the boxes | True area | Missing |
|---:|---:|---:|---:|
| 1 | 10 | 10.667 | 0.667 |
| 4 | 10.5 | 10.667 | 0.167 |
| 16 | 10.625 | 10.667 | 0.042 |
| 100 | 10.66 | 10.667 | 0.007 |

Where does the true area come from? It can be found without any net, with the knife of Chapter 10: cut the bent field into thin strips from west to east. In the east the strip at the height $y$ ends at $4-\frac{y^2}{16}$, on the side with $u=2$. In the west it begins at $1-\frac{y^2}4$ as far up as D, and at $\frac{y^2}4-1$ above it. So the strips have the lengths $3+\frac{3y^2}{16}$ and $5-\frac{5y^2}{16}$, and

$$\int_0^2\Bigl(3+\frac{3y^2}{16}\Bigr)dy+\int_2^4\Bigl(5-\frac{5y^2}{16}\Bigr)dy=\frac{13}2+\frac{25}6$$

which is $\frac{32}3$, about $10.667$.

But why does the gap close? It is not enough that each mistake is small, because there are more and more of them. One has to compare the mistake with the mesh. Join the four corners of a mesh by straight lines. This four-sided figure has exactly the area of the leaning box. The mesh differs from it only by four thin sickles, one at each bent side. The sickle at a side with the number $u$ has the area $\frac13us^3$. On the outer side it is added, and on the inner side, where $u$ is smaller by $s$, it is taken away. What stays is $\frac13s^4$. The two sides with $v$ leave the same. So each mesh is larger than its box by $\frac23s^4$, wherever it lies. There are $\frac1{s^2}$ squares, so all mistakes together are

$$\frac1{s^2}\cdot\frac23s^4=\frac23s^2$$

With $s=\frac12$ this is $\frac23\cdot\frac14\approx0.167$, as in the table. If the side is halved, there are four times as many mistakes, but each of them is sixteen times smaller. That is why the sum of the mistakes goes to $0$.

For other nets the mistake has no formula as neat as this one. But if the four slopes of the net change without jumps, then near each spot the net looks like its leaning box, and the mistake is only a small share of the mesh, a share that shrinks to $0$ for all meshes at the same time. Small shares of all meshes together are a small share of the whole field. The careful proof of this is in the handbook that belongs to this volume, in Section 11.2, and we take it on trust here.

What remains is an integral. The sum of all factors, each times its little piece of paper, is the area on the ice. If something lies on the ice, for example snow, multiply by its depth at the place where the piece of paper lands. On the bent field the snow was $\frac y{10}$ metres deep, so nothing in the south and $40$ centimetres at C. With $y=2uv$ Alice got

$$\int_0^1\!\int_1^2\frac{2uv}{10}\cdot(4u^2+4v^2)\,du\,dv=1.8$$

that is $1.8$ cubic metres of snow. She had multiplied out first. This gives $\frac45$ of $u^3v+uv^3$. The integral of $u^3v$ is $\frac{15}4\cdot\frac12$, that of $uv^3$ is $\frac32\cdot\frac14$, together they are $\frac94$, and $\frac45$ of this is $1.8$. The bent sides gave her no trouble, because on the paper all limits are straight. This is the **change of variables theorem**, the rule of the book: go to the paper, take each depth at its place, and multiply by the size of the Jacobian determinant there.

## The bill

Now back to the pond. Oliver had used a net of rings and rays. It names a place by its distance $r$ from the middle and by the turn $t$ that one has made, and turns are measured by the length of the way on a circle with radius $1$, so once round is $2\pi$.

![Figure 5. A mesh of the net of rings. At the distance r a turn of t is a way of the length r times t. Here r is 8 metres, the step outwards 1 metre, and the turn 1/4.](figs/05-en.svg)

A mesh of this net is almost a box with two sides at right angles. One side is the step outwards. The other is the way along the ring, which is $r$ times the turn, because a ring with the radius $r$ is $r$ times as long as a ring with radius $1$. So here the factor is $r$. Once round the pond gives

$$\int_0^{2\pi}\!\!\int_0^{10}r\,dr\,dt=2\pi\cdot50\approx314$$

as it must be. But Oliver had gone round twice with his broom, and being an honest boy he had written what he had done: $t$ from $0$ to $4\pi$. That makes $4\pi\cdot50\approx628$.

"On the second round there was no snow," he admitted. "I thought that I was getting better at it."

::: {.verse}
**Once More Round the Pond**

| Once round the pond went broom and boy,
|     And every flake was gone.
| The second round was merely joy,
|     And still the broom went on.
|
| He wrote both rounds upon the bill,
|     Each round with equal pride.
| But just one pond, all round and still,
|     Lay on the ice outside.
:::

![Figure 6. On the paper the second round is a second rectangle. On the ice it falls on the same pond.](figs/06-en.svg)

On the paper the two rounds lie side by side. On the ice they lie on top of each other. The sum over the paper counts a place as often as the net meets it. And nothing in the determinant gives a warning: it is $r$, and it is larger than $0$ at each place outside the middle, on the first round as on the second. A determinant that is not $0$ promises that the net does not fold near this spot. It does not promise that the net never comes back. So the rule needs one more word, and there it was in the book, with a coffee stain on it: *once*. Each place inside the field must belong to exactly one pair of numbers.

Only inside? If one is strict, the single round is at fault too. The turn $0$ and the turn $2\pi$ are the same ray, so each place on this ray is met twice. And at the distance $0$ all turns fall on the one place in the middle, where the factor is $0$.

![Figure 7. Where the net of one round meets a place more than once: two sides of the paper fall on one ray, and a third side falls on the middle.](figs/07-en.svg)

But all these places come from the edge of the paper, and an edge weighs nothing. Cut off a strip along it, as narrow as you like. Inside the rest each place is met once, the rule holds there, and the strip that is missing has as little area as you like, on the paper and on the ice. So the net may meet places twice along its edge, and for a round pond this is fortunate, because no net of rings can avoid it.

One last thing stood in the book in small letters: take the size of the determinant and not its sign. If $u$ and $v$ change their names, the net is the same, seen from behind, and the determinant gets a minus sign. The ice does not become less than nothing by this. Oliver drew a line through $628$ and wrote $314$.

## The road so far

![Figure 8. How the rule was found, and the two places at which it must be watched.](figs/08-en.svg)

The measurer paid. Then she laid the bill beside the picture of the rings and looked at the two for some time. The boxes had stuck out at the edge of her glacier. Alice's net from the rocks would not fit it either. But this net had no corner that stuck out anywhere. What else can one measure with rings, apart from the floor itself?

## The mathematical secret

> **Change of variables.** Let $D$ be a bounded region of the plane together with its edge, and let $\Phi$ be a map from $D$ to the plane with continuous partial derivatives, also at the edge. Inside $D$ let $\Phi$ meet no place twice, and let its Jacobian determinant not be $0$ there. Let the edge of $D$ have area $0$. Then for each continuous function $f$ on $\Phi(D)$
>
> $$\begin{gathered}\iint_{\Phi(D)}f(x,y)\,dx\,dy\\=\iint_Df(\Phi(u,v))\,\lvert\det J_\Phi(u,v)\rvert\,du\,dv\end{gathered}$$
>
> where, for $\Phi(u,v)=(x,y)$,
>
> $$\det J_\Phi=\det\begin{pmatrix}\dfrac{\partial x}{\partial u}&\dfrac{\partial x}{\partial v}\\[2ex]\dfrac{\partial y}{\partial u}&\dfrac{\partial y}{\partial v}\end{pmatrix}$$
>
> With $f=1$ it gives the area of $\Phi(D)$. The same holds in $\mathbb R^n$.

How to read the signs: $\Phi$, the Greek letter Phi, is the net. It takes a point $(u,v)$ of the paper to its place $(x,y)$ on the ice. Here $D$ is the paper with its edge, and $\Phi(D)$ is the field. The sign $\frac{\partial x}{\partial u}$ is the partial derivative: how fast $x$ changes when only $u$ grows. On the left side one walks over the ice, and on the right side over the paper. Many books write $\dfrac{\partial(x,y)}{\partial(u,v)}$ for the Jacobian determinant.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Factor at a spot | The large mesh at C and the small one at A | Know how much ice a piece of paper stands for |
| Jacobian determinant | The leaning box under the crooked mesh | Calculate the factor from four slopes |
| Sum of the mistakes | Four times as many, sixteen times smaller | See why boxes are enough |
| Once | Oliver's second round | Do not count a place twice |
| Edge | The seam of the rings and their middle | Allow nets that close up |
| Size of the determinant | The net seen from behind | Keep areas from becoming negative |

## Think about it

1. In one direction, take the rule $x=u^2$ for $u$ from $-1$ to $1$. The factor is the size of the slope, $\lvert2u\rvert$. What does the sum over the paper give, how long is the piece of ice, and what went wrong?
2. In the net $x=u^2-v^2$, $y=2uv$, what does the factor $4u^2+4v^2$ do at $u=v=0$? Which points on the paper land on the same place of the ice? Why did this do no harm in our field?
3. Oliver sweeps the pond once, but only the part that is more than $5$ metres from the middle. What is the fair bill?

::: {.answers}
**Answers.** 1. The sum is $\int_{-1}^1\lvert2u\rvert\,du=2$, but $x$ only goes from $0$ to $1$, so the length is $1$. The places between $0$ and $1$ are met twice, by $u$ and by $-u$. 2. It is $0$ there. The points $(u,v)$ and $(-u,-v)$ land on the same place, for example $(1,0)$ and $(-1,0)$ on $(1,0)$. No other points do: one can check that $u^2+v^2=\sqrt{x^2+y^2}$, so the place tells us $u^2$ and $v^2$, and only the signs are open. Since $uv=\frac y2$ is known too, either both signs change or none. Our field had only $u$ from $1$ to $2$, so of each such pair it holds at most one. 3. The distance goes from $5$ to $10$, so the integral is $2\pi\cdot\frac{100-25}2=75\pi$, about $236$ square metres. One can also take the small pond from the large one: $100\pi-25\pi$.
:::

## History notes

**A name that is shorter.** Carl Jacobi published a long paper on these determinants in 1841 and called them functional determinants. He was not the first to meet them: one is in a paper of Cauchy from 1815. In 1852 James Joseph Sylvester used the word Jacobian, and a year later he explained it: "the differential determinant, so called by Jacobi, but which for greater brevity I call the Jacobian." Brevity won, and today the word stands for the determinant in some books and for the whole table of slopes in others.

*Source: MacTutor, "Carl Gustav Jacob Jacobi"; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (J)", MacTutor.*

**The traveller who was robbed.** Mikhail Ostrogradski travelled to Paris in 1822 to study mathematics. He had little money, and on the way he was robbed. The historian Victor Katz found that he was the first to state the change of variables theorem for any number of directions, and that he gave the first proof for double integrals which works with infinitely small pieces. Later other mathematicians repeated these results and did not name him.

*Source: J. J. O'Connor and E. F. Robertson, "Mikhail Vasilevich Ostrogradski", MacTutor.*
