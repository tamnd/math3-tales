---
title: The Annex with One More Room
form: 2
quote: "In thirty years nobody has ever asked me for the last room."
by: "The night porter, to a guest who had not asked either"
---

The sign over the side door said THE ANNEX, and below that, in smaller letters, ALWAYS ONE MORE ROOM. Below that hung a card, and the card said FULL.

Alice read the sign, then the card, and then the sign again. Oliver declared that he would not sleep in a house which contradicts itself before you are through the door. But it was past nine, it was raining, and the main house across the yard was full as well. Besides, Euclid the cat had already gone in, and nobody has ever talked Euclid out of a warm hall.

Behind the desk stood the night porter. He wore a red coat and felt slippers, and he looked at three tired people as if they were exactly what he had been waiting for.

"Quite full," he said. "Every single room. Would you like one with three beds?"

The annex had one corridor. On the left the doors were numbered 0, 1, 2, 3 and so on. The corridor did not end, not even far away in the dark, and for each number there was a door. The porter bent over a brass speaking tube, which ran along the wall past every door, and asked each guest to be so kind as to take their suitcase and, when the gong rang, to move to the room with the next number.

The gong rang, and all of them stepped out at the same moment. There was a great shuffling of slippers and a great closing of doors. Then it was quiet, and room 0, just opposite the desk, stood open with its lamp on.

![Figure 1. The first door of the annex, a moment after the call. The corridor goes on to the right.](figs/01-en.svg)

## Who has no bed?

Oliver knew how such stories end. If everybody on a bench moves up to make room, somebody falls off at the other end. So he took a lantern and went to look for that unlucky person. He knocked at one door after another. In each room somebody was unpacking, a little cross, but under a roof. After an hour he came back, and he had not found the other end either.

"Which guest were you worried about?" asked the porter.

That was a better question than it sounds. A guest without a bed would be some particular guest, and each guest came out of a room with a number. Take the guest from room 57. She went to room 58, and in the same moment its old guest went to room 59. The same reason works for each number:

| The guest from room | goes to room | which was free, because its guest went to room |
|---:|---:|---:|
| 0 | 1 | 2 |
| 1 | 2 | 3 |
| 57 | 58 | 59 |
| $n$ | $n+1$ | $n+2$ |

On a bench there is a last person, and the last person falls off. In this corridor there is no last person. Oliver had spent an hour looking for somebody who does not exist.

![Figure 2. On a bench of five, somebody falls off. In a corridor without an end, each guest has a next door.](figs/02-en.svg)

## Cups without counting

While they waited for soup, the porter brought a tray. Alice noticed that a cup stood on each saucer. No saucer was empty, no saucer held two cups, and no cup was left on the bare tray. So there were as many cups as saucers, and she knew this without knowing how many.

This is the whole idea of the evening. To compare two collections you need no number. You need a **pairing**, in which each thing on one side has exactly one partner on the other side, and nobody is left over. If there is such a pairing, the two collections have the **same size**. Chapter 5 calls such a rule a bijection. An attempt in which a partner is shared, or in which somebody is left over, is not a pairing.

![Figure 3. A pairing and an attempt. On the left each thing has exactly one partner. On the right one saucer holds two cups and another is empty, so this is not a pairing.](figs/03-en.svg)

Counting is a special case. If you count seven spoons, you pair the spoons with the numbers 1 to 7. But a pairing also works where counting would never finish, and the porter was in need of one. He took an unpaid bill out of a drawer, where it had been for thirty years. The builder of the annex had written: *For making the annex larger than the main house by one room. One extra room, 40 crowns.* The main house also has a room for each of the numbers 0, 1, 2, 3 and so on. The porter had been looking for the extra room ever since.

The builder had added a proof. He joined room 0 of the main house with room 1 of the annex, room 1 with room 2, and so on. All rooms of the main house have a partner, and room 0 of the annex has none. So the annex, he wrote, is larger by one.

Is he right? Look at his attempt before you read on.

Alice joined the rooms in other ways, and the bill fell to pieces.

| Main house | Annex | Without a partner |
|---|---|---|
| room $n$ | room $n+1$ | room 0 of the annex |
| room $n$ | room $n$ | nobody |
| room $n+1$ | room $n$ | room 0 of the main house |

By the first line the annex is larger. By the third line the main house is larger, by the very same argument. So in an endless house, an attempt that leaves a room over does not prove that the sizes differ. It shows that one house fits into the other, and no more. The question is whether *some* attempt leaves nothing over, for this is a pairing. The second line is one, and one is enough. The two houses have the same size, and the porter wrote across the bill, in very neat letters, *Same size. Not payable.*

