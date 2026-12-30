---
title: A Field That Changed Twice
form: 2
quote: "I fell asleep on a chair and woke up under a lawn. Somebody had been adding."
by: "Euclid the cat"
---

Turf must be carried with the green side up. Oliver had learned this on the stairs, and he came into the hall of the gates with a square of turf on a tray, one metre wide and one metre long, and with a good deal of earth in his hair. The surveyor wanted a lawn behind his house. He had bought one square, because one square was cheap, and the two gates at the end of the hall were to do the rest.

Over the first gate stood a $6$ and over the second a $2$, and everybody knows what these numbers mean: so many times larger does a field come out. Oliver had added them up on the way. He had told the surveyor to clear a place for eight squares, and through the window one could see the surveyor digging. Which number belongs to two gates that stand one behind the other?

![Figure 1. One square of turf, two gates, and the place that is being dug.](figs/01-en.svg)

## Twelve squares in a place for eight

The first gate $A$ makes everything twice as wide and three times as long. The second gate $B$ stretches in one direction and pushes to the side at the same time.

$$A=\begin{pmatrix}2&0\\0&3\end{pmatrix},\qquad B=\begin{pmatrix}1&1\\0&2\end{pmatrix}$$

Each column says where one side of the unit square goes. So the turf left the first gate as a rectangle, $2$ metres by $3$, with an area of $6$. Then it went on through the second gate.

A gate does not ask where a visitor has been before. The gate $B$ got six squares of turf that lay side by side, and it did with each of them what it does with every square: it made a leaning piece of area $2$. Six pieces of $2$ square metres are $12$ square metres, and not $8$.

![Figure 2. The first gate makes six squares of one. The second makes a piece of area 2 out of each square.](figs/02-en.svg)

| The turf | Its two sides | Area |
|---|---|---:|
| On the tray | $(1,0)$ and $(0,1)$ | 1 |
| Behind gate $A$ | $(2,0)$ and $(0,3)$ | 6 |
| Behind gate $B$ too | $(2,0)$ and $(3,6)$ | 12 |

The surveyor laid the turf on the place that he had dug. It covered the place. Then it covered the garden path, the spade and a long chair on which the cat had been asleep.

::: {.verse}
**The Lawn**

| "For six and two," said Oliver,
|     "Are eight, so dig for eight."
| The turf came rolling through the doors
|     And would not stop or wait.
|
| It hid the place, it hid the path,
|     The spade, the garden chair,
| And then a lump went walking off:
|     The cat was under there.
|
| "Six squares went in," said Alice then,
|     "And out of each came two.
| That's twelve. The place has room for eight,
|     And four are left for you."
:::

Two gates in a row are one new gate, and its matrix is the product of the two matrices, as in tale 3.2. We write $BA$, with the first gate on the right, because it stands next to the arrow that comes in: $BA\mathbf v$ means that $A$ takes the arrow $\mathbf v$ first, and then $B$ takes the result.

$$BA=\begin{pmatrix}2&3\\0&6\end{pmatrix},\qquad \det(BA)=2\times6-3\times0=12$$

The determinant of the product is the product of the determinants. This is the **product rule**:

$$\det(BA)=\det B\,\det A$$

## When there are no squares to count

It was easy to count, because the first gate left whole squares. Most gates leave a leaning field, and then no whole squares lie in it. Alice wanted a reason that does not need them.

Take any two sides $\mathbf a_1$ and $\mathbf a_2$, send them through $B$, and measure the field that comes out. This gives a number for each pair of sides. Let us test it with the laws of tale 7.2. If one side is made three times as long, its image behind the gate is three times as long, and so the area is too. If a side consists of two arrows end to end, its image also consists of two arrows end to end, and the two areas add. If both sides are the same arrow, their images are the same arrow, and the area is $0$.

So the laws hold behind the gate as they hold in front of it. One thing is different: the unit square gives $\det B$ and not $1$. In tale 7.2 the laws led to the number of a field step by step, and the unit square came in at the very last step. All these steps can be repeated here.

