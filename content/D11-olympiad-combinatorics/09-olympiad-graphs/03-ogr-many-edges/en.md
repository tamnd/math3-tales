---
title: The Tenth Rope
form: 2
quote: "I have been between a rock and a hard place. It was quiet there, and one could leave."
by: "Magnus, rubbing both elbows"
---

The carpenter did not want anybody to fall into a triangle. He had seen it once. If three posts are joined by three ropes, each to each, and a heavy person falls in, the first rope throws him into the second, the second into the third, and the third into the first. Magnus had been so kind as to test it again. He came out after the soup.

Now there was to be a new ring with six posts, and the carpenter was paid by the rope. So he wanted as many ropes as possible, and these were his rules:

- A rope joins two posts, and two posts have at most one rope between them.
- There must be no three posts of which each two are joined. That would be a triangle.
- Ropes may cross in the air. What forms between them without a post at each corner is no triangle for him, as they slide apart there.

How many ropes can he use?

![Figure 1. Left the old ring with the man in it, right the same ring as posts and ropes. Posts 1, 2 and 3 form a triangle.](figs/01-en.svg)

The net on the right leaves out how high the posts are, how long the ropes are and who is lying between them. It keeps which two posts are joined, and the rule speaks only of that. Six dots on a sheet of paper and a pencil are enough to try it. Ten minutes are not too long for it.

## Full is not the same as most

Oliver began with post 1 and joined it to all the others. That made five ropes. Then he looked for a place for the sixth. Each two other posts are joined to post 1 already, so a rope between them would close a triangle. The net was full. Nothing more could be added, and he had tried it with every pair. So he bet the washing-up on five.

All that he said about his net was true. But Alice had drawn another one: a loop of five posts, and the sixth post joined to two posts of the loop that are not neighbours. It has seven ropes, and it is full too. So "full" says only that *this* net cannot grow any further. It says nothing about a net that began in another way. Whoever adds ropes as long as one fits comes to an end, and the end depends on the beginning.

![Figure 2. Two full nets. To the left one cannot add a sixth rope, to the right no eighth, without a triangle.](figs/02-en.svg)

And what about more than seven? Trying goes on for a long time, because there are 15 pairs of posts, and each has a rope or has none. One needs a reason why there cannot be too many.

## The two ends of one rope

Look for triangles and you must watch three posts at a time. Alice watched only two, the two ends of one rope. Let the rope go from $u$ to $v$. If there were a post that is a neighbour of both, then this post, $u$ and $v$ would be a triangle. So in a net without triangles the neighbours of $u$ and the neighbours of $v$ are all different posts.

But there are only six posts to choose from. Count at each end, and the two numbers together are at most six. ($u$ itself is counted at the end $v$, and $v$ at the end $u$.) With the **degree**, the number of ropes at a post, this is a short line:

$$\deg u+\deg v\le 6.$$

Take numbers. If one end has 3 ropes and the other has 4, one needs seven places and has six. So one post has been counted twice, and it closes a triangle.

![Figure 3. The ends of one rope. Left 3 and 3: everybody has a place. Right 3 and 4: one post is counted twice, and a triangle is there.](figs/03-en.svg)

Now let the carpenter have any net without triangles. Take one of its ropes and carry its two posts away, with all ropes that hang on them. How many ropes go away? At most $6-1=5$, because the rope between the two was counted at both ends. Four posts stay, and what is left of the net has no triangle either. So do the same again with one of its ropes. Now there are only four posts, so the two ends have at most 4 together, and at most 3 ropes go away. Two posts stay, with at most one rope. And if no rope is left before the end, the total is only smaller.

$$5+3+1=9$$

![Figure 4. Two posts at a time are carried away: first at most 5 ropes, then at most 3, then at most 1.](figs/04-en.svg)

So there are never more than nine ropes, whatever net one begins with. This is the one half of the answer. For the other half one must show nine ropes. The three steps tell how: nothing may be wasted, so at each rope both ends together must use all six places. Put three posts on one side and three on the other, and join each post to all three across. That is $3\cdot3=9$. A triangle would need two posts of the same side that are joined, and there are none.

::: {.verse}
**The Man in the Triangle**

| He leaned on one, it threw him back,
|     The second threw him too.
| The third one answered with a smack,
|     And round again he flew.
|
| "One rope," he said, "is good to lean,
|     With two I still get out.
| But three, with nobody between,
|     Just pass a man about."
:::

