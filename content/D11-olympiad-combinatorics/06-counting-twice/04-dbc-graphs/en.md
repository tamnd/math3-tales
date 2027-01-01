---
title: Seven Ropes, Five Posts
form: 2
quote: "I have never seen a queue that moved so evenly. I passed the same palm tree forty times."
by: "A gentleman, on his evening at the pier"
---

On Thursday a gentleman walked round four posts for two hours. He thought that he was queueing. The ropes led him from post to post, each corner looked like progress, and when the lamps were put out he thanked everybody and went home.

Since then the cashier ties the ropes herself. She kneels in the entrance hall with her sleeves rolled up. Around her are five brass posts that cannot be moved, and over her shoulder hang red ropes. She calls the posts A, B, C, D and E.

![Figure 1. Three rings. The cashier allows the ring of three, for it is too narrow to get in, and the ring of five, for it has all her posts and she notices it. Only the ring of four is forbidden.](figs/01-en.svg)

Her rules are short:

- A rope hangs between two posts. Between the same two posts there is never a second rope.
- Ropes may cross in the air. A crossing is no post, and nobody can turn off there.
- There must be no ring of four: four different posts, with ropes from the first to the second, from there to the third, to the fourth, and back to the first.

With more ropes the hall looks more important, so she wants as many as possible. Six she has managed. Can there be seven? Five coins and some matches are enough to try it, if the matches may lie across each other.

## One plan that is full

Here are her six ropes. They make two rings of three, and post A belongs to both.

![Figure 2. Six ropes, two rings of three with the common post A. The dashed rope from B to D would be the seventh. It closes the ring A, B, D, E.](figs/02-en.svg)

Oliver looked for a place for the seventh rope. Between five posts there are ten places, and six are taken. So four places are free: from B to D, from B to E, from C to D and from C to E. He tried them one after the other. Each time there was a ring of four, and B, D, E, A was the first of them. So seven ropes are impossible, he said, and he had tried everything.

He had tried everything with *this* plan. But a plan of seven ropes need not contain these six. One could take off two ropes, or all of them, and begin in another way. Seven ropes can be hung in $120$ ways, and Oliver has looked at four. His plan is full. Whether another plan holds more, he does not know.

## What a ring of four is made of

One sees a ring by walking along it, and this is a bad way to count. Alice took the ring apart. She cut it at two opposite posts.

![Figure 3. A ring of four falls into two elbows. Both have the outer posts P and R, and their middle posts are different.](figs/03-en.svg)

Two pieces remain. Each of them is made of two ropes that meet at a post. Let us call this an **elbow**. An elbow has a middle post, where the ropes meet, and two outer posts at its ends. The two elbows of a ring have different middle posts and the same outer posts.

It also works the other way. If two elbows have the same two outer posts, and different middle posts, then put them together: there is the ring of four. So the question about rings has become a question about elbows. Is there a pair of outer posts that gets two of them?

The cashier got up from her knees and fetched her pencils. She draws sheets with strokes for everything that is joined with something else. This one has a row for each middle post and a column for each pair of outer posts. A stroke says: this post has ropes to both posts of this pair.

![Figure 4. A plan with seven ropes and its sheet. There are 13 strokes in ten columns. The column AD has three, for B, C and E are all tied to A and to D.](figs/04-en.svg)

A column with two strokes or more means a ring of four. And there are only ten columns, because five posts make ten pairs.

## How many elbows must there be?

Any two ropes at a post make one elbow there. So a post with $d$ ropes has as many elbows as there are pairs among $d$ ropes, which is $\frac{d(d-1)}2$. No post can have more than four ropes, for there are only four other posts.

![Figure 5. A post with two, three and four ropes. Each arc is an elbow: one, three and six of them.](figs/05-en.svg)

| Ropes at a post | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Elbows at this post | 0 | 0 | 1 | 3 | 6 |
| Twice the ropes, less three | -3 | -1 | 1 | 3 | 5 |

