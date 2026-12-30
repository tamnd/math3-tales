---
title: The Field That Became a Parallelogram
form: 2
quote: "I measured both sides correctly. Where the grass went is not my department."
by: "One of the surveyor's eleven rulers"
---

The surveyor owned eleven rulers and had quarrelled with all of them. He lived outside the town, in a small house with wheat on three sides, and the maps on his walls were so old that some of the rivers on them had since moved. He had no secrets and no great learning. He had a trade: people asked him how big their fields were, and he told them.

When Alice and Oliver came to see him, two maps of his own garden lay on the table. On the first map the garden was a square. On the second it had been through one of Professor Abel's gates, and now it leaned over like somebody who listens at a door. One sack of grass seed had been enough for the square.

"How many sacks do I need now?" asked the surveyor. "Whatever I measure, there is always one more angle."

## Two maps of one garden

A gate moves every point of the land to a new place. The corner where the two sides of the garden meet stays where it is. It is the point $(0,0)$, called the origin. Straight lines stay straight, and even steps stay even. So we know the whole gate when we know where the two sides of the square go.

![Figure 1. The garden before the gate and after it. The blue side goes to (3, 1) and the orange side to (1, 2).](figs/01-en.svg)

The side of the square is our unit. After the gate, the first side runs three units to the east and one to the north. The second side runs one to the east and two to the north. We write each side as a column, and the two columns together are the matrix of the gate:

$$A=\begin{pmatrix}3&1\\1&2\end{pmatrix}$$

| Corner of the garden | Before the gate | After the gate |
|---|---:|---:|
| The origin | (0, 0) | (0, 0) |
| End of the first side | (1, 0) | (3, 1) |
| End of the second side | (0, 1) | (1, 2) |
| The far corner | (1, 1) | (4, 3) |

The surveyor's question has a name. The number of times by which a gate multiplies area is the size of its **determinant**, which is written $\det A$. Our task is to find it.

Oliver measured the two sides. They were about $3.16$ and $2.24$ units long. The area of a rectangle is one side times the other, so he multiplied, got $7.07$, and carried seven sacks out of the shop. When the garden was sown from fence to fence, two sacks were left. Oliver sat down on them to think.

## The frame that fell flat

The surveyor did not argue. He took four boards, two of length $2$ and two of length $5$, joined them with hinges, and stood them up as a rectangle. There were ten squares of grass inside, and the cat Euclid lay down on them. Then the surveyor leaned the frame over. Then he let go.

![Figure 2. One frame in three positions. The boards have the same lengths each time, but the area inside is 10, then 6, then 0.](figs/02-en.svg)

The boards had not become shorter, and yet the field was gone. A leaning field has the same sides as an upright one, but it is less high, and area is base times height. This is where Oliver's two sacks came from. The lengths of the sides are not enough. We must also know how much the field leans.

::: {.verse}
**The Cat in the Frame**

| There was a frame of four good boards,
|     And ten green squares within.
| A cat walked in and settled down
|     And tucked his tail and chin.
|
| The frame leaned over. Six were left.
|     The cat pulled in his feet.
| The boards were just as long as when
|     He first had found his seat.
|
| And down it fell. No square was left.
|     He came out in a spin.
| "The boards," he said, "will tell you long.
|     They never tell you thin."
:::

## Twelve minus seven

Now for the leaning garden. The surveyor drew an upright box round it, $4$ wide and $3$ high. A box is easy: it has $12$ squares. Whatever lies in the box but outside the garden falls into triangles and small squares, and a triangle is half of base times height.

![Figure 3. The box has 12 squares. The six pale pieces have 7 together, so 5 are left for the garden.](figs/03-en.svg)

| Pieces outside the garden | How many | Area of each | Together |
|---|---:|---:|---:|
| Triangle, 3 wide and 1 high | 2 | 1.5 | 3 |
| Triangle, 1 wide and 2 high | 2 | 1 | 2 |
| Square in a corner | 2 | 1 | 2 |
| **Sum** | | | **7** |

So the garden has $12-7=5$ squares. The surveyor needed five sacks.

Nobody wants to cut paper for every gate, so we do the same with letters. Let the sides be $(a,c)$ and $(b,d)$. The box has the area $(a+b)(c+d)=ac+ad+bc+bd$. The two large triangles together take away $ac$, the two others take away $bd$, and the corners take away $2bc$. So $ac$ and $bd$ are gone, and $ad+bc-2bc$ is left:

