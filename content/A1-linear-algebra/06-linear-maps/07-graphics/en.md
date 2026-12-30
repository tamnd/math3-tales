---
title: The Village inside the Screen
form: 2
quote: "The whole village moved house this morning. East is still where I left it."
by: "The weathercock on the bell tower"
---

The bell tower of Red Roof Village fell over shortly after four, and nobody in the village noticed.

It was Alice's village, and it stood on a screen. The screen was the front of a wooden box with a keyboard, which Edmund the locksmith had once taken in payment for two keys and a padlock. All afternoon Alice had typed in the corners of her houses. Each corner was a list of two numbers, the steps to the right and the steps up, counted from the foot of the lamp post in the square. The box drew the lines from corner to corner. Then she went to fetch some tea, and Oliver sat down at the keys. He had always wanted to see a tower fall. There was a gate called *quarter turn*, and he sent the tower through it.

| Corner of the tower | Before | After |
|---|---|---|
| Foot on the left | $(2,0)$ | $(0,2)$ |
| Foot on the right | $(3,0)$ | $(0,3)$ |
| Edge of the roof on the right | $(3,4)$ | $(-4,3)$ |
| Top | $(2.5,5)$ | $(-5,2.5)$ |
| Edge of the roof on the left | $(2,4)$ | $(-4,2)$ |

The tower did lie on its side now. But it lay on the other side of the lamp post, two steps up in the air, and nothing held it there. Euclid, the black cat, walked round the box and looked behind it.

![Figure 1. The village before and after. The tower has fallen, but it lies in the air on the other side of the lamp post.](figs/01-en.svg)

What had the gate done to the tower? And how do you make a tower fall so that it lies on the ground afterwards?

## Only the corners

Oliver had not moved a single stone. He had sent five lists of numbers through a linear gate. Such a gate takes the points of a straight line to points of a straight line, or crushes them all into one dot. So it is enough to send the corners and to draw the lines again on the far side. A wall has more points than anyone can type, but the box only needs its two ends.

Each gate in the box has a matrix, as at Edmund's: the first column says where $(1,0)$ goes, and the second says where $(0,1)$ goes. In a quarter turn against the clock, the arrow to the right becomes the arrow up, and the arrow up becomes the arrow to the left.

$$R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$$

The corner $(3,4)$ therefore goes to $3(0,1)+4(-1,0)=(-4,3)$. It works in the same way for every other angle $\theta$. The arrow to the right has the length $1$, and after the turn it stands at the angle $\theta$. Its steps to the right and up are then called $\cos\theta$ and $\sin\theta$. That is the first column. The arrow up is always a quarter turn further on, and we have seen what a quarter turn does: it sends $(3,4)$ to $(-4,3)$, and any $(a,b)$ to $(-b,a)$. So the second column is $(-\sin\theta,\cos\theta)$.

There were more keys. Alice had tried them all on a small house.

| Gate | Matrix | What becomes of the house |
|---|---|---|
| Turn | $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | It lies on its side |
| Stretch | $\begin{pmatrix}2&0\\0&1\end{pmatrix}$ | It is twice as wide |
| Lean | $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ | Each point goes to the right by its own height |
| Mirror | $\begin{pmatrix}-1&0\\0&1\end{pmatrix}$ | Right and left are exchanged |
| Flatten | $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ | Only the line on the ground is left |

![Figure 2. The same small house after each of the five gates. The dashed house is the one that went in.](figs/02-en.svg)

No gate of this kind can bend a wall, because lines stay lines. For a round tower Alice would have to type in many short walls.

::: {.verse}
**The Tower**

| The tower lies flat with its bell in the sky,
| And no one has noticed, and no one asks why.
| Its corners are numbers, and numbers don't fall.
| They walk through a gate and come out, that is all.
| So turn them all back through the gate, one, two, three,
| And the tower will stand as it stood before tea.
:::

## One matrix for many gates

Alice came back with the tea, looked at the screen, and turned the tower back. She did not scold him. She was already wondering what happens when one uses two gates.

