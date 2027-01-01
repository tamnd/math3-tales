---
title: A Fence with a Hundred Bends
form: 2
quote: "I have stood on one side all my life. Nobody has ever told me which one it is."
by: "The third post from the corner"
---

Each spring the neighbour sends a bill for the goat. She is tied to a pole behind the barn, and inside the old fence the grass belongs to the farm, but outside it belongs to the neighbour. So the bill is right if the goat stands outside. The trouble is the fence. The farmer's great-grandfather built it in a wet year, without a string and without patience, and each time he came to a puddle he walked round it. The puddles have been dry for a long time. The fence still has all its hundred corners.

"Inside or outside?" asked the farmer. The goat was eating, and she looked equally satisfied with both.

![Figure 1. The great-grandfather's fence from above, with a hundred corners, the goat and a scarecrow.](figs/01-en.svg)

## Count on the way out

Oliver found it easy. Wherever the goat looks, there is fence, so she is inside. Alice pointed to the scarecrow on the other side of the bend. He too sees fence in each direction. But only one line of fence runs between the two, and whoever climbs over a fence changes the side. So one of the two is inside and the other is outside, although both see the same.

One does not have to follow the fence to find out who is where. Go out from the goat in a straight line, as far as the open country, and count how often you climb over the fence. At the end you are outside for sure. So go back in thought: before the last climb you were inside, before the one before it outside, and so on. After an odd number of climbs one comes from the inside, after an even number from the outside.

| Straight way out | North | East | South | West |
|---|---:|---:|---:|---:|
| From the goat | 3 | 5 | 1 | 3 |
| From the scarecrow | 2 | 6 | 2 | 2 |

![Figure 2. Four straight ways out from each of the two. From the goat the number of crossings is always odd, from the scarecrow always even.](figs/02-en.svg)

The goat is inside. The numbers themselves depend on the way one takes, but not whether they are odd or even. If only a corner is touched and the fence stays on the same side, this does not count as a climb. A way that runs along a piece of the fence is of no use: choose one beside it.

## One inside

This counting rests on something that nobody in the yard had said aloud: that the fence has just two sides, one inside and one outside. It is closed, so it comes back to its first post. And it never crosses itself. Such a closed curve is called a **simple closed curve**. The figure eight is closed too, but it crosses itself in the middle. Walk along it, and you have one loop on the left hand and the other on the right. There "the field on the left" means nothing for the whole.

![Figure 3. On the left a closed curve that does not cross itself. On the right a figure eight: one loop lies on the left hand of the walker, the other on the right.](figs/03-en.svg)

That each simple closed curve in the plane has exactly one inside and one outside is the **theorem of Jordan**. For a fence with straight sides our counting is close to a proof. But a curve may also have bends within bends without end, and no straight piece anywhere, and then the proof is long and hard. Here we take the theorem on trust.

And does Green's theorem hold for such a field? For this fence we have all we need. In Figure 4 it is cut from corner to corner, always through the inside, until only triangles are left. That one finds such cuts in each field with straight sides is true too, and we take it on trust. A field with a hundred corners gives $98$ of them, because each cut takes away one triangle and one corner, and the last three corners are a triangle too. A strip to the north through a triangle is always one piece, and so is a strip to the east. So the law holds for each triangle, by Chapter 13.2, and at the common hedges the walks fall out, as in Chapter 13.3.

![Figure 4. The field inside the fence, cut into 98 triangles.](figs/04-en.svg)

A fence that is bent everywhere cannot always be cut like this. One lays a net of small squares over the field. The law holds for the whole squares, and what remains is a thin line of crumbs along the fence. That the crumbs count as little as one likes, if the squares are small enough, needs a longer proof. This too we take on trust. So Green's theorem holds inside each simple closed fence that consists of finitely many smooth pieces.

::: {.verse}
**Round the Puddle**

| He came to a puddle. He went round the puddle
|     And hammered a post in the clay.
| He came to another. He stood in a muddle
|     And hammered the opposite way.
|
| The puddles dried up, but the posts did not follow.
|     They still go on winding about.
| The goat pulls a tuft from the edge of the hollow
|     And will not say in, or say out.
:::

## The wind round the pole

Now to the pole. In Chapter 12 we met a wind that goes round a pole in circles and grows weaker with the distance. At the distance $r$ it has the strength $1/r$. With the pole at $(0,0)$ it is

$$\Bigl(\frac{-y}{x^2+y^2},\ \frac{x}{x^2+y^2}\Bigr).$$

Oliver did not want to push the wheel along a hundred sides. He tested the wind first. At $(2,1)$ its northward part has the slope $-\frac3{25}$ to the east, and its eastward part has the slope $-\frac3{25}$ to the north. The scalar curl is $0$. He tried other places, and it was $0$ each time. In general both slopes are $\dfrac{y^2-x^2}{(x^2+y^2)^2}$. So the sum over the inside is $0$, said Oliver, and the wheel may stay in the barn.

Alice walked round the pole in three circles and wrote down what she got:

| Distance from the pole | Strength | Length of the circle | Round |
|---:|---:|---:|---:|
| $2$ | $\frac12$ | $4\pi$ | $2\pi$ |
| $1$ | $1$ | $2\pi$ | $2\pi$ |
| $\frac1{10}$ | $10$ | $\frac15\pi$ | $2\pi$ |

![Figure 5. The wind round the pole. At the distance 2 it is half as strong as at the distance 1.](figs/05-en.svg)

Never $0$, and always the same number. Is the law wrong? No, but Oliver used it where it does not hold. It asks for a wind with slopes that do not jump, in the *whole* inside. At the pole itself this wind does not exist, for there $1/r$ is a division by $0$. Oliver's formula for the slopes holds at each other place. This one place he had left out, and the whole $2\pi$ comes from there.

Chapter 13.3 says what to do. We treat the pole like a pond. Draw a small circle round it, so small that it lies inside the fence. In the field between the fence and the circle the wind has its slopes everywhere, and the scalar curl is $0$. So its whole edge gives $0$. This edge has two parts: the fence counterclockwise and, as at the pond, the small circle clockwise. Clockwise the circle gives $-2\pi$. So the fence gives $2\pi$, as much as the circle if one walks both counterclockwise. The hundred corners have no say in it.

![Figure 6. The pole is cut out with a small circle. As an edge of the field between, the circle is walked clockwise, with the grass on the left. The scalar curl is 0 there, so the two walks together give 0.](figs/06-en.svg)

And if the pole stands outside the fence? Then the slopes exist in the whole inside, Oliver's test is enough, and the round is $0$. So the wheel gives one of two numbers, $2\pi$ or $0$, and it tells whether the pole is inside.

## The string tells it too

One can see where this $2\pi$ comes from. Tie a string to the top of the pole, so that it passes over the fence, and let the walker hold the other end. The wind blows at a right angle to the string, with the strength $1/r$. Now take a step sideways. It turns the string by a small angle, which we measure in radians, and its length is $r$ times this angle. For each unit of length the wind gives $1/r$. The product is the angle. A step straight away from the pole gives nothing. So the sum along the walk is the angle by which the string has turned.

Alice took the string along the whole fence. At the fiftieth corner it had turned about one and a half times round the goat's pole. Then the fence led her back on its inner side, and the string turned back too. At the last corner it stood at exactly one turn, $2\pi$. Then she tied it to the scarecrow. It swung here and there, and at the end it had turned by $0$.

![Figure 7. The turns of the string along the hundred corners. Round the goat one turn is left, round the scarecrow none.](figs/07-en.svg)

## The road so far

![Figure 8. From a goat who does not say it to a round that does.](figs/08-en.svg)

The bill went back to the neighbour with a drawing. But the farmer added no greeting. If the goat is inside, then the scarecrow is outside, and so he has been guarding the neighbour's oats for sixty years, and nobody has ever paid for it.

::: {.verse}
**The String at the Pole**

| The string at the pole turned and turned as we went,
|     One time and a half, like a clock.
| Then back by a half, for the old fence was bent
|     By puddles, and mud, and a rock.
|
| We came to the post where we started to walk.
|     Once round, said the string, and no more.
| The goat is inside, and an end to the talk,
|     And the bill can go under the door.
:::

The walk now knows who is in the field. But the neighbour's answer came by return of post: he wanted rent for another field, which lies beside his oats and belongs to him, and the rent goes by the size. Can one walk round a field and know its size, without a single foot on the grass?

## The mathematical secret

> **Theorem of Jordan (on trust):** a simple closed curve in the plane divides the rest of the plane into exactly two parts, an inside, which is bounded, and an outside, which is not.
>
> **Odd and even:** a straight way from a point to the far outside crosses a closed fence with straight sides an odd number of times if the point is inside, and an even number of times if it is outside.
>
> **Green's theorem:** let $D$ be the inside of a piecewise smooth simple closed curve $C_0$, without the insides of such curves $C_1,\dots,C_k$ that lie apart from each other in it. If $P$ and $Q$ have continuous partial derivatives on an open set that contains $D$ and its edge, then $\oint_{\partial D}P\,dx+Q\,dy=\iint_D\Bigl(\dfrac{\partial Q}{\partial x}-\dfrac{\partial P}{\partial y}\Bigr)\,dA$, with $C_0$ counterclockwise and $C_1,\dots,C_k$ clockwise.
>
> **The wind round a pole:** along a simple closed curve that is walked counterclockwise and does not pass through the pole, the round is $2\pi$ if the pole is inside, and $0$ if it is outside.

Green's theorem is proved here for the fields that can be cut into finitely many elementary regions, and taken on trust for the others. That each field with straight sides can be cut into triangles from corner to corner is taken on trust too. The last line follows with a small circle round the pole. In this wind the scalar curl is $0$ wherever it blows, and still it is not the wind of a hill, because a round about the pole gives $2\pi$ and in the wind of a hill each round gives $0$. The hole at the pole is not the reason: the wind that blows straight away from the pole with the strength $1/r$ has the same hole, and it is the wind of a hill.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Simple closed curve | A fence, and no figure eight | Speak of inside and outside |
| Odd or even | Climb over the fence on the way out | Decide from one straight line |
| Cut into triangles | 98 triangles for 100 corners | Carry the law to each straight-sided field |
| The missing point | A test that is right everywhere but at the pole | Check the whole inside before one uses the law |
| $2\pi$ or $0$ | The string that turns | Find out whether a pole is inside |

## Think about it

1. From a place in a field with a closed fence, a straight way out crosses the fence $7$ times. Can another straight way out from the same place cross it $4$ times?
2. What is the round of the wind round the pole at $(0,0)$ along the square from $x=1$ to $3$ and $y=-1$ to $1$? And along the square from $x=-1$ to $1$ and $y=-1$ to $1$? And along the ellipse $\dfrac{x^2}9+y^2=1$, walked clockwise?
3. A wind has the scalar curl $0$ everywhere except at a pole, where it is not defined. Round a circle about the pole it gives $5$, counterclockwise. What does it give along the great-grandfather's fence, if the pole stands at the goat's place? And if it stands at the scarecrow's?

::: {.answers}
**Answers.** 1. No. With $7$ crossings the place is inside, and from the inside each way out has an odd number of crossings. 2. $0$, because the pole is outside. $2\pi$, because it is inside. For the ellipse $-2\pi$, because the pole is inside and the walk goes clockwise. 3. $5$ at the goat's place: cut out a small circle round the pole, and the fence, the small circle and the first circle all have equal rounds. $0$ at the scarecrow's, because there the pole is outside.
:::

## History notes

**Nothing objectionable.** Camille Jordan published his proof at the end of the nineteenth century. In $1905$ Oswald Veblen wrote that it was unsatisfactory, and for a hundred years many books repeated that Jordan had been the first to state the theorem, but had not proved it. In January $2005$ Thomas Hales finished a proof that a computer had checked line by line. Then he sat down to read Jordan's own text, because he wanted to find the famous mistake. He found nothing objectionable. He asked the critics, and nobody could show him an error that he had seen himself. Jordan's proof, too, counts how often a straight way crosses a fence with straight sides, and asks whether the number is odd.

*Source: T. C. Hales, "Jordan's Proof of the Jordan Curve Theorem", Studies in Logic, Grammar and Rhetoric 10 (23), 2007.*
