---
title: The Odd Ones Come in Pairs
form: 2
quote: "We did not send a wrong number. We sent seven right ones, and one of them is having a bad day."
by: "The captain of the eastern mail boat, in his second letter"
---

On the desk of the map clerk stood three trays. One was for good reports and one was for bad ones. The third was the fullest, and it had a label in her own hand: *Wrong, but where?*

The reports came from the captains. Out at sea there are many groups of islands, and a captain who passed one wrote down how many bridges he had seen at each island. He did not write where they went. Out there no two islands have more than one bridge between them. The numbers came by post, and the map clerk had to say whether they could be true. She was old, and sailing made her ill. So each doubtful report waited in the third tray until somebody could go and look.

This morning there were four new ones. Oliver was already asking for a boat. Alice took the report from the east, read it once and put it on the bad tray. "Somebody has miscounted here," she said. She had never been to these islands. How could she know?

| Report from | Bridges at the islands |
|---|---|
| The north | 3, 3, 2, 2, 2 |
| The east | 4, 3, 3, 2, 2, 2, 1 |
| The south | 3, 3, 1, 1 |
| The west | 4, 4, 4, 1, 1 |

## Scissors

She showed it on a map that they knew. In Chapter 9.2 they had drawn the five islands outside the harbour, each island a dot and each bridge a line, and it does not matter how one draws it. The dots were $a,b,c,d,e$, and the five lines were $ab,ac,bc,cd$ and $de$. Now Alice took the scissors and cut each line in the middle.

![Figure 1. Five lines are cut in the middle. Each dot keeps its halves, and there are ten.](figs/01-en.svg)

Each half stayed with its dot. How many halves were there? One can count them in two ways. At the dots there are $2,2,3,2$ and $1$, and this is the list of the degrees, for the degree of a dot is the number of line ends at it. And there were five lines, and each gave two halves.

| Count by dots | Count by lines |
|---|---|
| $2+2+3+2+1=10$ | $5\cdot2=10$ |

They are the same halves, so the two sums are equal, whatever the map looks like. If a graph has $m$ lines, then all degrees together are $2m$. This is the **handshake lemma**. A lemma is a small sentence that helps larger ones. The name comes from parties: when people shake hands, each handshake needs two hands, and so the numbers of handshakes of all guests add up to twice the number of handshakes.

Now add up the report from the east:

$$4+3+3+2+2+2+1=17$$

This should be twice the number of bridges, and $17$ is not twice a whole number. So nobody has to sail there to know that something is wrong. Which number it is, the sum does not say.

::: {.verse}
**Scissors**

| Cut every line across its waist
|     And let the halves fall free.
| Each half stays where its end was placed,
|     And waits for you and me.
|
| Now count the halves at every dot.
|     I count them line by line.
| It is the same small heap we've got:
|     One number, yours and mine.
:::

## Who is odd?

Look at the sum in another way. The even numbers in it may be as they like, for together they are even. So the odd numbers must also give something even. Two odd numbers have an even sum. With three of them, one is left over beside a pair, and the sum is odd, and with five or seven it is the same. So there must be two of them, or four, or six, or none. In each graph the dots with an odd degree come in pairs.

![Figure 2. Three maps. The dots with an odd degree are drawn in orange. There are two, four and none.](figs/02-en.svg)

The report from the east has three odd numbers, $3$, $3$ and $1$. With this rule one does not even add. In the old town all four parts are odd. Four is an even number, so the lemma has nothing against it.

A party is again a good place to try it. Ask all guests how many hands they shook, and send the ones with an odd answer into the kitchen. Then the people in the kitchen can always form pairs, even if they do not want to. If one of them is left over, somebody has forgotten a hand.

## An order in gold ink

Then came the messenger of the council with a sheet in gold ink. *A new group of seven islands is to be connected. Each island gets exactly three bridges. The plan is needed by Friday.* It sounded fair. Oliver drew six islands with three bridges each, and the seventh stood there with two and held out its hand.

If a graph has $n$ dots and each of them has degree $k$, then the degrees add up to $n\cdot k$. That is twice the number of lines, so there are

