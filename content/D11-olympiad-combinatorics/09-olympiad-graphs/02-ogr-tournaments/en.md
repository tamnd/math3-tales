---
title: Who Beat Whom?
form: 2
quote: "I have been won four times this season, and I was heavier each time."
by: "The cup, in a low voice"
---

The cup had one handle, and five people had hold of it. They had wrestled all week, each of them once against each of the others. There is no draw in this ring: a fight goes on until somebody lies on his back. Now all ten fights were over, and everybody knew for certain who had won the cup. They only did not agree on the person.

Magnus had won three fights and nobody else so many. He is as wide as a door, and he had let go of the cup at once, so as not to bend it. The tailor is small, and he had beaten Magnus. The baker had beaten the tailor. The gardener had beaten the baker and the tailor too. And the sailor had beaten the gardener, which was his only win, but he told it well.

On the cup stood a line in old letters: *For one who has an answer for everybody.* Professor Abel put on his glasses and read the small print on the foot. To have an answer for somebody means one of two things:

- I have beaten you, or
- I have beaten somebody who has beaten you.

So there are two questions. Is there always such a person, whatever the results are? And how does one find him, without looking at everybody's answers to everybody?

![Figure 1. The ten slips of paper from the week, and the cup.](figs/01-en.svg)

At home one can play such a week without wrestling. Draw five dots, and throw a coin for each two of them. It decides at which end the arrow gets its head. Then look for a dot that has an answer for the four others.

## Posts and arrows

Ten slips of paper are hard to look at. Alice made a table from them, and then a drawing: five posts, and between each two of them one rope. This time the rope needs a direction. It becomes an arrow that goes from the winner to the loser.

| Winner | has beaten | Wins |
|---|---|:-:|
| Magnus | baker, sailor, gardener | 3 |
| Baker | sailor, tailor | 2 |
| Gardener | baker, tailor | 2 |
| Tailor | Magnus, sailor | 2 |
| Sailor | gardener | 1 |

![Figure 2. Left the results as a table, right as arrows from the winner to the loser. Both say the same ten things.](figs/02-en.svg)

Much was thrown away here: how long a fight took, how loud it was, and who had slept badly. Only the winner of each pair was kept. A graph in which each two posts are joined by one arrow is called a **tournament**. The number of arrows that leave a post is its **score**, and here this is the number of wins. Each fight gives one win to somebody. So the scores together are always the number of fights, here $3+2+2+2+1=10=\frac{5\cdot4}2$.

In the drawing the line on the cup becomes short. Somebody has an answer for everybody if he can reach each other post with one arrow or with two arrows, one after the other. Such a person is called a **king** of the tournament. He has nothing to do with the king in chess.

## Always up, and round and round

Oliver had a good way to look for the best. Take anybody and ask who has beaten him. That one must be better. Ask again who has beaten this one, and so go up until nobody is above.

If one of the five had beaten all the others, this could end with him. But look at the board. The sailor was beaten by Magnus. Magnus was beaten by the tailor. The tailor was beaten by the baker. And the baker was beaten by Magnus. Oliver had gone up four times, and now he stood before Magnus again.

