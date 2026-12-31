---
title: Two Kinds of Landings
form: 2
quote: "I have a red end and a white end, and nobody ever asks about the middle."
by: "A bridge"
---

Edmund & Sons, who sell everything and therefore bridges too, had wanted to be helpful. So that no workman should put up a bridge the wrong way round, each of the eleven new bridges had been given a red end with a hook and a white end with an eye. A hook holds only on a red landing and an eye only on a white one, so from here on it is enough to speak of the colours. With the wrong end there is a loud splash.

The new quarter has nine islands, and each has one landing for all its bridges. The islands are named after the signs on the houses: Anchor, Barrel, Candle, Drum, Egg, Fork, Goose, Hat and Ink. For each landing there is one coat of paint. The places for the bridges had been marked with ropes long ago. So the only question was what gets red and what gets white.

![Figure 1. Above: a bridge fits if one landing is red and the other white. Below: the new quarter. The ropes show the places of the eleven bridges.](figs/01-en.svg)

It was the last day of the week, and Brennisk had two pots of paint, a boat, and no wish to swim. She gave the red pot to Alice and the white one to Oliver. Both asked for a plan. "Begin somewhere," said Brennisk.

## Only the first pot is free

Alice painted the landing of Anchor red. After that there was nothing more to decide. Two bridges are to lead from Anchor, to Barrel and to Candle, and each has its red end at Anchor. So a white end arrives at Barrel and at Candle, and Oliver had to paint both of them white. From these two, bridges lead to Drum, Egg and Fork: red. Then Goose and Hat: white. Last came Ink: red.

They had gone out from Anchor in waves, like the news of the fish in tale 10.3. The number of a wave is the distance from Anchor, that is, the smallest number of bridges on the way.

| Distance from Anchor | Islands | Colour |
|---:|---|---|
| 0 | Anchor | red |
| 1 | Barrel, Candle | white |
| 2 | Drum, Egg, Fork | red |
| 3 | Goose, Hat | white |
| 4 | Ink | red |

**An even distance means red, an odd distance white.**

![Figure 2. The nine landings with the distance from Anchor. The red landings are the dark ones. Ten bridges lie in their places.](figs/02-en.svg)

Then the bridges were hung in. The first ten went in as if they had always been there. The eleventh, between Goose and Hat, hung on its ropes above the water with one red and one white end, and below it were two white landings.

## Oliver paints again

"That's quickly done," said Oliver, and changed pots. He painted Goose red. Now the eleventh bridge fitted. But the bridges from Goose to Drum and to Fork fell into the water, for there it was now red against red. So he made Drum and Fork white. Then Barrel and Candle no longer fitted, so they became red. Then Anchor and Egg had to change, then Hat because of Egg, and at last Ink. After an hour he was back at the eleventh bridge, with paint up to the elbows, and below it were two red landings.

![Figure 3. The change runs from Goose through the ten bridges. The numbers show the order. At last it reaches Hat, and the bad bridge is bad again.](figs/03-en.svg)

All nine landings had changed their colour, and nothing had been won. Whoever knows the colour of one landing knows the colours of the neighbours, and their neighbours, and so on over the ten bridges to every island. So for a quarter in one piece there are only **two paintings**: the one that begins with red, and the same one with all colours changed. In both of them Goose and Hat are alike.

If the map is in several pieces, one chooses anew in each piece. The ferry stops of tale 10.2 lie in four pieces, and each piece can be painted. Their only ring, A, B, C and D, has four bridges, and there the colours go by turns. So there are $2\cdot2\cdot2\cdot2=16$ paintings.

The cat had crossed the wet landings meanwhile. He had two red paws and two white ones, and was the only one in the quarter who would have fitted everywhere.

## Two threads back

Oliver thought that he had painted badly. Alice did not think so, but "it does not work" is not a reason. She went to the bad bridge, and asked at both ends in turn: from where did the paint come to you?

| | From Goose | From Hat |
|---|---|---|
| distance 3 | Goose | Hat |
| distance 2 | Drum | Egg |
| distance 1 | **Barrel** | **Barrel** |