The last row is the cashier's own idea, and for a moment nobody understood it. Compare it with the row of the elbows. With two or three ropes the two numbers are equal, and otherwise the last row has the smaller one. So each post has at least as many elbows as the last row says.

![Figure 6. The elbows at a post with 0 to 4 ropes, and the straight line "twice the ropes, less three". No point lies below the line.](figs/06-en.svg)

Now add the last row over all five posts. Each rope has two ends, so seven ropes have $14$ ends, and the numbers of ropes at the five posts add up to $14$. The last row adds up to twice $14$, less five times three:

$$2\cdot14-5\cdot3=13.$$

So seven ropes make at least $13$ elbows, whatever way they are tied. It does not matter whether one post has four ropes and another only one. We have asked each post alone, and we have needed nothing but the sum.

How did she find this line? Fourteen ends on five posts are $2.8$ for each post on average, between two and three. So she took these two posts from the table. Two ropes have one elbow, and three ropes have three. One more rope gives two more elbows, hence the "twice". And twice two is four, so one must take away three to get one. Near the mean such a line gives nothing away.

The rest is short. There are at least $13$ strokes and only ten columns. So some column has two strokes or more. It is a pair of outer posts with two elbows, and that is a ring of four. Seven ropes are too many, in all $120$ ways.

::: {.verse}
**The Gentleman's Evening**

| I joined the queue at half past eight,
|     It had a splendid pace.
| I turned a corner, did not wait,
|     And turned, and kept my place.
|
| The man before me wore my hat,
|     My coat, my collar too.
| I never saw his face, but that
|     Is common in a queue.
:::

Oliver checked it on three plans of seven ropes that he tied himself. This time he looked for a gap in the reason, and he was glad to find none.

| Ropes at the five posts | Elbows | Together |
|---|---|---:|
| 3, 3, 3, 3, 2 | 3 + 3 + 3 + 3 + 1 | 13 |
| 4, 3, 3, 2, 2 | 6 + 3 + 3 + 1 + 1 | 14 |
| 4, 4, 2, 2, 2 | 6 + 6 + 1 + 1 + 1 | 15 |

## Ten strokes in ten columns

What does the count say about six ropes? They have $12$ ends. The two rings of three have four ropes at A and two at every other post. This makes $6+1+1+1+1=10$ elbows.

![Figure 7. The sheet of the six ropes. Ten strokes lie in ten columns, one in each. No column has two.](figs/07-en.svg)

Ten strokes and ten columns: here the count forces nothing. It does not say that a ring exists. It does not say either that there is none. One has to look at the plan, and the plan has none, for each column has a single stroke. So six ropes are possible because somebody has hung them, and seven are impossible because of the strokes. Only both together say that six is the largest number.

The count can also be too generous. Six posts have $15$ pairs. Eight ropes have $16$ ends there, and spread evenly they make $14$ elbows, which would fit into $15$ columns. So the count does not object to eight ropes. Yet there is no such plan. With six posts seven ropes are the most, and here we only report what a computer found when it tried all plans. (A reason without a computer is among the puzzles of the workshop.)

How does one recognize a puzzle for elbows? Something is forbidden, and the forbidden thing is that two people have two common friends. Here no two posts may have two common neighbours. In another puzzle no two children may be together in two clubs. Then count for each person the pairs of his friends, or for each club the pairs of its children. Add these numbers, and compare the sum with the number of all pairs.

## The road so far

![Figure 8. From a gentleman in a ring to thirteen elbows on ten pairs.](figs/08-en.svg)

The six ropes hang in the hall to this day. On post A, where four ropes meet, there is a brass plate, which tells guests that they are not queueing for anything. The cashier wrote the rest on the back of it, where only she can read it.

::: {.verse}
**Behind the Brass Plate**

| Two ropes that at a post have met
|     Are bent, as elbows bend.
| Count every elbow you can get,
|     And look where each will end.
|
| There are ten pairs of posts, no more.
|     Hang thirteen on these ten:
| Two share a pair, and as before
|     He walks his round again.
:::

