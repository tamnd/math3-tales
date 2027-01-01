---
title: A Kitchen Full of Stairs
form: 2
quote: "For the soup. For science. For the soup, as soon as science has finished counting."
by: "Label on the bag of beans, the first two lines crossed out"
---

In the spring somebody had bought beans for a soup. Now it was autumn, and every evening there was bread, and nobody spoke about the soup. So nobody complained either when Alice emptied the whole bag onto the kitchen table, next to the small stair from Edmund's attic.

Oliver brought eight coins and as many books as he could carry. Euclid lay down in the middle of it all.

In the Dark Works you can never look into a machine. Here everything lies in front of you, and you can check whether counting is enough. Make your guess before you begin each experiment. The answers wait at the end of the page.

## The laboratory

### First experiment: eight coins on the books

You need a second person, eight coins, some books, a cup and a newspaper.

1. One of you opens the newspaper and stands it up as a curtain. Behind it he builds stairs from books, as many and as long as he likes, but with eight steps in all. A book that lies alone is a single step. On each step goes one coin.
2. The other one sits in front of the newspaper and claps. At each clap every coin goes down one step. A coin on a lowest step goes into the cup.
3. Before the first clap, and then after each one, the builder says how many coins are still on the books.
4. As soon as the other one knows the set, she names it, and the newspaper comes down.

A coin stands for one number that can be chosen freely. So the coins that are left are the rank of a power of the machine, as in the tale of Edmund's catalogue.

In the first round Oliver was the builder, and Alice clapped.

| Claps | Coins on the books | Coins that went into the cup |
|---:|---:|---:|
| 0 | 8 | |
| 1 | 4 | 4 |
| 2 | 1 | 3 |

Alice looked at the last column. At each clap a stair gives one coin to the cup, as long as it has any. So there are four stairs, and three of them have at least two steps. The coin that is still on the books must lie on one of these three, and that one has three steps. "Three, two, two and one," she said after the second clap. Oliver took the newspaper down. He had been looking forward to the third.

