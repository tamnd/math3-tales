---
title: The Gate Workshop
form: 2
quote: "Flour and sugar, 200 grams together. How much of each is a private matter."
by: "Label on the bag on the scales"
---

On the last evening Edmund let everybody stay in the hall after closing time. The gates stood open and hummed. On the long table lay a pair of kitchen scales, a pack of cards, and a brass gate that was not finished yet. There were four empty holes in it for four numbers.

You do not need a hall for what follows. A kitchen will do.

## The laboratory

### The bag on the scales

This is a game for two. One of you puts some flour and some sugar into one bag, looks at how much of each it is, and tells nobody. The other one weighs the bag. The scales say $200$ grams. How much flour is in it?

There is no answer. The scales are a linear gate with the rule $T(x,y)=x+y$, where $x$ is the flour and $y$ the sugar. This gate forgets one direction. Take out ten grams of flour and put in ten grams of sugar: that is a move along the arrow $(-10,10)$, and the pointer stands still.

Now ask a second question, for the price. In Edmund's shop ten grams of flour cost one penny, and ten grams of sugar cost two. Of all bags that weigh $200$ grams, only one costs $28$ pence. It is in the third line of the table.

| Flour in grams | Sugar in grams | The scales say | The price in pence |
|---|---|---|---|
| $200$ | $0$ | $200$ | $20$ |
| $150$ | $50$ | $200$ | $25$ |
| $120$ | $80$ | $200$ | $28$ |
| $0$ | $200$ | $200$ | $40$ |

The price also forgets a direction, but another one. Take out twenty grams of flour, which cost two pence, and put in ten grams of sugar, which cost two pence as well. That is a move along $(-20,10)$, and the price stays the same. But now the scales notice it, for the bag is ten grams lighter. The arrows $(-10,10)$ and $(-20,10)$ lie on different lines, so only zero is forgotten by both questions. That is why two numbers are enough here to find two numbers.

![Figure 1. All bags of 200 grams lie on one line, and all bags for 28 pence on another. The lines meet in one bag.](figs/01-en.svg)

Try it with a second question that does not help. What does the bag weigh in ounces? This gate forgets the same direction as the scales, and after it you know no more than before.

### The pack that leans

Put a thick pack of cards on the table, with a long side towards you, and draw a straight line up the middle of this side with a pencil. Lay a ruler against the left end and push until the pack leans. Each card has moved to the right in proportion to its height, the lowest one not at all. Seen from the front, this is the gate that leans, and the pencil line is still straight.

Now push once more by the same amount. If the first push had the matrix $\begin{pmatrix}1&\frac12\\0&1\end{pmatrix}$, then both together have

$$\begin{pmatrix}1&\frac12\\0&1\end{pmatrix}\begin{pmatrix}1&\frac12\\0&1\end{pmatrix}=\begin{pmatrix}1&1\\0&1\end{pmatrix}$$

A card at the height $4$ has moved by $2$ and then again by $2$. A push back to the left brings the old pack again, so nothing was lost.

For the third push lay a cup on its side and push with that instead of the ruler. The cards follow its round wall, and the pencil line becomes a curve. You can still push the pack back, so nothing was lost this time either. But no linear gate makes a curve out of a straight line. So a gate can lose nothing and still not be linear.

![Figure 2. The side of a pack of cards: at rest, after one push, after two pushes, and pushed with a round cup.](figs/02-en.svg)

### A gate with four holes

The unfinished gate takes four numbers. The first column says where $(1,0)$ goes, and the second says where $(0,1)$ goes. Edmund has four orders for it, and you are the locksmith.

