---
title: The Hall on a Kitchen Table
form: 2
quote: "I was going to be dinner. Now I am a straight line."
by: "A stick of spaghetti"
---

Professor Abel has a kitchen table, but few people have seen it, because it lies under his books. For this evening he had put the books into the bath. There they were quite safe, he said, as long as nobody turned the tap.

Dunmirra had come up in the lift with the others, for the first time in nine years. She wanted to see whether the hall with the echo can be carried home. She sat down beside the kettle, shut her eyes, and said that it would boil in four minutes, and it did. On the table lay a packet of spaghetti, a ruler with millimetres, squared paper, a pencil, six slips of paper, a bag of dried beans, a die and two coins. Alice took the three cards out of her pocket. Euclid the cat took one stick of spaghetti, for a purpose of his own.

The three experiments below need no more than this. At some places you must guess before you go on. The answers stand at the end of the puzzles.

![Figure 1. What the three experiments need: two sticks, a ruler, squared paper, a pencil, three cards, six slips, beans, a die and two coins.](figs/01-en.svg)

## The laboratory

### First experiment: the loudest push

This is a game for two people with squared paper and a pencil. Dunmirra wrote a new plate on the back of an envelope. It takes a push, which is a pair of numbers, and gives back another pair:

$$A=\begin{pmatrix}2&-4\\2&1\end{pmatrix},\qquad A\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}2x-4y\\2x+y\end{pmatrix}$$

1. Choose one of three ways to measure a pair, all without minus signs: the **sum** of both numbers, the **length** of the arrow by Pythagoras, or the **largest entry**.
2. Each player writes down a push of size $1$ and does not show it. Numbers with a minus sign are allowed.
3. Work out both answers and measure them in the same way as the pushes. The louder answer wins. Then play again with the next way to measure.

For the length it is not easy to find pushes of size exactly $1$. These will do: $(1,0)$, $(0,1)$, $(0.6,\,0.8)$, $(0.8,\,0.6)$, and the same numbers with one or two minus signs. This is how the first evening went:

| Measured by | Player | Push | Answer | Size of the answer |
|---|---|---|---|---:|
| Sum | Oliver | $(1,\,0)$ | $(2,\,2)$ | 4 |
| Sum | Alice | $(0.5,\,-0.5)$ | $(3,\,0.5)$ | 3.5 |
| Length | Oliver | $(0.6,\,0.8)$ | $(-2,\,2)$ | 2.83 |
| Length | Alice | $(0.8,\,0.6)$ | $(-0.8,\,2.2)$ | 2.34 |
| Largest entry | Oliver | $(1,\,1)$ | $(-2,\,3)$ | 3 |
| Largest entry | Alice | $(0,\,1)$ | $(-4,\,1)$ | 4 |

Dunmirra listened to all six with her eyes shut and said that for none of the three had anybody found the loudest. Guess first: the largest number on the plate is $4$, without its sign. For which of the three ways can an answer be larger than $4$? *Then find the loudest answer for each of them.*

