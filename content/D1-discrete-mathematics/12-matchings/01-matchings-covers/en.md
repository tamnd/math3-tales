---
title: Hand in Hand
form: 2
quote: "They gave me a helmet, a chair and a ribbon to look at. My mother is very proud."
by: "The youngest guard"
---

The clerk of the town hall had never crossed anything out in his life. He owned a good pen and a large book, and what went into the book stayed there. So he thought for a long time before he wrote, and there were whole Mondays on which he only dipped the pen.

This Monday was one of them. On Saturday the town would hold its feast in the great hall, and at six o'clock five jobs had to be done at the same moment. Somebody had to light the lamps, stir the soup, hang the flags, set out the chairs and open the gate. Five people had offered to help, which sounds like a happy ending. But each job needed one person, no person could be in two places at six o'clock, and not everybody could do everything.

On the desk lay two stamps. One said THIS IS DONE. The other said THIS CANNOT BE DONE, and there was a rule about it: whoever uses this stamp writes the reason beneath it, on one line. In eleven years the clerk had not found a reason that was short enough. He sent for Alice and Oliver, who had good eyes, and for Professor Abel, who had the key to the cupboard with the pins. Euclid came because of the ribbon.

## What could be, and what is

The clerk had asked each of the five what they could do.

| Person | Can do |
| --- | --- |
| The baker | lamps, soup |
| The smith | lamps, flags |
| The fiddler | soup, chairs, gate |
| The gardener | lamps |
| The sailor | lamps, flags |

Alice wrote each person and each job on a card. She pinned the people on the left side of a board and the jobs on the right side. Where a person could do a job, she stretched a ribbon from the one card to the other. That took ten ribbons.

![Figure 1. The board. A ribbon joins a person and a job that this person can do.](figs/01-en.svg)

Dots and lines of this kind are a **graph**, the map without distances of Chapter 9. Only the list of the lines counts, and the drawing does not matter. The clerk proved this without meaning to. He took down the job cards and pinned them up again in the order of the alphabet, because he slept better that way. The ribbons now ran quite differently, but each of them still had the same two ends.

![Figure 2. The same graph again. The jobs stand in another order, and the list of lines is the same.](figs/02-en.svg)

Then Alice cut out ten small paper hands and gave one to each card. A ribbon says that two cards *could* hold hands. When they do hold hands, they are a **pair**, and then both hands are taken. A choice of ribbons in which no card is used twice is called a **matching**. So the clerk's question was now a short one. How many pairs can hold hands at the same time?

## Oliver is stuck at three

Oliver began at the top, because that is where lists begin. The baker took the lamps. The smith could have had the lamps too, but they were gone, so he took the flags. The fiddler took the soup. The gardener could light lamps and nothing else, and somebody was already holding them. For the sailor the lamps were gone, and the flags as well.

