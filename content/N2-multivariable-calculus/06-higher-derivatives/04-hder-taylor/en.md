---
title: The Board Gets a Bend
form: 2
quote: "I used to be a straight character. Then I met a mountain."
by: "A plank, after one week on the summit"
---

If one lays a plank on a round heap of snow and a cat on the plank, the cat can see all four directions without moving a paw. Oliver had built the heap on the summit and laid the plank on it to serve as a bench. It touched the heap in one point, and when Euclid the cat jumped onto the middle, it began to turn like the needle of a compass. Euclid looked at the east, at the south and at the west with the same calm face, and when the north came by for the second time it closed its eyes.

Alice lay down in the snow and looked under the plank. Close to the middle there was no gap to be seen. Towards the ends one could put first a hand, then a whole boot into it.

The snow warden had the same trouble with the whole mountain. On the slope, 100 metres east and 100 metres north of the summit, she wanted to put up a pole with its exact height painted on it. There was fog, and she could not go and measure. All she had was the signpost on the summit. Can one tell from the numbers at one place how high the ground is somewhere else?

## What the flat board says

On the large map of the hut one counts in kilometres. The summit lies at $(1,1)$ and is 1600 metres high. The post says that the slopes are 0 to the east and 0 to the north. So the flat board that fits there, the tangent plane of Chapter 4, is level, and for the place $(1.1,1.1)$ it gives the height 1600.

In summer, without fog, the warden had measured the whole mountain. The height is

$$1600-300(u^2+v^2)-100(u^3+v^3),$$

if one goes $u$ kilometres east and $v$ kilometres north from the summit. We use this rule only to check the guesses. At $u=v=0.1$ it gives $1600-6-0.2=1593.8$.

| Step east and north | True height | Flat board | The board is too high by |
|---|---:|---:|---:|
| 200 m | 1574.4 | 1600 | 25.6 m |
| 100 m | 1593.8 | 1600 | 6.2 m |
| 50 m | 1598.475 | 1600 | 1.525 m |

If the step is halved, the mistake becomes about four times as small. So it behaves like the square of the step. The mountain bends away under the board. The post knows how much it bends, for there are four small numbers on it: the bends $-600$ to the east and $-600$ to the north, and twice 0 for the mixed derivatives. Nobody had used them yet.

## Where the one half comes from

Oliver knew what to do. The bend east is $-600$, so after a tenth of a kilometre the slope is $-600\cdot0.1=-60$ metres for each kilometre. That makes 6 metres down, and to the north it is the same. So the pole stands at $1600-12=1588$.

That is as much too low as the flat board was too high, or nearly so. He had walked the whole way with the slope that is there only at its end. At the beginning the slope is 0. In between it grows evenly, and so on average it is half of what it is at the end.

![Figure 1. The slope along the way, for a bend b. The climb is the area under the line.](figs/01-en.svg)

In general: with the bend $b$, the slope after the way $t$ is $bt$. On average it is $\frac{bt}{2}$, and on the way $t$ one climbs $\frac{bt}{2}\cdot t$. So a bend brings the climb

$$\frac12\,b\,t^2.$$

For the pole this is $\frac12\cdot(-600)\cdot0.1^2=-3$ metres to the east and the same to the north. Together that gives $1600-3-3=1594$. The true height is 1593.8. From one single place, without leaving it, Alice had told the height of a place about 140 metres away with a mistake of 20 centimetres.

![Figure 2. The mountain in section, from the summit towards the northeast. Blue is the flat board, orange the bent one. Each step goes equally far east and north. Heights are drawn four times too large.](figs/02-en.svg)

The heap under the plank is much rounder than the mountain. One metre from the middle there is room for a boot. On the mountain itself the same sum gives $\frac12\cdot600\cdot0.001^2=0.0003$ metres for a walk of one metre to the east, so there the gap is thinner than a fingernail. After 100 metres it is 3 metres.

## Round the corner

