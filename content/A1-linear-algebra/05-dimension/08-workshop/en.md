---
title: A Day Without Edmund
form: 2
quote: "I went out by the knife and came home by the spoon and the fork. It is the only way to see the table."
by: "The pea, back from its walk"
---

After three days of looking, Edmund decided that his spectacles were not lost but had left him, and he took the early train to town to buy others. He put the keys of the shop into Alice's hand and wrote a note for Oliver. It said that everything might be touched except the tall hat beside the board, which had been won in a fair fight.

So for one whole day the shop belongs to the two of them, and to you. There are three things to try, and nine puzzles that customers have left on the counter. You will need a pencil now and then, and once a pea.

## The laboratory

### The board on the wall

Three old keys hang on the board, and five customers are coming, each with a new key. For each new one you may give away an old one, but only if the brass pin can still be brought to every place afterwards. Can you get three new keys onto the board? Guess first, and look at the weights after that. Two of the customers must be sent home, and it is worth asking why it is just these two.

::: {.play #swap-board}
![Figure 1. The board, the rule, and the first new key. For which of the three old keys can it be exchanged?](figs/01-en.svg)

Without a screen: write each key on a slip of paper with its three numbers, and put $(1,0,0)$, $(0,1,0)$, $(0,0,1)$ in a row. The customers bring $(0,2,1)$, $(1,1,1)$, $(1,3,2)$, $(1,0,1)$ and $(5,-3,8)$, in this order. For each one write the recipe from the slips that lie in the row at that moment. An old slip may go if its weight is not $0$.
:::

The third customer brings the sum of the first two new keys. It is made of new keys only, the old key in the row has the weight $0$, and nobody can pay. The fifth comes when three new keys are hanging there. They span the space, so his key is a recipe of them, and so would be any other key with three numbers. Independent keys come to an end after three. Here is one way to play. The new keys are called $\mathbf w_1$, $\mathbf w_2$, $\mathbf w_3$ once they hang there. Whoever gives away other old keys finds other weights.

| New key | Recipe from the keys on the board | What goes |
|---|---|---|
| $(0,2,1)$ | $2(0,1,0)+(0,0,1)$ | $(0,1,0)$ |
| $(1,1,1)$ | $(1,0,0)+\frac12\mathbf w_1+\frac12(0,0,1)$ | $(0,0,1)$ |
| $(1,3,2)$ | $\mathbf w_1+\mathbf w_2$ | nothing, sent home |
| $(1,0,1)$ | $-(1,0,0)-\mathbf w_1+2\mathbf w_2$ | $(1,0,0)$ |
| $(5,-3,8)$ | $3\mathbf w_1-9\mathbf w_2+14\mathbf w_3$ | nothing, sent home |

### A pea goes for a walk

You need a table, a knife, a fork, a spoon and one dry pea. Put the three things on the table so that no two of them point the same way. From now on you may push them about, but you may not turn them. The pea walks along them: any distance along the knife, forwards or backwards, then any distance along the spoon, then along the fork.

Send the pea one knife along, so that it lies at the tip of the knife. Can it come home with the spoon and the fork only?

It can, and always. Push the spoon until it points through the pea, and push the fork until it points through the starting place. If one of them is too short, go on along its line with your finger. The two lines are not parallel, so they cross somewhere. The pea goes along the spoon to the crossing, and from there along the fork home. That is a round trip in which not everything stood still, and so three such arrows on a table are dependent. If two of them did lie along one line, these two would already make a round trip without the third.

![Figure 2. On the left the pea goes one knife along, one spoon along and one fork back, and it is home. On the right it has gone along the knife and up the spoon, and knife and fork cannot bring it down.](figs/02-en.svg)

Now put the spoon away and try with the knife and the fork alone. As soon as the pea has gone a little way along the knife, it is lost: the line of the fork through the pea does not go through the starting place. Two arrows that do not point along the same line are independent.

At last put the handle of the spoon at the tip of the knife, and lean the other end on a book. Now the pea goes one knife along and then up the spoon. Knife and fork can only push it about at that height, so it never comes home, and the three are independent. If you now add a pencil, in any direction you like, there is a round trip again. In a space with three dimensions four arrows are always dependent.

### A picture by telephone

Draw a square with three rows of three small squares and write a number into each. This is a picture on Edmund's nine lamps, and the numbers say how bright they are. We allow all numbers here, also negative ones, because otherwise the pictures are not a space. A friend at the other end of a telephone must draw the same picture. You have to say nine numbers.

Now you agree beforehand that the left column is always the same as the right one. How many numbers must you say? Guess, and then try it.

| What you have agreed | Numbers to say | Which squares |
|---|---:|---|
| Nothing | $9$ | All |
| Left is the same as right | $6$ | The left and the middle column |
| Top is the same as bottom | $6$ | The upper and the middle row |
| Both | $4$ | One corner, the middle of the left side, the middle of the top, the centre |

What you count here are free choices, and so these numbers are dimensions. A picture of the second kind and a picture of the third kind can be added, square by square. Their dimensions are $6$ and $6$, and that is more than $9$, so one could think that every picture is such a sum. But the four numbers of the last row are in both, and the formula for two spaces gives $6+6-4=8$. One dimension is missing.

![Figure 3. A picture with equal sides, a picture with equal top and bottom, and their sum. Two opposite corners are added and the other two are taken away, and the result is 0 each time.](figs/03-en.svg)

There is a test that finds the pictures which are no such sum. In Figure 3 two opposite corners are orange and the other two are blue. Add the numbers in the orange corners and take away those in the blue ones. If left and right are equal, each orange corner has a blue one beside it with the same number, and the result is $0$. If top and bottom are equal, each orange corner has such a blue one above it or below it, and the result is $0$ again. So it is $0$ for every sum. Now light one single lamp in an orange corner. The test gives $1$, and we know that no two such pictures make it, although we have not tried any.

The test also works the other way round. The pictures that pass it have $8$ free choices, because three corners decide the fourth. The sums are a part of them and have dimension $8$ too, and a part with the full dimension is the whole. So every picture that passes the test is a sum.

## Puzzles

1. There are four keys in a box: $(1,0,0)$, $(0,1,0)$, $(1,1,0)$ and $(0,0,1)$. You want to leave one at home and still reach every place. Which keys can it be?
2. A customer says that he has two bases for the same plane, one with two vectors and a better one with three. What do you tell him?
3. The keys $(1,2,0)$ and $(2,4,1)$ are independent. Which of the keys $(1,0,0)$, $(0,1,0)$, $(0,0,1)$ can be added to make a basis of the space?
4. On a map the streets run along $(1,1)$ and $(1,-1)$. What is the address of the place $(5,1)$? What is it if the streets are named in the other order?
5. We look at tables with two rows and three columns. In each row the numbers add up to $0$. What is the dimension of the space of these tables?
6. Find a basis of the polynomials $a+bx+cx^2$ that have the value $0$ at $x=1$.
7. A machine has a hundred levers and three dials. How many independent lever settings are there, at least, that move no dial?
8. The table of a machine has the rows $(1,0,1,2)$, $(0,1,1,3)$ and $(1,1,2,5)$. How large are its four spaces? Which test does every reading pass?
9. Two spaces of dimension $5$ lie in a space of dimension $8$. Can it be that they have only the zero vector in common?

::: {.answers}
**Answers.**

1. Any one of the first three, since each of them is a sum or a difference of the other two. Only one of them can stay, not two. The key $(0,0,1)$ must come, because it is the only one that goes up.
2. That one of the two is no basis. All bases of a space have the same number of vectors, and in a plane three vectors are always dependent.
3. $(1,0,0)$ or $(0,1,0)$. The key $(0,0,1)$ is no help. It is the second key minus two turns of the first, so the two can already do its work.
4. $(3,2)$, because $3(1,1)+2(1,-1)=(5,1)$. In the other order it is $(2,3)$. An address without the order of the streets is of no use to anybody.
5. $4$. In each row two numbers are free, and the third is fixed by them.
6. For example $x-1$ and $x^2-1$. The condition is $a+b+c=0$, so $b$ and $c$ are free, and $a=-b-c$. The dimension is $2$.
7. At least $97$. The rank is at most $3$, because there are three rows, and the dimension of the null space is $100$ minus the rank.
8. The third row is the sum of the first two, so the rank is $2$. Column space $2$, null space $4-2=2$, row space $2$, left null space $3-2=1$. The test is: first dial and second dial together are the third.
9. No. They have at least $5+5-8=2$ dimensions in common.
:::

## The notebook of the chapter

| Tale | Idea | Picture to remember | What it is for |
|---|---|---|---|
| 5.1 | Independent | The pin comes home only if no key was turned | Know that nothing is there twice |
| 5.2 | Exchange | A new key takes the hook of an old one that is part of it | Independent lists are never longer than lists that span |
| 5.3 | Basis | A box with no key missing and no key too many | Each place has one recipe |
| 5.4 | Dimension | A price list with one price for each world | Compare spaces by counting free choices |
| 5.5 | Coordinates | One house, two addresses | Turn places into numbers and back |
| 5.6 | Four subspaces and rank | Two rooms on the side of the levers, two on the side of the dials | See what a table can do, what it ignores and what it never gives |
| 5.7 | Sum and intersection | A road that belongs to two countries | Count together what has a part in common |

::: {.verse}
**What to Tell Edmund**

| One key whose work the rest can do
|     May stay at home in bed.
| A key that reaches something new
|     Goes on the ring instead.
|
| Is nothing missing, nothing spare?
|     Then count, and you will find
| The same amount is always there
|     In boxes of that kind.
|
| Write down the turns in order. So
|     Each place has just one name.
| Change keys, and other numbers show.
|     The place remains the same.
|
| And where two countries share a part,
|     Count that part once, not twice.
| So Edmund learned his trade by heart,
|     And so he makes his price.
:::

## The next door

When everything was tidied up, the pea was missing. Oliver had last seen it on its way to the largest cupboard, and it had not looked like a pea that meant to come home. He lay down flat and put his ear to the floor. The pea was not to be seen. But under the cupboard there was a draught, and it hummed.

The cupboard has stood against that wall for thirty years, and Edmund has never moved it. He comes back tomorrow with new spectacles, and he will want to know what hums. There are gates in the world that change whatever goes through them. Suppose we have watched such a gate, but have only seen what it does to the few keys of a basis. Can we then tell what it does to everything else?