$$\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc.$$

Multiply down one diagonal, multiply along the other, and subtract. For the garden this is $3\times2-1\times1=5$. No ruler and no angle was needed, only the four numbers in the matrix. The picture with the box is for sides that lie as in Figure 3. The next tale shows why the formula is right for all the others.

The number does not belong to the garden alone. A meadow of six squares goes through the gate as six leaning pieces, all alike, because even steps stay even.

![Figure 4. A meadow of 6 squares becomes 6 equal pieces of 5 squares each, so its area becomes 30.](figs/04-en.svg)

Each square becomes five, wherever it lies. That is why one number is enough for a whole gate, and why the surveyor could write it on the gatepost and never measure there again. A round pond is not made of whole squares. It obeys the same number, and tale 7.8 shows why.

## The garden on the back of the map

The next gate was a mirror. It exchanged left and right and touched nothing else:

$$B=\begin{pmatrix}-1&0\\0&1\end{pmatrix},\qquad \det B=(-1)\times1-0\times0=-1$$

A garden with fewer than no squares in it! Oliver looked under the map. But the garden was there, and it was as large as before. The area is the size of the number, $|\det B|=1$. The minus sign says something else.

Stand at the origin, look along the first side, and turn the short way until you look along the second. If you turned to the left, the determinant is positive. If you turned to the right, it is negative. This is called the **orientation** of the field. A map that you hold up to the window and read from the back has it changed: each road has its true length, but every left turn has become a right turn.

![Figure 5. The first side lies still and the second side turns. The area shrinks to 0 when the frame is flat, and then the sign is negative.](figs/05-en.svg)

The frame shows why there must be a minus. Turn the second board further and further to the left. The area grows until the frame is upright. Then it goes down to $0$, where the frame is flat, and when the frame opens again it lies on its other side. The area follows the height of the second board above the line of the first. On the far side of that line the board has a depth and not a height, and we count a depth with a minus sign.

## The garden without an inside

A third gate had the columns $(1,2)$ and $(2,4)$. The second column is twice the first, so both sides lie along one line. The square becomes a line segment.

![Figure 6. The square is pressed onto a line. The two marked points land on the same place.](figs/06-en.svg)

$$\det\begin{pmatrix}1&2\\2&4\end{pmatrix}=1\times4-2\times2=0$$

Oliver asked for the gate that would make it a square again. There is none. The point $(2,0)$ is two steps along the first side, so it lands on $2\,(1,2)=(2,4)$. The point $(0,1)$ is the end of the second side, and it lands on $(2,4)$ too. So somebody who stands at $(2,4)$ cannot tell where he came from. A gate with determinant $0$ cannot be undone.

| Determinant | What the gate does to a field |
|---:|---|
| 5 | Five times the area, same orientation |
| 0.5 | Half the area, same orientation |
| 1 | Same area, same orientation. The shape can still change |
| −1 | Same area, other orientation |
| −3 | Three times the area, other orientation |
| 0 | No area is left, and there is no way back |

## Crooked fields and leaning sheds

Real fields are seldom parallelograms. But a triangle is half of one, and every field with straight edges can be cut into triangles. The surveyor had one with the corners $(0,0)$, $(4,1)$, $(5,4)$ and $(1,5)$.

![Figure 7. A cut from corner to corner makes two triangles. Each is half of a parallelogram.](figs/07-en.svg)

| Triangle | Its two sides from (0, 0) | Determinant | Half of it |
|---|---|---:|---:|
| Lower | (4, 1) and (5, 4) | 11 | 5.5 |
| Upper | (5, 4) and (1, 5) | 21 | 10.5 |
| **Field** | | | **16** |

He read the corners from the map, multiplied, and had the area while his rulers were still in their drawer.

It works in space too. Three arrows make a leaning box, and the determinant of the matrix with these three columns is its volume, again with a sign. The sign now tells whether the three arrows, in their order, stand like the thumb and the next two fingers of a right hand or of a left hand. The surveyor's shed has a floor of $4$ squares and a height of $1.5$, so its volume is $6$. It leans, but its roof has only slid sideways at the same height. The frame of boards was different, because it sank when it leaned. In four dimensions nobody can draw the box, but the determinant still means its volume.

![Figure 8. The shed leans, but its volume is the area of the floor times the height.](figs/08-en.svg)

