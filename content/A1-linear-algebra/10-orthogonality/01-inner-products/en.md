---
title: The Angle between Two Tunes
form: 2
quote: "According to the young man, we are not here. We shall therefore play a little louder."
by: "The bandmaster, under the window"
---

Oliver had owned a protractor for three weeks, and there was hardly a corner left in the village that he had not measured. He had done the church roof, a slice of cheese, and the nose of Professor Abel, who kept still for it. On Sunday he carried the thing up to the second floor of the small theatre on the west square, where a window stood open and somebody was playing the piano.

It was Eleanor. She used to give concerts, until her ears became so good that she heard every wrong note in the hall, including the coughs, and had to stop. Two short tunes lay on her desk, one for a low voice and one for a high voice. She wanted both of them sung at the same moment at the harvest supper, and she was afraid that one would get in the way of the other.

"What you need is the angle between them," said Oliver. "Things get in each other's way when they lean in the same direction." And he put his protractor down on the music.

| What Oliver measured | Angle | Whose angle it was |
|---|---:|---|
| The corner of the first sheet | 90° | The paper's |
| The stem of a note and the line below it | 90° | The ink's |
| The first sheet and the second sheet | 35° | The desk's |
| The same two sheets, after a breath of wind | 52° | The wind's |

![Figure 1. Oliver measures the sheets. The angle belongs to the paper, and it changes when somebody opens a window.](figs/01-en.svg)

He had four angles, and none of them belonged to a tune. The same tunes could have been printed on round paper. A tune is not in the paper at all, it is in the air, and Oliver did try there too. He stood on a chair and held the protractor up while Eleanor played, but there was no corner to lay it against.

Alice had not brought a protractor. She had brought a pencil, and she remembered from her first lessons with arrows that you can find an angle without seeing it, if you have the numbers.

## A corner made of numbers

On the back of an old concert bill she drew two pairs of arrows. For each pair she multiplied the first numbers together, multiplied the second numbers together, and added. This sum is the **dot product** of Chapter 1.

| The two arrows | Place by place | Sum | Angle on the paper |
|---|---|---:|---:|
| (3, 1) and (1, 2) | 3 · 1 + 1 · 2 | 5 | 45° |
| (2, 1) and (−1, 2) | 2 · (−1) + 1 · 2 | 0 | 90° |

The second pair makes a right angle, and its sum is $0$. To see that this is no accident, join the tips of the two arrows. Now there is a triangle, and its third side is the arrow $\mathbf u-\mathbf v$. Write $\|\mathbf u\|$ for the length of $\mathbf u$. A squared length is a sum of squares, so we square $u_1-v_1$ and $u_2-v_2$ and add. The first square is $u_1^2-2u_1v_1+v_1^2$, and the second has the same form. The pure squares make the two lengths, and the mixed pieces stand together in the bracket:

$$\|\mathbf u-\mathbf v\|^2=\|\mathbf u\|^2+\|\mathbf v\|^2-2\,(u_1v_1+u_2v_2)$$

![Figure 2. The same calculation for two pairs of arrows. The third side obeys Pythagoras only when the sum of products is 0.](figs/02-en.svg)

For the first pair the third side is $(2,-1)$, and $5=10+5-2\cdot5$. For the second pair it is $(3,-1)$, and $10=5+5-0$.

Pythagoras says that a corner is square exactly when the square of the third side is the sum of the other two squares. So the corner is square exactly when the last bracket is $0$. If the bracket is positive, the third side is too short for a right angle, and the arrows lean towards each other. If it is negative, they lean apart. For the angle itself, divide the sum by the two lengths, as in Chapter 1. The result is the **cosine** of the angle, a number that a calculator turns back into degrees: $1$ belongs to $0°$, $0$ belongs to $90°$, and $-1$ belongs to $180°$. The first pair gives $5/(\sqrt{10}\cdot\sqrt5)\approx0.707$, the cosine of $45°$.

This rule needs no eye and no corner. It needs two lists of numbers that are equally long, and it does not care how long they are.

## The forks give eight readings

Eleanor owned two tuning forks. When you strike a fork, its arm swings out and back and pushes the air, and the air pushes your ear. In the time in which the low fork swings once, the high fork swings twice. Alice wrote down how far each arm was from its place of rest at eight moments with equal gaps between them, with $1$ for the farthest it ever goes. An arm that swings like this draws a smooth wave, the sine curve of trigonometry. We need only its heights: halfway in time between rest and the farthest point, the height is $\sqrt{1/2}$, about $0.71$.

