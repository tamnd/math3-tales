---
title: A Shop without Change
form: 2
quote: "We give no change. We do give advice, but nobody has ever paid with the right amount of it."
by: "A small notice, under the large notice at the till"
---

Above the till of the only shop in the village hung a notice: NO CHANGE, NO HALVES, NO ARGUING. In that village nothing was ever cut in two. Bread was sold by the loaf, boards came in whole metres, and when two people wanted the same chair, one of them stood. There were only two coins, a small one worth $6$ and a large one worth $10$. A coin worth less than that, people said, could only be a coin that somebody had cut.

Alice and Oliver had come over the hills with Professor Abel to help Hollakarr, the carpenter, who was building a barn. Hollakarr was a tall woman with a red knot of hair and a pencil behind each ear, one for drawing and one for losing. She gave them a purse full of coins and a shopping list. At the top of the list stood a hinge, and the price of the hinge was $15$.

Oliver put down two small coins, and that was $12$. He took one back and put down a large one, and that was $16$. A quarter of an hour later there were forty coins on the counter, in rows, in heaps and in one unsafe tower, and a queue had formed behind him. "It must come out in the end," he said. "There are endlessly many ways to put down coins."

He was right about the ways, and that was the trouble. If the first forty heaps are wrong, there is still the next one. How can anybody be sure that not one of endlessly many heaps is worth $15$?

## An equation that only accepts whole numbers

Write $x$ for the number of small coins and $y$ for the number of large ones. Then the hinge asks for this:

$$6x+10y=15$$

With fractions it is no trouble at all: two and a half small coins are worth $15$. But the shop does not sell for half a coin. Here only **integers** count as answers, that is, the whole numbers $0,1,2,3,\dots$ and their negatives $-1,-2,-3,\dots$

An equation like this one, made from unknowns and integers by adding, subtracting and multiplying, is called a **Diophantine equation** when we accept only integers for the unknowns. The name comes from Diophantus of Alexandria. So the word is not about how the equation looks. It is about who is let in at the door. Three questions always wait there. Is there an answer at all? If so, are there a few or endlessly many? And do we have all of them?

Alice did not touch the coins. She only looked at them. A small coin is worth an even number, and so is a large one. So the worth of each heap is even, whether it has two coins in it or two million. And $15$ is odd. That was the whole proof, and the queue moved up by one.

This is what the whole chapter is about. Oliver tried heaps one by one. Alice found something that all the heaps have in common and the price does not.

::: {.verse}
**The Price of the Hinge**

| He laid down sixes, laid down tens
|     In rows and heaps and towers.
| The queue behind him stretched its legs
|     And settled down for hours.
|
| "One more!" they cried. He put down one.
|     The sum was even still.
| And fifteen sat there, odd and calm,
|     Above the silent till.
:::

## The same price, with and without change

Next on the list was a pot of glue for $14$. That is even, so Oliver took heart. He tried $6+6$, $6+10$ and $10+10$. They made $12$, $16$ and $20$, and nothing made $14$. A woman in the queue took pity on him. She had two pots in her basket, for $28$, and needed only one. She let him have the other. He gave her four small coins, she gave him one large coin back, and that was the price exactly:

$$6\cdot4+10\cdot(-1)=14$$

A negative number of coins is a coin that comes back over the counter. The shop would not hear of it, but in the queue it was allowed. So the same equation has no answer in the shop and has one in the queue. Before you ask whether an equation can be solved, ask which numbers are allowed.

![Figure 1. The prices up to 30. If coins may come back, each even price can be paid. In the shop, 2, 4, 8 and 14 fail as well, and an odd price fails for everybody.](figs/01-en.svg)

If change is allowed, why does each even price come out? Two small coins forward and one large coin back make $12-10=2$. With steps of $2$ you can reach each even number. This $2$ is the greatest common divisor of $6$ and $10$, written $\gcd(6,10)$, and the same happens with all pairs of coins. Each heap is a multiple of the greatest common divisor, and with change you can build that divisor itself. To build it, take the smaller worth away from the larger one, again and again: $10-6=4$, then $6-4=2$, and with $4$ and $2$ you arrive at $2$ and $2$. Each number on this way is worth a heap with change, and the last one is always the greatest common divisor. So $ax+by=c$ has an answer in integers if and only if $\gcd(a,b)$ divides $c$.

