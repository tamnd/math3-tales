---
title: Friends, Strangers and Cousins
form: 2
quote: "I always know at once who is a cousin of mine. It is the one who opens my cupboards."
by: "The hostess, while she counted the spoons"
---

The great-aunt asked everybody at the door the same question. "On which side?" she asked, and whatever the answer was, she nodded as if she had feared it.

It was the third Thursday, and the family had come, together with their friends. The hostess had to draw a third kind of line. She made a rule for it. Whoever is related counts as a cousin, even if the two have known each other all their lives. For all other pairs the old question is asked: have they met before or not? So each pair has exactly one of three colours. A red full line means that they know each other, a blue dashed line that they are strangers, and a purple dotted line that they are cousins. A family has two sides, so a cousin of my cousin need not be a cousin of mine. He can be a perfect stranger. Any plan with three colours can come through the door.

![Figure 1. Three kinds of lines. The guest at the bottom has a cousin on each side of the family, and these two have never met.](figs/01-en.svg)

The fear is now threefold: three friends, three strangers, or three cousins, who would talk about grandmother's silver until midnight. Is there a number of guests for which such a trio must come, whatever the plan is? Oliver thought that with three colours one could perhaps always escape. He had a reason. In the first tale each of six guests had five lines, and with two colours three of the five had to be alike. With three colours, five lines can be two red, two blue and one purple. So at six guests the old proof breaks down, and nobody has promised that it works later.

If there is such a number, we call the smallest one $R(3,3,3)$, with one 3 for each colour.

## The glasses of the great-aunt

The great-aunt wore dark glasses, and through them blue and purple look the same. As for the dashes and the dots, she put them down to bad ink. When the hostess showed her the plan, she saw a drawing with two kinds of lines: red ones and others.

A drawing with two kinds of lines is a thing that we understand. In the last tale each number $R(s,t)$ turned out to exist. This time we ask for three guests with red lines only, or for six guests with other lines only. That is $R(3,6)$. The table of the last tale ended at five strangers, so we add one cell to its row for three friends. The cell above is $R(2,6)=6$ and the cell on the left is 15, so $R(3,6)$ is at most $6+15=21$.

Now invite 21 guests, with any plan in three colours, and let the great-aunt look at it.

| What she sees through her glasses | What there is without the glasses | So there is |
|---|---|---|
| three guests with red lines only | the same three guests | a red trio |
| six guests with no red line among them | six guests with only blue and purple lines | a blue or a purple trio |

The second row is the point of the matter. She takes the glasses off, and among these six guests there are two colours. But six guests with two colours are the dinner of the first tale. There it was red and blue, and now it is blue and purple, and the proof never asked for the names of the colours. So there is a trio, and $R(3,3,3)\le21$.

![Figure 2. Six guests without a red line, seen through the glasses and without them. On the right a purple trio is marked.](figs/02-en.svg)

With four colours we need a second pair of glasses. The first pair turns four colours into three, the second one turns three into two. So for each number of colours, and for each size of the groups, some party is large enough. Oliver's hope is gone, and he took it well.

::: {.verse}
**Advice from a Great-Aunt**

| "Too many colours?" said the aunt.
|     "Then put these glasses on your nose.
| If blue and purple look the same,
|     Just two are left, as each child knows.
|
| "You see six guests without a red?
|     Then take the glasses off once more:
| Two colours for six guests are left,
|     And you have met that case before."
:::

## Sixteen lines

With the glasses on one sees less, and the price for this is too many guests. We find a better number than 21 if we divide the party at one guest, as the admiral did.

All seventeen new chairs are taken. The cellist stands at the foot of the stairs and looks at the other 16 guests, so she has 16 lines. Suppose that no colour comes more than five times. Then there would be at most $3\cdot5=15$ lines. So one colour comes at least six times. Say it is purple: at least six of the guests are her cousins.

