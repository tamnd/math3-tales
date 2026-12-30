---
title: The Cup That Was a Ring
form: 2
quote: "For sale: one ring, hardly worn. Holds a quarter of a litre."
by: "Small advertisement, Topolian evening paper"
---

On Tuesday, shortly after breakfast, Oliver became engaged to a cup. He had only wanted to know whether his finger would go through the handle. It did, as far as the knuckle and a little further, and then it would not come out again. While he was still pulling, the neighbours came in from the street, shook his free hand, and wished him joy of the ring.

::: {.verse}
**The Engagement**

| Oliver put his finger through
|     The handle of a cup.
| It went in well, as fingers do,
|     And would not come back up.
|
| The neighbours brought him cake and wine,
|     And sang beneath the tree:
| "We wish you joy, that ring is fine,
|     And when's the day to be?"
|
| "It is a cup," poor Oliver cried,
|     "It's made for milk and tea!"
| "That's just a dent," the folk replied,
|     "The hole is all we see."
:::

They were not joking. In Topolia nobody ever laughs about a ring, and everybody there holds that a cup and a ring are one and the same thing. Alice had wanted for days to know how that can be. She pushed the clay table closer.

## The clay moves

The clay was still soft, and that was why it had closed round the finger. Weyla did not pull. She pressed the bottom of the cup up with her thumb until the hollow for the tea was gone and the cup was a thick lump with a handle. Then she stroked the lump, a little at a time, into the handle, until the clay had the same thickness all round. She tore nothing off and stuck nothing together. The finger had been in the hole from the beginning to the end, and now it was wearing a ring.

![Figure 1. The cup is cut open and seen from the side. The hollow for the tea is only a dent, and it goes away. The hole with the finger stays.](figs/01-en.svg)

So the hollow that makes a cup a cup does not count. It has a bottom, and one can press it flat. A cup without a handle can be pressed into a ball in the same way. The hole in the handle goes *through*. That one can press a cup into a ring we have now seen. That nobody will ever press it into a ball is true as well, but no eye can look at all the ways in which people might try. The proof needs tools from a later volume, and we do not pretend to have it here.

The clay suggests the rule, but it is not the rule. For when is a thing that moves "the same" as before? Alice said it with crumbs. Each crumb of clay has a place in the cup and a place in the ring. This is a map $f$ from the points of the cup to the points of the ring, and it can do three things right:

- Each point of the ring comes from exactly one point of the cup. Nothing is left over and no two crumbs are pressed into one point. Such a map is called a **bijection**, and it has a way back, $f^{-1}$, which sends each crumb home.
- The way there is continuous: each open set in the ring has an open inverse image in the cup. This is what "not torn" means since tale 2.1.
- The way back is continuous too.

A map that does all three is a **homeomorphism**. If there is one between $X$ and $Y$, the two spaces are **homeomorphic**, and one writes $X\cong Y$. The first point forbids gluing, and the second forbids tearing. The third looks as if it had come along by mistake. We shall see that it earns its bread.

The three conditions say nothing about the way on which the clay went from cup to ring. Only the beginning and the end are compared. Oliver tested that at once with a second ring of clay. He cut it, tied a knot in it, and joined the same two ends again.

![Figure 2. A ring and a ring with a knot. Points with the same number are partners. No crumb has new neighbours.](figs/02-en.svg)

No kneading takes this knot out. That is a theorem, and we borrow it. But number the crumbs, and each has its partner, and beside the cut lie the same two neighbours as before. Where the clay passes over itself it does not touch itself, so nobody gets a new neighbour there either. The ring with the knot is homeomorphic to the ring without it. The knot is not a property of the ring. It belongs to the way in which the ring lies in the room. When a copy of one space lies in another like this, one speaks of an **embedding**, and the same ring can be embedded in the room with a knot or without one. If one can knead one thing into another without tearing and gluing, the two are homeomorphic. The other way round it need not be so.

## A strip with a bad way home

Now for the third condition. If each point has just one partner, and nothing tears on the way there, what could go wrong on the way back?

Weyla took a strip of brass. Its points are the numbers $t$ from $0$ to $1$, and $0$ belongs to it, but the last point $1$ has been filed off. She bent it to a circle, once round. The start stays at the seam, a quarter of the strip is a quarter of the circle, and the end arrives at the seam from the other side. Call this map $w$.

Each point of the circle has exactly one partner. The seam is the partner of $0$, and because $1$ is missing, no second point wants to sit there. And $w$ is continuous: bending moves neighbours to neighbours. Two of the three conditions hold. Now straighten the strip again, and watch the seam.

| Place on the circle, from the seam | Place on the strip |
|---|---:|
| 10 degrees above | 0.0278 |
| 1 degree above | 0.0028 |
| the seam | 0 |
| 1 degree below | 0.9972 |
| 10 degrees below | 0.9722 |

One degree above and one degree below the seam are neighbours on the circle. On the way home the one goes to the very beginning of the strip and the other to the very end. The way back is torn.

![Figure 3. The piece U is open in the strip. Its picture on the circle is not open at the seam. A dashed edge does not belong, a solid edge does.](figs/03-en.svg)

