---
title: The String That Turns
form: 2
quote: "They say that I go round in circles. I call it visiting."
by: "A long string"
---

The cat Euclid followed the end of the string, because he was sure that it was about to run away. The end was in Alice's hand, and so Alice walked, and Euclid walked behind her. At the other end walked Oliver. Between them a board lay on trestles, with its nails pointing up, and on each of its five nails hung a bell. "Against the clock," called Hadrisk, who kept the nails and the string in the old shooting gallery. "And nobody pulls. I still need those nails."

The rules were hers. The string is always straight, and it always lies against one nail. Round this nail it turns, against the clock, until it meets another nail. Then the bell of the new nail rings, the string lets go of the old nail, and now it turns round the new one, again against the clock. So it goes on, from bell to bell.

Where one begins is free: one chooses the first nail, and how the string lies there. Can one begin so that each of the five bells rings again and again, as long as one walks?

![Figure 1. The board from above, with five bells. Alice holds the front end of the string and Oliver the back end. The string lies against nail F.](figs/01-en.svg)

The nails hang where they hung on the wall, but D and G are missing, for Hadrisk had needed them for a shelf. No three are in one line, so the string never meets two new nails at once.

| Nail | A | B | C | E | F |
|---|---:|---:|---:|---:|---:|
| Squares to the right | 0 | 3 | 9 | 2 | 4 |
| Squares upwards | 1 | 0 | 1 | 5 | 3 |

Copy the five nails on squared paper and put a ruler against one of them. Turn the ruler as the string turns, and write down which bell rings.

## A start at the edge

Oliver began where one begins with a parcel, at the outside. He put the string against A so that all the other nails were on one side of it. They walked. B rang, then C, then E, then A, and then it began again with B.

After three rounds the bells of A, B, C and E had rung three times each. F had not rung once.

![Figure 2. The start at the edge. The string goes from A to B, to C, to E and back to A, and F always stays on its left.](figs/02-en.svg)

"Look what is to the left of the string," said Alice. A string has no left side by itself, but this one has a front end, the one that Alice holds. So one can stand behind it, look to the front, and say left and right. At the start all four other nails were on the left. When the string had passed on to B, all four others were on the left again. So the string went round the outside like the loop that Hadrisk pulls tight round her nails. It never came in, and F hangs inside. The note on the wall said: *Start at the edge. F silent.*

::: {.verse}
**The Silent Bell**

| Four bells went ringing round and round,
| The fifth one never made a sound.
| It hung inside and heard them ring
| And waited for a turn of string.
:::

"Then we start at F," said Oliver. That is sensible. But does F ring again after that? And do the others all have their turn?

## What happens when a bell rings

They laid the string against F so that it went up one square for each square to the right. A and E were now on the left, B and C on the right. Two and two.

They turned it, and B rang. What happened there is over in a moment, so we look at it slowly, in three positions.

![Figure 3. The string passes from F to B. Position 1 is just before the bell, position 2 is the bell, position 3 is just after it. The left side is shaded.](figs/03-en.svg)

In position 1 the string still turns round F. The back half comes nearer to B, and B is on the right. Left are A and E, right are B and C.

In position 2 the string touches F and B at the same time. This is the moment of the bell. Up to here it has turned round F, and from here on it turns round B. In this one moment two nails are on the string itself, and we do not count.

In position 3 the string turns round B, and F lies ahead of B. The front half moves on to the left, away from F, and so F is on the right now. Left are A and E, right are F and C.

B has left the right side, and F has come to the right side. All other nails have stayed where they were. So it is two and two again.

Is it always like that? There are only two ways to meet a nail. The string turns against the clock. So its front half moves towards the left side, and each nail that it meets comes from the left. The back half moves towards the right side, and each nail that it meets comes from the right.

| The new nail is met by | Where it was before | Where the old nail is afterwards | The count |
|---|---|---|---|
| the back half, as B after F | on the right | ahead, so the front half leaves it on the right | stays |
| the front half, as E after B | on the left | behind, so the back half leaves it on the left | stays |

