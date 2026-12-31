---
title: A Walk with Detours
form: 2
quote: "I took the short way home. I took some other ways as well."
by: "A postman, four hours late"
---

The cat came home with a bill round his neck. He sat down on the doorstep of the lamp keeper's house, looked at nobody, and began to wash the ear that he always washes when something is his fault.

Professor Abel had rented this house for a week, for himself, for Alice and Oliver, and for the cat. At the end of the week the sea would go out further than on any other day of the year, and he wished to see what lay underneath. The house stood on Lamp Isle, in the Archipelago of Bridges. There the islands are so small that a person can own one and still complain about the lack of space, and one goes from island to island over wooden bridges. In this place even a cat pays.

Behind the cat came Brennisk, the bridge master, with a hammer in her belt. She did not step onto the doorstep at once. First she knocked on it, listened, and found it sound. She knocks on each plank before she trusts it, and stone is no exception.

The bill said fifteen herrings. It asked one herring for each bridge that Euclid had crossed since the morning, when he left Boat Isle.

## Fifteen names on a strip

At the end of each bridge in the Archipelago sits a keeper with a stamp. Euclid wore a strip of paper on his collar, and on each island the keeper had stamped the name of the island on it, one name below the other.

![Figure 1. The strip from the collar of the cat, read from left to right in two rows. It has fifteen names.](figs/01-en.svg)

Such a list is called a **walk**, if between each name and the next one there is a bridge. A walk may do what it likes. It may turn round in the middle of a street, cross the same bridge four times, and pass the fish market three times, which was the case here.

Alice counted the names with her finger. Then she counted the spaces between the names, and there she stopped. "Fifteen names," she said, "but only fourteen bridges."

A fence with fifteen posts has fourteen gaps. The first name on the strip costs nothing, because the cat was there already. So the **length** of a walk is the number of its bridges, and it is one less than the number of names. Brennisk took one herring off the bill without a word. She had been wrong in this way for years, and she was working out how many herrings she owed to how many cats.

Fourteen herrings are still a lot for one supper. But the law of the bridges has a kind paragraph: *A cat pays only for the bridges that he needed. If somebody can show, from the strip, a way home that comes to no island twice, then that way is the bill.*

"For that we need the map," said Oliver, who had gone to the hook in the hall and found it empty. The map was at the painter's, where it was getting new blue for the sea. And without a map, he said, nobody could know which islands have a bridge between them.

Alice asked for the scissors.

## The scissors

Fish Isle stood on the strip three times. Alice cut the strip behind the first *Fish* and behind the last *Fish*, let the part between them drop to the floor, and glued the two ends together.

![Figure 2. The part between two equal names is cut out. Behind Fish comes Kite, both before and after the cut.](figs/02-en.svg)

Now it said: Boat, Net, Fish, Kite, Moss, Goat, Mill, Lamp. These are eight names and seven bridges, and no island is there twice.

But is it a way? Oliver looked for the trick. A strip that has been cut and glued could easily say that there is a bridge where there is only water. He checked each pair of neighbours. *Boat, Net* stood on the old strip in the same way. So did *Net, Fish*. The only new place is the seam, and there *Kite* follows on *Fish*. On the old strip *Kite* also followed on *Fish*, namely on the third one.

**The scissors cut between two equal names, so each pair of neighbours on the new strip was already a pair of neighbours on the old one.** Euclid himself has tested each bridge that is left. Nobody needs the map.

It works with every strip. As long as some name stands there twice, cut behind the first of the two and behind the second, and take out that part. Each cut takes away at least one name, and a strip cannot become shorter for ever, so the cutting ends. It ends when no name stands there twice. The first and the last island are still the same as before.

## Oliver cuts in another order

Oliver wanted to do it himself. He made a second copy of the strip and began further to the right, with the two *Kite*. The piece *Fish, Salt, Fish, Kite* fell down. Then he found *Bell* twice, and *Shell, Bell* fell down too.

![Figure 3. Oliver's two cuts, from top to bottom. The grey parts fall down. Under his strip stands Alice's strip: both begin at Boat, end at Lamp, and have no name twice.](figs/03-en.svg)

