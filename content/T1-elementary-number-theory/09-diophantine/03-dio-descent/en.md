---
title: The Stair That Only Goes Down
form: 2
quote: "I have now gone down eight steps and have seen no end. I have seen a potato."
by: "Oliver, from the cellar"
---

The gentleman in the grey hat ordered a cellar stair without an end. He liked going down, he said, and it annoyed him each time that he had to stop. Hollakarr wrote the order in her book. For stairs she had one rule, and it was painted over the door of the workshop: on each step stands its height above the floor, in whole hand-breadths, and each step is lower than the one before.

Oliver went into the cellar of the new barn with a lantern, to see how much room there was. The first nine steps were in place already. "Forty!" he called up from the first one, and then "Thirty-three!" and then "Twenty-seven!" The numbers became smaller, and so did the voice. The ninth step was one hand-breadth high. Under it was the floor, and on the floor lay a potato.

The gentleman was not content. Nine steps were nothing, he called down, somebody had started too low. Can a stair of whole numbers go down for ever, if only it starts high enough?

## A stair of whole numbers

Oliver was on his side. Start at a million, he said. But think of the slowest stair that begins there. It goes down by one each time, and after a million steps it stands on the floor. All others are there sooner. You may choose the first number as large as you like, but you have to choose one, and from then on the steps are counted.

In a village with fractions the gentleman might have had better luck. There the steps can have the heights $1$, $\frac12$, $\frac14$, $\frac18$ and so on. Each is lower than the one before, and none of them is the floor. So it is the whole numbers that stop him, and the floor. Without a floor, down through $-1$, $-2$, $-3$, he could go on as well.

![Figure 1. On the left, whole numbers: the stair must reach the floor. On the right, halves of halves: each step is lower, and the floor is never reached.](figs/01-en.svg)

That is no deep secret. A child knows it from falling down the stairs. And yet this one fact about stairs can show that something does not exist, not among small numbers, not among large ones, not anywhere.

::: {.verse}
**The Lantern Goes Down**

| He took the lantern, went below,
| And called the numbers, strong and slow:
| "Now twenty-two! Now sixteen! Now
| I have bumped something with my brow!"
| The gentleman called down, "And then?"
| "Eleven! Seven! Four!" And when
| He came to "One!", there was no more.
| "What's under one?" "The cellar floor."
| "And under that?" "I cannot say.
| There's a potato in the way."
:::

## A door with a whole brace

The gentleman ordered a door as well. It should be square, with a brace from corner to corner, as on many a barn door. And since this is the village where nothing is cut in half, the side and the brace should both be whole. Call the side $q$ and the brace $p$. The brace is the long side of a right triangle with two legs $q$. (If you write $\sqrt2=\frac pq$ and square both sides, you are asking for the same.) So we need

$$p^2=q^2+q^2=2q^2.$$

Hollakarr had wanted such a door for years. She opened her book at the page of the best tries.

| Side $q$ | Brace $p$ | $p^2$ | $2q^2$ | Missed by |
|---:|---:|---:|---:|---:|
| 2 | 3 | 9 | 8 | 1 |
| 5 | 7 | 49 | 50 | 1 |
| 12 | 17 | 289 | 288 | 1 |
| 29 | 41 | 1681 | 1682 | 1 |
| 70 | 99 | 9801 | 9800 | 1 |

Oliver was full of hope. The doors grow and grow, and the miss is still only $1$, which is next to nothing on a door as large as that. Somewhere further down the page, he thought, it had to come out exactly.

Alice knew that a longer page would not help. It could find a door, if there is one. It could never say that there is none. So she did the opposite of searching. She supposed that somebody had such a door, with a whole $q$ and a whole $p$. She drew it on paper, and folded the paper along the brace. That was allowed. Folding is not cutting.

Now she had a triangle with two legs $q$ and the long side $p$. She folded once more, so that one leg came to lie on the long side. The leg covers a length $q$ there, and a piece $p-q$ sticks out.