On the summit the mixed numbers are 0, and so one could simply add the east and the north. At the warden's first post they are not. This is the place $(1,2)$ of her slope $x^3y+y^2$, where she counts in ropes of 100 metres. There the slopes are 6 and 5, the bends are 12 and 2, and the mixed derivative is 3.

Alice goes $h$ to the east and then $k$ to the north. The first leg has the slope 6 at its beginning and the bend 12. So it climbs $6h+\frac12\cdot12\,h^2$. At the corner the slope north is no longer 5. For each rope to the east it has grown by 3, so now it is $5+3h$. The second leg climbs $(5+3h)k+\frac12\cdot2\,k^2$.

For $h=0.1$ and $k=0.2$ the legs bring $0.66$ and $1.10$, together $1.76$. The flat board says $1.6$, and by the rule of the slope the climb is $1.7682$.

![Figure 3. The way round the corner on the map. At the corner the slope to the north is no longer 5 but 5.3. This is the work of the mixed derivative.](figs/03-en.svg)

If one puts letters in place of the numbers, one can read off what each of the numbers on a post is good for:

$$\begin{gathered}f_x h+f_y k\\{}+\tfrac12f_{xx}h^2+f_{xy}\,hk+\tfrac12f_{yy}k^2.\end{gathered}$$

The mixed term has no one half, and that looks untidy. But on the post there are two mixed numbers, $f_{xy}$ and $f_{yx}$, and by Schwarz's theorem of 6.2 they are equal. If we split $f_{xy}hk$ into two halves, each of them gets one, and all four small numbers are treated alike. That is how the formula is usually written:

$$\begin{gathered}T_2(h,k)=f+f_xh+f_yk\\{}+\tfrac12\left(f_{xx}h^2+2f_{xy}hk+f_{yy}k^2\right).\end{gathered}$$

This is the **Taylor polynomial of degree 2** of $f$ at the chosen place: the height there, the flat board, and then the bend. All the derivatives are taken at this one place, and only $h$ and $k$ move. Its graph is the bent board. It has the same height, the same slopes and the same four small numbers as the ground.

## How good is the bent board?

It is not exact, for it assumes that the four small numbers are the same on the whole way. In truth they change too. Suppose that on the way round the corner they differ from the numbers on the post by at most $d$. Then there are three mistakes, for $h$ and $k$ not below 0:

- On the first leg the slope is wrong by at most $dt$ after a way $t$. By the same triangle as before the climb is wrong by at most $\frac12dh^2$.
- At the corner the slope north is wrong by at most $dh$. This is carried along the whole second leg, and it makes at most $dh\cdot k$.
- On the second leg the bend north is wrong, and that makes at most $\frac12dk^2$.

Together this is at most $\frac12d\,(h+k)^2$. If the ground belongs to the class $C^2$ of 6.3, its second derivatives do not jump. So for shorter and shorter steps $d$ goes to 0. This is the promise of the bent board: its mistake is small even when it is compared with the square of the step. The flat board can promise only that its mistake is small compared with the step itself.

| Step east and north | Flat board misses by | Bent board misses by |
|---|---:|---:|
| 200 m | 25.6 m | 1.6 m |
| 100 m | 6.2 m | 0.2 m |
| 50 m | 1.525 m | 0.025 m |

The last column even becomes eight times as small when the step is halved. What is still missing, the true height minus the bent board, is called the **Taylor remainder**.

There is an exact form as well. For this we leave the corner and walk straight from the summit to the pole. On this way the bends change little by little from $-600$ to $-660$. At one place they are $-620$, and there the formula gives $1600-3.1-3.1=1593.8$, without any mistake.

Such a place always exists. On a straight way the three different second derivatives work together as one number, the bend along the way:

$$q=f_{xx}h^2+2f_{xy}hk+f_{yy}k^2.$$

