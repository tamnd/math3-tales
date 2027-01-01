---
title: Three, Four, Five
form: 2
quote: "Found: one glove, left hand. The owner is asked to come and show a cold hand."
by: "Lost property book of the round room"
---

In Oliver's notebook the page "How to win in the round room" had two lines by now. The first said: copy. The second said: copy, but put something in the middle first. He had left a lot of space below, for it looked like a page that would be easy to fill.

Then he saw the three heaps. There was one with three pebbles, one with four and one with five. Behind them sat the champion, who wore only one glove today. It was cold over the water, and the other glove had been missing since the spring.

| The question | The rule |
|---|---|
| What is a move? | You choose one heap and take pebbles from it, as many as you like, but at least one. |
| May one take from two heaps in one move? | No. |
| Who wins? | The person who takes the last pebble on the table. |
| Who begins? | The guest. |

![Figure 1. The three heaps.](figs/01-en.svg)

Twelve beans and somebody to play with are enough to try it at home. What would you take?

## The heap too many

Oliver looked for something to copy, and he found it at once. He took one pebble from the heap of five. Now two heaps had four each, and two equal heaps are a safe thing. If the other person takes some from one of them, you take as many from the other, and so you have the last word. He had forgotten the heap of three. The champion took all of it in one move. Two heaps of four were left, and it was Oliver's turn.

![Figure 2. Oliver makes two heaps equal, and the champion clears the third one away.](figs/02-en.svg)

Oliver tried it the other way round and cleared the heap of three away himself. Then four and five were left, and the champion made them equal by taking one. Whoever makes two heaps equal while a third one lies there leaves that third one to the other person. And if one clears a heap away, two different ones are left. With 3, 4 and 5 there is always one heap too many.

Alice thought of the strip, and began with something small and near the end.

She took the heaps 1, 2 and 3. There are six moves, and she looked at each of them.

| The champion leaves | Alice leaves |
|---|---|
| 0, 2, 3 | 0, 2, 2 |
| 1, 1, 3 | 1, 1, 0 |
| 1, 0, 3 | 1, 0, 1 |
| 1, 2, 2 | 0, 2, 2 |
| 1, 2, 1 | 1, 0, 1 |
| 1, 2, 0 | 1, 1, 0 |

Each of the six moves has an answer that leaves two equal heaps, so the position 1, 2, 3 is bad for the one who has to move. That was odd. In 1, 2, 3 no heap is equal to another one. Where were the partners?

## The box of gloves

Professor Abel took the heap of three and pushed its pebbles apart, two to the left and one to the right. Now there were two pebbles here and two in the heap beside it, one pebble here and one in the heap on the other side. The partner of a heap needn't be a whole heap. It can lie in the other heaps in parts.

![Figure 3. The heaps 1, 2 and 3. If one lays the heap of three in two groups, each group has a partner in another heap.](figs/03-en.svg)

"Like the box," said the champion, and they pulled a wooden box from under the table. Everything that visitors lose in the round room goes into it. It held twenty-three gloves, and no two of them matched.

So one should not ask whether two heaps are equal. One should lay out each heap in groups and ask whether each group has a partner. Which groups? They took groups of four, of two and of one. In each heap there may be at most one group of each size, and one begins with the largest that fits. A heap of five becomes 4 and 1, a heap of six becomes 4 and 2, a heap of seven becomes 4, 2 and 1.

![Figure 4. The heaps from 1 to 7 in groups of four, two and one. No two heaps look the same.](figs/04-en.svg)

For each heap there is just one way. If four fit in, they have to go in, because 2 and 1 together are only three. After that at most three pebbles are left, and for them it is the same with the two, and then with the one. For larger heaps one goes on with groups of eight, of sixteen and so on, each twice as large as the one before.

Now the heaps on the table. Three is 2 and 1. Four is 4. Five is 4 and 1. The four has a partner, the one has a partner, and the two is a single glove.

A size is called **single** if an odd number of heaps have a group of it. Take three heaps with one pebble each. Two of the ones are a pair, and the third is left over, so the size one is single. With four such heaps there are two pairs, and nothing is single.

![Figure 5. The heaps 3, 4 and 5 in groups. Only the group of two has no partner.](figs/05-en.svg)

Alice took these two pebbles away. The heaps 1, 4 and 5 were left, and in them no group was single.

## Whoever moves tears a pair

There is no proof in this yet. For a plan we need two things, and we had them already with the strip (12.1). From a position in which everything is paired, every move must lead out. And from every other position there must be a move that leads back.

