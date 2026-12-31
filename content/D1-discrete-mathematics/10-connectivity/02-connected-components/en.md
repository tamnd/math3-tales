---
title: What Hangs Together
form: 2
quote: "I visit nobody, and nobody visits me. We get on very well."
by: "The keeper of ferry stop J"
---

At the last ferry stop a man was pouring tea for himself, and he thanked himself for it. Then the bow of a rowing boat came out of the fog and knocked over his milk jug.

In the boat sat Brennisk, Alice and Oliver, and ten loaves of bread. Far out in the bay lie the ten ferry stops of the Archipelago, tiny islands with one keeper and one hut each. They have no names, only a letter on a post, from A to J, because the ferryman does not like to spell. On this morning the fog was so thick that the ferry stayed in the harbour, and ten keepers were waiting for their breakfast.

Brennisk did not wish to land ten times. Each landing in the fog costs paint, and at stop J it had just cost a milk jug. But some of the stops are joined by bridges, and over a bridge a loaf can walk by itself, more or less: one keeper brings it to the next. So the question of the morning was this. **How many times must the boat land, so that each keeper gets his bread?**

## Who can visit whom?

Brennisk had the list of the bridges in her notebook, and Oliver read it out. There were seven: A to B, B to C, C to D, D to A, E to F, F to G, and H to I. From stop J there was no bridge at all.

![Figure 1. The ten ferry stops and their seven bridges. No bridge touches J.](figs/01-en.svg)

The man at J did not think that this was a misfortune. Every Tuesday he sent himself a card and invited himself to tea, and he had never yet refused. This is a good place to begin, for he had understood the first rule of visits.

Let us say that one stop can be **reached** from another, if some walk over the bridges leads there. It need not be one single bridge. From A to C there is none, but by way of B one gets there with dry feet. Three things are then always true:

| Rule | Why | Example |
|---|---|---|
| Everyone reaches himself | The walk of length 0 is enough | J reaches J |
| If X reaches Y, then Y reaches X | One goes back over the same bridges | A to C, and C to A |
| If X reaches Y and Y reaches Z, then X reaches Z | One walk after the other | E to F, F to G, so E to G |

![Figure 2. The three rules of visits: to oneself, back again, and on by way of a third.](figs/02-en.svg)

Chapter 2 had a word for a connection with these three properties, and it also said what follows: all things fall into groups, and nobody stands in two of them. Here one can see why. Suppose that a keeper Y belonged to two groups. Then everyone in the first group could go to Y, and from Y on to everyone in the second. So the two groups were one group from the beginning, and somebody had only counted badly.

## The four groups

Oliver began with A and wrote down everyone who can be reached from there: A, B, C, D. The first name that was still missing was E, and with it came F and G. Then came H with I. And then J, alone, with the teapot.

| Group | Stops | Bridges | Loaves |
|---|---|---:|---:|
| 1 | A, B, C, D | 4 | 4 |
| 2 | E, F, G | 2 | 3 |
| 3 | H, I | 1 | 2 |
| 4 | J | 0 | 1 |

Such a group is called a **connected component**, or a component for short: a stop together with everything that can be reached from it. A stop without any bridge makes a component of its own. It is not outside the map. It gets its loaf like everybody else.

![Figure 3. Four components, so the boat lands four times. Within one component it does not matter where.](figs/03-en.svg)

So there must be four landings. Three are not enough, because then one group would have no landing, and into that group no bridge leads. If a map has only one component, it is called **connected**: it hangs together in one piece, and a single landing would do.

One warning about the word. In everyday speech "connected" sounds like "there is a wire from this to that". Here two stops are connected if any walk leads from one to the other, however long it is. A and C are in the same piece, although they have no common bridge.

## Brennisk builds everything once more

"Seven bridges," Oliver said, "for ten stops. Two more, and all would hang together." Brennisk said nothing. She took the pencil and built the bridges again on paper, one after the other, as they had been built long ago.

At the beginning there was no bridge, and each stop was a group by itself: ten groups. Then came the bridge from A to B. Two groups became one, and nine were left.

