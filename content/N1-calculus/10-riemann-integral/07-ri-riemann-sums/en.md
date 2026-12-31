---
title: Any Point Will Do
form: 2
quote: "I have measured the whole meadow, and I have been sitting down for all of it."
by: "Oliver, to the man from the Road Office"
---

Mrs Rood was looking for the deepest place in the fourth strip, and Oliver was looking for a place to sit. He found his first. "Let us try it on the old meadow," he said. "There we know what must come out." And he took a cushion, a sandwich and the measuring rod, and he went along the road from the gate.

The meadow was still marked in five strips of $20$ metres each. In each strip Oliver sat down once, wherever he liked, and measured the depth at just this place. The first time it was beside a thistle, $14$ metres from the gate, the last time under a tree at $88$. Such a chosen place, one in each strip, is called a **tag**. For the area of a strip he took the depth at his tag times the width.

| Strip | 0 to 20 | 20 to 40 | 40 to 60 | 60 to 80 | 80 to 100 |
|---|---:|---:|---:|---:|---:|
| Oliver's seat | 14 | 37 | 52 | 75 | 88 |
| Depth there | 21.96 | 33.69 | 47.04 | 76.25 | 97.44 |
| Times 20 | 439.2 | 673.8 | 940.8 | 1525 | 1948.8 |

Together this makes $5527.6$ square metres. A sum like this is called a **Riemann sum**, after Bernhard Riemann. The true area, the integral of the depth, is $5333\frac13$. Mrs Rood looked at the two numbers for a while, and then at the cushion.

![Figure 1. One seat in each strip. The rectangle over a strip is as deep as the meadow at the seat, so a part of it sticks out into the river and another part of the land is missing.](figs/01-en.svg)

## Why he cannot go far wrong

Take one strip alone. Alice's board is as deep as the shallowest place in it, and Mrs Rood's sheet is as deep as the deepest. Wherever Oliver sits, it is not shallower there than at the shallowest place and not deeper than at the deepest. So his rectangle is never smaller than the board and never larger than the sheet. This holds in each strip, and so it holds for the sums:

$$4400\le5527.6\le6400.$$

![Figure 2. One strip with three seats. Each of the three rectangles lies between the board and the sheet.](figs/02-en.svg)

The true area lies between the boards and the sheets too. So Oliver and the truth are in the same room, and they cannot be further apart than its walls. This is the doubt, here $2000$ square metres. When the strips are narrower, the room shrinks, and he may go on sitting where he likes.

| Equal strips | 5 | 50 | 500 |
|---|---:|---:|---:|
| Boards, always the left end | 4400 | 5234 | 5323.34 |
| Always the middle | 5300 | 5333 | 5333.33 |
| Sheets, always the right end | 6400 | 5434 | 5343.34 |

With $500$ strips every choice of seats gives a number between $5323.34$ and $5343.34$. Of the three seats in the table the middle one is the best here, because the depth that is missing on the one side is nearly made up on the other.

## A thousand posts

The man from the Road Office heard that many strips are good. The next morning there were a thousand and two posts on the meadow. A thousand and one of them stood in the first ten metres, one centimetre apart, because there he could see them from his window. The last one stood at the far end.

Oliver had a thousand seats that were hardly wider than his thumb, and then a single strip $90$ metres wide. If he sat at its beginning, the depth was $21$ metres and the strip counted $1890$ square metres. If he sat at its end, it was $120$ metres deep there and the same strip counted $10{,}800$. The thousand small strips could do nothing about it. Together they have only about $203$ square metres.

![Figure 3. A thousand narrow strips and a wide one. In the wide strip the choice of the seat decides between 1890 and 10,800 square metres.](figs/03-en.svg)

So the number of posts alone says nothing. What matters is the width of the **widest** strip. It is called the **mesh** of the row, as the width of the holes decides what gets through a net.

For this meadow one can see at once what the mesh does. The leftover pieces between boards and sheets fit into Oliver's crate, because the depth never falls. If the strips have different widths, the crate must be as wide as the widest of them, and it is $120-20=100$ metres high. So for every row of posts and all seats

$$\text{the error is at most }100\cdot\text{the mesh}.$$

If the mesh is less than one centimetre, Oliver's sum is wrong by less than one square metre, however crooked the row is and wherever he sits.

![Figure 4. Strips of different widths. The leftover pieces fit into a crate that is as wide as the widest strip.](figs/04-en.svg)

## On any other land

"And on the banks down the river?" asked Mrs Rood. "They go up and down. There is no single crate."

For them Alice needed two things. The land must have an integral, that is, the bet can be won on it: for each difference that is named there is a good row of posts whose sheets have less than this much more than its boards. And there must be a greatest depth. She showed it on the miller's garden, which is $60$ metres long and nowhere deeper than $9$ metres.

Let the difference be $20$ square metres. A good row for it is one with a post at every metre. It has $60$ strips. The garden needs two crates, one for the way up and one for the way down, each $9$ metres high and one metre wide. So the doubt between the boards and the sheets of this row is $2\cdot9\cdot1=18$ square metres. We hold this row fast. It has $59$ posts inside the garden, not counting the two ends.

Now let Oliver come with another row, uneven, with his own seats, but with narrow strips. Most of his strips lie wholly inside one strip of the good row. There his depth lies between the good board and the good sheet, so his rectangles stay between them, however many of them lie there. Only a strip that has a good post in its inside can be different, because it lies across two good strips. There are at most $59$ such strips, one for each good post. In each of them he is wrong by at most $9$ metres times its width.