![Figure 2. The leg q is folded onto the long side p. In the corner a small triangle is left (orange). It has the same shape as the large one, and its sides are p − q and 2q − p.](figs/02-en.svg)

Look at the small triangle in the corner that nothing covers. It has a right angle where the corner of the paper came to lie, and it still has the pointed corner of the large triangle. So it has the same shape, with two equal legs. One leg is the piece that sticks out, $p-q$, and so the other leg is $p-q$ too. This other leg lay on the bottom side before the fold. So from the bottom side $q$ there remains

$$q-(p-q)=2q-p,$$

and this is the long side of the small triangle. If $p$ and $q$ are whole, then $p-q$ and $2q-p$ are whole too. And $p-q$ is not $0$: $p^2=2q^2$ is larger than $q^2$, so $p$ is larger than $q$. So here is a second door, with a whole side and a whole brace, and it is smaller!

And with the second door you can do the same. It gives a third one, the third gives a fourth, and all of them have whole sides that become smaller and smaller. That would be a stair of whole numbers without an end, just what the gentleman had ordered. But there is no such stair. So there was no such door at the top of it either.

In numbers: $\sqrt2$, the brace of a door with side $1$, is not a fraction of whole numbers. Such a number is called **irrational**.

## Why the near misses may go down

"But my doors are here," said Oliver, and he put his finger on the row with $12$ and $17$. "I can fold them too." He was right to ask. The rule turns $12,17$ into $5,7$, then into $2,3$, then into $1,1$, and then into $0,1$. This stair stops at the floor, as a stair should, and nobody has to disappear.

![Figure 3. The near miss 12, 17 goes down step by step, always with a miss of 1. At the bottom stands a door with side 0 and brace 1.](figs/03-en.svg)

The difference lies in the miss. Work out $p^2-2q^2$ on each step, and you find $1,-1,1,-1,1$. The rule only changes the sign of a miss, and its size stays the same. So here the size is always $1$, and the last step may be that strange door with side $0$ and brace $1$. It is no use as a door, but it is a perfect miss by $1$. A true door misses by $0$. All the doors under it miss by $0$ too. So the side can never be $0$, since the brace would be $0$ as well, and $p$ is always larger than $q$. Such doors have no floor to stand on.

By the way, you have a near miss at home. A sheet of A4 paper is $210$ by $297$ millimetres. Divide by three, and it is $70$ by $99$, the last row of the table. The makers want $\sqrt2$ between the sides, because then a sheet that is folded in the middle has the same shape as before. In whole millimetres nobody can give it to them, so they took a good miss.

## The stair as a method

This way of proving is called **infinite descent**. You suppose that there is an answer. From it you make a second answer *of the same kind*, with a smaller positive whole number. Then there is no answer at all, not even the first.

Each word in it carries some weight. The second answer must be of the same kind, or you cannot go on from it. The step must work from each answer, and not only from some. And the number that shrinks must be whole and never fall below the floor.

## Can both legs be squares?

Now to the question that had kept Oliver awake. A frame is a right triangle with whole sides. In $3,4,5$ one leg is a square number, and in $9,40,41$ too. Is there a frame in which both are? Its legs would be $x^2$ and $y^2$, and

$$x^4+y^4=z^2.$$

How near can one come? The frame $225,272,353$ has one square leg, $225=15^2$. Let us first take this one apart, with numbers only. Its pair is $17$ and $8$, because $17^2-8^2=225$, $2\cdot17\cdot8=272$ and $17^2+8^2=353$. Now read the first of these as $15^2+8^2=17^2$. So a second frame, $15,8,17$, sits inside the first. Its own pair is $4$ and $1$, for $8=2\cdot4\cdot1$ and $17=4^2+1^2$. So the other leg is $272=2\cdot17\cdot8=4\cdot(4\cdot1\cdot17)$. For $272$ to be a square, the product $4\cdot1\cdot17$ would have to be one. The $4$ is a square and the $1$ is a square, but the $17$ is not. That is where it breaks.

