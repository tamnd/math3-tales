---
title: One Seed for the Whole Hill
form: 2
quote: "Gentlemen are asked not to count during the waltz."
by: "Rule 4 of the harvest dance"
---

Nobody could buy a field that is wider than the sun, but there was still a harvest dance to prepare. The old farmer had always held it on a floor of square tiles in front of the barn. There was one difficulty about this floor. In the first half of the evening it was a square. In the interval, when everybody was thirsty, the same tiles were taken up and laid again as a triangle, with one tile in the first row, two in the second, three in the third and so on. No tile was allowed to be left over, for somebody would have fallen over it.

The old man had had $36$ tiles. They make a square of six by six, and they make a triangle with eight rows, since $1+2+3+4+5+6+7+8=36$.

![Figure 1. The same 36 tiles, before the interval and after it.](figs/01-en.svg)

But this year the whole valley was coming, and thirty-six tiles were too few. How many must one order, so that the floor can be a square and a triangle? Is there a next number at all? And how does one know that one has not overlooked a smaller one?

## Eight triangles and a tile

One tile is a floor too, said Oliver, a square of one and a triangle of one. The notary allowed it, although only one person can dance on it.

He had been given the job of laying triangles to and fro, to see what they would fit into. Two equal triangles make a rectangle that is one longer than it is wide. That was nothing new. But then he laid four such rectangles round and round, each with its head against the next one's side, and in the middle there remained a hole for exactly one tile. The whole thing was a square.

![Figure 2. Eight triangles with three rows and one orange tile make a square with the side 7. Each triangle has 6 tiles, and 8 times 6 and 1 is 49.](figs/02-en.svg)

It works for each number of rows. If a triangle has $n$ rows, the square has the side $n+1+n=2n+1$. So eight triangles and one tile are a square. Now let the triangle itself be a square floor, with $m^2$ tiles. Then

$$(2n+1)^2=8\,m^2+1$$

Alice put down the lemonade. A square that is one tile larger than eight equal squares together! It was the will of the old farmer over again, with $8$ in the place of $61$. Write $x$ for $2n+1$ and $y$ for $m$, and it is Pell's equation $x^2-8y^2=1$.

And each answer is good for a floor. For $x^2=8y^2+1$ is an odd number, so $x$ is odd, and $n=(x-1)/2$ is a whole number of rows.

The smallest answer is $(3,\ 1)$, since $9=8+1$, and it belongs to the floor with a single tile. From one answer we get others. We take the number $3+\sqrt8$ that stands behind the pair, and multiply it by itself again and again:

| Power of $3+\sqrt8$ | Pair $(x,\ y)$ | Rows of the triangle | Side of the square | Tiles |
|---:|---:|---:|---:|---:|
| 1 | $(3,\ 1)$ | 1 | 1 | 1 |
| 2 | $(17,\ 6)$ | 8 | 6 | 36 |
| 3 | $(99,\ 35)$ | 49 | 35 | 1,225 |
| 4 | $(577,\ 204)$ | 288 | 204 | 41,616 |

There was the old floor in the second line, and in the third line there was the next one. The eldest cousin went to order $1{,}225$ tiles.

## The youngest goes looking

From $36$ to $1{,}225$ is a long way. The youngest cousin did not like it. He said that a number which is a square and a triangle might easily be sitting somewhere in between, in the dark, and nobody would have asked it. It could save them the price of a thousand tiles.

It was a sensible doubt. We have made a list by multiplying, and a list that is made in one way need not have everything in it. So he took a lantern and a cart full of tiles and went behind the barn. He tried $37$, and then $38$.

::: {.verse}
**The Youngest Looks for a Floor**

| At thirty-seven he began,
|     At forty he lay flat.
| "There must be one," he said. "A man
|     Can feel a thing like that."
|
| At seven hundred came the light,
|     The cock began to crow.
| He'd laid them left, he'd laid them right,
|     And some were still to go.
|
| Twelve twenty-five! At last he cried,
|     "It fits! The night is won!"
| "You might," the middle one replied,
|     "Have thought, and slept, like one."
:::

Alice stayed under the pear tree, and she looked for the missing floor without getting up.

## Nobody lives below the seed

First let us put the answers on a ruler. Behind each pair stands a number, $x+y\sqrt8$. The trivial pair $(1,\ 0)$ stands at $1$, the pair $(3,\ 1)$ at $5.83$, the pair $(17,\ 6)$ at $33.97$, the pair $(99,\ 35)$ at $197.99$. Our ruler is one on which each step multiplies instead of adding, and so all these marks have the same distance.

![Figure 3. A ruler on which each step multiplies by 5.83. If a stranger stood between two marks, a division would bring it down between 1 and the seed.](figs/03-en.svg)

