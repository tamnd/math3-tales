---
title: The Fence Posts
form: 2
quote: "I have not moved anything. I have only put it where it is tidier."
by: "The man from the Road Office, after his second row of posts"
---

The man from the Road Office had been tidy twice. The first time he had put up red posts, $0$, $50$ and $100$ metres from the gate. Then he had put up a row of white posts at $0$, $20$, $80$ and $100$ metres. He had left the red ones where they were. So two rows of posts now stood along the road, and Alice had laid her boards by the red row while Mrs Rood had laid her sheets by the white one.

Professor Abel looked from one row to the other and held on to his purse. He is buying a meadow whose far side is a river, and he pays for boards. A board is a rectangle that begins at the road and lies wholly on the meadow. A sheet is a rectangle that hides its whole strip and hangs into the river. So far the boards had always come out smaller than the sheets. But so far both of them had used the same posts. Could the boards of one row come out larger than the sheets of another?

## Two rows, two sums

In this meadow the land $x$ metres from the gate is $20+\frac{x^2}{100}$ metres deep, from the road to the water. It only gets deeper on the way. So a board has the depth at its left post, and a sheet has the depth at its right post.

| Metres from the gate | 0 | 20 | 50 | 80 | 100 |
|---|---:|---:|---:|---:|---:|
| Depth in metres | 20 | 24 | 45 | 84 | 120 |

The red posts make two strips of $50$ metres. Alice's boards cover

$$50\cdot20+50\cdot45=3250$$

square metres. The white posts make strips of $20$, $60$ and $20$ metres. Mrs Rood's sheets cover

$$20\cdot24+60\cdot84+20\cdot120=7920.$$

![Figure 1. On the left Alice's two boards by the red posts, on the right Mrs Rood's three sheets by the white posts. No strip on the left has a partner on the right.](figs/01-en.svg)

This time the boards are the smaller ones. But one time is not each time, and the picture is of little help: Alice's second board lies partly under one sheet and partly under the next, so the two cannot be compared one by one.

A finite row of posts from one end of the road to the other is called a **partition**. The strips may be wide or narrow. All the boards of a partition together cover its **lower sum**, and all the sheets its **upper sum**. The professor's question is whether a lower sum can be larger than an upper sum if they come from two different partitions.

Oliver had an answer ready. The boards lie inside the meadow, and the meadow lies under the sheets, so the area of the meadow stands between the two. Mrs Rood shook her head. "Whether this meadow has an area is just what I am here to find out," she said. She was right. That a meadow with a crooked side has an area at all was only taken on trust so far. We want a reason that speaks of rectangles and of nothing else.

## The shallowest place

First we must know what a board is when the land does not get deeper all the way. Across the road lies a garden, $60$ metres long, with a hedge that bends like a bow. It is $0$ metres deep at both ends and $9$ metres in the middle, and $x$ metres from its left end it is $\frac{x(60-x)}{100}$ metres deep. Put posts at $0$, $20$, $40$ and $60$.

| Strip | At its left post | At its right post | Shallowest place | Deepest place |
|---|---:|---:|---:|---:|
| 0 to 20 | 0 | 8 | 0 | 8 |
| 20 to 40 | 8 | 8 | 8 | 9 |
| 40 to 60 | 8 | 0 | 0 | 8 |

The middle strip is $8$ metres deep at both of its posts. A sheet of $8$ metres would leave a cap of garden showing, because halfway between the posts the garden is $9$ metres deep. So a sheet must ask the whole strip and not only the posts. It goes to the deepest place, wherever that is, and a board stops at the shallowest.

![Figure 2. The garden with three strips. The deepest place of the middle strip lies between the posts, and the sheet has to reach it.](figs/02-en.svg)

Sometimes a strip has no shallowest place. One metre from its end the garden is $59$ centimetres deep, one decimetre from its end about $6$ centimetres, one centimetre from its end about $6$ millimetres. But exactly at the end stands a fence, and it is one metre long. On a plan a fence is a line without any width, so for the place $60$ itself the plan says: one metre. Where is this strip shallowest? Not at the fence. And not at any other place, for a place still nearer to the fence is shallower. All the same there is a largest number that no depth falls below, and here it is $0$. The board gets this depth. In the same way a sheet gets the smallest number that no depth exceeds.

![Figure 3. The end of the garden under a glass. The depth gets as near to 0 as you like, and exactly at the end it is one metre. No place has the depth 0, and still the board must have it.](figs/03-en.svg)