Must it break each time? Suppose somebody has a frame with two square legs. If $x$ and $y$ have a common prime, we shrink the frame first, and the legs stay squares. So let it be primitive, with $y$ even. Then, as each primitive frame, it comes from a pair $m,n$:

$$x^2=m^2-n^2,\quad y^2=2mn,\quad z=m^2+n^2$$

Read the first equation again, as $x^2+n^2=m^2$. A second frame sits inside the first, with the sides $x$, $n$, $m$. It is primitive too, and $x$ is odd, so it has a pair of its own, $r,s$, with $n=2rs$ and $m=r^2+s^2$. Put both into $y^2=2mn$, and you get $y^2=2(r^2+s^2)\cdot2rs$. Divide by $4$:

$$\left(\frac y2\right)^2=r\cdot s\cdot(r^2+s^2)$$

Here a square is shared among three baskets, and no two of them have a common prime. For $r$ and $s$ this is so because they are the pair of a primitive frame. And a prime that divides $r$ and $r^2+s^2$ would also divide $s^2$, and so $s$. So no pair of primes is torn apart, and each basket holds a square on its own: $r=u^2$, $s=v^2$ and $r^2+s^2=w^2$.

Oliver had followed all this with one finger on the paper, and now he was faster than the others. If $r$ is $u^2$ and $s$ is $v^2$, then $u^4+v^4=w^2$. "That is my frame!" he shouted. "It is inside itself!"

And so it was. The legs $u^2$ and $v^2$ are both squares again. The long side $w$ is at most $w^2$, which is $m$, and $m$ is smaller than $m^2+n^2$, which is $z$. An answer of the same kind, and smaller. That is the stair, and it means that there is no such frame.

![Figure 4. A frame with two square legs would hide a second frame, and that one a third, again with two square legs, but smaller.](figs/04-en.svg)

Here is the walk with letters, and next to it the walk with numbers from before.

| Step | In the proof | With 225, 272, 353 |
|---|---|---|
| The frame | $x^2,\ y^2,\ z$ | $15^2,\ 272,\ 353$ |
| Its pair | $m,\ n$ | $17,\ 8$ |
| The frame inside | $x,\ n,\ m$ | $15,\ 8,\ 17$ |
| Its pair | $r,\ s$ | $4,\ 1$ |
| Three baskets | $r,\ s,\ r^2+s^2$ | $4,\ 1,\ 17$ |

So $272$ at the top is not a square, because $2^4+1^4=17$ at the bottom is not one.

With this, fourth powers are done too. If $x^4+y^4=z^4$ had an answer, then $x^4+y^4$ would be the square of $z^2$. But we have just seen that $x^4+y^4$ is never a square.

## Fields with three straight sides

The stair also reaches people who measure land. Take a field that is a right triangle, with sides that may be fractions. Which whole numbers can be its area? They are called **congruent numbers**. The name is old and says nothing about triangles that fit on each other. The field $3,4,5$ has the area $6$. For $5$ and $7$ you need more patience.

![Figure 5. Three fields with the areas 5, 6 and 7, drawn to one scale. All sides are fractions of whole numbers.](figs/05-en.svg)

And the area $1$? There is no such field. The proof is a second stair, and it stands in the handbook. Then there is no field with the area $4$ either, since half as long and half as wide it would have the area $1$.

## The road so far

![Figure 6. From a floor to a proof that something does not exist.](figs/06-en.svg)

Hollakarr built the stair with nine steps. The gentleman asked where the rest was. She told him that he could go down it as often as he liked, and so he did. At supper he was still counting.

::: {.verse}
**The Frame inside the Frame**

| There was a frame with legs both square,
| And look, another sat in there,
| The same in kind, but not so wide,
| And that one had a frame inside,
| And in that one another sat,
| And yet another sat in that.
| "How far," said Oliver, "does it go?"
| "For ever," Alice said. "And so
| The first was never there at all."
| The potato rolled against the wall.
:::

