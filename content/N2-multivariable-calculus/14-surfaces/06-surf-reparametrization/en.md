---
title: Another Tailor, the Same Tent
form: 2
quote: "My tape is right. It is the tent that changes its size whenever she measures it."
by: "The second tailor, at breakfast"
---

At breakfast two books lay on the table, and hardly any number in them was the same.

One was Nell's. The other belonged to the tailor who had come in the night. Both spoke about the same round tent, and both had a line for the patch, the place $2$ metres east and $2$ metres north of the mast. In Nell's book the pole there is $3$ metres long. In his book it is $8.49$ metres long. He looked at Nell's pole and asked whether it was for olives.

Now Nell had paid for $64.1$ square metres of cloth because of such poles, and the feast was to begin at noon. So the two books had to be read side by side.

The tailor does not use squares. His blue threads run as rings round the mast, and his orange ones run straight down from the top. He names a place by its distance $s$ from the mast, measured on the grass, and by the turn $t$, counted from east. That was the second way to name a place in Chapter 11. In his book the place has the coordinates

$$\tilde{\mathbf r}(s,t)=\bigl(s\cos t,\ s\sin t,\ 4.5-\tfrac12s^2\bigr).$$

The little wave over the $\mathbf r$ says "his book" and nothing more. The patch has the address $s=\sqrt8\approx2.83$ and $t=\frac\pi4$, which is $45°$. Each of his two threads has a velocity, and the cross product of the two is $s$ times $(s\cos t,s\sin t,1)$. At the patch this is $2.83$ times $(2,2,1)$.

![Figure 1. The same tent in two books. On the left Nell's threads, on the right the tailor's. At the patch his pole points the same way as hers and is 2.83 times as long. Both poles are drawn at a third of their length.](figs/01-en.svg)

So his pole stands in the same line as Nell's. That had to be so, because both are square to the same cloth at the same place. Only the length is different.

## Who counts in larger steps

Alice wanted to start with a book that is almost like Nell's. Suppose somebody is lazy and counts eastward only every second blue thread. Then his $1$ is Nell's $2$, and the patch has the address $(1,2)$ with him. If his first number grows by one, he goes two metres east, not one. So his first arrow is twice as long as hers, $(2,0,-4)$, and his pole at the patch is $(4,4,2)$, with the length $6$.

Is there twice as much cloth, then? No. On his arrows lies a board over $2$ square metres of grass, and on Nell's a board over $1$. He has twice the cloth for twice the ground. The length of a pole alone says little. One has to ask over how much ground its board stands.

| Book | Length of the pole at the patch | Ground under its board, in m² | Length divided by ground |
|---|---:|---:|---:|
| Nell | $3$ | $1$ | $3$ |
| every second blue thread | $6$ | $2$ | $3$ |
| the tailor | $8.49$ | $2.83$ | $3$ |

The tailor's ground in the last line is not a square with Nell's sides. If $s$ grows by one, he walks one metre away from the mast. If the turn $t$ grows by one (a full turn is $2\pi$), he walks along the ring, and the ring at the patch is $2.83$ metres away from the mast, so the step is $2.83$ metres long. Seen from above, his two arrows make a rectangle with the sides $1$ and $2.83$.

![Figure 2. The three pieces of ground that belong to the patch, seen from above, all at the same scale. Each has the patch as its corner and the two arrows of the book as its sides.](figs/02-en.svg)

Does this fit for every book and at every place? One step in another book is always a mixture of steps in Nell's book. Say his first arrow is $a\,\mathbf r_u+b\,\mathbf r_v$ and his second one $c\,\mathbf r_u+d\,\mathbf r_v$. That is the chain rule of Chapter 5: $a$ and $b$ say how fast Nell's two numbers grow while his first number grows. Now multiply the two arrows with the cross. A cross product of sums can be multiplied out piece by piece, like brackets; only the order of the two arrows must be kept. An arrow with itself makes a flat board without area, so $\mathbf r_u\times\mathbf r_u$ and $\mathbf r_v\times\mathbf r_v$ are zero. Two products are left, and the order of the second one is the wrong way round, which gives a minus:

$$\tilde{\mathbf r}_s\times\tilde{\mathbf r}_t=(ad-bc)\,(\mathbf r_u\times\mathbf r_v).$$

At the patch $a$ and $b$ are both about $0.71$, and $c=-2$ and $d=2$. So $ad-bc=0.71\cdot2+0.71\cdot2$, which is $2.83$ before rounding. This is the number that we met in Chapter 11, the **Jacobian determinant** of the change from his numbers to hers. Its size is the ground under his board, counted in Nell's squares. Such a change of numbers on one and the same surface is called a **reparametrization**, or in plain words: another book for the same tent.

## Three rings in two books

Now the whole bill. On Wednesday Nell cut the ground into three rings. In the tailor's book the flat cloth is a rectangle, $3$ long and one full turn wide, and each ring is a strip of this rectangle. All three strips are equally large, $1\cdot2\pi\approx6.28$.

