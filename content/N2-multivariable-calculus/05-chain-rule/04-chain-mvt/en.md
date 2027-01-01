---
title: No Farther than the Steepest
form: 2
quote: "I never measured the height of that place, but I can tell you what it cannot be."
by: "The keeper of the cable, asked about her board"
---

Behind the hut a board was nailed to a post, and Oliver had come with a packet of salt to prove it wrong.

On the board stood, in the handwriting of the keeper of the cable: "One kilometre straight to the east. It is never steeper than 300 metres per kilometre. So at the end you stand at most 300 metres higher, or I eat my hat." The salt was for the hat. The keeper admitted that she had never measured a height on this way. She had only walked along it once and read the slope at each place.

How can somebody promise a height who has looked at nothing but slopes?

![Figure 1. The board behind the hut. Oliver has brought salt, and Alice the map.](figs/01-en.svg)

## A rope from the start to the end

Alice had the map of the hut with her, and it knows the heights. One stands $x$ kilometres to the east of the hut at $1200+100(3x-x^3)$ metres, and there the ground rises to the east by $300(1-x^2)$ metres per kilometre.

| Kilometres to the east | Height in metres | Slope there, metres per kilometre |
|---:|---:|---:|
| 0 | 1200 | 300 |
| 0.25 | 1273.4 | 281.25 |
| 0.5 | 1337.5 | 225 |
| 0.75 | 1382.8 | 131.25 |
| 1 | 1400 | 0 |

At the end Oliver stood 200 metres higher, and the hat was safe. On one kilometre this is a mean slope of 200. Oliver wanted at least to see the place where the ground is exactly as steep as the mean. He looked for it in the middle of the way, but there the slope is 225. It comes a little later. From $300(1-x^2)=200$ follows $x^2=\frac13$, so $x$ is about $0.577$.

Must there always be such a place? Alice drew the way from the side, and into the drawing she put a straight rope from the start to the end. The rope rises evenly by 200 metres per kilometre. At both ends the ground and the rope meet. Between them the ground lies higher, and somewhere the gap is largest. There the gap grows no more and does not yet shrink. So at this place the ground is exactly as steep as the rope.

![Figure 2. The way from the side, with heights stretched. The gap between ground and rope is largest at 0.577 km, about 38.5 metres, and there the ground runs parallel to the rope.](figs/02-en.svg)

This works for each straight way, if the height has a slope at each place of it. If the ground lies below the rope, one takes the lowest gap, and if it lies on the rope all along, each place will do. It is the **mean value theorem** of N1 Chapter 8: somewhere on the way the slope is exactly the mean slope. A mountain has many directions, but on a straight way only one number counts, the distance walked. And by 5.1 the height has a slope along the way wherever it is differentiable, namely the dot product of the gradient and the direction.

Now one can see why the board may promise. Suppose somebody stands more than 300 metres higher after one kilometre. Then his mean slope is more than 300, and somewhere on the way it must be exactly so steep. But the keeper met no such place. In general: **on a straight way the height changes at most by the largest slope along the way times the length of the way.** This is called the **mean value inequality**.

Oliver tried three more straight ways. The slopes are again those along the way, in metres per kilometre.

| Straight way on the map | Length | Largest slope | At most | In truth |
|---|---:|---:|---:|---:|
| hut to $(1,0)$ | 1 km | 300 | 300 m | 200 m |
| $(1,0)$ to the summit $(1,1)$ | 1 km | 300 | 300 m | 200 m |
| hut to the summit $(1,1)$ | 1.41 km | 424 | 600 m | 400 m |
| hut to the pass $(1,-1)$ | 1.41 km | 0 | 0 m | 0 m |

In the third row stand rounded numbers, exactly $\sqrt2$ km and $300\sqrt2$, and their product is 600. In no row is the truth above the promise.

![Figure 3. The four straight ways on the map of the hut. The way to the pass runs along the line of 1200 metres.](figs/03-en.svg)

::: {.verse}
**What the Board Says**

| You want to walk a kilometre?
| Then hear what I can say:
| Three hundred metres at the most
| You rise along the way.
|
| I never took the height up there,
| I only read how steep.
| But if the way is straight and whole,
| My promise I will keep.
:::

## A wheel without a moment of rest

Behind the upper station lies an old wheel, which once carried the rope of the cable. It lies flat like a table top and has a radius of 2 metres, and a small motor still turns it, once a minute. Oliver sat down on its rim. After one turn he is where he was, so his change of place is 0, and his mean velocity is 0 too. By the theorem there must be a moment when his velocity is exactly the mean, he thought, and that is a moment of rest. At this moment he would step off. He held one foot ready and went round four times.