The open sets say it too. Let $U$ be the first quarter of the strip, from $0$ up to $\frac14$ without $\frac14$. It is open in the strip, for to the left of $0$ there is no strip and so nothing is missing. For the way back $w^{-1}$ we must ask which points of the circle come to $U$. It is a quarter of the circle, and the seam is its edge and belongs to it. But just below the seam there are points of the circle that are not in it. The seam has no room on that side, so this set is not open.

So the third condition does not follow from the first two. The smallest example of all has two points. Let each set of $\{0,1\}$ be open, and send each point to itself, into the space where only $\varnothing$, $\{1\}$ and $\{0,1\}$ are open. The way there is continuous, since from a list with all sets each map is. The way back asks for $\{0\}$, which is not on the second list.

## How to say no

Perhaps Weyla had only bent it clumsily, and a cleverer map would do? One can try for a hundred years, and to have found nothing proves nothing. To say "no" one needs a reason that holds for all maps at once.

Oliver found it with a pair of scissors. If he takes a point out of a circle, what is left is still in one piece. If he takes a point out of the middle of the strip, what is left falls into two. Now suppose there were a homeomorphism from the strip to the circle. It would carry the strip without its middle point to the circle without one point, there and back without a tear. But then the way back would bring something in one piece to something in two pieces, and that is a tear. So there is no such homeomorphism, neither a clumsy one nor a clever one.

![Figure 4. Take one point away and count the pieces.](figs/04-en.svg)

What "one piece" means exactly comes in Chapter 4. But the plan of the argument is ready for use: find something that every homeomorphism must keep, and show that one space has it and the other does not. Such a thing is called a **topological property**.

## The small room and the long road

"Then size will be kept at least," said Oliver, and he measured the pantry. It was two metres wide. He wrote $-1$ on the left wall, $0$ in the middle and $1$ on the right wall, and then he took the walls away in his mind, so that only the points between them were left. A road without an end can surely not be the same as this pantry. But Weyla wrote on the door:

$$f(x)=\frac{x}{1-|x|}$$

Here $|x|$ is the distance from the middle. The nearer $x$ comes to a wall, the smaller is the number under the line, and the further off one lands.

| Place in the pantry | 0 | 0.5 | 0.9 | 0.99 | 0.999 |
|---|---:|---:|---:|---:|---:|
| Place on the road | 0 | 1 | 9 | 99 | 999 |

There is a way back as well, $y\mapsto\dfrac{y}{1+|y|}$. From $99$ it goes to $\frac{99}{100}$, as it should. Both formulas are continuous, for nowhere does one divide by $0$. So the whole road fits in the pantry, and $(-1,1)\cong\mathbb R$. Whoever walks along the road, one metre at each step, has a partner in the pantry whose steps get shorter and shorter, and who never comes to the wall.

![Figure 5. The points of the pantry and their partners on the road. Near the walls the partners fly far apart.](figs/05-en.svg)

A circle without *one* point is an endless road too. Put a hoop upright, so that a line runs through its middle, and set one of Clara's lamps on its highest point. Each other point of the hoop lies on one ray of light, and this ray crosses the line in one place. That place is its partner. Only the point where the lamp stands has no partner, and it is the one that we leave out.

![Figure 6. The lamp stands at the top of the hoop. Each ray meets the hoop in one more point and the line in one place, and these two are partners.](figs/06-en.svg)

Let the hoop have radius $1$. The partner of the place $2$ is the point $\left(\frac45,\frac35\right)$. It is on the hoop, for $\frac{16}{25}+\frac{9}{25}=1$. It is also on the ray: from the lamp to this point the light goes $\frac45$ sideways and $\frac25$ down, which is two steps sideways for one step down, and so it meets the line at $2$. The further out the place, the nearer its partner is to the lamp. A little change of the point changes its place only a little, and the other way round, as long as one stays away from the lamp. Put the missing point back, and you have a circle, which is no road, for the scissors cut every road in two.

| A homeomorphism always keeps | It need not keep |
|---|---|
| the number of points, if it is finite | length, width, volume |
| which sets are open, which are closed | straight or bent, corners |
| into how many pieces a space falls | whether it fits in a pantry |
| what is left when one takes a point away | whether it is knotted in the room |

## The road so far

![Figure 7. How to decide whether two spaces are the same.](figs/07-en.svg)

"The same" has to behave like the word. Each space is homeomorphic to itself, by the identity. If $X\cong Y$ then $Y\cong X$, because the rule asks for both directions. And if $X\cong Y$ and $Y\cong Z$ then $X\cong Z$, because one continuous map after another is continuous, as we know from the machines. So all spaces fall into families, and Topolia needs only one name for each family. A Topolian who asks for a ring and is brought a cup has got what he ordered.

::: {.verse}
**There and Back**

| Each point has one, and only one,
| And nothing tears: is all now done?
| Not yet. Turn round, go home, and then
| Find neighbours side by side again.
|
| The strip of brass went round with grace
| And brought its ends round face to face.
| But homeward bound, the seam must part:
| The end lies far off from the start.
|
| The little room, the endless line,
| Go there and back, the match is fine.
| For long and straight we do not care.
| We ask who lies with whom, and where.
:::