At Goose the paint had come from Drum and also from Fork, and at Egg from Barrel and also from Candle. Alice was free to choose. She only had to stop where the two threads met for the first time. With her choice this was at Barrel. Each thread has two bridges, and with the bad bridge they close a ring:

*Barrel, Drum, Goose, Hat, Egg, Barrel.*

That is $2+2+1=5$ bridges. Now walk around this ring with the colours of Figure 2. Each bridge that fits leads from red to white or from white to red. So at each step the colour changes: Goose is white, then Drum is red, Barrel white, Egg red, Hat white, and Goose would have to be red. But Goose is white. If one begins with red, the same happens with the colours exchanged. After two bridges one is back at the first colour, after four as well, but after five one is not.

![Figure 4. The ring of five bridges. The colours are those of Figure 2. They change by turns, and at Goose they do not meet.](figs/04-en.svg)

So it is not the fault of the painter. **Around a ring with an odd number of bridges, two colours never fit.** It does not matter what else is on the map. More islands and more bridges take away none of the five.

## Is there always such a ring?

Edmund & Sons will deliver again. Brennisk wanted to know if on another map something quite different could go wrong, a trouble without any ring.

It cannot, and one sees why at the bad bridge itself. Let any map in one piece be painted by even and odd distance. The bridges that fit are no trouble. If one does not fit, its two ends have the same colour, so both distances are even or both are odd. But the two ends of a bridge can never be more than one apart in their distance: whoever is at one end needs only one more bridge to the other. Two numbers that are both even or both odd, and at most one apart, are equal.

So a bad bridge always joins two islands *at the same distance*, like Goose and Hat. From both ends one goes back, step by step, each time one wave nearer to the start. The two threads are equally long at each moment, and at the latest at the start they meet. One stops where they meet for the first time. If each has $k$ bridges there, the ring has

$$k+k+1=2k+1$$

bridges, and that is an odd number.

![Figure 5. A bad bridge joins two islands at the same distance. The two threads are equally long until they meet.](figs/05-en.svg)

| Where the bridge lies | How many here | Colours |
|---|---:|---|
| between distance 0 and 1 | 2 | fit |
| between distance 1 and 2 | 4 | fit |
| between distance 2 and 3 | 3 | fit |
| between distance 3 and 4 | 1 | fit |
| between equal distances | 1 | **do not fit** |

A map that can be painted so that every bridge fits is called **bipartite**, which means "in two parts": the red landings are one part, the white ones the other, and every bridge leads from one part to the other. If there is no ring with an odd number of bridges, the map is bipartite, and the painting by distance fits. If there is such a ring, no painting fits. So one always has something to show, the paint or the ring. The same test helps a host who has two tables and wants no two guests at one table who have quarrelled. Guests are islands then, and quarrels are bridges.

Yesterday Alice had to search for a round trip. Here one walk through the waves decides everything.

Only one thing one must not do. Oliver went once round Anchor, Barrel, Egg and Candle, four bridges, and called out that all was well. For this ring it was. **One even ring proves nothing about the rest.** All rings must be even, and this is exactly what the painting shows.

## An island called Comma

What does one do with a ring of five? One could leave out the bad bridge, but the people of Goose had already invited the people of Hat for coffee.

Brennisk rowed to the middle between the two islands and knocked on the bottom with her pole. There was a rock, just under the water. A few baskets of stones, a post, a bench: so there was a tenth island. It was called Comma, because one makes a short pause there. The long bridge went back to Edmund & Sons, and two short ones came for it, each with a red and a white end.

