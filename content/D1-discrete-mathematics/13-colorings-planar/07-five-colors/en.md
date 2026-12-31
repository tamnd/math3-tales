---
title: Five Buckets for Any Map
form: 2
quote: "Violet, half price. Only today, as every day."
by: "Sign in the window of the paint shop"
---

Since the shed has no door, visitors do not knock. The woman from the paint shop put a bucket on the threshold, turned it so that one could read the label, and said "Violet" in the voice in which she takes money. She would let him have it for half the price. "You have five," she said. "One day a map will come, and you will stand there and need a sixth."

The painter looked at his row, red, white, blue, yellow and pink. He has never needed more for a map without crossings. But he remembers maps with twenty islands, and once one with sixty. What does he know of maps with a thousand?

She had to be back in the shop at six. If there is a map that needs a sixth bucket, half the price is cheap. If there is none, he would be buying a bucket that he will dust for the rest of his life. Alice and Oliver sat down on the step. How can one know that about all maps before six o'clock?

![Figure 1. The five buckets of the painter and the sixth, which is still closed.](figs/01-en.svg)

## The island in the pocket

They knew one thing about all maps. By 13.6 each map without crossings has an island with at most five bridges. "That is the one I would leave for the end," said Alice. "It can't block much."

She tried that on a small town with six islands, a ring of A, C, E, F and G and one island K in the middle. A has only three bridges. She rubbed A out together with its bridges, and Oliver put a pebble with an A on it into his pocket. The rest is again a map without crossings, only smaller. So it has such an island as well, and into the pocket it goes. They went on until nothing was left on the paper.

Then the pebbles came back in the opposite order. The last one in was K, so K came out first. Each island got its old bridges again, as far as the other end was there already, and the first bucket that was not blocked.

| Back on the map | Its bridges now | Blocked | Bucket |
|---|---|---|---|
| K | none | none | red |
| G | to K | red | white |
| F | to G and K | white, red | blue |
| E | to F and K | blue, red | white |
| C | to E and K | white, red | blue |
| A | to C, G and K | blue, white, red | yellow |

![Figure 2. On the left all islands but K are in the pocket. In the middle four are back. On the right A comes back last and gets yellow.](figs/02-en.svg)

This works with each map. An island goes into the pocket only when it has at most five bridges, and when it comes back it has the same ones. So at most five buckets are blocked. **With six buckets one of them is always free, and so six are enough for each map without crossings.**

"So he buys the violet one," said Oliver. The woman nodded.

## Five neighbours, five colours

But Alice had not finished. When does an island that comes out of the pocket need the sixth bucket? If it has four bridges or fewer, at most four buckets are blocked, and one of the five is free. If it has five neighbours and two of them have the same colour, again only four buckets are blocked. So there is a single bad case: five neighbours in five different colours.

She drew one. Island N is in the pocket. Around the empty place lie A, C, E, F and G, in this order, in red, white, blue, yellow and pink. North of them are four more islands K, L, M and S. Nine islands are painted, and N finds nothing free.

![Figure 3. The bad case. N comes out of the pocket, and all five buckets are blocked.](figs/03-en.svg)

If only A were not red! So she wanted to paint A blue. Then K, which is blue, would have to become red. Then L, which is red, would have to become blue. She put her finger on each of these islands, and after L it was over, because no blue island hung on L. Nothing happens to the other islands. They are white, yellow or pink, and nothing changes for them when red and blue change places.

Start at an island and step only on red and blue islands. All the islands that one can reach in this way form a **chain** of red and blue, together with the one where one started. **On a whole chain one can swap the two colours, and the painting stays correct.** Within the chain red and blue still take turns. And a neighbour of the chain that does not belong to it is neither red nor blue, or else it would belong to it.

After the swap A is blue. E is blue too, but it was so already. So nobody next to N is red any more, and N gets red.

![Figure 4. The chain from A is A, K, L. When red and blue are swapped there, red is free for N.](figs/04-en.svg)

## The fence

The woman looked at the drawing for a while. Then she took the pencil and drew a bridge from L to E.