With cups this trap does not exist. If one cup is left over today, one cup is left over tomorrow, whichever way you put them down. That needs a reason too, and Tale 10.2 will give it.

So the rooms 1, 2, 3 and so on are only a part of the rooms 0, 1, 2, 3 and so on, and yet the part has the same size as the whole. We have been told since we were small that a part is smaller than the whole. We learned that from cakes, which are finite.

## A bus with a seat for each number

At ten a bus stopped in the yard. It had a seat for each of the numbers 0, 1, 2, 3 and so on, and on each seat sat a passenger who wanted a room.

Oliver was ready at the tube. Everybody moves one room on, one passenger goes to bed, and then everybody moves again! The porter shook his head. Each guest would have to move once for each passenger, and would drag a suitcase along the corridor for ever. A good rule sends each person only once.

So he asked the guest of each room $n$ to move to room $2n$. Guest 3 went to room 6, and guest 500 went to room 1000. Two different guests never meet, because their doubles are different too. Now all the guests were in rooms with an even number, and each room with an odd number was free. Passenger $n$ got room $2n+1$, and the bus was empty before the soup was cold.

![Figure 4. The guests take the even rooms and the passengers take the odd ones. Guest 3 is now in room 6, and passenger 3 is in room 7.](figs/04-en.svg)

So the even numbers are as many as all the numbers 0, 1, 2, 3 and so on. The rule $n\mapsto2n$ is the pairing, and the arrow is read "goes to". By the way, not everybody had to move. Two times 0 is 0, so the three new guests of room 0 could go on with their soup.

::: {.verse}
**What the Speaking Tube Said**

| Good evening, dear guests, and forgive me the hour.
| A bus has arrived from the station in rain.
| Look up at your door and then double its number,
| And there you may put out your slippers again.
|
| Three, off to six! And the guest there is leaving
| For twelve with his suitcase, and well on his way.
| No guest finds another asleep on his pillow,
| And nobody asks you to move twice today.
|
| The odd rooms are free for the guests from the station.
| The lamps have been lit, and the beds have been made.
| Good night, too, to nought, where they doubled the number,
| And looked at the door, and have yawned, and have stayed.
:::

## The cellar and the lamp

Later the porter made his round. The annex also has a cellar, and its rooms are numbered −1, −2, −3 and so on, because the stairs go down. If he walked along the upper corridor first, he would never come to the cellar. So he went to and fro:

| Stop | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Room | 0 | −1 | 1 | −2 | 2 | −3 | 3 |

Room 57 is stop 114, which is two times 57. Room −57 is the stop just before that, number 113. Each room has its stop, and each stop has its room. So the whole numbers with their minus signs, which are called the integers, are no more numerous than 0, 1, 2, 3 and so on.

Does this also work with things that do not stand in a row, such as the points of a line? Professor Abel had said nothing yet. He picked up a round glass bowl, held it a finger above the floor boards and hung the porter's lantern in the middle of it. In the drawing the bowl is a half circle that stands on a straight line, and the lamp is at its centre. Each ray goes through one point of the half circle and meets the line in one point. And no point of the line is left over: draw the straight line from it to the lamp, and it crosses the half circle once.

![Figure 5. The lamp pairs the points of the half circle with the points of the whole line. The two ends of the rim do not belong to it, because their rays never come down. The dashed ray meets the line outside the picture.](figs/05-en.svg)

So a half circle without its two ends has as many points as a line that never ends. And a straight strip, as long as your arm, can be bent into a half circle. That makes two pairings, first strip to bowl and then bowl to floor. One after the other they make a single pairing, so the strip without its ends has as many points as the whole line.

We have used three small rules here. Each collection has the same size as itself, because each thing can be its own partner. A pairing can be read from the other side: if the cups match the saucers, the saucers match the cups. And two pairings, one after the other, make a pairing: if each cup has its own saucer and each saucer its own spoon, then each cup has its own spoon. In Chapter 6 a relation with these three rules is called an equivalence relation, and it sorts things into classes. The main house, the annex, the even numbers and the integers all sit in one class.

## The road so far

![Figure 6. What rests on what. The pairing comes first, and the word "size" comes after it.](figs/06-en.svg)

The porter wrote the names of his new guests in the book, blew out the lantern and hummed something, as people do when a bill is settled:

::: {.verse}
**Same Size**