And are there other ways to pay $14$? Five small coins are worth as much as three large ones, $30$ in both cases. So put five small ones down, take three large ones back, and the price has not changed.

![Figure 2. Each dot is a way to pay 14 in whole coins. They lie on a line, and from one to the next it is 5 to the right and 3 down. In the shaded corner, where no coin comes back, there is no dot.](figs/02-en.svg)

No payment hides between these dots. Suppose that two heaps are worth the same. Then what one has more in small coins, the other has more in large ones: $6\cdot(\text{difference})=10\cdot(\text{difference})$. Divide by $2$. Now $3$ times one difference is $5$ times the other, so $5$ divides $3$ times the first difference. The $5$ is not hidden in the $3$, for $3$ and $5$ have no common divisor. So it must sit in the first difference, and this is a multiple of $5$. One answer and one step give the complete list.

Coins are the easy case, because no unknown is multiplied by an unknown. As soon as squares or products come in, there is no such rule for all equations. There are ways that often work, and the rest of the shopping list asked for three of them.

## The first way: make a product

The third line said: *$15$ tiles, to make the square floor larger. It must be square again.* If the old floor has $y$ tiles along each side and the new one $x$, the $15$ new tiles are the difference of two squares:

$$x^2-y^2=15$$

The new tiles lie around two sides of the old floor, like the letter L. Oliver wanted to try floors, small ones first. But Alice cut one arm off the L and laid it against the end of the other.

![Figure 3. A floor of 4 by 4 with an old corner of 1 by 1. The L of new tiles becomes a rectangle. Its sides are the difference and the sum of the two floors.](figs/03-en.svg)

This is what the sign language of algebra says as $x^2-y^2=(x-y)(x+y)$. The L is a rectangle, and now there is nothing endless any more, because $15$ tiles can be laid in a rectangle in two ways only, $1\cdot15$ and $3\cdot5$. If $x-y=3$ and $x+y=5$, then $x=4$ and $y=1$. If the sides are $1$ and $15$, the floor grows from $7$ to $8$. That is the whole list.

Oliver took one tile away and asked for $14$. The pairs are $1\cdot14$ and $2\cdot7$. For the first he would need $x-y=1$ and $x+y=14$, so twice $x$ is $15$, and there we are again at the notice over the till. The two sides of the rectangle differ by $2y$, so they are both odd or both even. Two odd numbers have an odd product, and two even numbers have a product that $4$ divides. A number like $14$ or $1002$, which is even but not a multiple of $4$, has no such pair. So no square floor in the world grows into a square floor by $1002$ tiles.

Sometimes there is no product to be seen, and we have to make one. The next line asked for a table top where the area is as large as the border is long, both counted in units: $xy=2x+2y$. Bring everything to one side, and then add $4$ on both sides. The left side comes apart into two brackets:

$$xy-2x-2y+4=(x-2)(y-2)=4$$

![Figure 4. Take two rows and two columns from the table top. The dark corner has been taken away twice, so 4 must be put back. What is left is a rectangle of 4 squares.](figs/04-en.svg)

The pairs are $1\cdot4$ and $2\cdot2$. So the table is $3$ by $6$ or $4$ by $4$. Negative factors also have the product $4$, but they give sides like $1$ and $-2$, and nobody can eat at that table.

## The second way: look at what is left

*Two square floors, together $1003$ tiles.* The tiles come in boxes of four. Alice drew a floor with an even side and one with an odd side, and packed them back into the boxes.

![Figure 5. Counting by four. A square with an even side fills its boxes. A square with an odd side leaves one tile in the middle, and around it lie four equal strips, one tile for each box from each strip.](figs/05-en.svg)

There are endlessly many square floors, but by the boxes there are only two kinds: those that leave $0$ and those that leave $1$. So we have only four cases to look at.