![Figure 6. With the small island Comma the ring has six bridges, and the colours meet. The colours are those of Oliver's second painting.](figs/06-en.svg)

Do they fit? Comma has only two neighbours, Goose and Hat, and these are alike. So Comma simply gets the other colour. All other landings stay as Oliver left them. The ring of five has become a ring of six, and around six bridges the colours change by turns and meet again.

## The road so far

![Figure 7. From one pot of paint to a rule for every map.](figs/07-en.svg)

When the paint was dry, Alice wrote on the bench of Comma:

::: {.verse}
**The Song of the Two Pots**

| The first one may be red or white.
|     The choice is yours, and it is small,
| For after that, to left and right,
|     The bridges choose, and choose for all.
|
| With four or six around a ring
|     The colours meet without a fight.
| With five, whatever brush you bring,
|     There's red by red, or white by white.
|
| So put an island in between,
|     A rock, a bench, a little sand,
| And round the ring, all dry and clean,
|     The colours meet, as we had planned.
:::

In the evening the sea came back, and the week at the lamp keeper's house was over. The four sat on the bench, which was made for two, and looked at the ten islands and the twelve bridges. "I must knock on every plank of them, each year," said Brennisk, and was silent for a while. How many bridges could one leave out, so that one still gets from everywhere to everywhere? How few lines hold everything together?

## The mathematical secret

> A graph is **bipartite** if one can colour its vertices with two colours so that each edge joins two vertices of different colours. The two colours are the two **sides** of the graph.
>
> **Theorem.** A graph is bipartite if and only if it has no cycle of odd length.
>
> **The test.** In each component choose a vertex $s$ and find the distance $d(s,v)$ of each vertex $v$. Give $v$ the first colour if $d(s,v)$ is even, and the second if it is odd. If each edge joins different colours, the graph is bipartite. If an edge $uv$ does not, then $d(s,u)=d(s,v)$, and the ways back from $u$ and $v$ to their first meeting point make an odd cycle with the edge $uv$.
>
> A connected bipartite graph with at least one edge has exactly two such colourings, and they differ only by exchanging the colours.

How to read the signs: $d(s,v)$ is the smallest number of edges on a walk from $s$ to $v$. The edge $uv$ is the edge between the vertices $u$ and $v$. "If and only if" means both directions: no odd cycle gives a colouring, and a colouring forbids odd cycles. A single vertex without an edge can also be coloured in two ways.

Any closed walk of odd length is enough to show that a graph is not bipartite, for by tale 10.1 it contains an odd cycle. A closed walk of even length shows nothing.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Bipartite graph | Red landings and white landings | To sort things into two sides |
| Colour by distance | Even red, odd white | A painting without a choice |
| Two paintings | An hour of work, all colours changed | One piece, one free pot |
| Odd ring | Five bridges, and Goose would need both colours | A reason for "no" that anybody can check |
| Bad bridge | Two threads, equally long, back to Barrel | To find the odd ring |
| A point in the middle | The island Comma | Makes an odd ring even |

## Think about it

1. Children stand in a circle, and each holds hands with the two next to it. They want to put on red and white caps so that nobody has the same colour as a neighbour. Is that possible with 28 children? With 29?
2. Four islands, and there is a bridge between every two of them, but one of these six bridges is missing. Do two colours fit?
3. In the new quarter one may leave out one of the eleven bridges. Goose and Hat is one answer. There is exactly one more. Which one is it?

::: {.answers}
**Answers.** 1. With 28 yes, by turns. With 29 no, for that is an odd ring. 2. No. Say that the bridge between the first and the third island is missing. Then the first, the second and the fourth are still joined to each other, a ring of three. 3. The bridge between Egg and Hat. It must be a bridge of the ring of five. But there is a second ring of five, Candle, Fork, Goose, Hat and Egg, and it must break as well. Both rings have only Goose and Hat, and Egg and Hat, in common. Without Egg and Hat all fits: Hat gets the colour red in the first painting, and Ink becomes white.
:::

## History notes

**The first textbook.** The Hungarian mathematician Dénes Kőnig wrote the first textbook on graph theory. It was published in German in 1936 in Leipzig. Its title means "Theory of finite and infinite graphs". The authors of MacTutor say that until then graphs were seen as an amusing way to show ideas to children, and not as a tool for deep problems. In the introduction Kőnig wrote that graph theory rests on "the interaction of human beings with each other", even more than on that between mankind and nature. Kőnig died in Budapest in October 1944, in the days when the new government persecuted the Jews of Hungary.

*Source: MacTutor History of Mathematics, "Dénes Kőnig".*