| New bridge | none | AB | BC | CD | DA | EF | FG | HI |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Groups | 10 | 9 | 8 | 7 | 7 | 6 | 5 | 4 |

At DA the number stands still. When this bridge was built, A and D were already in the same group, by way of B and C. The keepers were pleased with it, for it closes a ring and saves a detour. But it joined nobody who had not been joined before.

![Figure 4. The map after 0, 3, 4 and 7 bridges. The fourth bridge closes a ring, and the number of groups stays at seven.](figs/04-en.svg)

More cannot happen. A new bridge has two ends. Either both lie in the same group, and then the number of groups stays as it is. Or they lie in two groups, and then these two become one. **A new bridge lowers the number of groups by one or not at all.** Nobody has ever built a bridge that joins three groups at a stroke, although there have been plans.

From this one gets a number without looking at any map. Ten stops and seven bridges: from ten, one can come down by one at most seven times, so at least $10-7=3$ groups are left. Really there are four, because one of the seven went into the ring. With $n$ stops, $m$ bridges and $c$ groups:

$$c\ge n-m$$

If ten stops are to hang together in one piece, the number must come down from ten to one, and for this one needs at least nine bridges. "So with nine it works," said Oliver, and he looked at the two bridges that were missing.

"At least nine," said Brennisk, "is what the hungry man hears as nine." She drew a map with nine bridges, and put all of them between the first five stops.

![Figure 5. Ten stops and nine bridges, and still six groups. Among five stops there is room for ten bridges.](figs/05-en.svg)

Five stops sat there with bridges in all directions, and the other five had none. That makes six groups. Fewer than nine bridges are certainly too few. With nine it depends on where they stand. The formula can say "surely not", but never "surely".

## Nine voices in the fog

At noon the last loaf had been delivered, and on the way home they lost the way. All around was grey. Then a bell rang close by, and Brennisk knew where they were: among the Nine. There is no map of the Nine, because their keepers cannot agree on which side of the paper should be the top. Each island has a keeper, two islands have at most one bridge between them, and no bridge goes out to anywhere else. In the boat lay one last sack, with one newspaper that all nine keepers read in turn. Could she throw it to the first keeper that came along, and trust that it would go round?

She put her hands to her mouth and called into the fog: "How many bridges have you got?" From nine directions came nine answers:

$$4,\ 5,\ 4,\ 4,\ 6,\ 4,\ 4,\ 5,\ 4$$

Nobody said a name, and nobody said where his bridges lead. Oliver found that they had learned nothing from it, apart from who was hoarse. Alice thought for a while about the smallest of the numbers. Then she took the sack and threw it to the first post that she could see.

Here is the reason. Take any two of the nine islands, X and Y. If there is a bridge between them, one can go across. If there is none, then the bridges of X lead to at least four other islands, and the bridges of Y as well. Neither X nor Y is among these. So all these ends must lie on the seven islands that are left.

![Figure 6. X and Y have no bridge between them. Eight ends lie on seven islands, so one island gets two of them.](figs/06-en.svg)

$$4+4=8>7$$

Eight guests and seven chairs: by the pigeonhole principle of Chapter 4, two sit on one chair. It cannot be two guests of X, because his bridges go to different islands. So it is one of X and one of Y, and this island is a neighbour of both. From X one goes there, and from there to Y. **Any two of the nine islands are at most two bridges apart, whatever the map looks like.** The fog may stay as long as it likes.

With ten islands, the number four would no longer be enough. Two groups of five, in which everyone has a bridge to everyone else in his group, also shout "four" ten times, and the newspaper stays in one half.

![Figure 7. Ten islands with four bridges each, and two pieces. X has four neighbours, Y has four others.](figs/07-en.svg)

Here X and Y leave eight islands over, and eight guests fit on eight chairs. So the rule needs the exact number: with $n$ islands, each must have at least $\frac{n-1}2$ bridges, that is half of all the others.