Oliver thought that the order made no difference, as with sugar and milk. She let him try. First stretch the tower and then turn it: $(3,4)$ goes to $(6,4)$ and then to $(-4,6)$. The tower lies there, and it is twice as thick. First turn it and then stretch it: $(3,4)$ goes to $(-4,3)$ and then to $(-8,3)$. The tower lies there, and it is twice as long. The stretch always pulls to the right and left. What it finds in that direction depends on what came before.

![Figure 3. Above: first stretch, then turn. Below: first turn, then stretch.](figs/03-en.svg)

Two gates in a row are one gate, and its matrix is the product. The gate that comes first stands on the right. In this tale $S$ is the stretch, and then

$$RS=\begin{pmatrix}0&-1\\2&0\end{pmatrix}\qquad\text{and}\qquad SR=\begin{pmatrix}0&-2\\1&0\end{pmatrix}$$

This is why the box is so quick. If a village has a million corners and is to go through ten gates, the box does not do ten million multiplications by a matrix. It multiplies the ten matrices into one, and then it uses this one matrix a million times.

A turn can be undone, and so can a stretch. Oliver believed that it was so with every gate. He flattened the tower and then pressed all the other keys, one after another, to get it back. But flattening sends the corners $(3,0)$ and $(3,4)$ to the same place $(3,0)$. On the far side nobody can know which of the two it was. Every arrow that points straight up lies in the kernel. So Oliver had to type in the tower again.

## The lamp post and the pack of cards

Now Alice wanted to move the whole village, three steps to the right and one step up, to make room for a pond. She found no gate for it. The foot of the lamp post is at $(0,0)$, the **origin**, and each matrix sends $(0,0)$ to $(0,0)$. You may turn, stretch and lean as much as you like: the lamp may tip over, but its foot stays where it is. A shift is not linear. It is like Edmund's red gate, which also did not leave zero in its place.

One could add the three and the one by hand after each gate. But then the box can no longer multiply ten gates into one matrix. For every step it would need a matrix and a note beside it.

It was Edmund who helped, and he did it with a pack of see-through cards. He laid one card on the table and numbered it $0$. The next one on top was number $1$, and then came number $2$. "Draw your village on card number one," he said, "and then push the pack crooked."

He pushed it in such a way that each card moved three steps to the right and one step up over the card below it. Card $0$ stayed where it was. Card $1$ moved by $(3,1)$, card $2$ by twice as much. For the whole pack this push is a lean, with the number of the card as the height, and a lean is linear. The dot that cannot move is on card $0$, under the village. On card $1$ everything moves, and everything by the same amount, the foot of the lamp post too.

![Figure 4. The pack before and after the push. Card 0 stays, and the village on card 1 moves with its lamp post.](figs/04-en.svg)

So each place gets a third number, the number of its card. The place $(x,y)$ is written $(x,y,1)$. These are its **homogeneous coordinates**, and the shift now has a matrix.

$$\begin{pmatrix}1&0&3\\0&1&1\\0&0&1\end{pmatrix}\begin{pmatrix}x\\y\\1\end{pmatrix}=\begin{pmatrix}x+3\\y+1\\1\end{pmatrix}$$

The old gates fit into the pack too. Their four numbers stand at the upper left, the shift stands at the upper right, and below is always $0\ 0\ 1$, so that the village stays on card $1$. A linear map followed by a shift is called an **affine map**. Every affine map of the plane now has a matrix, and any number of them can again be multiplied into one.

And what is drawn on card $0$? A weathercock on the tower points to the east, in the direction $(1,0)$. When the village is shifted, the tower has another place, but the weathercock still points to the east. On card $0$ the push moves nothing, so directions belong there: $(1,0,0)$ stays $(1,0,0)$. A turn is different. When the tower fell, the weathercock pointed up, for the quarter turn sends $(1,0,0)$ to $(0,1,0)$. The four numbers at the upper left act on card $0$ too, and they can change a direction. The two numbers of the shift cannot.

