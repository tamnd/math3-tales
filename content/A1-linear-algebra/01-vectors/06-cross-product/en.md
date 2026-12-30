---
title: The Mysterious Screw
form: 2
---

At twenty past four the cat Euclid got up from the table in the professor's study, stretched himself, and went away. Nobody asked him why. Under the table lay Professor Abel, who was holding the loose leg. On the table knelt Oliver with a screwdriver. The leg had been loose since Easter, and a long screw went down into it through the table top.

Oliver turned the screwdriver with great care. The screw turned with it, and moved, and he was content. After the ninth turn he had it in his hand. The leg fell to one side, the table went after it, and then came Oliver, two inkpots and the tea.

![Figure 1. The table, one moment before twenty-one minutes past four.](figs/01-en.svg)

::: {.verse}
**The Cat Leaves in Time**

| The cat gave a look at the table and chair,
|     And one at the boy on his knees.
| He thought for a second, and got out of there
|     With time for a stretch and a sneeze.
|
| The screw turned to left, and it rose like the sun,
|     The table leg started to lean,
| The inkpots went down to the floor one by one
|     And painted the carpet dark green.
|
| So right sends it down, and so left sends it up,
|     Though round goes the hand like a wheel,
| And tea on the carpet and half a blue cup
|     Are proof that the difference is real.
:::

From under the table came a dry voice. "I am still holding the leg," it said.

That is a strange thing about a screw. The hand goes round, always in one flat circle. But the screw goes up or down, and up and down are not in the circle at all. How can a turning in a plane say in which direction, out of the plane, something has to go?

## The turn and the third direction

Usual screws are all cut in the same way. Look at the screw from above. If you turn it with the clock, it goes down into the wood. If you turn it against the clock, it comes up. Oliver had turned it against the clock.

One can carry this rule about without a screw. Close the right hand as if it held a stick, and stretch the thumb. If the fingers go round like the turn, the thumb shows where the screw goes. This is the **right-hand rule**. The left hand shows the wrong side. Oliver tried it with his left hand at once, because in his right he had the screw.

| Turn, seen from above | The screw | The right thumb |
|---|---|---|
| Against the clock | Comes up out of the wood | Up |
| With the clock | Goes down into the wood | Down |

![Figure 2. The right hand, a screw that comes out, and a screw that goes in.](figs/02-en.svg)

Now take two arrows on the table top instead of a turn. From one point go $\mathbf u=(2,0,0)$ and $\mathbf v=(1,3,0)$. The third entry is the height above the table, and here it is 0. The short way round from $\mathbf u$ to $\mathbf v$ is a turn, against the clock. So the pair has a third direction, and it goes up.

We look for an arrow $\mathbf w=(w_1,w_2,w_3)$ which makes a right angle with both. Two arrows make a right angle when their dot product is 0. With $\mathbf u$ this gives $2w_1=0$, so $w_1=0$. With $\mathbf v$ it gives $w_1+3w_2=0$, so $w_2=0$ too. Only $(0,0,w_3)$ is left. The arrow stands upright on the table. But it may still be long or short, and it may go up or down.

## Two choices

Two things are still open, and mathematicians have fixed them in this way. The right hand chooses the side. And the length is the area of the parallelogram that the two arrows make, like a mat which they hold between them. This arrow is called the **cross product** of $\mathbf u$ and $\mathbf v$ and is written $\mathbf u\times\mathbf v$.

Our mat has the base 2 and the height 3, so its area is 6. The product goes up:

$$\mathbf u\times\mathbf v=(0,0,6),\qquad \mathbf v\times\mathbf u=(0,0,-6)$$

If we go from $\mathbf v$ to $\mathbf u$, the fingers go round the other way, and the thumb points down. So the order counts: $\mathbf v\times\mathbf u=-(\mathbf u\times\mathbf v)$. With numbers one may turn a product round. Here one gets the opposite arrow, and that was the whole misfortune of the table.

![Figure 3. The mat of the two arrows. u × v goes up, and v × u goes down.](figs/03-en.svg)

## How to calculate it

For arrows that do not lie flat on a table there is a formula. It is made so that both right angles come out:

$$\mathbf u\times\mathbf v=(u_2v_3-u_3v_2,\ \ u_3v_1-u_1v_3,\ \ u_1v_2-u_2v_1)$$

For each entry of the answer, cover this entry in both arrows and multiply the other two crosswise. In the middle entry the signs are the other way round. Alice tried it with $(1,1,2)\times(2,0,0)$:

| Entry | Covered | Calculation | Result |
|---|---|---|---:|
| First | 1 and 2 | $1\cdot0-2\cdot0$ | 0 |
| Second | 1 and 0 | $2\cdot2-1\cdot0$ | 4 |
| Third | 2 and 0 | $1\cdot0-1\cdot2$ | −2 |