$$m=\frac{n\cdot k}2$$

lines. For the council this makes $21/2$, ten bridges and a half.

| Islands | Bridges at each | Bridges in all | Is there such a map? |
|---:|---:|---:|---|
| 7 | 3 | $21/2$ | No |
| 7 | 4 | 14 | Yes, see Figure 3 |
| 8 | 3 | 12 | Yes, see Figure 3 |

![Figure 3. Two plans for the council: seven islands with four bridges each, and eight islands with three bridges each.](figs/03-en.svg)

The council took the second plan, because the eighth island belonged to the mayor's aunt. Read backwards, the rule gives a mean. With $m$ lines and $n$ dots, a dot has on average $2m/n$ lines, and for the five islands this is $10/5=2$.

## The stamp comes too early

Three reports were left, with the sums $12$, $8$ and $14$. All were even. Oliver was pleased. He took the stamp *Good*, stamped all three and carried them to the letter box in the hall.

Alice looked at her copy of the report from the south: $3,3,1,1$. Four islands, and never two bridges side by side. So an island with $3$ is joined to all the others. There are two such islands. So each of the last two islands is joined to both of them, and has at least two bridges. But the report gives them one.

![Figure 4. Two islands with three bridges each. Then the others have two bridges, and the report says one.](figs/04-en.svg)

The sum was even, and there is still no such map. An odd sum means "no". An even sum means only "perhaps". Oliver spent half an hour at the letter box and fished the reports out again, with a ruler and a piece of chewing gum.

If twin bridges are allowed, and also bridges that come back to their own island, then the even sum is enough. Take the right number of halves for each dot and tie them together two by two, as they come. Nothing is left over, because the number is even. For simple graphs one has to work a little more.

## The largest first

How can one find out whether a list is a map? Alice laid out a card for each island in the north and wrote on it how many bridges were still to be drawn. Then she did the hardest thing first. The island with the largest number gets its lines at once, and they go to the islands with the next largest numbers. Then its card is taken away, the numbers of the others go down by one, and one sorts the cards again.

| Step | Cards | What is done |
|---:|---|---|
| 1 | 3, 3, 2, 2, 2 | The first 3 sends a line to the next three cards |
| 2 | 2, 2, 1, 1 | 2, 1, 1, 2 is left, and sorted. The first 2 sends a line to the next two |
| 3 | 1, 1, 0 | 1, 0, 1 is left, and sorted. The first 1 sends one line |
| 4 | 0, 0 | Nothing is open. This is a map |

![Figure 5. The map from the north, step by step. A number shows how many lines are still open before the step. The new lines are orange. On the right all is done.](figs/05-en.svg)

In the west it went differently. From $4,4,4,1,1$ the first $4$ sends a line to all the others, and $3,3,0,0$ is left. Now a $3$ needs three islands that still want a line, and there is one. So the answer is no.

But is it really no? Perhaps the first island should have sent its lines somewhere else. Try it with the north. On the left of Figure 6 is another map with the numbers $3,3,2,2,2$. Here the first $3$, called $v$, is joined to three islands with $2$ and not to the other $3$, called $x$. Alice would not have begun like this. Now take away the lines $vw$ and $xy$, and draw $vx$ and $wy$.

![Figure 6. The lines vw and xy are exchanged for vx and wy. Each island keeps its number of lines.](figs/06-en.svg)

Each of the four islands lost one line and got one. All numbers are as before, and $v$ is joined to the other $3$, as Alice wants it.

This always works. Suppose $v$ is joined to $w$ and not to $x$, and $x$ has no fewer bridges than $w$. One bridge of $w$ goes to $v$, and none of $x$ does. So $x$ must have a neighbour $y$ that is not joined to $w$, and that is not $w$ itself. Then the exchange can be made. After each exchange $v$ is joined to one more of the islands that Alice would choose. It has only so many lines, so this comes to an end. If there is a map at all, there is also one that begins in her way.

## The road so far

![Figure 7. What the numbers said about three of the reports.](figs/07-en.svg)

On the fourth report she wrote her reasons, and below them, for the captains, this.

