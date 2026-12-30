---
title: The Man Who Pulled for Nothing
form: 2
quote: "You stopped pulling, and it was no help. The professor went on with all his might, and helped exactly as much."
by: "The owner of the apple cart, to his horse"
---

The horse gave up first. Then the owner of the apple cart gave up too, sat down on the grass, and ate one of his apples. The cart stood in the lane under the professor's attic, with one wheel in a deep rut. It had to go forward along the lane, and it did not want to.

Professor Abel came out with a rope. He tied it to the cart and walked away from it, not along the lane but straight out into the field beside the lane. There he turned round, set his feet in the mud, and pulled. He pulled with all his strength and with great dignity. The cart did not move by the width of an apple pip.

![Figure 1. The rope makes a right angle with the lane.](figs/01-en.svg)

::: {.verse}
**The Professor Helps**

| Professor Abel took his place
|     As straight as any tree,
| With honest effort in his face
|     And mud up to the knee.
|
| He pulled to one side with a will.
|     The lane went straight ahead.
| The cart looked on, and it stood still,
|     As if it lay in bed.
|
| He pulled until his hat fell down.
|     His boots sank in the clay.
| It was the strongest pull in town,
|     And pointed the wrong way.
:::

The owner asked in a low voice whether the old gentleman was ill. He was not. He wanted the children to see something, and he had put on his second-best trousers for it. Oliver had always thought that a strong pull is a big help. This was the strongest pull he had ever seen, and it was no help at all. How much of a pull goes along the road?

## The shadow of a rope

Alice drew a map of the lane on squared paper. The lane went along the arrow $\mathbf u=(4,2)$. She tied a second rope to the cart and pulled a little better than the professor, with $\mathbf v=(1,3)$.

Suppose that light falls on the lane at a right angle, as in Figure 2. Then the rope throws a shadow on the lane. The shadow shows how far the rope reaches along the lane, and this is the part of the pull that helps the cart. The rest of the pull goes across the lane, and it only presses the wheel against the side of the rut.

![Figure 2. The rope v, its shadow p on the lane, and the rest, which stands at a right angle to the lane.](figs/02-en.svg)

The shadow of $\mathbf v$ on the line of $\mathbf u$ is called the **projection** of $\mathbf v$ on $\mathbf u$. We write it as $\mathbf p$. On the map one can measure it with a ruler. To calculate it, we first need a way to see from the numbers alone that two arrows make a right angle.

## A right angle in numbers

Pythagoras gives the way. Draw $\mathbf u=(4,2)$ and $\mathbf v=(1,3)$ from one point. The third side of the triangle goes from the tip of $\mathbf u$ to the tip of $\mathbf v$, so it is $\mathbf v-\mathbf u=(-3,1)$. The squares of the three sides are $4^2+2^2=20$, then $1^2+3^2=10$, and $(-3)^2+1^2=10$. With a right angle at the cart, the third square would be $20+10=30$. It is only 10, so 20 is missing.

Where has the 20 gone? The third square has two parts, and we multiply out each of them:

$$(1-4)^2=1^2+4^2-2\cdot(4\cdot1),\qquad(3-2)^2=3^2+2^2-2\cdot(2\cdot3)$$

The four squares on the right, $1^2$, $4^2$, $3^2$ and $2^2$, make the 30. What is taken away from them is $2\,(4\cdot1+2\cdot3)=2\cdot10=20$. The same happens with any two arrows $\mathbf u=(u_1,u_2)$ and $\mathbf v=(v_1,v_2)$:

$$(v_1-u_1)^2+(v_2-u_2)^2=(u_1^2+u_2^2)+(v_1^2+v_2^2)-2\,(u_1v_1+u_2v_2)$$

The first two brackets on the right are the squares of the two sides that meet at the cart. So the last bracket decides. If it is not 0, the rule of Pythagoras fails, and the angle is not right. If it is 0, the third side is just as long as in a right-angled triangle with the same two sides. The two triangles then have the same three sides, so they are the same triangle, and the angle is right. This bracket is important enough to have a name. It is the **dot product** of the two vectors:

$$\mathbf u\cdot\mathbf v=u_1v_1+u_2v_2$$

