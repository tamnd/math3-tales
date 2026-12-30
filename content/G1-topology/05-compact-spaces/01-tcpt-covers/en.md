---
title: A Thousand Rugs and One Bare Millimetre
form: 2
quote: "Room for two shirts, a pair of shoes and infinitely many points. Please fold the shirts."
by: "Label inside the suitcase"
---

Bernard's library owns eleven thousand books and one suitcase, and it is the suitcase that has a waiting list. It is brown, it has two brass locks, and it has room for two shirts and a pair of shoes. Yet people come to the desk with whole worlds and ask him to pack them. Some of these worlds go in. Others stay out, and it is no use sitting on the lid. In his forty years as a librarian Bernard has kept a list.

| Brought to the desk | How many points it has | Did it go in? |
|---|---|---|
| A village of three houses | 3 | yes |
| A string with both its ends | infinitely many | yes |
| A brass ring | infinitely many | yes |
| A string without its two end points | infinitely many, but two fewer | no |
| A line that never ends | infinitely many | no |

Alice had come with Oliver to bring back a book. She read the list and forgot the book. The string with its ends has infinitely many points, and it went in. The string without them had lost only two points, and it stayed out. So the suitcase does not count points, and it does not seem to care much about size.

What does it look at?

## The rule above the desk

It looks at the wrapping. A world is delicate, and it must lie under rugs before it is packed. In this library a rug is an **open set**, that is, a part of the world in which each resident has some room on all sides. If a point lies under a rug, then a small piece of the world all round it lies under the same rug. So the edge of a rug does not belong to the rug. In the pictures such an edge is dashed. Only the world itself counts. A rug over the end point of a string must cover a small piece of string beside it. On the other side it hangs over into the empty air, and that is allowed.

The rugs may overlap, and there may be infinitely many of them. If each point of the world lies under at least one rug, the rugs together are called an **open cover**.

The customer brings the rugs. Bernard has no say in the choice, and he may do only one thing: he may send rugs home. He may not cut a rug, move it, or fetch one of his own. When he has finished, two things must be true. The rugs that are left can be counted to the end. And still no point is bare. What is left is then called a **finite subcover**.

![Figure 1. Seven rugs come to the desk with a string. Four go home, and the string is still covered. A dashed edge does not belong to the rug.](figs/01-en.svg)

Over the desk hangs the rule, in Bernard's best handwriting. **A world goes into the suitcase if, whatever open cover anybody brings, finitely many of its rugs already cover the world.** A world of this kind is called **compact**.

Everything in this sentence depends on the word "whatever". Take the line that never ends. You can cover it with a single rug, as long as the line itself, and one is certainly a finite number. This does not help the line at all, because the next customer brings the rug from $-1$ to $1$, the rug from $-2$ to $2$, the rug from $-3$ to $3$, and so on. Each place of the line lies under some of them. But keep any few, and the longest of these, perhaps the one from $-1000$ to $1000$, leaves the place $1000$ bare, and all places behind it. The line stays out.

![Figure 2. Two customers with the same endless line. The first cover is one rug. From the second, no finite number of rugs is enough.](figs/02-en.svg)

So one good cover proves nothing, and one bad cover is enough. If you want a world to stay out, you have to find one mean customer. If you want it to go in, you must be ready for all of them.

## A thousand rugs

Oliver does not like to believe a list that somebody else has made. He took a string of one metre and measured it with the ruler in his pocket. The ruler came from home, for nobody in Topolia owns one. Then he took off the two end points, the point $0$ and the point $1$, and nothing else. What remains is written $(0,1)$, with round brackets, because the ends are missing. It still looked like a metre of string.

He had chosen his rugs himself. Rug number 1 went from $\frac12$ to $1$, rug number 2 from $\frac13$ to $1$, rug number 3 from $\frac14$ to $1$. In general, rug number $n$ went from $\frac1{n+1}$ to $1$.

Do they cover the string? Alice pointed at places with her pencil. The place $0.3$ lies under rug 3, because $\frac14$ is smaller than $0.3$. The place $0.01$ lies under rug 100, because $\frac1{101}$ is smaller than $0.01$. However near the lost end she pointed, some rug reached farther. So all the rugs together were an open cover, and now a few of them had to do the work.

Each of these rugs covers everything that the earlier ones cover. So if you keep a few, only the last of them matters.

| The last rug that is kept | It begins at | The bare piece at the lost end |
|---:|---|---|
| 1 | $\frac12$ | 50 cm |
| 9 | $\frac1{10}$ | 10 cm |
| 99 | $\frac1{100}$ | 1 cm |
| 1000 | $\frac1{1001}$ | about 1 mm |

Oliver tried it all the same. He carried rugs until the evening, and by then he was laying them from the top of a ladder. After rug number 1000 he climbed down, crept under the pile and looked at the lost end through Bernard's magnifying glass. One millimetre was bare. Drawn a thousand times larger, this millimetre is a metre of string again, so it has as many points as the whole, and all of them were cold. "One more," said Oliver, and he went on saying it until the library closed.