The moment did not come. The rim makes $2\pi\cdot2$, about $12.57$ metres in each minute, never less and never more. What had gone wrong? The place of Oliver is two numbers, how far east and how far north of the middle, and each of them has its own speed:

| Oliver sits | Speed to the east | Speed to the north | Speed along the rim |
|---|---:|---:|---:|
| in the east | 0 | 12.57 | 12.57 |
| in the north | $-12.57$ | 0 | 12.57 |
| in the west | 0 | $-12.57$ | 12.57 |
| in the south | $12.57$ | 0 | 12.57 |

For the number "east" there are moments with the speed 0, and for the number "north" as well. The theorem is right for each of them alone. But these are different moments. **For several values at the same time there need not be a place with the mean slope.**

![Figure 4. The wheel from above with the velocity at eight places. In the east and in the west (blue) Oliver moves only to the north or to the south, so his speed to the east is 0. In the north and in the south (orange) his speed to the north is 0. The arrows are all equally long.](figs/04-en.svg)

The inequality holds all the same. Take the quarter turn from the east to the north:

| A quarter turn | On the rim | In a straight line |
|---|---:|---:|
| Way | $12.57:4$, about $3.14$ m | $\sqrt{2^2+2^2}$, about $2.83$ m |
| Time | $\frac14$ minute | $\frac14$ minute |
| Mean speed | $12.57$ m per minute | about $11.3$ m per minute |

The straight line is shorter than $12.57\cdot\frac14$. Why must this be so? We look in one direction only, in that of the straight line, and ask how far Oliver has come in this direction. That is a single number, like the place of a shadow on the line. It begins at 0 and ends at $2.83$.

For a single number the theorem holds. So at some moment the shadow has exactly the mean speed of $11.3$ metres per minute. But the speed of the shadow is only the part of Oliver's velocity in one direction, and a part is never longer than the whole arrow. So $11.3$ cannot be more than $12.57$.

In the same way the straight line can never be longer than the greatest speed times the time. This holds for each motion, in the plane and in space.

![Figure 5. A quarter turn. The shadow of Oliver on the straight line goes from 0 to 2.83 metres. At each moment it is at most as fast as Oliver.](figs/05-en.svg)

The keeper stopped the wheel with the brake. Now Oliver could step off.

## One metre on the map

The keeper's wood is kept on top of a round tower. A ramp leads up, once round the tower, between 10 and 20 metres from the middle. In the east a wall stands on the ramp, from the inner edge to the outer one. On one side of it the ramp begins, and on the other side it ends, $9.42$ metres higher. It rises evenly with the turn. One turn in the middle of the ramp, 15 metres from the centre, is $2\pi\cdot15$, about $94.2$ metres long, so there the slope is $9.42:94.2=0.1$ metres per metre. At the inner edge the turn is only $62.8$ metres long, and the slope is $0.15$. Nowhere is it more.

Alice and Oliver stood in the middle of the ramp, 15 metres from the centre. Alice was at the bottom, half a metre north of the wall, and Oliver at the top, half a metre south of it. On the map there is 1 metre between them. So he was at most $0.15$ metres higher, and could shake hands with her?

He could not. In the middle the ramp rises by 5 centimetres on half a metre. So Alice stood $0.05$ metres above the lower end, and Oliver $0.05$ metres below the upper one. His shoes were $9.42-0.05-0.05=9.32$ metres above hers.

![Figure 6. The ramp round the tower, and the same ramp on the map. The straight way from A to O is 1 metre long, but it goes through the wall. Inside the ramp the way is about 93 metres long.](figs/06-en.svg)

The straight way on the map goes through the wall, where there is no ramp and so no slope that one could have read. So the promise has a condition. **The entire straight way must lie in the region in which the slopes are known.** If one goes round on the ramp, all is well again. Alice needs about 93 metres for that, and $0.15\cdot93$ is about 14, more than $9.32$. On a bent way too the height hangs on one number, the metres walked, so the promise holds with the length of the bent way.

## Where nothing is steep

A meadow lies below the tower, bent like a horseshoe, and the slope there is 0 at each place and in each direction. Is it equally high everywhere? For two places with a straight way in the meadow the promise says: at most $0$ times the length, so 0. But from one end of the horseshoe to the other the straight way leaves the meadow.

One goes round, then. Round each place of the meadow, if we do not count its edge, there is a small disc that lies wholly in the meadow. Within a disc each straight way stays inside, so the disc is level. Now walk round from one end to the other, and think of the longest piece of the way, counted from the start, on which the height stays as it was. Suppose that this piece ends before the way does. Round its last place too lies a level disc, and in it lies a little of the way that follows. So the height stays the same a little longer, and the piece was not the longest. It must reach to the other end.

![Figure 7. Left, a bent meadow: level discs from end to end. The straight way (dashed) leaves it. Right, two meadows with a rock between them. Each has the slope 0 everywhere, and they lie at different heights.](figs/07-en.svg)

