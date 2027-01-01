---
title: Five Things on the Bench
form: 2
quote: "I went in alone. When I came out there were two of me, and neither can say who was first."
by: "A bean from the third cup"
---

In the evening Nolbren sweeps the bench, and only what is finished may stay on it. Tonight five things were standing there. A board with sixteen kings. A panel with the order of the lamps. A loaf with flags, or what was left of it. Four iron boxes. And a small stair made of coins, for the large one is above the ceiling.

"Take them home," he said. "Not these. Make your own."

So this page needs no tools that cut. Some beans, three cups, a handful of coins, a plate and a pencil are enough. For each experiment there is a question, and you should write down a guess before your hands begin. The answers stand below the puzzles.

## The laboratory

### First experiment: beans that breed

Take three cups and about twenty-five dry beans. Write $A$, $B$ and $C$ on three pieces of paper and put them in a row on the table. They stay where they are. On each of them stands a cup. The beans that you do not need wait in a tin.

There are two kinds of move, the same as with the boxes of tale 11.4.

| Button | What your hands do |
|---|---|
| $A$ round | Take one bean from cup $A$ into the tin. Put two from the tin into cup $B$ |
| $B$ round | Take one bean from cup $B$ into the tin. Put two from the tin into cup $C$ |
| $A$ square | Take one bean from cup $A$ into the tin. Then let the cups on $B$ and $C$ change places |

An empty cup cannot pay, so its buttons do nothing. You want as many beans as possible in the cup on $C$.

![Figure 1. Three cups on three cards. For the square button the cups change places, and the cards stay. The blue stripes only show which cup has moved.](figs/01-en.svg)

With round buttons only, the order does not matter. A bean in $A$ is worth $4$, in $B$ it is worth $2$, in $C$ it is worth $1$, and round buttons do not change the sum. The square button costs something, and sometimes it brings more in the end.

Here are four starts. For each of them you see what round buttons alone give. For which of them can you get more? Guess all four, and then try.

| Start in $A,B,C$ | Worth | Round buttons only | Your best |
|---|---|---:|---|
| $2,0,0$ | $2\cdot4$ | 8 | |
| $1,1,2$ | $4+2+2$ | 8 | |
| $2,1,1$ | $8+2+1$ | 11 | |
| $2,2,1$ | $8+4+1$ | 13 | |