![Figure 3. Two triangles. The number beside each side is the square of its length. On the left nothing is missing in the third square, and on the right 20 is missing, twice the dot product.](figs/03-en.svg)

For the lane and Alice's rope, $\mathbf u\cdot\mathbf v=4\cdot1+2\cdot3=10$. This is not 0, so there is no right angle. For the professor's rope, which had the direction $(-1,2)$, it is $4\cdot(-1)+2\cdot2=0$.

Oliver wrote the result for Alice's rope as $(4,6)$, one product in each place, and he wanted to draw this arrow on the map. But the two products must still be added. The dot product of two arrows is not an arrow. It is one number.

The square of a length is also a dot product, for $\mathbf u\cdot\mathbf u=u_1^2+u_2^2=\|\mathbf u\|^2$. And because entries are only numbers, we can multiply out brackets with the dot as usual.

## How long is the shadow?

The shadow lies on the lane, so it is a multiple of $\mathbf u$. Call it $t\,\mathbf u$, where $t$ is a number that we still have to find. The rest of the rope is $\mathbf v-t\,\mathbf u$, and it must make a right angle with $\mathbf u$. So its dot product with $\mathbf u$ is 0:

$$\mathbf u\cdot(\mathbf v-t\,\mathbf u)=\mathbf u\cdot\mathbf v-t\,(\mathbf u\cdot\mathbf u)=0,\qquad\text{so}\qquad t=\frac{\mathbf u\cdot\mathbf v}{\mathbf u\cdot\mathbf u}=\frac{10}{20}=\frac12$$

The shadow is half of $\mathbf u$, that is $\mathbf p=(2,1)$. The rest is $(1,3)-(2,1)=(-1,2)$. This is the direction of the professor's rope, and he had chosen it well. His shadow on the lane was the zero vector.

The sum is shorter if we first divide $\mathbf u$ by its own length $\sqrt{20}$. We get an arrow with the same direction and the length 1, a **unit vector**. The dot product of $\mathbf v$ with this unit vector gives the shadow at once: $10/\sqrt{20}\approx2.24$, which is the length of $(2,1)$. If a shadow falls backwards along the lane, the number comes out with a minus sign, and the length is the number without the sign.

## What the angle does

Figure 2 has a right triangle in it. The rope is its longest side, and the shadow is the side beside the angle between the rope and the lane. This angle is usually called $\theta$, a Greek letter with the name theta. For such a triangle, the **cosine** of the angle is the length of the side beside it divided by the length of the longest side. So the shadow has the length $\|\mathbf v\|\cos\theta$, and the last section now gives

$$\mathbf u\cdot\mathbf v=\|\mathbf u\|\,\|\mathbf v\|\cos\theta$$

If the angle is larger than 90°, the shadow falls backwards. It is then counted with a minus sign, so the cosine is negative, and the formula still holds.

For Alice's rope, $\cos\theta=10/(\sqrt{20}\cdot\sqrt{10})\approx0.707$. Which angle has this cosine? Cut a square with side 1 along its diagonal. The diagonal has the length $\sqrt2$ and makes an angle of 45° with the side, so the cosine of 45° is $1/\sqrt2\approx0.707$. Alice's rope makes 45° with the lane. For other numbers one looks into a table or presses the key $\cos^{-1}$ on a calculator.

Now one pull of 100 newtons can be compared with itself in five directions:

| Angle to the lane | Cosine | Part along the lane | What it does to the cart |
|---:|---:|---:|---|
| 0° | 1 | 100 | All of it helps |
| 45° | 0.707 | 70.7 | Most of it helps |
| 90° | 0 | 0 | Nothing helps, as in the professor's case |
| 135° | −0.707 | −70.7 | It holds the cart back |
| 180° | −1 | −100 | All of it holds the cart back |

![Figure 4. The same pull in five directions. The thick line on the lane is the shadow.](figs/04-en.svg)

The sign of the dot product alone tells us much. Plus means that the angle is less than 90°, zero means a right angle, and minus means more than 90°. The zero vector has no direction, so it has no angle with anything. Its dot product with each vector is 0, and one agrees to call it **orthogonal** to all of them. Orthogonal is the usual word for "at a right angle".

## No shadow is longer than its rope

