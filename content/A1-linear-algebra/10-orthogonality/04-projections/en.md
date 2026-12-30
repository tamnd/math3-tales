---
title: The Shadow of the Tower
form: 2
quote: "I may not leave the clock, and the soup may not leave the road. Between us there are nettles and a boy."
by: "The keeper of the clock tower"
---

The keeper of the clock tower may not leave his clock, and so his soup has to go to him. It travels along the old road on the baker's cart, in a blue pot with a cloth round it. The road is straight and does not pass the tower. At some place of the road the cart stops, and from there somebody must carry the pot across the field.

The field is full of nettles. This week the somebody was Oliver, who had grown out of his long trousers in March.

So for once he was in favour of measuring first. There are stones along the road, with numbers on them, and at which one should the cart stop, so that his knees meet as few nettles as possible? Oliver paid for the first answers himself. On Monday he started from stone $1$, on Tuesday from stone $3$, and on Wednesday from stone $2$. Alice walked behind him with a beanpole and measured each way. All lengths in this tale are in beanpoles, because that is what she had.

| The cart stops at | The way through the nettles | The knees |
|---|---:|---|
| stone 1 | 2.83 | bad |
| stone 2 | 1 | could be worse |
| stone 3 | 2 | bad on both sides |

![Figure 1. The old road with its stones, the tower, and three ways through the nettles.](figs/01-en.svg)

"Stone two," said Oliver, and he painted a small pot on it. But the road does not consist of stones. There are places before stone $2$ and behind it, and at every one of them a cart can stop. Nobody can try them all.

## A shadow for each hour

Alice then thought of asking the tower itself. When the sun shines, the tower lays its shadow over the field and across the road, as if it were pointing at something. She sat down on the wall of the bridge with the cat Euclid and looked where it pointed.

It pointed everywhere. In the morning the shadow crossed the road at stone $3$, at noon at stone $2$, and in the afternoon at stone $1$. A shadow tells you where the sun is. It does not care about soup.

![Figure 2. The shadow of the tower at four hours. Only once a day does it lie square across the road. North is at the bottom of this map.](figs/02-en.svg)

Yet between the morning and noon there was one moment when the shadow lay square across the road. It crossed a little way beyond stone $2$, at a place with no number. Alice put a white pebble there. She had a suspicion about this place, and three things to find out: where it is exactly, whether it is the nearest one, and why.

## Where the pebble lies

On the map of Alice the road starts at $(0,0)$ and runs in the direction $\mathbf a=(2,1)$. Stone $1$ stands at $(2,1)$, stone $2$ at $(4,2)$, and every place on the road is $c\,\mathbf a$ for some number $c$. The tower stands at $\mathbf b=(4,3)$. We look for the number $c$ of the pebble.

One thing is known about it: the way from there to the tower, $\mathbf b-c\,\mathbf a$, is square to the road. So its product with $\mathbf a$ is $0$, and this condition finds $c$ at once:

$$\langle\mathbf a,\ \mathbf b-c\,\mathbf a\rangle=0\qquad\Longrightarrow\qquad c=\frac{\langle\mathbf a,\mathbf b\rangle}{\langle\mathbf a,\mathbf a\rangle}=\frac{2\cdot4+1\cdot3}{2\cdot2+1\cdot1}=\frac{11}{5}=2.2$$

The pebble lies at $2.2\cdot(2,1)=(4.4,\ 2.2)$. From there the way to the tower is $(4,3)-(4.4,\ 2.2)=(-0.4,\ 0.8)$, and its product with the road is $-0.8+0.8=0$, as it should be. It is $\sqrt{0.8}\approx0.89$ beanpoles long, so stone $2$ was close, but not the best.

![Figure 3. The tower is a part along the road and a part square to the road. The foot of the square part is the pebble.](figs/03-en.svg)

The place $\mathbf p=c\,\mathbf a$ is called the **orthogonal projection** of $\mathbf b$ on the road. "Projection" is the word for a thrown shadow, and "orthogonal" says which light is meant: the one that comes square to the road. For the light of the afternoon the formula would be wrong. The rest of the way, $\mathbf e=\mathbf b-\mathbf p$, is called the **error**, although nobody has made a mistake.

## Why no place is nearer