There was one more sheet on her desk. Four people want to play in teams, and the house pays for each team. But a team that lies inside another team is not paid, for that would be the same people twice. How many teams can one have then? It is not even known here how large the teams will be. What can one add up, if the things have different sizes?

## The mathematical secret

> **A graph without a ring of four.** Let $n$ points be joined by $e$ lines, each two points by at most one line, and let point number $i$ have $d_i$ lines. If there is no ring of four points, then no two points have two common neighbours. So
>
> $$\sum_{i=1}^n\frac{d_i(d_i-1)}2\le\frac{n(n-1)}2,$$
>
> and from this follows
>
> $$e\le\frac n4\left(1+\sqrt{4n-3}\right).$$

On the left are the elbows, sorted by their middle points, and on the right are all pairs of outer points. A drawing of points and lines is called a **graph**, the points are its vertices, the lines are its edges, and $d_i$ is the degree. The second line comes from the first. The degrees have the sum $2e$, so their mean is $D=\frac{2e}n$. A line like that of the cashier helps again: for each degree $d$ we have $\frac{d(d-1)}2\ge\frac{D(D-1)}2+\left(D-\frac12\right)(d-D)$, for the difference is $\frac{(d-D)^2}2$. Add this over all points. The parts with $d-D$ add up to zero, so the sum on the left is at least $n\cdot\frac{D(D-1)}2$. So $D(D-1)\le n-1$, which gives $D\le\frac{1+\sqrt{4n-3}}2$, and $e=\frac{nD}2$. For $n=5$ the bound is about $6.4$, hence six lines.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Take the forbidden shape apart | A ring of four is two elbows | Turn rings into something that one can count |
| Sort elbows by the middle | Two ropes that meet at a post | Get $\frac{d(d-1)}2$ from each post |
| Sort elbows by the ends | Ten pairs of outer posts | See that two in one column make a ring |
| A straight line under the numbers | Twice the ropes, less three | Get at least 13 for every way of tying |
| A full plan | Oliver and four free places | Remember that another plan may hold more |
| Ten strokes in ten columns | Two rings of three with one common post | Show that six is possible |

## Think about it

1. Four posts. How many ropes can one hang without a ring of four? Give a plan and a reason.
2. Look at the sheet in Figure 4. Its columns have the sums $1$, $1$, $3$, $0$, $2$, $1$, $2$, $1$, $2$ and $0$. How many rings of four are in this plan?
3. Thirty children go to clubs, and each club has eight children. No two children are together in two clubs. Show that there are at most $15$ clubs.

::: {.answers}
**Answers.** 1. Four ropes: a ring of three, and one more rope to the fourth post. Five ropes have ten ends on four posts. The line gives at least $2\cdot10-4\cdot3=8$ elbows, and there are only six pairs of posts. So some pair gets two, and there is a ring. 2. Three. Two elbows in one column make a ring, so a column with two strokes gives one ring, and a column with three gives three. Together this is $3+1+1+1=6$. But each ring has two pairs of opposite posts and is found in two columns, so there are three rings. 3. A club puts a stroke at each pair of its members, and these are $\frac{8\cdot7}2=28$ strokes. There are $\frac{30\cdot29}2=435$ pairs of children, with at most one stroke each. Now $15\cdot28=420$ still fits and $16\cdot28=448$ does not. This is only a bound. It does not say that $15$ clubs are possible.
:::

## History notes

**Thinking on a pole.** The Hungarian mathematician Pál Turán was called to a labour camp for the first time in 1940, because he was a Jew. He had to pull electric wires on poles. He is reported to have said: "I got my best ideas while pulling wires, because then I could be alone and nobody noticed that I was thinking." One of these ideas asks how many lines a graph can have if a certain shape is forbidden in it. This is the question of the cashier, and the field that grew from it is called extremal graph theory. Turán was freed in 1944.

*Source: J. J. O'Connor and E. F. Robertson, [Paul Turán](https://mathshistory.st-andrews.ac.uk/Biographies/Turan/), MacTutor History of Mathematics.*
