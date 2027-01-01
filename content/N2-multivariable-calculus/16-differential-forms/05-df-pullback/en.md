---
title: Carry It Back to the Table
form: 2
quote: "We deliver everything to your home except the view. For the view you have to come yourself."
by: "A furniture shop below a pass"
---

Of the piece of mountain that Oliver had fetched into the kitchen, a puddle was left.

He had meant well. On Sevlumma's map one corner was still white: a strip of snow that lies like a ring round a rock, with radius 1 inside and radius 2 outside. She could not say how large it was. Oliver thought that a thing must lie on the table if one wants to add it up, and so he had gone out with a bucket.

"One leaves the mountain where it is," said Sevlumma, while she wiped up. "One takes only the question inside."

She put a baking tray on the table and laid squared paper into it. How can one ask a flat tray about a thing that is round? And who guarantees that the answer is right out there?

## A tray for round land

On the paper in the tray there are two directions as well, but they mean something else. To the right goes the distance $r$ from the middle of the rock, upwards the angle $\theta$. To each point of the paper belongs a place on the mountain, by the formula of Chapter 11:

$$\mathbf P(r,\theta)=(r\cos\theta,\ r\sin\theta).$$

Alice took the point with $r=2$ and with the angle for which $\cos\theta=0.6$ and $\sin\theta=0.8$. Out there this is the place $(1.2,\,1.6)$.

Now take a step on the paper, one to the right, so that only $r$ grows. Out there this is the step $(0.6,\,0.8)$, straight away from the rock. And a step up on the paper, so that only the angle grows, is out there the step $(-1.6,\,1.2)$. It points along the tangent of the circle and is 2 long, because at the distance 2 one walks 2 units for each unit of the angle. These numbers are the slopes of the two formulas, by $r$ and by $\theta$: the columns of the Jacobian matrix from Chapter 5.

![Figure 1. Left the paper in the tray, right the mountain. The two steps on the paper become two arrows outside, and the blue one touches the circle.](figs/01-en.svg)

Out there sit the eaters, $dx$ and $dy$. They only eat steps on the mountain. So Alice sent them her steps, and they sent back numbers.

| Step on the paper | Step on the mountain | $dx$ says | $dy$ says |
|---|---|---:|---:|
| $(1,0)$ | $(0.6,\,0.8)$ | $0.6$ | $0.8$ |
| $(0,1)$ | $(-1.6,\,1.2)$ | $-1.6$ | $1.2$ |

Whoever sits at the table does not notice anything of the way there and back. For him a thing sits on the paper that eats a step on the paper and says a number, in the first case $0.6\,dr-1.6\,d\theta$ and in the second $0.8\,dr+1.2\,d\theta$. Professor Abel, who was wringing out the cloth, told them the name for it. The form on the paper is called the **pullback** of the form out there, and one writes $\mathbf P^*dx$. The star says: send the step out, and bring the number in.

::: {.verse}
**Room for a Mountain**

| The mountain was too big to bring,
|     The door was far too small.
| So bring the question in, and leave
|     The snow and rocks and all.
|
| You make a step upon the tray
|     And send it up the hill.
| It's eaten there, and back there comes
|     The number on the bill.
:::

## Where the r comes from

For the size of the strip $dx\wedge dy$ is needed. Both parts are on the paper already, so one only has to open brackets, as in Tale 16.3:

$$(0.6\,dr-1.6\,d\theta)\wedge(0.8\,dr+1.2\,d\theta)=(0.72+1.28)\,dr\wedge d\theta=2\,dr\wedge d\theta.$$

A 2 comes out, and $r$ was 2. With letters instead of numbers it goes the same way. From $x=r\cos\theta$ follows $dx=\cos\theta\,dr-r\sin\theta\,d\theta$, from $y=r\sin\theta$ follows $dy=\sin\theta\,dr+r\cos\theta\,d\theta$, and the wedge product is

$$dx\wedge dy=r(\cos^2\theta+\sin^2\theta)\,dr\wedge d\theta=r\,dr\wedge d\theta.$$

In Chapter 11 one had to look at small pieces of a ring to find the factor $r$. Here it drops out of the brackets by itself. Alice made the test all the same. A small square on the paper, $0.1$ by $0.1$ at $r=2$, is out there a piece of ring with the area $\frac12(2.1^2-2^2)\cdot0.1=0.0205$. The form says $2\cdot0.01=0.02$, and for a smaller square the two come closer together.

Now the strip of snow. On the paper it is a rectangle, $r$ from 1 to 2 and $\theta$ from 0 to $2\pi$, and its area there is about $6.28$. But one must not add up 1 for each small square, one must add up $r$:

$$\int_0^{2\pi}\int_1^2 r\,dr\,d\theta=2\pi\cdot\tfrac32=3\pi\approx9.42.$$

![Figure 2. The strip of snow on the paper and outside. The further out a small square lies, the larger its piece of ring is.](figs/02-en.svg)

## The same road by another clock