The first is quickly seen. Somebody takes pebbles from one heap. This heap now has another number, so it is made of other groups: at least one size was there and is gone, or was not there and has come. The other heaps haven't changed. For this size there is therefore one group more or one group fewer on the table. Before, the number of these groups was even. Now it is odd, and the size is single.

For the second, take a position with single sizes. An example: from 1, 4, 5 the champion takes two of the heap of four, and 1, 2, 5 is left. The four in the heap of five is single, and so is the two in the heap of two. The two ones are a pair.

The mending move has three steps.

1. Find the **largest** single size. Here it is the four.
2. Go to a heap that has a group of this size, and strike the group out. There is such a heap, because an odd number of heaps is at least one. Here it is the heap of five.
3. In the same heap put the other single sizes right as well. If the heap has such a size, strike it out. If it doesn't, put it in. Here the two is missing, so a two is put in, and the heap of five becomes three.

Afterwards this heap has changed exactly the sizes that were single, and for each of them the number of groups is even now.

![Figure 6. The heaps 1, 2 and 5 are mended. In the heap of five the four goes away and a two comes in, so three pebbles are left.](figs/06-en.svg)

But may one put pebbles into a heap? The card says only that one may take. On the table nobody puts anything in: of the four pebbles two stay and are the new group of two, and the other two are taken. That works because we began with the largest size. The sizes that one puts in are smaller, and each comes at most once: after a four, at most 2 and 1, and that is three. One loses four and gets back three at most. So the heap has become smaller, and the three steps together are one move. With eight it is the same, since 4 and 2 and 1 together are seven, and so on with each larger group.

::: {.verse}
**Single Gloves**

| Lay every heap in four, two, one,
| And look across when this is done.
| If every group has found its brother,
| Your move will part one from the other.
| If some are single, go and find
| A heap that has the largest kind.
| Take out that group, mend all the small,
| And leave no single group at all.
:::

And the end? An empty table has no single size. Alice always leaves everything paired, and the champion never can. With each move there are fewer pebbles, so at some time somebody leaves the empty table behind, and that can only be Alice.

## Ten answers

The champion didn't believe a picture with gloves, but asked politely for the details. From 1, 4, 5 there are ten moves, and here they all are.

| The champion leaves | Single sizes | Alice leaves |
|---|---|---|
| 0, 4, 5 | 1 | 0, 4, 4 |
| 1, 3, 5 | 4, 2, 1 | 1, 3, 2 |
| 1, 2, 5 | 4, 2 | 1, 2, 3 |
| 1, 1, 5 | 4, 1 | 1, 1, 0 |
| 1, 0, 5 | 4 | 1, 0, 1 |
| 1, 4, 4 | 1 | 0, 4, 4 |
| 1, 4, 3 | 4, 2 | 1, 2, 3 |
| 1, 4, 2 | 4, 2, 1 | 1, 3, 2 |
| 1, 4, 1 | 4 | 1, 0, 1 |
| 1, 4, 0 | 4, 1 | 1, 1, 0 |

They chose the seventh line, and took two from the heap of five. Alice made two out of the four, and 1, 2, 3 lay on the table. The champion took the whole heap of three. Alice left one and one. Then there was one pebble for the champion, and one for Alice.

There was no second way to begin, by the way. In 3, 4, 5 only the two is single, so the move has to change the two and nothing else. Only the heap of three has one.

Drawing groups is slow. Oliver wrote the numbers in columns instead, a 1 if the group is there and a 0 if it is missing. (These are the *binary numbers*, but one can get by without the word.) Below each column he wrote whether the number of ones is even or odd, with 0 for even and 1 for odd.

| Heap | 4 | 2 | 1 |
|---|---|---|---|
| 3 | 0 | 1 | 1 |
| 4 | 1 | 0 | 0 |
| 5 | 1 | 0 | 1 |
| single | 0 | 1 | 0 |

It is an addition in which one forgets to carry. It has its own sign, a plus in a circle, and for these heaps one writes $3\oplus 4\oplus 5=2$. The sign says: lay the heaps in groups, strike out the pairs, and count the pebbles of the groups that are left. If the result is 0, everything has a partner.

## When you may take only two

What do you need for this plan? The game must consist of heaps that have nothing to do with each other, and from each heap one must be allowed to take any number. Then it doesn't matter how many heaps there are or how large they are.

Change one thing. The heaps are 1, 1 and 3, and nobody may take more than two pebbles in one move. The groups are 1, then 1, then 2 and 1. Two sizes are single, the two and the one, and the mending move takes the whole heap of three. But three pebbles are too many now.

![Figure 7. The heaps 1, 1 and 3. The move that would leave only pairs takes three pebbles, and with the new rule only two are allowed.](figs/07-en.svg)