| Moment | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Sum |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Low fork | 0 | 0.71 | 1 | 0.71 | 0 | −0.71 | −1 | −0.71 | |
| High fork | 0 | 1 | 0 | −1 | 0 | 1 | 0 | −1 | |
| Product | 0 | 0.71 | 0 | −0.71 | 0 | −0.71 | 0 | 0.71 | **0** |

![Figure 3. One swing of the low fork and two swings of the high fork, with the eight readings of each.](figs/03-en.svg)

A list of eight numbers is an arrow in a space with eight dimensions. Nobody can draw that space, but the calculation with the third side has only become longer, with eight products in the bracket and not two. The bracket is $0$, so the two tones are at a right angle. We say that they are **orthogonal**, which is the word for "at a right angle" when there may be no corner to look at.

But the forks do not stop between the readings. Alice took sixteen readings, and then she thought of a thousand. If each product is multiplied by the short time until the next reading, the sum comes closer and closer to an area, the area between the curve of products and the middle line. What lies below the line counts as negative. Such a sum over all moments is an **integral**:

$$\langle f,g\rangle=\int_0^{2\pi}f(t)\,g(t)\,dt$$

Read it like this: the integral, from $0$ to $2\pi$, of $f$ times $g$. Here $f(t)$ and $g(t)$ are the readings of two tones at the moment $t$, and the small $dt$ is the short time that goes with each product. We may choose our unit of time, and we choose it so that one swing of the low fork lasts $2\pi$, as long as the way once round a circle of radius $1$. Then the low reading is the sine of $t$, and the high one is the sine of $2t$.

![Figure 4. The products at all moments. The two areas above the line are as large as the two areas below it.](figs/04-en.svg)

The areas cancel for a good reason. In the second quarter of its swing, the low fork goes back through the same places, while the high fork does the opposite of what it did before, as the moments 2 and 4 of the table show. So each product of the first quarter comes back with a minus sign. In the second half of the swing it is the other way about: the low fork does the opposite, on the other side of rest, and the high fork begins again from the start. This turns every sign of the first half round, and the four areas are plus, minus, minus, plus.

## The band that was not there

Oliver was delighted. If a rule could make a number out of two tunes, he could make a quicker one. His rule was to multiply the two first readings, forget the rest, and go to tea.

It was bad luck for this rule that the village brass band came round the corner just then. Their march begins with a rest of one beat, and its readings are $0,5,5,5$. Oliver multiplied the band by itself and got $0\cdot0=0$. A length is the square root of such a product, so the band had length $0$, and by his rule there was nobody in the square. The nobody went by under the window for several minutes.

![Figure 5. The rule of Oliver hears the first beat only. It gives the length 0 to a whole brass band.](figs/05-en.svg)

::: {.verse}
**The Band That Was Not There**

| The band came marching round the square
|     As loud as loud could be.
| "I've done the sum, there's no one there,"
|     Said Oliver to me.
|
| "They start by resting for a beat,
|     And nought times nought is nought."
| The nothing stamped along the street,
|     Much louder than it ought.
|
| A proper rule will wait and hear
|     Each beat from first to last,
| And only say, "There's no one here,"
|     When no one has gone past.
:::

A rule that gives lengths and angles has to keep three promises. A rule that keeps them is called an **inner product**. Its value for $\mathbf u$ and $\mathbf v$ is written $\langle\mathbf u,\mathbf v\rangle$, as we did for the forks.

| Promise | In words | Why we need it |
|---|---|---|
| Symmetry | Change the places of the two things, and the number stays the same | It does not matter from which of the two we begin to measure the angle |
| Linearity | A tone twice as strong gives twice the number, and a sum of tones gives the sum of the numbers | We can ask about a chord one part at a time |
| Positivity | A thing with itself gives a number above 0, unless the thing is zero in every place | The square root of this number is the length |

Then the length is $\|\mathbf v\|=\sqrt{\langle\mathbf v,\mathbf v\rangle}$, the distance is the length of $\mathbf u-\mathbf v$, and the cosine of the angle is $\langle\mathbf u,\mathbf v\rangle$ divided by the two lengths.

One danger is left. A cosine is never above $1$ or below $-1$. If the division gave $1.3$, there would be no angle at all. Alice drew the shadow of $\mathbf v$ on the line of $\mathbf u$. The shadow is a multiple $c\,\mathbf u$, and the rest $\mathbf v-c\,\mathbf u$ is square to $\mathbf u$. So Pythagoras holds: shadow squared plus rest squared is $\|\mathbf v\|^2$. The square of the rest is never negative, and therefore the shadow is never longer than $\mathbf v$.