A road can be brought in as well. Then the tray is only a ruler, and on it stands the time. The road $(t,t^2)$ with the form $y\,dx+x\,dy$ was done in Tale 16.2, and on the ruler the form was $3t^2dt$. What if somebody walks the same road by another clock, at first slowly and then faster? Let his time be $s$, with $t=s^2$. Then he is at $(s^2,s^4)$, and with $dx=2s\,ds$, $dy=4s^3ds$ the form on his ruler is $s^4\cdot2s\,ds+s^2\cdot4s^3\,ds=6s^5\,ds$.

| Clock | Where one is at half time | Form on the ruler | Sum from 0 to 1 |
|---|---|---|---:|
| $t$ | $(0.5,\,0.25)$ | $3t^2\,dt$ | $1$ |
| $s$, with $t=s^2$ | $(0.25,\,0.0625)$ | $6s^5\,ds$ | $1$ |

![Figure 3. The same road with the dots of two clocks, ten dots each. The distances between the dots are different, the sum is the same.](figs/03-en.svg)

It had to be so. If one writes $t=s^2$ and $dt=2s\,ds$ into $3t^2dt$, the result is $3s^4\cdot2s\,ds=6s^5ds$. That is the substitution rule from volume N1, which in school one learns as a trick. Here it says: one may carry the form from the road to the ruler of $t$ and from there to the ruler of $s$, or straight to the ruler of $s$. The result is the same.

## The glass map

For the last check Sevlumma fetched the map that she had drawn on glass, so that one could lay it over the paper. Oliver laid it over, and the strip came out as $-3\pi$.

He laid it down once more, and calculated it once more. It was still $-3\pi$, as if there were less than no snow up there. Then Euclid walked across the glass, and his paw prints were on the wrong side: the glass was lying with its back up.

Turned over, east becomes west, so the map is $(x,y)\mapsto(-x,y)$, and $dx$ becomes $-dx$. Therefore $dx\wedge dy$ becomes $-dx\wedge dy$.

![Figure 4. The glass map from the front and from the back. The round arrow turns counterclockwise on the left and clockwise on the right.](figs/04-en.svg)

In Chapter 11 there were bars round the determinant, and they threw away such a minus. A form keeps it. In general, take a flat piece of paper whose two directions are called $u$ and $v$, and any map from it into the land of $x$ and $y$. Then $dx\wedge dy$ becomes the determinant of the Jacobian matrix times $du\wedge dv$, without bars. So one has to say beforehand which side of the map is up. If the determinant is positive everywhere, and no two points of the paper lie on the same place, then the sum on the paper is the sum out there. If it is negative everywhere, one gets the opposite number.

## First the mill or first the tray?

One more thing must be certain. The mill from Tale 16.4 stands in the kitchen. Does it make a difference whether one grinds out there and carries the flour in, or whether one carries the grain in and grinds here?

Alice tried it with the height $x^2y$ at the same place as before, $r=2$. *First grind:* this gives $2xy\,dx+x^2\,dy$, and at $(1.2,\,1.6)$ it is $3.84\,dx+1.44\,dy$. Carried in, this becomes $3.84\,(0.6\,dr-1.6\,d\theta)+1.44\,(0.8\,dr+1.2\,d\theta)$, and that is $3.456\,dr-4.416\,d\theta$. *First carry in:* the height is $r^3\cos^2\theta\sin\theta$. Its slope by $r$ is $3r^2\cos^2\theta\sin\theta=3.456$, and its slope by $\theta$ is $r^3(\cos^3\theta-2\cos\theta\sin^2\theta)=-4.416$.

![Figure 5. Two ways from the height on the mountain to the slopes on the paper. Both end at the same form, and the last box shows it at the place with r = 2 and cos θ = 0.6.](figs/05-en.svg)

For a height this is the chain rule from Chapter 5. In particular $x$ and $y$ are heights. So $dx$ is carried in as $d(r\cos\theta)$ and $dy$ as $d(r\sin\theta)$.

For a form that already eats a step, Alice took $x\,dy$. *First grind:* this gives $dx\wedge dy$, and carried in

$$d(r\cos\theta)\wedge d(r\sin\theta).$$

*First carry in:* this gives $r\cos\theta\;d(r\sin\theta)$, a height times a form. By the product rule of Tale 16.4 the mill makes two pieces of it:

$$d(r\cos\theta)\wedge d(r\sin\theta)+r\cos\theta\;d\,d(r\sin\theta).$$

In the second piece something goes through the mill twice, so it is 0. The first piece is the same as before, and the brackets make $r\,dr\wedge d\theta$ of it. Every other form is a sum of such pieces, with a height in front and some $dx$ and $dy$ behind. In each of them only the height in front is ground, and the rest gives 0. So the two orders always agree.

## The road so far

![Figure 6. From the steps on the paper to the sum outside.](figs/06-en.svg)

The last white corner got its number, $9.42$, and the puddle was dry. Sevlumma wrote the recipe on the edge of the squared paper:

::: {.verse}
**How to Carry It In**

| Where you read x, write what it is
|     In letters of the tray,
| And do the same with dx too,
|     Then throw the x away.
|
| The factor r need not be learned,
|     It comes out on its own
| When all the brackets are undone
|     And every nought is thrown.
|
| Go fast or slow along the road,
|     The sum remains the same.
| But turn the map, and all the land
|     Has minus in its name.
:::