::: {.play #gate-maker}
![](figs/play-en.svg)

**Can you make a gate that forgets what you want it to forget?** On the left you see what goes in, with $(1,0)$ in blue and $(0,1)$ in orange. On the right you see what comes out. The blue arrow there is the first column, and the orange one is the second. Gold marks what comes out as zero. On the screen there are four tasks: set the four numbers, guess how much the gate forgets, and press one of the three buttons. On paper: write four numbers from −5 to 5 into a square of two rows and two columns, and draw the two columns as arrows that begin at one point. If the arrows lie on different lines, the gate forgets nothing. If they lie on one line, it forgets one direction. If both arrows have no length, it forgets everything.
:::

Here are Edmund's four orders once more, for those who play on paper. Each has an answer beside it, so cover the right side of the table first.

| The gate should forget | One answer | Why |
|---|---|---|
| exactly one direction, and none of the four numbers is $0$ | $\begin{pmatrix}2&1\\4&2\end{pmatrix}$ | The columns $(2,4)$ and $(1,2)$ lie on one line |
| the direction $(2,1)$ and no other | $\begin{pmatrix}1&-2\\3&-6\end{pmatrix}$ | Two times the first column and one time the second give zero |
| exactly the direction in which everything comes out | $\begin{pmatrix}2&-4\\1&-2\end{pmatrix}$ | Everything comes out on the line of $(2,1)$, and $(2,1)$ goes to zero |
| everything | $\begin{pmatrix}0&0\\0&0\end{pmatrix}$ | One number other than $0$ would let something through |

The third gate has a surprise in it. Send $(1,1)$ through, and $(-2,-1)$ comes out. Send that through the same gate, and you get zero. It is so with every arrow. After the first time it lies on the line of $(2,1)$, and this is the line that the gate forgets. So the gate is not zero, but the gate used twice is.

## Puzzles

1. Which of these gates are linear: $(x,y)\mapsto(3x,2y)$, $(x,y)\mapsto(x+5,y)$, $x\mapsto|x|$, $x\mapsto x^2$? The sign $|x|$ means the number without its minus sign, so $|3|=3$ and $|-3|=3$.
2. A linear gate $T$ gives the same result for $(3,4)$ and for $(5,2)$. What does it do to $(2,-2)$?
3. Twenty directions go into a linear gate, and the image has $12$ dimensions. How large is the kernel?
4. Can a linear gate from a space of $5$ dimensions to one of $3$ lose nothing? Can one from $3$ dimensions to $5$ reach everything?
5. A linear gate sends $(1,0)$ to $(2,1)$ and $(1,1)$ to $(3,3)$. Where does it send $(2,3)$?
6. First the mirror $(x,y)\mapsto(-x,y)$ and then a quarter turn against the clock, or the other way round: is it the same? Follow the arrow $(1,0)$.
7. Two plans say $\begin{pmatrix}1&0\\0&2\end{pmatrix}$ and $\begin{pmatrix}2&0\\0&1\end{pmatrix}$. Can they show one and the same gate?
8. A cloakroom takes the curves $a+bx$. One man gives them the ticket $(b,a)$, a second one $(a+b,a-b)$, a third one $(a+b,2a+2b)$. Who runs a good cloakroom?
9. Each place $(x,y)$ of Alice's village is written $(x,y,1)$ and goes through the gate with the matrix $\begin{pmatrix}2&0&-3\\0&2&-1\\0&0&1\end{pmatrix}$. Which place stays where it is, and what does the gate do to the village?

::: {.answers}
**Answers.** 1. Only the first one. The second moves $(0,0)$ to $(5,0)$. The third keeps $0$, but $|1+(-1)|=0$, while $|1|+|-1|=2$. The fourth keeps $0$ as well, but $(1+1)^2=4$, while $1^2+1^2=2$. 2. $(2,-2)=(5,2)-(3,4)$, so the result is $T(5,2)-T(3,4)=\mathbf 0$. The arrow $(2,-2)$ lies in the kernel. 3. $20-12=8$ dimensions. 4. No and no. In the first case the rank is at most $3$, so the kernel has at least $5-3=2$ dimensions. In the second case the rank is at most $3$, and the far side has $5$. 5. $(0,1)=(1,1)-(1,0)$ goes to $(3,3)-(2,1)=(1,2)$. So $(2,3)$ goes to $2(2,1)+3(1,2)=(7,8)$. 6. It is not the same. First the mirror and then the turn: $(1,0)$ goes to $(-1,0)$ and then to $(0,-1)$. The other way round it goes to $(0,1)$, and the mirror leaves it there. 7. Yes. The gate doubles one of two directions. If you count the two directions of the basis in the other order, the first plan becomes the second. 8. The first and the second. From $(b,a)$ one can read both numbers, and from $(a+b,a-b)$ one gets $a$ as half the sum and $b$ as half the difference. The third gives the curves $1$ and $x$ the same ticket $(1,2)$, and nobody ever gets the ticket $(1,0)$. 9. The place $(x,y)$ goes to $(2x-3,2y-1)$. It stays if $x=2x-3$ and $y=2y-1$, that is at $(3,1)$. Everything else ends up twice as far from $(3,1)$, in the same direction.
:::

## The notebook of the chapter

| Idea | What it says | When to take care |
|---|---|---|
| Linear map | $T(\mathbf u+\mathbf v)=T(\mathbf u)+T(\mathbf v)$ and $T(c\,\mathbf u)=c\,T(\mathbf u)$ | $T(\mathbf 0)=\mathbf 0$ alone is not enough |
| Kernel | All that comes out as $\mathbf 0$ | It lies on the side where things go in |
| Image | All that can come out | It may be smaller than the target space |
| Rank and nullity | $\dim V=\text{nullity}+\text{rank}$ | $V$ is the start space, of finite dimension |
| Matrix of a map | Column $j$ says where basis vector $j$ goes | Say which bases you use |
| One gate after another | $BA$: first $A$, then $B$ | The order matters |
| Change of basis | $P^{-1}AP$ | $P$ turns new numbers into old ones |
| Isomorphism | Linear, loses nothing, misses nothing | It does not carry over lengths |
| Affine map | $\mathbf v\mapsto A\mathbf v+\mathbf t$, a matrix with one coordinate more | Place: last number $1$. Direction: $0$ |

::: {.verse}
**Edmund Locks Up**

| Goodnight to the gate that makes everything wide,
| Goodnight to the gate that lays roofs on their side,
| Goodnight to the gate that makes flat what was round,
| Goodnight, poor umbrella, asleep on the ground,
| Goodnight to the nothing that went in at ten:
| It came out as nothing and went home again.
:::

## The next door

In the morning a surveyor stood in front of the shop, with a long tape over his shoulder and mud up to his knees. He had a square field, one step long and one step wide on his plan, and somebody had pushed the plan through the gate $\begin{pmatrix}2&1\\1&2\end{pmatrix}$. Now the field was a slanted thing with the corners $(0,0)$, $(2,1)$, $(3,3)$ and $(1,2)$.

![Figure 3. The field before the gate and after it.](figs/03-en.svg)

The surveyor had to say how much grass seed the new field needed. Oliver wanted to measure two sides and multiply them, as one does with a rectangle. Alice laid four matches on the table as the frame of the field and pushed the frame flat. The sides were as long as before, and there was no room for a single blade of grass. So it is not enough to know how long the sides are.

The four numbers of the gate must be enough, because they fix all four corners. How much larger or smaller does a gate make a field?
