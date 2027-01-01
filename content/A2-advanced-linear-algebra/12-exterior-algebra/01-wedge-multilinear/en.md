---
title: Left Edge, Right Edge
form: 2
quote: "I have never lost a parcel. Twice I have found fewer than there were."
by: "The porter, at the yearly count"
---

On Monday evening the porter of the Dark Works added up his book and learned that there was no copper in the parcel room. He was standing on it at the time.

The parcel room is the lowest stop of the lift. It has a long table, one lamp, a great deal of string, and a floor of square tiles. The porter is an old man in a grey-green coat, with a pencil behind his ear, and he writes a label for everything that comes down. Once a year he counts it all. The count takes a week, two people must count each thing, and at the end the porter adds the two numbers and halves the sum. This year the two people were Alice and Oliver.

They had begun with an easy one, a single copper sheet flat on the floor, with four straight sides that lean. Alice measured it from the right and Oliver from the left, and both of them used the rule that is printed in the cover of the book. Alice wrote $5$. Oliver wrote $-5$. Together this is $0$, and half of $0$ is $0$. The porter trusts his book. He wrote *No copper* on a label and looked about for something to tie it to.

How can a sheet have less than nothing? And why would anybody print a rule in a book that says so?

## Five tiles, or five less than none

A sheet like this is known if one knows the two edges that start at one corner. Lay that corner on a crossing of the tiles. One edge, $u$, goes two tiles across and one up. The other, $v$, goes one across and three up. So $u=(2,1)$ and $v=(1,3)$. The rule in the cover says: first edge across times second edge up, minus first edge up times second edge across.

| Who | First edge | Second edge | The rule | In the book |
|---|---|---|---|---:|
| Alice | $u=(2,1)$ | $v=(1,3)$ | $2\cdot3-1\cdot1$ | $5$ |
| Oliver | $v=(1,3)$ | $u=(2,1)$ | $1\cdot1-3\cdot2$ | $-5$ |

The $5$ is honest copper. The sheet lies in a rectangle of $3$ by $4$ tiles, and what sticks out can be cut off and counted: two triangles of $1$ tile, two of $1\frac12$, and two single tiles. This makes $7$, and $12-7=5$.

![Figure 1. The copper sheet on the tiles. The pale corners are 7 tiles together, so 5 tiles are left for the copper.](figs/01-en.svg)

The minus sign says something else. Put a hand on the first edge and turn it to the second by the shorter way. Alice's hand goes against the clock, and Oliver's goes with it. So the rule gives two answers at once. The size says how many tiles are covered, and the sign says which way one turned. A number like this is called a **signed area**, and we write it $f(\text{first edge},\text{second edge})$. Here $f(u,v)=5$ and $f(v,u)=-5$.

![Figure 2. The same sheet twice. From u to v the hand turns against the clock, from v to u with the clock.](figs/02-en.svg)

## The rug that was rolled back

Oliver was ready to cross out all minus signs with one long stroke. The porter lent him the pencil, and Alice asked him to count one more thing first.

Behind the table lay a rug. Its front edge was the same $u=(2,1)$ as before. One can push this edge along $v$, and it covers the $5$ tiles of the copper sheet. Now pull it from there along $w=(-1,-2)$, which goes back and a little to the left. On the way back it passes $3$ tiles and uncovers them again. Both ways together are one push along $v+w=(0,1)$, straight up by one tile.

| The front edge $u$ is pushed along | Tiles passed | With sign |
|---|---:|---:|
| $v=(1,3)$ | 5 | 5 |
| $w=(-1,-2)$ | 3 | −3 |
| both, which is $v+w=(0,1)$ | 2 | 2 |

![Figure 3. The front edge goes out along v and back along w. The two dark triangles have the same size. The rug of the last row is the sheet of u and v + w.](figs/03-en.svg)

The rug in the last row can be counted on the floor. It is $2$ tiles. (Figure 3 marks two narrow triangles of the same size. The way back uncovers the left one too many and the right one too few.) With the signs the column is right, because $5-3=2$. Without them the porter would have to believe that $5+3=2$, and that was a thing which not even his book had ever asked of him.

::: {.verse}
**The Rug**

| I pushed a rug across the floor,
|     Five tiles it hid from view.
| I pulled it three tiles back, no more,
|     And then it covered two.
|
| A clerk who never asked which way
|     Wrote "eight" and gave a shrug.
| He can explain on counting day
|     Who has the missing rug.
:::

So the sign is the price for a rule that is fair to each edge. Fair means two things, while the other edge is held still. If one edge becomes twice as long, the number doubles. If one edge is a sum, then the number is the sum of the two numbers. This is what we call linear, once for the first place and once for the second. A rule with two such places is **bilinear**. With $k$ places it is **$k$-linear**, and the word for all of them is **multilinear**.

