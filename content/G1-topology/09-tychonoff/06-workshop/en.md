---
title: The Last Evening in the Kitchen
form: 2
quote: "There are eight of us, and we are playing a corridor without end. Nobody asked whether we would rather hold tea."
by: "The cups on the kitchen table"
---

The kitchen was packed last, because one cannot eat supper in a suitcase. All that was left of the palace on this evening was a table, eight cups, a bag of beans, a pair of scissors and a strip of paper.

Outside it was thawing. The sledge was ordered for the morning. The old lady had put on her one sock and sat by the stove, and Oliver said that it was a pity. Now that he was beginning to understand a palace without an end, it was gone.

"Not quite gone," said Professor Abel. "How many cups do you see?"

Eight are not infinitely many. But the postman never reads more than a few lines either, and most of what this chapter has told can be seen on a kitchen table, if one knows where to look. Here is what they did until the soup was ready.

## The laboratory

### First experiment: the price of one more line

Put the cups in a row. They are doors 1 to 8, and you have to imagine the rest of the corridor. A bean in a cup is a burning lamp. All cups are empty, so this is the address of the sleeper.

Rug 1 is for all whose first lamp burns behind door 1, rug 2 for those whose first lamp burns behind door 2, and so on, as in the first tale. The sleeper gets a rug of his own. The postman decides at which doors it asks, and there every lamp has to be dark. Which of the other rugs does one still need?

Guess before you try. The postman wants to read exactly three doors. Which three keep the heap of rugs small, and which three make it large? (The picture gives something away, so guess first.)

