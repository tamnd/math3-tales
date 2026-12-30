---
title: The Account Book of the Gates
form: 2
quote: "I was told to join at the back. I set out on Monday."
by: "A customer, still walking along the queue"
---

Edmund had an account book so heavy that it had once been used to hold down a tent. What went into the shop stood on the left, what came out stood on the right, and at the foot of each page the two sides had to agree. When they did not, Edmund could not eat.

Now he had given the gates a page of their own. He did not count arrows, because there is no end to them. He counted directions.

| Gate | Went in | Vanished | Came out |
|---|---:|---:|---:|
| Flattening, $(x,y,z)\mapsto(x,y)$ | $3$ | $1$ | $2$ |
| Scales, $(x,y)\mapsto x+y$ | $2$ | $1$ | $1$ |
| The gate at the window, $(x,y)\mapsto(x+y,\ 2x+2y)$ | $2$ | $1$ | $2$ |

The first line was right, and so was the second. But the gate at the window had taken in two directions, it had swallowed one, and there was a hall with two directions on the far side of it. One direction too many had come out. Oliver looked for the hole through which it had crept in, and Edmund did not eat.

Is there a mistake in the book, or a gate that makes something out of nothing?

## How to count directions

A line has one direction. With one arrow, stretched and turned round, you reach every place on it. A plane needs two arrows that do not lie on one line, and a room needs three. A set of arrows from which you can build every arrow of a space, and in which no arrow could be built from the others, is a **basis** of that space. All bases of one space have the same number of arrows, as tale 5.4 showed, and this number is the **dimension**, $\dim$. When Edmund said that three directions went in, he meant $\dim=3$.

Alice went to the window with a pencil. The arrow $(1,0)$ came out as $(1,2)$. The arrow $(0,1)$ came out as $(1,2)$ too. $(2,0)$ came out as $(2,4)$, and $(3,1)$ as $(4,8)$. She pushed for half an hour, and then she drew what she had seen.

![Figure 1. What the gate at the window gives out. The hall behind it is a plane, but all arrows land on one line.](figs/01-en.svg)

The second number was always twice the first one. Behind the gate there was a whole plane, and the gate used one line of it. In the last column Edmund had written the size of the hall, $2$, instead of the size of that line, $1$. So the mistake was in the book.

We need two words so that this does not happen again. The dimension of the image is the **rank** of the gate. The dimension of the kernel is its **nullity**. For the gate at the window the rank is $1$. The nullity is $1$ as well, since exactly the arrows $(t,-t)$ vanish. Then the line reads $2=1+1$, and it balances. For each linear gate that takes in a finite number of directions the same is true:

$$\dim V=\text{nullity}+\text{rank}$$

This is the **rank-nullity theorem**. The number of directions that vanish and the number of directions that come out add up to the number that went in. The size of the hall does not occur in it. Edmund had his supper.

## Why the book always balances

Oliver wanted to see it with a gate that is harder to read. The next one packed the first two numbers into one:

$$Q(x,y,z)=(x+y,\ z)$$

He sent the three axis arrows through, $(1,0,0)$, $(0,1,0)$ and $(0,0,1)$. They came out as $(1,0)$, $(1,0)$ and $(0,1)$. Not one of them had come out as zero.

"So nothing vanishes here," he said, "and three directions come out into a plane."

A plane has no room for three. The trouble is that the direction which vanishes, $(1,-1,0)$, lies slantwise between the axes, and none of the three arrows points along it. Alice therefore chose her arrows with the gate in mind. She began with the one that vanishes. Then she added others until she could build the whole room:

| Arrow of the basis | What becomes of it |
|---|---|
| $(1,-1,0)$ | $(0,0)$, it vanishes |
| $(1,0,0)$ | $(1,0)$ |
| $(0,0,1)$ | $(0,1)$ |

![Figure 2. A basis chosen for the gate. The first arrow vanishes, and the other two become a basis of the image.](figs/02-en.svg)

Now the count can be read off. Three arrows went in, one vanished, and two came out in two different directions. This works for every gate. Take a basis of the kernel, say of $k$ arrows, and add $r$ more until you have a basis of the start space. (Tale 5.3 made a basis in this way: as long as there is a place that you cannot reach, add an arrow that goes there.) The first $k$ come out as zero. We must see that the other $r$ come out as a basis of the image, and there are two things to check.