Now suppose that the youngest is right and somewhere between two marks a stranger is sitting, for example between $33.97$ and $197.99$. Let us call its number $\beta$. We do not know it. But we know what we can do to it. An answer divided by an answer is again an answer, because to divide by $3+\sqrt8$ is the same as to multiply by its mirror picture $3-\sqrt8$. So we divide the stranger by $3+\sqrt8$, and it moves one step to the left. We do it again. Now it is an answer between $1$ and $5.83$.

And there nobody lives. To see why, look at an answer together with its mirror picture. The pair $(17,\ 6)$ gives $17+6\sqrt8=33.97$ and $17-6\sqrt8=0.03$. The sum of the two is $34$, twice the $17$, and their difference is $33.94$, twice $6\sqrt8$. The product is $1$.

It is the same with the stranger. His number is above $1$, so its mirror picture, which is $1$ divided by it, lies between $0$ and $1$. The sum is $2x$ and the difference is $2y\sqrt8$. Both are positive, so $x$ and $y$ are positive whole numbers. Then $y$ is at least $1$, and $x^2=8y^2+1$ is at least $9$. So $x$ is at least $3$, and the number $x+y\sqrt8$ is at least $3+\sqrt8=5.83$. Between $1$ and $5.83$ there is no answer.

So there is no stranger. **Each answer is a power of the smallest one.** The youngest knew that there was no floor as far as he had come. Alice knew it for the whole ruler, which has no end, and she had not tried a single number.

The same thought holds for each $d$ that is not a square. The smallest answer with $y>0$ is therefore called the **fundamental solution**. The rest of the hill grows from it.

It also settles a question that the tower had left us. At the end of its rounds the tower shows all answers. The powers of the smallest one are all answers. So the two lists are the same list, for $61$ as for $8$.

## The wrong seed

At this point the middle cousin asked whether any other answer would do as well. He would rather begin with $(17,\ 6)$, because it was the floor of his childhood.

Let him try. Multiply $17+6\sqrt8$ by itself and you get $577+204\sqrt8$. That is the floor with $41{,}616$ tiles. The floor with $1{,}225$ has been skipped.

![Figure 4. Above, the powers of the seed (3, 1). Below, the powers of (17, 6): each second answer is missing.](figs/04-en.svg)

Where does the proof break? Take the answer $(99,\ 35)$ and divide it by $17+6\sqrt8$, down as far as it will go. One lands on $(3,\ 1)$, between $1$ and $33.97$. This time somebody lives below the seed. Everything depends on the seed being the smallest answer. Whoever begins with another one gets only a part of the hill, and nothing in his list will tell him so.

## Six times the last, less the one before

There is one thing more in the table, and it is good for people who do not like roots. Look at the sides of the squares: $1,\ 6,\ 35,\ 204$. Six times $6$ is $36$, and take away $1$: that is $35$. Six times $35$ is $210$, and take away $6$: that is $204$.

This is not an accident either. Let $\varepsilon$, epsilon, stand for the seed $3+\sqrt8$. Its mirror picture $3-\sqrt8$ is $1/\varepsilon$. Add the two, and the roots cancel: $\varepsilon+1/\varepsilon=6$. Now multiply by $\varepsilon$, and you have $\varepsilon^2+1=6\varepsilon$, or $\varepsilon^2=6\varepsilon-1$. Multiply again by $\varepsilon$, and you have $\varepsilon^3=6\varepsilon^2-\varepsilon$, and so on. Each power is six times the last one, less the one before. On both sides the numbers without a root must agree, and so must the numbers in front of $\sqrt8$. So the rule holds for the $x$ and for the $y$, each by itself.

| | before | first | second | third | fourth | fifth |
|---|---:|---:|---:|---:|---:|---:|
| $x$ | 1 | 3 | 17 | 99 | 577 | 3,363 |
| $y$ | 0 | 1 | 6 | 35 | 204 | 1,189 |

The last column was not calculated with roots. It is $6\cdot577-99$ and $6\cdot204-35$. The six is twice the $3$ of the seed. For another $d$ nothing changes but this number: the seed $x_1+y_1\sqrt d$ and its mirror picture add up to $2x_1$, so one takes $2x_1$ times the last one.

Now anybody can say what the tile maker may expect from this farm. The sides grow about $5.83$ times from floor to floor, and the numbers of tiles about $34$ times. Below one million there are four floors, with $1$, $36$, $1{,}225$ and $41{,}616$ tiles, and no fifth one will ever be discovered there.

![Figure 5. The square floors with the sides 1, 6 and 35, drawn to the same scale. The next one would have the side 204.](figs/05-en.svg)

## The road so far

