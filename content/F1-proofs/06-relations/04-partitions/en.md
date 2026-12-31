---
title: The Cake with Clean Cuts
form: 2
quote: "Between the honey and the bread there was something that did not taste of either. I took it for the crust."
by: "The mayor, to the doctor"
---

The rule of the guilds was eaten on Thursday at half past ten.

It was nobody's fault. The baker's twin, who had been an inhabitant since the evening before, wanted to thank the mayor for it, and brought him a roll with honey. A roll with honey needs a wrapping, and the twin took the thinnest paper that he had in his pocket. The mayor was reading a letter while he ate. He noticed nothing until he wanted to wipe his fingers.

So the only copy of the rule was gone. The children still knew their game by heart, but in this town a rule holds as long as one can read it, and this one could no longer be read. What was left was a board in the hall with four groups of names, the four guilds. The mayor looked at the board and saw names without a reason. Was the town still sorted, or did it only look like it?

## Four plans in the icing

Meanwhile the twin had carried in the cake. It was a present for all thirteen, large and round, and in a ring on the icing stood thirteen figures of sugar, one for each inhabitant. The watchman of sugar had his eyes shut. The mayor cheered up at once and took a wooden spoon, for a cake is something that one can sort. Each guild was to get one piece. First he drew the cuts in the icing with the handle of the spoon, because icing can be made smooth again.

![Figure 1. Four plans for the cake. In the first a figure stands on no piece, in the second one figure stands on two, and in the third one piece has no figure. The fourth plan is clean.](figs/01-en.svg)

He needed four plans. In the first he had left a small strip between two pieces, and on it stood the twin, who had been forgotten again. In the second two pieces overlapped, and the knife would have gone through the tailor. In the third everything was in order, but there was also a narrow fifth piece on which nobody stood. The mayor wanted to keep it as a reserve.

Oliver asked what harm there was in an empty piece. Professor Abel asked him whose guild it was. The baker has a guild, and so has the tailor, but an empty piece is the guild of nobody. No rule about people can ever lead to it. If somebody makes a rule from the cake and then cuts a second cake by this rule, the empty piece is missing. Then he wrote down what a clean cut must do:

| What must not be | What it did to the cake | What the clean cut does |
| --- | --- | --- |
| A gap | The twin was on no piece | Each figure stands on some piece |
| An overlap | The tailor was on two pieces | Two different pieces have no figure in common |
| An empty piece | A piece for nobody | Each piece has at least one figure |

A division of a set with these three conditions is called a **partition**. The first two conditions together say that each element is in exactly one piece. How large the pieces are does not matter. One may leave the cake whole, and one may also cut it into thirteen pieces for thirteen people who are not on speaking terms.

::: {.verse}
**The Promise of the Cake Knife**

| I leave no figure on the tray,
|     I cut no figure through,
| And every slice I give away
|     Has someone on it, too.
|
| Then who belongs with whom today,
|     Now that the rule is gone?
| Go round the cake and look, and say
|     Which slice they're standing on.
:::

## From the rule to the cut

The fourth plan followed the board. Was it luck that it was clean? No, the old rule had seen to that long before anybody thought of cake. It was an equivalence relation, and on Wednesday the town had found out two things about its classes. Each person is in his own class. So nobody stands in a gap, and no class is empty. And two classes with a common person are one and the same class. So different classes do not overlap.

This is the whole proof, and it did not use the steps of four houses. It used only the three yes answers. Therefore the classes of *each* equivalence relation are a partition.

## From the cut back to the rule

"And the other way?" said Alice. "If one has only the pieces?"

She took the spoon and pointed at two figures, then at two others. For each two of them there is something that one can see without any rule: they stand on the same piece, or they do not. That is a relation too. It was still possible that it was a bad one, so she led it before the three questions of Tuesday.

| Question | The answer for "on the same piece" | What the answer needs |
| --- | --- | --- |
| Does each one belong with himself? | Yes, he is on some piece, and that is his own | No gap |
| Does it hold both ways? | Yes, "the same piece" has no first and no second | Nothing |
| Does it pass on? | Yes, the one in the middle is on only one piece | No overlap |