| Nobody counted the cups or the plates.
| Each had a partner, and that was enough.
| Two of the tries had left somebody out.
| One came out even, and called the man's bluff.
|
| Everyone moved, and yet nobody fell.
| Nobody stands with his bag on the stair.
| Each has a next door, and nobody's last.
| Knock where you like, there is somebody there.
:::

Beside the front door stood an umbrella stand with twelve holes, and there was an umbrella in each of them. So the stand was full too. Alice looked at the thirteenth umbrella, which was her own and was dripping on her foot. Could the umbrellas not move one hole on?

## The mathematical secret

> **Same size.** Two collections $A$ and $B$ have the same size if there is a **bijection** from $A$ to $B$: each member of $A$ has exactly one partner in $B$, and each member of $B$ is the partner of exactly one member of $A$. We write $A\approx B$.
>
> **One pairing is enough.** If one attempt leaves something over, this does not prove that the sizes differ. Another attempt can still be a pairing.
>
> **An endless collection can have the size of a part of itself.** The rules $n\mapsto n+1$ and $n\mapsto2n$ show it for the numbers $0,1,2,3,\dots$
>
> **Same size is an equivalence relation.** $A\approx A$. From $A\approx B$ follows $B\approx A$. From $A\approx B$ and $B\approx C$ follows $A\approx C$.

The sign $\approx$ is read here "has the same size as". Between two numbers it means "is about equal to", and that is another thing. The collection of the numbers $0,1,2,3,\dots$ is written $\mathbb N$ and called the natural numbers. The integers are written $\mathbb Z$. The formula of the porter's round is:

$$z(n)=\begin{cases}\dfrac n2&\text{if }n\text{ is even}\\[4pt]-\dfrac{n+1}2&\text{if }n\text{ is odd}\end{cases}$$

And the way back shows that each integer has one stop and only one: a room $k\ge0$ is stop $2k$, and a room $k<0$ is stop $-2k-1$. For the points of a line there is also a formula without a lamp. The rule $t\mapsto t/(1+|t|)$ sends the whole line into the short piece between $-1$ and $1$. Here $|t|$ is $t$ without its minus sign, so $3$ goes to $\frac34$ and $-3$ goes to $-\frac34$. The way back is $s\mapsto s/(1-|s|)$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Pairing | A cup on each saucer | To compare without counting |
| Same size | There is a pairing | One word for finite and endless collections |
| An attempt that leaves something over | The builder's bill | It does not prove that the sizes differ |
| Part and whole | One guest more in a full house | A warning: rules from finite things can fail here |
| Equivalence relation | Strip to bowl, bowl to floor | To build new pairings from old ones |

## Think about it

1. A second bus comes with 5 passengers, and the annex is full. What does the porter say into the tube, and which rooms are free then?
2. Show that the collection $1,3,5,7,\dots$ of the odd numbers has the same size as $0,1,2,3,\dots$
3. At which stop does the porter come to room −10, and which room is stop 20?
4. Find a rule that pairs the points between 0 and 1 with the points between 3 and 5.
5. Oliver pairs $n$ with $3n$, for $n=0,1,2,\dots$ Many numbers are left over. Has he proved that there are more numbers than numbers?

::: {.answers}
**Answers.** 1. "Please move 5 rooms on." The guest of room $n$ goes to room $n+5$, and the rooms 0 to 4 are free. 2. Pair $n$ with $2n+1$. Different numbers have different partners, and the odd number $m$ is the partner of $(m-1)/2$. 3. Room −10 is stop $2\cdot10-1=19$. Stop 20 is room 10. 4. For example $x\mapsto2x+3$. The way back is $y\mapsto(y-3)/2$. 5. No. He has shown that one attempt leaves something over. Join $n$ with $n$, and nothing is left over.
:::

## History notes

**A hotel in Göttingen.** The hotel without a last room comes from the mathematician David Hilbert. He told of it in a lecture in Göttingen in the winter semester of 1924 to 1925. In the notes of his assistant, Lothar Nordheim, one new guest gets a room because everybody moves one room on, and then an endless number of new guests get rooms because everybody goes to the room with the double number. Hilbert did not print the story. Many readers met it in a popular book by the physicist George Gamow in 1947.

*Source: H. Kragh, "The True (?) Story of Hilbert's Infinite Hotel", arXiv 1403.0059.*

**Galileo and the squares.** Galileo noticed long before that each whole number can be paired with its square, although most numbers are not squares. His conclusion was that the words "equal", "greater" and "less" do not fit endless collections.

*Source: MacTutor History of Mathematics, "Infinity".*