Now let the cart stop at some other place, for example at stone $3$. Tower, pebble and stone $3$ make a triangle with its right angle at the pebble. The way through the nettles is its longest side, and Pythagoras splits the square of it into two parts. One part, $0.8$, is the square of the way from pebble to tower. The other part is the square of the piece of road between pebble and stone, here $3.2$. The way itself is $2$ long, and $2^2=4=0.8+3.2$. All numbers in the next table are squares of lengths.

| Stop at | Square of the way | Square from pebble to tower | Square from pebble to stop |
|---|---:|---:|---:|
| stone 1 | 8 | 0.8 | 7.2 |
| stone 2 | 1 | 0.8 | 0.2 |
| the pebble | 0.8 | 0.8 | 0 |
| stone 3 | 4 | 0.8 | 3.2 |

![Figure 4. From stone 3 the square of the way is the square from the pebble and the square of the piece of road together.](figs/04-en.svg)

In every row the $0.8$ is there. You can never get rid of it, and the second part is a square, which is never less than $0$. It is $0$ only at the pebble. So the pebble is the nearest place of the whole road, among all the places that nobody has tried, and there is no second one that is just as near.

::: {.verse}
**Advice for Bare Knees**

| Don't cross the field on any slant:
| Each extra step's a stinging plant.
| Go down the road and stop just where
| The path and road are standing square.
| You'll find no shorter way than this,
| And many nettles you will miss.
| And if your knees should burn and smart,
| Then blame the place you stopped the cart.
:::

## A machine for shadows

On Thursday the keeper wanted his soup in the garden, and on Friday on the roof of the henhouse. Must one start again for each place? Alice asked for the shadows of the two arrows $(1,0)$ and $(0,1)$ only. They are $\tfrac25(2,1)$ and $\tfrac15(2,1)$. Every place is a mixture of these two arrows, and products are linear, so its shadow is the same mixture of the two shadows. She wrote them as the columns of a matrix:

$$P=\frac15\begin{pmatrix}4&2\\2&1\end{pmatrix},\qquad P\begin{pmatrix}4\\3\end{pmatrix}=\begin{pmatrix}4.4\\2.2\end{pmatrix}$$

What happens if we put the pebble into $P$? It lies on the road already, and the nearest place to it is itself. A second time changes nothing: $P^2=P$.

The matrix is also symmetric: the two numbers beside the diagonal are equal, so $P^{\mathsf T}=P$. This is the mark of the square light. Each of the two numbers is the product of the two shadows with each other, $\langle\tfrac25\mathbf a,\tfrac15\mathbf a\rangle=\tfrac25\cdot\tfrac15\cdot\langle\mathbf a,\mathbf a\rangle$, and with $\langle\mathbf a,\mathbf a\rangle=5$ this is $\tfrac25$. A product does not mind which of the two comes first, so both places get the same number.

Why the product of the shadows? The number in the first row, on the right, is the first number of the shadow of $(0,1)$, and that is the product of $(1,0)$ with this shadow. Now $(1,0)$ is its own shadow and a rest. The rest is square to the road and adds nothing, so its shadow does as well as $(1,0)$ itself.

The noon light falls straight down the map until it meets the road. The first number stays, and on the road the second number is always half of the first. So this light takes $(x,y)$ to $(x,\tfrac x2)$. Its matrix has the rows $(1,0)$ and $(\tfrac12,0)$. A second time changes nothing there either, but it is not symmetric, and its place, stone $2$, is not the nearest.

There is one thing that $P$ cannot do. The cat had meanwhile sat down behind the tower, at $(3.4,\ 4.2)$. His shadow is $(4.4,\ 2.2)$, the same as that of the tower. From the pebble alone nobody can say whether a tower or a cat has thrown it, and so $P$ has no inverse, no matrix that could undo it. What it forgets is the part square to the road. This is the splitting of the fly from the library: $P\mathbf b$ is the part in the world $W$, and $\mathbf b-P\mathbf b$ is the part in $W^\perp$.

![Figure 5. The tower and the cat have the same shadow. The shadow does not know who made it.](figs/05-en.svg)

## The cat and the sparrow