It works like this for each number $n$ of posts. One takes two posts away at a time, and the steps are $n-1$, $n-3$ and so on. The best net puts one half of the posts against the other. If $n$ is odd, one side has one post more.

| Posts | The steps | Most ropes | Best net |
|:-:|---|:-:|:-:|
| 4 | $3+1$ | 4 | 2 against 2 |
| 5 | $4+2$ | 6 | 2 against 3 |
| 6 | $5+3+1$ | 9 | 3 against 3 |
| 7 | $6+4+2$ | 12 | 3 against 4 |
| 8 | $7+5+3+1$ | 16 | 4 against 4 |

Look at the row for 8 posts. There are four steps, and $7+1$ and $5+3$ both make 8. So a step is 4 on the average, and the sum is $4\cdot4$. For each even $n$ there are $\frac n2$ steps, they are $\frac n2$ on the average, and the sum is $\frac n2\cdot\frac n2=\frac{n^2}4$. For an odd $n$ the last step is 2, and one post is left alone. Then the sum is $\frac{n^2-1}4$, and this is $\frac{n^2}4$ rounded down.

## One rope too many

The carpenter tied his nine ropes, three posts against three. In his bag there was a tenth. He was sorry for it, and asked what could happen with one small triangle.

Posts 1, 2 and 3 stood on one side and 4, 5 and 6 on the other. All pairs across were taken, so the tenth rope had to join two posts of the same side. He tied it between 1 and 2. But post 4 was a neighbour of both, and post 5, and post 6. So the net got three triangles at once. Magnus, who had leaned on the new rope to try it, went through all three.

![Figure 5. Left the net with the tenth rope from 1 to 2. Right its three triangles, drawn one at a time: 1, 2, 4 and 1, 2, 5 and 1, 2, 6.](figs/05-en.svg)

Is this only bad luck with this one net? With ten ropes one could begin in some other way. Oliver bet that a clever person gets by with a single triangle. The count at the two ends can answer this too, if one does it for every rope and adds. At a rope whose ends have together 7 ropes, at least one neighbour is counted twice. If they have 8, at least two are, and so on. There are at least as many common neighbours as the sum goes beyond six. In the carpenter's net it looks like this:

| Ropes | Ropes at the two ends | Beyond six | Common neighbours |
|---|:-:|:-:|:-:|
| 1 to 2 | $4+4=8$ | 2 | 3 |
| six ropes from 1 or 2 to 4, 5 or 6 | $4+3=7$ | 1 for each | 1 for each |
| three ropes from 3 to 4, 5 or 6 | $3+3=6$ | 0 | 0 |
| all together | | $2+6=8$ | $3+6=9$ |

Each common neighbour is a triangle on this rope. Each triangle has three ropes, so the last column counts it three times: $9=3\cdot3$ triangles.

And now any net with ten ropes. Do the same for each rope: add the numbers at its two ends. Then add the ten results. What do we get? A post with $d$ ropes brings its number $d$ once for each of its ropes, so it brings $d\cdot d$ in all. The ten ropes have 20 ends, and these are shared among six posts. The squares add up to the least if the ends are shared as equally as possible: if one post has two or more ropes than another, move one end over, and the sum of the squares gets smaller. (Here one thinks of the numbers only. From 5 and 3 to 4 and 4 the sum goes from $25+9=34$ to $16+16=32$.) The most equal way is 4, 4, 3, 3, 3, 3, and this gives

$$16+16+9+9+9+9=68.$$

Ten times six is 60. So in each net with ten ropes the third column of such a table adds up to at least $68-60=8$. (A rope whose ends have only 5 together enters it with $-1$. This does no harm: it has at least 0 common neighbours, and 0 is more than $-1$.) So the last column adds up to at least 8 as well. It counts each triangle three times. Two triangles would make only 6, so there are at least 3. Oliver looked for a hole in it until the water was hot.

## When the count is silent

One can use this when something has many joined pairs and the question is about three that are all joined to each other. Do not look for the three. Take one joined pair and add the neighbours at both ends. If there are more than there are places, a triangle is there.

If one knows only that there are nine ropes, the count is silent. With 3 ropes at each post the squares make $6\cdot9=54$, and nine times six is 54 as well. Nothing is left over, and both can happen. Three against three has no triangle. But one can also take two triangles and join them by three ropes. That makes nine ropes too, three at each post, and two triangles. So one has to look at the net. If one rope has 4 ropes at one end and 3 at the other, the count speaks again.

