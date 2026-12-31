---
title: Where Does a Round Table Begin?
form: 2
quote: "Five times they stood up, and six times they sat down. In fifty years I have never cooked a soup that had to wait for arithmetic."
by: "The cook of the signal tower"
---

Six captains were invited to dinner at the signal tower, and each of them answered that he would come if he got the best seat. Fendrisk thought about this for a whole night. In the morning he had the long table carried down the stairs and a round one rolled up. A round table has no end, so nobody can sit at the end of it, and all six said that they would come.

Now one thing was left to settle, and that was who should sit beside whom. Fendrisk does not leave such a thing to chance. He numbered the six chairs, called the captains A, B, C, D, E and F, and calculated: six captains for the first chair, five for the second, and so on, which makes $6!=720$ plans. The captains were to try all of them, and then they were to choose. He began with the plans that are easy to carry out.

The soup came, and he blew his whistle. "EVERYBODY MOVES ONE CHAIR ON!" he shouted. The captains stood up, moved on by one chair and sat down again. Captain A looked to his left, and there sat Captain B. Captain A looked to his right, and there sat Captain F. It had been the same before the whistle. It was the same after the next whistle too, and after the sixth plan the soup was cold.

![Figure 1. The first six plans of Fendrisk. The small numbers belong to the chairs, and Captain A is orange. Everybody faces the table, so the man on the left is always the next one clockwise.](figs/01-en.svg)

::: {.verse}
**The Captains Move On**

| They rise from their chairs and move on by one place,
| And each of them looks for a different face.
| But left sits the same man, and right sits the same,
| And cold is the soup that was hot when it came.
:::

## What is a dinner?

Alice counted what had really changed. All chairs are alike, and their numbers stand only on Fendrisk's paper. What a captain notices is the man on his left and the man on his right. So let us count two plans as the same dinner if every captain has the same neighbour on his left and the same neighbour on his right in both of them. This happens when one plan becomes the other by a turn, that is, if all captains move on by the same number of chairs. It happens in no other case, for once it is known who sits on the left of A, who on the left of that man, and so on round the table, nothing is left open but the chair on which A sits.

One dinner is therefore a ring of six captains, and a plan is such a ring read from chair 1. How many plans show the same ring? Captain A can sit on any of the six chairs, and this gives six plans. They are all different, because A sits on another chair in each of them. This is true for every ring, so all the piles are equal, and there are

$$\frac{6!}6=\frac{720}6=120$$

dinners. For fewer guests the same reason gives smaller numbers. With $n$ guests there are $n!$ plans, and each dinner is shown by $n$ of them.

| Guests $n$ | Plans $n!$ | Plans for one dinner | Dinners |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 2 | 2 | 2 | 1 |
| 3 | 6 | 3 | 2 |
| 4 | 24 | 4 | 6 |
| 5 | 120 | 5 | 24 |
| 6 | 720 | 6 | 120 |

![Figure 2. All dinners for four guests. Under each table stand its four plans, read from chair 1, 2, 3 and 4.](figs/02-en.svg)

A crew of four stood on 24 lists, the word BANANA was shown by 12 orders of the flags, and a dinner is shown by 6 plans. The same rule was used each time. **The division rule** says: if a number of lists is sorted into piles, so that each pile stands for one thing and each pile has exactly $d$ lists, then the number of things is the number of lists divided by $d$.

## Captain A sits down first

Oliver was hungry, and he looked for a way that was over sooner. He asked Captain A to sit down, on any chair he liked. Since all chairs are alike, this changes nothing. But from now on the table has a beginning. There is a first chair, the one on the left of A, then a second, a third, a fourth, and the fifth is the one on the right of A.

For the first of these chairs there are five captains to choose from, for the next four, then three, two and one. This makes $5!=120$ orders, and two different orders are two different dinners, since they differ in some chair counted from A.

![Figure 3. Captain A sits, and the other chairs count from him. Each chair shows how many captains are left for it. A faces the table, so his left is on the right side of the drawing.](figs/03-en.svg)

So nothing had been counted too often, and nothing had to be divided. For $n$ guests this way gives $(n-1)!$ dinners, and that agrees with the division, for $\frac{n!}n=(n-1)!$.

## One pair of glasses

Captains B and C own one pair of glasses between them, and they wanted to sit side by side because of the menu. In how many of the 120 dinners do they?