So the product is $(0,4,-2)$. There is a test for every such calculation. The dot product with $(1,1,2)$ is $4-4=0$, and with $(2,0,0)$ it is 0 as well. This is always so. If one multiplies out $\mathbf u\cdot(\mathbf u\times\mathbf v)$, one gets six terms. But they are only three different products, for example $u_1u_2v_3$, and each of the three comes once with plus and once with minus.

The formula also gives the right length. If one squares its three entries and sorts them, one finds

$$\|\mathbf u\times\mathbf v\|^2=\|\mathbf u\|^2\|\mathbf v\|^2-(\mathbf u\cdot\mathbf v)^2$$

We leave out the sorting. It is long but contains no trick. If $\theta$ is the angle between the two arrows, then $\mathbf u\cdot\mathbf v=\|\mathbf u\|\,\|\mathbf v\|\cos\theta$. So the right side is $\|\mathbf u\|^2\|\mathbf v\|^2(1-\cos^2\theta)$. Now we need the **sine**. In a right triangle, the cosine is the side beside the angle divided by the longest side, and the sine is the side opposite the angle divided by the longest side. Pythagoras then says $\sin^2\theta+\cos^2\theta=1$. An angle larger than 90° takes the sine of the angle that is missing to 180°, and the rule stays true. So the right side is $\|\mathbf u\|^2\|\mathbf v\|^2\sin^2\theta$, and the length of the product is $\|\mathbf u\|\,\|\mathbf v\|\sin\theta$. The mat has the base $\|\mathbf u\|$ and the height $\|\mathbf v\|\sin\theta$, and the product of these two is its area.

If the arrows are parallel, the mat has no width, and the product is $\mathbf 0$. This must be so, for two parallel arrows do not say which way to turn, and many directions make a right angle with both.

![Figure 4. The area is base times height. For parallel arrows nothing is left of the mat.](figs/04-en.svg)

There is one more trap, and Oliver found it. He moved the brackets in a product of three arrows, as one may do with numbers. Let $\mathbf f=(1,0,0)$ go forwards and $\mathbf l=(0,1,0)$ to the left. Then $\mathbf f\times\mathbf l$ goes up, and $\mathbf f\times(\mathbf f\times\mathbf l)=(0,-1,0)$ goes to the right. But $(\mathbf f\times\mathbf f)\times\mathbf l=\mathbf 0$, because $\mathbf f$ is parallel to itself. The brackets must stay where they are.

## A pencil for every sheet, and a box

The first use is in geometry. Two arrows in a plane that are not parallel give, by their cross product, a normal of the plane, that is, an arrow at right angles to it. In the glass roof of the observatory lie the arrows $(-3,2,0)$ and $(-3,0,1)$, and their product is $(2,3,6)$. So the equation of the roof begins with $2x+3y+6z$. Nobody has to guess the normal now.

The second use is a box. Let a third arrow $\mathbf w=(1,1,2)$ stand crooked on the mat. The three arrows make a crooked box, like a pile of books that somebody has pushed. Its volume is the area of the mat times the height, and the height is only the part of $\mathbf w$ in the direction of $\mathbf u\times\mathbf v$. The dot product takes out exactly this part:

$$(\mathbf u\times\mathbf v)\cdot\mathbf w=(0,0,6)\cdot(1,1,2)=12$$

![Figure 5. The crooked box. Its volume is the area 6 times the height 2.](figs/05-en.svg)

This is the **triple product**. If $\mathbf w$ is on the other side of the mat, it has a minus sign, and the volume is the number without the sign. If it is 0, the box is flat, and the three arrows lie in one plane.

## Oliver and the door

Oliver wanted to fetch a cloth for the carpet. He ran to the door and pushed it close to the hinge, as hard as he could. The door opened as slowly as a door in a dream.

A force turns a door better if it works far from the hinge. The measure of the turning is called **torque** and is also a cross product: $\boldsymbol\tau=\mathbf r\times\mathbf F$. The sign $\boldsymbol\tau$ is the Greek letter tau. Here $\mathbf r$ goes from the hinge to the hand, and $\mathbf F$ is the force of the hand. Force is measured in newtons, and 10 newtons is about the weight of a litre of water.

| Where and how the hand pushes | Distance | Force | Torque (N·m) |
|---|---:|---:|---:|
| At the handle, across the door | 0.8 m | 10 N | 8 |
| Close to the hinge, across the door | 0.1 m | 10 N | 1 |
| Close to the hinge, across the door | 0.1 m | 80 N | 8 |
| At the handle, towards the hinge | 0.8 m | 10 N | 0 |

![Figure 6. The door from above. The mat between r and F shows the torque.](figs/06-en.svg)

The torque is the area of the mat between $\mathbf r$ and $\mathbf F$. Close to the hinge the mat is narrow, and Oliver needed eight times the force. If one pushes towards the hinge, the two arrows are parallel, and nothing turns. And the arrow $\boldsymbol\tau$ itself? It lies along the hinge, up or down, and its side says which way the door turns. That is the screw again. The turning is in one plane, and one arrow at right angles to this plane says which plane it is, which way the turning goes, and how strong it is. In this way one describes the turning of wheels, tops and planets.