First, the $r$ results are enough. Everything that goes in is a mixture of all the arrows. The kernel part of the mixture vanishes, so what comes out is a mixture of the $r$ others. In our gate, $(2,3,7)$ is $-3(1,-1,0)+5(1,0,0)+7(0,0,1)$, and it comes out as $5(1,0)+7(0,1)=(5,7)$.

Second, none of them is superfluous. This is the harder half, so we try it with $Q$, and in a way that works for every gate. Suppose that some mixture of the two results were zero, $a\,Q(1,0,0)+b\,Q(0,0,1)=(0,0)$, and that $a$ and $b$ were not both $0$. Mix the two arrows in the same way before the gate, and you get $a(1,0,0)+b(0,0,1)=(a,0,b)$. By the two rules this arrow comes out as zero. So it lies in the kernel, where every arrow is some $c(1,-1,0)=(c,-c,0)$. Compare the second numbers: $c$ is $0$. Then $a$ and $b$ are $0$ too, and we had supposed that they are not.

With more arrows the steps are the same. If a mixture of the $r$ results is zero, then the same mixture of the $r$ arrows lies in the kernel. So it can also be built from the first $k$ arrows. If its numbers were not all $0$, one arrow of the basis could then be built from the others, and in a basis this cannot happen.

So $k$ directions vanish, $r$ come out, and $k+r$ is the dimension of what went in.

## What the book knows in advance

Edmund found that he could now fill in a line of the book before he had seen the gate do anything.

![Figure 3. Each bar is what goes in. The dark part vanishes, and the light part comes out. The dashed frame is the size of the hall on the far side.](figs/03-en.svg)

From a room into a plane at least one direction must vanish, because only two can come out. From a plane into a room at least one direction of the room stays empty, because only two went in. If somebody tells you that a gate takes in lists of $100$ numbers and that its results fill $30$ directions, you know that $70$ directions vanish, and you have not seen a single one of them.

Best of all is a gate whose two sides have the same size $n$. If nothing vanishes, then all $n$ directions come out, and so they fill the far side. If the far side is filled, then $n$ directions came out, and nothing is left that could vanish. For such a gate **injective** and **surjective** are the same thing, and you need to check only one of them. If the sizes are different, this is false. The gate that lays a drawing on the floor of a room loses nothing and still leaves most of the room empty.

## A curve through three points

Here is something the book can do for you. Is there always a curve $y=a+bx+cx^2$ through three given points, for example over the places $0$, $1$ and $2$? The gate takes the curve $p$ and gives out the three heights $(p(0),p(1),p(2))$. It is linear, because the heights of a sum of two curves are the sums of their heights. Curves of this kind are given by three numbers, so three directions go in, and three heights are on the far side. The sizes agree.

What vanishes? A curve whose heights at $0$, $1$ and $2$ are all $0$. The height at $0$ is $a$, so $a=0$. Then the heights at $1$ and $2$ are $b+c$ and $2b+4c$. Take the first of them twice away from the second, and $2c=0$ is left. So $c=0$, and then $b=0$. Nothing vanishes but the flat line $y=0$, which is the zero of this space. The nullity is $0$ and the rank is $3$, and every set of three heights comes out for exactly one curve. We know that the answer exists before we look for it. For the heights $1$, $0$, $3$ it is $y=1-3x+2x^2$.

![Figure 4. The only curve of this kind through the three points.](figs/04-en.svg)

## The queue without an end

Edmund was so pleased with his book that he wanted to use it for the queue in front of the shop as well. On most days that would have been all right. On this day the queue had a beginning but no end.

::: {.verse}
**The Endless Queue**

| There once was a queue without end at a door,
| And in came a gentleman, wanting one more.
| "Let each," said the keeper, "go back by one place."
| So everyone stepped, and in front was a space.
|
| Not one had gone missing, not one had gone in,
| And still there was room where the queue should begin.
| So count any queue, and the count will be right,
| As long as the last man in line is in sight.
:::

The gate in the verse takes an endless list of numbers and pushes it back by one place: $(x_1,x_2,x_3,\ldots)$ becomes $(0,x_1,x_2,\ldots)$. You may add two lists and then step back, or step back and then add, and the result is the same. With stretching it is the same too, so both rules hold. Only the zero list vanishes, and the two sides are the same space. Yet the far side is not filled, since every result has $0$ in front. Here a gate loses nothing and still leaves a place empty. The proof began with a basis that you can count to the end, and here there is none. So the theorem asks for a start space of finite dimension.

