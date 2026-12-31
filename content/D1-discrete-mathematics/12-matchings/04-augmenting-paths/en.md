---
title: Everyone Moves Over by One
form: 2
quote: "At midnight I was asked to move over by one. I have now slept in two beds and dreamt one dream, and the dream is not finished."
by: "The youngest aunt"
---

At midnight somebody knocked at the door of the hall. It was the miller. He had walked for five hours, and he was very polite, and he wanted a bed.

The clerk took a candle and opened the bed book. Six camp beds stood in the hall, and five guests were asleep. So one bed was free, and one guest had come, and Oliver was already on his way to it with the pillow. But the free bed was bed 6, which stood in the draught, and the miller had a stiff neck. He could sleep in bed 1 or in bed 2. In these two lay aunts of the clerk.

| Guest | Beds that suit this guest | Lies in |
| --- | --- | --- |
| the eldest aunt | 1, 3 | 1 |
| the second aunt | 2, 3 | 2 |
| the youngest aunt | 3, 4 | 3 |
| the trombonist | 4, 6 | 4 |
| the watchmaker | 5, 6 | 5 |
| the miller | 1, 2 | nowhere |

![Figure 1. The hall at midnight. A thick line shows who lies where, and a thin line shows what would also suit the guest.](figs/01-en.svg)

The clerk did not like to wake people. "Can we not simply say that he came too late?"

## A chain of nightshirts

Alice knelt down beside bed 1 with the candle. The eldest aunt could also sleep in bed 3. There lay the youngest aunt, who could also sleep in bed 4. There lay the trombonist, and he could sleep in the draught, because he was used to wind. And bed 6 was free.

So she woke three people. The trombonist moved to bed 6. The youngest aunt moved to the bed that had been his, the eldest aunt moved to the bed of the youngest, and the miller lay down in bed 1, which was still warm. Nobody left the hall, everybody had moved over by one, and there was one sleeper more than before.

![Figure 2. The chain from the miller to the free bed. Above it before midnight, below it afterwards.](figs/02-en.svg)

How can one gain a bed only by moving people? The reason is in the ends of the chain. It begins at a guest without a bed, and it ends at a bed without a guest. Along it, two kinds of lines take turns. The first line is one that *could* be used, the next one *is* used, and so on, and the last one again could be used. So the chain has one line more of the kind that is not used. Here there are four of them and three used ones. If one swaps the two kinds, three pairs become four. The people in between lose a bed and get a bed. Only the two ends gain something, and they had nothing to lose.

::: {.verse}
**Midnight in the Hall**

| "Move over," said the candlelight,
|     "Move over, just by one."
| The aunt who had the warmest bed
|     Got up and wished for none.
|
| She took the bed of number three,
|     And three went on to four,
| And four went off into the draught,
|     And six was free no more.
:::

## Lanterns in rounds

Alice had been lucky with the first bed that she tried. How does one find such a chain in a hall with a hundred beds, without waking everybody twice?

The clerk had a row of small lanterns, and Oliver put them down in rounds. In the first round he put one beside each bed that suited the miller. Then he read in the bed book who lay there. In the next round he put a lantern beside each bed that suited one of *these* guests, if there was no lantern yet. And so he went on.

| Round | New lanterns at | Who lies there |
| --- | --- | --- |
| 1 | bed 1, bed 2 | the eldest and the second aunt |
| 2 | bed 3 | the youngest aunt |
| 3 | bed 4 | the trombonist |
| 4 | bed 6 | nobody |

Bed 3 would have suited both the eldest and the second aunt, but it got only one lantern. One more would have told him nothing new. On each lantern he wrote the name of the guest who had led him there. When a lantern stands beside a free bed, one reads these names backwards and has the chain.

![Figure 3. The lanterns in four rounds. The arrows show who led Oliver to which bed. The thin line was not needed.](figs/03-en.svg)

In such a search each guest is asked only once, and each line of the graph is looked at only once. Each search that succeeds gives one more guest a bed. For $20$ guests there are at most $20$ searches. If there are $100$ lines between guests and beds, one search takes about $20+100$ steps, one for each guest and one for each line. All together that is at most about

$$20\cdot(20+100)=2400$$

steps. To look at all groups would have been more than a million.

## The harp

At one o'clock there was another knock. It was the harpist, with her harp. The clerk had one last bed, his own. This was bed 7, and it stood under the big clock, which struck each quarter of an hour. It suited nobody but him. For the harpist only the beds 1 and 2 were possible.

Oliver collected his lanterns and began again. Bed 1 and bed 2 got a light, and now the miller and the second aunt lay there. The miller had no other bed that suited him. The second aunt led to bed 3, and there lay the eldest aunt by now. She could sleep in bed 1 or in bed 3, and there was light at both. No new lantern was needed, and no free bed had been found.

"So we have failed," said Oliver.

But Alice was counting the lanterns. There were three, and in each of these beds lay one guest. With the harpist that made four guests. And where could these four sleep? Only in beds with a lantern, because otherwise Oliver would have put one there. So here were *four guests for three beds*. That was Tuesday's bench again.

![Figure 4. The second search stops. Four guests are found, and only three beds suit them.](figs/04-en.svg)

This is no accident either. When a search stops without a free bed, there is a guest in each bed that has been found, and in addition there is the guest with whom one began. So there is always one guest too many, and none of them can go outside. The search gives either a chain or a reason. Nobody has to look for the short group, for it stands there in the light of the lanterns. If one begins at all guests without a bed at the same time, the same count works, and one finds the worst group of Wednesday and the places for the guards.

The clerk wrote the line under his second stamp. Then he looked for a while at his own bed. The harpist slept on the sofa of the three aunts, and the harp got bed 7. He himself sat down on a chair.