::: {.play #coin-boxes}
![Figure 2. The start 2, 1, 1. The round buttons alone would bring 11 beans into the last cup.](figs/02-en.svg)

On paper: draw three columns and write one line for each press. Cross out a line if you want to go back. The goal is a number in the last column that is larger than the one in the table, for as many of the four starts as possible.
:::

When you have a number, say aloud which of the two sentences you can say. "I find nothing better" you can always say. For the other one you need a reason or a complete list, and for three cups with so few beans a patient person can write the list.

### Second experiment: a ring of eight coins

Lay coins in a row, and let heads be a $1$ and tails a $0$. Three coins side by side make a word, for example $011$. There are eight such words: $000$, $001$, $010$, $011$, $100$, $101$, $110$, $111$. If each word had its own three coins, you would need $24$ of them.

Now put only eight coins in a ring on the rim of a plate. Wherever you start, read three neighbours clockwise. There are eight places to start, and there are eight words. Can each word appear exactly once? Try it for some minutes before you read on. Moving the coins about at random is hard work.

Nolbren does not search. He has a habit, and it is almost the one from tale 11.3: always take the favourite piece if it fits. Lay three zeros in a row. Then always lay a $1$, if the word that it makes with the two coins before it has not appeared yet. If that word is there already, lay a $0$, if this makes a new word. If neither is possible, stop.

| Coin | Word with a 1 | Is it new? | Coin laid | Word |
|---:|---|---|---:|---|
| 1 to 3 | | | $0,0,0$ | $000$ |
| 4 | $001$ | yes | $1$ | $001$ |
| 5 | $011$ | yes | $1$ | $011$ |
| 6 | $111$ | yes | $1$ | $111$ |
| 7 | $111$ | no | $0$ | $110$ |
| 8 | $101$ | yes | $1$ | $101$ |
| 9 | $011$ | no | $0$ | $010$ |
| 10 | $101$ | no | $0$ | $100$ |

An eleventh coin does not fit: $001$ and $000$ are both there. But all eight words are in the last column, each of them once. The row is $0001110100$, and it ends with the two zeros with which it began. So take the last two coins away and bend the other eight into a ring. Then the first two coins do the work of the last two.

![Figure 3. The ring of eight coins. The frame shows the word 011. Turn it coin by coin, and each of the eight words appears once.](figs/03-en.svg)

Now change one thing. Begin with $000$ again, but let $0$ be the favourite. How far do you get? It is worth a try, for it shows that it matters which digit is the favourite.

And with sixteen coins and a frame for four? Begin with $0000$ and let $1$ be the favourite. A program has tried this recipe for all words of up to ten digits, and each time the ring was complete. That it works for each length is known, and here we take it on trust.

### Third experiment: the cap that is stuck

Lay the stairs of tale 11.5 with $21$ coins, one in the first row and six in the last. A coin that shows heads is a red lamp, all others show tails. In each row there is exactly one red lamp. A visitor goes down from row to row, each time to one of the two lamps just below, and looks for the walk with the most red lamps.

You know that there is always a walk with three, and you know an arrangement in which no walk has four. But tonight the cap on the fourth step is stuck. It sits on the second lamp from the left and cannot be turned. All the other caps are free. Can you still manage that nobody gets four? Guess first: yes or no?

::: {.play #red-rows}
![Figure 4. The stairs with the cap that is stuck. Where do the other caps go?](figs/04-en.svg)

On paper: after each step write the numbers beside the lamps, as Alice did. Take the larger of the two numbers above, and add 1 for the red lamp. Go on as long as no number is 4. If a 4 appears, go back one step and put the cap elsewhere.
:::

If you find an arrangement, you have shown that it can be done, and nobody has to ask how you found it. If you find none, you have shown nothing yet.

## Puzzles

1. Here are four sentences. Which of them shows that something can be done, which shows that nothing better can be done, and which shows neither? (a) "I have tried for two hours and did not get $17$ kings onto the board." (b) "Here is a board with $16$ kings, and no two of them touch." (c) "Sixteen frames cover the board, and two kings in one frame touch." (d) "My program has gone through all $720$ arrangements of the caps on six steps, and in each of them there is a walk with three." Take care: with the kings, more is better, and with the caps, fewer red lamps are better.
2. A bishop moves along slanting lines, as far as it likes. What is the largest number of bishops on a board with $4$ rows and $4$ columns, if none of them may reach another?
3. Two wheels stand side by side, and each shows $0$, $1$ or $2$. In each step you change one wheel by $1$, up or down. One cannot go from $2$ on to $0$, and not from $0$ back to $2$. Write a list that begins with $00$ and shows all nine pictures, each once. Can you come back to $00$ with one more step?
4. Cut the share $\frac45$ of a loaf by the greedy rule. Why are two flags not enough for this share, even if one does not cut greedily?
5. In a town there are coins of $1$, $7$ and $10$. Somebody pays $14$ and always takes the largest coin that fits. How many coins does he need, and how many would be enough?
6. In three cups are $1$, $b$ and $0$ beans. Empty the middle cup, press $A$ square, and empty the middle cup again. For which $b$ does this bring more than round buttons alone?
7. Twenty guests come to dinner. Each of them has quarrelled with exactly three of the others, and quarrels are mutual. Nolbren wants to seat as many as possible at one table without any quarrel between them. How many can he surely seat, whoever has quarrelled with whom? Show that no larger number is sure.
8. Now Nolbren cheats a little. He does not put the caps on all steps beforehand. Whenever the visitor stands on a step, he looks where she is, and then he puts the cap of the next step on a lamp. Only then she goes on. How many red lamps does she get on six steps, if both of them play as well as possible?

::: {.answers}
**Answers.**

1. (a) shows neither. (b) shows that $16$ can be done. (c) shows that nothing better than $16$ is possible. (d) is a complete list, so for six steps it shows that fewer than three cannot be done. It says nothing about seven steps.
2. $6$. Take all lines that slant down to the right. There are seven of them, they cover the board, and each holds at most one bishop. The first and the last of them are single corner squares, and these two corners lie on one line that slants the other way. So only one of the two can hold a bishop, and at most $6$ can stand. The four squares of the top row and the two middle squares of the bottom row reach it.
3. For example $00,01,02,12,11,10,20,21,22$: the second wheel goes forwards, backwards and forwards again, as in Nolbren's folding boards. One cannot come back. Each step changes the sum of the two digits by $1$, so the sum is even, odd, even, and so on. A way back to $00$ would have nine steps, and after nine steps the sum is odd.
4. $\frac45=\frac12+\frac14+\frac1{20}$. The numerators of the rest are $4,3,1,0$. Two different flags: if $\frac12$ is one of them, the other would have to be $\frac3{10}$, and that is no flag. Without $\frac12$ there is at most $\frac13+\frac14=\frac7{12}$, and this is less than $\frac45$.
5. He needs five coins: $10+1+1+1+1$. Two are enough: $7+7$. One is not enough, because there is no coin of $14$.
6. Round buttons give $4+2b$. The other way goes $(1,b,0)$, $(1,0,2b)$, $(0,2b,0)$, $(0,0,4b)$. And $4b$ is larger than $4+2b$ from $b=3$ on. For $b=2$ both give $8$.
7. Five. Seat any guest and send away the three with whom he has quarrelled. So each seat uses up at most four guests, and after four seats at most $16$ of the $20$ are gone. There is somebody for a fifth seat. More is not sure: if the guests come in five groups of four, and in each group everybody has quarrelled with everybody, then from each group only one can sit down.
8. Two. The first lamp is red. On the second step there are only two lamps, and she can reach both of them. From the third step on there is always a lamp that she cannot reach, and that is where he puts the cap.

*Beans.* For $2,0,0$ and for $1,1,2$ the best is $8$, so the square button is of no use. For $2,1,1$ it is $14$: $(2,1,1)$, $(1,3,1)$, $(1,0,7)$, $(0,7,0)$, $(0,0,14)$. For $2,2,1$ it is $20$: $(2,2,1)$, $(2,0,5)$, $(1,5,0)$, $(1,0,10)$, $(0,10,0)$, $(0,0,20)$. That these four numbers are the best was found by a list of all positions. The longest list has $99$ lines.

*Coins.* With $0$ as the favourite the row is $000100$, and after four words it is stuck. For a frame of four the ring is $0000111101100101$.

*The cap that is stuck.* Yes, it can be done, for example with the red lamps at the places $1,1,3,2,4,1$. The numbers are $1$, then $2,1$, then $2,2,2$, then $2,3,2,2$, then $2,3,3,3,2$, then $3,3,3,3,3,2$. There are $11$ such arrangements with the cap at this place.
:::

## The notebook of the chapter

Alice put the whole chapter on one page. The second column says what stood on the bench, and the third how we know that it is right.

| Tale | The thing on the bench | How we know | Be careful |
|---|---|---|---|
| Kings | $16$ kings, one in each frame | Sixteen frames cover the board, and each holds one king at most | Four knights fit into one frame, so they need other groups |
| Lamps | A list for any number of lamps, painted and folded | The list for one lamp is right, and a right list gives the next | Look at the joints, where the two halves meet |
| The loaf | $\frac7{15}=\frac13+\frac18+\frac1{120}$ | The numerator of the rest falls at each cut, so there is an end | The largest piece first need not give the fewest pieces |
| The boxes | $28$ coins, and two cranks | $28$: from a list of all $275$ positions. The cranks: we looked inside, and each further coin gives one more round | A list answers one question only |
| The stairs | Red lamps at the places $1,1,3,1,3,5$ | The sums of the numbers are at least $1,3,6,9,13,17$ | Small cases do not prove the large ones |

Under the table she wrote: *The thing, and how we know. If one of the two is missing, we are not finished.*

::: {.verse}
**The Bench at Night**

| Sixteen kings stand in the rack,
| One to every frame of four.
| On the wall, in white on black,
| Stands the reason: never more.
|
| Beans go back into their tin,
| And the lamps are dark by ten.
| Take a coin. You can begin
| Building all of it again.
:::

## The next door

Oliver had stayed at the stair of coins. He had thought of the eighth puzzle, and he did not like it. "As long as the caps lie still, I can sit here all evening and work it out," he said. "But when he waits and looks where I go, I also have to think of what he will do."

Professor Abel took the last twelve beans out of the tin and laid them in a heap between them. Then he fetched a second stool and put it opposite Oliver's.

![Figure 5. A heap of beans, and for the first time two stools.](figs/05-en.svg)

In this chapter the boards, the loaf and the boxes lay still while we worked. Nobody was against us. What is a plan worth if somebody answers each of our moves?