How long is the shadow? That the rest is square to $\mathbf u$ means $\langle\mathbf u,\mathbf v\rangle-c\,\langle\mathbf u,\mathbf u\rangle=0$. So $c$ is $\langle\mathbf u,\mathbf v\rangle/\|\mathbf u\|^2$, and $c\,\mathbf u$ has the length $|\langle\mathbf u,\mathbf v\rangle|/\|\mathbf u\|$. This is at most $\|\mathbf v\|$. Multiply both sides by $\|\mathbf u\|$:

$$|\langle\mathbf u,\mathbf v\rangle|\le\|\mathbf u\|\,\|\mathbf v\|$$

![Figure 6. The shadow of an arrow is at most as long as the arrow. This is the whole reason for the inequality.](figs/06-en.svg)

For Alice's first pair this says that $5$ is at most $7.07$. It is the **inequality of Cauchy and Schwarz**. It used only the three promises, so with every inner product, for things that are not zero, there is an angle.

## Whose right angle?

There is more than one good rule. Suppose the first of two readings stands for $2$ seconds and the second for $3$ seconds. Then it is fair to count the first product twice and the second three times. The numbers $2$ and $3$ are called **weights**. Take $(1,1)$ and $(3,-2)$. With equal weights the sum is $3-2=1$, and with the weights $2$ and $3$ it is $6-6=0$. The same two lists are orthogonal for one rule and not for the other. So whoever says "at a right angle" should also say by which rule. Only the weights must be positive. If one beat had the weight $0$, a drum that is struck on this one beat alone would have the length $0$, and it would be gone like the band under Oliver's rule.

With the integral as the rule, Alice could now measure what Oliver's protractor could not. She kept the low fork as the first arm of the angle and compared other tones with it.

First she needed the product of the low tone with itself. Take a reading and the reading a quarter of a swing later, and square both: $0^2+1^2=1$, and $0.71^2+0.71^2$ is $1$ too, but for the rounding. It is so at every moment. Two squares together make $1$, so one square is $\tfrac12$ on the average, and over the time $2\pi$ that gives $\pi$. The high tone with itself gives $\pi$ as well.

Now let both forks sound together. The product of the low tone with this sound is $\pi+0$, and the sound with itself gives $\pi+0+0+\pi=2\pi$. So the cosine is $\pi/(\sqrt\pi\cdot\sqrt{2\pi})=1/\sqrt2\approx0.707$. That is $45°$ again, as with the first pair of arrows.

![Figure 7. Angles between tones, measured from the low fork. Both forks together lie halfway, at 45 degrees.](figs/07-en.svg)

## One question to a chord

Eleanor told Oliver to shut his eyes. She made a sound with $3$ parts of the low tone and $5$ parts of the high tone, and Alice wrote down its readings $s$. How can she find the $3$ again, if she has only the readings of the whole? She asks one question of $s$: its inner product with the low tone. By linearity the answer has two parts,

$$\langle s,\text{low}\rangle=3\,\langle\text{low},\text{low}\rangle+5\,\langle\text{high},\text{low}\rangle$$

and the second part is $0$, because the two tones are orthogonal. However loud the high tone is, it does not say a word. The answer is $3\pi$. Divide it by $\langle\text{low},\text{low}\rangle=\pi$, and out comes $3$. The same question with the high tone, divided by the same $\pi$, gives $5$.

![Figure 8. Above, each question gets one answer, because the tones are orthogonal. Below, the second tone leans on the first, and the answer is wrong.](figs/08-en.svg)

This fails when the parts are not orthogonal. Mix $1$ part of the low tone with $1$ part of "both together", the tone at $45°$. The question with the low tone now gives $2$ and not $1$, because the leaning tone answers too.

## The road so far

![Figure 9. From two lists to an angle, and from the right angle to the parts of a chord.](figs/09-en.svg)

Eleanor took the readings of her two tunes, multiplied them, added them up, and got $0$. So the angle that Oliver had looked for on a chair was $90°$. That does not make two tunes pretty together. It means that neither has any part in the direction of the other, so that each of them can be found again, complete, inside the sound of both. That was all she wanted to know, and she put them on the programme.

::: {.verse}
**What the Forks Were Asked**

| Ask the low fork, and only the low will reply.
| Ask the high fork, and nothing comes back but the high.
| They are square to each other: call either by name,
| And the other one sits there as if no one came.
| But if two lean together, you'll find to your cost
| That they both answer "Here!" and the counting is lost.
:::