Behind the tower somebody is building a shed. So far it has two beams, which start from one corner in the directions $\mathbf a_1=(1,1,0)$ and $\mathbf a_2=(0,1,1)$, and a large cloth over them instead of a roof. Above it, on the end of a wire, sat a sparrow at $\mathbf b=(2,2,3)$. Euclid went up on the cloth and sat down at the place from which a sparrow is nearest. How did he find it?

Oliver suggested taking the shadow of the sparrow on each beam and adding the two. On the first beam he found $\tfrac42\mathbf a_1$, on the second $\tfrac52\mathbf a_2$. Together that is $(2,\ 4.5,\ 2.5)$, which is $2.55$ beanpoles from the sparrow. The cat was sitting somewhere else, and nearer. The two beams do not stand at a right angle. Part of the way along one is also a way along the other, and Oliver had counted this part twice, as the leaning rulers did at the pond.

The condition itself is as good as before. The error must be square to the whole cloth, and we know from the pencil that two tests are enough, one for each beam. The place is $\mathbf p=x_1\mathbf a_1+x_2\mathbf a_2$, and the tests are $\langle\mathbf a_1,\mathbf b-\mathbf p\rangle=0$ and $\langle\mathbf a_2,\mathbf b-\mathbf p\rangle=0$. Take the first test. The product of $\mathbf a_1$ with the sparrow is $4$, with itself $2$, and with $\mathbf a_2$ it is $1$. So the test says $4-2x_1-1x_2=0$. The second test goes in the same way, with $5$ for the sparrow, and together they are

$$2x_1+x_2=4,\qquad x_1+2x_2=5$$

These are called the **normal equations**, and "normal" here means square. The $1$ in each of them is the product of the two beams, the thing that Oliver had left out. The first equation gives $x_2=4-2x_1$. Put this into the second, and $8-3x_1=5$ is left. So $x_1=1$ and $x_2=2$, the place is $(1,3,2)$, and the error is $(1,-1,1)$, square to both beams and $\sqrt3\approx1.73$ long. There sat the cat.

![Figure 6. The sparrow above the cloth, and the nearest place on it. The error is square to both beams.](figs/06-en.svg)

![Figure 7. The cloth, looked at squarely from the side of the sparrow. The two shadows on the beams, added, go too far.](figs/07-en.svg)

Why is it the nearest place? For the same reason as the pebble: from any other place of the cloth, the square of the way is $3$ and something more. There is only one nearest place. If neither beam is a multiple of the other, the beams are independent, and then only one mixture of them reaches it (Chapter 5). So the two equations have exactly one solution. If both beams ran along one line, they would carry no roof, but only a clothes line.

For a shed with many beams one puts the beams into a matrix $A$, one in each column. Then $A^{\mathsf T}\mathbf b$ is the list of the products with the sparrow, here $4$ and $5$, and $A^{\mathsf T}A$ is the table of the products of the beams with each other, here with the rows $(2,1)$ and $(1,2)$. The two equations become one, and it can be solved with an inverse matrix, the one that undoes another (Chapter 3):