::: {.play #address-book}
![Figure 1. The postman reads doors 1 to 4. The sleeper's rug takes in all who are dark there, and rugs 1 to 4 are still needed.](figs/01-en.svg)

On paper: turn a cup over if the postman reads its door. A cup that is turned over means that the lamp there must be dark. Now take rug $4$, say. The guests on it have dark lamps behind doors 1, 2 and 3 and a burning lamp behind door 4, and we know nothing about the rest. If the postman reads door 4 or a later one, some of them do not get on the sleeper's rug, and rug $4$ has to stay. If he reads only doors before 4, they all get on it, and rug $4$ can go back to the cupboard. If he reads doors 1 to 4, five rugs are needed, rugs 1 to 4 and the one of the sleeper. If he reads only door 4, it is five as well. Doors 1, 2 and 3 cost four rugs, doors 1, 3 and 7 cost eight, and door 8 alone costs nine. If he reads nothing, one rug is enough. On Oliver's plan the sleeper's rug asks at every door at once, no rug can go, and there are infinitely many.
:::

It does not matter how many doors the postman reads. Only the last one matters: if it has the number $n$, then $n+1$ rugs are needed. The three cheapest doors are 1, 2 and 3. Among our eight cups, any three with door 8 among them cost the most, namely nine rugs. In the endless corridor there is no dearest three, because one can always read a door further out. But the number is finite each time, since among finitely many doors there is a last one. On Oliver's plan there is no last door, and so the heap never gets smaller.

### Second experiment: a palace on a strip of paper

Cut a strip of paper that is $27$ centimetres long, and mark the centimetres from $0$ to $27$. Think of any address in the palace of lamps, for example $0,1,1,\dots$ Now read it line by line. If the lamp is dark, keep the left third of the paper. If it burns, keep the right third. The middle goes into the stove.

| Lines that are read | The piece that is left | Its length |
|---|---|---:|
| none | $0$ to $27$ | $27$ cm |
| $0$ | $0$ to $9$ | $9$ cm |
| $0,1$ | $6$ to $9$ | $3$ cm |
| $0,1,1$ | $8$ to $9$ | $1$ cm |

After three lines one has a snippet of one centimetre, and there the scissors give up. In thought one can go on, and what is left in the end is one point.

![Figure 2. The strip after one, two and three lines. The orange pieces belong to the address 0, 1, 1.](figs/02-en.svg)

Now the other way. Somebody puts a finger on the strip and you say who lives there. At $7$ centimetres? That is in the left piece, so the first line is $0$. It is in the right third of this piece, so the second line is $1$. Then comes the piece from $6$ to $7$, so the third line is $0$. The finger is at its right edge, and so from here on it is always the right third: $0,1,0,1,1,1,\dots$ At $10$ centimetres nobody lives. This part went into the stove with the first cut.

What have you seen? Two residents who agree in the first three lines are at most one centimetre apart. Two who differ in the first line are at least nine centimetres apart. So "near" on the paper and "near" for the postman are the same, and the whole palace of lamps is a set of points on one strip. It is the Cantor set.

### Third experiment: the row that dies late

Empty the cups and put them in a row again. Fill them from the left, one after the other. Each cup stays empty or gets one bean, and there are three rules.

1. No two cups side by side are full.
2. No three cups side by side are empty.
3. Cups 5 and 6 are empty.

What is done stays done, and nobody may change an earlier cup. If you come past cup 8, you have won. If a cup may neither be empty nor full, you have lost. Try it first, and keep a hand over the tree below until then.

Alice began with *empty, empty, full, empty, empty*. No rule was broken. But now cup 6 has to be empty by rule 3 and may not be empty by rule 2, and Alice had lost. The fault was in the second cup, and one sees it at the sixth.

![Figure 3. All right rows, cup by cup. A filled dot is a bean. The grey branches die at the cross, and only two rows get past cup 6.](figs/03-en.svg)

| Cups | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Right rows of this length | 2 | 3 | 4 | 5 | 4 | 2 | 2 |

Behind cup 7 it is easy, and one can go on for ever, for example with *empty, full, empty, full*. But suppose that the list of rules goes on without end. How does one choose at a fork without knowing all that comes? Ask this at each fork: *does this side have right rows of every length?* If both sides stopped at some length, then the branch before the fork would stop as well. So if there are right rows of every length at the beginning, then at least one side of each fork has them too. Go there. If both have them, take the empty cup. In this way one never gets stuck, and the row goes on without an end. In the picture, the orange branches are the ones that such a chooser may take.

This is called **König's lemma**. It is the compactness of the palace of lamps, seen from below: if every finite length has a right row, then there is a right row for the whole corridor. And it costs nothing on Bernard's bill, because "take the empty cup" is a rule. There are two catches. Nobody tells you which side has right rows of every length, for to know that one would have to look infinitely far. And at each fork there may be only finitely many ways. With infinitely many ways at the first fork, the first could stop after one step, the second after two, the third after three. Then there are rows of every length, and still each way stops.

## Puzzles

1. Which of these palaces go into Bernard's suitcase? (a) A thousand doors, and behind each a string with both ends. (b) Twenty doors with lamps, on Oliver's plan. (c) Infinitely many doors, and behind each all whole numbers, each one an open set by itself. (d) The same as (c), but one more room is empty.
2. The postman reads doors 2 and 6 of the sleeper's address. How many rugs are needed? Name a resident on the sleeper's rug who has a lamp burning behind door 1.
3. A tiny palace has three doors and a lamp behind each. How many residents does it have? How many open sets does it have on the postman's plan, and how many on Oliver's?
4. Behind each of infinitely many doors there is a parcel, and you want one thing out of each. For which parcels have you a rule? (a) Two gloves, a left one and a right one. (b) Two teaspoons that nobody can tell apart. (c) Three books of different thickness.
5. A voice says yes to *does the lamp behind door 1 burn?* and no to *do the lamps behind doors 1 and 2 both burn?* What does it say to *is door 2 dark?*
6. A careful guest walks through the palace of strings. At the time $t$ the guest is at the mark $\frac tn$ behind door $n$, so in the far rooms hardly anything moves. Is this a walk without a jump on the postman's plan? And on Oliver's plan? Try the district *behind door $n$ below $\frac1{n^2}$.*
7. Infinitely many guests are to sit at two very long tables, and some pairs of guests do not speak to each other. For each finite group one can find a seating in which no such pair shares a table. Can it be done for all guests at once? Can one ask in addition that only finitely many guests sit at the first table?
8. Is there a new end of the milestones that is divisible by $2$, by $3$, by $4$, and by every other whole number from $1$ on? Is there a milestone $1,2,3,\dots$ like that?

::: {.answers}
**Answers.**

1. (a), (b) and (d). In (a) there are finitely many compact rooms. In (b) there are finitely many doors, so the two plans are the same. In (d) one room is empty, so the whole palace is empty and needs no rug. In (c) the rooms are not compact, and then the palace is not compact either.
2. Seven, because door 6 is the last one that is read. An example is $1000\dots$, for the postman does not look behind door 1.
3. It has $2^3=8$ residents. Behind finitely many doors both plans allow the same, and each resident is an open set alone. So every set of residents is open, and there are $2^8=256$ of them on both plans.
4. For (a), *the left one*, and for (c), *the thinnest*. For (b) nobody has a rule, and here one needs an axiom. The axiom of choice will do, and for pairs already the weaker ultrafilter lemma is enough.
5. Yes. If it said no, it would say yes to *door 2 burns*, and then by rule 2 to *both burn*. But to that it has said no.
6. On the postman's plan it is a walk without a jump, because there is none in any single room. On Oliver's plan it is torn. At the time $\frac1n$ the guest is at $\frac1n\cdot\frac1n=\frac1{n^2}$ behind door $n$, and this is not below $\frac1{n^2}$. So however short the time is, some door says no.
7. Yes. The tables are two colours, and this is the theorem of de Bruijn and Erdős. The additional wish cannot always be met. If infinitely many pairs do not speak, and nobody is in two of these pairs, then one guest of each pair has to sit at the first table. The rule *only finitely many at the first table* does not look at finitely many guests, so the theorem does not speak about it.
8. There is such an end. Any finitely many of these questions get a yes from one milestone together, for example from the product of the numbers in them. So the list can be completed to a voice. No milestone is like that, because $n$ is not divisible by $n+1$. Therefore the voice is a new end.
:::

## The notebook of the chapter

The soup needed another quarter of an hour, and Alice wrote the chapter on the back of Bernard's bill.

| Tale | The question | What one writes down | What becomes of it | Take care |
|---|---|---|---|---|
| The address | Who is a neighbour? | Districts that ask at finitely many doors, $\prod_iU_i$ | Compact rooms make a compact palace | If a district asks at all doors, it fails |
| The voice | How does one find somebody whom nobody can see? | The answers for each door, $p_i(\mathcal U)\to x_i$ | Together they are an address that the voice settles at, $\mathcal U\to x$ | The voice need not stand at $x$ |
| The socks | Is somebody at home if no room is empty? | One thing out of each room, $x_i\in X_i$ | It is an axiom, and Tychonoff's theorem gives it back | For Hausdorff rooms the ultrafilter lemma is enough |
| The floor | Can one go from all finite parts to the whole? | For each finite part, the closed set of all that are right there, $C_F$ | They have a common point | Each rule asks at finitely many doors, and the rooms are compact |
| The road | Where does a road without ends end? | One shade for each painting, $e(x)=(u(x))_u$ | The thread and all that it comes near to, $\beta X=\overline{e(X)}$ | Shades stay between $0$ and $1$, and one needs enough paintings |

Below the table she wrote what the five have in common. Whoever looks for something infinite makes a door for each question about it. Suppose that for any finite number of doors there is an answer that fits. Then, if the rooms are compact, there is one that fits at all doors at once, and nobody has to walk the corridor for it.

::: {.verse}
**The Kitchen**

| The corridor is far too long
|     To knock at every door.
| One knocks at three, and comes along
|     To supper after four.
|
| If every room goes in the case
|     And every few agree,
| Then there is someone in the place
|     Whom we shall never see.
:::

They were still eating when the postman knocked. He had the slippers. They had come at last, he said, and he had delivered them with the greatest care, according to the address, of which he had read three lines. So everybody who agreed with the old lady at three doors had got a pair, and that was infinitely many people, and all of them were very pleased.

![Figure 4. The postman read three lines. Everybody who agrees with the old lady at these three doors has new slippers.](figs/04-en.svg)

The old lady put on hers. In that case, she said, she could have stopped writing on Monday.

## The next door

In the morning Bernard carried the palace down into the valley. The suitcase was no heavier than before. The old lady sat on the sledge with her slippers on, on the way to the sea, and waved until one could not see her any more.

At the foot of the mountain lies a village, and in its only street Oliver stopped so suddenly that Alice walked into him. In a shop window lay rulers. In all his time in Topolia nobody had been able to sell him one. There were short ones and long ones, round ones, one for the curve of an egg, and one in a glass case with no marks on it at all.

![Figure 5. The shop window at the foot of the mountain.](figs/05-en.svg)

The man behind the counter was called Nagata. He asked what they wanted to measure. Oliver said that he had a palace with infinitely many doors and a lamp behind each. That one, said the ruler maker, would be no trouble, since it even fits on a strip of paper. Then he looked at the suitcase, in which there were also a foggy room and a road with more ends than a line has points, and he scratched his head. Which worlds can be measured after all?