![Figure 5. The good row has long posts, Oliver's row has short ones. Only the strips that contain a long post, marked in red, can go wrong by more. Only five good posts are drawn here. The row in the text has 59.](figs/05-en.svg)

If his strips are at most $3$ millimetres wide, then all these strips together add an error of at most $59\cdot9\cdot0.003=1.593$ square metres. So his sum is at most this much larger than the good sheets, or this much smaller than the good boards. The true area lies between the good boards and the good sheets, which are $18$ apart. So his sum differs from the true area by at most $18+1.593$, and this is less than $20$.

The order of the steps matters. First the good row is chosen, and with it the number of its posts is fixed. After this one asks how narrow Oliver's strips have to be. He may have any number of strips, because only those with a good post inside count, and there are never more than $59$ of them.

So for every piece of land that has an integral, **all rows with a small enough mesh and all seats give sums as near to the integral as one likes.** Mrs Rood put away the long list of deepest places.

![Figure 6. Two hundred sums with seats taken at random, for more and more equal strips. They all lie between the boards and the sheets, and the room gets narrower.](figs/06-en.svg)

::: {.verse}
**Where Oliver Sat**

| One seat by a thistle, one out in the sun,
| One under a tree, and each strip had just one.
| The board was not deeper, the sheet was not less,
| So somewhere between them he sat with his guess.
|
| "I put in a thousand!" the tidy man cried.
| But what is the use, when one strip stays so wide?
| The widest of all is the one to make small,
| And then you may sit where you like in them all.
:::

## The road so far

![Figure 7. The land with an integral is the starting point. The good row and the small mesh are both needed for the last step.](figs/07-en.svg)

Oliver sat his way down the river, and seven banks were done in two days. At the last place on the Road Office's list something was wrong. He measured there with a very small mesh, and his sum was $0$. Alice measured the same strips, with other seats, and she got the area of the whole piece, right up to its fence. They narrowed the strips and tried again, and again it was nothing for him and everything for her. What kind of meadow is that?

## The mathematical secret

> **Riemann sum.** Let $a=x_0<x_1<\dots<x_n=b$ be a partition $P$ and $t_k$ a point in $[x_{k-1},x_k]$ for each $k$. Then
>
> $$S(f,P,t)=\sum_{k=1}^n f(t_k)\,(x_k-x_{k-1}).$$
>
> It always holds that $L(f,P)\le S(f,P,t)\le U(f,P)$.
>
> **Theorem.** Let $f$ be bounded on $[a,b]$. Then $f$ is integrable with $\int_a^b f=I$ if and only if for each $\varepsilon>0$ there is a $\delta>0$ with
>
> $$|S(f,P,t)-I|<\varepsilon$$
>
> for every partition $P$ with mesh less than $\delta$ and for every choice of the points $t_k$.

How to read the signs: $t_k$ is Oliver's seat in the strip with the number $k$. The mesh is the largest of the widths $x_k-x_{k-1}$. $\varepsilon$ is the difference that is named, and $\delta$ is the mesh that answers it.

The story showed the way from the integral to the sums. The way back is short. If all seats give nearly the same number, one may sit near the deepest place of each strip, and then near the shallowest. So the sheets and the boards are both near this number, and the bet is won.

Both parts of "every" are needed. If one looks only at equal strips and always sits at the right end, the sums can have a limit although $f$ is not integrable. The next tale has such a function.

**Sums whose limit is an integral.** For equal strips of $[0,1]$ with the seat at the right end the sum is $\frac1n\sum f\left(\frac kn\right)$. So

$$\frac{1^2+2^2+\dots+n^2}{n^3}\to\int_0^1x^2\,dx=\frac13,$$

$$\frac1{n+1}+\frac1{n+2}+\dots+\frac1{2n}\to\int_0^1\frac{dx}{1+x}.$$

The limit of the second sum is the area under the edge $\frac1{1+x}$ from $0$ to $1$. It is the natural logarithm of $2$, about $0.6931$, which is not shown here. The sum is about $0.6688$ for $n=10$ and $0.6929$ for $n=1000$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Riemann sum | Oliver on his cushion, once in each strip | Measure without looking for the deepest place |
| It lies between boards and sheets | Two people in one room | Bound the error |
| Mesh | A thousand posts and one wide strip | Ask for the widest, not for the number |
| A good row first, then a fine one | Long posts that stand in short strips | All choices come to the integral |
| Every choice, not only one | He gets nothing, she gets everything | Not to trust a single seat |

## Think about it

1. The function $x^2$ on $[0,2]$ is cut at $\frac12$ and at $1$. Take the middle of each piece. What is the Riemann sum?
2. The posts stand at $0,0.1,0.5,0.6$ and $1$. What is the mesh? Which two posts bring it down to $0.2$?
3. For the rising meadow the error is at most $100$ times the mesh. Which mesh is surely small enough for an error of less than $5$ square metres?

::: {.answers}
**Answers.** 1. $\frac12\cdot\left(\frac14\right)^2+\frac12\cdot\left(\frac34\right)^2+1\cdot\left(\frac32\right)^2=\frac{41}{16}=2.5625$. 2. The mesh is $0.4$. Posts at $0.3$ and $0.8$ halve the two wide pieces. 3. Every mesh below $0.05$, that is strips narrower than five centimetres.
:::

## History notes

**Thirty months for one condition.** Bernhard Riemann wanted to become a lecturer in Göttingen, and for this he had to write a second dissertation. He worked on it for thirty months. It asked which functions can be put together from sine and cosine waves. For this he had to say when a function has an integral at all, and he gave the condition for it. For the lecture that was also asked of him, on 10 June 1854, he spoke about the foundations of geometry. The name "Riemann integral" is found in print in 1907, in a book by Ernest William Hobson, and "Riemann sum" in 1935, in a book by Joseph Leonard Walsh.

*Source: J. J. O'Connor and E. F. Robertson, "Georg Friedrich Bernhard Riemann", and J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (R)", MacTutor History of Mathematics.*
