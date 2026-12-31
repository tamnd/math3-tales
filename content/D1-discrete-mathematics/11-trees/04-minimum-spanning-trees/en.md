---
title: Always the Cheapest One
form: 2
quote: "I am the cheapest cable of all, and nobody here lets me forget it."
by: "The cable from Dun to Eld"
---

On Gor a coconut bun costs six, and the baker takes coins of one, three and four. Whoever pays with few coins gets a smile. Oliver wanted the smile. He put down the largest coin that fitted, a four. Then two were still missing, and the largest coin that fitted was a one, and then another one. That made three coins. The baker looked at them without a smile, for two threes would have been enough.

So the rule "always take the best thing you can see now" had let him down. A person who acts like this is called **greedy**, and a rule like this is called a greedy rule as well.

![Figure 1. Six for a bun. On top the greedy way with three coins, below it the way with two.](figs/01-en.svg)

He had come to Gor because of a bill. Dallisk had hung the cables for the light under the bridges, and her bill lay in a sealed envelope on the table of the seven mayors. The mayor of Dun did not want to open it. First he wanted to know how small a bill *could* be. Nobody should pay for a net if there was a cheaper one.

## The price list

A cable hangs under a bridge, and a longer bridge needs a longer cable. Each hundred metres cost one crown. These are the prices for the eleven bridges.

| Bridge | D-E | B-E | B-D | F-G | C-F | C-G | A-B | E-F | A-D | B-C | C-E |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Crowns | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |

So each line of the graph now has a number too. What we look for is a net of cables in which every island has light: a tree that uses only these bridges and reaches all seven islands, in other words a spanning tree. For each such net one can add up its prices. A net with the smallest sum is called a **minimum spanning tree**.

![Figure 2. The seven islands and the eleven bridges, with the price of each cable in crowns.](figs/02-en.svg)

There are $144$ different nets under these eleven bridges. (We shall count them in tale 11.7.) One could price them all by hand, but with a few more islands there would be thousands. Oliver knew only one rule for quick shopping, and he was still ashamed of it. He tried it all the same: *always the cheapest cable, unless it closes a ring.* A cable that closes a ring brings light to nobody, however cheap it is.

| Crowns | Cable | Decision | Groups that hang together now |
|---:|---|---|---|
| 2 | D to E | take | DE |
| 3 | B to E | take | BDE |
| 4 | B to D | leave, B and D are in one group | BDE |
| 5 | F to G | take | BDE, FG |
| 6 | C to F | take | BDE, CFG |
| 7 | C to G | leave, C and G are in one group | BDE, CFG |
| 8 | A to B | take | ABDE, CFG |
| 9 | E to F | take | all seven |

The bridges for 10, 11 and 12 crowns need no look any more, since all islands are in one group. Six cables were taken, and they cost $2+3+5+6+8+9=33$ crowns.