Take the garden of tale 7.1, with the sides $(3,1)$ and $(1,2)$. Broken along both sides, it is worth $3\times2=6$ unit squares with plus and $1\times1=1$ with minus, which makes $5$. The gate $B$ turns the sides into $(4,2)$ and $(3,4)$. The breaking is the same as before, but behind the gate every unit square has become a piece of area $2$. So the field is worth $6\times2-1\times2=10$, and this is $2\times5$. The sides themselves say the same: $4\times4-2\times3=10$.

For any field it goes like this. Where the unit square counted $1$, it now counts $\det B$, and the whole result becomes $\det B$ times as large.

$$\det(B\mathbf a_1,B\mathbf a_2)=\det B\,\det(\mathbf a_1,\mathbf a_2)$$

If $\mathbf a_1$ and $\mathbf a_2$ are the columns of $A$, this is the product rule. We never used that there were only two sides, so it holds for boxes with three edges and for square matrices of every size.

The steps of tale 7.3 can also be seen in this way. Each step with rows is a small gate: a push has the number $1$, an exchange has $-1$, and a step that doubles a row has $2$. All these numbers are multiplied.

## The same gates in the other order

The surveyor would have liked a lawn that leans less. So he bought a second square of turf, as small as the first one had been, and sent it through $B$ first and then through $A$.

$$AB=\begin{pmatrix}2&2\\0&6\end{pmatrix},\qquad \det(AB)=2\times6-2\times0=12$$

This lawn has the sides $(2,0)$ and $(2,6)$. It has another shape, and $AB$ is another gate than $BA$. But the area is $12$ again. It had to be, since $6\times2$ and $2\times6$ are the same number.

![Figure 3. Both lawns have twelve square metres. Only the order of the gates was different.](figs/03-en.svg)

## The way home

What if one wants the old square of turf back? The way back through the gate $A$ is called $A^{-1}$, the inverse of tale 3.3. It makes everything half as wide and a third as long. Out and home again is the same as staying where one is, and this has the number $1$. So the product rule says

$$\det(A^{-1})\,\det A=1,\qquad \det(A^{-1})=\frac{1}{\det A}=\frac16$$

![Figure 4. Out through a gate with 6 and home through one with 1/6.](figs/04-en.svg)

If the number of a gate is $0$, the way home would need a number that makes $1$ out of $0$. There is no such number, so there is no way home. The turf has been pressed into a line, and nobody can read from a line how wide the turf was.

If the number is not $0$, there always is a way home. In tale 7.3 the determinant was $0$ as soon as one column gave elimination nothing to work with. So here every column has a number that is not $0$, and elimination can go on until the unit matrix is left. Each of its steps can be undone: a push by a push back, an exchange by the same exchange, a doubling by a halving. If we undo them all, the whole gate is undone. So the inverse exists exactly when $\det A\ne0$.

The way home also answers an old worry of the surveyor. His neighbour writes north first and east second. On that map the gate $A$ has the rows $(3,0)$ and $(0,2)$, which is another matrix. Do they still find the same number for the same gate? Let $S$ take the neighbour's map to the surveyor's map. Here $S$ exchanges the two directions, so its number is $-1$. The neighbour can go over to the other map, then through the gate, and then back to his own map. The three numbers are $-1$, $6$ and $-1$, and their product is $6$. With any other map it would be $\det S$, $6$ and $1/\det S$, and that makes $6$ again.

## A mirror, and one more mirror

The signs are multiplied too. A gate that turns the turf over, like the picture in a mirror, has the number $-1$. The roots look at the sky, but the area is the same. A second mirror gives $(-1)\times(-1)=1$, and the green side is up again.

![Figure 5. After one mirror we see the roots. After two mirrors the turf has only been turned.](figs/05-en.svg)