Chapter 1 calls these two numbers the greatest lower bound and the least upper bound, and it says when they exist: the depth must stay between two fixed numbers. One says that the depth is **bounded**. Ours is, and when we say "the shallowest place" from now on, we mean this number, even if no place has it.

## One more post

Now back to the meadow and to the red strip from $50$ to $100$. Its board is $45$ metres deep and its sheet $120$. Somebody drives in one more post, at $80$. It cuts the board and the sheet in two.

| The strip from 50 to 100 | Left part, 30 wide | Right part, 20 wide | Together |
|---|---:|---:|---:|
| Board before | 1350 | 900 | 2250 |
| Boards after | 1350 | 1680 | 3030 |
| Sheet before | 3600 | 2400 | 6000 |
| Sheets after | 2520 | 2400 | 4920 |

Left of the new post the board stays $45$ metres deep. Right of it the shallowest place now has $84$ metres, so the board there grows by $20\cdot39=780$ square metres. With the sheet it is the other way round: its right part stays, and its left part is cut back from $120$ to $84$ metres, so it loses $30\cdot36=1080$.

![Figure 4. A new post at 80. The board on the right grows, the sheet on the left is cut back, and everything else stays as it was.](figs/04-en.svg)

This does not depend on our river. Take ten children, write down the height of the shortest, and send five of them home. The shortest of those who are left may be the same child, or a taller one, but never a shorter one. A part of a strip has fewer places than the whole strip, so its shallowest place is at least as deep, and its deepest place is at most as deep. So **a new post never makes the lower sum smaller and never makes the upper sum larger.** With ten new posts, driven in one after the other, the same holds ten times.

It holds for posts that are *added*. A new row that only has more posts may be worse. The row $0$, $5$, $10$, $100$ has one post more than the red row, but its boards cover only $2091.25$ square metres instead of $3250$. It takes great care near the gate, where the depth hardly changes, and leaves one strip of $90$ metres where it changes most.

![Figure 5. Four posts are not always better than three. Two of these four stand near the gate, and the last board leaves a large part of the meadow free.](figs/05-en.svg)

## The third row

"Then which of the two rows shall I pull out?" asked the man from the Road Office, who could not bear to see two. Mrs Rood lifted her hand to point, and let it sink again. Neither. Red and white posts together are a row too, with posts at $0$, $20$, $50$, $80$ and $100$ metres. It had been standing there all the time.

This third row comes from the red one by adding posts, at $20$ and $80$. It also comes from the white one by adding a post, at $50$. So we know something about it from both sides, and in between we use that in one and the same strip the shallowest place is never deeper than the deepest.

| Partition | Posts | Lower sum | Upper sum |
|---|---|---:|---:|
| red | 0, 50, 100 | 3250 | 8250 |
| white | 0, 20, 80, 100 | 3520 | 7920 |
| red and white | 0, 20, 50, 80, 100 | 4150 | 6750 |

Start with Alice's boards by the red row. Add the white posts, and the boards do not get smaller. Go from these boards to the sheets of the same strips, and you do not get smaller. The last step goes backwards, from all the posts to the white ones. All the posts come from the white row when one adds the post at $50$, and an added post never makes the sheets larger. So the sheets of the white row, without this post, are at least as large. That is the way from Alice's boards to Mrs Rood's sheets:

$$3250\le4150\le6750\le7920.$$

![Figure 6. All five posts together. These boards are at least as large as Alice's, these sheets are at most as large as Mrs Rood's, and here each board has its own sheet.](figs/06-en.svg)

None of the three steps asked where the posts stand, how many there are, or how the river runs, as long as the depth is bounded. So it is true for any two partitions: **no lower sum is larger than any upper sum.** And nobody had to say the word area.

This is of use to a surveyor. She may measure today by one row and tomorrow by another, keep the largest lower sum of all days and the smallest upper sum, and as long as she makes no mistake in measuring, the first is never larger than the second. The professor put his purse back into his pocket, for the time being.

::: {.verse}
**The Tidy Man**

| He planted a row that was red,
| And a row that was white by its side.
| "But two is untidy," he said,
| "So which of the rows shall I hide?"
|
| By the red lay the boards on the grass,
| By the white hung the sheets in the stream,
| And wherever along them you pass,
| No two strips lie seam upon seam.
|
| "Leave them both," said the lady, "and look:
| They are one, with a post more or two."
| So he wrote them as one in his book,
| And he found there was nothing to do.
:::

## The road so far