With the smallest $q$ on the way the formula gives too little or just enough. With the largest $q$ it gives too much or just enough. And $q$ does not jump, so it takes each value in between, and one of them is just right.

## Where no board lies well

Oliver's first sledge run from 6.3 was level up to the joint and after it climbed by $\frac{x^2}{4}$. What bend shall the board have at the joint? With the bend 0 it fits on the left and misses on the right by a quarter of the square of the step. With the bend $\frac12$ it is the other way round. With any bend in between it misses on both sides. The run is not in $C^2$ there, and no polynomial of degree 2 keeps the promise.

![Figure 4. The joint of the sledge run. The board with the bend 0 is right only on the left, the board with the bend one half only on the right.](figs/04-en.svg)

The other limit is the distance. Two kilometres west and two kilometres south of the summit is a hollow, 800 metres above the sea. There the board says $1600-1200-1200=-800$. The promise is only about steps that become small.

![Figure 5. The whole section from the hollow to the summit and beyond. Far from the summit the bent board dives below the sea.](figs/05-en.svg)

## What one sees in the bend

At a place where both slopes are 0 the flat board is level, and the four small numbers tell the shape. On this mountain the mixed numbers are 0 everywhere. At the summit both bends are $-600$. So the board goes down in every direction, and it is a hat. In the hollow both are 600, and it is a bowl. On the pass at $(1,-1)$ the bend to the east is $-600$ and the bend to the north $600$. There the board goes down to the east and to the west and up to the north and to the south, like a saddle.

Where the mixed number is not 0, one has to look at it too. If it is large enough, even two negative bends make a saddle.

![Figure 6. Three places with the slope 0 and their bent boards: a hat on the summit, a bowl in the hollow and a saddle on the pass.](figs/06-en.svg)

The bent board also helps where there is no mountain at all. At $(0,0)$ the function $e^x\cos y$ has the value 1, the slopes 1 and 0, the bends 1 and $-1$, and 0 for the mixed derivative. So near this place it is about

$$1+x+\tfrac12\left(x^2-y^2\right).$$

At $(0.1,0.2)$ that is $1+0.1+0.005-0.02=1.085$, and one can do it in one's head. The flat board says 1.1, and a machine gives the value $1.08314$. In the same way one replaces a difficult function by one that consists only of sums and products, for as long as one stays near.

## The road so far

![Figure 7. From a plank that turns to a board that fits. The one half comes from the triangle, the mixed term from the corner.](figs/07-en.svg)

The warden hung the plank over the soup pot for an hour. Then she bent it over her knee until it had the bend of the heap. When the fog lifted, she found the 1594 on her pole 20 centimetres too high, and said that one could live with that. The plank lay on the heap as if it had grown there. Euclid sat on it, waited for the south and got down in disappointment.

::: {.verse}
**The Cat on the Plank**

| The plank was flat. The heap was not.
| They shared a single, lonely spot.
| The cat climbed on and did not care.
| It turned, and saw things everywhere.
|
| Then someone steamed the plank a bit
| And bent it, and it came to fit.
| It lay as still as boards can lie.
| The cat got off and wondered why.
|
| But do not walk a mile or so:
| The hill stays up, the board dives low.
| It only learned one place by heart,
| And farther off the two must part.
:::

Twenty centimetres were still missing, and Oliver did not want to live with them. The bends change too, so let the next board know that as well. He began to write: the change of $f_{xx}$ to the east, the change of $f_{xx}$ to the north, the change of $f_{xy}$ to the east, and soon he needed a second sheet. Does one really need eight new terms, and sixteen after them? And who will keep order among so many letters?

## The mathematical secret