Now look at six of these cousins. Are two of them cousins of each other? Then these two and the cellist are a purple trio. Is no pair of them related? Then the six have only red and blue lines among themselves. Six guests and two colours are the first tale again, and there is a red or a blue trio. If the colour that comes six times is red or blue, the same words work with the names exchanged.

![Figure 3. Above: sixteen lines at one guest, and only three colours. Below: the two cases for the six cousins of the cellist.](figs/03-en.svg)

So 17 guests are enough:

$$R(3,3,3)\le17$$

## Sixteen place cards

What if the hostess sends one guest home? Then each guest has 15 lines, and 15 is just five and five and five. No colour has to come six times, so this proof stops here. That does not yet show that a trio can be avoided. For this we need a plan for 16 guests, and it has 120 lines.

Alice did not want to colour 120 lines one by one. She used the place cards. On each card the hostess had painted four signs, and each sign was a full dot or an empty ring. There are $2\cdot2\cdot2\cdot2=16$ such cards, one for each guest.

Take two cards and write down the places where they differ. The card "full, empty, empty, full" and the card "full, full, empty, empty" differ at places 2 and 4. We write this pattern as 2,4. Two different cards differ somewhere, and there are 15 possible patterns. Alice put them into three lists, and the list of the pattern gives the colour of the line. She found the lists by trying. Whenever three cards made a trio, she moved a pattern to another list, until no trio was left.

| Colour of the line | Patterns: the two cards differ at these places |
|---|---|
| red, know each other | 1 or 2 or 3 or 4 or 1,2,3,4 |
| blue, strangers | 3,4 or 2,4 or 2,3,4 or 1,3 or 1,3,4 |
| purple, cousins | 2,3 or 1,4 or 1,2 or 1,2,4 or 1,2,3 |

Why is there no trio? Look at three guests X, Y and Z. Suppose that X and Y have the pattern 2,4, and Y and Z the pattern 3,4. Where do X and Z differ? At place 2 the sign changed once, and at place 3 too. At place 4 it changed twice, so it is again what it was. So X and Z have the pattern 2,3. This is how two patterns combine: we keep each place that stands in just one of them.

![Figure 4. Three place cards. A place where the sign changes twice is back at the beginning.](figs/04-en.svg)

So a trio needs two patterns of one list that combine to a third pattern of the same list. In the red list this cannot happen. Two single places combine to a pattern of two places, and 1,2,3,4 with a single place gives a pattern of three. The red list has neither. The blue list has ten pairs, and the purple list has ten. Figure 5 shows what they give, and no result is in the list of its pair.

![Figure 5. All pairs of the blue list and of the purple list. No pair combines to a pattern of its own list.](figs/05-en.svg)

So there is a plan for 16 guests without a trio, and 16 are not enough. We have seen at the stairs that 17 are. Both halves are there:

$$R(3,3,3)=17$$

![Figure 6. Sixteen guests with their cards. On the left are all lines of one guest, five of each colour. On the right are all forty red lines. They join cards that differ at one place or at all four.](figs/06-en.svg)

## And a fourth colour

The great-aunt knew a fourth kind of pair: people who owe each other money. We divide at one guest again. If 66 guests come, each one has 65 lines. Four colours with 16 lines each would make only 64, so one colour comes at least 17 times. Either this colour comes once more among these 17, or three colours are left for 17 guests. In both cases there is a trio.

| Colours | Lines of one guest | Surely enough | Smallest number |
|---:|---|---:|---|
| 1 | $2=1\cdot1+1$ | 3 | 3 |
| 2 | $5=2\cdot2+1$ | 6 | 6 |
| 3 | $16=3\cdot5+1$ | 17 | 17 |
| 4 | $65=4\cdot16+1$ | 66 | 51 to 62 (survey of 2026) |

With one colour any three guests are a trio. In each later row the number of lines is just so large that one colour must lead to as many guests as the row above asks for. The last cell is on trust again, and it shows that the split does not always hit the true number.

