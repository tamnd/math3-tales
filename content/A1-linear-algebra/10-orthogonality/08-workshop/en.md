---
title: The Room at the End of the Corridor
form: 2
quote: "I have not said a word about the biscuits. I only gave her four numbers."
by: "Oliver, still quite calm"
---

Behind the door there was a room that smelled of machine oil and apples. On the table stood a mirror no larger than a slice of bread, on a pivot, so that one finger could turn it. Professor Abel gives every visitor something to turn as soon as he comes in, because then he leaves the clocks alone.

Three things are laid out here for you: the mirror, a raisin with a thread, and a strip of paper with four numbers. There were more raisins once, but Oliver was here before you. After the experiments come nine puzzles, the easy ones first.

## The laboratory

### The mirror on the pivot

On the wall hangs the signpost from the last tale. It is the arrow $(3,4)$, and its tail is on the nail. The little mirror turns about the same nail, and in its glass one sees the image of the arrow. There are four targets: the garden at $(5,0)$, the cupboard at $(-5,0)$, a jar of plums at $(0,5)$ and a lamp at $(4,4)$.

One of the four can never be reached, however long one turns. Guess which one before you touch the mirror.

::: {.play #turn-mirror}
![Figure 1. The mirror stands at 80 degrees. The image of the signpost has flown past the plums, and no target is reached yet.](figs/01-en.svg)

**The mirror on the pivot.** Choose a target and turn the mirror until the image reaches it. If you believe that this is impossible, press the button "No mirror can do it". You can also play on paper, without a button. Take a thin sheet with squares and draw the arrow from $(0,0)$ to $(3,4)$ and the four targets. Fold the sheet so that the crease passes through $(0,0)$, hold it against the window, and see where the tip of the arrow has come to lie. If you believe that no crease can do it, write that down before you read on.
:::

Have you tried it? Then compare.

| Target | Distance from the nail | Normal: old place minus new place | The mirror stands at |
|---|---:|:---:|---:|
| the garden, (5, 0) | 5 | (−2, 4) | 26.6° |
| the jar of plums, (0, 5) | 5 | (3, −1) | 71.6° |
| the cupboard, (−5, 0) | 5 | (8, 4) | 116.6° |
| the lamp, (4, 4) | 5.66 | none | nowhere |

The lamp was the trap. It hangs nearest to the signpost, but it is $\sqrt{32}\approx5.66$ from the nail, and the signpost is $5$ long. A mirror keeps every length, so the image stays on the circle with the radius $5$.

Perhaps you have also seen that the image is in more of a hurry than the mirror. If the mirror turns by $10$ degrees, the image turns by $20$. The image is always as many degrees behind the glass as the arrow is in front of it. The arrow points up at $53$ degrees. With the glass at $80$ degrees that makes $27$ in front, so there are $27$ behind, and the image stands at $107$. Turn the glass to $90$. Now there are $37$ in front and $37$ behind, and the image stands at $127$. So half a turn of the mirror takes the image once round the whole circle, and it meets each place on the circle exactly once. This is why there is one mirror for each target of the right length, and not two. The garden and the cupboard are half a circle apart, and so their mirrors are a quarter turn apart. They stand square to each other.

### The raisin and the thread

For this you need a kitchen table with a straight edge, a raisin, a thread, a ruler and a postcard. The edge of the table is the road, and the raisin is the tower. Put it $12$ centimetres from the edge.

1. Hold one end of the thread at the raisin. Pull the thread tight to the edge of the table, and slide your other hand along the edge until the thread is as short as it can be. Mark the place with a pencil on a slip of paper.
2. Turn round once, forget the place, and do it again. Do it three times.
3. Now lay one side of the postcard along the edge. Push the card along until its other side touches the raisin. Mark the corner.

The three marks of the thread will not agree. They can easily be a centimetre or two apart, although you have done nothing wrong. The card gives the same place each time, if you lay it carefully along the edge.

![Figure 2. The table from above. The card finds the nearest place with its corner. The longer threads show how much every detour costs.](figs/02-en.svg)

| Beside the nearest place by | Square of the thread | Length of the thread |
|---:|---:|---:|
| 0 cm | 144 + 0 | 12.00 cm |
| 1 cm | 144 + 1 | 12.04 cm |
| 2 cm | 144 + 4 | 12.17 cm |
| 5 cm | 144 + 25 | 13 cm |
| 9 cm | 144 + 81 | 15 cm |
| 16 cm | 144 + 256 | 20 cm |

The table shows why. Every thread costs the $144$, and then the square of the detour on top. The square of $1$ is so small beside $144$ that the thread becomes longer by less than half a millimetre, and no finger can feel that. So it does little harm to stop one centimetre too early. But if you want the place itself, ask the right angle, and do not try lengths.

If you own a round table, put the raisin somewhere on it, but not in the middle. Now there are two places at which the thread meets the edge squarely: on the line through the raisin and the middle of the table, once at the near end and once at the far end. One of them is the nearest place of the whole edge. The other is the farthest, because a thread through the middle is as long as the way to the middle and a radius together, and no straight thread to the edge can be longer than this detour through the middle. The corner may be trusted blindly only on a straight road, or on a flat floor, or in any other subspace. There Pythagoras stands behind it.

### Three secrets on one strip

This is a game for two. Oliver has three secrets: how many biscuits are left in the tin, how many fibs he has told about it, and how many he has eaten. He did not want to name the numbers. But he was ready to write down one sum. It is made with three patterns, which both players know.

| | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Pattern a | 1 | 1 | −1 | −1 |
| Pattern b | 1 | −1 | 1 | −1 |
| Pattern c | 1 | −1 | −1 | 1 |
| Oliver's strip | 10 | −6 | −4 | 0 |

1. The first player thinks of three whole numbers. He takes pattern a as many times as the first number says, pattern b as the second says, and pattern c as the third says. Then he adds them up, column by column, and hands over only the sum.
2. The second player asks the strip one question for each pattern. Multiply the strip by the pattern, place by place, add up, and divide by $4$.

Alice asked with pattern a and got $10-6+4+0=8$, and $8/4=2$. With pattern b she got $10+6-4+0=12$, which is $3$, and with pattern c $10+6+4+0=20$, which is $5$. So two biscuits were left, and Oliver went rather red.

![Figure 3. Three patterns are mixed into one strip. Three questions take it apart again.](figs/03-en.svg)

It is the chord of Eleanor once more. Each two of the patterns have the product $0$, so a question to one of them hears nothing of the others. Each pattern has the product $4$ with itself, and therefore one divides by $4$.

The strip even reports a blot. The four numbers of each pattern add up to $0$, and so the numbers of the strip must do the same. If a blot turns the $-4$ into $-3$, the sum is $1$, and one knows that something is wrong. (Two blots can cancel each other. A sum of $0$ is a good sign and no proof.) The answers are then $1.75$, $3.25$ and $4.75$. None of them is off by more than a quarter, because one place counts only for a quarter in each answer.

Now spoil the game. Take $(1,1,1,-1)$ in place of pattern c. It leans on pattern a and on pattern b, with the product $2$ each time. The secrets $2$, $3$ and $5$ now give the strip $(10,4,6,-10)$, and the three questions answer $4.5$, $5.5$ and $7.5$. Everybody has calculated correctly, and every answer is wrong. The question to a hears $5$ times the product $2$ as well, and $10/4=2.5$ is just what its answer has too much. The secrets are not lost, because the three patterns are still independent. But now one has to solve equations to find them.

## Puzzles

1. For which number $k$ are $(1,2,k)$ and $(4,1,-2)$ at a right angle?
2. William has nailed a door frame together. The left side is as long as the right one, and the top is as long as the bottom. He has no iron square with him, only a string. He measures the two diagonals, finds them equally long, and says that the corners are square. Is he right?
3. Oliver's strip $(10,-6,-4,0)$ is an arrow with four numbers. Find the square of its length in two ways, once from the four numbers and once from the secrets $2$, $3$ and $5$.
4. All lists of four numbers with the sum $0$ form a subspace $W$ of $\mathbb R^4$. What is $W^\perp$, and how large are the two? Split $(3,1,0,0)$ into its part in $W$ and its part in $W^\perp$.
5. Functions on the stretch from $0$ to $1$ have the inner product $\int_0^1f(t)\,g(t)\,dt$. Which constant function is nearest to the function $t$? Which one is nearest to $t^2$?
6. Let $P$ be the matrix that throws every arrow on the normal of a mirror. Write the matrix $H$ of the mirror with $P$ and $I$. Show with $P^2=P$ alone that two reflections in the same mirror change nothing.
7. Send the signpost $(3,4)$ first through the mirror of the garden and then send the result through the mirror of the cupboard. Where does it arrive? What do the two mirrors do together to any arrow?
8. After a wet summer the nettles stand so thick that a step to the north counts as two. Now the square of the length of $(x,y)$ is $x^2+4y^2$, and the inner product is $u_1v_1+4u_2v_2$. The tower still stands at $(4,3)$, and the road still runs in the direction $(2,1)$. Which place on the road is the nearest one now?
9. Which $2\times2$ matrices are orthogonal and have a $0$ below the diagonal? What does this tell us about two ways to write $A=QR$?

::: {.answers}
**Answers.** 1. The product is $4+2-2k$, so $k=3$.

2. Yes. Call the two sides at one corner $\mathbf u$ and $\mathbf v$. Since opposite sides are equally long, the frame is a parallelogram, and its diagonals are $\mathbf u+\mathbf v$ and $\mathbf u-\mathbf v$. The squares of their lengths differ by $4\langle\mathbf u,\mathbf v\rangle$. If the diagonals are equally long, this product is $0$. Builders test frames in this way, and one string is enough.

3. From the numbers: $100+36+16+0=152$. From the secrets: the patterns are square to each other, and each has the squared length $4$, so the answer is $4\cdot(4+9+25)=4\cdot38=152$. Pythagoras does not mind that nobody can draw the four directions.

4. "The sum is $0$" says that the list is square to $(1,1,1,1)$. So $W^\perp$ is the line of $(1,1,1,1)$. It has dimension $1$, and $W$ has dimension $3$. The average of $(3,1,0,0)$ is $1$. So the part in $W^\perp$ is $(1,1,1,1)$, and the part in $W$ is $(2,0,-1,-1)$.

5. The nearest constant is the shadow on the function $1$. Its product with itself is $\int_0^11\,dt=1$, so one needs only the area under each function. Under $t$ lies a triangle with the sides $1$ and $1$, and its area is $\tfrac12$. For $t^2$ think of a pyramid with a square floor of side $1$ and the height $1$. At the distance $t$ from the tip its slice is a square of side $t$, with the area $t^2$. All slices together are the whole pyramid, and a pyramid is a third of its box. So $\tfrac12$ is nearest to $t$, and $\tfrac13$ is nearest to $t^2$. The nearest constant is always the average of the function.

6. A mirror takes off the shadow on the normal twice, so $H=I-2P$. Then $HH=I-4P+4P^2=I-4P+4P=I$.

7. The first mirror gives $(5,0)$. The second one has the normal $(8,4)$. The products are $40$ and $80$, so $(8,4)$ is taken off once, and $(-3,-4)$ remains. This is the signpost turned by half a turn. The normals $(-2,4)$ and $(8,4)$ are square to each other. One mirror turns the part along the first round, the other one the part along the second, and so every arrow $\mathbf x$ becomes $-\mathbf x$.

8. The condition is the same, only the products are new. $\langle\mathbf a,\mathbf b\rangle=2\cdot4+4\cdot1\cdot3=20$ and $\langle\mathbf a,\mathbf a\rangle=4+4=8$, so $c=2.5$, and the place is $(5,\ 2.5)$. The way from there is $(-1,\ 0.5)$, and by the new rule its length is $\sqrt{1+1}\approx1.41$. From the old pebble it would be $1.65$. The pebble was right for its own rule only.

9. The first column is $(\pm1,0)$, because it has length $1$. The second one is square to it and has length $1$, so it is $(0,\pm1)$. These are four matrices, and they only change signs. In a larger matrix it goes on like this from column to column: each one is square to all the earlier ones, so only a $\pm1$ on the diagonal is left for it. Now let $Q_1R_1=Q_2R_2$ for a matrix with independent columns. Then $Q_2^{\mathsf T}Q_1=R_2R_1^{-1}$. The left side is orthogonal. The right side is an upper triangle, and here is the reason. To be an upper triangle means that the first $k$ rulers are sent to mixtures of the first $k$ rulers, for every $k$. Two such machines one after the other do the same. So does the way back, because $R_1$ crushes nothing and therefore fills the whole space of these $k$ rulers with their mixtures. So $R_2R_1^{-1}$ is one of the matrices that only change signs, and shadows and mirrors can differ in nothing but signs.
:::

## The notebook of the chapter

| Idea | Picture to remember | The question that it answers |
|---|---|---|
| Inner product | A rule that hears the band to its last beat | How does one measure an angle between things that nobody can draw? |
| Orthonormal basis | The frog on the iron corner | How far is it along each ruler, without solving equations? |
| Orthogonal complement | The pencil that is square to the sheet | What is outside a world, and how large is it? |
| Projection | The white pebble on the road | Which place is the nearest? |
| Normal equations | The cat on the cloth | Which place is the nearest if the beams lean? |
| Gram-Schmidt and $A=QR$ | A straight frame and a triangle of receipts | How do leaning bars become straight, with no place lost? |
| Orthogonal matrix | The tin clicks over the man | Which machines change no distance, and how does one go back? |
| Householder reflection | The mirror through the middle | Which mirror sends this arrow to that place? |

::: {.verse}
**The Cat's Advice**

| Two roads may lean, as old friends do,
|     And each will tread the other's toes.
| You ask for one, and you get two:
|     The other answers what it knows.
|
| But set them square, and each is still
|     When you have called the other's name.
| You add the answers as you will,
|     And get the whole thing back, the same.
|
| And if the thing you want is far
|     From every road that you can go,
| Stop where the corner's square. You are
|     As near as you will get. I know.
:::

## The next door

At the far end of the table lay a note. It had come down from the north hill that morning, and it was from Henry the astronomer. He had measured one and the same brass rod with two rulers. The first said $10$ centimetres, and the second said $12$. He was now going to try a third ruler, he wrote, and he expected nothing good from it.

Alice did with the note what one does in this house with two numbers. She made an arrow of them, $(10,12)$, and drew it on squared paper. If the two rulers had agreed, the note would have said $(10,10)$, or $(11,11)$, or $(12,12)$. All these places lie on one straight road. The rod has only one length, so the truth must be somewhere on this road. But Henry's note was not on it. It stood a little to one side, like the clock tower.

![Figure 4. All notes on which the two rulers agree lie on one road. The note of Henry lies beside it.](figs/04-en.svg)

Oliver looked at the drawing for a long time and then pulled up his socks, as he always did when he saw a field with nettles. No answer fits both rulers. Must one of them be a liar? And if the note lies beside the road of the truth, where on this road does its shadow fall?