So now they had a tool for the word "none". But it is a sad tool to have in your hand all day. What about the equations that do have an answer, say one good one that you can touch? Could you go from this one to all the others, instead of down into the dark? Up in the gable of the barn there was a round hole, and Hollakarr was waiting for somebody who could count.

## The mathematical secret

> **Infinite descent.** Let $S$ be a set of solutions, and let $h(s)$ be a positive integer for each $s$ in $S$. If each $s$ in $S$ has a partner $s'$ in $S$ with $h(s')<h(s)$, then $S$ is empty.
>
> **The number $\sqrt2$ is irrational.** If $p^2=2q^2$ with positive integers, then $q'=p-q$ and $p'=2q-p$ are positive integers with $p'^2=2q'^2$ and $q'<q$.
>
> **Fermat's theorem for the exponent 4.** The equation $x^4+y^4=z^2$ has no solution in positive integers. So $x^4+y^4=z^4$ has none either.
>
> **Congruent numbers.** A positive integer is congruent if it is the area of a right triangle with rational sides. The numbers $5$, $6$ and $7$ are congruent, and no square is.

How to read the signs: $S$ is a collection of answers, $s$ is one of them, and $h(s)$ is the height of its step. A little stroke, as in $s'$ or $q'$, marks the next, smaller one.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Whole numbers have a floor | Nine steps and a potato | Know that each such stair ends |
| Infinite descent | A small door inside each door | Prove that there is no answer |
| Same kind, and smaller | The frame inside itself | Test if the stair is allowed |
| $\sqrt2$ is irrational | A folded corner | No square door with a whole brace |
| Near miss | A door with side $0$ and brace $1$ | Good fractions for $\sqrt2$ |
| Congruent number | A field with three straight sides | Areas of triangles with rational sides |

## Think about it

1. A stair has heights such as $10$, $9\frac12$, $8$, $7\frac12$: whole numbers and halves are allowed, and nothing else. Each step is lower than the one before, and all are above the floor. Can it go on for ever?
2. Fold the last near miss, $q=70$ and $p=99$, four times. Which doors do you meet, and why did you know them?
3. The field $3,4,5$ has the area $6$. Find a field with the area $24$. Why is there none with the area $25$?

::: {.answers}
**Answers.** 1. No. Twice each height is a positive whole number, and it falls each time. From $10$ there are at most twenty steps. Fractions are dangerous only if their denominators may grow without a bound. 2. You meet $29,41$, then $12,17$, then $5,7$, then $2,3$. They are the rows of the table, read from below. 3. Take all sides twice as long: $6,8,10$ has the area $24$. A field with the area $25$, made five times smaller in length and width, would have the area $1$, and $1$ is not congruent.
:::

## History notes

**Fermat's own name for it.** In August 1659 a letter of Pierre de Fermat was passed on to Christiaan Huygens. In it Fermat looks back on his work with numbers. The ordinary methods in the books, he writes, were not enough for such difficult propositions, and so he found "a most singular method", which he called the infinite descent. He also tells that it served him for a long time only to prove that something is impossible, and that it was much harder to make it say yes. That is the same wish with which our tale ends.

*Sources: K. Conrad, "Proofs by descent", lecture notes, University of Connecticut; T. Heath, "Diophantus of Alexandria", second edition, Cambridge 1910.*

**The fields are older than the stair.** Tables of congruent numbers stand already in Arabic manuscripts of the tenth century, among them $5$ and $6$. In the thirteenth century Fibonacci found that $7$ is one too. He also said that $1$ is not, but he had no proof. The first proof is due to Fermat, around 1640, and it goes by descent. How uneven these numbers are is shown by $53$. It is congruent, but in the first pair $m,n$ whose frame leads to it, both numbers have ten digits.

*Source: K. Conrad, "The congruent number problem", lecture notes, University of Connecticut.*
