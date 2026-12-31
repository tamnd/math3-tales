---
title: Three Who Know Each Other
form: 2
quote: "I have nothing against people who know each other. I only wish that they would do it somewhere else."
by: "The hostess, while she folded the napkins"
---

The hostess owned a round table, six chairs and two fears.

The first fear was three guests who all knew each other. "Do you remember the goat on the ferry?" one of them would say, and from that moment until the cheese the others at the table might as well have been furniture. The second fear was three guests who were all strangers to each other. Their silence began at the soup and spread over the tablecloth like spilled water. Two friends did no harm, and neither did two strangers. It took three of a kind to ruin an evening.

So each Thursday she invited five guests, chosen with care, and the sixth chair stood by the wall with a coat on it. Then, on Monday, there was a letter from Professor Abel. He would be in town on Thursday, he would come to dinner, and nobody was to go to any trouble, since he ate everything.

That made six. The hostess opened her address book, which was as thick as a loaf, and began to try one set of guests after another. When Alice and Oliver came to help with the silver, the floor was white with crossed-out lists. In each of them there were three of a kind. She had made forty lists. Had she been clumsy forty times, or was there no good list to be found?

## A dot for each guest

It would not help to move the guests around the table. Neither fear asks who sits beside whom. Both ask who knows whom. So Alice drew no chairs. She drew a dot for each guest, and between each two dots one line: a red full line if the two know each other, and a blue dashed line if they are strangers. Knowing goes both ways here. If the admiral knows the cellist, then the cellist knows the admiral.

![Figure 1. The two fears of the hostess, and three guests who do no harm. Full red lines join people who know each other, dashed blue lines join strangers.](figs/01-en.svg)

Dots and lines make a graph, as in Chapter 9, and in a graph it does not matter where the dots are drawn. If each dot is joined to each other dot, the graph is called a **complete graph**. With six guests it has 15 lines: each of the 6 guests has 5 lines, and $6\cdot5=30$ counts every line twice, once at each end.

One choice of a colour for each of the lines is a **plan**. In Chapter 13 a painter was not allowed to use one colour twice at the same dot. Here there is no such rule, and a popular guest may have five red lines. Three guests whose three lines all have the same colour are a **trio**, and it can be red or blue. The long word for "all in one colour" is **monochromatic**. The hostess was looking for a plan without a trio.

## The five of last week

Last Thursday had been a good evening. The guests were an admiral, a botanist, a cellist, a dentist and an engraver, which was convenient for the letters.

| Guest | knows | is a stranger to |
|---|---|---|
| A, the admiral | B, E | C, D |
| B, the botanist | A, C | D, E |
| C, the cellist | B, D | A, E |
| D, the dentist | C, E | A, B |
| E, the engraver | D, A | B, C |

![Figure 2. The plan of last Thursday. The red lines make a ring, and the blue lines make a star.](figs/02-en.svg)

Follow the red lines: A, B, C, D, E, and back to A. A red trio would be a little ring of three red lines. But each guest has only two red lines, so from A you can only go round the whole ring, and it closes after five steps. Now follow the blue lines: A, C, E, B, D, and back to A. The star is a ring of five as well. So there is no trio in either colour, and nobody had to test all the groups of three.

With five guests, then, a trio can be avoided. One plan is enough to show it.

## The sixth chair

"Make the ring larger," said Oliver, and he drew a ring of six. The red lines were just as innocent as before. Then he drew the blue ones, and his face fell.

![Figure 3. The ring that saved five guests does not save six. A, C and E are strangers to each other, and so are B, D and F.](figs/03-en.svg)

Next he kept the five of last week as they were and added the professor, with the letter F. The new guest has five lines, and each can be red or blue, so there are $2^5=32$ ways to add him. Oliver tried them all, and each time there was a trio. In one of the ways, for example, F knows A and C. Then he is a stranger to B, D and E. But B is a stranger to D and to E too, so F, B, D are a blue trio, and F, B, E are another.

This only spoiled the five of last week. There were other fives. How many plans are there for six guests? Each of the 15 lines has 2 possible colours, so by the product rule there are

$$2^{15}=32\,768$$

plans. With ten seconds for each, that is more than ninety hours, and the soup was at seven.

## One guest and five lines

The hostess gave up and invited the five of last week again, together with the professor. He came early, hung his hat on the sixth chair and went round to greet the company. He had only two greetings. To people he knew he said, "You again!" To strangers he said, "How do you do?"

Alice stopped with a fork in her hand. There were five guests to greet, and only two greetings. If each greeting were used at most twice, that would make at most four guests. So one of the two is used at least three times. This is the pigeonhole principle from Chapter 4, with greetings for the holes.

| The professor knows | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| He is a stranger to | 5 | 4 | 3 | 2 | 1 | 0 |
| Three or more lines are | blue | blue | blue | red | red | red |

![Figure 4. Five lines leave one guest. However they are coloured, at least three of them have the same colour.](figs/04-en.svg)

Suppose that three lines are red. Call the three guests at their ends X, Y and Z, since we do not care who they are. Now look away from the professor, at the three lines between X, Y and Z.

If one of these lines is red, say the line from X to Y, then X and Y know each other, and both know the professor. That is a red trio.

If none of them is red, then all three are blue. That is a blue trio, made of X, Y and Z themselves.

![Figure 5. The two cases. On the left one of the three lines is red. On the right none of them is red. The grey lines may have either colour.](figs/05-en.svg)

There is no third case. And if the three lines of one colour at the professor are blue, go through the two cases once more and exchange the words "red" and "blue".

The reason did not use the names or the ring. All that it used about the professor was that five other people were at the table. So it is true for each of the 32 768 plans. The hostess had not been clumsy. There was no good list to be found. A larger party is no better, because any six of its guests have a trio among them already.