## Where the sign comes from

One more thing may be expected of an area. If somebody hands in the same edge twice, the sheet has no width, and the number should be $0$.

Professor Abel, who had come down with the last lift to see how the count was going, now asked for a clean label. He wrote on it nothing but these two wishes: fair to each edge, and $0$ for equal edges. Then he asked what such a rule does if the edges change places. Nobody had told it to turn a sign. Oliver found the answer by a trick: he handed in the edge $v+w$ twice. This must give $0$. But the rule is fair, so it may also take the sums apart:

$$\begin{aligned}0&=f(v+w,\,v+w)\\&=f(v,v)+f(v,w)+f(w,v)+f(w,w)\\&=0+f(v,w)+f(w,v)+0.\end{aligned}$$

So $f(w,v)=-f(v,w)$. The two wishes leave no other way. A multilinear rule that gives $0$ whenever two of its edges are equal is called **alternating**. In everyday speech the word means that two things take turns, like the left foot and the right. Here plus and minus take turns.

There are also number worlds in which $1+1=0$, for example a clock with only two hours. There $-1$ and $1$ are the same number, and nobody can see a sign turn. Take on this clock the rule "first number of one edge times first number of the other". An exchange of the edges keeps its value, and there this is the same as a change of sign. But for the edge $(1,0)$ taken twice it gives $1$, so it is not alternating. That is why one asks for the $0$ and lets the sign follow.

The two wishes give more than the sign. Let $e_1$ be the edge of one tile across and $e_2$ the edge of one tile up. Then $u=2e_1+e_2$ and $v=e_1+3e_2$. A fair rule takes both sums apart into four pieces:

| | $e_1$ | $3e_2$ |
|---|---|---|
| $2e_1$ | $2\,f(e_1,e_1)=0$ | $6\,f(e_1,e_2)$ |
| $e_2$ | $f(e_2,e_1)=-f(e_1,e_2)$ | $3\,f(e_2,e_2)=0$ |

The sum is $5\,f(e_1,e_2)$. So every alternating rule for two edges in the plane gives $5$ times what it gives for one tile. If it counts one tile as $1$, it is the rule in the cover. The printer had no choice.

![Figure 4. The four pieces. Two have equal edges and vanish. The other two are one kind of tile. From e₁ to e₂ the hand turns against the clock, from e₂ to e₁ with the clock.](figs/04-en.svg)

## A pile that leans

What happens if one adds to one edge a piece of the other? Take $v+u$ in place of $v$. The rule is fair, so $f(u,v+u)=f(u,v)+f(u,u)$, and the last number is $0$. It stays $5$, and it would also stay $5$ with $v-u$ or with $v+100u$. The porter knows this from a pile of paper. Push the pile so that it leans. It still has the same number of sheets, each as long as before.

![Figure 5. A leaning pile. The second edge is v − u, v and v + u. The base and the height do not change, and the area is 5 each time.](figs/05-en.svg)

The same trick shows when an alternating rule must give $0$. If one edge is made of the others, one can take these pieces away until it is $0$, and a fair rule gives $0$ for an edge without length. So dependent edges give $0$. Three edges flat on the floor are always dependent, and so every alternating rule for three edges in the plane is $0$. They make a box without height.

## Three edges, six orders

A box in space has three edges at a corner. Hold one of them still, and for the other two everything is as before. So each exchange of two edges turns the sign, and an order is worth $1$ or $-1$ according to the number of exchanges that lead back to $1,2,3$.

| Order of the edges | Exchanges of two neighbours | Sign |
|---|---:|---:|
| 1 2 3 | 0 | + |
| 2 1 3 and 1 3 2 | 1 | − |
| 2 3 1 and 3 1 2 | 2 | + |
| 3 2 1 | 3 | − |

One may sort with more exchanges or with fewer, but for one order their number is always even, or always odd. Chapter 7 of the first volume, A1, shows this. So the sign is safe.

If each of the three edges is a sum of $e_1$, $e_2$ and $e_3$, a fair rule makes $3\cdot3\cdot3=27$ pieces. All those in which one $e$ comes twice are $0$. What is left is $6$ pieces, one for each order in the table, each with its sign. This is the determinant of the $3$ by $3$ matrix that has the edges as rows, times the value for the unit box. In the same way, with $n$ edges in $n$ dimensions the $n^n$ pieces shrink to $n!$, and there is one alternating rule only, up to a factor. If the unit box counts as $1$, it is the determinant, and this number is the **signed volume** of the box.