When light falls at a right angle, a shadow cannot be longer than the thing that throws it. It is a side of a right triangle, and the longest side is the thing itself. So $\cos\theta$ lies between $-1$ and $1$, and for all vectors

$$|\mathbf u\cdot\mathbf v|\le\|\mathbf u\|\,\|\mathbf v\|$$

The sign $\le$ is read "is at most", and the two bars on the left take away a minus sign, if there is one. This is the **Cauchy-Schwarz inequality**. The two sides are equal only if both arrows lie on one line, or if one of them is $\mathbf 0$.

![Figure 5. A rope that turns round a point. Its shadow is never longer than the rope.](figs/05-en.svg)

The inequality settles something about the two giants, who pulled a statue with two ropes. We saw that their sum is never longer than their two strengths together, because a straight way is shorter than a way with a corner. Now we can calculate it, first with the lane arrow and Alice's rope. Their sum is $(4,2)+(1,3)=(5,5)$, and its length is $\sqrt{50}\approx7.07$. The two lengths together are $\sqrt{20}+\sqrt{10}\approx7.63$. The squares show where the difference comes from:

$$50=20+2\cdot10+10,\qquad\bigl(\sqrt{20}+\sqrt{10}\bigr)^2=20+2\cdot\sqrt{20}\cdot\sqrt{10}+10\approx58.3$$

Only the middle parts differ. On the left stands the dot product 10, and on the right the product of the lengths, about 14.1. The first is at most the second, for any two arrows:

$$\|\mathbf u+\mathbf v\|^2=\|\mathbf u\|^2+2\,\mathbf u\cdot\mathbf v+\|\mathbf v\|^2\le\|\mathbf u\|^2+2\,\|\mathbf u\|\,\|\mathbf v\|+\|\mathbf v\|^2=\bigl(\|\mathbf u\|+\|\mathbf v\|\bigr)^2$$

Of two lengths, the one with the larger square is the longer one. So $\|\mathbf u+\mathbf v\|\le\|\mathbf u\|+\|\mathbf v\|$. This is the **triangle inequality**: one side of a triangle is never longer than the other two together.

## What people do with it

While a rope pulls with the force $\mathbf F$, a cart moves by the arrow $\mathbf d$, which tells how far it goes and in which direction. An engineer calls $\mathbf F\cdot\mathbf d$ the **work** of the rope. The professor had pulled hard, and his work was 0.

One can also compare two things that are not pulls at all. Count in each of three letters how often the words "apple" and "rope" appear. Then each letter is a vector:

| Letter | "apple" | "rope" | Vector | Cosine with the first letter |
|---|---:|---:|---|---:|
| First | 4 | 2 | $(4,2)$ | 1 |
| Second | 8 | 4 | $(8,4)$ | 1 |
| Third | 1 | 3 | $(1,3)$ | 0.71 |

The second letter is only longer than the first, and it speaks of the same things in the same proportion. The third letter is mostly about ropes. So the cosine says how much two lists point the same way, whatever their lengths are. Search machines use this for texts, with one entry for each word.

And how much of a pull goes along the road? As much as its shadow is long. The owner wiped his hands, and all of them went to the front of the cart. The professor took his rope along the lane this time, with the angle 0. So did the owner, Oliver and Alice. The wheel climbed out of the rut, and eleven apples rolled into the field.

![Figure 6. Now the rope goes along the lane, and its shadow is as long as the rope.](figs/06-en.svg)

## The road so far

![Figure 7. From a wasted pull to the angle between two arrows.](figs/07-en.svg)

Alice picked up the apples, and between the seventh and the eighth she had the last lines of her poem:

::: {.verse}
**What the Shadow Says**

| Do east times east, do north times north,
|     And add. What do you get?
| A number, not an arrow now,
|     And not a shadow yet.
|
| A plus will help the cart along,
|     A minus holds it back,
| And zero means that you may pull
|     Till all the sky is black.
|
| A shadow may be long or short,
|     But not beyond the rope.
| So turn it till it points ahead,
|     And give the cart some hope.
:::

When she stood up, two long white lines were growing across the evening sky. Two aeroplanes had drawn them, and the lines were going to cross just over the chimney. Oliver put down his apple. Would the aeroplanes hit each other? And how does one write down a whole line in the sky, which has no end?