That was not nice of her, but it was allowed. No bridge crosses another one. Now the chain from A goes on from L to E. If one swaps it, A becomes blue, but E becomes red, and N has a red neighbour as before. The trick is broken.

Oliver was on the side of violet until he saw what the chain looked like. It goes from A over K and L to E, and from there one can walk over N back to A. That is a ring. "You have built a fence," he said to her. "And C is inside."

C is white, F is yellow, and the fence stands between them, because on the way around N the island C lies on one side between A and E, and F on the other. Take the chain of white and yellow that starts at C. It has C, M and S. Can it ever reach F? It would have to get past the fence. It cannot step on an island of the fence, because those are red and blue, and N is not painted yet. It cannot go over a bridge of the fence either, because no bridge crosses another one. So it stays inside. Now one swaps white and yellow on this chain, F keeps its yellow, and white is free for N.

| Islands | Before | After |
|---|---|---|
| A, K, L, E on the fence | red, blue, red, blue | the same |
| C, M, S inside | white, yellow, white | yellow, white, yellow |
| F outside | yellow | yellow |
| G outside | pink | pink |
| N | none | white |

![Figure 5. The fence A, K, L, E, N is closed. The chain from C is locked in, and one can swap white and yellow there.](figs/05-en.svg)

Does that work on each map? Whenever an island comes back and finds all five buckets blocked, we can call it N, and its neighbours in their order A, C, E, F, G. Then we ask one question: does the red and blue chain from A reach the island E?

- **It does not.** Then we swap this chain. A becomes blue, E stays blue, and red is free for N.
- **It does.** Then this chain and N make a fence, with C on one side and F on the other. So the white and yellow chain from C does not reach F. We swap that chain. C becomes yellow, F stays yellow, and white is free for N.

So the pocket works with five buckets as well. Each island that comes back finds a bucket, sometimes after a swap. **Five buckets are enough for each map that can be drawn without crossings.** At ten minutes to six the woman picked up her violet bucket again and went back to the shop.

::: {.verse}
**The Island in the Pocket**

| One island came last from the pocket, and found
| Five colours on five of its neighbours around.
| So red becomes blue, and so blue becomes red,
| As far as the chain of the two colours led.
|
| And if the chain closes, it stands like a wall,
| And yellow and white cannot cross it at all.
| Inside, where was white, there is yellow to see,
| And white for the last of the islands is free.
:::

## Countries have the same trouble

In a school atlas countries are painted, and two countries with a common border have to look different. That is the same problem. Put a dot into each country, and draw a line from dot to dot across each common border. If two countries have several borders with each other, one line is enough. The lines do not cross, because each one stays in its two countries. So five colours are enough for each atlas too, as long as each country is in one piece. Countries that meet only at a corner may have the same colour.

![Figure 6. A map with six countries, and the dots and lines that belong to it. The letters are the colours.](figs/06-en.svg)

Can one save the pink bucket as well? Three are not enough for all maps, because four islands that are all joined need four. Four are enough too, but all known proofs use a computer. Our way does not give it. With four buckets one sometimes has to swap two chains, one after the other. The first swap can give a new colour to an island of the fence that keeps the second chain in. Then the fence has a hole, and the second swap can spoil the painting.

## The road so far

![Figure 7. From the island in the pocket to five buckets.](figs/07-en.svg)

In the evening fog came up from the sea, so thick that the painter had to feel for his own shed. On such evenings the colours of the islands are of no use to anybody, because one sees only the bridge under one's feet. The postman, who has to go over the outer islands to the lighthouse, would like to have painted bridges, and nowhere may two bridges of the same colour meet. On the island with the fish market seven bridges begin. Will seven colours do for all the outer islands?

## The mathematical secret