| First floor leaves | Second floor leaves | Together |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 2 |

A $3$ is not there. And $1003=4\cdot250+3$. So there are no such floors, and nobody has to look for them. We say that $x^2+y^2=1003$ has no answer **modulo** $4$, which means: not even when we look only at what is left after counting by four.

The number to count by must be chosen well. For cubes, four says little, but nine says a lot. A number is $3k$, $3k+1$ or $3k-1$. The cube of $3k$ is a multiple of nine, and $(3k\pm1)^3=27k^3\pm27k^2+9k\pm1$ is a multiple of nine and $1$ more or $1$ less. So a cube leaves $0$, $1$ or $8$ when counted by nine. With two cubes you get $0$, $1$, $2$, $7$ or $8$. Now $1003=9\cdot111+4$. So $1003$ is not a sum of two cubes either.

But the boxes can only say no. Take $21$ tiles. They leave $1$, and the table has nothing against $1$. Still, take away $1$, $4$, $9$ or $16$ tiles, and $20$, $17$, $12$ or $5$ are left, and none of these is a square. A remainder that is forbidden is a proof. A remainder that is allowed is only a "perhaps".

## The third way: show that it is too large

The last line was about the painting of a wall. Three painters are to finish it together in exactly one day. The first would need $x$ days alone, the second $y$ and the third $z$, all whole numbers. In one day they do $\frac1x$, $\frac1y$ and $\frac1z$ of the wall:

$$\frac1x+\frac1y+\frac1z=1$$

This is a Diophantine equation in a coat: multiply by $xyz$, and the fractions are gone. Oliver sighed at the three unknowns. But put the quickest painter first, so $x\le y\le z$. If even the quickest needs $4$ days, each paints at most a quarter, and a piece of the wall stays bare. So $x$ is at most $3$. And so the endless list becomes a short one.

| Quickest painter | Left for the other two | Answers |
|---|---|---|
| $x=1$ | nothing, and two painters are offended | none |
| $x=2$ | $\frac12$, so $y$ is at most $4$ | $(2,3,6)$ and $(2,4,4)$ |
| $x=3$ | $\frac23$, so $y$ is at most $3$ | $(3,3,3)$ |
| $x\ge4$ | more than they can paint | none |

The bounds for $y$ come in the same way. If the first painter does half of the wall and both others need more than $4$ days, they paint at most two fifths, and that is less than the other half. If two thirds are left and both need more than $3$ days, they paint at most a half, and that is less than two thirds.

![Figure 6. The three ways to share the wall. Each number is the number of days that a painter would need alone.](figs/06-en.svg)

One word carried this proof, and it is "positive". Let a painter need $-5$ days, that is, let him scrape off a fifth of the wall in a day. Then $\frac11+\frac15-\frac15=1$, and there is no end of such answers.

## The road so far

![Figure 7. Four questions for an equation in whole numbers. A "no" is certain. When none of the ways helps, a new idea is needed.](figs/07-en.svg)

Is there one recipe that opens them all, so that one could feed in any Diophantine equation and get a yes or a no? Since 1970 we know that there is none, and no cleverness will ever find it. That is why this chapter is a bag of tools and not a machine. Two of the tools often work best together.

::: {.verse}
**When There Are Too Many to Try**

| You need not try them one by one.
| There are three ways to get it done.
| A product? Look at every pair
| Of parts. There are not many there.
| Or deal the endless crowd by four:
| Two kinds of square, and not one more.
| Or prove that what you want is small,
| And then, indeed, you can try all.
:::

The hinge was still not paid. Hollakarr laughed when she heard about it. She had lived in the village all her life, and had never in all that time bought one hinge. She bought two, for $30$, with three large coins.

On the way back Alice thought of the L once more. From a floor of $4$ by $4$ to a floor of $5$ by $5$ it takes $9$ tiles, and $9$ is itself a square. So here two squares add up to a square, $16+9=25$. Is this an accident, or are there more of them? Hollakarr knew that sum well. She carried it in her apron, in the form of a rope.

## The mathematical secret