![Figure 1. The first round, seen from Oliver's side of the newspaper, before the first clap. The four coins on the lowest steps are the next ones to go into the cup.](figs/01-en.svg)

In the second round Oliver said eight, then six, then three. This time Alice could not name the set, but she knew that something was wrong. They looked under the table. There sat Euclid, with a coin under his paw. How had she known?

Now play a few rounds yourselves, and write down how many claps you needed. Can you build a set of eight steps that cannot be named after four claps?

### Second experiment: behind the curtain

If you have nobody to sit behind the newspaper, take this curtain. Behind it stand stairs with eight steps in all. Name them after as few beats as you can, and ask yourself each time whether you knew the set or were lucky.

::: {.play #closed-curtain}
![Figure 2. The curtain at the start. One number has been called, and your own set is still a single step.](figs/02-en.svg)

On paper: here are the calls of the five curtains of the play. Lay a sheet of paper over the lists and push it to the right, so that you see one more number each time. Say stop as soon as only one set of stairs is possible, and write it down. Which list lets you stop first, and which last?

| Curtain | The calls, beginning before the first beat |
|---|---|
| A | $8,\ 5,\ 2,\ 0$ |
| B | $8,\ 4,\ 2,\ 1,\ 0$ |
| C | $8,\ 6,\ 4,\ 2,\ 1,\ 0$ |
| D | $8,\ 6,\ 5,\ 4,\ 3,\ 2,\ 1,\ 0$ |
| E | $8,\ 4,\ 0$ |
:::

At curtain A Oliver named a set after only two beats, and his set was the right one. Alice still did not give him the point. Was she fair?

### Third experiment: two cups of beans

On the books everything that falls stays as large as it was. Now each step also shrinks what lies on it. Take the stair with two steps and the number $\frac12$. You need two cups, a book and $64$ beans, and the rest of the bag beside them. The upper cup stands on the book and holds the $64$ beans. The lower cup is empty. This is one beat:

1. Count the beans in the upper cup, and take the same number out of the bag into your hand.
2. Take half of the beans out of each cup and put them back into the bag.
3. Put the beans in your hand into the lower cup.

If $x$ beans were in the lower cup and $y$ in the upper one, there are now $\frac12x+y$ and $\frac12y$. That is the plate $\begin{pmatrix}\frac12&1\\0&\frac12\end{pmatrix}$.

![Figure 3. One beat with the cups. Each cup keeps half, and the lower one also gets as many beans as the upper one had.](figs/03-en.svg)

Each cup loses half of its beans at each beat. Will there ever be more than $64$ in the lower one? After how many beats does it hold the most? Write down your guess, and then play seven beats. At the seventh the upper cup should keep half a bean. Stop there, or ask for a small knife.

Then play again with the number $\frac23$. Put $81$ beans in the upper cup, and at each beat take only a third out of each cup. This goes well for four beats, and at the fifth you need the knife again. Will the lower cup do the same as before?

In the evening the postman brought a letter from the neighbour who lives below Edmund. He has hung a bell under his ceiling, and it rings as soon as the noise on step 1 reaches $10$. At the start there is a $1$ on the top step. With two steps and the number $0.9$ the bell has nothing to do, since the noise never gets above $3.87$. What is the smallest number, with two digits after the point, at which it rings? And what is it for a stair with three steps?

::: {.play #neighbours-bell}
![Figure 4. The noise of a stair with two steps and the number 0.9, beat by beat. The bell hangs at 10.](figs/04-en.svg)

On paper: use a calculator. With two steps the noise after $m$ beats is $m\lambda^{m-1}$, and with three steps it is $\binom m2\lambda^{m-2}$. You need only the loudest beat of each stair. Here it is:

| Steps | The number $\lambda$ | The loudest beat |
|---:|---|---|
| 2 | $0.95$ | 19 |
| 2 | $0.96$ | 24 |
| 2 | $0.97$ | 33 |
| 2 | $0.98$ | 49 |
| 3 | $0.81$ | 10 |
| 3 | $0.82$ | 11 |
| 3 | $0.83$ | 11 |
| 3 | $0.84$ | 12 |
:::

## Puzzles

The first three need only counting. The last three need a sentence or two. Ten are too many for one evening.

1. A machine has six dials, and after three beats every push has become $0$. Which sets of stairs can it have?
2. The characteristic polynomial of a plate of size 6 is $(t-5)^4(t+1)^2$. How many different Jordan forms are possible?
3. Somebody calls the ranks of the powers of a machine with six dials. Which of these lists are impossible? (a) $6,4,3,2,2$ (b) $6,3,2,0$ (c) $6,5,3$ (d) $6,6$. And what do the possible ones say about the number $0$?
4. These two plates differ in one digit, and both have the characteristic polynomial $(t-2)^3$. Find the stairs of both, and for $B$ also a basis.

$$A=\begin{pmatrix}3&1&0\\-1&1&0\\1&1&2\end{pmatrix},\qquad B=\begin{pmatrix}3&1&0\\-1&1&0\\1&0&2\end{pmatrix}$$

5. Put a third cup on top of the other two, with $64$ beans in it, and leave the two lower ones empty. The number is $\frac12$. Each cup gets what the cup above it had. How many beans are in the lowest cup after 2, 3, 4, 5 and 6 beats?
6. Somebody looks at the stairs only after every second beat. So he sees the machine $N^2$. Which set does he see if $N$ is one stair with five steps? And with six?
7. Is there a plate $M$ with $M^2=\begin{pmatrix}0&1\\0&0\end{pmatrix}$? And is there one if a single step for the number $0$ stands beside this stair?
8. The transpose $A^{\mathsf T}$ has the rows of $A$ as its columns. Show that $A$ and $A^{\mathsf T}$ are similar if the characteristic polynomial splits.
9. After five beats a machine over the complex numbers has brought back every push exactly as it was: $T^5=I$. Can it have a stair with two steps?
10. Why can every set of eight steps be named after four beats? And why are three beats sometimes too few?

::: {.answers}
**Answers.**

1. No stair may have more than three steps. That leaves seven sets: 3 and 3, 3 and 2 and 1, 3 and 1 and 1 and 1, 2 and 2 and 2, 2 and 2 and 1 and 1, 2 and four single steps, and six single steps.
2. Four steps belong to the number $5$, and there are five sets of four steps. Two steps belong to $-1$, and for them there are two sets. Together this is $5\cdot2=10$.
3. (b) has the falls $3,1,2$ and (c) has $1,2$. Falls cannot grow, so both are impossible. (a) has the falls $2,1,1,0$. For $0$ there are the stairs 3 and 1, and the other two dimensions belong to other numbers. (d) loses nothing, so $0$ is not an eigenvalue.
4. $A-2I$ takes $(x,y,z)$ to $(x+y,\ -x-y,\ x+y)$. Only one number is free, and the next beat gives $0$. The calls are $3,1,0$, and the stairs 2 and 1. $B-2I$ takes $(x,y,z)$ to $(x+y,\ -x-y,\ x)$. The calls are $3,2,1,0$, so this is one stair with three steps. Start at the top with $(1,0,0)$. It falls to $(1,-1,1)$, then to $(0,0,1)$, and then to $0$. These three are a basis.
5. $64$, $96$, $96$, $80$ and $60$. After $m$ beats there are $\binom m2\cdot64/2^{m-2}$ beans. With three steps even the number $\frac12$ gets louder before it is quiet.
6. At every second beat each coin goes down two steps. The steps 1, 3, 5 become one stair, and the steps 2, 4 another. So he sees 3 and 2, and with six steps 3 and 3.
7. No. From $M^2=J_2(0)$ we get $M^4=0$. So $M$ is nilpotent, and with two dials already $M^2=0$. But $J_2(0)$ is not $0$. With a single step beside it there is such a plate: take a stair with three steps. At every second beat it shows the stairs 2 and 1.
8. $(A^{\mathsf T}-\lambda I)^k$ is the transpose of $(A-\lambda I)^k$. A matrix has as many independent rows as independent columns (A1, Chapter 5), so all calls agree. The characteristic polynomials agree too, for a determinant does not change when rows and columns change places. So the test of tale 6.5 says yes.
9. No. Each eigenvalue has $\lambda^5=1$, so $\lambda\neq0$. In the corner of $J_2(\lambda)^5$ stands $5\lambda^4$, which is not $0$, but in $I$ there is a $0$. So all stairs are single steps, and $T$ is diagonalizable.
10. Two stairs with five or more steps would need ten. So at most one stair is longer than four. The first four falls say how many stairs have at least 1, 2, 3 and 4 steps. What is left after four beats belongs to the one long stair, and it is the number of its steps above the fourth. Three beats do not separate 4 and 4 from 5 and 3: both give $8,6,4,2$.

**Answers from the laboratory.**

- *The coin under the paw.* From eight to six two coins went, from six to three it was three. At the second clap there cannot be more stairs that give a coin than at the first. (Oliver's set was 4 and 4, and the third call should have been four.)
- *The curtains.* A is 3 and 3 and 2. B is 4 and 2 and 1 and 1. C is 5 and 3. D is 7 and 1. E is 2 and 2 and 2 and 2. D and E can be named after two beats, A and B after three, and C only after four. D has the longest list, but after $8,6,5$ there are two stairs, and only one of them has a second step.
- *The point.* Alice was fair. After $8,5,2$ the set 4 and 2 and 2 is possible as well. Oliver had been lucky.
- *The cups.* With $\frac12$ the lower cup holds $0,64,64,48,32,20,12,7$. So it never has more than $64$, and it has them after one beat and after two. With $\frac23$ it holds $0,81,108,108,96$. Here it goes up first.
- *The bell.* With two steps it rings from $0.97$ on, where the loudest beat reaches $12.45$. With $0.96$ it is only $9.39$. With three steps $0.83$ is enough, with $10.28$, and $0.82$ gives $9.22$.
:::

## The notebook of the chapter

Alice wrote down how one gets from a plate to its stairs. As an example she took stairs with 4 steps, 2 steps and 1 step. The three have different lengths, so one sees in the picture which dot belongs to which stair.

![Figure 5. All numbers of a set in one picture. Each column is a stair, and each beat takes away one row.](figs/05-en.svg)

1. Find the roots of the characteristic polynomial. How often a root occurs is the number of all its steps together.
2. Take one root $\lambda$ and call the ranks of $I$, $T-\lambda I$, $(T-\lambda I)^2$ and so on, until two neighbours are equal.
3. Write the falls as rows of dots, one under the other. The columns are the stairs for $\lambda$.
4. If you also want the basis, look for the top step of a longest stair and let it fall. Then go on with the next stair. Choose each new top with care: if its lowest step is a mixture of the lowest steps that you already have, take another top. Question 2 of tale 6.4 shows what goes wrong otherwise.

| Idea | Picture to remember | What it is for |
|---|---|---|
| Generalized eigenvectors | An arrow that is gone after some weighings | They fill the room of $\lambda$ where eigenvectors are too few |
| The decomposition | Each parcel is cut once, and the parts go to different doors | One can treat each root alone |
| Nilpotent maps and chains | On a stair everything falls one step at each beat | They are what remains when the stretching is taken away |
| The Jordan form | Build from the top step down | Over the complex numbers each machine is a set of stairs |
| Uniqueness | Four numbers, called through a curtain | The ranks decide whether two plates are similar |
| Rounded numbers | A scale that says $0.0001$ | They warn us: the smallest change can break a stair |
| Powers of a block | The neighbour's night: up, and then down | They tell what a machine does in the long run |

::: {.verse}
**For a Plate with One Number**

| Take the number from the plate:
| What remains can only fall.
| Beat and count, and beat and wait,
| Till there is no more at all.
|
| What the first beat takes away
| Is the number of the stairs.
| Then the single steps can say
| They have done with such affairs.
|
| Short ones finish, long ones last,
| And the losses, row by row,
| Name the stairs when all is past.
| That is all you need to know.
:::

## The next door

In the end there was soup. Professor Abel came up for it and brought his own spoon. While the beans were boiling, Oliver wrote a last plate on the back of the label:

$$Q=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$$

It turns each arrow by a quarter turn. Two beats turn it round to its opposite, so $Q^2+I=0$, and the recipe is $t^2+1$. Oliver began with the first line of Alice's list and looked for the roots. In his pockets he had whole numbers, fractions, and from A1 even $\sqrt2$. But none of these numbers has the square $-1$.

"Without a root I have nothing to take away," he said. "And then there is nothing that falls, and nothing to count."

Alice knew where to get such roots: one goes over to the complex numbers. But that is like buying a second house because the key to the first one is lost. Can one see that two plates are the same machine and stay at home, with the numbers that are already in the pocket?

The professor fished a bean out of his soup and looked at it for a long time. In the Dark Works, he said, there is a door made of iron, and on it hang two plates of brass. He had stood in front of it for a whole afternoon. The stairs need the roots. What do you do if the numbers in your pocket do not have the root?