> Let $f$ be of the class $C^2$ near the point $(a,b)$. All derivatives without another note are taken at $(a,b)$.
>
> **The Taylor polynomial of degree 2** of $f$ at $(a,b)$ is
>
> $$\begin{gathered}T_2(h,k)=f+f_xh+f_yk\\{}+\tfrac12\left(f_{xx}h^2+2f_{xy}hk+f_{yy}k^2\right).\end{gathered}$$
>
> **The promise.** If $(h,k)$ goes to $(0,0)$, then
>
> $$\frac{f(a+h,b+k)-T_2(h,k)}{h^2+k^2}\to0.$$
>
> **The exact form.** If the straight way from $(a,b)$ to $(a+h,b+k)$ lies in the region where $f$ is of the class $C^2$, then there is a place $c$ on this way with
>
> $$\begin{gathered}f(a+h,b+k)=f+f_xh+f_yk\\{}+\tfrac12\left(f_{xx}(c)h^2+2f_{xy}(c)hk+f_{yy}(c)k^2\right).\end{gathered}$$
>
> For more variables one writes the step as a column $\mathbf h$ and the second derivatives as the Hessian matrix $H$. Then the last part is $\tfrac12\,\mathbf h^{\mathsf T}H\,\mathbf h$.

How to read the signs: $T_2$ is the height of the bent board, and the small 2 is its degree. $h$ and $k$ are the steps to the east and to the north. $f_{xx}(c)$ is the bend at the place $c$. $\mathbf h^{\mathsf T}$ is the column $\mathbf h$ written as a row. In two variables $\mathbf h^{\mathsf T}H\,\mathbf h$ is exactly what stands in the brackets above. At the warden's first post, with the step $(0.1,0.2)$, it is $12\cdot0.01+2\cdot3\cdot0.02+2\cdot0.04=0.32$. The half of it, $0.16$, leads from the $1.6$ of the flat board to $1.76$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The flat board misses by a square | A plank that turns on the heap | See that slopes alone do not suffice |
| The one half | The triangle under the slope | Understand $\frac12bt^2$ |
| The mixed term | At the corner the slope is another one | Steps that do not go straight east or north |
| Taylor polynomial of degree 2 | The plank over the soup pot | Calculate nearby values from one place |
| The mistake | 1.6 m, then 0.2 m, then 0.025 m | Know how far one may trust the board |
| Limits | The joint, and the board below the sea | Ask for $C^2$, and stay near |
| Hat, bowl, saddle | Three boards without a slope | Recognise summits, hollows and passes |

## Think about it

1. Find the Taylor polynomial of degree 2 of $\sin(x+2y)$ at $(0,0)$. What happens to the bends?
2. For $x^2y$ at $(1,1)$ the derivatives are $f=1$, $f_x=2$, $f_y=1$, $f_{xx}=2$, $f_{xy}=2$ and $f_{yy}=0$. What does the bent board say for the step $(0.1,0.2)$, and by how much is it wrong?
3. Oliver bends a second plank for a round dent in the snow and lays it on the heap by mistake. What does Euclid notice?

::: {.answers}
**Answers.** 1. At $(0,0)$ the slopes are 1 and 2. All second derivatives are numbers times $-\sin0$, so they are 0. The polynomial is $x+2y$: here the flat board is at the same time the bent one. 2. It says $1+0.2+0.2+\frac12(0.02+2\cdot2\cdot0.02+0)=1.45$. The value is $1.1^2\cdot1.2=1.452$, so it is wrong by 0.002. 3. In a dent the bend is positive, and on the heap it is negative. So the ends of this plank point upwards. It touches the heap in one point only and turns again. Euclid is content.
:::

## History notes

**Two in a coffeehouse.** On 26 July 1712 Brook Taylor wrote to John Machin about a discovery. What had brought him to it, he said, was a remark that Machin had made in Child's Coffeehouse. In 1715 the result was printed in a book of Taylor's. Others had had forms of it before him, among them James Gregory, Newton, Leibniz and Johann Bernoulli. How important it was, people saw only when Lagrange pointed it out in 1772. That one can read the surroundings of a place from the derivatives at the place had been in print for 57 years by then.

*Source: J. J. O'Connor and E. F. Robertson, "Brook Taylor", MacTutor.*