## The mathematical secret

> Let $\mathbf u$ and $\mathbf v$ be vectors in $\mathbb R^2$ or $\mathbb R^3$.
>
> **Dot product:** $\mathbf u\cdot\mathbf v=u_1v_1+u_2v_2$ in the plane, and $u_1v_1+u_2v_2+u_3v_3$ in space. It is a number.
>
> **Length:** $\|\mathbf u\|=\sqrt{\mathbf u\cdot\mathbf u}$. If $\mathbf u\neq\mathbf 0$, then $\mathbf u/\|\mathbf u\|$ is a **unit vector**.
>
> **Angle:** if both are not $\mathbf 0$, then $\cos\theta=\dfrac{\mathbf u\cdot\mathbf v}{\|\mathbf u\|\,\|\mathbf v\|}$.
>
> **Orthogonal:** $\mathbf u\cdot\mathbf v=0$.
>
> **Projection of v on u:** if $\mathbf u\neq\mathbf 0$, then $\mathbf p=\dfrac{\mathbf u\cdot\mathbf v}{\mathbf u\cdot\mathbf u}\,\mathbf u$, and $\mathbf v-\mathbf p$ is orthogonal to $\mathbf u$.
>
> **Cauchy-Schwarz:** $|\mathbf u\cdot\mathbf v|\le\|\mathbf u\|\,\|\mathbf v\|$. **Triangle inequality:** $\|\mathbf u+\mathbf v\|\le\|\mathbf u\|+\|\mathbf v\|$.

The point in $\mathbf u\cdot\mathbf v$ is read "dot". The angle $\theta$ between two arrows lies between 0° and 180°.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Dot product | One number from two arrows | See if a pull helps, hinders or does nothing |
| Right angle | The professor beside the lane, dot product 0 | Test a right angle without a drawing |
| Projection | The shadow of the rope on the lane | Take out the part that goes along a direction |
| Unit vector | An arrow of length 1 | Keep the direction and forget the length |
| Cosine | The shadow divided by the rope | Find an angle from numbers, compare two lists |
| Cauchy-Schwarz | A turning rope and its shadow | Know how large a dot product can be |

## Think about it

1. The arrows $(3,4)$ and $(8,-6)$ start at one point. What is the angle between them?
2. A pull of 50 newtons makes an angle of 60° with the lane, and $\cos60^\circ=\tfrac12$. How much of it helps? Would two such pulls, one from each side of the lane, help more than one pull of 50 newtons straight ahead?
3. The dot product of two arrows is 12, and their lengths are 3 and 4. What do you know about the arrows?

::: {.answers}
**Answers.** 1. $3\cdot8+4\cdot(-6)=0$, so it is a right angle. 2. Half of it, 25 newtons. Two such pulls give 25 and 25 along the lane, which is 50, just as much as the one pull. Their parts across the lane point in opposite directions and cancel. 3. The lengths give $3\cdot4=12$, so the dot product is as large as it can be. The cosine is 1, and both arrows point in the same direction.
:::

## History notes

**The horse beside the canal.** For a long time boats on canals were pulled by horses that walked on the bank. The horse was never straight in front of the boat, so a part of each pull went sideways, to the land. At the aqueduct of Pontcysyllte in Wales one can read how the boatmen managed this. The rope was tied to a short mast that stood back from the bow. If it had been tied to the bow itself, the boat would have turned into the bank again and again. With a long rope the angle was small, and its cosine was near 1. One horse could move a full boat of 30 tons.

*Source: Pontcysyllte Aqueduct and Canal World Heritage Site, "Horses".*

**The man whose name is missing.** The inequality has the names of a Frenchman, Augustin-Louis Cauchy, and of a German, Hermann Schwarz. But in 1859 Viktor Bunyakovsky, a Russian who had studied in Paris, printed the form of it that is used for integrals. That was twenty-five years before Schwarz. In some books his name stands between the other two. All three say the same thing about different kinds of vectors: a shadow is never longer than the thing that throws it.

*Source: J. J. O'Connor and E. F. Robertson, "Viktor Yakovlevich Bunyakovsky", MacTutor, University of St Andrews.*
