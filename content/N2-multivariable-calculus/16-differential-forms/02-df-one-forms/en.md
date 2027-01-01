---
title: A Thing That Eats Steps
form: 2
quote: "I only went from here to there. Had I known that somebody would read my steps, I would have taken better ones."
by: "A hiker, at the information desk"
---

Euclid had walked across the map, and now there was a bill for it.

Sevlumma had spread the map on the kitchen table as soon as there was room. She wanted to ink the last lines that night. The cat had got up from the wrapping paper, stretched himself, and gone over the paper mountains to the warmer side of the lamp. On the map he had set his paws down at the place $(1,2)$, and from there he had made a single step, 3 to the east and 1 to the north. On the slip of paper that Sevlumma laid before him there stood: *13*.

"Thirteen what?" asked Alice.

"Thirteen, for this step, at this place," said Sevlumma. "I have stood beside it."

And then she told them about the eaters. Everywhere out on the mountain, at each place, sits a small thing that nobody notices. It never leaves its place. It waits until somebody takes a step there, eats the step, and says a number. What does such a thing do inside, and how can it know a whole road, if it only ever knows one place?

## What the eater at (1, 2) says

Alice tried it out. At the place $(1,2)$ she gave the eater one step after the other, always there and nowhere else, and wrote down its answers.

| The step | The number | |
|---|---:|---|
| $(1,0)$, one to the east | $4$ | |
| $(0,1)$, one to the north | $1$ | |
| $(3,1)$, the cat | $13$ | $3\cdot4+1\cdot1$ |
| $(6,2)$, twice the cat | $26$ | twice as much |
| $(-3,-1)$, the cat going back | $-13$ | the same with minus |
| $(3,2)$, the cat and one more to the north | $14$ | $13+1$ |

The eater is fair. For twice the step it says twice the number, and for two steps put together it says the sum of the two numbers. In volume A1 such a thing was called linear. So two answers are enough to know all of them: 4 for each step to the east and 1 for each step to the north.

How does one write that down? For this we need two eaters of the plainest kind. The first looks only at how far a step goes to the east, and says that. It is called $dx$. The second says how far the step goes to the north, and is called $dy$. For the cat $dx$ says 3, and $dy$ says 1. Until now $dx$ stood at the end of an integral and looked like a very small number. Here it is a little thing that reads one number of a step, and the step may be as long as it likes. The eater at $(1,2)$ is then $4\,dx+1\,dy$: four times what the first one says, and once what the second says.

