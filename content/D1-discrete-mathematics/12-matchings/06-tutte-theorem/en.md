---
title: Pairs without Two Sides
form: 2
quote: "We are five. We have been five since breakfast, and nobody has done anything about it."
by: "One of the five"
---

Eight rowing boats lay at the landing stage, and beside them stood sixteen people who were looking at each other. The sailor lent the boats, and he had two rules. In each boat sit exactly two, for one rows and the other one says where to. And the two have to know each other, because on a lake one cannot simply walk away.

Three coaches had brought the guests, a red one, a blue one and a yellow one, with five people in each. On the journey some of them had become acquainted. The sixteenth was the clerk himself. From each coach he knew only the one person who had asked him the way.

Alice drew the whole company, one dot for each person and one line for each acquaintance. Then she counted. Each of the sixteen knew exactly three others.

![Figure 1. Sixteen people and three acquaintances for each. The clerk is in the middle.](figs/01-en.svg)

"Sixteen is even, and nobody is short of friends," said Oliver. "In an hour we shall all be on the water."

## Seven boats

After an hour seven boats were on the water. Oliver had rowed back and forth between them and had put people from one boat into another. He had looked for chains with two free ends, as in the night of the miller. It was always seven.

| Coach | In boats with people of the same coach | In a boat with the clerk | On the shore |
| --- | --- | --- | --- |
| red | 4 | 1 | 0 |
| blue | 4 | 0 | 1 |
| yellow | 4 | 0 | 1 |

On the stage stood one guest from the blue coach and one from the yellow one, and they did not know each other.

On Monday the obstacle had been a small number of guards, and on Tuesday a group with too few jobs. Alice tried both. She looked for a group of people who knew too few others, and there was none. Then she looked for guards, one at an end of each line. If seven had been enough, that would have been the reason, for each boat needs a guard of its own. But inside each coach there is a ring of five, like the one of the children on Monday, and such a ring needs three guards. For three coaches that makes nine. The old obstacles were not there, and still there was no eighth boat.

She made the company smaller, until she could see all of it at once. Three people who all know each other have one boat, and one of them stays on the shore. Each of the three has two friends, and no group is short of anybody. Only the number is wrong. Three is odd.

## One goes for a walk

Oliver called all boats back to the landing stage. The clerk was a little tired by now, and he asked whether he might go for a walk.

And when he had gone, Alice saw it. All the lines between the coaches had passed through him. Without him the company fell apart into three groups, and nobody in one of them knew anybody in another.

![Figure 2. The same company without the clerk. Three groups of five remain, and five is odd. On the right one sees him on his walk.](figs/02-en.svg)

A group of five cannot sit in boats of two without leaving one over. So in each of the three groups at least one person needs somebody from outside. And who is there outside? Only the clerk. He can take one of them into his boat. Three people need him, he has room for one, and two remain on the shore. No rowing back and forth could help.

This was again an obstacle that one could see, and it was of a new kind. Send some people for a walk, and look at the groups that remain. Each group with an odd number has to send at least one person to somebody who is out walking, and each walker takes only one. So if there are more odd groups than walkers, then not everybody finds a boat. And the difference says how many stay on the shore at least.

| Company | Out for a walk | Odd groups that remain | On the shore at least |
| --- | --- | --- | --- |
| three friends in a ring | nobody | 1 | 1 |
| five in a ring | nobody | 1 | 1 |
| one person with three friends, who know only that person | that person | 3 | 2 |
| the sixteen | the clerk | 3 | 2 |
| six in a ring | every second one | 3 | 0 |

In the last row three people walk and three remain, each of them alone, and one is an odd number too. But three walkers can look after three. No obstacle there, and six in a ring do fill three boats.

![Figure 3. Four small companies. The white dots are the people who go for a walk, and each frame holds an odd group.](figs/03-en.svg)

::: {.verse}
**The Fifth**

