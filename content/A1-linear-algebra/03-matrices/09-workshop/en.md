---
title: An Afternoon in the Red Brick Shed
form: 2
quote: "Mmf. Mmmf mmf. Mmmmf?"
by: "Professor Abel, with a toffee, keeping his promise to explain nothing"
---

Professor Abel had promised that on Saturday afternoon everybody might try things first, and that nobody would explain anything before that. He did not quite trust himself. So he put a large toffee into his mouth when he saw Alice and Oliver at the gate, and sat down on the watering can. A toffee of that size takes about an afternoon.

On the workbench lay squared paper, a pencil, a pair of scissors and a square biscuit. There are three experiments. The first one needs four dials, the second one needs the scissors, and the third one needs the biscuit. After the experiments come nine puzzles, and the answers to everything are behind the puzzles.

## The laboratory

### Five wishes for one house

You know this machine from tale 3.1. It has four windows with a dial under each. The left column is the place where the arrow $(1,0)$ lands, and the right column is the place where $(0,1)$ lands. Five people have come with a wish. Each of them has drawn a dashed house and wants the machine to make it out of the small one.

::: {.play #four-dials}
![Figure 1. The small house is blue, and the five wishes are dashed. The black dot is the origin, the point (0, 0).](figs/01-en.svg)

**The four dials.** Set the four dials so that the small house covers the dashed one. Two of the five wishes cannot be granted by any machine with four windows. Guess first which two they are. On paper, copy the small house, look where $(1,0)$ and $(0,1)$ have to land for each wish, and write these two places into the windows as columns.
:::

Here are the corners of the houses, for all who work with a pencil.

| House | Left corner | Right corner | Right eave | Tip of the roof | Left eave |
|---|:---:|:---:|:---:|:---:|:---:|
| The small house | $(0,0)$ | $(2,0)$ | $(2,1)$ | $(1,2)$ | $(0,1)$ |
| 1. In the mirror | $(0,0)$ | $(-2,0)$ | $(-2,1)$ | $(-1,2)$ | $(0,1)$ |
| 2. Asleep | $(0,0)$ | $(0,2)$ | $(-1,2)$ | $(-2,1)$ | $(-1,0)$ |
| 3. In the wind | $(0,0)$ | $(2,0)$ | $(3,2)$ | $(3,4)$ | $(1,2)$ |
| 4. Two steps to the right | $(2,0)$ | $(4,0)$ | $(4,1)$ | $(3,2)$ | $(2,1)$ |
| 5. With a higher roof | $(0,0)$ | $(2,0)$ | $(2,1)$ | $(1,3)$ | $(0,1)$ |

An eave is the place where the wall meets the roof. The left eave is worth a second look, because it stands at $(0,1)$. So it is the tip of the second short arrow, and the place where it goes is the second column. The arrow $(1,0)$ ends at no corner. It goes half of the way to the right corner $(2,0)$, so the first column is half of the place where the right corner goes. The corners keep the names that they have in the small house. In the mirror the right corner lies on the left.

### A leaning window and a pair of scissors

In tale 3.3 you were told that a machine with the windows $a$, $b$ above and $c$, $d$ below makes a leaning window with the area $ad-bc$ out of one small square. You were told this and not shown it. Now you have scissors.

Take the machine $\begin{pmatrix}6&3\\2&4\end{pmatrix}$. Its two arrows are $(6,2)$ and $(3,4)$, so the leaning window has the corners $(0,0)$, $(6,2)$, $(9,6)$ and $(3,4)$. Draw it on squared paper, cut it out, and guess how many squares it holds. Then cut it again, twice.

1. Cut straight down from the corner $(3,4)$. A triangle comes off on the left. Push it over to the right side, where it fits exactly, and fasten it with a strip of sticky paper. Now two sides stand upright, and each is 3 squares high.
2. Cut level from the corner $(9,3)$ to the left. A triangle comes off below. Push it up to the top, where it fits as well.

![Figure 2. The dashed orange lines are the two cuts. After each cut a triangle goes to the other side, and nothing is thrown away. The triangle that moved last has a thick orange edge.](figs/02-en.svg)

On the table lies a rectangle, 6 squares wide and 3 squares high. It has the area 18, and since no paper was lost, the leaning window had the area 18 too. The formula says $6\cdot4-3\cdot2=18$.

What did the scissors do to the numbers? The first cut took half of the first arrow away from the second: $(3,4)$ became $(0,3)$. The second cut took $\frac23$ of the new second arrow away from the first: $(6,2)$ became $(6,0)$.

$$\begin{pmatrix}6&3\\2&4\end{pmatrix}\;\to\;\begin{pmatrix}6&0\\2&3\end{pmatrix}\;\to\;\begin{pmatrix}6&0\\0&3\end{pmatrix}$$

This is the third tool from Edmund's cigar box, which adds a multiple of one line to another. Here it works on columns, and so it stands on the right side of the matrix. A cut and a push never change an area, and so neither does the third tool. With letters it goes the same way. The first cut takes $\frac ba$ of the first arrow $(a,c)$ away from the second arrow $(b,d)$. The second arrow then stands upright and has the height $d-\frac ba\cdot c$. The second cut lays the first arrow level and leaves its width $a$ as it was. So the rectangle has the area $a\cdot(d-\frac ba\cdot c)=ad-bc$. For this $a$ must not be 0, and in the drawing all four numbers were positive. That the formula is right in the other cases too you are only told here.

Now draw windows of your own. If the number comes out negative, the machine has turned the sheet over, and the area is the number without its sign. And try the arrows $(4,2)$ and $(2,1)$ once. You will not need the scissors, because both arrows lie on one line and there is no window to cut out. The number is $4\cdot1-2\cdot2=0$.

### The biscuit with a bite

A matrix need not come from a shop. A movement of the hand can be one too, and then the rules of this chapter hold for it: two movements make a product, the order counts, and there is a way back. For this you need a plate and a square biscuit with a pattern on one side only. Bite off one corner, a small one. Lay the biscuit on the plate with the pattern up and the bite at the upper right. The middle of the biscuit is the origin, and the bitten corner is the point $(1,1)$. There are two moves.

| Move | What the hand does | The machine, seen from above |
|---|---|:---:|
| Turn, $T$ | A quarter turn against the clock | $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ |
| Turn over, $F$ | Over from right to left, like the page of a book | $\begin{pmatrix}-1&0\\0&1\end{pmatrix}$ |

First do $T$ and then $F$, and remember where the bite is. Start again, and do first $F$ and then $T$. Guess before you try: will the biscuit lie in the same way?

The two products know it as well. As always, the move that is done first stands on the right:

$$FT=\begin{pmatrix}0&1\\1&0\end{pmatrix}\qquad TF=\begin{pmatrix}0&-1\\-1&0\end{pmatrix}$$

Send the bitten corner $(1,1)$ through both of them, and compare with the plate.

Now go on as long as you like, with turns and turnings over in any order. In how many different ways can the biscuit come to lie? The bite can be at four corners, and one of two sides is up. That makes at most $4\cdot2=8$ ways, and all eight can be reached.

![Figure 3. All the ways in which the biscuit can lie. A blue arrow is a quarter turn against the clock, an orange arrow turns the biscuit over. The dots are the pattern.](figs/03-en.svg)

The picture is also a map, like the map of Thomas in tale 3.8, with eight places and with one-way roads for the turns. Look at the blue arrows. In the upper row they run to the right, and in the lower row they run to the left. That is why the order counts: once the biscuit has been turned over, a quarter turn leads the other way.

Follow the arrows with a finger, and you will find that no place is further from the start than three moves. A hundred moves can always be replaced by three or fewer. You will also find a way back for the quarter turn that never turns with the clock: turn over, turn, turn over. In numbers this is $FTF=T^{-1}$.

Both moves have a way back, and so has each list of moves. Only the last move of the afternoon had none. Oliver made it, and it left crumbs.

## Puzzles

1. The matrix $P$ has 3 rows and 2 columns, and $Q$ has 4 rows and 3 columns. How many numbers does each of them take, and how many does it give? Which of the products $PQ$ and $QP$ exists, and what size has it?
2. If you run the machine $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ twice, nothing has happened. So it is its own inverse, and so is $I$. Find two more machines like that.
3. The machines $A$ and $B$ have the same size, and each has a lever with the word BACK. Must $AB$ have one? Must $A+B$ have one?
4. A matrix $A$ has 3 rows and 5 columns. What are the sizes of $A^{\mathsf T}$, $A^{\mathsf T}A$ and $AA^{\mathsf T}$? Which of the three must be symmetric?
5. Somebody has lost the table of an order and kept only Alice's card $L=\begin{pmatrix}1&0\\3&1\end{pmatrix}$ and the rest $U=\begin{pmatrix}2&1\\0&4\end{pmatrix}$. Solve $LU\mathbf x=(5,19)$ without working out $LU$.
6. A machine with sixteen windows is cut into four blocks, $\begin{pmatrix}A&B\\0&D\end{pmatrix}$, and $A$ and $D$ are invertible. About $B$ you know nothing. Is the large machine invertible?
7. Thomas would like a town with five places, in which exactly three roads begin at each place. The roads go both ways, and no road leads from a place back to itself. Why can nobody build it? Think of the adjacency matrix, or of the ends of the roads.
8. Send the arrow $(1,0)$ through the machine $\begin{pmatrix}0&-1\\1&1\end{pmatrix}$, and send the result through the same machine again, and so on. When does the arrow come home? What follows for all other arrows?
9. Edmund's machine $\begin{pmatrix}1&2&5\\4&3&2\end{pmatrix}$ takes tins of tea, bags of sugar and sacks of flour, and gives the weight in kilograms and the price in coins. Work out both for an order of 20 bags of sugar, and for an order of 11 tins of tea, 2 bags of sugar and 5 sacks of flour. What does this say about a lever for this machine?

::: {.answers}
**Answers.** *The five wishes.* Wishes 1, 2 and 3 can be granted, with $\begin{pmatrix}-1&0\\0&1\end{pmatrix}$, $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ and $\begin{pmatrix}1&1\\0&2\end{pmatrix}$. Wish 4 cannot, because the corner $(0,0)$ would have to move, and each matrix leaves it where it is. Wish 5 cannot either. The ground and the left eave are to stay as they are, so $(1,0)$ and $(0,1)$ must stay. Then each point stays, and the tip with them. *The biscuit.* It does not lie in the same way. $FT$ sends $(1,1)$ to $(1,1)$, so the bite is at the upper right. $TF$ sends $(1,1)$ to $(-1,-1)$, so the bite is at the lower left. The smooth side is up both times.

1. $P$ takes 2 numbers and gives 3. $Q$ takes 3 and gives 4. In $QP$ the machine $P$ works first, and its 3 numbers fit into $Q$. So $QP$ exists, with 4 rows and 2 columns. $PQ$ does not exist, because $Q$ gives 4 numbers and $P$ takes 2.

2. For example turning over, $\begin{pmatrix}-1&0\\0&1\end{pmatrix}$, and the half turn, $\begin{pmatrix}-1&0\\0&-1\end{pmatrix}$. There are stranger ones, such as $\begin{pmatrix}1&1\\0&-1\end{pmatrix}$. Multiply it by itself and see.

3. $AB$ must have one: first undo $A$ and then undo $B$, so $(AB)^{-1}=B^{-1}A^{-1}$. For $A+B$ there is no such promise. If $A=I$ and $B=-I$, both have a lever, and the sum is the zero matrix, which has none.

4. $A^{\mathsf T}$ is $5\times3$, $A^{\mathsf T}A$ is $5\times5$ and $AA^{\mathsf T}$ is $3\times3$. The last two are always symmetric. $A^{\mathsf T}$ is not even square.

5. Down the stairs with $L\mathbf c=(5,19)$: $c_1=5$ and $c_2=19-3\cdot5=4$. Up the stairs with $U\mathbf x=(5,4)$: $x_2=\tfrac44=1$ and $x_1=\tfrac{5-1}2=2$. So $\mathbf x=(2,1)$.

6. Yes. Start with the lower group: $D$ is invertible, so the lower part of the output gives back the lower part of the input. Then you know what $B$ has added to the upper part. Take it away, and undo $A$. The numbers in $B$ may be anything.

7. Each of the five rows of the table would have the sum 3, and all entries together would make 15. But each road is counted twice in the table, once from each end. So the sum must be even, and 15 is not.

8. The arrow goes to $(0,1)$, $(-1,1)$, $(-1,0)$, $(0,-1)$, $(1,-1)$ and back to $(1,0)$. That is six runs. The arrow $(0,1)$ is on the same round trip, so it is home after six runs too. All other arrows are built from these two, and so all of them come home. The sixth power of the matrix is $I$.

9. Both orders weigh 40 kilograms and cost 60 coins. Two different orders give the same two numbers, and so no lever can know which one went in. This happens with each machine that takes three numbers and gives only two. In the language of Chapter 2, two equations cannot fix three unknowns.
:::

## The notebook of the chapter

| Tale | Idea | Picture to remember | The question that it answers |
|---|---|---|---|
| 3.1 | Matrix | Four windows, two landing places | How can a few numbers move each point of a sheet? |
| 3.1 | What a matrix cannot do | The house with a nail in its corner | Can this wish be granted at all? |
| 3.2 | Product $AB$ | Two machines on a belt from right to left | What do two steps do together, and in which order? |
| 3.3 | Inverse $A^{-1}$ | The lever with the word BACK | How do we get back? |
| 3.3 | Singular | A giraffe and a hedgehog that became one line | When is there no way back? |
| 3.4 | Elementary matrices | Three tools in a cigar box | Of what small steps is a machine made? |
| 3.5 | Transpose $A^{\mathsf T}$ | One book, turned on its side | How do we read the same table from the other side? |
| 3.6 | Blocks | The machine in four pieces | What depends on what, and what does not? |
| 3.7 | $A=LU$ | Down the stairs and up the stairs | How do we solve a hundred problems with one table? |
| 3.8 | $M^k$ | The wood and the bridge, one road before the castle | How many ways are there with $k$ roads? |

::: {.verse}
**What Is in the Shed**

| One box with four windows, one slot and one tray.
| One lever marked BACK, for a change gone astray.
| One press with no lever. Two lines lie in there,
| And which was the hedgehog? The lines do not care.
|
| Three tools in a box, and no screw left behind.
| Two clerks with two books who are both of one mind.
| One card that remembers what Oliver took.
| Some sparrows asleep in a zero-block nook.
|
| One candle, one cheese, and the card was the same:
| The order of work is the one thing to blame.
| One postman, still counting the ways to the gate.
| One biscuit. No, none. You have come rather late.
:::

## The next door

Before they locked the shed, Alice swept up the crumbs and found two slips of paper under the workbench. On the first one stood $1+2x$, and on the second one $3+4x$. Somebody had wanted to know the sum, and had written it below: $4+6x$.

She took a third slip and wrote $(1,2)+(3,4)=(4,6)$. Then she doubled the first slip and got $2+4x$, and she doubled the arrow $(1,2)$ and got $(2,4)$. The numbers did the same on both sides, step by step. But $1+2x$ has no length that one could measure with a ruler, and it points nowhere.

She showed the slips to the professor. He had just come to the end of his toffee, and one could see that he would have liked to say a great deal. He looked at the clock. It was still Saturday. So he only took a dark blue book from the shelf, put it into her hands and opened the garden gate for them. On the cover stood two words, *Vector Spaces*.

Is there a world without arrows that keeps the same laws?