![Figure 5. Everyone steps back by one place. Nobody is lost, and the first place is free.](figs/05-en.svg)

## The road so far

![Figure 6. A line in the account book, for every linear gate that takes in a finite number of directions.](figs/06-en.svg)

Edmund crossed out the $2$ in the last column and wrote a $1$, very neatly, and underneath he let Alice write:

::: {.verse}
**The Balance**

| Count what goes in before the gate.
| Count what it swallows, small or great.
| Then count what reached the farther side,
| But not the hall, however wide.
| The last two make the first again,
| For two or three, for five or ten.
| If sizes match, and nothing fell
| Away, the hall is full as well.
:::

After supper Edmund had a new idea. He would write a catalogue in which one could look up, for each arrow, what a gate makes of it. By the evening he had filled three books, and he was still at the arrows of length one. Is there a way to write a whole gate on a small piece of paper?

## The mathematical secret

> **Rank and nullity.** For a linear map $T:V\to W$, the **rank** is $\operatorname{rank}T=\dim(\operatorname{im}T)$ and the **nullity** is $\dim(\ker T)$.
>
> **Rank-nullity theorem.** If $V$ has finite dimension, then
>
> $$\dim V=\dim(\ker T)+\dim(\operatorname{im}T).$$
>
> **Consequences.** If $\dim V>\dim W$, then $T$ is not injective. If $\dim V<\dim W$, then $T$ is not surjective. If $\dim V=\dim W$ and both are finite, then $T$ is injective exactly when it is surjective.

Here $V$ is the space of things that go in, $W$ is the hall on the far side, $\ker T$ is all that comes out as zero, and $\operatorname{im}T$ is all that comes out. The size of $W$ does not occur in the theorem. It only sets a limit, because the image lies inside $W$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Dimension | How many arrows build the space | Count what cannot be counted arrow by arrow |
| Rank | One line in a wide hall | How much really comes out |
| Nullity | The dark part of the bar | How much is lost |
| The theorem | A page of the book that balances | Know one number from the other |
| Equal sizes | Bar and frame of the same length | Check one thing, get two |
| Endless spaces | A queue that steps back | Remember that the count needs an end |

## Think about it

1. A gate takes in lists of five numbers and gives out lists of three. What are the smallest and the largest possible nullity?
2. The slope gate takes the cubics $a+bx+cx^2+dx^3$ to cubics again. What is its rank, and what is its nullity? What happens to the two numbers if you take the slope of the slope, and so on?
3. Could you hide a secret by a linear gate from a room into a plane, in such a way that a friend who knows the gate can always find it again?

::: {.answers}
**Answers.** 1. The rank is at least $0$ and at most $3$, so the nullity is at most $5$ and at least $2$. The nullity $5$ belongs to the gate that swallows everything. 2. Four directions go in. The constants vanish, so the nullity is $1$ and the rank is $3$. For the slope of the slope they are $2$ and $2$, then $3$ and $1$, and after the fourth time everything has vanished: $4$ and $0$. The sum is always $4$. 3. No. At least one direction vanishes, so different secrets come out as the same thing, and nobody can know which one it was. To be safe for your friend a gate must be injective, and then the far side needs at least three directions.
:::

## History notes

**Two words in one year.** The word *nullity* appeared in 1884, in lectures that James Joseph Sylvester published in the American Journal of Mathematics. In the same year Arthur Buchheim, writing about a theorem of Sylvester, gave the name *null space* to all that a matrix sends to zero, and he said how many dimensions it has. Buchheim taught at Manchester Grammar School. He wrote 24 papers and died in 1888, at the age of 29. The dark part of the bars in this tale is what he and Sylvester were counting.

*Source: Jeff Miller and others, "Earliest Known Uses of Some of the Words of Mathematics (N)", MacTutor History of Mathematics Archive; N. Higham, "Arthur Buchheim (1859-1888)", nhigham.com, 2013.*

**A mathematician on book-keeping.** Arthur Cayley worked as a lawyer in London for 14 years, and he wrote about 250 mathematical papers in that time. Later he was a professor in Cambridge. In 1894, near the end of his life, he published a booklet for sixpence, *The Principles of Book-Keeping by Double Entry*. In a book of that kind each amount is written down twice, so that the two sides must agree.

*Source: J. J. O'Connor and E. F. Robertson, "Arthur Cayley", MacTutor History of Mathematics Archive.*
