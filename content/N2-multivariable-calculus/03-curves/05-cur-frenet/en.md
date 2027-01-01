---
title: Three Arrows on a Saddle
form: 2
quote: "It was the finest view I have ever had with my eyes shut."
by: "Oliver, on his climb of the watchtower"
---

Oliver tied a scarf over his eyes and asked Barsev to read to him. He wanted to climb the round watchtower by numbers alone. Barsev held a slip of paper. On it Alice had written how much the outside stairs bend in each metre. (How she found that, we shall see soon.) It was the same number everywhere, so there was not much to read. "0.16," said Barsev. One metre later he said it again.

They did it on the meadow in front of the tower, so that nobody could fall off anything. In each metre Oliver turned to the left by $0.16$. A flat path with the same bend number everywhere is a circle, as we saw in 3.4, and the radius of this one is $\frac1{0.16}=6.25$ metres. Once round makes $2\pi\cdot6.25\approx39.3$ metres. After thirty-nine metres he stopped, spread his arms and announced that the view from the top was splendid. He stood where he had started. What he held for the railing was the ear of the mule Perhaps.

On the real stairs one has climbed $6\pi\approx18.8$ metres after $10\pi\approx31.4$ metres of walking. That was in 3.3. So the number on the slip was correct, and it was not enough.