## The road so far

![Figure 7. From three colours to two, and back again.](figs/07-en.svg)

The family left at eleven, with one umbrella too many. On the table lay a letter from the town hall. Next year's city ball should have a new plan, with friends and strangers only, but for more guests than any dining room can hold. For a plan of that size nobody has enough paper. Can one be certain that a good plan exists, although nobody has ever seen it? That is the next story.

## The mathematical secret

> **Definition.** For $r$ colours, $R(k_1,\dots,k_r)$ is the smallest $n$ such that each colouring of the lines of $K_n$ with these colours has, for some colour $i$, a group of $k_i$ points with all lines in the colour $i$.
>
> **Theorem.** This number exists for each $r$ and all $k_1,\dots,k_r$. For $r\ge3$ it is at most
> $$R(k_1,\dots,k_{r-2},m)\quad\text{with}\quad m=R(k_{r-1},k_r).$$
>
> **Proof.** Look at the last two colours as if they were one. Then there are $r-1$ colours. Either there is a group in one of the first colours, or there are $m$ points with only the last two colours among them. By the meaning of $m$, these points hold a group in one of the two.
>
> **Triangles.** Let $T_r=R(3,\dots,3)$ with $r$ colours. Then $T_1=3$ and
> $$T_r\le r\,(T_{r-1}-1)+2.$$
> The first bounds are 3, 6, 17, 66, and $R(3,3,3)=17$.

How to read the signs: $k_i$ is the size that we fear in the colour number $i$. The dots mean "and so on". In the theorem the first $r-2$ sizes stay as they are, up to $k_{r-2}$, and the one number $m$ takes the place of the last two. In the formula for $T_r$ one guest has $r\,(T_{r-1}-1)+1$ lines, one more than $r$ colours can take with at most $T_{r-1}-1$ lines each.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Three colours | Friends, strangers and cousins | Pairs that can stand in more than two relations |
| See two colours as one | The dark glasses of the great-aunt | Lead a new question back to an old one |
| Split with three colours | Sixteen lines at the foot of the stairs | Find a better number than with the glasses |
| Plan with a rule | Place cards with four signs | Test 120 lines with three short lists |
| Combine two patterns | A sign that changes twice is as before | See why no trio appears |

## Think about it

1. The hostess fears three friends, three strangers, or two cousins. How many guests are enough, and what is the smallest number $R(3,3,2)$?
2. Two cards have the pattern 1,2,4, and the second and a third card have the pattern 1,4. What is the pattern of the first and the third card, and which colours have the three lines?
3. Suppose that $T_4$ is 62. How many guests would then surely be enough for five colours?

::: {.answers}
**Answers.** 1. If there is one pair of cousins, the fear has come true. If there is none, only two colours are left, and then six guests are enough. The ring and the star for five guests have no cousins, so five are not enough. $R(3,3,2)=6$. 2. The places 1 and 4 stand in both patterns, so only place 2 is left. The lines are purple, purple and red. 3. $5\cdot(62-1)+2=307$.
:::

## History notes

**The man who never handed in a thesis.** The plan for sixteen guests was printed in 1955, in a paper by R. E. Greenwood and Andrew Gleason. During the Second World War Gleason worked for the navy of the United States and broke codes. Afterwards he became a fellow at Harvard, which allowed him to do research without a doctor's degree. He never took one, and later he was a professor at Harvard all the same. The paper with Greenwood also gives the numbers $R(3,4)=9$ and $R(4,4)=18$ of our last tale. For three colours the value 17 was the only one known beyond easy cases, until a computer proof in 2016 settled a second case with three colours, $R(3,3,4)=30$.

*Source: J. J. O'Connor and E. F. Robertson, "Andrew Mattei Gleason", MacTutor History of Mathematics; S. P. Radziszowski, "Small Ramsey Numbers", Electronic Journal of Combinatorics, DS1, revision 18, 24 April 2026.*
