---
title: Four Dots, Seven Lines
form: 2
quote: "I have waited eighty years for somebody to win me. By now I should advise against it."
by: "The first prize, from inside its cupboard"
---

The first prize was a cheese. It lay in a cupboard in the map room, high up under the roof of the town hall, and it had lain there for eighty years. A card on the cupboard said who could have it: *Whoever takes one walk through the old town and crosses each of its seven bridges once, and none of them twice.* One could begin anywhere and end anywhere. In all that time nobody had won, and in all that time nobody had asked to see the cheese.

The key hung round the neck of the map clerk, a small lady with ink on both elbows, who looked after every map in the town and did not trust any of them completely. She had just made tea when Oliver came up from the river. He had taken eleven walks that day. The best one had brought him over six bridges, and the seventh had stood on the other side of the water and looked at him.

What he needed, he said, was a better map. He meant a larger one, with more on it. Why had nobody won in eighty years, and would a better map help?

## The map with everything on it

The map clerk unrolled her best. It was as long as a bed, and everything was on it: the river in three kinds of blue, each lamp, the washing on the lines, and in one corner a whale, because the painter had some blue left. The old town has four parts. The Market Isle lies in the middle, the Garden Isle lies to the east of it, and north and south of both are the Upper Bank and the Lower Bank.

![Figure 1. The old town with its seven bridges. The numbers are those of the table.](figs/01-en.svg)

| Bridge | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| From | Market | Market | Market | Market | Market | Garden | Garden |
| To | Upper | Upper | Lower | Lower | Garden | Upper | Lower |

Oliver bent over the washing and looked for a way that he had missed. Alice took a clean sheet instead. She put one question to each thing on the map: if this were different, could it turn a wrong walk into a right one?

| If one changes this | Does it change which walks are right? |
|---|---|
| The whale, the lamps, the blue | No |
| The length of a bridge | No |
| The shape of an island, or where north is | No |
| Which two parts a bridge joins | Yes |

Whatever got a "no" was left out. Then the islands had no shape any more, and a thing without a shape can be drawn as a dot. The bridges had no length, and a thing that only joins two dots can be drawn as a line. In the end she had four dots, M, G, U and L, and seven lines: MU twice, ML twice, MG, GU and GL. It was a very small map for such a large tea table.

![Figure 2. The same town three times. On the left it still looks like the map. Then the land shrinks to four dots, and the bridges stay as seven lines.](figs/02-en.svg)

A picture of this kind is called a **graph**. (The curve that one draws for a function has the same name and is something else.) The dots are its **vertices**, and one of them is a vertex. The lines are its **edges**. A graph remembers which dots there are and which of them are joined, and that is all it remembers. In this one, two lines join M and U. If a graph may have several lines between the same two dots, one also calls it a **multigraph**.

## In by one, out by another

On the small map Oliver's best walk was soon written down. He went U, M, U, G, M, L, M, over the bridges 1, 2, 6, 5, 3 and 4. Then he stood on the Market Isle, and its five bridges, 1 to 5, were all used. Bridge 7 was left, and it does not touch the Market Isle.