Going through all cases shows that no other move helps here. With the new rule the position is bad for the one who has to move, although it has single sizes. And from 3, 4, 5 Alice's first move wouldn't win any more. Oliver's move would, the one that leaves 3, 4, 4! The groups count pebbles, and with a limit one has to count something else.

## The road so far

![Figure 8. From two equal heaps to groups with partners, and to the sum without carrying.](figs/08-en.svg)

Below the two lines on his page Oliver wrote a third: lay everything in groups of four, two and one, and copy in pieces. The space below it was still large.

Before they closed up, Alice looked through the box. Most gloves were brown or grey, but right at the bottom lay a white one for the right hand, with an almond on it. The champion put it on, looked at both hands, and was warm for the first time since the spring.

They now put up two tables. On the left was a pile of five pebbles, and each time one may take one or two. On the right was a pile of seven, and there one may take one, two or three. In each turn you go to one of the tables and move there, and whoever makes the last move of all wins. Oliver counted in groups at once. But with limits like these, what is there to be paired?

## The mathematical secret

> **Nim.** Some heaps of pebbles lie on the table. In one move you take at least one pebble from a single heap, as many as you like. Who takes the last pebble wins.
>
> **Groups.** Each number can be laid in exactly one way in groups of the sizes $1,2,4,8,\dots$ with each size at most once. A size is single if an odd number of heaps have it.
>
> **The theorem.** A position is bad for the person who has to move if no size is single, and good in every other case. To win, go to a heap that has the largest single size, and change in it exactly the single sizes.
>
> **In signs.** The heaps $a_1,\dots,a_k$ are bad for the person who has to move exactly when $a_1\oplus a_2\oplus\dots\oplus a_k=0$.

How to read the signs: $a_1$ is the number of pebbles in the first heap, $a_2$ in the second, and $k$ is the number of heaps. $a\oplus b$ is the **sum without carrying**, or nim-sum: one keeps the groups that lie in exactly one of the two heaps. So $3\oplus 4=7$, $7\oplus 5=2$ and $5\oplus 5=0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The heap too many | 3, 4, 4, and the champion clears the 3 away | Know why equal heaps are not enough |
| Groups of 4, 2, 1 | Gloves laid out beside each other | Find partners in parts of heaps |
| One move breaks | One heap changes, the others stay | Show that the other person can't keep the pairs |
| One move mends | The largest single size goes, smaller ones come | Find the winning move |
| Sum without carrying | Three lines of 0 and 1 | Do it fast, with any number of heaps |
| When it breaks | 1, 1, 3, and only two may be taken | Test the rules first |

## Think about it

1. The heaps are 1, 2 and 6. Which size is the largest single one, and what do you leave?
2. The heaps are 7, 9 and 12. Lay them in groups of 8, 4, 2 and 1, and find the winning move.
3. Three heaps have one pebble each. How many winning first moves are there, and why more than one?

::: {.answers}
**Answers.** 1. The groups are 1, then 2, then 4 and 2. The four and the one are single, and the four lies in the heap of six. There the four goes and a one comes in, so you leave 1, 2, 3. 2. Seven is 4, 2 and 1, nine is 8 and 1, twelve is 8 and 4. Only the two is single, so you take two from the heap of seven and leave 5, 9, 12. 3. There are three. The size one lies in three heaps, so it is single, and each of the three heaps has it. You may take away any of them.
:::

## History notes

**A game from the fairs.** In 1901 Charles Bouton of Harvard University wrote a paper of five pages about the three heaps. He said that the game was played at a number of American colleges and at some American fairs. People had called it Fan-Tan, but it isn't the Chinese game of this name, and so he proposed the name Nim. The plan with pairs is his, and his word for a position in which everything is paired was "safe combination". One of his examples was 9, 5, 12. He also gave a formula for how often three heaps of any sizes are safe at the start. For heaps of one to seven pebbles it gives 7 safe positions among 84, so the person who begins nearly always has the better side.

*Source: C. L. Bouton, "Nim, a game with a complete mathematical theory", Annals of Mathematics 3, 1901 and 1902.*

**A machine that could play.** In 1940 Edward Condon, Gereld Tawney and Willard Derr received an American patent for a machine with four rows of lamps. A visitor put out some lamps in one of the rows, and the machine answered by putting out others. It worked with the sum without carrying. If a visitor beat it, it could give out a token. Eleven years later a larger machine with the name Nimrod played the same game against visitors of an exhibition in London.

*Source: E. U. Condon, G. L. Tawney and W. A. Derr, "Machine to play game of nim", US patent 2,215,544, 1940; "NIMROD", goodeveca.net.*