| Who | First cut | Second cut | What is left | Bridges |
|---|---|---|---|---:|
| Alice | from *Fish* to the last *Fish* | not needed | Boat, Net, Fish, Kite, Moss, Goat, Mill, Lamp | 7 |
| Oliver | from *Kite* to *Kite* | from *Bell* to *Bell* | Boat, Net, Fish, Bell, Kite, Moss, Goat, Mill, Lamp | 8 |

Alice had seven and Oliver had eight, and neither had made a mistake. The scissors promise a way without a repeated island. They do not promise the same way to everybody.

In the evening the painter brought back the map, and it had something to say as well.

![Figure 4. The inner islands: eleven islands and thirteen bridges. The thick line is Alice's strip. The dashed bridge would have saved two more herrings.](figs/04-en.svg)

From Moss Isle there is a bridge straight to Lamp Isle. Over that one Euclid could have been at home after five bridges. He never set a paw on it, so it did not stand on his strip, and scissors can only leave out. For the *shortest* way one needs something else, and that will take us until tale 10.3.

Brennisk accepted the seven. She knocked on the strip and wrote the bill again.

A map like this is a **graph**, as in Chapter 9: dots and lines, where only one thing counts, namely which dots have a line between them.

## Four words

The people of the Archipelago have four words for what we would call "going somewhere". In everyday life a path is something with gravel on it. Here each word has a condition.

![Figure 5. A walk, a trail, a path and a cycle on the left part of the map. The small numbers give the order of the bridges.](figs/05-en.svg)

| Word | What is forbidden | Example | Bridges |
|---|---|---|---:|
| walk | nothing | Net, Fish, Salt, Fish | 3 |
| trail | the same bridge twice | Boat, Net, Fish, Bell, Kite, Fish, Salt | 6 |
| path | the same island twice | Boat, Net, Fish, Bell | 3 |
| cycle, with at least three bridges | the same island twice, except that the end is the beginning | Fish, Bell, Kite, Fish | 3 |

In the walk of the first line the bridge between Fish and Salt is used twice. The trail uses no bridge twice, although it comes to Fish Isle twice: that is allowed, because it arrives and leaves over four different bridges.

A path is always a trail too. For whoever crosses a bridge a second time comes to at least one of its ends a second time: in *Fish, Salt, Fish* that end is Fish. So if one forbids the second visit to an island, one has also forbidden the second crossing of a bridge.

And how about standing still? A walk may have length $0$. The strip then has one single name, and the bill is nothing. Euclid is a master of this kind.

## The pieces on the floor

Under the table lay the piece that Alice had cut out. Professor Abel picked it up, because he does not like it when something true lies on the floor. It had seven names. He wrote the first *Fish* in front of them again, for from there the cat had set out.

Now it said *Fish, Bell, Shell, Bell, Kite, Fish, Salt, Fish*. A walk that begins and ends on the same island is called **closed**. Its first and last names are always equal, and between those two one does not cut. But here other names are there twice as well, so one can go on, until no piece can be cut any more.

![Figure 6. The fourteen steps of the cat: seven on the way home, a cycle of three, and two times there and back over one bridge.](figs/06-en.svg)

$$14=7+3+2+2$$

A piece of length $2$, such as *Fish, Salt, Fish*, means there and back over one bridge, and it is not called a cycle. A **cycle** has at least three bridges, and the piece *Fish, Bell, Kite, Fish* is one. In the Archipelago people also call it a **ring**, and so shall we: a ring and a cycle are the same thing.

Now the professor asked for an example, as he always does. Last Sunday Euclid had made a closed walk of seven bridges. The strip was lost, and only the number was still known. Must there be a cycle in it?

Oliver said that nobody can know what a cat did on Sunday. But Alice thought of the pieces. If you cut a closed walk between two equal names, both parts are closed walks, and their lengths add up to the old length. An odd number is never the sum of two even ones. So one of the two parts is odd again. Keep that one, throw the other away, and go on. The strip gets shorter each time, so this ends. What is left at the end is odd and repeats only its first island. It cannot have length $1$, because no bridge leads from an island to itself. So it has at least three bridges, and it is a cycle.

**Each closed walk of odd length contains a cycle of odd length.** (When the strip of Sunday was found behind the stove, it said *Fish, Net, Fish, Bell, Kite, Fish, Salt, Fish*, that is $2+3+2$.) An even number promises nothing of the kind: there and back is $2$, and there is no cycle in it. Remember the sentence in bold: we shall need it in tale 10.7, when some bridges are painted.

## The road so far

![Figure 7. From the strip to the path, and what falls to the floor.](figs/07-en.svg)

While the glue dried, Alice wrote on the back of the bill:

::: {.verse}
**The Strip**

| He passed the market once for fish,
|     And once to have a look,
| And once because a cat may wish
|     To check the way he took.
|
| Then snip, between the same two names,
|     And glue the ends up tight:
| A shorter way, and all it claims
|     He walked, so it is right.
|
| When no two names are left the same,
|     The scissors' work is done.
| He still goes home the way he came,
|     But no place twice, not one.
:::

Euclid ate the first of the seven herrings himself, under the table, so the bill was never paid in full.

In the night a fog came up from the sea. Alice opened the window and could not even see the first bridge. The scissors had turned a long way into a good one. But what if there is no way at all?

## The mathematical secret

> Let $G$ be a graph. A **walk** of length $k$ from $u$ to $v$ is a list $v_0,v_1,\dots,v_k$ of vertices with $v_0=u$ and $v_k=v$ in which each vertex is joined to the next one by an edge. It is **closed** if $v_0=v_k$.
>
> A **trail** is a walk that uses no edge twice. A **path** is a walk in which all vertices are different. Each path is a trail.
>
> A **cycle** is a closed walk of length at least $3$ in which only the first vertex comes twice, at the start and at the end.
>
> **Each walk from $u$ to $v$ contains a path from $u$ to $v$.** If $v_i=v_j$ with $i<j$, leave out $v_{i+1},\dots,v_j$, and repeat this until all vertices are different.
>
> **Each closed walk of odd length contains a cycle of odd length.**

How to read the signs: the vertices are the islands and the edges are the bridges. The small number at $v_i$ is the place on the strip, and the counting begins with $0$. So a walk of length $k$ has $k+1$ places, from $v_0$ to $v_k$. "$v_i=v_j$" says that the same island stands at two places. "Contains" means that the path or the cycle uses only edges of the walk.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Walk | The strip on the collar | To write down any way at all |
| Length | A fence: count the gaps | To compare ways by their bridges |
| Trail | No bridge twice | To walk over things once (10.5) |
| Path | No island twice | A way without detours |
| Cutting | Scissors between two *Fish* | To turn a walk into a path without a map |
| Cycle, or ring | Fish, Bell, Kite, Fish | To find ways round (10.4) |
| Odd closed walk | 7 = 2 + 3 + 2 | It hides an odd cycle (10.7) |

## Think about it

1. A strip says *Salt, Boat, Net, Fish, Salt, Boat*. What is its length? Is it a trail? What do the scissors leave?
2. The map has eleven islands. Why can no path on it, whatever one tries, have more than ten bridges?
3. A closed walk was cut until nothing more could be cut, and on the floor lay pieces with $2$, $2$ and $3$ bridges. How long was the walk? Which of the pieces is certainly a cycle?

::: {.answers}
**Answers.** 1. Six names, so its length is $5$. It is no trail, because the bridge between Salt and Boat is used twice. If you cut between the two *Salt*, or between the two *Boat*, then *Salt, Boat* is left, one bridge. 2. On a path all names are different, so there are at most eleven names, and between them at most ten bridges. 3. Its length was $2+2+3=7$, because each cut only shares out the bridges. The piece with three bridges is a cycle: it is closed, it cannot be cut any more, and it has three bridges. A piece with two is only there and back.
:::

## History notes

**A way through the hedge.** W. W. Rouse Ball writes about mazes in his *Mathematical Recreations and Essays*. The first edition, of 1892, still had the title *Mathematical Recreations and Problems of Past and Present Times*. The walks of a maze are lines for him, and the places where they meet are dots. However tangled a maze may be, he says, there is always a route from the entrance to the centre on which we need not retrace our steps, though such a route takes us through only a part of the maze. He adds that without a plan one cannot tell this route beforehand. The strip of the cat says the same in other words: whoever has arrived, by whatever detours, can afterwards cut out a way without any. To arrive in the first place, he needs a rule, and we shall meet one in tale 10.4.

*Source: W. W. Rouse Ball, "Mathematical Recreations and Essays", section "Mazes", Project Gutenberg; the title of 1892 is in the catalogue of the Open Library.*