A third number $1$ means a place, and a third number $0$ means a direction. This fits with subtraction. The way from the place $(2,0,1)$ to the place $(3,4,1)$ is their difference $(1,4,0)$, and that is a direction.

## The tower falls again

Alice now saw what had gone wrong at four o'clock. The gate turns everything about the foot of the lamp post, since that is the one place that stays. But a tower falls about its own foot, $(2,0)$. So she shifted the village until the foot of the tower was at the origin, turned the tower, and shifted everything back.

![Figure 5. Shift the foot to the origin, turn, and shift back.](figs/05-en.svg)

These are three matrices, and they make one:

$$\begin{pmatrix}1&0&2\\0&1&0\\0&0&1\end{pmatrix}\begin{pmatrix}0&-1&0\\1&0&0\\0&0&1\end{pmatrix}\begin{pmatrix}1&0&-2\\0&1&0\\0&0&1\end{pmatrix}=\begin{pmatrix}0&-1&2\\1&0&-2\\0&0&1\end{pmatrix}$$

The foot $(2,0,1)$ goes to $(2,0,1)$ and does not move. The edge of the roof, $(2,4,1)$, goes to $(-2,0,1)$, and that is on the ground. The tower fell as a tower should. It fell on the lamp post, and Oliver was very pleased.

## Two posts and a pane of glass

Up to now the village was as flat as paper. Alice gave each corner one number more, the depth: how many steps it lies ahead of the eye. With the $1$ for places, a corner is now $(x,y,z,1)$. The screen should show what one sees through a pane of glass that stands two steps in front of the eye.

Two lamp posts, both $2$ steps high, stand $4$ and $8$ steps away. Look at one post from the side. The eye, the foot and the top of the post make a triangle, and the glass cuts off a small triangle of the same shape. The height on the glass is to $2$ as the height of the post is to its depth. So the near post is $2\cdot\frac24=1$ step high on the glass, and the far one $2\cdot\frac28=\frac12$. The far post is twice as far away and looks half as high.

![Figure 6. The view from the side. On the glass, the far lamp post is half as high as the near one.](figs/06-en.svg)

The corner $(x,y,z)$ thus appears at $\left(\frac{2x}{z},\frac{2y}{z}\right)$. This is neither linear nor affine: double all three numbers, and you get the same dot on the glass and not one twice as far out. No matrix can divide by $z$. But a matrix can prepare everything for the division. Here is the top of the near post, if it stands one step to the right.

$$\begin{pmatrix}2&0&0&0\\0&2&0&0\\0&0&1&0\end{pmatrix}\begin{pmatrix}1\\2\\4\\1\end{pmatrix}=\begin{pmatrix}2\\4\\4\end{pmatrix}$$

The last number that comes out is the depth, and at the very end the box divides by it: $\left(\frac24,\frac44\right)=\left(\frac12,1\right)$. The depth must be greater than $0$. A corner behind the eye would appear on the glass upside down, so the box leaves such corners out.

## The road so far

![Figure 7. From the corners to the pane of glass.](figs/07-en.svg)

A film with towns and spaceships does what Alice's box did, only with many more corners. It turns, shifts and looks through the glass with matrices of this kind, and it divides at the end.

::: {.verse}
**The Lamp Post**

| Turn the village, make it lean,
| Stretch the houses and the green:
| Where the lamp post meets the ground,
| Not a pebble moves around.
|
| Draw the village one card high,
| Push the pack, and off they fly:
| Lamp and tower move away.
| Only winds and headings stay.
:::

In the evening Alice painted the walls on the screen red, and the box showed how much paint she used. The house that leaned needed exactly as much as before. The one that was stretched needed twice as much, and the flattened one needed none. She looked at the matrices. There are four numbers in each matrix, and none of them says anything about paint. How can one see from them how much larger or smaller a gate makes a wall?

## The mathematical secret