![Figure 3. The first five of Oliver's rugs. Each comes nearer to the lost end, and none of them reaches it.](figs/03-en.svg)

::: {.verse}
**One More**

| He laid a rug, he laid a score,
| He laid nine hundred ninety-nine.
| Less string lay bare than just before,
| And all the rest was warm and fine.
|
| "One more," he said, "and then we close!"
| But every rug, when it was spread,
| Stopped short of someone's frozen toes,
| And there were always toes ahead.
:::

## The two ends come back

Now tie the points $0$ and $1$ on again. The string with both ends is written $[0,1]$, with square brackets. Two points seem very little beside infinitely many. But $0$ is a resident now and wants to lie under a rug too, so somebody has to bring one. And a rug that covers $0$ cannot cover $0$ alone. It also covers a small piece of string beside it.

Perhaps this rug reaches 2 cm along the string, to $\frac1{50}$. Then you need Oliver's rugs only as far as number 50, which begins at $\frac1{51}$. The rug over $0$, rug 50 and a rug over $1$ are enough, three rugs in all. If the mean customer brings a rug that reaches only a millionth part of the string, you keep rug number one million, and again you have three. The rug over $0$ takes away infinitely many worries at one stroke, and only the point $0$ could ask for it.

![Figure 4. The point 0 is back. The rug over it reaches to 1/50, rug 50 begins at 1/51, and three rugs cover the string.](figs/04-en.svg)

This is one cover, though, and the rule says "whatever". We need a reason that works for rugs that nobody has seen yet.

## Alice walks along the string

Let any open cover of the string $[0,1]$ lie there. Alice starts at $0$ with a green pencil. She colours a place green if the piece of string from $0$ to this place can be covered with finitely many of the rugs. The point $0$ is green, because one rug covers it, and this rug makes a first small piece green too. How far does the green go?

Suppose that it stops at some place $c$. This $c$ lies under a rug as well, and the rug reaches a little back to the left and a little on to the right. Back on the left the string is still green. Perhaps 17 rugs were enough to come there. Take the rug over $c$ as the eighteenth. Then $c$ is green, and so is a small piece on its right, if there is any string on its right. So the green did not stop at $c$ after all. The only place where it can stop is the end point $1$, and there the same step makes $1$ green. The whole string is covered by finitely many rugs.

![Figure 5. The green cannot stop at c. The rug over c joins the green piece and carries it past c.](figs/05-en.svg)

Nobody asked what the rugs looked like. This is the theorem of Heine and Borel: **a piece of the line with both its ends is compact.** Alice used two facts. The string has no gaps, so there is an exact place $c$ where the green would stop. And this place lies under a rug that reaches to its left. On $(0,1)$ her walk has no first point to stand on, and on the endless line it has no last one.

## Streets for people who have no ruler

A string on a table makes us think of lengths. The rule never mentions a length. It needs only the list of open sets, the **topology**. On the string the ruler makes this list. In a street of houses with the numbers $1,2,3$ and so on there is no ruler, and the shop may choose the list freely, as long as it keeps three rules. The empty rug and the rug over the whole street are in stock. Rugs of the list, however many, may be sewn together into one rug of the list. And what two rugs of the list both cover is a rug of the list as well.

| The street | The rugs in stock | Compact? | Why |
|---|---|---|---|
| Three houses | any list at all | yes | A rug covers each house or misses it. That makes at most $2\cdot2\cdot2=8$ different rugs, so no cover is infinite |
| Houses without end | each set of houses | no | Somebody brings one rug for each house, and nobody can do without his own |
| The same houses without end | the empty rug, and each rug that misses only finitely many houses | yes | A first rug that is not empty misses perhaps five houses, and five more rugs are enough |

![Figure 6. The same endless street with two stocks of rugs. Above, each house has a rug of its own. Below, one large rug misses only the houses 2, 5 and 6. Of the three other rugs, only the part over these houses is drawn.](figs/06-en.svg)

The second street and the third have the same houses. Only the list of open sets is different, and it decides whether the street can be packed.

## What the rugs leave bare

One can also tell the story from below, where the cold points are. What a rug leaves bare is called a **closed set**. A set is closed, then, if everything outside it makes an open set. A point that lies in several bare sets lies under none of their rugs.

Oliver's bare pieces go from the lost end to $\frac12$, to $\frac13$, to $\frac14$, each inside the one before. Any few of them have common points, namely those of the shortest one. All of them together have none on $(0,1)$, since each point is covered at some time. Give the point $0$ back, and it lies in every one of them.

This is no accident. Take closed sets in a compact world, and suppose that all of them together have no common point. Then each point lies outside at least one of them, so it lies under that one's rug, and the rugs cover the world. A few rugs are enough, because the world is compact. So those few closed sets have no common point either. Read this backwards: **if any finitely many of some closed sets in a compact world have a common point, then all of them have a common point.** This is what the rule is good for. If a search goes through closed pieces, each inside the one before and none of them empty, there is something to be found.

![Figure 7. The bare pieces, each inside the one before. With the point 0 they have one common point, and without it they have none.](figs/07-en.svg)

## The road so far

![Figure 8. From the rugs to the points that nobody loses.](figs/08-en.svg)

The suitcase holds infinitely many points, but it never has to deal with infinitely many rugs. Whatever rugs somebody lays over a world that goes in, a few of them do the work of all.

::: {.verse}
**The Rule above the Desk**

| You bring the rugs, I send them back,
|     And that is all I do.
| I never cut, I never sew,
|     I only keep a few.
|
| And if, whatever rugs you bring,
|     A few can do it all,
| Your world goes in with all its points,
|     However great or small.
|
| But if one pile of rugs is found
|     Where no few rugs suffice,
| Then take your world back home again.
|     I shall not try it twice.
:::

While Bernard wrote "string, with ends" into his list, loud whispering came from the reading room. Two readers wanted to be left in peace by each other, and each of them asked for an open set of his own. Can one always keep two points apart?

## The mathematical secret

> **Compact.** An open cover of a space $X$ is a collection of open sets whose union is $X$. The space $X$ is compact if each open cover of $X$ has a finite subcover, that is, if finitely many sets of the cover already have the union $X$.
>
> **Heine and Borel.** Each interval $[a,b]$ in $\mathbb R$ is compact. The spaces $(0,1)$ and $\mathbb R$ are not.
>
> **Finite and discrete.** A space with finitely many open sets is compact, so each finite space is compact. If each set is open, the space is compact exactly when it is finite.
>
> **Closed sets.** $X$ is compact exactly when this holds: if any finitely many sets of a family of closed sets have a common point, then the whole family has a common point.

The union is what the sets cover together. A subcover is made only by leaving sets out. To test a part of a larger space, you may use open sets of the larger space, because only what they cover of the part matters.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Open cover | Rugs that somebody else brings | Say something about a world in many small pieces |
| Finite subcover | The few rugs that Bernard keeps | Come to an end |
| Compact | It works for whatever cover | Treat an infinite world as if it were finite |
| $(0,1)$ is not compact | A thousand rugs and one bare millimetre | See that short is not enough |
| $[0,1]$ is compact | The green pencil goes past each stop | Have a first example that one can trust |
| Closed sets | Narrower and narrower, but never empty | Know that a point is there before one finds it |

## Think about it

1. A village has infinitely many houses, but its shop sells only four different rugs. Is the village compact?
2. The string without its ends is covered by the rugs from $\frac1{n+1}$ to $1$. Somebody keeps the rugs number 4, 17 and 60. Which piece is bare?
3. A string from $0$ to $1$ has both ends, but the point $\frac12$ is missing. Find rugs that show that it is not compact.

::: {.answers}
**Answers.** 1. Yes. Each cover uses at most four different rugs, so it is finite already. 2. Only rug 60 counts. The points up to $\frac1{61}$ are bare, and $\frac1{61}$ is one of them, because the edge of the rug does not belong to it. 3. Rug number $n$ takes all points that are more than $\frac1{n+1}$ away from $\frac12$. Each point of the string is at some distance from $\frac12$, so it lies under one of the rugs. But finitely many rugs leave a piece on each side of the hole bare. Alice's walk fails here too: the green would stop at a place that does not exist.
:::

## History notes

**The man who had forgotten why.** Maurice Fréchet brought the word "compact" into mathematics in 1906. It did not yet mean Bernard's rule. It said that infinitely many points of a set must come close to at least one limit point. Not everybody liked the word. Schoenflies would have preferred "without gaps" or "closable". At the end of his life Fréchet tried to explain where the word came from. He supposed that he had not wanted to call a thing compact if it was a solid core with a single thread going off to infinity. But he added that he had completely forgotten the reasons for his choice.

*Source: Jeff Miller and contributors, "Earliest Known Uses of Some of the Words of Mathematics (C)", MacTutor History of Mathematics Archive.*

**The theorem with too many fathers.** In his thesis of 1894 Émile Borel proved that infinitely many small intervals that cover a piece of a line can be replaced by finitely many of them. In 1895 Cousin carried this over to covers of every kind, and hardly anybody noticed. Eduard Heine had used a similar idea in 1872 for another theorem, and Schoenflies saw the likeness and joined the two names. But Dirichlet had proved Heine's theorem in his lectures already in 1852, and he had used covers more openly. These lectures were not printed until 1904.

*Source: Manya Raman-Sundström, "A pedagogical history of compactness", arXiv 1006.4131, 2014.*