| Islands | Others for X and Y to share | Needed from each | Why it is enough |
|---:|---:|---:|---|
| 5 | 3 | 2 | 2 + 2 is more than 3 |
| 9 | 7 | 4 | 4 + 4 is more than 7 |
| 10 | 8 | 5 | 5 + 5 is more than 8 |

Whoever says less may still live on a map in one piece. The four stops of the first group have only two bridges each, and so do the islands of a long ring. The rule promises something to those who fulfil it, and about the others it is silent.

## The road so far

![Figure 8. From one visit to the number of landings, and two ways to learn something without the map.](figs/08-en.svg)

Alice wrote her poem with a wet pencil, while Brennisk listened for the bell of Lamp Isle:

::: {.verse}
**Through the Fog**

| The fog has taken every door,
|     And every bridge and tree.
| Nine voices call, each "four" or more:
|     That is enough for me.
|
| Perhaps a bridge joins you and me.
|     Then all is well. If not,
| Count up our neighbours, and you'll see
|     How little room we've got.
|
| You have your four, and I have mine.
|     If none belonged to two,
| We would be ten. But we are nine,
|     So one knows me and you.
:::

In the evening the fog lifted. On the bridge to Fish Isle stood Professor Abel with his fishing rod. He had been there all day, and he had caught nothing at all. By the next morning all the islands were talking about it. Which island hears such a thing first, and which one last?

## The mathematical secret

> Let $G$ be a graph with $n$ vertices and $m$ edges. A vertex $v$ can be **reached** from $u$ if there is a walk from $u$ to $v$. Each vertex reaches itself, the way back is always possible, and two walks can be joined to one.
>
> A **connected component** consists of a vertex and all vertices that can be reached from it. Each vertex lies in exactly one component. $G$ is **connected** if it has exactly one component.
>
> A new edge lowers the number $c$ of components by $1$ or by $0$. So
>
> $$c\ge n-m,$$
>
> and a connected graph has at least $n-1$ edges.
>
> **If each vertex has at least $\frac{n-1}2$ neighbours, then $G$ is connected**, and any two vertices are at most two edges apart.

How to read the signs: $n$ counts the islands, $m$ the bridges and $c$ the groups. The sign $\ge$ means "at least". The last sentence is about simple graphs, as in Chapter 9: between two vertices there is at most one edge, and no edge leads from a vertex to itself. In the first formula more edges do no harm, for each of them still lowers $c$ by at most $1$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| To reach | A loaf walks from keeper to keeper | To ask who can get to whom |
| Component | One landing for each group | To cut a problem into separate pieces |
| Connected | One landing is enough | To know that nobody is left out |
| $c\ge n-m$ | From ten down, one step for each bridge | To see that there are too few bridges |
| The wasted bridge | The ring A, B, C, D | Enough bridges can still be too few |
| Half of the others | Eight guests, seven chairs | To be sure without a map |

## Think about it

1. A bay has $12$ stops and $8$ bridges. What is the smallest number of landings that is possible? Can there be more?
2. Six islands each shout "two". Can Alice throw the newspaper to any of them?
3. How many new bridges does Brennisk need, so that the ten ferry stops hang together? Name some.

::: {.answers}
**Answers.** 1. At least $12-8=4$. There can be more, if some of the bridges close rings. 2. No. The six can be two rings of three islands, and then the paper stays in one ring. Half of the other five would be two and a half, so each would have to shout at least "three". 3. Three. There are four groups, and each new bridge lowers the number by at most one. For example D to E, G to H and I to J.
:::

## History notes

**Pieces of a map on a machine.** Konrad Zuse was one of the pioneers of computing, and he put his first computer together from metal strips and rods in the living room of his parents. In 1945 he wrote a thesis about a language in which one can give orders to a computer. Its first complete example of a program counts the components of a graph and gives each vertex the number of its component. He shows each step on a graph in several pieces with eight vertices, so it is the work of Oliver at the ferry stops, with two stops fewer. He could not hand in the thesis when the state fell apart at the end of the war, and his language was not published before 1972. The way in which his program goes from vertex to vertex is the subject of the next tale.

*Source: J. Erickson, "Algorithms", Chapter 8, historical note on breadth-first search.*