$$A^{\mathsf T}A\,\hat{\mathbf x}=A^{\mathsf T}\mathbf b,\qquad\hat{\mathbf x}=(A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf b,\qquad\mathbf p=A\hat{\mathbf x}=A(A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf b$$

Everything that stands before $\mathbf b$ at the end is the machine $P$ for this cloth. If the beams had length $1$ and stood at right angles, $A^{\mathsf T}A$ would be the identity matrix, and only $AA^{\mathsf T}$ would be left of it.

## The road so far

![Figure 8. From three stones to the nearest place in any world.](figs/08-en.svg)

The cart stops at the white pebble now. The soup arrives hotter than before, and the knees of Oliver are getting better, although he shows them to everybody who asks. The keeper sent his thanks and two spoons.

What did all this need? A right angle and a few products, and nobody had to try one place after another. The same condition finds the nearest place on a road, on a roof, or in a world of a hundred dimensions, and in the next chapter it will find the best answer when no answer is right. Only the equations were a nuisance, and they came from the beams that lean towards each other. On beams at a right angle, Oliver could simply have added his shadows. Can one straighten slanted beams, without losing the roof?

## The mathematical secret

> **On a line** through $\mathbf 0$ in the direction $\mathbf a\ne\mathbf 0$, the projection of $\mathbf b$ is
>
> $$\mathbf p=\frac{\langle\mathbf a,\mathbf b\rangle}{\langle\mathbf a,\mathbf a\rangle}\,\mathbf a$$
>
> **On a subspace $W$**, the projection is the $\mathbf p$ in $W$ with $\mathbf b-\mathbf p$ in $W^\perp$. For every $\mathbf w$ in $W$
>
> $$\|\mathbf b-\mathbf w\|^2=\|\mathbf b-\mathbf p\|^2+\|\mathbf p-\mathbf w\|^2,$$
>
> so $\mathbf p$ is the one nearest place.
>
> **Normal equations:** if the independent columns of $A$ span $W$, then $\mathbf p=A\hat{\mathbf x}$ with $A^{\mathsf T}A\,\hat{\mathbf x}=A^{\mathsf T}\mathbf b$.
>
> **The matrix** $P=A(A^{\mathsf T}A)^{-1}A^{\mathsf T}$ gives $\mathbf p=P\mathbf b$. It has $P^2=P$ and $P^{\mathsf T}=P$. For orthonormal columns $Q$ it is only $P=QQ^{\mathsf T}$.

The columns of $A$ are the beams, so $A^{\mathsf T}A$ is the table of their products with each other, and $A^{\mathsf T}\mathbf b$ is the list of their products with the sparrow. The small $-1$ means the inverse, the matrix that undoes $A^{\mathsf T}A$ (Chapter 3). It exists because the normal equations have exactly one solution when the columns are independent. The hat on $\hat{\mathbf x}$ says "the best numbers that we can get". They need not hit $\mathbf b$ itself.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Projection on a line | The white pebble on the road | Find the nearest place with one division |
| Error | The way through the nettles, square to the road | See how far one stays away |
| Nearest place | A triangle with its right angle at the pebble | Know that no other place is better |
| $P^2=P$ | The pebble is its own shadow | Recognise a projection |
| No inverse | A tower and a cat with one shadow | Know what is lost |
| Normal equations | The cat on the cloth, with the error square to all of it | Find the nearest place in a larger world |

## Think about it

1. Find the projection of $(1,2,6)$ on the line in the direction $(1,1,1)$, and check that the error is square to the line.
2. A place already lies in $W$. What is its projection on $W$? And what is the projection of an arrow that is square to all of $W$?
3. Two beams stand at a right angle, in the directions $(1,1)$ and $(1,-1)$. Is it right now to add the shadows of $(3,1)$ on both? Try it.

::: {.answers}
**Answers.** 1. The products are $9$ and $3$, so $c=3$ and the projection is $(3,3,3)$. The error $(-2,-1,3)$ has the product $-2-1+3=0$. 2. A place in $W$ is its own projection. An arrow that is square to all of $W$ has the projection $\mathbf 0$. 3. Yes. The shadows are $2\cdot(1,1)$ and $1\cdot(1,-1)$, and together they give $(3,1)$ again. The two beams span the whole plane, so the nearest place is the place itself.
:::

## History notes

**Shadow after shadow.** In 1937 the Polish mathematician Stefan Kaczmarz printed a method for large systems of equations. All the places that satisfy one equation make a line or a plane, or something like it in more dimensions. Start anywhere, and project on the first of these, then on the second, and so on, again and again, and you come closer to the solution. Methods of this kind have been useful in modern imaging, where a picture is computed from many measurements. Kaczmarz himself did not see this. In September 1939 he left Lwów by train as a soldier, sent his wife a postcard from the town of Nisko the next evening, and nothing more was heard from him. He was a tall, quiet man who loved to walk in the mountains.

*Source: J. J. O'Connor and E. F. Robertson, "Stefan Marian Kaczmarz", MacTutor, University of St Andrews.*

**A word for a shadow.** In 1932 the American mathematician Marshall Stone wrote a book about linear transformations in spaces of infinitely many dimensions. For transformations that do nothing new the second time he needed an English word. Hilbert and his followers said "Einzeltransformation", and Stone found no graceful translation of it. He took "projection" instead. So the word for a shadow on a wall also serves in spaces where there are no walls and no sun, and it still means that a second shadow changes nothing.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter P, MacTutor, University of St Andrews.*