![Figure 3. Oliver's four steps. The arrows still go from the winner to the loser, so he always walks against them. Magnus, the tailor and the baker make a circle.](figs/03-en.svg)

The step that breaks is the word "better". If one number is greater than a second, and the second is greater than a third, then the first is greater than the third. For fights nobody has promised this. Magnus beat the baker, the baker beat the tailor, and the tailor beat Magnus.

::: {.verse}
**The Tailor's Claim**

| "The baker put me on my back,
|     The gardener did the same.
| But Magnus landed like a sack,
|     And his is now my claim.
|
| For he beat them, and I beat him,
|     And so I answer all."
| He filled the cup up to the brim
|     And drank it, being small.
:::

## Take the one with the most wins

The arrows alone go round. But the scores are numbers, and among some numbers there is a largest one. So Alice took the person with the most wins, or one of them if several have equally many. Here it is Magnus with three. Does he have an answer for everybody?

He has beaten three. Only the tailor is left, and he has beaten Magnus. When would Magnus have no answer for the tailor? Only if none of the three whom Magnus has beaten had beaten the tailor. In this ring there is no draw. So the tailor would have beaten all three of them, and Magnus as well. That would be four wins, one more than Magnus has. But nobody has more wins than Magnus. So there must be somebody among the three who has beaten the tailor. On the board there are even two, the baker and the gardener.

Nothing in this argument depends on the names or on the number five. Let $K$ be a person with the most wins, and let $s$ be the number of them. Suppose that $K$ has no answer for some $X$. Then $X$ has beaten $K$. And $X$ has beaten each of the $s$ people whom $K$ has beaten, because otherwise one of them would be an answer. So $X$ has at least $s+1$ wins. This contradicts the choice of $K$, and such an $X$ does not exist. **Whoever has the most wins is a king.**

![Figure 4. If K had no answer for X, then X would have beaten all whom K has beaten, and K too. He would have one win more.](figs/04-en.svg)

So both questions are answered. There is always such a person, and one need not compare everybody's answers. One only counts wins.

## Four kings and one cup

Oliver wanted to know if Magnus was the only one. He checked the others on the board.

| Who | Beaten directly | Through somebody else | Without an answer for |
|---|---|---|---|
| Magnus | baker, sailor, gardener | tailor (through the baker) | nobody |
| Tailor | Magnus, sailor | baker, gardener (through Magnus) | nobody |
| Baker | sailor, tailor | gardener (through the sailor), Magnus (through the tailor) | nobody |
| Gardener | baker, tailor | sailor, Magnus (through the tailor) | nobody |
| Sailor | gardener | baker, tailor (through the gardener) | Magnus |

There were four kings for one cup, and only the sailor was no king. A king need not have the most wins: the tailor has only two.

There is a reason for the crowd. If somebody has beaten all the others, he is the only king, because nobody has an answer for him. Here nobody has beaten all. So for each person there is somebody who has beaten him, and this leads to three kings.

1. Take a king $K$. In our ring this is Magnus.
2. Look only at those who have beaten $K$, and at the fights between them. Let $L$ have the most wins in this small group. Then $L$ has an answer for everybody in the group, by the rule in bold letters. He has also beaten $K$, and so through $K$ he has an answer for all whom $K$ has beaten. Nobody is left, and $L$ is a king. In our ring only the tailor has beaten Magnus, so $L$ is the tailor.
3. Somebody has beaten $L$ too. So do the second step again with $L$ in the place of $K$. It gives a king $P$ who has beaten $L$. The tailor lost to the baker and to the gardener, and the gardener beat the baker. So $P$ is the gardener.

Could $P$ be the same person as $K$? No: $P$ has beaten $L$, and $K$ lost to $L$. So there are at least three kings.

![Figure 5. Each new king comes from the group of those who have beaten the king before him. In our ring K is Magnus, L is the tailor and P is the gardener.](figs/05-en.svg)

A week with five wrestlers has ten fights, and each can end in two ways. That makes $2^{10}=1024$ possible results. A computer can go through all of them and count the kings:

| Kings | 1 | 2 | 3 | 4 | 5 |
|---|:-:|:-:|:-:|:-:|:-:|
| Results | 320 | 0 | 520 | 120 | 64 |

## A photograph for everybody

There had to be a photograph as well. The photographer wanted all five in one row, and each, except the last, was to stand in front of somebody whom he had beaten.

This is always possible. One calls them one after the other. Each newcomer walks along the row from the front and stops before the first person whom he has beaten. If there is nobody like this, he goes to the end.

| Who comes | The row afterwards, from front to back |
|---|---|
| Tailor | tailor |
| Gardener | gardener, tailor |
| Magnus | Magnus, gardener, tailor |
| Sailor | Magnus, sailor, gardener, tailor |
| Baker | Magnus, baker, sailor, gardener, tailor |

Why does it work? The newcomer has beaten the one behind him. He has passed the one in front of him, so he has not beaten that one, and without draws this means that he lost to him. Nobody else has got a new neighbour. So the row is right after each newcomer, for any number of people and any results.

![Figure 6. The photograph. Each has beaten the one behind him. The last has beaten the first.](figs/06-en.svg)

The row is no list from best to worst. The tailor stood at the very end, and he alone had beaten the man at the front.

## When to count wins

One can use all this if each two things of a group are compared exactly once and each comparison has a winner. If then one is wanted that stands well against all, take the one with the most wins, and ask what follows if it fails.

But it does not say who is the best. Let five people stand in a circle, and let each beat the next two. Then each has two wins, and all five are kings. Of the 1024 results there are 24 in which everybody has two wins, and for these the line on the cup does not help at all. And if a fight can end in a draw, the argument breaks at once, because "not beaten" no longer means "lost".

![Figure 7. Each has beaten the next two in the circle. All have two wins, and all five are kings.](figs/07-en.svg)

## The road so far

![Figure 8. From ten slips of paper to one cup.](figs/08-en.svg)

The photographer wrote some lines on the back of the picture.

::: {.verse}
**How to Stand in a Row**

| Come in and walk along the row
|     Until you meet a face
| That you have beaten, high or low,
|     And there you take your place.
|
| And if you beat no one at all,
|     Then stand behind the rest.
| The row is there for great and small.
|     It does not say who's best.
:::

The professor let all four kings drink, one after the other, and since Magnus had the most wins, he was allowed to hold the handle. The sailor washed the cup.

Then a carpenter came, and the wrestlers had to leave. He was going to build a new ring with six posts, and he wanted to stretch ropes between them. He had one wish. Nobody should be able to fall into a triangle of ropes, because one does not get out of it with dignity. How many ropes can he stretch?

## The mathematical secret

> **Tournament:** a graph in which each two vertices are joined by exactly one arrow. The score of a vertex is the number of arrows that leave it. For $n$ vertices all scores together are $\frac{n(n-1)}2$.
>
> **King:** a vertex that reaches each other vertex by one arrow or by two arrows one after the other.
>
> **Theorem:** each vertex with the largest score is a king.
>
> **Reason:** if $K$ does not reach $X$, then there is an arrow from $X$ to $K$ and to each vertex that $K$ has beaten. So the score of $X$ is larger.
>
> **More kings:** if no vertex has beaten all the others, there are at least three kings: $K$, then a king $L$ who has beaten $K$, then a king $P$ who has beaten $L$.
>
> **A row:** in each tournament all vertices can stand in one row so that each has an arrow to the next.

The letter $n$ stands for the number of wrestlers. Each of the $n$ meets $n-1$ others, and if one adds this up, each fight is counted twice. That is where the $\frac{n(n-1)}2$ comes from.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Arrows | From the winner to the loser | Draw results as a graph |
| Circle of three | Magnus, baker, tailor | Remember that "beats" is not handed on |
| The largest score | The man at the handle | Find a king by counting |
| One win more | $X$ above $K$ and all his losers | See why the largest score is enough |
| Kings in the plural | Four people and one cup | Not mistake a king for the best |
| The row | A newcomer stops before the first he has beaten | Put all into one chain |

## Think about it

1. The sailor says that he would be a king if he had won one more fight, against a person of his choice. Is he right?
2. A tournament has four wrestlers. Can all four be kings?
3. The photographer begins with the baker and calls the others in any order. Must he get the same row?

::: {.answers}
**Answers.** 1. Yes. If he beats Magnus, he has beaten the gardener and Magnus. Through the gardener he reaches the baker and the tailor, as before. 2. No. There are six fights, so the scores add up to 6. If somebody has beaten all three others, he is the only king. Otherwise the scores are 2, 2, 1, 1 or 2, 2, 2, 0, and somebody with 0 wins is no king. In the first case call the two with two wins $A$ and $B$, and let $A$ have beaten $B$. Then $A$ has beaten one more person $C$ and lost to $D$, and $B$ has beaten $C$ and $D$. So $D$ has beaten only $A$, and $C$ has beaten only $D$. Then $C$ reaches $D$ and $A$, but not $B$. 3. No. If they come in the order baker, tailor, sailor, gardener, Magnus, the row in the end is Magnus, gardener, baker, tailor, sailor. There can be several good rows for the same results, and the reason promises only that there is one.
:::

## History notes

**Kings in the chicken yard.** In 1953 H. G. Landau wrote an article about dominance relations and the structure of animal societies. He proved there that whoever has the largest score reaches all the others in one or two steps. The word "king" is younger. Stephen Maurer chose it in an article of 1980 in which he explained such a model for flocks of chickens, and it has the title "The King Chicken Theorems". Beside the kings he put the serfs, whom everybody reaches in one or two steps. He also found how many kings a flock can have: each number from one up to the whole flock is possible, except that there are never exactly two, and that a flock of four never has four.

*Source: A. El Zein, "About kings and dominating sets in tournaments", Australasian Journal of Combinatorics 91, 2025.*