![Figure 1. The cat's step on the map and the bill for it. One eater reads the 3, the other reads the 1.](figs/01-en.svg)

At another place sits another eater. At $(x,y)$ the wind blows with the strength $y^2$ to the east and with $x$ to the north, and the eater there says how much the wind helps along the step. So Alice had the answer to her question: with the strength 4 the wind had helped the cat for 3 kilometres to the east, and with the strength 1 for 1 kilometre to the north, together 13. All the eaters are written in one line:

$$\omega=y^2\,dx+x\,dy.$$

![Figure 2. The eaters at four places get the same step, 3 to the east and 1 to the north, and each says something else. The step is drawn at a third of its length.](figs/02-en.svg)

At $(1,2)$ the line says $4\,dx+dy$, at $(2,1)$ it says $dx+2\,dy$ and makes 5 of the cat's step. At $(0,-1)$ only $dx$ is left, and it says 3. At $(0,0)$ it says 0 for every step. Such a line, with one linear eater at each place, is called a **form of degree 1**, or a **1-form**. The place goes into the letters $x$ and $y$ in front, and the step goes into $dx$ and $dy$.

## The eater that counts contour lines

One can also make a picture of an eater. Around $(1,2)$ draw all places that the step leads to if the eater says 1. These are the steps with $4\cdot\text{east}+1\cdot\text{north}=1$, and they end on a straight line. The steps for 2 end on the next line, which is parallel to it, and so on. Then one only has to look how many lines a step crosses.

![Figure 3. The eater 4 dx + dy, drawn as lines round its place. The cat's step starts at the line 0 and ends on the line 13.](figs/03-en.svg)

This looks like a map with contour lines, and there is an eater for which it really is one. On the map of the hut the height grows at the hut itself by 300 metres for each kilometre to the east, and just as much for each one to the north. The eater for the height is there $300\,dx+300\,dy$. Of the step $(0.1,\,0.1)$ it makes $30+30=60$ metres. The true height at $(0.1,\,0.1)$ is $1259.8$, which is $59.8$ more than at the hut. The eater only knows the slope at its own place. Its lines are straight, the contour lines of the map are bent, and the two agree only close to the hut. For a hundredth instead of a tenth it says 6 metres, and $5.9998$ is true.

This eater is called $df$, the **differential** of the height $f$:

$$df=\frac{\partial f}{\partial x}\,dx+\frac{\partial f}{\partial y}\,dy.$$

If one takes "how far east" as the height, so the function $x$ itself, its differential is $dx$. That is where the name comes from.

## A whole path in one bite

Then Oliver wanted to know what the eaters say about a whole path. He took the bent path $(t,\,t^2)$ from $(0,0)$ to $(1,1)$ and the eaters $y\,dx+x\,dy$, and since he does not like to waste time, he served the whole path in one bite, 1 to the east and 1 to the north, at the place where it begins. The eater at $(0,0)$ has a 0 in front of $dx$ and a 0 in front of $dy$. It ate everything up, and it said 0.

::: {.verse}
**Good Table Manners**

| Oliver brought a mile of road
|     And served it on one plate.
| He waited for the thing to count.
|     It only sat and ate.
|
| At last it said: "Nought." Where it sits
|     Two noughts are all it knows.
| It cannot taste the hill beyond
|     To which the long road goes.
|
| So cut your mile in little bites,
|     And serve each where it starts,
| And then, to know about the road,
|     Add up the many parts.
:::

The path leads through many places, and at each sits an eater of its own. So one has to cut the path into small bites and serve each bite at the place where it begins. With two bites it goes like this. The first, from $(0,0)$ to $(\frac12,\frac14)$, gives 0 again. The second begins at $(\frac12,\frac14)$, where $\frac14dx+\frac12dy$ sits, and it is the step $(\frac12,\frac34)$. That makes $\frac18+\frac38=\frac12$.

| Bites | $1$ | $2$ | $4$ | $10$ | $100$ |
|---|---:|---:|---:|---:|---:|
| Sum of all answers | $0$ | $0.5$ | $0.75$ | $0.9$ | $0.99$ |

![Figure 4. The path in one bite and in four bites. Each bite is served at its first point, and the number beside it is the answer.](figs/04-en.svg)

With $n$ bites the sum is $1-\frac1n$, for a reason that will be seen in a moment. The finer one cuts, the nearer it comes to 1. This number is called the integral of the form along the path. One can also reach it without cutting. At the time $t$ one stands at $(t,t^2)$, and there sits $t^2dx+t\,dy$. In a short time $dt$ one goes $1\,dt$ to the east and $2t\,dt$ to the north. The eater makes $t^2+2t^2=3t^2$ times $dt$ of it, and

$$\int_\gamma y\,dx+x\,dy=\int_0^1 3t^2\,dt=1.$$

The letter $\gamma$, a Greek g, is the name of the path. This is the line integral of Chapter 12, and now one knows what has been standing under its sign all the time.

Why exactly 1? These eaters count contour lines. The function $xy$ has the slopes $y$ and $x$, so $y\,dx+x\,dy$ is its differential. At the end $xy=1$, at the start $xy=0$, and the edge of the path says $1-0$. This is the first line of Alice's table from Tale 16.1. And the missing $\frac1n$? In each bite $xy$ really grows by a little more than the eater at its start says, namely by the step to the east times the step to the north. With $n$ bites each step to the east is $\frac1n$, and all steps to the north together are 1. So $\frac1n$ is missing in all.

Not all eaters count contour lines. Take $-y\,dx+x\,dy$, and walk once round the circle with radius 1. At the angle $t$ one stands at $(\cos t,\sin t)$ and goes $(-\sin t,\cos t)\,dt$. The eater makes $(\sin^2t+\cos^2t)\,dt=dt$ of it, and for the whole round this adds up to $2\pi$. But whoever comes back to where he started is as high as before, so the eater of a height would say 0 for the round. No height in the world has the differential $-y\,dx+x\,dy$.

![Figure 5. Left a path from the hollow to the summit: however it bends, the eaters of the height say 1600 less 800. Right the round on which every small step gives a little, always with plus.](figs/05-en.svg)

## Why not an arrow?

"Four and one," said Oliver. "I could have drawn that as an arrow, 4 to the east and 1 to the north."

One can do that, and the dot product of the arrow with the step gives 13 too. But Sevlumma had already had trouble with it. In her youth she had drawn a map on which everything was counted in half kilometres. On it the cat's step is no longer $(3,1)$, it is $(6,2)$. An arrow on the map is a kind of step too, so it also gets numbers twice as large, and $(4,1)$ becomes $(8,2)$. Then the dot product says $48+4=52$, and the cat would pay four times as much because somebody had changed the unit. An eater is rather a price for each kilometre, and half a kilometre costs half as much:

| Counted in | The step | The eater | The bill |
|---|---|---|---:|
| kilometres | $(3,1)$ | $4\,dx+1\,dy$ | $3\cdot4+1\cdot1=13$ |
| half kilometres | $(6,2)$ | $2\,dx+\frac12\,dy$ | $6\cdot2+2\cdot\frac12=13$ |

The bill stays the same. So for adding up along a path one takes the form. As long as one stays with the same ruler, one may go from one to the other: the field $(P,Q)$ and the form $P\,dx+Q\,dy$ have the same numbers.

## The road so far

![Figure 6. From one step to a whole path.](figs/06-en.svg)

Euclid had not paid. He lay on the bill. Under it there was still room for a few lines, and Sevlumma wrote them in such small letters as she uses for the names of brooks:

::: {.verse}
**The Small Print**

| One sits at every place there is
|     And waits for you to go.
| A price for east, a price for north:
|     That's all it has to know.
|
| Go twice as far, you pay it twice,
|     Go back, and it pays you.
| But for the same step somewhere else
|     Another price is due.
|
| A road is eaten bite by bite,
|     Each at its proper place.
| And if it counts the lines of height,
|     The ends decide the case.
:::

It had grown late, and the rest of the map was waiting. Alice was looking at the table, where the paper mountains lay flat. A step is a line, and it has no width. Whoever wants to sow a field, mend a roof or stretch a net needs two steps, one to each side. What does a thing do that waits for two steps before it says a number?

## The mathematical secret

> **1-form** on an open set $U$ of $\mathbb R^n$: $\omega=a_1\,dx_1+\dots+a_n\,dx_n$, where $a_1,\dots,a_n$ are functions on $U$. At the place $\mathbf x$ it makes of the step $\mathbf v=(v_1,\dots,v_n)$ the number $\omega(\mathbf x)(\mathbf v)=a_1(\mathbf x)\,v_1+\dots+a_n(\mathbf x)\,v_n$.
>
> **Building blocks:** $dx_i(\mathbf v)=v_i$. **Linear:** at each place $\omega(s\mathbf v+t\mathbf w)=s\,\omega(\mathbf v)+t\,\omega(\mathbf w)$.
>
> **Differential** of a function $f$ with continuous slopes: $df=\dfrac{\partial f}{\partial x_1}\,dx_1+\dots+\dfrac{\partial f}{\partial x_n}\,dx_n$.
>
> **Integral along a path** $\gamma$ from $t=a$ to $t=b$: $\displaystyle\int_\gamma\omega=\int_a^b\omega(\gamma(t))\bigl(\gamma'(t)\bigr)\,dt$.
>
> **Ends:** $\displaystyle\int_\gamma df=f(\gamma(b))-f(\gamma(a))$.

Read $\omega(\mathbf x)(\mathbf v)$ from left to right: the form, the place where it sits, the step that it eats. An open set is land without its fence, so that round each place there is a little room for steps. In $n$ directions a step has $n$ numbers, and $x_1,\dots,x_n$ are the names of the directions. The arrow $\gamma'(t)$ is the speed on the path at the time $t$, and the path must have such a speed, except perhaps at a few corners. The functions $a_i$ must be continuous on the path.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| 1-form | At each place somebody eats a step | Say what stands under the line integral |
| $dx$ and $dy$ | One number of the step is read | Build each 1-form from them |
| Linear | Twice the cat, twice the bill | Know all answers from two |
| Differential $df$ | Counting contour lines | Estimate a small climb |
| Integral along a path | Many bites, each at its place | Add up along a road |
| Form and arrow | The bill in half kilometres | Keep the same bill with another ruler |

## Think about it

1. What does $x\,dy-y\,dx$ say at the place $(1,1)$ about the step $(2,3)$?
2. Take $f(x,y)=x^2+3y$. What does $df$ say at $(2,5)$ about the step $(1,1)$, and by how much does $f$ really grow? Why are the two numbers not the same?
3. Feed $y^2dx+x\,dy$ with the bent path $(t,t^2)$ from $(0,0)$ to $(1,1)$, and then with the straight path $(t,t)$. Is there a height that has this form as its differential?

::: {.answers}
**Answers.** 1. At $(1,1)$ the form is $dy-dx$, and it says $3-2=1$. 2. The slopes are $2x=4$ and $3$, so $df$ says $4+3=7$. In truth $f$ grows from $19$ to $27$, which is $8$. The eater knows the slope at $(2,5)$, and on the way $2x$ has grown. 3. On the bent path $t^4+t\cdot2t$ is added, which gives $\frac15+\frac23=\frac{13}{15}$. On the straight path $t^2+t$ is added, which gives $\frac13+\frac12=\frac56$. If the form counted contour lines, both would give the same, because both paths have the same ends. So there is no such height.
:::

## History notes

**Formed from additions.** Élie Cartan was the son of a blacksmith in the French village of Dolomieu, and later he still helped at the bellows in the holidays. In a paper of 1899 on a problem of Pfaff he gave the first formal definition of a differential form. The historian Victor Katz calls it "purely symbolic": certain expressions that are formed by finitely many additions and multiplications from $dx$, $dy$, $dz$ and functions as coefficients. What such an expression does with a step is not said there. The eater that waits at a place is a later way to read the same signs.

*Source: J. J. O'Connor and E. F. Robertson, "Élie Joseph Cartan", MacTutor History of Mathematics.*