Alice wrote it on the back of a place card, with the greetings:

::: {.verse}
**The Sixth Chair**

| Five guests had dinner by the lamp,
|     And each of them knew two.
| No three of them were of a kind.
|     We tested it. It's true.
|
| Then came a sixth with hat and stick
|     And greeted everyone.
| Two greetings were all that he had.
|     He used them, and was done.
|
| "How do you do?" or "You again!"
|     Now sort the five in two.
| One heap has three at least. With these,
|     See what the greetings do.
|
| If any two would say the same
|     As he, then they make three.
| And if no two would say the same,
|     The three themselves agree.
:::

## Can one hide a trio?

Oliver still hoped. If there must be a trio, he thought, let there be one, and let it sit beside the kitchen door. But that evening there were two, since the professor turned out to know just the admiral and the cellist. Is that bad luck, or is it always so?

Count the harmless groups. A group of three that is not a trio has two lines of one colour and one line of the other. So at two of its three guests, lines of different colours meet. Call each such meeting a **mixed corner**.

![Figure 6. A harmless group of three always has two mixed corners.](figs/06-en.svg)

How many mixed corners can one guest have? He has five lines, and each mixed corner takes one red and one blue line. Take a guest with 2 red and 3 blue lines. Each of the 2 red lines makes a pair with each of the 3 blue lines, so there are $2\cdot3=6$ mixed corners. With 3 red and 2 blue lines it is $3\cdot2$, the same number. With 1 line of one colour and 4 of the other there are 4, and with 0 and 5 there are none. So one guest has at most 6 mixed corners, and six guests have at most $6\cdot6=36$. Each harmless group uses up two of them, so there are at most $\dfrac{36}2=18$ harmless groups. But six guests form 20 groups of three. At least two of the 20 are left, and those are trios.

During the cheese the professor and the botanist discovered that they both collected moss. From then on they knew each other. Alice made one blue line red and looked at her drawing again. The two blue trios were gone. In their place there were two red ones: F, A, B and F, B, C.

## The road so far

![Figure 7. How we know that six guests are enough.](figs/07-en.svg)

The hostess took it well. If three of a kind cannot be avoided, she said, one must learn to live with three. She put her fear up by one. From now on she would be afraid of four who all know each other, and of four who are all strangers. How many guests may she invite before that, too, becomes certain? That is the next story.

## The mathematical secret

> Take $n$ points and join each two of them by one line. This is the **complete graph** $K_n$. Each point has $n-1$ lines, and $n(n-1)$ counts each line twice, so there are $\dfrac{n(n-1)}2$ lines. Give each line one of two colours.
>
> **Definition.** A set of points is **monochromatic** if all lines between them have the same colour.
>
> **Theorem.** Each colouring of the lines of $K_6$ with two colours has three monochromatic points. For $K_5$ there is a colouring without them.
>
> **Proof.** From one point $v$ of $K_6$ go 5 lines, and at least 3 have the same colour, say red. Let $x$, $y$, $z$ be their ends. If one line between $x$, $y$, $z$ is red, its two ends and $v$ are a red trio. If not, $x$, $y$, $z$ are a blue trio. For $K_5$ take a red ring of five and make the other lines blue.
>
> **How many?** Each colouring of $K_6$ has at least two monochromatic trios.

How to read the signs: $K_n$ is the name of the complete graph with $n$ points, whatever the drawing looks like. A colouring is a plan of the hostess. The theorem says "each", so it needs a reason that works for all plans. The sentence about $K_5$ says "there is", so one plan is enough.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Colouring of the lines | Red and full for "know each other", blue and dashed for "strangers" | Write a yes or no for each pair |
| Trio | Three lines in one colour | Say what order means here |
| Good plan for five | A ring and a star | Show that five guests are not enough |
| Look at one guest | Five greetings, two kinds, three alike | Prove a claim about all plans at once |
| Mixed corners | A harmless group has two of them | Count trios that one did not look for |

## Think about it

1. At a party of six there is a hermit, who knows nobody. Where is the trio?
2. In a good plan for five guests, can one guest know three of the others? What does each good plan for five look like, then?
3. The botanist knows the admiral from the newspaper, but the admiral has never heard of the botanist. The hostess decides to draw a red line only when both know each other, and a blue line for all other pairs. Is there still a trio at each table for six?

::: {.answers}
**Answers.** 1. Look at the other five. If two of them are strangers, they make a blue trio with the hermit, and if no two of them are strangers, any three of them are a red trio. 2. No. If a guest knows three others, the two cases with X, Y and Z give a trio, and it is the same if he is a stranger to three others. So each guest knows two and is a stranger to two. Each dot has two red lines, so the red lines make rings. A ring of three would be a trio, and five dots are too few for two rings, so there is one red ring of five. Each good plan for five is the plan of Figure 2 with other names. 3. Yes. The reason needs only that each pair has one of two colours. But blue no longer means "strangers". It means "not both".
:::

## History notes

**The party puzzle.** In July 1990 the mathematicians Ronald Graham and Joel Spencer told the story of the six guests in the magazine Scientific American. They named them Alfred, Betty, Calvin, Deborah, Edward and Frances. One could write down all 32 768 combinations and test each of them, they said, but this would be "neither practical nor insightful". Then they gave the reason that you have read here, and remarked that it had taken "just six sentences". On the same pages they quote the mathematician Theodore Motzkin: the lesson of this part of mathematics is that complete disorder is an impossibility.

*Source: R. L. Graham and J. H. Spencer, "Ramsey Theory", Scientific American, July 1990, pages 112 to 117.*