In the picture the first mirror (the dashed line) stands upright and exchanges left and right. The second one stands aslant and exchanges the two directions of the sides. Together they make a quarter turn. In the plane, the gates that keep every length are turns and mirrors, and there are no others. The first side of the unit square can go in any direction. Then the second side must stand at a right angle to it, and it has two places to choose from. One place gives a turn, with the number $1$, and the other gives a mirror, with the number $-1$.

| The gate | Its number | Used twice |
|---|---:|---:|
| A push | 1 | 1 |
| A quarter turn | 1 | 1 |
| A mirror | −1 | 1 |
| Twice as wide | 2 | 4 |
| Half as wide | 1/2 | 1/4 |
| Everything on one line | 0 | 0 |

## Ten times through the same gate

There was a third gate in the hall, a modest one, with the number $2$. It makes one side of the turf twice as long and gives it a quarter turn, so that the next time the other side is doubled. Oliver wondered what happens if one goes through it ten times. He had grown careful, but this seemed safe to him: ten times double is twenty.

After the fifth time the turf measured $32$ square metres, and Oliver stopped carrying it. After the eighth time it measured $256$, and the professor climbed on a table. After the tenth time it lay from wall to wall. The hall is $32$ metres long and $32$ metres wide.

![Figure 6. Each time the turf doubles. After ten times it covers the whole hall. The table shows some of the steps, and the quarter turns are left out.](figs/06-en.svg)

$$\det(A^{10})=(\det A)^{10},\qquad 2^{10}=1{,}024$$

The surveyor sent the turf back through the inverse, which halves it each time, but in the excitement he counted to twenty instead of ten. That was ten times too often, and $1/1{,}024$ of a square metre was left. That is a square with sides of about three centimetres, and one daisy stood on it.

## A door that is too narrow

At the side of the hall there is a door as flat as the slot of a letter box. A thick block of turf goes in there and comes out as a drawing on a sheet of paper. Its matrix $C$ takes three measures and leaves two. Beside it is a door $D$ that puts a drawing back into space, with thickness $0$.

$$C=\begin{pmatrix}1&0&0\\0&1&0\end{pmatrix},\qquad D=\begin{pmatrix}1&0\\0&1\\0&0\end{pmatrix}$$

What number stands over such a door? None. A volume goes in and an area comes out, and the two cannot be compared. So the product rule has nothing to say about a single door. Two doors in a row do have a number, but now the order matters. Send a drawing through $D$ into space, and then through $C$ back onto the sheet. It is as it was, and $\det(CD)=1$. Send a block through $C$ onto the sheet, and then through $D$ back into space. Its thickness has gone, and $\det(DC)=0$.

![Figure 7. From the sheet into space and back, nothing is lost. From space onto the sheet and back, the thickness is lost.](figs/07-en.svg)

There is no such rule for sums either. If we add the matrices of the two gates place by place, we get the rows $(3,1)$ and $(0,5)$, and the determinant is $15$. The sum of the numbers is $8$, the product is $12$, and neither of them helps.

## The road so far

![Figure 8. What a chain of gates does to a field.](figs/08-en.svg)

The surveyor kept the lawn that leans less. The professor wrote the rules on the wall between the two gates, where one has time to read them:

::: {.verse}
**On the Wall between Two Gates**

| Two gates in line? Then multiply.
| Don't add them as you pass them by.
| Exchange the two: the field may lean,
| But just as large will be the green.
| If six goes out, one sixth comes back,
| And not a blade of grass you lack.
| What nought has flattened, flat will stay:
| No number takes that nought away.
| One mirror shows the map reversed.
| A second mirror mends the first.
| When doubling goes ten times around,
| A thousand squares will hide the ground.
:::

A lawn needs an edge. The surveyor had red stones and grey stones in his shed, but his measuring tape lay somewhere under the grass. He had only a slip of paper that said how long two rows of such stones had once been, and in the corner somebody had written: secret method, see the appendix. What kind of secret does one put into an appendix?

## The mathematical secret