![Figure 1. Left, the meadow from above with Oliver's path. Right, the stairs. Both have the bend number 0.16 at each metre.](figs/01-en.svg)

"What else does a path do, besides bending?" asked Professor Abel, and looked at Perhaps, as if she knew.

## Three sticks

On the saddle of Perhaps stood the frame of Barsev's sunshade, without the cloth. It was three sticks, each of length $1$, fastened in one corner so that each stood square to the other two. Barsev turned it until it suited him.

The first stick pointed forward along the path. It is the arrow of length $1$ that we know since 3.3.

The second stick pointed to the side to which the path bends just now. Is that side always square to the first stick? It is. An arrow that keeps its length cannot change in its own direction, because then it would get longer or shorter. So every change of it is square to it.

The third stick stood square to both. Two opposite directions do that. So we agree on the right hand: the thumb is the first stick, the forefinger the second, and the middle finger, held square to both, the third.

The mule carried the sticks along the bend below the gate, which is the curve $y=x^2$. Here are their three coordinates: two on the ground, and the last one upward.

| Place on the flat bend | First stick | Second stick | Third stick |
|---|---:|---:|---:|
| $x=-\frac12$ | (0.71, −0.71, 0) | (0.71, 0.71, 0) | (0, 0, 1) |
| $x=0$ | (1, 0, 0) | (0, 1, 0) | (0, 0, 1) |
| $x=\frac12$ | (0.71, 0.71, 0) | (−0.71, 0.71, 0) | (0, 0, 1) |

![Figure 2. The three sticks on a flat path, seen from above. Two of them turn with the path. The third points straight at you, and one sees only its tip, a dot in a ring.](figs/02-en.svg)

The first two turn. The third never moves. On a path that bends to the right the second stick points to the right, and by the rule of the hand the third then points down, but it does not move there either.

Only a straight road makes trouble. It bends to no side, and the second stick does not know where to point. So the sticks exist only where the bend number is not $0$, and we keep to such paths.

## Up the stairs

Then the mule climbed the tower, with the sticks on her back. After the angle $t$ she was at $(4\cos t,\ 4\sin t,\ 3t)$, and her velocity $(-4\sin t,\ 4\cos t,\ 3)$ had the length $5$. We divide by $5$ and have the first stick. Its height is always $0.6$. So it can only change in the level directions, and there it turns as on a circle. The second stick therefore lies level and points to the middle of the tower. The third follows by the hand. Alice noted all three at each quarter of a round.

| Round the tower | 0 | 1/4 | 1/2 | 3/4 |
|---|---:|---:|---:|---:|
| First stick | (0, 0.8, 0.6) | (−0.8, 0, 0.6) | (0, −0.8, 0.6) | (0.8, 0, 0.6) |
| Second stick | (−1, 0, 0) | (0, −1, 0) | (1, 0, 0) | (0, 1, 0) |
| Third stick | (0, −0.6, 0.8) | (0.6, 0, 0.8) | (0, 0.6, 0.8) | (−0.6, 0, 0.8) |

![Figure 3. The sticks on the stairs at two places, A and B, and the same places on the map. On the map one sees the first and the third stick shortened, because they also point upward. The second points level through the wall to the middle.](figs/03-en.svg)

Now the third stick moves. It leans back from the stairs, always by the same amount, but it leans to another side at each place.

How much do the sticks move in a metre? Read the table row by row. In each row the last number stays as it is, and the first two go round a circle. So in one round of the stairs each tip goes once round a circle, while Perhaps walks $10\pi$ metres.

| Stick | Radius of the circle of its tip | Way of the tip in one round | In one metre of stairs |
|---|---:|---:|---:|
| First | 0.8 | $1.6\pi$ | 0.16 |
| Second | 1 | $2\pi$ | 0.20 |
| Third | 0.6 | $1.2\pi$ | 0.12 |

![Figure 4. The circles of the three tips in one round of the stairs, seen from above, all to the same scale. The dot is the place at the start.](figs/04-en.svg)

There is the $0.16$ of the slip. And there is the number that was missing. On the meadow the third stick moves by $0$ in each metre, and on the stairs by $0.12$. Think of a flat board on which the first two sticks lie. The new number says how fast this board tips while the path goes on. It is called the **torsion**, in plain words the twist, and it is written $\tau$.

Nothing in this depends on $4$ and $3$. If a path winds round at the distance $r$ and rises by $c$ for each radian, then a radian costs $w=\sqrt{r^2+c^2}$ metres. The tips have circles of radius $\frac rw$ and $\frac cw$, and one round has $2\pi w$ metres. So

$$\kappa=\frac{r}{r^2+c^2},\qquad\tau=\frac{c}{r^2+c^2}.$$

With $c=0$ it is a flat circle again, with $\kappa=\frac1r$ and $\tau=0$.

::: {.verse}
**The Third Stick**

| The first stick shows me where I ride,
|     The second where I turn.
| The third, on meadows flat and wide,
|     Has nothing new to learn.
|
| But lead me up a winding stair,
|     And round the third one goes,
| And tells me, turning in the air,
|     What no flat meadow knows.
:::

## What one gives, the other pays back

Alice took the frame off the saddle, held it by its corner, and tried how it can move at all. The sticks are fastened to each other, so she could only turn the whole frame. Each time she kept one stick still, and the other two went round it.

First she kept the third stick still and turned the first a little toward the second. That is what a bend does. The second stick had to go too. It went away from the first, and by the same amount.

Then she kept the first stick still and tipped the third away from the second. That is what the stairs do. The second stick went after the third, and again by the same amount.

"And now round the second one," said Oliver, and reached for the frame. Then the first stick would lean toward the third. "That never happens on a path," said Professor Abel. "The second stick always points where the first one turns. So the first cannot turn toward the third." Two ways to turn are left, and so two numbers are enough. The first is $\kappa$, and the second is $\tau$.

Only the sign of $\tau$ must still be agreed. The stairs of the tower wind like a common screw. For them $\tau$ shall be positive, and there the third stick tips away from the second. In the first two columns of the table its first coordinate grows from $0$ to $0.6$, but the second stick begins as $(-1,0,0)$ and points the other way. On stairs that wind like these in a mirror, the third stick tips toward the second, and $\tau$ is negative.

This is the whole account, for each metre:

- The first stick changes by $\kappa$ times the second.
- The second stick changes by $-\kappa$ times the first and by $\tau$ times the third.
- The third stick changes by $-\tau$ times the second.

The table says the same. Each row belongs to the stick that changes.

| This stick changes by | times the first | times the second | times the third |
|---|---:|---:|---:|
| First stick | 0 | $\kappa$ | 0 |
| Second stick | $-\kappa$ | 0 | $\tau$ |
| Third stick | 0 | $-\tau$ | 0 |

![Figure 5. The account of the sticks. An arrow shows which stick acts on which. What one gives to its neighbour comes back with a minus.](figs/05-en.svg)

Now one also sees where the $0.20$ of the second stick comes from. Its change has the part $0.16$ along the first stick and the part $0.12$ along the third. These two are square to each other, and so Pythagoras gives $\sqrt{0.16^2+0.12^2}=0.20$.

Try it on the first metre of the stairs. The second stick becomes about

$$\begin{gathered}(-1,0,0)-0.16\cdot(0,0.8,0.6)+0.12\cdot(0,-0.6,0.8)\\=(-1,\,-0.2,\,0).\end{gathered}$$

The true one, calculated from $t=\frac15$, is $(-0.98,-0.20,0)$.

## Up with closed eyes

So Alice let Oliver climb once more, on paper. She began at the foot of the stairs with the sticks of the first column. For each centimetre she changed the sticks by the table with $0.16$ and $0.12$, and went one centimetre along the first stick. That is 3,142 little steps, and she left them to a calculating machine. At the end Oliver stood at about $(4.03,\,0.00,\,18.85)$. The true place is straight above the start, at $(4,\,0,\,18.85)$. The fault of two and a half centimetres is there because the sticks turn already during each little step. With shorter steps it goes away. With $0$ in place of $0.12$ one goes round the circle on the meadow.

This holds for every path on which the sticks exist. Whoever knows the start, the sticks at the start, and both numbers at each metre, knows the whole path. We take this on trust here. The reason is a theorem about differential equations, and it is not proved in this volume.

One part we can see ourselves. If the torsion is $0$ everywhere, the third stick never moves. Each step of the path is square to it, and so the path lies in a plane. But the sticks must exist all the way. Think of a road that bends on the meadow, then runs straight, and then bends upward to climb a hill. At each bend the third stick rests, and still the road lies in no single plane. On the straight piece there were no sticks, and so they could not tell of the change.

## The road so far

![Figure 6. Three sticks travel along the path. Two numbers say how they turn, and these two numbers are enough for the whole shape.](figs/06-en.svg)

Oliver took off the scarf and looked up at the tower for a long time. Barsev folded his sunshade and looked at Alice's paper. "You have been writing this little $\pi$ all day," he said. "For a round trip on a circle of radius $1$ you always take $2\pi$. Who measured it?" Nobody had. Each of them had it from somebody else. Beside the tower stood a round hut, and on the saddle hung a rope. But a rope has to be pulled tight from post to post, and a round wall has no posts. How do you measure it then?

## The mathematical secret

> Let $\boldsymbol\gamma$ be a curve in space with a continuous third derivative, walked by metres $s$ with speed $1$, and with $\kappa(s)>0$ everywhere.
>
> **Frenet frame.** $\mathbf T=\boldsymbol\gamma'$, $\ \mathbf N=\frac1\kappa\mathbf T'$, $\ \mathbf B=\mathbf T\times\mathbf N$. At each place these are three vectors of length $1$, each square to the other two.
>
> **Torsion and the equations of Frenet.** There is a number $\tau(s)$, the torsion, with
>
> $$\mathbf T'=\kappa\mathbf N,\qquad\mathbf N'=-\kappa\mathbf T+\tau\mathbf B,\qquad\mathbf B'=-\tau\mathbf N.$$
>
> **Flat or not.** $\tau=0$ everywhere exactly if the curve lies in a plane.
>
> **Two numbers are enough.** The start, the frame at the start, $\kappa(s)$ and $\tau(s)$ determine the curve.

How to read the signs: $\mathbf T$, $\mathbf N$, $\mathbf B$ are the first, second and third stick. $\mathbf N$ is called the principal normal. *Normal* means only "square to" here, and nothing usual is meant. $\mathbf T\times\mathbf N$ is the cross product, the vector square to both by the right hand. A stroke is the change for each metre. $\tau$ is the Greek letter tau. It may be negative, while $\kappa$ may not.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The three sticks | Forward, into the bend, square to both | Carry axes along that fit the path |
| Torsion | How fast the third stick tips in each metre | See that a path leaves its plane |
| Sign of the torsion | Common screw plus, its mirror image minus | Tell two kinds of stairs apart |
| The account | What one gives comes back with a minus | Keep all right angles right |
| $\tau=0$ | The third stick rests | Know that the path is flat |
| No bend, no sticks | The second does not know where to point | Be careful on straight pieces |

## Think about it

1. A path winds at the distance $1$ round a pole and rises by $1$ for each radian. Find $\kappa$, $\tau$ and the three sticks at the start $(1,0,0)$.
2. On a path the third stick always points straight up, and the bend number is $\frac13$ everywhere. What does the path look like?
3. Barsev walks down the stairs of the tower that he has just come up. What are $\kappa$ and $\tau$ for him now?

::: {.answers}
**Answers.** 1. $r^2+c^2=2$, so $\kappa=\tau=\frac12$. The velocity at the start is $(0,1,1)$, and so the first stick is about $(0,0.71,0.71)$. The second is $(-1,0,0)$, and the third about $(0,-0.71,0.71)$. 2. The third stick rests, so the path is flat, and a flat path with the same bend everywhere is a piece of a circle. Its radius is $3$, and it is walked to the left. 3. They are the same, $0.16$ and $0.12$. The second stick still points to the middle of the tower, the first and the third point the opposite way. A screw is the same kind of screw from both ends.
:::

## History notes

**The son of the wig maker.** Jean Frenet was born in Périgueux in France in 1816. His father made wigs, a trade that had gone badly since the Revolution. In his thesis of 1847 in Toulouse Frenet fixed a frame to each point of a curve in space and looked at how it changes along the curve. He gave six of the nine formulas, and Joseph Serret gave all nine. Later Frenet was professor in Lyon and director of the observatory there, where he also recorded the weather. His book of exercises in calculus had seven editions.

*Source: J. J. O'Connor and E. F. Robertson, "Jean Frédéric Frenet", MacTutor History of Mathematics Archive.*