![Figure 4. The other way to meet a nail. The string passes from B to E. Before, E is on the left. Afterwards B is on the left. The left side is shaded.](figs/04-en.svg)

Both times the old nail comes to the side from which the new one was taken. So with each bell the nails change, but the numbers on the left and on the right do not. What stays the same at each step of such a walk is called an **invariant**.

Yet this alone does not ring all the bells. Oliver's start at the edge kept its "four and none" just as faithfully, and F was silent. So what is special about two and two?

## One nail for each direction

Hold the string in one direction and do not turn it. Only push it across the board, from the upper left to the lower right. It meets the nails one at a time, and after each of them there is one more on its left.

| Nail that the string touches | E | A | F | B | C |
|---|---:|---:|---:|---:|---:|
| Nails on the left | 0 | 1 | 2 | 3 | 4 |
| Nails on the right | 4 | 3 | 2 | 1 | 0 |

In this direction there is exactly one nail with two and two, the third one that is met. And it is so in every direction in which the string does not lie on two nails at once. It is always the third one. Only which nail is the third, that depends on the direction.

![Figure 5. Five strings in one direction. The numbers say how many nails are on the left of each string. Only the string at F has the number 2.](figs/05-en.svg)

## One direction for each nail

Now we hold a nail and not the direction. Take C, at the far right. Lay the string against C so that all four others are on its left, and turn it round C by half a turn. Now it lies in the same place, but the front is where the back was, and all four are on the right. In between they have changed sides, one at a time: 4 on the left, then 3, then 2, then 1, then 0. So there was a direction with two and two.

It is the same with each nail. Before the half turn there is some number on its left. Afterwards there are as many on its right. If fewer than 2 were on the left before, then more than 2 are there now, or the other way round. And since the number changes only by one each time, it cannot jump over 2.

![Figure 6. The string turns round C by half a turn. Each number stands at the front end and says how many nails are on the left.](figs/06-en.svg)

Now everything is there. The walking string goes through all directions, and between two bells it has two and two all the time. When it comes to the direction in which C has two and two, then it must lie against C, for in this direction no other nail has it. The same is true for A, for B, for E and for F. And half a turn is enough. For if C has two and two in some direction, it also has two and two in the opposite one, with front and back exchanged, and each half turn comes to one of these two. So each bell has its turn in each half turn, and nobody has to walk to know it.

They walked all the same.

| Position | The string lies against | Left | Right |
|---:|---|---|---|
| 1 | F | A, E | B, C |
| 2 | B | A, E | C, F |
| 3 | E | A, B | C, F |
| 4 | F | A, B | C, E |
| 5 | C | A, B | E, F |
| 6 | A | B, C | E, F |
| 7 | F | B, C | A, E |

![Figure 7. The positions 1 to 6, each drawn with its nail and its left side shaded. After half a turn the string lies as in position 1, with front and back exchanged.](figs/07-en.svg)

Position 7 is position 1 with front and back exchanged. Half a turn has six bells, and F has two of them. In the third round Euclid caught the end of the string at last and sat down on it. For this case there was no rule.

Lines with the same number on both sides help to search through many points, for example the shops on a map. With each question "left or right?" half of the rest can be forgotten.

You recognise the method by a line that turns or moves. It passes the points one at a time, so count what is on its left and on its right. But it gives little if the count is chosen badly: with four and none everything stays the same too, and one learns only the nails at the edge.

## The road so far

![Figure 8. Six steps, from a silent bell to the reason why each bell rings.](figs/08-en.svg)

::: {.verse}
**Two and Two**

| Two to the left, to the right two more,
| And one I lean on besides these four.
| I meet a nail, I let one go,
| But two and two will stay, I know.
|
| Whichever way I point, it's true:
| One nail, no more, has two and two.
| And every nail, as I go round,
| Has such a way, and so is found.
:::