![Figure 3. Oliver's three pairs. All ribbons of the gardener and of the sailor end at a hand that is taken.](figs/03-en.svg)

"Three," said Oliver. "Nobody can be added, so that is the most."

The first half of this was true. No pair could be *added*. But he had not shown that no other choice is *better*, and these are two different things. Alice covered most of the board with her sleeve, until only two people and two jobs were left. The baker held the lamps, the gardener and the soup had nobody, and nothing could be added. But if the baker lets go of the lamps and takes the soup, the gardener gets the lamps, and there are two pairs in place of one.

![Figure 4. On the left nothing can be added. On the right there is one pair more.](figs/04-en.svg)

How bad can it be to take whatever is free, as Oliver did? He is never worse than half as good as the best. Compare his pairs with the pairs of any other plan. If one of those had both hands free in Oliver's plan, he could have added it. So each pair of the other plan uses at least one hand that Oliver has already taken. With three pairs he has taken six hands, and one hand belongs to only one pair of the other plan. So no other plan has more than six pairs.

Now Alice did for the whole board what she had done under her sleeve. The baker went to the soup, the gardener took the lamps, and the fiddler had to give up the soup and was pleased with the chairs. The smith kept the flags. Four pairs held hands. Only the sailor was left over, and the gate.

::: {.verse}
**The Gardener's Complaint**

| The baker had the soup to choose,
|     The lamps were all I knew.
| He took the lamps. I stood and watched,
|     With nothing left to do.
|
| He was not rude, he was not mean,
|     He only came before.
| Oh, let the ones who know one job
|     Be first inside the door!
:::

## Four pairs, but are there five?

Was four the most? The clerk could not write "Alice did not find any more". One can say that about lost gloves.

One could try everything. If all five people could do all five jobs, the first person would have $5$ jobs to choose from, the next one $4$, and so on. That makes $5\cdot4\cdot3\cdot2\cdot1=120$ plans. For ten people and ten jobs there are $3\,628\,800$, and the feast is on Saturday. When there are no two sides, there are fewer plans, but still too many. Suppose that six dancers all like to dance with each other. The first dancer chooses one of $5$ partners. The next one without a partner chooses one of $3$, and then two are left. So there are $5\cdot3\cdot1=15$ ways to make three pairs. With four dancers there are $3$, and one can draw them all.

![Figure 5. Four dancers and all three ways to form two pairs.](figs/05-en.svg)

A plan in which every hand is taken is called a **perfect matching**. It needs an even number of dancers, and it needs as many people as jobs if there are two sides. Alice's plan was not perfect, because the sailor's hand and the hand of the gate were free.

It was Euclid who brought the matter forward. He had been watching the ribbons for some time, and now he chose one and pulled. The clerk called for guards. The town had some, with helmets, and it had to pay them by the hour, so he wanted as few as possible. A guard sits on one card, on a person or on a job, and watches all ribbons that end at this card. The cat must not find a ribbon without a guard at one of its ends.

## A few guards at the right places

Oliver put a guard on each person. Then each ribbon was watched, since each one begins at a person. That took five guards. Alice needed only four. She put them on the baker, on the fiddler, on the lamps and on the flags.

| Ribbons of | end at | watched by the guard on |
| --- | --- | --- |
| the baker | lamps, soup | the baker |
| the smith | lamps, flags | the lamps, the flags |
| the fiddler | soup, chairs, gate | the fiddler |
| the gardener | lamps | the lamps |
| the sailor | lamps, flags | the lamps, the flags |

![Figure 6. Four guards watch all ten ribbons. The thick lines are Alice's four pairs, and each of them has one guard.](figs/06-en.svg)

Such a set of cards, which touches each line of the graph, is called a **vertex cover**. A vertex is a dot, and here the dots are the cards. Alice looked at her four guards and at her four pairs, and put down the scissors.

Take any plan at all, not only hers. Its pairs are ribbons, so each of them must be watched. Can one guard watch two of the pairs? He watches only what ends at his own card, and in a matching no card belongs to two pairs. So each pair needs a guard of its own. A plan with five pairs would need five guards. But four guards were sitting there, and they watched everything. So nobody will ever find five pairs on this board, however long they look.

That is the general rule: the number of pairs is at most the number of guards, for each plan and for each way to place the guards. Alice's two numbers were both $4$. When they meet, both searches are over at once. No plan has more pairs, because four guards are enough. And no smaller number of guards is enough, because four pairs need four of them. Each number is the reason for the other one.

## When the numbers do not meet

"So if I look for long enough," said Oliver, "the two numbers will always meet."

On the stairs outside five children were standing in a ring, and each was willing to give a hand to the child on the left or on the right, but to nobody else. Alice went out and counted. Two pairs take four hands, and the fifth child stays alone. For three pairs one would need six children. And the guards? A child in the ring has two ribbons, so two guards watch at most four of the five ribbons. Three guards are necessary, and three are enough.

![Figure 7. Five in a ring. There are at most two pairs, but it takes three guards.](figs/07-en.svg)

So here the most pairs are $2$ and the fewest guards are $3$. This does not break the rule, because $2$ is at most $3$. But the numbers do not meet, so in the ring the guards cannot prove that two pairs are the most. One needs another reason, as Alice had one when she counted the children. The board in the hall had two sides, people and jobs. The ring had no sides at all. She made a note of that.

## The road so far

![Figure 8. From five offers to a reason that fits on one line.](figs/08-en.svg)

::: {.verse}
**One Guard, One Pair**

| A ribbon says that two could meet,
|     A pair says that they do.
| And every card has just one hand,
|     Which is not much for two.
|
| A guard may watch a dozen lines
|     From where he has his chair,
| But of the lines you chose as pairs
|     He has at most one there.
|
| So count the guards who see it all,
|     And then the pairs you've made.
| If both are four, there are no more,
|     However long you've stayed.
:::

The clerk took the second stamp out of its box and breathed on it. *Five jobs for these five people: THIS CANNOT BE DONE.* Under it he wrote, on one line: *Four guards watch every ribbon.* It was his first reason in eleven years, and he let it dry before he closed the book.

But it did not please the three people at the lower end of the board. The smith, the gardener and the sailor had come to help, and now they read that the trouble was a matter of helmets. They looked at each other, and then at the lamps and the flags. Is there a way to see at one glance who stands in whose way, without any guards? And if one sees nobody, does everybody get a job?

## The mathematical secret

> **Matching:** a set of lines of a graph in which no two lines have a common end. A matching is **perfect** if it uses each dot.
>
> **Vertex cover:** a set of dots that contains at least one end of each line. These are the guards.
>
> **The bound:** each matching has at most as many lines as each vertex cover has dots.
>
> **The proof of the best:** if a matching and a vertex cover have the same number, then no matching is larger and no vertex cover is smaller. In some graphs, such as the ring of five, the two numbers never meet.
>
> **Two kinds of "most":** a matching to which no line can be added need not be a largest one. But it has at least half as many lines as a largest one.

If everybody can go with everybody, there are $n!=n(n-1)\cdots2\cdot1$ perfect matchings between $n$ people and $n$ jobs. Among $2n$ dancers there are $(2n-1)(2n-3)\cdots3\cdot1$ of them. A graph with two sides, whose lines run only from one side to the other, is called a **bipartite graph**.

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |
| Matching | One paper hand on each card | To give out jobs, rooms or partners |
| Nothing can be added | Oliver with three pairs | A fast plan that is at least half as good as the best |
| Vertex cover | Guards who watch all ribbons | To show that there cannot be more pairs |
| Equal numbers | Four pairs and four guards | To stop the search with a good conscience |
| The gap | Five children in a ring | To remember that the numbers do not always meet |

## Think about it

1. The gardener learns to open the gate. How many pairs are possible now, and how do you prove that there are no more?
2. Seven dancers all like to dance with each other. What is the largest number of pairs? How many guards does one need, if each two of them have a ribbon?
3. Can it happen that one plan has six pairs, that no pair can be added, and that another plan has thirteen?

::: {.answers}
**Answers.** 1. Five. The gardener takes the gate, the sailor the lamps, and the other three keep the soup, the flags and the chairs. There are only five people, so there cannot be more, and a guard on each person is the proof. 2. Three pairs, and one dancer sits down. Six guards: if two dancers had no guard, the ribbon between these two would be free for the cat. 3. No. Six pairs take twelve hands, and each pair of the other plan needs at least one of these twelve. So the other plan has at most twelve pairs.
:::

## History notes

**An amusement for children.** The first textbook about graphs appeared in 1936. Its author was Dénes Kőnig in Budapest, who had by then given lectures on the subject for many years, some of them to students of architecture and chemical engineering. Until his time, graphs were seen as an amusing way to show ideas to children, and not as a tool for serious questions. Kőnig had decided to make a respectable part of mathematics out of them. In 1914 he gave a lecture on graphs in Paris, and one of its results is counted as the first in the theory of matchings. Then the war came, and the report of that congress was not printed until 1923.

*Source: J. J. O'Connor and E. F. Robertson, "Dénes Kőnig", MacTutor History of Mathematics.*