On the way home there was a loud splash from the yard of William the builder. A plank of five metres had fallen into the duck pond. William had measured the place for it with two new rulers, and each ruler came with a certificate that said it was exactly one metre long. Then why was the plank too short?

## The mathematical secret

> An **inner product** gives a real number $\langle\mathbf u,\mathbf v\rangle$ for each pair of vectors of a space, with three rules for all $\mathbf u,\mathbf v,\mathbf w$ and all numbers $a,b$:
>
> **Symmetry:** $\langle\mathbf u,\mathbf v\rangle=\langle\mathbf v,\mathbf u\rangle$.
>
> **Linearity:** $\langle a\mathbf u+b\mathbf v,\mathbf w\rangle=a\langle\mathbf u,\mathbf w\rangle+b\langle\mathbf v,\mathbf w\rangle$.
>
> **Positivity:** $\langle\mathbf v,\mathbf v\rangle>0$ when $\mathbf v\ne\mathbf 0$.
>
> **Length and angle:** $\|\mathbf v\|=\sqrt{\langle\mathbf v,\mathbf v\rangle}$ and $\cos\theta=\dfrac{\langle\mathbf u,\mathbf v\rangle}{\|\mathbf u\|\,\|\mathbf v\|}$ for $\mathbf u,\mathbf v\ne\mathbf 0$.
>
> **Orthogonal:** $\langle\mathbf u,\mathbf v\rangle=0$. We write $\mathbf u\perp\mathbf v$.
>
> **Cauchy and Schwarz:** $|\langle\mathbf u,\mathbf v\rangle|\le\|\mathbf u\|\,\|\mathbf v\|$.

The pointed brackets hold the two things that the rule compares, and the answer is one number. The double bars are a length, the letter $\theta$ (theta) is the angle, and $\mathbf 0$ is the vector with zeros only. The dot product and the integral are two examples, with $\mathbf u,\mathbf v$ as lists or as functions.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Sum of products | The third side of the triangle | Find an angle from two lists |
| Tones as vectors | Eight readings of a fork | Use lengths and angles for sounds |
| Integral | Equal areas above and below the line | Use every moment of a tone |
| Three promises | A rule that hears the band to the end | Know which rules give lengths and angles |
| Cauchy and Schwarz | A shadow that is no longer than its arrow | Be sure that the angle exists |
| Orthogonal parts | One question and one answer | Take a chord apart |

## Think about it

1. A second low fork is struck a quarter of a swing later than the first. Its eight readings are 1, 0.71, 0, −0.71, −1, −0.71, 0, 0.71. Is it orthogonal to the low fork? What does this say about "orthogonal" and "a different pitch"?
2. Oliver offers a new rule: $u_1v_1-u_2v_2$. Which promise does it break? Try $(1,1)$ with itself.
3. A sound $s$ has $\langle s,\text{low}\rangle=4\pi$ and $\langle s,\text{high}\rangle=-2\pi$, and it is made of these two tones only. What is $s$?

::: {.answers}
**Answers.** 1. Yes, the products add up to $0$. But both forks have the same pitch. So "orthogonal" does not mean "of a different pitch". It means that the sum of products is $0$. 2. Positivity. For $(1,1)$ with itself it gives $1-1=0$, although the arrow is not zero. For $(0,1)$ it even gives $-1$. 3. Divide each answer by $\pi$: $s=4\,\text{low}-2\,\text{high}$. The minus sign means that the high fork starts its swing in the opposite direction.
:::

## History notes

**The piano that says "ah".** Hermann von Helmholtz described this experiment in his book on the sensations of tone. Lift the dampers of a piano, so that all the strings can move freely, and sing the vowel "ah" loudly to a note. The strings answer with the same vowel. Each string swings with only those parts of the voice that suit it, and together they give the vowel back. Alice put the question to a chord with a sum of products. A piano string puts the same kind of question with its own swing.

*Source: H. Helmholtz, "On the Sensations of Tone", English translation by A. J. Ellis.*

**A word for corners.** "Orthogonal" came into English for corners that you can see: in 1571 a book by Thomas Digges named three kinds of angles, the "Orthogonall", the "Obtuse" and the "Acute". For functions the word is much younger. The mathematician Maxime Bôcher reported that Felix Klein first used it so in his lectures at Göttingen in the summer of 1889. Between 1571 and 1889 the corner had gone, and the right angle had stayed.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter O, MacTutor, University of St Andrews.*