Oliver kept the ring on until supper, when the clay was dry and it broke by itself. The engagement was at an end, and he bore it well.

Alice was still thinking about the strip. What had been wrong with it? An open piece, the first quarter, had been carried to a piece that was not open. In tale 2.1 she had learned not to look where the open sets go, but only where they come from. For the way home this seemed to be just what matters. Should one perhaps ask where the open sets go as well?

## The mathematical secret

> **Homeomorphism:** a bijection $f:X\to Y$ such that $f$ and $f^{-1}$ are both continuous. If there is one, $X$ and $Y$ are **homeomorphic**, $X\cong Y$.
>
> **The same with open sets:** a bijection $f$ is a homeomorphism exactly when, for each set $U$ in $X$, the set $U$ is open if and only if its image $f(U)$ is open.
>
> **An equivalence:** $X\cong X$. From $X\cong Y$ follows $Y\cong X$. From $X\cong Y$ and $Y\cong Z$ follows $X\cong Z$.
>
> **Continuous and bijective is not enough:** $w(t)=(\cos2\pi t,\ \sin2\pi t)$ from $[0,1)$ to the circle.
>
> **Two homeomorphisms:** $x\mapsto\dfrac{x}{1-|x|}$ from $(-1,1)$ to $\mathbb R$, and $(u,v)\mapsto\dfrac{u}{1-v}$ from the circle without $(0,1)$ to $\mathbb R$, with the way back
>
> $$t\mapsto\left(\frac{2t}{t^2+1},\ \frac{t^2-1}{t^2+1}\right).$$
>
> **Embedding:** a map $f:X\to Y$ that is a homeomorphism from $X$ to its image $f(X)$, which has the open sets of a part of $Y$.

How to read the signs: $[0,1)$ contains the numbers from $0$ to $1$, with $0$ and without $1$. In $(-1,1)$ both ends are missing. The arrow $\mapsto$ says where one point goes. For any set $V$ the sign $f^{-1}(V)$ means the inverse image, and only if $f$ is a bijection is there also a map $f^{-1}$ that goes back. The circle is the set of points $(u,v)$ with $u^2+v^2=1$, and the map of the lamp is called the **stereographic projection**. The bent strip is no embedding in the plane, although $w$ is continuous and no two points meet: its way back is torn.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Homeomorphism $X\cong Y$ | Crumbs with numbers, there and back | Say "the same" without a ruler |
| Kneading is only a hint | The ring with the knot | Do not confuse kneading with matching |
| The way back must be tested | One degree above and below the seam | Do not stop at a continuous bijection |
| Size is not kept | The road in the pantry | Know what topology does not see |
| Topological property | Scissors: take a point away and count | Prove that two spaces differ |
| A circle without a point | The lamp on the hoop | Unroll a circle, except for one point |

## Think about it

1. Find a homeomorphism from the open piece $(0,1)$ to the endless road $(0,\infty)$ of all positive numbers.
2. The letters T and O are drawn with thin lines. Show with the scissors that they are not homeomorphic. Is C homeomorphic to I?
3. Oliver finds a continuous bijection from a space $X$ to a space $Y$ and concludes that $Y$ must be the same as $X$. What must he still do? Give an example in which he is wrong.

::: {.answers}
**Answers.** 1. The map $x\mapsto\frac{x}{1-x}$ does it. It sends $\frac12$ to $1$ and $\frac9{10}$ to $9$. The way back is $y\mapsto\frac{y}{1+y}$, and both are continuous, because $1-x$ and $1+y$ are never $0$ here. 2. Take away the point of the T where the three strokes meet, and three pieces are left. Whichever point one takes from an O, one piece is left. So no homeomorphism can exist. C is homeomorphic to I: straighten it, and each point has its partner, there and back without a tear. 3. He must show that the way back is continuous. With the strip $[0,1)$ and the circle it is not. There no other map helps either, as the scissors have shown.
:::

## History notes

**"I see it, but I don't believe it."** In 1877 Georg Cantor wrote to Richard Dedekind that he had found a matching, one to one, between the points of the interval from $0$ to $1$ and the points of a space with any number of dimensions $p$. He added that he saw it but did not believe it. The points alone can thus not tell a line from a square. In our tale this is the reason why the first of the three conditions is not enough. Something must also keep the neighbours together, there and back.

*Source: J. J. O'Connor and E. F. Robertson, "Georg Cantor", MacTutor.*

**The word.** Henri Poincaré used the word homeomorphic in his paper Analysis situs of 1895, for figures "of the same form" from the point of view of this science. His rule was stricter than ours. The points must correspond one to one, and the functions that carry them there and back must have continuous derivatives. A corner would already be too much for him. The rule of this tale asks only that nothing tears, and so the outline of a square and a circle are the same.

*Source: H. Poincaré, Papers on Topology: Analysis Situs and Its Five Supplements, translated by J. Stillwell, § 2.*