![Figure 3. Oliver's six purchases. The new cable is orange. The cables that he left, for 4 and for 7 crowns, are dashed.](figs/03-en.svg)

It is certain that this is a net. No ring can arise, for a cable that would close one is left. And two groups cannot remain at the end. The bridges join all islands, so some bridge would lead from one group out to another, and he would have taken it when its turn came.

But is it the *cheapest* net? With the bun his first step had been a mistake, and he had noticed it only at the third coin. Perhaps the cable for two crowns is just such a four.

## The border

Alice drew a line on the map with some islands on one side of it and all others on the other. She called this line a **border**. Whichever border one draws, *every* net has to cross it somewhere, for otherwise one side would be without light.

Take the border round Cal, Fyr and Gor. Three bridges lead across it: Eld to Fyr for 9 crowns, Bor to Cal for 11 and Cal to Eld for 12. Suppose now that somebody comes with a net that does not use the cheapest of the three, but, say, the one from Cal to Eld. This is Oliver's net with C-E in the place of E-F, and it costs $33-9+12=36$. Now Alice hangs the cable from Eld to Fyr as well.

![Figure 4. The border round C, F and G. On the left the net for 36. In the middle E to F is hung as well, and the ring E, F, C crosses the border twice. On the right C to E is gone.](figs/04-en.svg)

In a tree, one more cable always closes one ring, because there was already a way between its two ends. Here the ring is Eld, Fyr, Cal and back to Eld. Walk along it. At Eld to Fyr you go over the border, and since you come home in the end, you must go over it once more, by another bridge. That bridge is Cal to Eld. Its cable is on the ring, so it can be taken away without anybody losing the light. What remains is again a net, and it is cheaper by $12-9=3$ crowns.

This works for every border and every net. A ring that crosses a border must cross back. If a net does without the cheapest bridge across a border, one can hang this cable and take away another one that also crosses the border and that costs at least as much. The net has not become dearer. So **for each border, a cheapest bridge across it belongs to some cheapest net**.

And now Oliver's shopping. We take a cheapest net, whichever it is, lay it beside him and call it the **model net**. At the start he has no cables, so none of his is missing in the model net. We shall see that this can be kept up to the end: after each purchase there is a model net that has all his cables.

Look at his last purchase as an example. He holds D-E, B-E, F-G, C-F and A-B, and all five are in the model net. Now he takes E to F. This cable leads out of the group Cal, Fyr and Gor, so we draw the border round this group, as in Figure 4.

- None of his cables crosses this border, for otherwise the group would be larger.
- No cheaper bridge crosses it either. He has looked at all cheaper ones: some he took, and the others had both ends in one group already.

So E to F is a cheapest cable across this border. If the model net has it, all is well. If the model net has, say, C to E in its place, we exchange as before: E to F goes in, and a cable across the border goes out. That one is not Oliver's, because none of his crosses the border. The model net has not become dearer, so it is still a cheapest net, and now it has all his cables again.

Every other purchase goes in the same way. The border then runs round one of the two groups that the new cable joins. After the last purchase the model net has all six cables of Oliver. A net on seven islands has no more than six, so his net *is* the model net, a cheapest one.

With the bun there was no border and no exchange: one cannot take back a one and put a three in its place, for then the sum is wrong. So the same greedy rule can fail in one place and be right in another, and one has to look for the reason each time.

::: {.verse}
**Four, One, One**

| A bun costs six. He takes the four,
|     The largest, and with pride,
| And then a one, and then one more.
|     Two threes he never tried.
|
| But cables are a different thing:
|     The cheapest first is right,
| As long as no one makes a ring
|     And all at last have light.
:::

To be on the safe side, a machine added up all 144 nets. The smallest sum was 33, it came only once, and the dearest net cost 57. For other islands this sum says nothing, but the reason with the border holds there too.

## The same net from one island

Alice prefers to buy in another way. She does not like it that Oliver's cables lie about in several places for so long. So she begins on one island, on Arn, and always draws the border round everything that already hangs together. Then she takes the cheapest bridge across it.

| Inside the border | Cheapest bridge across | Crowns |
|---|---|---:|
| A | A to B | 8 |
| A, B | B to E | 3 |
| A, B, E | D to E | 2 |
| A, B, D, E | E to F | 9 |
| A, B, D, E, F | F to G | 5 |
| A, B, D, E, F, G | C to F | 6 |

![Figure 5. Alice's net grows from A. The number is the price of the new cable, and the dashed line is the border before it.](figs/05-en.svg)

The order is quite another one, but the reason is the same as before, and so is the net. Oliver's way is called **Kruskal's algorithm**, and Alice's is called **Prim's algorithm**. An algorithm is a recipe of clear steps that comes to an end.

Must it be the same net? Here yes. All prices are different, so an exchange across a border always makes a net *cheaper*, and a net without Oliver's cable was not a cheapest one. If two prices are equal, there may be several winners. If the cable from Cal to Gor cost 6 crowns like the one from Cal to Fyr, there would be two nets for 33.

Oliver had one worry left. How does he know so quickly that two islands are already in one group? On seven islands one can see it. On a thousand he would let each island fly the flag of its group. When two groups are joined, the smaller one takes the flag of the larger one. So an island that changes its flag comes into a group at least twice as large as its old one. This happens to it at most nine times, because ten doublings already give $2^{10}=1024$ islands.

## What the net does not promise

A net for the smallest sum is good for whoever pays for *all* of it. That is why people who plan power lines and water pipes ask for it. For somebody who walks it can be a poor choice. From Cal to Bor there is a bridge of 1100 metres. If you walk only where cables hang, you go by Fyr and Eld, and that is $600+900+300=1800$ metres. Shortest ways are another question, with another method.

![Figure 6. From C to B. The cables lead a long way round, and the bridge is shorter.](figs/06-en.svg)

Then they opened the envelope. *33 crowns*, wrote Dallisk, and below it stood six bridges, and they were the same six. The mayor of Dun asked how she had calculated it. She had not calculated. She carries the cables on her own shoulder, she said, so she always takes the lightest first, and she is not so foolish as to hang one where it only goes round in a ring.

## The road so far

![Figure 7. The way of this tale.](figs/07-en.svg)

::: {.verse}
**The Border**

| Draw any border on the sea:
|     The net must get across.
| Hang up the cheapest one you see,
|     And never make a loss.
:::

The bill was paid. Next morning a fuse blew somewhere, and Gor was dark. From whom does Gor get its light, and that one, from whom? And how does one find a fault among many islands without asking them all?

## The mathematical secret

> Let $G$ be a connected graph, and let each edge $e$ have a number $w(e)$, its **weight**. The weight of a spanning tree is the sum of the weights of its edges. A **minimum spanning tree** is a spanning tree with the smallest weight.
>
> For a set $S$ of vertices that is not empty and does not have all vertices, the **cut** of $S$ is the set of all edges with one end in $S$ and one end outside.
>
> **Cut property.** Let $F$ be a set of edges that lies in some minimum spanning tree, and let no edge of $F$ be in the cut of $S$. If $e$ is an edge of the cut with the smallest weight, then $F$ together with $e$ also lies in some minimum spanning tree.
>
> **Kruskal's algorithm.** Go through the edges by growing weight. Take an edge if it closes no cycle with the edges taken so far.
>
> **Prim's algorithm.** Start with one vertex. As long as vertices are missing, take an edge of smallest weight in the cut of the set of vertices reached so far.
>
> Both give a minimum spanning tree. If all weights are different, there is only one.

Read $w(e)$ as "the weight of $e$". In the tale the weight is the price, and the cut is the set of bridges across the border.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Greedy rule | The bun for six | Fast, but it needs a reason |
| Minimum spanning tree | The sealed envelope | The cheapest way to join everything |
| Kruskal | A shopping list by price, without rings | Easy to do by hand |
| Prim | One net that grows from Arn | Always one piece while you build |
| The border | A ring that goes out must come home | Proves that both methods are right |
| Flags | The smaller group changes its flag | Tells quickly whether a cable closes a ring |
| Not the shortest ways | From Cal to Bor on foot | Keeps you from asking the wrong net |

## Think about it

1. The bridge from Eld to Fyr is closed, and its cable must go. Which one bridge replaces it for the smallest price, and why need you not begin again from the start?
2. What does Oliver's rule do if a village pays the builders for one cable, so that its price is less than zero? Does the reason with the border still hold?
3. Turn the rule round: start with all eleven cables, and always take away the *dearest* one that lies on a ring. Try it. Which net is left, and what do you suspect?

::: {.answers}
**Answers.**

1. Bor to Cal for 11 crowns. Without Eld to Fyr the net is in two parts, and the border runs round Cal, Fyr and Gor. Only Bor to Cal and Cal to Eld (12) still cross it. The other five cables were the cheapest across borders of their own, and with one bridge less in the world they still are. The new sum is $33-9+11=35$.
2. It takes this cable first, and that is right. In the reason we only compared two prices with each other. Nowhere did we use that they are above zero.
3. C-E (12), B-C (11) and A-D (10) go. E-F (9) and A-B (8) lie on no ring any more and stay. C-G (7) goes, C-F (6) and F-G (5) stay, B-D (4) goes. Oliver's net is left. This always gives a cheapest net: the dearest cable of a ring can be exchanged for another one on the ring.
:::

## History notes

**A question from Moravia.** In the early 1920s the Electric Power Company of Western Moravia, in the city of Brno, wanted to know how to join places with the shortest possible net of lines. The question came to the young mathematician Otakar Borůvka, and he published an answer in 1926. He let all groups grow at the same time, each by its shortest line. In February 1929 Vojtěch Jarník wrote him a letter with a simpler way: begin at one place and let one net grow. That is the way of Alice.

*Source: A. Schrijver, "On the history of combinatorial optimization (till 1960)", pp. 27 to 30, homepages.cwi.nl/~lex/files/histco.pdf, opened on 31 December 2026.*

**Two names from America.** Joseph Kruskal published Oliver's way in 1956. He knew Borůvka's work from a typewritten translation, of which he wrote that its origin was obscure. In the next year came Robert Prim of the Bell Laboratories, who was looking for the shortest net for telecommunication. He preferred the way of Alice, because a computer that uses it need not check for closed rings. Jarník had found this way before him, but many books call it by the name of Prim.

*Source: A. Schrijver, "On the history of combinatorial optimization (till 1960)", pp. 27 to 30, homepages.cwi.nl/~lex/files/histco.pdf, opened on 31 December 2026.*