![Figure 3. Oliver's best walk. The numbers are the names of the bridges, as in Figure 1. The dashed line is bridge 7, which was left.](figs/03-en.svg)

::: {.verse}
**The Old Cheese**

| A cheese lay waiting on a shelf
|     For eighty years or so.
| It read the rules, and asked itself
|     Where all the walkers go.
|
| They crossed on six, and looked around,
|     And each went home to tea.
| The seventh bridge was always found
|     Where they could never be.
|
| They tried from left, they tried from right,
|     They tried it every way.
| They were one bridge too short each night,
|     And why, no one could say.
:::

One could write down all walks and look at them. Let each walk go on until no fresh bridge is left where one stands, and let the two bridges between M and U count as different, and also the two between M and L. Then there are 372 walks. A program has counted them, and Oliver had done eleven. Alice wanted a reason instead. She looked at one dot only, and at what a walk does there.

Suppose that you pass through a dot on your way. You come in by one line and go out by another. If you visit it again, you need two fresh lines. So a dot in the middle of the walk uses its lines in pairs. There are only two places where this can fail. At the start you go out once without having come in, and at the end you come in and do not go out.

![Figure 4. Left: a dot that is passed twice uses four lines. Right: the first dot of a walk uses one line that has no partner.](figs/04-en.svg)

Count how many line ends come together at a dot. This number is called the **degree** of the dot. One counts ends, because a line could also leave a dot and come back to the same dot, and then it has two ends there. Now each line must be used, and exactly once. So a dot with an odd degree has one line without a partner, and the walk must begin there or end there.

| Dot | Degree | Pairs | Left over |
|---|---:|---:|---:|
| M, Market Isle | 5 | 2 | 1 |
| G, Garden Isle | 3 | 1 | 1 |
| U, Upper Bank | 3 | 1 | 1 |
| L, Lower Bank | 3 | 1 | 1 |

All four dots would have to be a start or an end. But a walk has one start and one end, which makes two. So nobody has ever crossed all seven bridges once, and nobody will, as long as these seven stand where they are.

![Figure 5. The lines at each dot, tied in pairs. At each of the four dots one line is left over.](figs/05-en.svg)

The reason did not use anything special about this town. In each graph, if there is a walk that uses every line exactly once, then at most two dots have an odd degree. If the walk comes back to its start, the first line and the last one make a pair too, and then no dot is odd. Does it also work the other way? If at most two dots are odd, is there always such a walk? Our reason does not say, and this question has a tale of its own in Chapter 10.

And the better map? The whole reason needed only the numbers 5, 3, 3 and 3. The whale could have been twice as large.

## Three drawings and one graph

Oliver now drew the small map himself, to be sure. He put the dots in a row, and two of his lines ran across each other. That could not be the same thing, he thought. There was even a new crossing in the middle, and perhaps one could change there from one line to the other.

But a crossing on the paper is not a dot. One bridge runs above the other, or the pencil had no better way. A graph is a list of dots and a list of the pairs that are joined, and any drawing that shows these two lists is a good one. Where the dots lie, how the lines bend and where they cross are matters for the pencil.

![Figure 6. Three drawings of the same graph. Each has the lines MU twice, ML twice, MG, GU and GL.](figs/06-en.svg)

## What else can be a dot

The map clerk was rather hurt about the whale. But she had a drawer for things that belong to no other drawer, and now she saw what was in it. There were graphs, and few of them had anything to do with bridges.

| A dot is | A line joins two dots if | A question that the graph can answer |
|---|---|---|
| A person | The two know each other | Who knows everybody? |
| An exam | Some pupil takes both | Which exams can be on the same morning? |
| An atom | The two are bonded | Is this the same substance as that one? |
| A person or a job | This person can do this job | Can everybody get a job? |

![Figure 7. Four friends, four exams, and the molecule of butane with 4 carbon atoms and 10 hydrogen atoms.](figs/07-en.svg)

Look at the exams in the picture. Exams 1 and 3 are not joined, so no pupil takes both, and they can be written at the same time. Exams 2 and 4 each need a morning of their own. No name of a pupil is on the paper, and none was needed.

It does not always go so well. Somebody asks for the shortest way from the Upper Bank to the Garden Isle, and the small map says nothing, because Alice threw all lengths away. For that question one must write a number on each line, and Chapter 11 does so. A graph is a **model**, a thing that keeps some of the truth and leaves out the rest. It is a good one if it keeps exactly what the question needs.

## The road so far

![Figure 8. The whole reason in one line.](figs/08-en.svg)

Alice wrote a new card for the cupboard, and on the back she put this.

::: {.verse}
**What the Map Left Out**

| I left the whale, I left the sand,
|     I left the painted blue,
| The length of things, the shape of land.
|     Four dots and lines will do.
|
| In by a line and out again,
|     Two lines is what you spend.
| A dot that has one over, then,
|     Must be the start or end.
|
| A walk has room for two, no more,
|     Of all the dots like these.
| I counted, and the town has four,
|     So no one wins the cheese.
:::

The map clerk read it, turned the key twice and hung it round her neck again. The cheese stayed where it was. Euclid went and sat in front of the cupboard, in case the rules should change.

Oliver was still looking at the four dots. Between M and U there were two lines, side by side, like twins in the same coat. For the prize both were needed, because each had to be crossed. But if somebody only asks whether the Market Isle is joined to the Upper Bank, one line says it just as well. Must one draw the second one at all?

## The mathematical secret

> **Graph:** a set of dots, called **vertices**, together with lines, called **edges**. Each edge joins two vertices, its ends. Nothing else belongs to the graph: no place, no length, no shape.
>
> **Multigraph:** a graph in which two vertices may be joined by more than one edge, and in which an edge may also begin and end at the same vertex. Such an edge is called a **loop**. Some books keep the word multigraph for graphs without loops, and call a graph with loops a pseudograph.
>
> **Degree of a vertex:** the number of edge ends at it. A loop counts twice there, because both its ends are there.
>
> **A walk over every edge:** if some walk uses each edge of a graph exactly once, then at most two vertices have an odd degree. If the walk ends where it began, then no vertex has an odd degree.

In the old town the degrees are $5,3,3$ and $3$. Four of them are odd, and four is more than two, so there is no such walk. The sentence goes in one direction only. It can show that a walk does not exist, but it cannot show that there is one.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Graph | Four dots and seven lines | Keep only who is joined to whom |
| A good model | A map without a whale | Leave out what does not change the answer |
| Drawing and graph | The same lines with a crossing | Two drawings can be one graph |
| Degree | The line ends at one dot | Count what a walk must use there |
| Pairs at a dot | In by one, out by another | Prove that a walk cannot exist |

## Think about it

1. The town takes bridge 5 away. What are the degrees now? Does our reason still forbid a walk over each of the six bridges?
2. In the graph of the four friends in Figure 7, a letter must go along each line once. At which two people can it begin and end?
3. A guide wants to know which bridges are too low for a tall boat. Is the graph of the old town a good model for this question?

::: {.answers}
**Answers.** 1. They are $4,2,3$ and $3$. Only U and L are odd, so nothing is forbidden any more. A walk exists too: U, M, U, G, L, M, L, over the bridges 1, 2, 6, 7, 3 and 4. 2. Cem has degree 3 and Dot has degree 1, and the two others have degree 2. So the letter begins at one of these two and ends at the other, for example Cem, Ann, Ben, Cem, Dot. 3. No. The height of the bridges was left out. One would have to write a height on each line.
:::

## History notes

**A graph without a drawing.** The seven bridges stood in Königsberg, and Leonhard Euler wrote about them in a paper for the academy in Petersburg. Somebody had told him that some people denied the walk and others doubted it, but that nobody said it could be done. His paper has a map of the river, with letters. He called the four regions A, B, C and D and wrote a walk as a word: ABDC is a walk over three bridges. He says that one could write down all walks, and that this would be long and laborious. So he counted how often each letter must stand in the word. The picture with dots and lines is not in his paper, and the reason does not need it.

*Source: Leonhard Euler, "Solution of a problem in the geometry of position", English translation by Michael Behrend, cantab.net, Maze texts, sections 2 to 5, read on 31 December 2026.*

**The word came from chemistry.** In February 1878 James Joseph Sylvester published a note in the journal Nature with the title "Chemistry and Algebra". He had noticed that the drawings of the chemists, with atoms and the bonds between them, were like something in his algebra, and he called such a drawing a graph. Three historians of the subject say that this is the first time that the word was used in our sense. So the molecule in Figure 7 has an older right to the name than the bridges.

*Source: Jeff Miller, Earliest Known Uses of Some of the Words of Mathematics (G), entry "Graph", MacTutor, University of St Andrews, read on 31 December 2026.*