It had become dark in the gallery. Hadrisk lit a lamp, and it lit everything except the store room next door, which goes round so many corners that the light does not come after it. She unrolled a plan of the room. It had twelve corners. How many lamps does such a room need, if one may put them only in corners, and no spot is to stay dark?

## The mathematical secret

> Let $S$ be a set of $n\ge2$ points in the plane, no three of them in one line. A line with a direction turns against the clock round a point of $S$ until it meets another point of $S$. Then it turns on round that one, and so on. Such a line is called a **windmill**, and the point round which it turns is its **pivot**.
>
> **Invariant.** Just before and just after a change of the pivot the same number of points is on the left of the line.
>
> **Theorem.** Let $k=\lfloor\tfrac{n-1}{2}\rfloor$. If a windmill starts with exactly $k$ points on its left and with only its pivot on the line, then each point of $S$ is a pivot again and again, without end.

The signs $\lfloor\ \rfloor$ stand for the whole part of a number: leave out what is behind the decimal point. For $n=5$ is $k=2$, and for $n=6$ is $k=\lfloor2.5\rfloor=2$, with two points on the left and three on the right.

The reason is the one of the story. In each direction that is not parallel to a line through two points of $S$, exactly one point has $k$ points on the left of its line, namely the one in place $k+1$. For each point there is such a direction: if $j$ points are on the left, then after half a turn there are $n-1-j$, one of these two numbers is at most $k$ and the other at least $k$, and the count changes by one at a time.

One thing was not said in the story. The string could turn less and less at each bell and never come round. This does not happen. For $n=2$ it makes half a turn from each bell to the next. Let $n\ge3$. At a bell the string lies on two nails. Before it could lie on the same two again, it would have to make half a turn round one of them, and on this way it would pass over each of the other nails. So one of these rings first. Two bells in a row therefore belong to different pairs of nails, and the two directions differ, because no three nails are in one line. There are only finitely many pairs. So between two bells the string turns at least by the smallest angle between two such directions.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Left and right of a string | Stand at the back end and look to the front | To count without measuring |
| Invariant | The old nail goes where the new one was | To know something about a walk without an end |
| One nail for each direction | Push the string across the board, and the third nail has it | To know on which nail the string lies |
| One direction for each nail | Half a turn makes 4 and 0 out of 0 and 4, one at a time | To show that no nail is left out |
| A bad start | Four and none at the edge | To see that an invariant alone is not enough |

## Think about it

1. In position 2 of the table of positions the string lies against B, with A and E on the left. It meets E. Which nails are on the left afterwards, and why?
2. Seven nails hang on a board, no three in one line. With how many nails on the left should one start? What if there are six nails?
3. Oliver starts at F with one nail on the left and three on the right. Does he know from the story that every bell will ring?

::: {.answers}
**Answers.** 1. A and B. E was on the left and goes onto the string. B was on the string and lies behind E afterwards, so the back half leaves it on the left. 2. Three and three for seven nails. With six nails there are five others, so start with two on the left and three on the right. Three on the left and two on the right is as good, because it is the same start with front and back exchanged. 3. No. The story shows it only for two and two. For one and three one has to look: does each nail have a direction with one on the left? On this board it has, also F, and so all five bells ring. On a board with more nails a nail deep inside may have no such direction, and then it stays silent.
:::

## History notes

**The windmill of Amsterdam.** In July 2011 the International Mathematical Olympiad was held in Amsterdam, and its second problem has a line that turns round points and is called a windmill. The sheet lets it turn with the clock, and asks for a start with which each point is used infinitely many times. The solution needs no formula. The list of results has 563 contestants. Only 22 of them received all seven points for this problem, and 390 received none. The step that helps is the one with the bells: do not follow the line, but count what is on its two sides.

*Source: International Mathematical Olympiad 2011, [problems of the first day](https://www.imo-official.org/assets/documents/problems/2011/2011_eng.pdf), Problem 2, and the [list of results](https://www.imo-official.org/results/individual/year/2011/).*