![Figure 7. The way from the boards of one row to the sheets of the other goes through the row of all posts. The first step adds posts, the last one takes a post away, and the step in the middle uses one strip at a time.](figs/07-en.svg)

That evening Mrs Rood drew a line for the prices. She marked each lower sum that she could think of with an orange dot and each upper sum with a blue one, and all the orange dots lay left of all the blue ones. She will sign the paper when the two prices are the same. But in this meadow no row of posts makes them the same, for the last sheet always hangs into the water. How can two prices meet if they are never equal?

## The mathematical secret

> **Lower and upper sum.** Let $f$ be a bounded function on $[a,b]$. A **partition** $P$ is a finite row of points $a=x_0<x_1<\dots<x_n=b$. On the piece from $x_{k-1}$ to $x_k$ let $m_k$ be the infimum and $M_k$ the supremum of the values of $f$. Then
>
> $$L(f,P)=\sum_{k=1}^n m_k\,(x_k-x_{k-1}),\qquad U(f,P)=\sum_{k=1}^n M_k\,(x_k-x_{k-1}).$$
>
> **More points.** If $P'$ has all the points of $P$ and perhaps more, it is called a **refinement** of $P$, and
>
> $$L(f,P)\le L(f,P')\le U(f,P')\le U(f,P).$$
>
> **Any two partitions.** For all partitions $P$ and $Q$ of $[a,b]$,
>
> $$L(f,P)\le U(f,Q).$$

How to read the signs: $\sum$ says "add up for $k=1$ to $n$". The infimum is the largest number that no value falls below, and the supremum is the smallest number that no value exceeds. $L(f,P)$ is the lower sum of $f$ for the partition $P$, and $U(f,P)$ the upper sum. $P\cup Q$ is the row of all points of $P$ and of $Q$.

The proof of the last line is the third row of posts. With $R=P\cup Q$ we have $L(f,P)\le L(f,R)\le U(f,R)\le U(f,Q)$, because $R$ is a refinement of $P$ and of $Q$.

An example in which the function falls and then rises is $f(x)=x^2$ on $[-1,2]$ with the points $-1,0,1,2$. On the first two pieces the values lie between $0$ and $1$, on the last between $1$ and $4$. So the lower sum is $0+0+1=1$ and the upper sum is $1+1+4=6$. If $m$ and $M$ are the infimum and the supremum on all of $[a,b]$, then each lower and each upper sum lies between $m(b-a)$ and $M(b-a)$. And where $f$ is negative, a "board" counts with a minus sign. The proofs do not change.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Partition | A row of posts, wide and narrow strips | Cut the road as you like |
| Lower and upper sum | All the boards, all the sheets | Two measures that need only rectangles |
| Infimum | A strip whose shallowest place cannot be found | Give each board a depth, also in odd cases |
| Refinement | A new post, and the old ones stay | The two sums can only come nearer |
| The common refinement | Red and white posts as one row | Compare two measures that have no strip in common |

## Think about it

1. A path is $3-x$ metres wide at the place $x$, from $x=0$ to $x=2$. Find the lower and the upper sum for the posts $0$, $\frac12$, $2$. Then add a post at $1$. Which of the two sums moves?
2. Could a new post leave both sums exactly as they were? Think of a piece of land with a straight edge.
3. One partition has posts at $0$, $\frac12$, $1$, another at $0$, $\frac13$, $1$. Which partition do you use to compare them, and how many strips does it have?

::: {.answers}
**Answers.** 1. The path gets narrower, so a board takes the width at its right post and a sheet at its left post. The lower sum is $\frac12\cdot2.5+\frac32\cdot1=2.75$ and the upper sum $\frac12\cdot3+\frac32\cdot2.5=5.25$. With the post at $1$ they are $3.25$ and $4.75$, so both move. 2. Yes. If the land is equally deep everywhere, the shallowest and the deepest place of each strip have the same depth, and no post changes anything. 3. The one with all the posts: $0$, $\frac13$, $\frac12$, $1$. It has three strips.
:::

## History notes

**The man who took both sums.** Gaston Darboux was born in Nîmes in 1842, in a house that had once been a chapel of the cathedral. His birth certificate says one o'clock in the morning of 14 August. He himself always said that it had been midnight. He came first in the entrance examinations of two great schools in Paris. In 1875 he published his way of looking at the integral of Riemann. It works with lower and upper sums, and the function has an integral if the difference of the two goes to zero as the pieces get smaller.

*Source: J. J. O'Connor and E. F. Robertson, "Jean Gaston Darboux", MacTutor History of Mathematics Archive.*
