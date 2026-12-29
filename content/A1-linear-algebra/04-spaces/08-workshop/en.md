---
title: The Workshop of the Worlds
form: 2
---

On the workshop table stood a card that said PLEASE TOUCH, and Oliver, who had been told the opposite all his life, did not know where to begin.

There are three experiments here. The first one needs a finger, the second needs biscuits, and the third needs the sun. After them come ten puzzles.

## The laboratory

### The clerk at the gates

Oliver's place at the border is free for an afternoon, and you may have it. Seven applicants want to be subspaces of the plane. You have the three questions of tale 4.3: is the zero at home, is each sum at home, and is each multiple at home?

::: {.play #stern-clerk}
![Figure 1. The quarter of the plane is at the gates. The arrow u is a member, and −1 times u is not.](figs/01-en.svg)

**The clerk at the gates.** Choose an applicant and two of its members, $\mathbf u$ and $\mathbf v$, and try the buttons. Then admit the applicant or refuse it. If you want to refuse, you must first have found a result that is not at home. On paper this is a game for two. One player draws a part of the plane on squared paper. The other one looks for two members whose sum lies outside, or for one member with a multiple outside.
:::

Before you press anything, guess which ones will pass. One of the applicants behaves well for a long time. When it has been refused, think of the reason why a million good examples are not a proof.

### Sixteen biscuits

For this you need sixteen biscuits with chocolate on one side only, and some strength of character. Coins will do too.

1. Someone lays nine biscuits in a square, three by three, with the chocolate up or down as they please.
2. You add a fourth biscuit to each row, so that the row has an even number of chocolate sides up. Then you add a fourth row in the same way, column by column.
3. Turn your back. The other person turns over one of the sixteen.
4. Look for the row with an odd number of chocolate sides, and for the column with an odd number. The biscuit that was turned lies where they cross.

| | Column 1 | Column 2 | Column 3 | Column 4 | Chocolate sides up |
|---|:---:|:---:|:---:|:---:|---|
| Row 1 | 1 | 0 | 1 | 0 | even |
| Row 2 | 0 | 0 | **0** | 1 | odd |
| Row 3 | 1 | 1 | 1 | 1 | even |
| Row 4 | 0 | 1 | 1 | 0 | even |

Here $1$ means chocolate up. Only column 3 has an odd number, and only row 2, so the biscuit in row 2 and column 3 was turned.

![Figure 2. Row 2 and column 3 are odd. The biscuit that was turned lies in both.](figs/02-en.svg)

Why does it work? With $1+1=0$ the square is a vector of $\mathbb F_2^{\,16}$. The eight wishes, "this row is even" and "this column is even", are eight equations with $0$ on the right side. So the squares that you can lay in step 2 are a subspace. Turning one biscuit leads out of it, and the wishes that are now broken say where you left it.

Look at the last biscuit, in row 4 and column 4. It was chosen for its column, and yet row 4 is even too. This is no luck. The fourth column adds up all nine biscuits of the beginning, row by row, and the fourth row adds up the same nine, column by column. Both sums are the same number, and so one biscuit can serve both.

Now turn two biscuits and see what is left of the trick. If they lie in the same row, two columns are odd and no row is. You know that something has happened, but not in which row. And if you turn four biscuits at the corners of a rectangle, each row and each column stays even. You have gone from one member of the subspace to another one, and nobody can notice. The only thing that is worse is a biscuit that has been eaten. But even then, if nothing else was touched, its row says if it had the chocolate up.

### What a shadow forgets

You need a sunny day, a sheet of paper on a flat table, and a short and a long pencil. Mark a point on the paper. The lower end of the pencil always stands on it. Look at the paper all the time, and never at the sun.

First turn a pencil slowly until its shadow is only a round spot under it. The pencil now points at the sun. It is a long way from being nothing, but its shadow is nothing. Then make a cross on the paper. Hold the short pencil so that the shadow of its tip falls on the cross, and then the long one. The two pencils are different, and the shadows end at the same place.

![Figure 3. Seen from the side. The pencil that points at the sun has no shadow. The short and the long one have the same shadow, and from tip to tip it is one step in the direction of the sun.](figs/03-en.svg)

A shadow is a machine with three slots and two outlets. Say that the sun stands so that one goes one step to the right for each two steps up, that is, in the direction $(1,0,2)$. Then the shadow of the tip $(x,y,z)$ falls on $(x-\tfrac z2,\,y)$. The null space is the line of all $t(1,0,2)$, the direction of the sun, and this is what your first pencil has found. The tips $(3,0,2)$ and $(4,0,4)$ both have the shadow $(2,0)$, and their difference is $(1,0,2)$.

Do not use a lamp in place of the sun. The rays of the sun come in side by side, but those of a lamp on the table spread out. Then the shadow of a sum is no longer the sum of the shadows, and the machine is not a matrix.

## Puzzles

1. In the drawer with the glasses, adding means multiplying the strengths. What is $-2$ times the glass $3$ there, and what is $0$ times the glass $3$?
2. Oliver has a new way to multiply. This time he leaves the second number alone: $a\cdot(x,y)=(ax,y)$. Adding is as usual. Which of the ten laws is broken?
3. Somebody plays the opposite of the sound $\sin t$, but it comes too late by the time $\pi$. What does one hear?
4. Which of these are subspaces of the world of all functions on the line? The functions with $f(0)=0$, with $f(0)=1$, with $f(0)\geq0$, and with $f(0)=f(1)$.
5. William has the bricks $(1,1,1)$ and $(1,0,-1)$. Can he reach $(1,2,3)$? Can he reach $(1,2,4)$?
6. A machine makes $(x+y,\ y+z,\ x+2y+z)$ from $(x,y,z)$. What does it lose? Which of the orders $(1,1,1)$ and $(1,1,2)$ can it make, and with which inputs?
7. The two rooms of a machine are as a rule in two different houses. Is there a machine with two slots and two outlets whose column space and null space are the same line?
8. A function $g$ is called even if $g(-t)=g(t)$ for all $t$, and $h$ is called odd if $h(-t)=-h(t)$ for all $t$. Show that each function on the line is the sum of an even one and an odd one, in one way only. What are the two parts of $1+2x+3x^2$?
9. A clock with three hours has the numbers $0$, $1$ and $2$, and it is a field, $\mathbb F_3$. What is half of $1$ on this clock? How many vectors does the plane $\mathbb F_3^{\,2}$ have, and how many lines through zero?
10. Over $\mathbb F_2$ the whole plane is the union of three lines through zero. Can the plane $\mathbb R^2$ be the union of three lines through zero as well?

::: {.answers}
**Answers.** 1. It is the opposite of the glass $3$, used twice: $3^{-2}=\tfrac19$. And $0$ times the glass is $3^0=1$, the window glass, which is the zero of that world.

2. Law 10, and no other. By this rule $2\cdot(3,2)=(6,2)$, but $1\cdot(3,2)+1\cdot(3,2)=(6,4)$.

3. The sound twice as loud. The late opposite is $-\sin(t-\pi)$, and this is $\sin t$ itself.

4. The first and the last. If $f(0)=0$ and $g(0)=0$, then $f+g$ and $af$ are $0$ at $0$ as well, and equal values at $0$ and at $1$ stay equal in the same way. The second has no zero in it. The third is stopped by the third gate alone, because $-f$ goes below nought if $f(0)>0$.

5. He can reach the first: $2\,(1,1,1)-1\,(1,0,-1)=(1,2,3)$. For $(1,2,4)$ the second number asks for $2$ of the first brick, the first number then asks for $-1$ of the second brick, and this gives $3$ at the end and not $4$.

6. Zero comes out if $x=-y$ and $z=-y$, and then the third number is $0$ too. So it loses the line of all $t(1,-1,1)$. The third outlet is always the sum of the two others. So $(1,1,1)$ cannot be made. $(1,1,2)$ is made by $(1,0,1)$, and all inputs for it are $(1,0,1)+t(1,-1,1)$.

7. Yes, $\begin{pmatrix}0&1\\0&0\end{pmatrix}$. It makes $(y,0)$ from $(x,y)$. So it builds the $x$ axis, and it loses exactly the vectors with $y=0$, which is the $x$ axis again.

8. Take $g(t)=\tfrac12\bigl(f(t)+f(-t)\bigr)$ and $h(t)=\tfrac12\bigl(f(t)-f(-t)\bigr)$. The first is even, the second is odd, and $g+h=f$. The even functions are a subspace, and so are the odd ones. A function that is both has $f(t)=-f(t)$, so it is zero, and by tale 4.6 the sum is direct. The parts are $1+3x^2$ and $2x$.

9. Half of $1$ is $2$, because $2+2=4$, and on the clock this is $1$. The plane has $3\cdot3=9$ vectors. Each line through zero has the zero and two others. The $8$ vectors that are not zero are shared out in pairs, so there are $4$ lines.

10. No. The arrows $(1,0)$, $(1,1)$, $(1,2)$ and $(1,3)$ have four different directions, and three lines can hold only three of them. The same argument works for any finite number of lines. It breaks down over $\mathbb F_2$, because there are only three arrows to be held there.
:::

## The notebook of the chapter

| Idea | Picture to remember | The question that it answers |
|---|---|---|
| Vector space | The constitution on the library door | What must a thing be able to do, to be a vector? |
| Functions as vectors | The slit in the sheet of paper | How does one add a song to a song? |
| Subspace | Three gates and a stamp | Is a part of a world a world by itself? |
| Span | A path of bricks to the well | Who must come in, if these few come in? |
| Column space | Edmund's order book | Can this order be made at all? |
| Null space | The cat on the weathercock | Which inputs look the same from behind? |
| Sum and direct sum | One letter, one address | Can one split a thing, and in one way only? |
| Field | A switch that is pressed twice | Which numbers may stretch the vectors? |

::: {.verse}
**What Alice Told the Cat**

| I have been to a land that had only one man,
|     And a land that had lamps on a wall.
| I have added two songs, as a song-adder can,
|     And heard nothing whatever at all.
|
| I have laid down two bricks, and they reached the whole plain.
|     I have lost a whole line in a slot.
| I have pressed on a switch, I have pressed it again,
|     And one and one made not a jot.
|
| I have stood at a border with three narrow gates,
|     I have posted one letter two ways,
| And no one has asked me for lengths or for weights
|     Or for arrows, in all of these days.
:::

## The next door

There were three cardboard arrows among the things from Alice's pockets, $(2,1)$, $(1,2)$ and $(3,3)$. She laid them on squared paper and took one of them away. The two that were left still reached the whole plane. She put it back and took away another one, and it was the same. It was the same with the third. But when she took away two, the last arrow had only its own line.

![Figure 4. Each two of the three arrows lay a grid over the plane. One arrow alone has only a line.](figs/04-en.svg)

So there was one arrow too many, and none of the three could be accused of being the one. Two were enough here, and one was not. Alice wanted to know how one sees, without trying it all out, that a list has too many. Oliver wanted to know something else. If he chose his arrows and she chose hers, and nobody took one too many, would they always end with the same number?