**If the slope is 0 everywhere in a region in which one can walk from each place to each other, the height is the same everywhere.** Without the walking it is false. Two meadows with a rock between them can both be quite flat, one at 1300 metres and the other at 1350.

## The road so far

![Figure 8. What the largest slope promises, and where the promise ends.](figs/08-en.svg)

The keeper took a pencil and added to her board: "straight, and without a gap". The salt went on the boiled egg that Oliver had for lunch. The slopes of a whole way, he had learned, tell how far a height can change at most. But could the slopes at one single place tell the height itself, if the mountain follows a simple rule?

## The mathematical secret

> **Mean value theorem.** Let $f$ be a differentiable function with values in $\mathbb R$ on an open region that contains the whole straight way from $\mathbf a$ to $\mathbf b$. Then there is a place $\mathbf c$ on this way with
> $$f(\mathbf b)-f(\mathbf a)=\nabla f(\mathbf c)\cdot(\mathbf b-\mathbf a).$$
>
> **Mean value inequality.** Let $\mathbf f$ be differentiable with one or more values, and let $M$ be a number with $\lVert J_{\mathbf f}(\mathbf x)\,\mathbf v\rVert\le M\lVert\mathbf v\rVert$ for all places $\mathbf x$ of the straight way and all arrows $\mathbf v$. Then
> $$\lVert\mathbf f(\mathbf b)-\mathbf f(\mathbf a)\rVert\le M\,\lVert\mathbf b-\mathbf a\rVert.$$
>
> **Slope 0.** If $J_{\mathbf f}=0$ everywhere on an open, path-connected region, then $\mathbf f$ is constant there.

Bold letters are places or arrows, and the double bars measure the length of an arrow. In the theorem $f$ is the height. In the inequality the matrix $J_{\mathbf f}(\mathbf x)$ of slopes (5.2) turns a small step into the change of all values, and $M$ says how many times as long this change can be at most. Suppose the matrix has the rows $(2,0)$ and $(0,1)$. It turns the arrow $(1,0)$ into $(2,0)$, and $(0.6,0.8)$, also of length 1, into $(1.2,0.8)$, about $1.44$ long. No arrow becomes more than twice as long, so here $M=2$ will do. For the height $M$ is the largest slope, and for Oliver on the wheel it is the greatest speed. "Open" means that the edge is not counted, and "path-connected" that one can walk from each place to each other inside.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Mean value theorem | The largest gap between ground and rope | Find a place with exactly the mean slope |
| Mean value inequality | The board: at most 300 metres | Limit a change by the largest slope |
| Several values | The foot of Oliver over the edge of the wheel | Do not look for one place for all |
| Look in one direction | The shadow on the straight line | Make one number of several |
| The way must lie inside | The wall on the ramp | See when the promise does not hold |
| Slope 0 | The horseshoe and the two meadows | Know when a height is constant |

## Think about it

1. A way goes straight for 3 km. Nowhere does it rise or fall by more than 80 metres per kilometre. It begins at 900 metres. Between which heights does it end?
2. A path rises by 100 metres per kilometre for the first half kilometre, and then by 300 for the second half. What is its mean slope? Is there a place with exactly this slope?
3. Oliver sits on the wheel for a third of a turn. How far does he go on the rim, and how far is he from his old place in a straight line?

::: {.answers}
**Answers.** 1. At most $3\cdot80=240$ metres up or down, so between 660 and 1140 metres. 2. It rises $50+150=200$ metres on one kilometre, so the mean slope is 200. No place has it. At the bend in the middle the path has no slope at all, so the condition of the theorem fails. 3. On the rim $12.57:3=4.19$ metres. The two lines from the centre to his places make an angle of 120 degrees, so the straight line is $2\cdot2\cdot\sin60°$, about $3.46$ metres, which is less.
:::

## History notes

**A theorem by a doubter.** In 1691 Michel Rolle published the case in which the rope lies level: if a curve without jumps begins and ends at the same height and has a slope everywhere between, then somewhere between the slope is 0. Alice's gap is such a curve. Rolle himself did not trust the new calculus. In the Academy in Paris he disputed about it with Pierre Varignon from 1700 on, and he called it a collection of ingenious fallacies. In the end he admitted that he had been wrong. The theorem received his name much later. The historian Florian Cajori found it first with Moritz Wilhelm Drobisch in 1834, and then with Giusto Bellavitis in 1846.

*Source: J. J. O'Connor and E. F. Robertson, "Michel Rolle", MacTutor History of Mathematics Archive; "Earliest Known Uses of Some of the Words of Mathematics (R)", the collection of Jeff Miller, there under "Rolle's theorem".*