| Two took the first boat, two the next,
|     And one stood on the stone.
| We changed about and changed again,
|     And one still stood alone.
|
| We asked the clerk to come along,
|     He bowed and took a seat.
| But from the other coaches, two
|     Were still left on their feet.
|
| We have no quarrel with the lake,
|     The boats are sound and dry.
| But two and two make only four,
|     And one must wave goodbye.
:::

## Is there any other obstacle?

Oliver was not content. Perhaps there were companies with no obstacle of this kind, and still they could not fill the boats. Then one would look all afternoon for the walkers and find none, and one would know nothing.

William Tutte proved in 1947 that there are no such companies. If the odd groups never outnumber the walkers, whoever is sent for a walk, then everybody finds a boat. The odd groups are the only obstacle. In 1958 Claude Berge, whom we met in the night of the miller, added how many must stay on the shore. One takes the greatest difference between odd groups and walkers that can be reached, and with the best plan exactly so many are left.

That such an obstacle makes the boats impossible, we have just seen. That there is no other obstacle is longer to prove, and in this tale it is taken on trust. For Hall's theorem and for the guards the friends had found the whole reason themselves. Here they had half of it, and Alice wrote *half* beside it.

But a theorem that one trusts can still be put to work, and there was an occasion at once.

## The ten musicians

The musicians came down to the lake as well. They were ten, and by chance each of them also knew exactly three others. Oliver took the paper and looked for somebody in the middle.

There was nobody. In the company of the sixteen, one only had to cut the line between the clerk and the red coach, and the red coach stood apart. A line of this kind is called a *bridge*. The musicians had no bridge at all. Whichever single line one crossed out, they still hung together.

"Then they all find a boat," said Alice. "And I can tell you why before anybody sits down."

First she counted in the red coach. Five people with three lines each make $3\cdot5=15$ ends of lines. Each of the seven lines inside the coach uses two of these ends. So $15-14=1$ end is left, for the line to the clerk.

Now send any people for a walk, and look at any odd group that remains, say with $k$ people. It has $3k$ ends of lines. The lines inside use up an even number of them. And because $k$ is odd, $3k$ is odd too. So an odd number of ends is left, and an odd number of lines goes from the group to the walkers.

It could be one, as for the red coach. But a group that hangs on one line hangs on a bridge, and there are no bridges here. So there are at least three lines.

Now look from the other side. Each walker also has only three lines. If each odd group uses up at least three lines of the walkers, and each walker has only three, then there cannot be more odd groups than walkers. There is no obstacle, and by Tutte's theorem all find a boat.

![Figure 4. An odd group with three friends for each sends out an odd number of lines. If it is one line, that line is a bridge.](figs/04-en.svg)

Julius Petersen proved this in 1891, in another way and long before Tutte. *If everybody knows three others and there is no bridge, everybody finds a boat.* And the argument did not say who sits with whom. So Oliver still had something to do, and it took him two minutes. In the drawing five musicians stand on the outside and five on the inside, and each took the one opposite.

![Figure 5. Ten musicians without a bridge, and their five boats. This drawing is known as the Petersen graph.](figs/05-en.svg)

## The eighth boat

The clerk came back from his walk with wet shoes. For the third time in this week he got out the second stamp. THIS CANNOT BE DONE. Beneath it there was room for one line, and he wrote: *Take me away, and three groups of five remain.*

He was rather proud of it. Then he looked at the two people who had been left over. "May I introduce you?" he said.

They shook hands, and that was one line more. A guest from the blue coach and a guest from the yellow coach got into the eighth boat, and by the middle of the lake they had found out that they had the same dentist. An obstacle that one can see also shows where help is needed. Another acquaintance inside the red coach would not have helped at all.

![Figure 6. One new acquaintance, and the eighth boat.](figs/06-en.svg)

## The road so far

![Figure 7. From the landing stage to the eighth boat.](figs/07-en.svg)

At six o'clock the feast began. There was soup, there were duets, and each door had its guard. The three aunts sat side by side, and their cousin sat at the far end, near an open window. The clerk danced only once, for he said that he had to think of the book.