> **Theorem:** each planar graph can be coloured with $5$ colours, so $\chi(G)\le5$.
>
> **Six colours:** each planar graph has a dot of degree at most $5$. Take it away, colour the rest, and put it back. At most $5$ colours are blocked.
>
> **Chain:** in a coloured graph, a dot of colour $a$ or $b$ together with all dots that one can reach from it through dots of the colours $a$ and $b$. One may swap $a$ and $b$ on a whole chain. It is called a **Kempe chain**.
>
> **Five colours:** suppose that the dot $w$, our N, comes back and has neighbours $v_1,v_2,v_3,v_4,v_5$ in this order around it, our A, C, E, F, G, with the colours $1,2,3,4,5$, our red, white, blue, yellow, pink. Look at the chain of the colours $1$ and $3$ that contains $v_1$.
>
> - If $v_3$ is not in it, swap the chain, and $w$ gets colour $1$.
> - If $v_3$ is in it, the chain and $w$ contain a ring that separates $v_2$ from $v_4$. Swap the chain of the colours $2$ and $4$ that contains $v_2$, and $w$ gets colour $2$.
>
> **Four colours (on trust):** even $\chi(G)\le4$. For $K_4$ one needs all four.

Here one draws the map first without crossings and then keeps the drawing, also while islands are in the pocket. That a ring separates its inside from its outside is the same fact that we took on trust in 13.5. If $w$ has fewer than five neighbours, or two of them have the same colour, there is a free colour at once.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Leave out one island | The pebble in the pocket | Make a large map smaller |
| Bring them back in the opposite order | Last in, first out | At most five neighbours at each step |
| Chain of two colours | A finger on red and blue islands | Change a painting without spoiling it |
| Closed chain | A fence with C inside | Show that the other chain cannot get out |
| Dots in countries | A dot and a line across the border | Colour an atlas like islands |
| Four colours | A computer that counts for weeks | True, but not proved here |

## Think about it

1. For the small town with K in the middle, Alice's way needed four buckets. Would three have been enough?
2. Look at the bad case once more, with the bridge from L to E. This time swap red and yellow on the chain that starts at A. What happens? Why does the proof still not do it like this?
3. In an atlas a country may have a second piece somewhere else, and both pieces have to get the same colour. Are five colours still always enough?

::: {.answers}
**Answers.** 1. No. The ring A, C, E, F, G has five islands, an odd number, so it needs three colours by 13.3. K is joined to all of them and needs a fourth. 2. No neighbour of A is yellow, so the chain is only A itself. A becomes yellow and N gets red, with a single stroke of the brush. In this map that is shorter. In another map the red and yellow chain from A could reach F, and the swap would not help. The proof needs a way that works each time. 3. No. Draw a round map like a cake. The middle is cut into three countries 1, 2, 3, and around it lies a ring that is cut into three countries 4, 5, 6. Turn the ring so that 4 touches 1 and 2, 5 touches 2 and 3, and 6 touches 3 and 1. The three in the middle touch one another, and so do the three in the ring. Only the pairs 4 and 3, 5 and 1, 6 and 2 have no border. So give 3 a second piece in the middle of 4, 1 a second piece in the middle of 5, and 2 a second piece in the middle of 6. Now each of the six countries has a border with each other one, and one needs six colours.
:::

## History notes

**A question from a younger brother.** Francis Guthrie noticed that four colours were always enough for his maps, and he could not say why. His brother Frederick took the question to his professor, Augustus De Morgan. On 23 October 1852 De Morgan passed it on to William Rowan Hamilton in Dublin, who was famous for his quaternions. These are numbers with four parts, and so his answer, three days later, was a joke about the four colours: he was not likely to attempt "your quaternion of colour very soon". Guthrie became a professor in South Africa and collected plants, and a heather is named after him. The answer to his question came in 1976 from Kenneth Appel and Wolfgang Haken, with about 1,500 cases and 1,200 hours of computer time.

*Source: J. J. O'Connor and E. F. Robertson, "The four colour theorem", MacTutor.*

**The man who found the hole.** In 1879 the London barrister Alfred Kempe published a proof for four colours, and for eleven years people believed it. Then Percy Heawood of Durham showed that something was wrong with it. He wrote that his aim was "rather destructive than constructive". But from the good part of Kempe's proof he made the proof for five colours that you have just read. He thought about maps for sixty years. When Durham Castle threatened to slide down its hill, he collected the money that saved it, for years and almost alone.

*Source: J. J. O'Connor and E. F. Robertson, "The four colour theorem" and "Percy John Heawood", MacTutor.*
