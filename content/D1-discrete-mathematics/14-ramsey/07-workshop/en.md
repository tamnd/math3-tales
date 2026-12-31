---
title: The Kitchen After the Guests Have Gone
form: 2
quote: "Forks to the left, spoons to the right, and guests who know each other out by the back door."
by: "A note on the kitchen door"
---

On Friday morning the dining room was empty, and the kitchen was full. The last soup plates stood in the sink, nine burnt candles lay in the bread basket, and in the hall one could still hear the endless guest list coming through the letter box. The hostess was asleep. On the kitchen table she had left forks, a striped tea towel, a coin and two pencils, for anybody who wants to go on.

## The laboratory

### 1. A plan of your own

In the first tale the hostess made forty lists. Now it is your turn. Here are the dots, and all lines are still grey. A red full line means that two guests know each other, and a blue dashed line means that they are strangers.

::: {.play #table-plan}
![](figs/01-en.svg)

**Give each line a colour, and get as few trios as you can.** Begin with five guests, then take six, and then seven. Before you start with seven, write down how many trios you expect in your best plan.

On paper it goes like this. Draw the dots, take a red pencil and a blue one, and count the trios at the end. Two people can make a game of it, on six dots. One has the red pencil and the other the blue one, and they take turns and draw one line each time. Whoever first completes a trio in his own colour has lost.
:::

The best results stand at the end of the answers. Do not look there before you have a plan for seven guests.

### 2. Forks on a tea towel

Take a tea towel with nine stripes, or draw nine lines on a sheet of paper, and take a handful of forks. Each stripe has room for one fork. The rule is like the one of the candles, but there is only one colour now: no three forks may lie at equal distances, so that the middle one is halfway between the two others. An empty stripe is only a place without a fork.

![Figure 1. Forks on the stripes 1, 2 and 4. A fork on stripe 3 is not allowed, because 1, 2 and 3 have equal distances.](figs/02-en.svg)

How many forks can you lay? One way is to be greedy. Go from left to right, and lay a fork on each stripe where the rule allows it. Try this first, and write down the number. Then look for a better way. And who has a longer towel can do the same with 14 stripes.

### 3. A coin makes the plan

In the fourth tale Oliver had the idea of throwing a coin for each line. Do this for six guests. Write the 15 lines under each other, AB, AC, AD and so on down to EF. Throw a coin for each line. Heads is red, and tails is blue. Then draw the plan and count its trios.

![Figure 2. Fifteen throws and the plan that came out. It has three trios: A, B, C in red, and B, D, E and C, D, E in blue.](figs/03-en.svg)

The next throws give another plan with another number. Make five plans, add up their trios, and divide by 5. The result is called the **mean** of the five numbers. Which mean do you expect if one makes a great many plans? There are 20 groups of three guests, and that is all you need for a guess.

## Puzzles

Most of them are short. Puzzles 5 and 7 take longer, and puzzle 6 is the hardest.

1. Among six guests the admiral is a stranger to B, C and D. So far there is no trio. Which colours must the lines BC, BD and CD have, and what follows?
2. In the game with two pencils, why can it never happen on six dots that all lines are drawn and nobody has lost? Can it happen on five dots?
3. The hostess fears three guests who know each other, or five strangers. Use the split of the second tale and the numbers $R(2,5)=5$ and $R(3,4)=9$ to find a number of guests that is surely large enough.
4. There are 17 guests, and each pair are friends, strangers or cousins. The dentist has 5 friends and 5 cousins among them. How many strangers are there for him, and how do you find a trio among all the guests?
5. Five guests, and the hostess fears three of a kind. How many plans are there? How many stamps are there, if each group of three puts a stamp on each plan in which it has one colour? What does the count say?
6. How many trios must seven guests have at least, whatever the plan is? First play with seven dots. Then try to prove your number with the mixed corners of the first tale.
7. Put the cards 1 to 8 into two heaps. No heap may have two different cards and also the card with their sum. So 1, 2 and 3 may not lie together, but 1 and 2 may, because nobody takes a second helping.
8. On the endless guest list two guests know each other if their numbers differ by less than ten. How large is the largest group in which all know each other? Is there an endless group of a kind?
9. What was known in 2026 about parties of 42, 44 and 46 guests? Say for each of them whether five of a kind were certain there, whether they could be avoided, or whether nobody knew.

::: {.answers}
**Answers.**

1. All three must be red. If one of them were blue, its two guests and the admiral would be a blue trio. But then B, C and D are a red trio. So one cannot avoid a trio.
2. A plan for six guests always has a trio. Somebody drew its last line, in his own colour, and has lost. On five dots it can happen. Each player draws five lines, and one gets the ring and the other the star.
3. One guest sorts the others. In the room of his friends 5 are enough, and in the room of his strangers 9 are enough. So $5+9=14$ guests are surely enough. The survey of 2026 says that 13 are too few, which we take on trust.
4. He has $16-5-5=6$ strangers. If two of these six are strangers to each other, they are a trio with him. If not, their lines have only two colours, friends and cousins, and among six guests with two colours there is a trio.
5. There are 10 lines, so there are $2^{10}=1024$ plans. There are 10 groups of three. Each has one colour on $2\cdot2^7=256$ plans, which makes 2560 stamps. That is more than the number of plans, so the count says nothing. A good plan exists all the same: the ring of the first tale. A program that looks at all 1024 plans finds 12 without a stamp.
6. A guest with $r$ red lines has $r(6-r)$ mixed corners, and that is at most $3\cdot3=9$. All seven cannot have 9, since then there would be $7\cdot3=21$ ends of red lines, and the number of ends is even. So one guest has at most $2\cdot4=8$, and all together have at most $6\cdot9+8=62$. Each harmless group uses two, so there are at most 31 harmless groups. Seven guests have 35 groups of three, and $35-31=4$. So there are always at least four trios, and Figure 3 shows a plan with just four.
7. One heap has 1, 2, 4 and 8, the other has 3, 5, 6 and 7. In the first heap the sums are 3, 5, 6, 9, 10 and 12, and none of these cards is there. In the second the smallest sum is $3+5=8$. There is no other way. With nine cards it is impossible, as a program has found.
8. The largest group of friends has 10 guests, for example 1 to 10. For strangers there is an endless group: 1, 11, 21, 31 and so on.
9. With 42 guests five of a kind can be avoided, because such a plan is known. With 46 they are certain. For 44 nobody knew it. That does not mean that it cannot be found out.

**The plans.** With five guests one can get 0 trios, with six 2, and with seven 4. Figure 3 shows such plans. The first tale gives the reason for six, and puzzle 6 the reason for seven.

**The forks.** On nine stripes the greedy way lays forks on 1, 2, 4 and 5. Then each of the stripes 6, 7, 8 and 9 is forbidden, and it ends with four forks. Five are possible, for example on 1, 2, 4, 8 and 9, and a program found that six are not. On 14 stripes the greedy way goes on after the gap, with 10, 11, 13 and 14. That makes eight forks, and the program found that nobody can do better.

**The coin.** The mean is 5. The three lines of a group can be coloured in 8 ways, and 2 of the 8 are in one colour. So each group is a trio in a quarter of all $2^{15}=32\,768$ plans, and that is in 8192 plans. Now count the trios of all plans together, one group after the other: $20\cdot8192=163\,840$. The groups share lines and often lie in the same plan, but this does not disturb the count. A plan with three trios is simply counted three times, once for each of them. Divided among all plans, this gives $\frac{163\,840}{32\,768}=\frac{20}4=5$ trios.
:::

![Figure 3. Plans with 0, 2 and 4 trios. In the plan for seven guests the red trios are A, B, C, then D, F, G and E, F, G, and the blue one is C, D, E.](figs/04-en.svg)

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| When are three of a kind certain? | From 6 guests on, because three of the five lines at one guest have the same colour | A ring that is good for 5 is no pattern for 6 |
| And larger groups? | $R(s,t)\le R(s-1,t)+R(s,t-1)$, so there is always a number that is large enough | This is an upper bound. $R(4,4)$ is 18, and $R(5,5)$ is open |
| And more colours? | Look through glasses that make two colours alike, or sort at one guest: 17 for three colours | The numbers grow fast |
| How does one show that a good plan exists? | Count the stamps. If there are fewer stamps than plans, a plan is clean | With more stamps than plans the count says nothing |
| What have numbers to do with guests? | The distance of two guests is a plate, and a trio is a sum trap | The proof with guests gives 16 plates, and the true number is 14 |
| What if there is no end? | An endless group of a kind, one guest at a time | Groups of any size are not yet an endless group |

::: {.verse}
**When the Lights Are Out**

| The chairs are standing on their heads,
|     The candles all burnt down.
| The guests are sleeping in their beds
|     In every part of town.
|
| Wake any six. Among them all
|     Three friends are to be found,
| Or else three strangers in the hall
|     Look silently around.
|
| Wake eighteen, and there must be four,
|     All strangers or all friends.
| For five of them you need some more,
|     And there our knowledge ends.
:::

## The next door

At noon the hostess came down in her dressing gown and found a plan on the table. Oliver had made it with a coin while he waited for the kettle. It was for a party of a million guests, and it was not quite finished.

Professor Abel told him that he need not worry. Forty of a kind would hardly turn up in it. A good plan must exist, because the bad ones are too few, and they are so few that a coin will probably miss them all.

Alice wrote down the words "few", "hardly" and "probably", one under the other. In the whole chapter they had proved what is certain. But a coin promises nothing, and still the professor had said this as calmly as if it were a sum. In the third experiment there had been such a number too. No plan has to have five trios, and yet five is what one should expect.

The hostess was looking out of the window. On Saturday she wanted to hang six tablecloths out to dry, and she asked whether it would rain. The professor said: "Probably not." Alice put this word on her list as well. Can one calculate with "few" and "probably"?