Late at night there were only the broom, the bench and a heap of playing cards in the hall. Alice picked up the cards. If one deals them into thirteen heaps, can one always take one card from each heap, so that all thirteen values are there?

## The mathematical secret

Now $G$ is any graph, with or without two sides, and $S$ is a set of vertices, the people who go for a walk. $G-S$ is the graph without them and without their edges.

> **Odd component:** a component is a group of vertices that hangs together and has no edge to the others. It is odd if its number of vertices is odd. The number of odd components of $G-S$ is written $\operatorname{odd}(G-S)$.
>
> **Tutte's theorem:** $G$ has a perfect matching if and only if $\operatorname{odd}(G-S)\le|S|$ for every set $S$ of vertices.
>
> **The formula of Tutte and Berge:** a largest matching leaves exactly as many vertices without a partner as the greatest value of $\operatorname{odd}(G-S)-|S|$.
>
> **Bridge:** an edge whose removal breaks a component into two. An edge is what we call a line in the tale.
>
> **Petersen's theorem:** if each vertex has degree $3$, that is, three edges, and there is no bridge, then $G$ has a perfect matching.

Read $\operatorname{odd}(G-S)\le|S|$ as "there are at most as many odd groups as walkers". The set $S$ may also be empty. Then the condition says that no component of $G$ is odd. The part "only if" of Tutte's theorem was proved in the tale. The part "if" and the formula were taken on trust. Reinhard Diestel proves the part "if" in his book "Graph Theory", in Chapter 2.

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |
| Odd group | Five friends and two boats | One person too many, whatever one does |
| Send some for a walk | The clerk with wet shoes | To make the obstacle visible |
| Tutte's theorem | More odd groups than walkers | The only obstacle, taken on trust |
| Bridge | The one line to the red coach | To see where a company falls apart |
| Three lines each | $15-14=1$ | The proof of Petersen's theorem |
| A new line | Two people with one dentist | To help in the right place |

## Think about it

1. One person has five friends, and these five do not know each other. How many of the six stay on the shore at least? Whom does one send for a walk?
2. Two rings of three share one person, so there are five people. How many boats can they fill? Which walkers show that there are no more?
3. In a company everybody knows exactly three others. Why is the number of people even?

::: {.answers}
**Answers.** 1. Four. One sends the person in the middle for a walk. Five groups of one person remain, all of them odd, and $5-1=4$. 2. Two boats. Nobody has to go for a walk: the company itself is one odd group of five, and $1-0=1$ stays on the shore. If the shared person goes for a walk, two groups of two remain, and both are even, so this shows nothing. 3. Count the ends of the lines. With $n$ people there are $3n$ ends, and each line has two of them. So $3n$ is even, and therefore $n$ is even too.
:::

## History notes

**Before the famous graph.** Julius Petersen came from a poor family in Denmark. At fifteen he had to leave school, and he became an apprentice in the grocery of his uncle. After about a year the uncle died and left him some money, and with it Petersen went back to school. In 1891 he published a long paper on graphs in which each vertex has the same degree, and the theorem of the ten musicians is in it. The graph of Figure 5, which bears his name, is not there. It appeared in a later paper, in 1898.

*Source: J. J. O'Connor and E. F. Robertson, "Julius Petersen", MacTutor History of Mathematics.*

**A chemist reads a machine.** William Tutte had studied chemistry at Cambridge when he was called to the code breakers at Bletchley Park in January 1941. On 30 August of that year a German radio operator sent a long secret message twice, the second time with small changes. From these two John Tiltman worked out the long row of letters, the key, that the machine had mixed into the message. About three months later Tutte was given this key. From it alone he found a wheel with $41$ teeth in a machine that he had never seen, and then one with $31$. Together with others he found all twelve wheels. After the war he became a mathematician, and his theorem about odd components appeared in 1947.

*Source: W. T. Tutte, "FISH and I", University of Waterloo, 1998; J. J. O'Connor and E. F. Robertson, "William Thomas Tutte", MacTutor History of Mathematics.*