> A **Diophantine equation** is an equation $f(x_1,\dots,x_n)=0$, where $f$ is a polynomial with integer coefficients and the unknowns must be integers.
>
> **Linear equations.** Let $a,b$ not both be $0$, and let $g=\gcd(a,b)$. The equation $ax+by=c$ has an integer solution if and only if $g$ divides $c$. If $(x_0,y_0)$ is one solution, then all solutions are
> $$x=x_0+\frac bg\,t,\qquad y=y_0-\frac ag\,t,\qquad t\in\mathbb Z.$$
>
> **Factoring.** If $n>0$, then $x^2-y^2=n$ means $(x-y)(x+y)=n$, and the two factors are both even or both odd. If $n$ leaves $2$ when divided by $4$, there is no solution.
>
> **Remainders.** An integer solution is also a solution modulo each $m$. So if there is none modulo one $m$, there is none at all. Squares are $0$ or $1$ modulo $4$. Cubes are $0$, $1$ or $8$ modulo $9$.
>
> **Size.** If an inequality leaves only finitely many cases, we can try them all.

How to read the signs: $t\in\mathbb Z$ says that $t$ runs through all integers, also the negative ones, and each $t$ gives one solution. For the pot of glue, $g=2$ and $(x_0,y_0)=(4,-1)$, so the solutions are $(4+5t,\,-1-3t)$. That is the row of dots in Figure 2.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Allowed numbers | A coin that comes back over the counter | Know what counts as an answer |
| Common divisor | Each heap is even | Decide $ax+by=c$ at one look |
| One answer and one step | Dots on a line, 5 right and 3 down | List all payments |
| Product | The L becomes a rectangle | Replace endless trying by a few pairs |
| Remainder | One tile in the middle | Prove that there is no answer |
| Size | Three quarters of a painted wall | Leave only a few cases |

## Think about it

1. A customer has coins of $9$ and $15$, and coins may come back. Can she pay $21$? Can she pay $20$?
2. Which square floors can be made larger by $24$ tiles, so that they are square again?
3. Show that $x^2=3y^2+2$ has no answer in integers. Count by three.

::: {.answers}
**Answers.** 1. The greatest common divisor is $3$. It divides $21$, and four coins of $9$ with one of $15$ back do it: $36-15=21$. All payments are $(4+5t,\,-1-3t)$. It does not divide $20$, so $20$ is impossible. 2. The pairs with both sides even are $2\cdot12$ and $4\cdot6$. They give $7^2-5^2$ and $5^2-1^2$, so the old floor has side $5$ or side $1$. The pairs $1\cdot24$ and $3\cdot8$ have one odd side and give nothing. 3. A number is $3k$, $3k+1$ or $3k-1$, and its square leaves $0$ or $1$ when counted by three. The right side leaves $2$. So the two sides are never equal.
:::

## History notes

**A man who took fractions, but no debts.** Diophantus probably lived in Alexandria in the third century. His work, the *Arithmetica*, looks only for positive answers, but these may be fractions. The equation $4=4x+20$ would need a negative number, and he called it "absurd". So the equations that have his name today are stricter than he was, and at the same time more generous. We demand integers, and he did not. We let a coin come back over the counter, and he would have sent the queue home.

*Source: J. J. O'Connor and E. F. Robertson, "Diophantus of Alexandria", MacTutor History of Mathematics Archive, University of St Andrews.*

**No recipe for all.** In 1900 David Hilbert asked, as the tenth problem of a famous list, for a process that decides in a finite number of steps whether a given Diophantine equation can be solved in integers. On 3 January 1970 Yuri Matiyasevich believed that he had the answer. By the evening he had found a flaw in his work, and the next morning he mended it. His paper of that year completed the proof that no such process exists. A paper of Julia Robinson from 1969 had given him the idea that he needed. So we go on collecting ways that work often, as on Hollakarr's shopping list.

*Source: J. J. O'Connor and E. F. Robertson, "Yuri Vladimirovich Matiyasevich", MacTutor History of Mathematics Archive, University of St Andrews.*