![Figure 6. Nine ropes and three at each post, twice. Left there is no triangle, right there are two.](figs/06-en.svg)

## The road so far

![Figure 7. From a full net to the tenth rope.](figs/07-en.svg)

The carpenter wrote it on a board and screwed it to post 1.

::: {.verse}
**Three Against Three**

| Three posts stand here, three posts stand there,
|     And no one ties his own.
| Nine ropes go over through the air
|     And leave each side alone.
|
| The tenth ties two in the same row.
|     Across from them stand three.
| Each has a triangle to show,
|     And none of them goes free.
:::

Magnus was given a chair and the tenth rope to sit on. The carpenter packed up and left behind a box of wooden tags with the numbers 1, 2, 3 and so on. Each rope of a ring has to carry a number, so that one can order a new one when it is worn out. Oliver had hung up the first tags when the carpenter looked back through the door. There was a rule about that too, he said. At each post the numbers must fit together. How can numbers on ropes fit together badly?

## The mathematical secret

> **Without a triangle:** if a graph with $n$ vertices has no triangle, then $\deg u+\deg v\le n$ for each edge from $u$ to $v$.
>
> **Mantel's theorem:** a graph with $n$ vertices and no triangle has at most $\frac{n^2}4$ edges, rounded down. One half against the other half reaches this number.
>
> **Reason:** take the two ends of an edge away, and at most $n-1$ edges go with them. Then $n-2$ vertices are left, and one goes on in the same way.
>
> **More edges:** with $m$ edges there are at least $\dfrac{m(4m-n^2)}{3n}$ triangles. If $m\le\frac{n^2}4$, this number is zero or less and says nothing.

Here $\deg u$ is the number of ropes at $u$. The last line is the count of the tale with letters. The average degree is $a=\frac{2m}n$, and it need not be a whole number. If one adds $(d-a)^2$ for all degrees $d$, the result is not negative, and it is the sum of the squares $d^2$ less $n\cdot a^2$. So the sum of the squares is at least $n\cdot a^2=\frac{4m^2}n$. From this one takes $n$ for each of the $m$ edges, and divides by 3. For $n=6$ and $m=10$ it gives $\frac{10\cdot4}{18}\approx2.2$, so at least 3.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Full is not most | The star with five ropes | Not to trust a net because nothing more fits |
| Two ends of one rope | Seven ends for six places | Find a triangle without looking for it |
| Carry two posts away | $5+3+1$ | Show that nine is the most |
| Half against half | Three posts here, three there | Show that nine is possible |
| Add over all ropes | $d$ ropes bring $d\cdot d$ | Count triangles in every net |
| The count is silent | Two triangles with three ropes between | Know when one must look |

## Think about it

1. The two ends of a rope have at most 6 neighbours together. Why do only 5 ropes go away with them, and not 6?
2. Five posts can have 6 ropes without a triangle. Is there a full net with five posts and only 5 ropes?
3. Ten people are at a party, and 26 pairs of them know each other. What can you say without asking anybody?

::: {.answers}
**Answers.** 1. The rope between the two ends is counted at both of them. So the number of different ropes is one less. 2. Yes, the loop of five. If one joins two posts of it that are not neighbours yet, they have a common neighbour, and a triangle is closed. Another full net is the star with only 4 ropes. 3. Without a triangle there are at most $\frac{100}4=25$ pairs. So there are three people who all know each other. The last formula even gives $\frac{26\cdot4}{30}\approx3.5$, so there are at least 4 such groups of three.
:::

## History notes

**Thinking while pulling wires.** In 1907 W. Mantel printed the question of this tale as problem 28 of a Dutch collection. From 1940 on, the Hungarian mathematician Paul Turán was in and out of forced labour camps, where he had to pull electric wires on poles. He had no books there and wrote his results on scraps of paper. Later he told a friend that he had got his best ideas while pulling wires, because then he could be alone and nobody noticed that he was thinking. One of these ideas was extremal graph theory. It asks, for example, how many edges a graph can have if something in it is forbidden. He was freed in 1944. His two brothers and his sister died during the war.

*Source: J. J. O'Connor and E. F. Robertson, "Paul Turán", MacTutor; E. W. Weisstein, "Mantel's Theorem", MathWorld.*