> **Plane pictures.** A picture goes through the gate of a $2\times2$ matrix when each corner goes through it. The origin always stays. Turning by the angle $\theta$ has the matrix $\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$. If $A$ comes first and then $B$, the matrix is $BA$.
>
> **Homogeneous coordinates.** A place $\mathbf v$ is written $(\mathbf v,1)$, and a direction $\mathbf v$ is written $(\mathbf v,0)$. A list $(\mathbf y,w)$ with $w\neq0$ stands for the place $\mathbf y/w$.
>
> **Affine maps.** The map $\mathbf v\mapsto A\mathbf v+\mathbf t$ has the matrix $\begin{pmatrix}A&\mathbf t\\\mathbf 0&1\end{pmatrix}$. A product of two such matrices belongs to one map after the other.
>
> **Perspective.** With the eye at the origin and the glass at depth $d$, the point $(x,y,z)$ with $z>0$ is seen at $\left(\frac{dx}{z},\frac{dy}{z}\right)$. The matrix gives $(dx,dy,z)$, and then one divides by $z$.

In the large matrix, $A$ stands for four numbers, $\mathbf t$ for the column of the shift, and $\mathbf 0$ for a row of two zeros. The arrow $\mapsto$ is read "goes to".

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Only the corners | Five corners, and the lines drawn again | Send a whole picture through a gate |
| Product of gates | Ten matrices multiplied into one | Many steps at the price of one |
| No way back | Two corners that land in one dot | Know what cannot be undone |
| Homogeneous coordinates | A village on card 1 of a leaning pack | Shift with a matrix too |
| Third number $0$ | A weathercock that keeps its direction | Tell directions from places |
| Turn about a place | Shift the foot to the origin, turn, shift back | Turn about any point |
| Perspective | Two lamp posts behind a pane of glass | Draw depth on a flat screen |

## Think about it

1. Send the corner $(3,4)$ twice through the gate that leans. Which matrix does both steps at once?
2. A half turn about the place $(1,2)$: which matrix does it, and where does $(3,2)$ go?
3. Which place of the plane does the list $(6,9,3)$ stand for? Why does $(6,9,0)$ stand for no place?

::: {.answers}
**Answers.** 1. $(3,4)$ goes to $(7,4)$ and then to $(11,4)$. The product is $\begin{pmatrix}1&2\\0&1\end{pmatrix}$, and $3+2\cdot4=11$. 2. Shift by $(-1,-2)$, turn both numbers into their opposites, and shift back. The result is $\begin{pmatrix}-1&0&2\\0&-1&4\\0&0&1\end{pmatrix}$. So $(3,2)$ goes to $(-3+2,-2+4)=(-1,2)$, which is as far from $(1,2)$ on the left as it was on the right. The place $(1,2)$ stays. 3. It stands for $(2,3)$, since we divide by $3$. One cannot divide by $0$. The list $(6,9,0)$ stands for the direction of the arrow $(6,9)$.
:::

## History notes

**The astronomer without students.** August Ferdinand Möbius held a chair of astronomy in Leipzig. It seems that he was not a good lecturer, and he had to announce his courses as free of charge before students thought them worth taking. In 1827 he published *Der barycentrische Calcul*, on geometry with numbers. In it he introduced homogeneous coordinates and discussed transformations, among them the projective ones, the kind that we needed for the pane of glass. His extra number was there long before any screen.

*Source: J. J. O'Connor and E. F. Robertson, "August Ferdinand Möbius", MacTutor History of Mathematics Archive.*

**The teapot from the department store.** In 1975 Martin Newell at the University of Utah took a teapot as the model for a set of coordinates. It was a Melitta pot that he had bought in a department store. He worked out the first coordinates by hand, on graph paper, and from the numbers came a teapot of wire on the screen. For 20 years programmers used this pot to try out light, shade and colour. Like Alice's tower, it had become a list of corners that one could turn and stretch.

*Source: "The Utah Teapot", in Revolution, online exhibition of the Computer History Museum, computerhistory.org.*