## The road so far

![Figure 9. From the two sides of the garden to what the number tells us.](figs/09-en.svg)

The surveyor took two sacks back to the shop. On the wall of his office, under the oldest map, somebody had written this in pencil:

::: {.verse}
**Two Sides from One Corner**

| Two sides set out from one same gate.
| Put them in columns, neat and straight.
| Go down across, then up, and take
| The second from the first you make.
| The size of what is left will say
| How much the land has grown today.
| A minus sign? The land is there,
| But it has turned, like gloves that pair.
| And nought? They run along one line,
| With room for neither cow nor vine.
:::

One thing still troubled him. He had cut the garden out of a box, but he could not cut paper in space, and certainly not in four dimensions. There must be a few rules that every honest measure of land obeys, however many sides there are. How few would be enough? He had painted three of them on a board in the yard, and that is where the next tale begins.

## The mathematical secret

> **Determinant of a $2\times2$ matrix.** $\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc$.
>
> **Area.** The parallelogram with the sides $\mathbf u=(a,c)$ and $\mathbf v=(b,d)$ has the area $|ad-bc|$. The triangle with these two sides has the area $\tfrac12|ad-bc|$.
>
> **Sign.** The determinant is positive if the short turn from $\mathbf u$ to $\mathbf v$ is to the left, negative if it is to the right, and $0$ if $\mathbf u$ and $\mathbf v$ lie on one line.
>
> **Volume.** If a $3\times3$ matrix $A$ has the columns $\mathbf u,\mathbf v,\mathbf w$, then $\det A=\mathbf u\cdot(\mathbf v\times\mathbf w)$, and the box with these edges has the volume $|\det A|$.

The bars in $|ad-bc|$ mean the size of the number without its sign. Bold letters are arrows. In the last line, $\mathbf v\times\mathbf w$ is the cross product of tale 1.6. It is an arrow that stands upright on the floor of the box, and its length is the area of the floor. The dot is the dot product of tale 1.4. It multiplies this area by the height.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Determinant | One square of garden becomes five | Know the new area of every field |
| Lean | The frame that falls flat round the cat | See why the lengths of the sides are not enough |
| $ad-bc$ | A box without its six outer pieces | Get the area from the four numbers |
| Sign | A map that is read from the back | Know if left and right were exchanged |
| Zero | A square pressed onto a line | Know that there is no way back |
| Half | A field cut from corner to corner | Measure a field from its corners |

## Think about it

1. The surveyor writes the two sides of his garden in the other order: first $(1,2)$ and then $(3,1)$. What happens to the determinant, and what happens to the garden?
2. A gate has the determinant $1$. Must the square stay a square?
3. In Figure 2 the boards lie flat. Why can no one find out, from the flat boards only, whether the frame was at $10$ or at $6$ before it fell?

::: {.answers}
**Answers.** 1. It becomes $1\times1-3\times2=-5$. The garden is the same piece of land. Only the turn from the first side to the second now goes to the right. 2. No. The gate with the columns $(2,0)$ and $(0,\tfrac12)$ makes a long low rectangle with the area $1$. The number knows the area and not the shape. 3. The boards have the same lengths in all positions, and the flat frame keeps nothing of its height. Many fields end in the same flat frame, so the flat frame does not say which one it was.
:::

## History notes

**The word.** In 1801 Carl Friedrich Gauss gave the name *determinans* to the number $bb-ac$, because important properties of a certain kind of formula depend on it. In Latin the word means the thing that decides. On 30 November 1812 Augustin-Louis Cauchy presented a paper in Paris in which the word first had its modern meaning. He wrote that he kept the name from Gauss because it made the results easy to state. The determinant of this tale also decides something: whether a gate can be undone.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (D)", MacTutor.*

**A field with a side of nothing.** The temple of Horus at Edfu in Egypt has inscriptions about the fields that Ptolemy XI gave to its priests, about 100 years before our era. The scribes used a rule for fields with four sides, and they used it for triangles too, with "nothing" as the fourth side. One such field is "nothing by 5, and 17 by 17". The rule takes half the sum of each pair of opposite sides and multiplies, which gives $42.5$. The true area is about $42.04$. Like Oliver, the scribes used only the lengths of the sides.

*Source: J. Gow, "A Short History of Greek Mathematics", 1884, pages 130 to 132. The two areas are our own sums.*