![Figure 6. Six orders of three edges. A line between two orders is one exchange, and it always leads from a plus to a minus.](figs/06-en.svg)

## The road so far

![Figure 7. From two countings to one rule.](figs/07-en.svg)

Oliver gave back the pencil, unused. He measured the sheet again with the edges in Alice's order. The porter wrote $5$ and $5$, halved the $10$, and took the label *No copper* off his own coat button. Then he put a notice on the wall.

::: {.verse}
**Notice**

| One edge first and one edge next,
|     Both of you one way:
| Then the porter is not vexed
|     On the counting day.
|
| Change the two: the tiles remain,
|     But the sign has turned.
| Name one edge, and it again:
|     Nought is all you've earned.
:::

On Tuesday morning the lift came down with a box. It would not stand on the floor and it would not lie on it. Alice looked for the corner and counted the edges that started there. One, two, three, and then one more. How many different sheets can one lay on four edges?

## The mathematical secret

> **Multilinear:** a map $f(v_1,\ldots,v_k)$ from $k$ vectors of a space $V$ to the field is $k$-linear if it is linear in each place while the other vectors are held fixed.
>
> **Alternating:** it is alternating if it gives $0$ whenever two of its vectors are equal.
>
> **What follows:** if two vectors change places, the value changes its sign. If one adds a multiple of one vector to another, the value stays. For linearly dependent vectors the value is $0$.
>
> **As many vectors as dimensions:** on a space with a basis $e_1,\ldots,e_n$ each alternating $n$-linear map is $f(v_1,\ldots,v_n)=\det(M)\cdot f(e_1,\ldots,e_n)$. The rows of $M$ are the coordinates of the $v_i$.

All this holds over every field. Over a field with $1+1=0$ the change of sign says nothing, and only the condition with equal vectors is strong enough. Without the word alternating there are many more rules: a $k$-linear map on a space of dimension $n$ is free to choose $n^k$ values, one for each list of $k$ basis vectors.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Signed area | A copper sheet, measured from the right and from the left | Know the size and the turn at once |
| Multilinear | A rug that is pushed out and pulled back | Areas may be added, piece by piece |
| Alternating | The same edge handed in twice | One wish from which the sign follows |
| Dependent edges give 0 | A box without height | See that edges lie in one plane |
| Adding one edge to another | A pile of paper that leans | Change edges without a change of area |
| Determinant | The rule that the printer had to print | Signed volume of a box with $n$ edges |

## Think about it

1. An alternating rule for three edges in space gives $2$ for $e_1,e_2,e_3$. What does it give for $e_3,e_1,e_2$, and what for $e_1+e_2,\ e_2,\ e_3$?
2. How many values may one choose for a $3$-linear rule on the plane, and how many if it must be alternating?
3. What would go wrong in the porter's book if a rule gave the plain area without a sign for all sheets, and he wished to add the sheets of $v$ and $w$ over the same edge?

::: {.answers}
**Answers.** 1. Both times $2$. The order $3,1,2$ needs two exchanges, and two turns of the sign cancel. In the second case one basis edge was added to another, and this changes nothing. 2. Without the condition $2\cdot2\cdot2=8$, one for each list of three edges from $e_1$ and $e_2$. In each such list one edge comes twice, so an alternating rule is $0$ everywhere and there is nothing to choose. 3. If $v$ and $w$ point to different sides of the edge $u$, the areas would add although the rug was pulled back. With $5$ and $3$ he would get $8$ tiles, and $2$ are on the floor.
:::

## History notes

**First the sign, then the zero.** Alexandre-Théophile Vandermonde wrote only four papers on mathematics. The last, on elimination, came out in 1772. Earlier writers had used determinants as a tool to solve equations, and he looked at the determinant as a function with properties of its own. He showed what an exchange of two rows or two columns does, and from this he concluded that a determinant with two equal rows is zero. In our tale the zero came first and the sign followed. The determinant that carries his name today does not appear in any of the four papers. Lebesgue guessed that somebody had misread his notation.

*Source: J. J. O'Connor and E. F. Robertson, "Alexandre-Théophile Vandermonde", MacTutor.*

**A referee without humour.** If one takes the six pieces of a determinant and leaves out all minus signs, one gets the permanent. Thomas Muir used the word in this sense in 1882, and he had it from Cauchy, who wrote in 1812 of "permanent" symmetric functions. In the twentieth century Henryk Minc wrote about permanents, and a referee scolded him for the invention of this ludicrous name. An exchange of two rows leaves a permanent as it is, but two equal rows do not make it zero.

*Source: J. Miller (ed.), "Earliest Known Uses of Some of the Words of Mathematics (P)", MacTutor.*