![Figure 3. On the left the tailor's flat cloth with the three strips, on the right the ground. The three coloured pieces are equal on his cloth and grow on the ground with the distance from the mast.](figs/03-en.svg)

With the poles from the middle of each ring the two books say this:

| Ring | Nell: ground times pole | The tailor: strip times pole | Cloth, in m² |
|---|---:|---:|---:|
| $0$ to $1$ | $3.14\cdot1.118$ | $6.28\cdot0.559$ | $3.51$ |
| $1$ to $2$ | $9.42\cdot1.803$ | $6.28\cdot2.704$ | $16.99$ |
| $2$ to $3$ | $15.71\cdot2.693$ | $6.28\cdot6.731$ | $42.29$ |

![Figure 4. Each ring as two rectangles: the base is the flat cloth, the height is the pole. Side by side the rectangles look different, and they have the same area.](figs/04-en.svg)

The inner ring is the strange one. There his pole is shorter than Nell's, because near the mast a whole turn leads over very little grass. In the outer rings it is longer, and only at the distance $1$ from the mast are the two equal. Where his strip is too large, the pole is too short by the same factor.

With finer and finer rings both sums become integrals, and the theorem of Chapter 11 on the change of variables says that the two integrals are equal: the factor $|ad-bc|$ in his pole is just the one that the theorem asks for. So both tailors get $64.1$. The same holds for the water in a wet sail, because the wetness belongs to the place and is the same number in both books.

::: {.verse}
**Two Books**

| One tailor counts the squares of grass,
| The other rings and rays;
| They greet each other when they pass
| And go their separate ways.
|
| Each adds his column, line by line,
| Until the work is done.
| "Show me your answer!" "Here is mine!"
| Both: sixty-four point one.
:::

## A hundred and fifty labels

Half of the three hundred labels were still to be sewn on, and Oliver was to do it by the tailor's book. Soup had fallen on it, so he first made a clean copy. He thought that the turn sounded better than the distance, and he wrote it in front. Then he sewed. At eleven o'clock Alice looked for the labels OUT on the round tent and found all hundred and fifty of them inside.

The numbers in his copy were all right. But the cross product depends on the order. If the fingers of the right hand curl from the thread that runs down to the ring, the thumb points out of the tent. In his copy the ring came first, so they had to curl the other way, and the thumb pointed into the tent. In the formula $a$ and $b$ change places with $c$ and $d$, and $ad-bc$ becomes $-2.83$.

![Figure 5. The tailor's two threads at the patch. If the distance comes first, the pole stands outside. If the turn comes first, it stands inside, and it is just as long. The numbers 1 and 2 say which arrow is the first and which the second.](figs/05-en.svg)

For the area this does not matter, for it asks only for the length. For the rain it does. With the tailor's own poles the rain $(0,0,-1)$ gives $-s$ at each place, and over his rectangle the sum is $-9\pi\approx-28.27$ litres per minute, as on Friday. With Oliver's copy it is $+28.27$. Both numbers tell of the same rain. Plus means: towards the side with the labels. And now the labels are inside.

Why were all labels wrong, and not every second one? Because the determinant cannot turn round on the way. It changes without a jump, and to get from plus to minus it would have to be $0$ somewhere. There the pole would have no length, and a good book has no such place away from the edge of its flat cloth. So if a tent is in one piece, the poles of two good books point to the same side at every place, or to opposite sides at every place.

## Bad places

On its edge even a good book may have a bad place. At the top of the tent $s=0$, and the tailor's pole has the length $0$, although the cloth lies there quite smoothly. That does no harm to the sum: one point has no area.

Worse is the half ball of radius $2$, if one describes it by its height over the disc. Near the edge the cloth stands almost upright, and the poles there grow beyond every number. So one takes a disc with the smaller radius $b$ and lets $b$ come closer to $2$:

| Disc with radius $b$ | $1$ | $1.9$ | $1.99$ | $1.999$ |
|---|---:|---:|---:|---:|
| Length of the pole at its edge | $1.2$ | $3.2$ | $10.0$ | $31.6$ |
| Cloth over the disc, in m² | $3.37$ | $17.29$ | $22.62$ | $24.34$ |

The last line comes from Wednesday, when a slice of the ball needed $2\pi\cdot2$ times its height. The cloth over the disc reaches from the height $\sqrt{4-b^2}$ up to the height $2$, so it is $4\pi(2-\sqrt{4-b^2})$. This approaches $8\pi\approx25.13$, half of the ball that we know. The book gives the right answer, but only as a limit.

![Figure 6. The half ball cut through the middle, over strips of ground that are all equally wide. Each pole is drawn at a third of its length. The last one belongs to the radius 1.9, and at 2 there is none.](figs/06-en.svg)

The merchant had listened to all this and now offered a third book. It was the tailor's, only that the turn ran from $0$ to $4\pi$. Every pole was right, every place was on the tent, and the cloth came to about $128.3$ square metres. Nell showed him the door of the tent, twice. A book may name a place twice only where the double places have no area, as on the line where a full turn closes.

## The road so far

![Figure 7. From two books to a third one, which counts the tent twice.](figs/07-en.svg)

At noon the tent was full, and nobody at the tables asked for the address of his chair. The two tailors sat side by side. They had agreed that the distance comes first and that OUT is outside.

Oliver washed three hundred plates that evening. He had tried to number them in another way, and there were still three hundred. On Sunday the meadow was empty. Orange peel lay in the grass, a strip of paper, and an empty window frame through which the wind blew. How much of this week can one find again with such things?

## The mathematical secret

> **Reparametrization.** Let $\mathbf r$ on $D$ be a regular surface, and let $u=u(s,t)$, $v=v(s,t)$ carry a region $\tilde D$ onto $D$, one to one, without jumps in the derivatives and with $u_sv_t-v_su_t\ne0$. Then $\tilde{\mathbf r}(s,t)=\mathbf r(u(s,t),v(s,t))$ is the same surface with other parameters, and
>
> $$\tilde{\mathbf r}_s\times\tilde{\mathbf r}_t=(u_sv_t-v_su_t)\,(\mathbf r_u\times\mathbf r_v).$$
>
> **Area and surface integrals** are the same in both books: $\ \iint_{\tilde D}f\,\lVert\tilde{\mathbf r}_s\times\tilde{\mathbf r}_t\rVert\,ds\,dt=\iint_Df\,\lVert\mathbf r_u\times\mathbf r_v\rVert\,du\,dv$.
>
> **Flux.** If $\tilde D$ is in one piece, the determinant has one sign. With plus the flux is the same, with minus it has the opposite sign.
>
> **Tangent plane.** Both books give the same tangent plane at each place, and the same two unit normals $\pm\mathbf n$.

$u_s$, $v_s$, $u_t$, $v_t$ are the numbers $a$, $b$, $c$, $d$ of the story. On a set without area, such as the edge of $\tilde D$, the map may be not one to one or the determinant may be $0$. The theorem on the change of variables comes from Chapter 11. One thing we take on trust: near a good place any two regular books that name each place once are joined by such a change of numbers. The reason is the inverse function theorem of Chapter 8.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Another book | Squares, or rings and rays | Choose the threads that fit the shape |
| $ad-bc$ | The ground under his board | Compare two poles at one place |
| Same area | Two rectangles for one ring | Trust the bill |
| The sign | Labels on the inside | See whether two books have the same outside |
| A bad place | The top, the edge, the second round | Know when to look twice |

## Think about it

1. A round wall has the radius $2$ and the height $2$. Nell counts the turn so that a full turn is $2\pi$, and her poles are all $2$ long. Another tailor counts the turn in degrees, from $0$ to $360$. How long are his poles, and what area does he find?
2. Somebody uses the tailor's book but counts the turn clockwise. On which side do his poles stand? And if he also writes the turn before the distance?
3. A flat cloth of one square metre lies on the grass. Somebody gives the address $(s,t)$ the place $(s^2,t,0)$, with $s$ from $-1$ to $1$ and $t$ from $0$ to $1$. What area does he find, and what flux for the rain $(0,0,-1)$? Which conditions are missing?

::: {.answers}
**Answers.** 1. One degree is $\frac{2\pi}{360}$ of her unit, so his arrow along the ring and his pole are shorter by this factor: $2\cdot\frac{2\pi}{360}\approx0.035$. His flat cloth has the size $360\cdot2=720$, and $720\cdot2\cdot\frac{2\pi}{360}=8\pi$, as with Nell. 2. Clockwise turns the sign round, so the poles stand inside. The other order turns it round once more, and they stand outside again. 3. The arrows are $(2s,0,0)$ and $(0,1,0)$, so the pole is $(0,0,2s)$. Its length is $2|s|$, and the sum over $s$ from $-1$ to $1$ is $2$, twice the cloth. The rain gives $-2s$, and there the two halves cancel to $0$. Two conditions are missing. The cloth is folded back at $s=0$, so almost each place has two addresses, and the book is not one to one. And the determinant of the change $u=s^2$, $v=t$ is $2s$. It is $0$ at $s=0$, in the middle of the region, and changes its sign there. That is why the two halves of the rain cancel.
:::

## History notes

**No credit.** The historian Victor Katz writes that Mikhail Ostrogradski gave the first proof with infinitely small pieces for the change of variables in a double integral, and that he was the first to carry the theorem over to any number of variables. Ostrogradski was born in 1801 in what is now Ukraine. As a boy he always had a stone on a long string in his pocket, to measure how deep a well was. He came to Paris in 1822 to study, and he was robbed on the way. According to Katz, other mathematicians later found his results again and did not mention him.

*Source: J. J. O'Connor and E. F. Robertson, "Mikhail Vasilevich Ostrogradski", MacTutor History of Mathematics, with a quotation from Victor Katz.*