## The road so far

![Figure 7. From a screw to a door.](figs/07-en.svg)

At six o'clock the table stood on four legs. Alice had turned the screw, with the clock. The cat came back and lay down in the old place, and she read:

::: {.verse}
**The Third Arrow**

| Two arrows lie flat, and a third one will stand
|     On both of them, upright and true.
| Just curl from the first to the next your right hand,
|     And the thumb is the answer for you.
|
| The length of the third is the size of the mat.
|     When both of them point the same way,
| The mat has no width, not enough for a cat,
|     And zero is all you can say.
|
| Exchange the two arrows, and up becomes down.
|     Move brackets, and all may be lost.
| Push close to the hinge, and the door, with a frown,
|     Will open, but count what it cost.
:::

This product lives in space, with three directions. On a flat sheet there is no room for the third arrow. Oliver at once asked for the opposite. What if there were four directions, or a hundred? The professor said that he had shaken hands with a creature from a hundred dimensions that very morning, and he went to look for a dry chair.

## The mathematical secret

> **Cross product** of $\mathbf u$ and $\mathbf v$ in $\mathbb R^3$: $\mathbf u\times\mathbf v=(u_2v_3-u_3v_2,\ u_3v_1-u_1v_3,\ u_1v_2-u_2v_1)$.
>
> **Direction:** $\mathbf u\times\mathbf v$ is orthogonal to $\mathbf u$ and to $\mathbf v$. If it is not $\mathbf 0$, the right hand shows its side.
>
> **Length:** $\|\mathbf u\times\mathbf v\|=\|\mathbf u\|\,\|\mathbf v\|\sin\theta$ is the area of the parallelogram, where $\theta$ is the angle between $\mathbf u\neq\mathbf 0$ and $\mathbf v\neq\mathbf 0$.
>
> **Rules:** $\mathbf v\times\mathbf u=-(\mathbf u\times\mathbf v)$. The product is $\mathbf 0$ exactly when one of the two is a multiple of the other. In general, $\mathbf u\times(\mathbf v\times\mathbf w)\neq(\mathbf u\times\mathbf v)\times\mathbf w$.
>
> **Triple product:** $(\mathbf u\times\mathbf v)\cdot\mathbf w$ is the volume of the box of the three arrows, with a sign.

The cross × makes an arrow of two arrows, and the dot makes a number. The small numbers count the entries: $u_2$ is the second entry of $\mathbf u$. The letter $\theta$, theta, is an angle between 0° and 180°.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Right-hand rule | A thumb and a screw | Choose one of the two sides |
| Cross product | An arrow that stands upright on two others | Find the normal of a plane |
| Its length | The mat between two arrows | Calculate an area, and see if arrows are parallel |
| Triple product | A pile of books that is pushed | Calculate a volume, and see if three arrows lie in one plane |
| Torque | A hand at the door handle | Say how much, and about which axis, a force turns |

## Think about it

1. Calculate $(1,2,0)\times(3,1,0)$. Why does the arrow go down?
2. Two arrows have the cross product $\mathbf 0$, and neither of them is $\mathbf 0$. What do you know about them?
3. Why is there a handle on the side of the door that is far from the hinge, and none beside the hinge?

::: {.answers}
**Answers.** 1. It is $(0,0,1\cdot1-2\cdot3)=(0,0,-5)$. Seen from above, the short way round from $(1,2,0)$ to $(3,1,0)$ goes with the clock, and then the right thumb points down. 2. The mat between them has no area. So they lie along one line, and one is a multiple of the other. They may point in opposite directions. 3. The torque is the distance times the part of the force across the door. Far from the hinge, a small force is enough.
:::

## History notes

**A question every morning.** Around 1843 the children of William Rowan Hamilton asked him the same thing each morning: "Well, Papa can you multiply triplets?" He had to answer that he could only add and subtract them. On 16 October 1843, on a walk along the Royal Canal in Dublin, he found a multiplication for four numbers instead, and he cut it into the stone of a bridge. In 1881 J. Willard Gibbs worked with two products of vectors in space. One gives a number, and he called it the direct product. The other gives an arrow, and he called it the skew product and wrote it with the cross. It is the product of this tale, and it does multiply triplets.

*Source: MacTutor History of Mathematics, University of St Andrews, "Hamilton"; J. Miller, Earliest Uses of Symbols of Matrices and Vectors.*

**The pedal that turns the other way.** On a usual bicycle the right pedal has a normal thread, that is, the groove of a normal screw. The left pedal has a thread that is cut the other way round. It goes in against the clock. This is not a whim, for left pedals with a normal thread kept coming out while people rode. For the left pedal one must use the left hand: if its fingers go round with the turn, its thumb shows where the pedal goes. So the right-hand rule is not a law of nature. It is an agreement, like the thread of a usual screw, and all must keep it.

*Source: S. Brown and J. Allen, Bicycle Pedals, sheldonbrown.com.*