Think of the two as one guest, who sits on a bench instead of a chair. Then there are five guests, and they can sit in $4!=24$ ways. On the bench B can sit on the left of C or on the right, and so each of the 24 ways gives two dinners. That makes $24\cdot2=48$.

![Figure 4. Two captains on a bench are one guest at first. Then the two can sit on the bench in two orders. They too face the table.](figs/04-en.svg)

In the other $120-48=72$ dinners the two do not sit side by side. To count these directly is more work than to count the others and take them away.

## The table in the lid

The soup stood in a silver pot, and in its shining lid one saw the whole table once more. Alice looked into it and was surprised. In the lid B sat on the right of A, and F sat on his left. Everybody had the same two neighbours as before, but on the other sides.

Is this the same dinner? That depends on what one counts. Up to now left and right were two different things. If one only asks who sits beside whom, a dinner and its mirror image count as one. The 120 dinners then lie in piles of two, and 60 are left.

![Figure 5. A dinner and its mirror image. Each captain has the same two neighbours, but left and right are exchanged.](figs/05-en.svg)

Before dividing one has to ask again whether the piles are equal. Could a dinner be its own mirror image? Then every captain would have the same man on his left and on his right. With two guests this is so, and with three or more it cannot be, because the two neighbours are two different people. So the number of dinners without left and right is $\frac{(n-1)!}2$, but only from $n=3$ on. In Figure 2 each table in the upper row has its mirror image below it, and the 6 dinners become 3.

## Four lamps on a turning tray

It had become dark, and the last question was put on the table by the cook. It was a round tray that can be turned, with four lamps on it. Each lamp has a red glass or a white one. If the four places on the tray had numbers, there would be $2^4=16$ patterns. But the tray turns, and patterns that become one another by a turn are the same ring of lamps. "SIXTEEN DIVIDED BY FOUR!" Fendrisk shouted. "FOUR!"

Alice drew them all and sorted them, and there were six.

![Figure 6. The 16 patterns of the four lamps, in six piles. The piles do not have the same size.](figs/06-en.svg)

It was the condition of the division rule that had been forgotten. The captains are six different men, so that each turn changes the plan. Lamps can be alike. If all four are white, no turn changes anything, and this pattern lies in its pile alone. If red and white alternate, there are two patterns in the pile. Only three of the six piles have the full four.

One can save the division all the same. A small pile has fewer patterns, but more turns leave them unchanged, so we count these turns as well. For each turn we ask how many of the 16 patterns look the same after it as before. A turn by one place gives each lamp the place of its neighbour, so that nothing changes only if all four are alike, and that is true for 2 patterns. The same holds for a turn by three places, which is a turn by one place backwards. After a turn by two places each lamp stands where the opposite one was. So opposite lamps must be alike, and the two pairs can be coloured in $2\cdot2=4$ ways.

| Turn by | What must be alike | Patterns that stay the same |
|---|---|---|
| 0 places | nothing | 16 |
| 1 place | all four lamps | 2 |
| 2 places | opposite lamps | 4 |
| 3 places | all four lamps | 2 |

Make a tick for each pattern and each turn that leaves it unchanged. There are $16+2+4+2=24$ ticks. Now look at them pile by pile. In a pile with four patterns each has one tick, for the turn by 0 places. In the pile with two patterns each has two ticks. A pattern that lies alone has four. Each pile, whether large or small, has four ticks, and so there are $\frac{24}4=6$ piles.

![Figure 7. A tick means that the turn leaves the pattern unchanged. Each pile has four ticks.](figs/07-en.svg)

Is it so for every ring? Take the pattern in which red and white alternate. The tray has $n=4$ places, and after $d=2$ places the pattern looks for the first time as at the start. Its pile has 2 patterns, each of them has $\frac42=2$ ticks, and $2\cdot2=4$.

Now let $n$ and $d$ be any such numbers. On the way through the $d$ places the pattern looks different each time. For if it looked the same twice, the turn between these two moments would leave it unchanged, and it would have been back before $d$ places. So the pile has $d$ patterns. From the start the pattern needs $d$ places to come back, and then it needs $d$ places again. So it is back after $d$, $2d$, $3d$ places and so on, and never in between. After $n$ places the whole tray is back, so $n$ is a multiple of $d$, and $\frac nd$ of the $n$ turns leave the pattern unchanged. The pile has $d$ patterns with $\frac nd$ ticks each, and $d\cdot\frac nd=n$. So we may divide the number of ticks by $n$, even if the piles are not equal.