Look at the third line slowly. The baker and the smith are on one piece. The smith and the clockmaker are on one piece. Why should these two pieces be one? Because the smith stands on both, and different pieces have nobody in common. So the baker and the clockmaker are on the same piece.

Where groups overlap, just this goes wrong. In this town there is a choir and there is a fire brigade, and the smith is in both. Say that two people belong together if they are in the same club. Then the baker belongs with the smith, and the smith with the teacher. But the baker and the teacher have no club in common, since he only sings and she only pumps.

![Figure 2. Two clubs that overlap in the smith, number 5. The relation "in the same club" leads from 1 to 5 and from 5 to 6, but not from 1 to 6. The clockmaker, 9, only sings, and the doctor, 2, only pumps.](figs/02-en.svg)

So a rule had been in the cake all the time: *Two people belong together if they are on the same piece.* The mayor wanted to know whether this was the old rule or only a substitute. In words they are different. The old one speaks of steps and the new one of cake. So take some pairs. The baker and the smith live four houses apart, so the old rule says yes. They are in the same guild, so they stand on the same piece, and the new rule says yes too. The baker and the teacher are five houses apart, and the old rule says no. They are in different guilds and on different pieces, and the new rule says no too.

It is like this for every pair, because on Wednesday two people had the same class exactly when they belonged together. A relation is a set of pairs, no matter how one came by them. Both rules have the same pairs, so they are the same relation.

It works from the other side as well. Take any clean cut, make the rule "on the same piece" from it, and collect the class of each person. The class of the baker is everybody on the baker's piece, so it is this piece. And no piece gets lost, because on each piece stands somebody whose class it is. Here one needs that no piece is empty. Rule to cut and cut to rule undo each other.

![Figure 3. There and back. On the left the rule of the four steps, as lines between those who belong together. On the right the four pieces. No information gets lost on either way.](figs/03-en.svg)

## Squares in the table

Oliver wanted to see it in a table with $0$ and $1$, as in the Book of Monday. In the order of the houses the $13\cdot13=169$ cells looked like striped cloth. Then he wrote the people in the order of the cake, guild after guild, and the ones moved together into four squares along the diagonal. A piece with four figures gives $4\cdot4$ ones, and a piece with three gives $3\cdot3$. Together that is

$$4\cdot4+3\cdot3+3\cdot3+3\cdot3=43$$

ones. The relation was still the same. Only the order of the names had changed.

![Figure 4. The same relation twice. On the left the people stand in the order of the houses. On the right they stand guild by guild, and each guild is a full square.](figs/04-en.svg)

## Three who were still there

At noon the cake was cut along the fourth plan, and by two o'clock only the baker, the doctor and the tailor of sugar were left on the plate. In how many ways can one divide these three?

If the largest piece has one figure, all three are alone, and there is one way. If it has two figures, one chooses who is alone, and there are three ways. If it has three figures, they are all together, and there is one way. That makes $1+3+1=5$.

![Figure 5. The five ways to divide three figures. Below each one is its table. The three cells on the diagonal are always full, because each one is on his own piece.](figs/05-en.svg)

Now remember how many relations there are on three people. There are $3\cdot3=9$ pairs, each can be in the Book or not, and that gives $2^9=512$ relations. How many of them are equivalence relations? One could put three questions to each of the $512$. But an equivalence relation is the same as a cut, and there are five cuts. So there are five.

For four people there are $15$ cuts, and we shall count them in the workshop. For five there are $52$, and for all thirteen there are $27\,644\,437$. These two you must take on trust here. Such numbers are called **Bell numbers**. The mayor asked for a list.

## The road so far

![Figure 6. What lies on what. Each condition of the cut gives something to the relation. No gap gives "reflexive", no overlap gives "transitive", and no empty piece makes sure that each piece is the class of somebody.](figs/06-en.svg)

::: {.verse}
**There and Back**

| I had a rule. I cut the cake
|     By asking, two by two.
| The rule was lost. For safety's sake
|     I asked the cake. It knew.
|
| I had a cake. I made a law:
|     One slice means you and me.
| I cut by it, and what I saw
|     Was what I used to see.
:::