Now it was past midnight. A road could be brought onto a ruler and a ring onto a tray, and so could each bent piece for which one has a map from flat paper. So only one question remained, and it was about straight things. How does one prove the sentence on the label for a flat square, or for a cube?

## The mathematical secret

> **Pullback:** let $\boldsymbol\varphi=(\varphi_1,\dots,\varphi_n)$ be a smooth map from $U\subseteq\mathbb R^m$ into $V\subseteq\mathbb R^n$. For $\omega=\sum_I a_I\,dy_I$ on $V$ is $\boldsymbol\varphi^*\omega=\sum_I a_I(\boldsymbol\varphi(\mathbf x))\,d\varphi_{i_1}\wedge\dots\wedge d\varphi_{i_k}$.
>
> **What it says:** for the steps $\mathbf v_1,\dots,\mathbf v_k$ at $\mathbf x$ the form $\boldsymbol\varphi^*\omega$ gives the number that $\omega$ gives at $\boldsymbol\varphi(\mathbf x)$ for the steps $D\boldsymbol\varphi(\mathbf x)\,\mathbf v_1$ to $D\boldsymbol\varphi(\mathbf x)\,\mathbf v_k$.
>
> **Round map:** $\mathbf P^*(dx\wedge dy)=r\,dr\wedge d\theta$.
>
> **Two rules:** $\boldsymbol\varphi^*(\alpha\wedge\beta)=\boldsymbol\varphi^*\alpha\wedge\boldsymbol\varphi^*\beta$ and $\boldsymbol\varphi^*(d\omega)=d(\boldsymbol\varphi^*\omega)$.
>
> **Change of variables:** if $m=n$, $\boldsymbol\varphi$ is smooth and one to one and the inverse map is smooth too, and $\det D\boldsymbol\varphi>0$ everywhere, then $\displaystyle\int_{\boldsymbol\varphi(K)}\omega=\int_K\boldsymbol\varphi^*\omega$ for each region $K$ of the paper, such as a closed box, and each continuous $n$-form $\omega$. If $\det D\boldsymbol\varphi<0$ everywhere, the right side gets a minus.

Smooth means that one may take slopes as often as one likes. The $D$ in $D\boldsymbol\varphi(\mathbf x)$ stands for the Jacobian matrix, and this matrix turns a step on the paper into a step outside. The integral of $g\,dx_1\wedge\dots\wedge dx_n$ over a region is the ordinary integral of $g$ from Chapter 10, as long as the directions stand in this order. That the last line holds for each such map was the theorem of Chapter 11. At the strip of snow the two edges $\theta=0$ and $\theta=2\pi$ lie on one line out there. That a line has no area is the reason why this does no harm.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Pullback | The question comes in, the mountain stays out | Calculate on flat paper |
| Steps go out | The step is sent and the number comes back | Know what $\boldsymbol\varphi^*\omega$ says |
| $r\,dr\wedge d\theta$ | The brackets give the $r$ | Add up on round land |
| Another clock | The same road with other dots | Know that the speed does not matter |
| No bars | The glass map lies on its face | Keep the sign of the side |
| Mill and tray | Both orders, the same flour | Choose the easier way |

## Think about it

1. Carry $x\,dy$ back by the map $(u,v)\mapsto(u^2,uv)$.
2. Carry $dx\wedge dy$ back by the map $(u,v)\mapsto(u+v,u-v)$. Does this map lie with its face up?
3. Fold the strip $-1\le u\le1$, $0\le v\le1$ with $(u,v)\mapsto(u^2,v)$. What is $dx\wedge dy$ on the paper, and what is its sum? Why is it not the area out there?

::: {.answers}
**Answers.** 1. $x$ becomes $u^2$, and $dy$ becomes $v\,du+u\,dv$. Together $u^2v\,du+u^3\,dv$. 2. $(du+dv)\wedge(du-dv)=-du\wedge dv+dv\wedge du=-2\,du\wedge dv$. It lies face down, and it makes areas twice as large. 3. It becomes $2u\,du\wedge dv$, and the sum is 0, because the left half gives $-1$ and the right half $+1$. Out there lies the square from 0 to 1 with area 1. The paper covers it twice, once with the back up, and so the map is not one to one.
:::

## History notes

**The best in Germany.** Johann Friedrich Pfaff looked in a work of 1814 and 1815 for simple shapes to which one can bring expressions like $a_1\,dx_1+\dots+a_n\,dx_n$ by a change of variables. Others carried this work further for a long time. Gauss had attended his lectures and had even lived in his house. Hans Samelson tells of a French mathematician who was asked about the best mathematician in Germany and answered: Pfaff. When he was asked about Gauss, he said that Gauss was the best mathematician in all of Europe.

*Source: H. Samelson, "Differential Forms, the Early Days; or the Stories of Deahna's Theorem and of Volterra's Theorem", The American Mathematical Monthly 108 (2001), pp. 522 to 530; J. J. O'Connor and E. F. Robertson, "Johann Friedrich Pfaff", MacTutor History of Mathematics.*