## The road so far

![Figure 8. From the round table to the tray with the lamps.](figs/08-en.svg)

A round table begins nowhere. Either one counts all plans and divides by the number of chairs, or one lets one guest sit down and counts from him. With lamps, which can be alike, one first counts what a turn leaves unchanged.

The captains ate, and the cook had warmed the soup. Fendrisk sat a little apart and wrote on small pieces of paper what had been asked since the morning on which the hay came: things in a row and things in a ring, with order and without it, all different or some of them alike. He has a cabinet with twelve drawers, and he likes it if each thing has its drawer. How many kinds of such questions are there, and are twelve drawers enough?

## The mathematical secret

> **The division rule.** If lists are sorted into piles, each pile stands for one thing and each pile has $d$ lists, then
>
> $$\text{number of things}=\frac{\text{number of lists}}d$$
>
> **Round table.** If a turn of the table changes nothing, $n$ different guests can sit there in $\frac{n!}n=(n-1)!$ ways. If a mirror image counts as the same too, there are $\frac{(n-1)!}2$ ways, for $n\ge3$.
>
> **Ring with like things.** The piles can have different sizes. For each of the $n$ turns, by 0 places up to $n-1$ places, count the patterns that it leaves unchanged. Add these $n$ numbers and divide by $n$. The result is the number of rings.

*How to read the signs.* $n$ is the number of chairs, of guests or of places on the tray, and $d$ is the size of a pile. The turn by 0 places leaves all patterns unchanged and is counted too.

*Why it is true.* Different guests have $n$ different plans for each ring, one for each chair on which the first guest can sit. A pattern with like things can have fewer. But a pattern with a small pile is left unchanged by more turns, and in each pile the ticks add up to $n$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The division rule | Six plans and one cold soup | To count things that were counted equally often |
| One guest sits first | Captain A gives the table a beginning | A second way without division |
| Two side by side | One bench for one pair of glasses | Guests, books or digits that must stay together |
| Mirror image | The table in the lid of the pot | Chains and bracelets that one can turn over |
| Unchanged patterns | Four ticks for each pile | Rings in which things can be alike |

## Think about it

1. Five friends sit at a round table, and two of them want to sit side by side. In how many ways can they do it?
2. In how many of the 120 dinners does Captain D sit exactly opposite Captain A?
3. A tray has three places, and each lamp is red or white. Why can the number of rings not be $\frac{2^3}3$? How many rings are there?

::: {.answers}
**Answers.** 1. The two are one guest at first. Four guests sit in $3!=6$ ways, and the two have 2 orders, so there are 12 ways. 2. Let A sit down first. Then D has only one chair, and the other four captains have $4!=24$ orders. So it is 24 of the 120. 3. $\frac83$ is not a whole number. The piles are not equal, because three red lamps lie alone and three white ones too. The turn by 0 places leaves 8 patterns unchanged, and the turns by 1 and by 2 places leave 2 each. This gives $\frac{8+2+2}3=4$ rings: no red lamp, one, two or three.
:::

## History notes

**Names in a ring.** If names stand below one another on a complaint, one of them is the first, and its owner can be taken for the leader. The "Weekly Journal" of January 1730 describes what sailors did about it. They signed their names round a circle, so that the paper did not give the leader away, and such a paper was called a round robin. A ring has no first place, and here somebody was glad of it. The well-known story that the word comes from a French ribbon has no old document behind it.

*Source: The Phrase Finder, "Round robin", phrases.org.uk, with the text from The Weekly Journal, January 1730.*

**A lemma with the wrong name.** The rule with the unchanged patterns is often called Burnside's lemma. A lemma is a small theorem that helps to prove others. William Burnside printed it in 1897 in his book on groups (all turns of a tray together are a group), and he wrote there that it comes from Georg Frobenius, who published it in 1887. In 1979 Peter Neumann therefore wrote an article with the title "A lemma that is not Burnside's". As a student in Cambridge Burnside had once moved to another college, and the reason was a boat: he was not good enough for the first crew of the old college, but he was for that of the new one.

*Source: MacTutor, "William Burnside"; W. Burnside, Theory of Groups of Finite Order, Cambridge 1897, sections 118 and 119, Project Gutenberg, book 40395.*