In the afternoon the board in the hall got a new heading: *Those who stand together here belong together.* That can be read, so it holds, and nobody can eat a board. After that the mayor gave the four banners out of the cupboard, one for each guild, and asked each guild to write a sentence about itself on it by Friday evening.

He had not thought about who should write it. A guild has many members. Which of them may speak for it?

## The mathematical secret

> **Partition.** A partition of a set $A$ is a set of subsets of $A$, the pieces, with three conditions. No piece is empty. Two different pieces have no common element. Each element of $A$ is in some piece.
>
> **From the relation to the partition.** If $\sim$ is an equivalence relation on $A$, its classes are a partition of $A$.
>
> **From the partition to the relation.** If a partition of $A$ is given, then "$a$ and $b$ are in the same piece" is an equivalence relation on $A$, and its classes are the pieces.
>
> **There and back.** The two ways undo each other. So a set has as many equivalence relations as partitions. For $3$ elements there are $5$.

A partition is written as a set of sets, for example $\{\{1,2\},\{3\}\}$. Read this as "one piece with $1$ and $2$, and one piece with $3$".

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |
| Partition | A cake without a gap, an overlap or an empty piece | To divide a set so that each one is in exactly one place |
| Relation to partition | The classes are the pieces | To sort by a rule |
| Partition to relation | "On the same piece" | To get a rule from groups |
| Overlap | The smith in two clubs | To see why "passes on" fails |
| Squares on the diagonal | The table in the order of the cake | To see the classes at a glance |
| Five for three | Alone, two and one, together | To count relations without testing $512$ |

## Think about it

1. Is $\{\{1,4\},\{2\},\{3,5\}\}$ a partition of $\{1,2,3,4,5\}$? Is $\{\{1,4\},\{2\},\{3,4,5\}\}$ one? Is $\{\{1,4\},\{2\},\{5\}\}$ one?
2. Write down all pairs of the relation that belongs to the partition $\{\{1,2\},\{3\}\}$. How many ones has its table, and how can you count them without writing the pairs?
3. Put $0$ alone, then $1$ with $-1$, then $2$ with $-2$, and so on. Is this a partition of the whole numbers? Say in words when two numbers are in the same piece.

::: {.answers}
**Answers.** 1. The first is a partition. The second is not, because $4$ is in two pieces. The third is not, because $3$ is in no piece. 2. $(1,1)$, $(1,2)$, $(2,1)$, $(2,2)$ and $(3,3)$. A piece with two elements gives $2\cdot2$ ones and a piece with one element gives $1\cdot1$, so there are $4+1=5$. 3. Yes. Each whole number is in one piece only, and no piece is empty. Two numbers are in the same piece if they are equally far from $0$. There are infinitely many pieces, and that is allowed.
:::

## History notes

**Fifty-two scents.** In Japan there is an old game with incense, the Genji-kō, which was established in the sixteenth century. Of five kinds of incense there are five pieces each. Five of the twenty-five pieces are taken and burnt one after another, and the guests say which of the five smelled the same. So an answer is a partition of five things, and there are 52. Each has a sign of five upright lines, and a chapter of the novel *The Tale of Genji* gives it its name.

*Source: X. Dou, H.-K. Hwang and C.-Y. Li, "Bell numbers in Matsunaga's and Arima's Genjikō combinatorics", arXiv:2110.01156.*

**The brook that divides.** In the Rocky Mountains, at Two-Ocean Pass, the water of one brook goes partly to the Atlantic Ocean and partly to the Pacific. When the guide Jim Bridger told of it, his friends did not believe him. In 1891 Barton Evermann, who wanted to know how the trout had come into Yellowstone Lake, lay down there on the rocks and drank water that was on its way to the Pacific. Then he bent a little to the left and drank from the part that was "just deciding to go east". He also threw chips into the water, two at a time and close together, and often the two were parted. Two oceans divide the rain of a whole continent like a cake. In this brook, nobody can say yet on which piece a drop stands.

*Source: B. W. Evermann, "Two-Ocean Pass", Popular Science Monthly 47, June 1895.*