> **Product rule.** For two $n\times n$ matrices $A$ and $B$, $\det(AB)=\det A\,\det B$. So also $\det(AB)=\det(BA)$, and $\det(A^k)=(\det A)^k$ for $k=1,2,3,\dots$
>
> **Inverse.** An $n\times n$ matrix $A$ is invertible exactly when $\det A\ne0$. Then $\det(A^{-1})=1/\det A$, and $\det(S^{-1}AS)=\det A$ for each invertible $n\times n$ matrix $S$.
>
> **Turns and mirrors.** If $Q^{\mathsf T}Q=I$, then $\det Q=1$ or $\det Q=-1$.

The product $AB$ means first $B$ and then $A$. The matrix $S$ goes over to another map, and $S^{-1}$ goes back. The condition $Q^{\mathsf T}Q=I$ says that the columns of $Q$ have the length $1$ and stand at right angles to each other. These are the gates that keep all lengths. The quarter turn is one: its columns are $(0,1)$ and $(-1,0)$. Their rule has a short proof: $Q^{\mathsf T}$ has the same determinant as $Q$, so $(\det Q)^2=\det I=1$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Product rule | Six squares, and each becomes two | Know the number of a long chain of gates |
| Other order | Two different lawns, both with twelve | Compare $AB$ and $BA$ |
| Inverse | Out with six and home with one sixth | See whether there is a way back |
| Zero | Turf pressed into a line | Know that no inverse exists |
| Signs | One mirror shows the roots, two show the grass | Know whether a chain turns things over |
| Powers | Turf from wall to wall after ten doublings | Judge a step that is repeated |
| Limits | The letter-box door without a number | Use the rule only for square matrices of the same size |

## Think about it

1. Two matrices of size 4 have $\det A=3$ and $\det B=-2$. Find $\det(AB)$, $\det(A^{-1}B)$ and $\det(2A)$.
2. A gate $N$ is not zero, but if one uses it twice, each arrow becomes $\mathbf 0$. What is $\det N$?
3. Oliver looks for a gate in space that, used twice, turns every arrow $\mathbf v$ into $-\mathbf v$. Is there one? And is there one in the plane?

::: {.answers}
**Answers.** 1. $\det(AB)=-6$ and $\det(A^{-1}B)=\frac13\times(-2)=-\frac23$. In $2A$ each of the four columns is doubled, so $\det(2A)=2^4\times3=48$. 2. Used twice, the gate has the number $(\det N)^2=0$, so $\det N=0$. 3. The gate that turns $\mathbf v$ into $-\mathbf v$ is $-I$, with $-1$ all along the diagonal. In space it has the number $(-1)^3=-1$. No square of a real number is $-1$, so there is no such gate. In the plane $-I$ has the number $(-1)^2=1$, and there is one: a quarter turn, used twice, is a half turn.
:::

## History notes

**Two friends on one day.** In 1812, at one meeting of the Institut de France in Paris, Augustin-Louis Cauchy and Jacques Binet both read about determinants, and both had the product rule. The two were friends. Cauchy's proof was the better one, but Binet had also found out in that year how matrices are multiplied. In 1825 Binet, together with François Arago, wrote a letter of complaint: Cauchy's students knew too little practical mathematics. Nobody knows what the students thought of the letter.

*Source: J. J. O'Connor and E. F. Robertson, "Jacques Philippe Marie Binet" and "Matrices and determinants", MacTutor.*

**Vinegar and aeroplanes.** Olga Taussky-Todd was born in Olomouc in 1906. In 1916 the family moved to Linz, where her father directed a factory that made vinegar, jam and soft drinks, and before her studies she worked there through a summer. From 1943 to 1946 she had a post at the National Physical Laboratory in Teddington, in aerodynamics. She said later that she learned a lot of matrix theory in this work, and she wrote papers about matrices from then on. In such work one matrix often follows another, as one gate follows another in this tale.

*Source: J. J. O'Connor and E. F. Robertson, "Olga Taussky-Todd", MacTutor.*