::: {.verse}
**To the Captains**

| Dear sirs, before you seal and send,
|     Add up what you have found.
| A bridge begins and has an end:
|     Odd sums have run aground.
|
| And if the sum is even, then
|     Serve first the one with most,
| And sort, and serve, and sort again,
|     Before you trust the post.
|
| And when the cards are noughts, all told,
|     There is a map. Good day.
| If one wants more than others hold,
|     Please throw the list away.
:::

The map clerk read it twice. She took the label from the third tray, turned it over and used it as a bookmark. In the evening she put the maps of the week in order. There was one where all islands lay in a ring, and one where all hung on a single island in the middle, and she had seen both of them last week, and the week before. She did not look at their numbers any more. She greeted them. Who are these maps that come again and again?

## The mathematical secret

> **Handshake lemma:** in a graph with $m$ edges, where $V$ is the finite set of vertices, the degrees of all vertices add up to twice the number of edges:
>
> $$\sum_{v\in V}\deg(v)=2m$$
>
> It is also true with several edges between two vertices and with loops, because a loop has two ends at its vertex.
>
> **Odd vertices:** the number of vertices with an odd degree is even.
>
> **Regular graphs:** a $k$-regular graph with $n$ vertices has $nk/2$ edges. So $nk$ is even.
>
> **Which lists are maps (Havel and Hakimi):** take a list of whole numbers, none below $0$, from large to small, and let the first be $k$. Strike out the first number and take $1$ away from each of the next $k$ numbers. The first list belongs to a simple graph exactly when the new one does. If there are fewer than $k$ numbers after the first, or if one of them falls below $0$, there is no such graph.

The sign $\sum_{v\in V}$ says: let $v$ go through all vertices and add up what stands behind it. In the last part one sorts the new list and does the same again. Each time the list gets shorter by one number, so the work comes to an end.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Degrees add up to $2m$ | Lines cut in the middle | Check a report without a boat |
| Odd dots come in pairs | The guests in the kitchen | See a mistake at once |
| $nk/2$ lines | Ten bridges and a half | Refuse an order that nobody can fill |
| Even is not enough | The stamp in the letter box | Tell "no" from "perhaps" |
| Largest first | Cards that are sorted again | Decide about a list and draw its map |
| Exchange of two lines | $vw,xy$ become $vx,wy$ | Change a map and keep the numbers |

## Think about it

1. A graph has $12$ lines, and each of its dots has degree at least $3$. How many dots can it have at most?
2. Nine people play in pairs in a club. At the end each says how many partners he had. Can the answers be five times $3$ and four times $2$?
3. Is there a simple graph with the list $4,3,3,2,2$?

::: {.answers}
**Answers.** 1. Eight. The degrees add up to $24$, and each dot takes at least $3$ of it. The second plan in Figure 3 has eight dots, so eight is reached. 2. No. Let a line join two people who were partners. There would be five odd dots, and five is an odd number. 3. Yes. The first card is taken away, and $2,2,1,1$ is left. This is step 2 of the report from the north, and it ends well.
:::

## History notes

**Each bridge is counted twice.** The lemma is as old as the first paper about the bridges of Königsberg. Leonhard Euler wrote the number of bridges beside each region and noticed that the numbers together make twice the number of all bridges. He gave the reason too: a bridge joins two regions, and it is counted once for each. In the next section he draws the conclusion that the number of regions with an odd number of bridges must be even. He needed it to see which walks are possible. The hands and the party came into the story later.

*Source: Leonhard Euler, "Solution of a problem in the geometry of position", English translation by Michael Behrend, cantab.net, Maze texts, sections 16 and 17, read on 31 December 2026.*

**Two people and one method.** Václav Havel published the method with the largest number in 1955, in Czech, in a journal of Prague. His article has four pages and is called "A remark on the existence of finite graphs". S. L. Hakimi found the same rule and published it in 1962, in English, in a journal for applied mathematics. Today it has both names.

*Source: Czech Digital Mathematics Library, dml.cz, entry 108220, and Eric W. Weisstein, "Graphic Sequence", MathWorld, both read on 31 December 2026.*