![Figure 6. From the dance floor to the complete list.](figs/06-en.svg)

At noon the youngest came back with his cart. He had found a floor, he said, and it had $1{,}225$ tiles. In the evening there was dancing on it, before the interval in the square and afterwards in the triangle. The notary had rung for the interval with her alarm clock, twice. On the programme stood a verse:

::: {.verse}
**One Seed**

| One seed is all the hill will need,
| Provided it's the smallest seed.
| Take three and one, and multiply:
| The floors come marching, broad and high.
|
| Suppose one hid between two more.
| Divide it down from floor to floor:
| It lands below the seed, and that
| Is where no number ever sat.
|
| But if your seed is second best,
| You get one half and miss the rest.
| Six times the last, less that before,
| And there you have another floor.
:::

While they rested, Professor Abel remarked that people had known the answer for sixty-one fields long before anybody drew a tower. They had lived in India, eight hundred and fifty years ago and more, and they had needed fewer steps than Alice. How did they do it?

## The mathematical secret

> **Theorem.** Let $d>0$ be a whole number that is not a square. Among the solutions of $x^2-d\,y^2=1$ with $x,y>0$, let $(x_1,\ y_1)$ be the smallest, and write $\varepsilon=x_1+y_1\sqrt d$. It is called the **fundamental solution**.
>
> **1.** The solutions with $x,y>0$ are exactly the pairs $(x_n,\ y_n)$ with
>
> $$x_n+y_n\sqrt d=\varepsilon^n,\qquad n=1,2,3,\ldots$$
>
> All solutions, with signs, are the numbers $\pm\varepsilon^n$, where $n$ is any whole number.
>
> **2.** With $(x_0,\ y_0)=(1,\ 0)$ the solutions obey
>
> $$x_{n+1}=2x_1x_n-x_{n-1},\qquad y_{n+1}=2x_1y_n-y_{n-1}$$

How to read the signs: $\varepsilon$, epsilon, is a number that contains a root, and $\varepsilon^n$ is its $n$th power. "Smallest" may mean the smallest $x$, the smallest $y$ or the smallest $x+y\sqrt d$. It is the same pair each time, because $x$ and $y$ grow together. A negative $n$ leads down the ladder past $1$, to the mirror pictures.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Eight triangles and one tile | A square with a hole in the middle | Turn a question about tiles into Pell's equation |
| The ruler that multiplies | Marks with the same distance | See all answers at once |
| Divide down to the seed | A stranger who slides to the left | Prove that no answer is missing |
| The fundamental solution | The smallest seed | Get all answers, and not each second one |
| $2x_1$ times the last, less the one before | A list that continues by itself | Calculate without roots |

## Think about it

1. The youngest has found no floor between $36$ and $1{,}225$. Could he prove in his way that there are only four floors below a million? Could he prove that there are endlessly many floors?
2. A square that is one tile larger than three equal squares: the smallest answer is $(2,\ 1)$. Find the next two without using a root.
3. Why does the proof that we divide the stranger down to the seed always come to an end?

::: {.answers}
**Answers.** 1. The first one yes, with much patience, because a million is a finite number of tiles. The second one never, for he cannot walk to the end of all numbers. For that one needs a reason, such as the multiplication that always gives a larger floor. 2. Here $2x_1=4$. The next pair is $(4\cdot2-1,\ 4\cdot1-0)=(7,\ 4)$, and then comes $(4\cdot7-2,\ 4\cdot4-1)=(26,\ 15)$. Test: $676-3\cdot225=1$. 3. Each division makes the number about six times smaller, or in general $\varepsilon$ times. A number above $1$, however large it is, comes below $\varepsilon$ after finitely many such steps.
:::

## History notes

**Squares that are triangles.** Which numbers are square and triangular at the same time is a question that has been asked again and again, because everybody can begin it with a handful of pebbles. In 1730 Leonhard Euler showed that there are endlessly many. The list goes on after our floors with $1{,}413{,}721$ and $48{,}024{,}900$. The powers of the seed $3+\sqrt8$ give the sides, and the number of tiles is the square of the side: $1{,}189^2=1{,}413{,}721$.

*Source: MathWorld, "Square Triangular Number".*

**The same stairs, a thousand years earlier.** The Indian astronomer Brahmagupta, who wrote in the year 628, took the equation with $8$ as one of his examples. He asked for a square that, taken eight times and increased by one, is a square again, and he gave the sides $1$, $6$, $35$, $204$ and $1{,}189$. These are the sides of our dance floors. He got one from the other by marrying pairs, exactly as in this tale. That nobody is missing from the list is a second question, and for that one we needed the ruler and the stranger.

*Source: MacTutor, "Brahmagupta".*