::: {.play #worst-push}
![Figure 2. The plate from the envelope, measured by length. On the left the push (0.6, 0.8) on the circle of all pushes of size 1, on the right its answer (-2, 2).](figs/02-en.svg)

On paper: for the sum, the pushes of size $1$ form a diamond, and it is enough to try its four corners. For the largest entry they form a square, and again the four corners are enough. For the length there are no corners. Work out the square of the length of the answer, $(2x-4y)^2+(2x+y)^2$, and look at the parts with $xy$. The first bracket gives $-16xy$, and the second gives $+4xy$. So add the second bracket three more times, that is $3(2x+y)^2$, and all parts with $xy$ cancel. What is left tells you how large the answer can be at most. The answer is that large when nothing was added.
:::

Why are corners enough? A push on a side of the diamond or the square is a mixture of the two corners at the ends of this side, and the two shares add up to $1$. So its answer is the same mixture of two answers, and a mixture is never larger than the larger of the two.

### Second experiment: two sticks that cross

You need two sticks of uncooked spaghetti, squared paper and the ruler. (Cooked spaghetti was tried too. It is not a straight line in any sense.)

1. Lay the two sticks across each other. Mark on the paper where they cross.
2. Go $100$ millimetres along the first stick from the crossing, and measure the shortest way from there to the second stick. Call this the opening. At a right angle it is $100$ millimetres, and for sticks that lie almost on each other it is small.
3. Now push the second stick sideways by $2$ millimetres, which is about its own thickness, and do not turn it. How far does the crossing travel along the first stick?

Oliver said $2$ millimetres, since that is how far one has pushed. At a right angle he was right.

| Opening | The crossing travels | Condition number $\kappa$ |
|---:|---:|---:|
| 100 mm | 2 mm | 1 |
| 50 mm | 4 mm | 3.7 |
| 10 mm | 20 mm | 19.9 |
| 5 mm | 40 mm | 40.0 |
| 2 mm | ? | ? |

![Figure 3. The second stick is pushed sideways by 2 mm each time. With an opening of 50 mm the crossing travels 4 mm, and with an opening of 10 mm it travels 20 mm.](figs/03-en.svg)

The reason fits on the paper. Start at the old crossing and walk along the first stick. On every $100$ millimetres you move away from the old line of the second stick by the opening, say by $10$ millimetres. The pushed stick lies $2$ millimetres beside this old line. So you meet it as soon as you are $2$ millimetres away, and that is after a fifth of $10$, so after a fifth of $100$ millimetres. In general the crossing travels $2\cdot\frac{100}{\text{opening}}$ millimetres.

These are the two rods of tale 13.3. A straight line is an equation with two numbers in front of $x$ and $y$, so two sticks make a plate with two rows, and the crossing is the answer that one looks for. The last column gives its condition number, the greatest factor by which a relative mistake can grow. (Everything is measured by length here. First each row of the plate is divided by its own length. Then $\kappa=\sqrt{\frac{1+c}{1-c}}$, where $c$ is the cosine of the angle between the sticks. We take this formula on trust.) Look at the lower rows: half of $\kappa$ is nearly the number of millimetres that the crossing travels for each millimetre of the push.

Before you read the answers, fill in the last row. Then try it. It is hard to do, and the table says why: with such an opening your own hand is the moth.

### Third experiment: three cards in a ring

Take three cards, A, B and C, and read their order from the top of the pile to the bottom. There are six orders. Write each on a slip of paper and lay the slips in a ring, in this sequence: ABC, BAC, BCA, CBA, CAB, ACB. Put a bean on ABC.

Now throw a coin. Heads: exchange the two upper cards. Tails: exchange the two lower cards. Then move the bean to the new order. Oliver's first five throws went like this:

| Throw | Coin | New order |
|---:|---|---|
| 1 | heads | BAC |
| 2 | tails | BCA |
| 3 | heads | CBA |
| 4 | tails | CAB |
| 5 | tails | CBA |

The bean goes to a neighbouring slip at each throw, and never further. That is how the ring was laid: of two neighbours, one comes from the other by exchanging the two upper cards, or the two lower ones. So the bean is a moth in a ring of six lamps, as in tale 13.7. Put it back on ABC and throw ten times. On which slips can it lie then, and on which never?

![Figure 4. The ring of the six orders. An orange line exchanges the two upper cards, a blue line the two lower ones.](figs/04-en.svg)

The evening ended with a contest between three ways to shuffle these cards.

| Shuffle | What one does each time |
|---|---|
| The coin | Heads: exchange the two upper cards. Tails: the two lower ones |
| The coin with a rest | First throw a second coin. If it shows heads, do nothing. If tails, throw the first coin as above |
| Oliver's way | Take the top card and throw a die. Put the card back on top for 1 or 2, in the middle for 3 or 4, at the bottom for 5 or 6 |

A perfect shuffle would give each of the six orders the chance $\frac16$. Some orders have more than that, and what they have too much must move elsewhere. This is the share astray of tale 13.7. At the start all of it is on ABC, so $\frac56$ is astray. *Which of the three ways gets this share below one hundredth first? Is there one that never does?* Put your guess on paper, under the kettle, and then count.

::: {.play #three-shuffles}
![Figure 5. The chances of the six orders after one shuffle with the coin. The line stands at one sixth.](figs/05-en.svg)

On paper: put $64$ beans on ABC and let the beans follow the chances exactly. For the coin with a rest, half of each heap stays at each shuffle, a quarter goes to the slip on the left and a quarter to the slip on the right. Move all heaps at the same moment. Three shuffles can be done without cutting a bean. Compare the share astray after the first, the second and the third, and you see the factor by which it shrinks. Do the same for the coin without rest, where half of each heap goes each way.
:::

## Puzzles

1. A plate has the rows $3$, $-4$ and $5$, $2$. What is its size for the sum, and for the largest entry? Find two worst pushes for the largest entry that point in different directions, and not just opposite ones.
2. Which of these echoes dies out, if each answer goes in again? The plate with the rows $\frac12$, $100$ and $0$, $\frac13$. The plate with the number $0.6$ in all four places. The plate with the rows $0$, $2$ and $\frac14$, $0$.
3. Each evening Professor Abel takes a fifth of the tea out of his tin. Each morning he puts $60$ grams in. How much is in the tin in the morning, in the long run? Does it matter how full it was at first?
4. Two sticks have an opening of $4$ millimetres. How far does the crossing travel if one stick is pushed sideways by $1$ millimetre? And another question of the same kind: a plate has the condition number $1000$, and the relative mistake of the readings is at most $\frac1{100\,000}$. What does that promise for the answer?
5. In the plate of the sandwich, with the rows $10$, $1$, $1$ and $1$, $5$, $1$ and $0$, $1$, $1$, replace each $1$ that is not on the diagonal by $t$. Turn $t$ up from $0$. Which two circles touch first, and when? Up to which $t$ do the circles promise that the plate has an inverse?
6. On the rim of Euclid's drum, two heights that lie a quarter turn apart always add up to $4$. In the table of tale 13.5 they were $2$ and $2$, or $2.96$ and $1.04$. Why? What is the sum for another symmetric plate with two dials?
7. A plate has the rows $0$, $1$, $0$ and $0$, $0$, $1$ and $1$, $1$, $0$. Draw its map. Is it irreducible, and is it primitive? Send in the push $(3,4,5)$ and say between which two numbers the largest eigenvalue lies.
8. Two cards and a coin that is not fair: with the chance $\frac9{10}$ one exchanges the cards, and with $\frac1{10}$ one does nothing. What is the steady state, and what is the second eigenvalue? After how many throws is less than a hundredth of the first share astray left? And what would a fair coin do?

::: {.answers}
**Answers.**

1. The columns add up to $3+5=8$ and $4+2=6$, so the sum gives $8$. The rows add up to $7$ and $7$, so the largest entry gives $7$. The push $(1,-1)$ gives $(7,3)$, and $(1,1)$ gives $(-1,7)$. Each row has its own worst push.
2. The first dies out. Below the diagonal is $0$, so the eigenvalues are $\frac12$ and $\frac13$, though the first beats can be very loud. The second grows: $(1,1)$ becomes $(1.2,\,1.2)$, so $1.2$ is an eigenvalue, and it does not help that each number on the plate is less than $1$. The third dies out, because two beats together halve every push.
3. When the tin has settled at $x$ grams in the morning, $\frac45x+60=x$, so $x=300$. The start does not matter. What was in the tin at first becomes $\frac45$ of itself each day and dies like an echo.
4. It travels $1\cdot\frac{100}4=25$ millimetres. The relative mistake of the answer is at most $1000\cdot\frac1{100\,000}=\frac1{100}$, one percent. It can be much smaller.
5. The strings have the lengths $2t$, $2t$ and $t$. The circles round $10$ and $5$ touch when $10-2t=5+2t$, so at $t=\frac54$. Those round $5$ and $1$ would touch at $t=\frac43$ only. The number $0$ is outside of all circles as long as $1-t>0$, so up to $t=1$, with $t=1$ itself left out. After that the circles promise nothing, but this does not mean that the inverse is gone. The determinant is $50-11t^2+t^3$, and for $t=\frac54$ it is about $34.8$.
6. A quarter turn makes $(-y,x)$ of $(x,y)$. The two heights are $2x^2+2xy+2y^2$ and $2y^2-2xy+2x^2$. Together that is $4(x^2+y^2)=4$. For the rows $a$, $b$ and $b$, $c$ the middle parts cancel in the same way, and the sum is $a+c$. If one takes the highest and the lowest point, one sees that $a+c$ is the sum of the eigenvalues.
7. In the map dial 1 feeds dial 3, dial 2 feeds dials 1 and 3, and dial 3 feeds dial 2. From each dial one comes to each other, so the plate is irreducible. There is a round trip with 2 steps, from 2 to 3 and back, and one with 3 steps, from 1 to 3 to 2 to 1. With steps of both kinds no push has to take turns, and after 5 beats each dial reaches each. The plate is primitive. The answer to $(3,4,5)$ is $(4,5,7)$, with the quotients $\frac43$, $\frac54$ and $\frac75$. So the largest eigenvalue lies between $1.25$ and $1.4$. (It is about $1.325$.)
8. The plate has the rows $0.1$, $0.9$ and $0.9$, $0.1$. Both orders have the chance $\frac12$ in the steady state. The difference $(1,-1)$ becomes $(-0.8,\,0.8)$, so the second eigenvalue is $-0.8$: the larger chance changes sides at each throw and comes nearer to one half. What is left is $0.8^k$, which is $0.0115$ for $20$ throws and $0.0092$ for $21$. So it takes $21$ throws. A fair coin makes everything right with a single throw, since its second eigenvalue is $0$.

*The loudest push.* All three go above $4$. The sum reaches $5$ with $(0,1)$, whose answer is $(-4,1)$. The largest entry reaches $6$ with $(1,-1)$, whose answer is $(6,1)$. For the length the sum with the part that was added is $20(x^2+y^2)=20$, so the answer has at most the length $\sqrt{20}\approx4.47$. This is reached when $2x+y=0$, by the push $(1,-2)$ divided by $\sqrt5$, about $(0.45,\,-0.89)$. Its answer is about $(4.47,\,0)$. The opposite pushes are just as loud.

*The last row of the sticks.* The crossing travels $2\cdot\frac{100}2=100$ millimetres, and $\kappa$ is about $100$.

*The coin and the ring.* Number the slips from $0$ to $5$, beginning with ABC. Each throw leads from an even number to an odd one or back. So after ten throws the bean is on ABC, BCA or CAB, and never on the other three. This is why the coin alone never settles: at least half of the chance is always astray.

*The three ways to shuffle.* With a rest, the $64$ beans become $32$, $16$, $0$, $0$, $0$, $16$, then $24$, $16$, $4$, $0$, $4$, $16$, then $20$, $15$, $6$, $2$, $6$, $15$. The share astray is $\frac12$, $\frac38$, $\frac9{32}$, so the factor is $\frac34$. Tale 13.7 gives the same number for a ring of six: $\frac12+\frac12\cos\frac{2\pi}6=\frac34$. After $15$ shuffles the share is below one hundredth. Oliver's way has the factor $\frac13$ and needs $5$. This time he was first, and for a good reason.
:::

## The notebook of the chapter

While the others tidied up, Alice wrote the seven tales on one page.

| Tale | The question | What one works out | What it tells | Take care |
|---|---|---|---|---|
| The three notices | How loud can one beat be? | The norm $\lVert A\rVert$ | No push of size $1$ gets a larger answer | Say which ruler you used |
| The echo | Does it die out? | The spectral radius $\rho(A)$ | It dies out exactly if $\rho(A)<1$ | At first it can become louder |
| The moth | How far can a wrong reading mislead? | $\kappa(A)=\lVert A\rVert\,\lVert A^{-1}\rVert$ | The greatest factor for a relative mistake | The determinant does not warn you |
| The circles | Where are the eigenvalues? | The diagonal, and the rest of each row | Each one lies in a disc | A disc can be empty |
| The drum | How high is the rim? | The height $\mathbf x^{\mathsf T}A\mathbf x$ | Highest and lowest are eigenvalues | Only if the plate is symmetric |
| The umbrella stand | Where does each start go? | Answer divided by push | One direction without minus signs is left | If there is a $0$, draw the map |
| The shuffle | How long must one wait? | $\gamma$, the second eigenvalue without its sign | The share that is left after each step, in the long run | With $\gamma=1$ it need not settle |

Under the table she wrote one more sentence. The norm speaks about one beat and the eigenvalues speak about the long run, and only for some plates, such as the symmetric ones with the length as the ruler, do both say the same.

::: {.verse}
**Four Questions for a Machine**

| How loud can one beat ever be?
| Try every push, and you will see.
| How far can one small moth mislead?
| Far, if two rods almost agreed.
| How long until the start is lost?
| The gap to one will set the cost.
|
| Where is the highest point? The cat
| Walked all the rim and slept on that.
| Four questions, and you need not shout.
| A kitchen table finds them out.
:::

Then the professor cooked the spaghetti, all but the two straight lines. Those he put into a drawer with the label *Used*.

## The next door

Dunmirra had brought something up with her in the pocket of her coat. It was a small adding machine from another hall, with a crank and a window for numbers. The window has room for three digits, and the machine rounds everything to fit. Downstairs they do all their bills with it.

Oliver wanted to enter the two rods of tale 13.3 in a finer version, with $1.001$ in the corner in place of $1.01$. He set the digits one by one, turned the crank, and the window said $1.00$.

![Figure 6. On paper the two rods are different. The machine keeps three digits, and there they are the same.](figs/06-en.svg)

He set them once more, and it said so again. In the machine both rods were now exactly alike, and from two dials that always agree nobody can find out how far two handles were turned. On paper it could be done. Alice looked at the page with the seven tales. Every number on it had been exact, or at least as exact as anybody wanted. What are they worth if the engine keeps three digits only?