## Could another plan be better?

He could not sleep there, and so a worry came to him. In the ink of his book stood a plan. If there is no chain, then nobody can be added by moving over by one. But perhaps there is another plan, one that is different in *all* beds, and it has more sleepers?

"Put it on top of ours," said Alice from somewhere in the dark.

She meant this. Take any two plans, the old one from the book and a new one that has more pairs. Draw both on the same sheet, the old lines in blue and the new ones in orange. A line that is in both plans can be left out, since it changes nothing. How many lines can now end at a guest? At most one blue and one orange, and the same is true for each bed. So nowhere do three lines meet, and the picture falls into separate pieces. Each of them is a chain or a ring, and the colours take turns along it.

![Figure 5. An old and a new plan on one sheet. The pieces are rings and chains. The last one has one more line of the new plan.](figs/05-en.svg)

A ring has as many blue lines as orange ones, because the colours take turns all the way round. A chain has equal numbers too, or one more of one colour. But all together there are more orange lines than blue ones. So at least one piece must have more orange than blue. It is not a ring. It is a chain that begins and ends with orange, and at both ends stands somebody who has nothing in the old plan. That is just the chain that one looks for at midnight.

So if there is any better plan at all, however different, then there is also a chain in the old one. And if there is no chain, nothing better exists. On Monday Oliver had been stuck without being at the end. With this way of searching one is stuck only at the end.

Nowhere in this picture did they need two sides. Berge's theorem, as this is called, holds for each graph. But the lanterns need the sides. In a graph with a ring of three or five they can pass a chain and miss it, because a dot in the ring can be reached in two ways. Jack Edmonds found out in 1965 how one repairs this, and here we take his method on trust.

## The road so far

![Figure 6. From a knock at the door to a search that never fails without a reason.](figs/06-en.svg)

On Thursday morning there were seven people at breakfast who had slept well enough, and a clerk. Everybody had found a place that suited them. That did not mean that everybody was content. The second aunt had looked at bed 3 all night, and the trombonist wanted to talk about the draught.

It was worse at the other table, where the musicians sat. On the eve of the feast there were to be duets, a singer with a player each time. The clerk could have made pairs for them with his lanterns. But a singer and a harpist had already put their heads together. They liked each other better than anybody whom the clerk would give them. What use is a plan with a partner for everybody, if two of them run away together? And is there a plan from which nobody wants to run away?

## The mathematical secret

Let a matching in a graph be given. A dot is called **free** if no line of the matching ends there.

> **Augmenting path:** a path from a free dot to another free dot, along which lines outside the matching and lines of the matching take turns. If one swaps the two kinds, the matching has one line more.
>
> **Berge's theorem:** a matching is a largest one if and only if there is no augmenting path.
>
> **Why:** put the matching and a larger one on top of each other, without their common lines. At most two lines meet at each dot, so there are only chains and rings, and the two kinds take turns. A ring has equal numbers of both. So some chain has one line more of the larger matching, and this chain is an augmenting path.
>
> **The search, if there are two sides:** go from the free dots of the one side in rounds, and note each dot only once. Either one arrives at a free dot of the other side, or the dots that were found are a group with too few neighbours.

With $n$ dots on the one side and $m$ lines, one needs at most $n$ searches that succeed, and each of them takes a number of steps not larger than a fixed multiple of $n+m$. All together this is at most of the order of $n(n+m)$, and one writes $O(n(n+m))$ for it. Chapter 16 explains this sign. How the search is repaired for odd rings is told in books on graph theory, under the name of the blossom algorithm.

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |
| Augmenting path | Four people move over by one | To get one pair more without taking a place from anybody |
| Search in rounds | A lantern beside each bed, never two | To find the chain in a few steps |
| The search that fails | Four guests for three beds | A failure that brings its own reason |
| Two plans on one sheet | Blue and orange take turns | To see that without a chain nothing is better |
| The odd ring | A dot that is reached in two ways | To know where the simple search is not enough |

## Think about it

1. Four guests A, B, C and D and four beds. A can sleep in 1 or 2, B in 1 or 3, C in 2, and D in 3 or 4. In the evening A lies in 2, B in 1 and D in 3. Now C arrives. Find the chain. Who moves?
2. An augmenting path has $4$ lines of the old plan. How many lines does it have all together? Why is the number of lines in such a path always odd?
3. Oliver has made a plan by taking whatever was free, and nothing can be added. How long is the shortest augmenting path at least, if there is one?

::: {.answers}
**Answers.** 1. C can only have bed 2, where A lies. A can go to bed 1, where B lies. B can go to bed 3, where D lies, and D goes to bed 4, which is free. So all of them move over by one: C to 2, A to 1, B to 3, D to 4. 2. Nine. It begins and ends with a line outside the plan, so there are five of these. There is always one more of them than of the others, and $k+(k+1)=2k+1$ is odd. 3. Three lines. A path with one line would join two free ends, and this pair could have been added at once.
:::

## History notes

**A mathematician with a crime.** Claude Berge published his theorem in 1957, in a paper of three pages. He also belonged to the first members of Oulipo, a circle of writers and mathematicians in Paris who set themselves strict rules and then wrote by them. In 1994 he wrote a mathematical murder mystery about the end of the Duke of Densmore. Eight years after his paper Jack Edmonds published the method for graphs without two sides, with the title "Paths, trees, and flowers". In it he remarks that Berge had posed the problem and solved a part of it.

*Source: J. J. O'Connor and E. F. Robertson, "Claude Berge", MacTutor History of Mathematics; J. Edmonds, "Paths, trees, and flowers", Canadian Journal of Mathematics 17 (1965), 449 to 467.*
