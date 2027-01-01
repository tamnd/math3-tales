---
title: Arrows on a Wheel
form: 2
quote: "I have been running all evening, and I have been in front the whole time."
by: "A wooden horse on the merry-go-round"
---

Mirrors have one weakness. If you breathe on the glass and draw in the mist with your finger, the drawing is gone when the mist is gone, but it comes back with the next breath. The mirror cleaner had already polished the little man away four times that week. And four times some visitor with a cold had leaned too close, and there he stood again, with his ladder, his very small socks and a challenge written beside him:

**I climb three rungs up and two rungs down, one rung with each arrow. In how many orders can I do it, if after each arrow I must be above the floor?**

Below that stood in smaller letters: "And how many orders are there with four rungs up and three down?"

![Figure 1. The little man starts on the floor, which is height 0. The floor has just been mopped. After each arrow he must stand on rung 1 or higher.](figs/01-en.svg)

He begins on the floor, and nobody minds that. But from the first arrow on he may not touch it again, not even for a moment, because the floor of the hall is wet and his socks are all he has. At the end he stands on rung 1, whatever the order was, since three up and two down make one up. We shall call an order of the arrows a **row**, and a row that keeps his socks dry a **good row**.

This can be tried without a mirror. Take five coins, let heads be up and tails be down, lay three heads and two tails in a row, and move a button up and down on a ladder of paper. How many good rows do you find? And if you have them all, can you say why there are that many?

## A fifth of them, or so it seemed

Alice wrote down all the rows. Two of the five places belong to the arrows down, and two places out of five can be chosen in $5\cdot4\div2=10$ ways, just like the two cuts among the five marks of tale 7.1. She climbed through each row with her finger.

![Figure 2. The ten rows of three up and two down, each drawn as a climb. The blue line is the wet floor. Only two climbs stay above it after each arrow.](figs/02-en.svg)

Two rows are good. They are "up, up, up, down, down" and "up, up, down, up, down". In all others the socks get wet at some point.

::: {.verse}
**Wet Socks**

| Three arrows up, two arrows down,
|     The floor is wet below.
| Up first, of course, and up again,
|     But then which way to go?
|
| Two up, then down, then up, then down:
|     His socks are dry as yet.
| Two up, two down, and up too late:
|     And that's how socks get wet.
:::

"Two of ten is a fifth," said Oliver, and since he liked to be done with things, he turned to the small letters at once. With four up and three down there are seven places, and three of them go down. That makes $7\cdot6\cdot5\div6=35$ rows, for one divides by 6 because three places can be named in six orders. A fifth of 35 is 7. He wrote a 7 on the glass.

Alice needed a quarter of an hour and a good deal of mist for the 35 climbs. She found 5 good rows. She looked for two more until the glass had dried, and there were none.

Oliver's 7 was no wild guess. One fifth was quite right in the first case. But he had taken the fraction along without asking where it came from, and so he could not see that it would change. In the first case one row out of 5 is good, and in the second case one out of 7. What did the first rows have five of, and the second ones seven?

## The row loses its beginning

The mirror cleaner had been waiting for the mirror, and her bucket had been waiting with her. It stood on a cart with four wheels, and each wheel had five spokes, and so five gaps between the spokes. She took the soap, wrote the five arrows of one of Alice's bad rows into the gaps, all the way round, and gave the wheel a push.

It was still the same arrows in the same order. But when the wheel stood still, nobody could say any more which arrow was the first one.

![Figure 3. The row down, up, down, up, up is bent to a wheel. One can start to read at any of the five places, always clockwise.](figs/03-en.svg)

On a wheel one may start where one likes, and so a single wheel gives five rows. Alice tried all five starts.

| Start at place | The row | Heights after each arrow | Dry socks? |
|---:|---|---|---|
| 1 | down, up, down, up, up | −1, 0, −1, 0, 1 | no |
| 2 | up, down, up, up, down | 1, 0, 1, 2, 1 | no |
| 3 | down, up, up, down, up | −1, 0, 1, 0, 1 | no |
| 4 | up, up, down, up, down | 1, 2, 1, 2, 1 | yes |
| 5 | up, down, up, down, up | 1, 0, 1, 0, 1 | no |

A height of −1 lies one step below the floor. We let the little man go there in our thoughts, so that the count does not stop.

Exactly one of the five starts was good. The other wheel, with three arrows up side by side, has exactly one good start as well. Two wheels are not much to go by, however. If one good start belongs to each wheel, there must be something about wheels that makes it so.

## Twice around

Let him climb round the wheel from place 1, and when he has finished the round, let him simply go on and climb it a second time.

![Figure 4. The climb over two rounds of the same wheel. The second round is the first one, lifted by one rung. The ring marks the last moment at the lowest height, and the dashed ring marks the same moment one round later, one rung higher.](figs/04-en.svg)

After a full round he stands one rung higher, because there is one arrow more up than down. So the second round looks just like the first, only everything happens one rung higher. This is all that we need.

Each start brings its own floor with it, namely the height at which one starts. A start is good if the next five arrows never bring him back to that height or below it. Now look for the lowest height of the first round. The round has five moments, one just before each arrow, and the very beginning is one of them. On the other wheel, "up, up, up, down, down", he is at the lowest height 0 only at the beginning, and so place 1 is the good start. In Figure 4 the lowest height is −1, and he is there twice. Take the **last** of these moments. It comes just before the arrow at place 4. All the starts of the round are of three kinds.

| The start | What happens in the next five arrows | Good? |
|---|---|---|
| at the last lowest moment | The rest of the first round is higher, or else this was not the last lowest moment. In the second round everything is at least one rung above the lowest height | yes |
| earlier than that | He is at least as high as the lowest height. The last lowest moment is still to come in this round, so he comes down to his own height or below it | no |
| later than that | He is at least one rung above the lowest height. Before five arrows are over, the same lowest moment comes back in the second round, one rung higher, and that is not above him | no |

Look at the table once more and search it for the number five. It occurs only as the length of one round. The reason holds for each wheel, with as many arrows as you like, as long as there is one arrow more up than down. Each such wheel has exactly one good start.

## Ten divided by five

Now the count is short. Take all ten rows and put together those that come from the same wheel. Does each wheel really give five different rows, or could two starts give the same row? If they did, the wheel would look the same after some turn. Then this turn would carry the good start to another good start, and we know that there is only one. So the five rows are different, each wheel takes five rows out of the ten, and one of the five is good:

$$10\div5=2$$

![Figure 5. The ten rows on their two wheels. Each wheel has one good start, marked by a ring, and below it stands the good row.](figs/05-en.svg)

This is a pairing too, though not one to one as the planks of tale 7.1 were with their answers. Here five rows belong to one good row, and always exactly five, and that is why one may divide. Oliver went back to the small letters. Seven arrows make a wheel with seven places, each wheel has one good start, and so $35\div7=5$.

| Arrows up | Arrows down | All rows | Places on the wheel | Good rows |
|---:|---:|---:|---:|---:|
| 2 | 1 | 3 | 3 | 1 |
| 3 | 2 | 10 | 5 | 2 |
| 4 | 3 | 35 | 7 | 5 |
| 5 | 4 | 126 | 9 | 14 |

Whoever has read "Shirts within Shirts", tale 7.4 of volume D1, will know these numbers. The 1, 2, 5, 14 are the **Catalan numbers**, which count there, among other things, in how many ways one can cut a polygon into triangles. There they came out of a rule that leads from one number to the next. Here each comes out of one division.

## Where the wheel helps, and where it does not

You recognise the trick by a condition that depends on where one begins. Then it is worth while to close the row to a ring and to ask how many starts are good. Somebody draws votes from a box, three for the cat and two for the dog, one by one. How often is the cat in front after every single vote? That is the little man again, so it happens in one fifth of all orders.

But the one arrow too many is really needed. Give him two up and two down.

![Figure 6. Two up and two down: both wheels bring him back to his own height after one round. The second wheel looks the same after half a turn.](figs/06-en.svg)

After the last arrow he is on the floor again, whatever he does, so none of the six rows is good, and no start is good. The division breaks down as well. The wheel up, up, down, down gives four different rows, and the wheel up, down, up, down gives only two, because half a turn changes nothing. Six rows, divided by four places, would be one and a half.

## The road so far

![Figure 7. The road from the row to the number, for three up and two down. The small line gives the number or the fact behind each step.](figs/07-en.svg)

::: {.verse}
**Twice Around**

| A row has got a first and last,
|     A wheel has none at all.
| Go round it twice, and watch for where
|     The lowest footsteps fall.
|
| The last of them is where to start,
|     For after that you rise,
| Start elsewhere, and the floor comes back
|     To catch you by surprise.
:::

The mirror cleaner polished the glass for the fifth time and looked at it with satisfaction until somebody sneezed. At the far end of the hall a band was tuning up, and on a chair beside it lay two heaps of coins, one from the teams that had to pay and one for the teams that would be paid. So far each of our pairings has kept everybody. What is it good for if each pair, as soon as it has found itself, disappears?

## The mathematical secret

> **One good start.** Write $a$ arrows up and $b$ arrows down around a wheel, with $a=b+1$. Exactly one of the $a+b$ starts gives a row whose height is above $0$ after each arrow. It is the start at the last moment of the first round at which the climb has its lowest height.
>
> **The count.** With $n+1$ arrows up and $n$ arrows down there are
> $$C_n=\frac1{2n+1}\binom{2n+1}{n}$$
> good rows. These are the **Catalan numbers**.

How to read the signs: $\binom{2n+1}{n}$ is the number of ways to choose the $n$ places for the arrows down among all $2n+1$ places. The fraction in front divides by the number of places on the wheel. For $n=2$ this is $\frac15\cdot10=2$.

Now let there be $k$ arrows more up than down. Then a round ends $k$ rungs higher, and exactly $k$ of the starts are good. To see this, let the man climb on and on, round after round. He comes to each height for a last time, and the good starts are these last moments, because after them he is always higher. Each round ends $k$ rungs higher, so there are $k$ new last moments in each round.

![Figure 8. Four up and two down, so $k=2$. The man is at height 0 for the last time before place 3, and at height 1 for the last time before place 4. These are the two good starts. The next round has the same two places, two rungs higher.](figs/08-en.svg)

Such a wheel can look the same after a part of a turn, so here one does not count wheels. One counts pairs of a row and a good start. For four up and two down there are 15 rows with 2 good starts each, which makes 30 pairs. Each good row comes out of 6 pairs, one for each place where the start can be. So there are $30\div6=5$ good rows. In the same way the good rows are always the part $\frac{a-b}{a+b}$ of all rows. It matters that an arrow never goes up by more than one rung. With one step of three up and one step of one down, a round ends two rungs higher, but only one start is good.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A fraction without a reason | The 7 on the glass | Ask where a fraction comes from before you use it again |
| The wheel | The cart wheel with five arrows | Take the beginning away from a row |
| The good start | The last lowest step of two rounds | Know that each wheel has exactly one |
| Five to one | Two wheels with five rows each | Count by dividing |
| No arrow too many | Two up and two down | Know when the wheel gives nothing |

## Think about it

1. Read this row round a wheel: up, down, down, up, up, down, up. At which place is the good start?
2. The little man climbs five up and two down. How many good rows are there? The last part of the secret helps.
3. Why does the good row never begin with up, down?

::: {.answers}
**Answers.** 1. At place 4. The heights are 0, then 1, 0, −1, 0, 1, 0, 1. The lowest height −1 comes only once, after the third arrow. The row from there is up, up, down, up, up, down, down. 2. There are $7\cdot6\div2=21$ rows, and three of seven starts are good, so there are $21\cdot3\div7=9$ good rows. 3. After up, down he is on the floor again, with the second arrow already.
:::

## History notes

**Half a page about votes.** In 1887 Joseph Bertrand printed a note of half a page. Two candidates get $m$ and $n$ votes, and $m$ is the larger number. How likely is it that the first one leads during the whole count? His answer was $\frac{m-n}{m+n}$, and he added that such a simple result could probably be shown in a more direct way. In the same year and in the same journal Désiré André gave a short proof. Books often say that André used a mirror, and reflected a part of the path in the line of the floor. That method came later, in a paper by Dmitry Mirimanoff in 1923.

*Source: I. Pak, "History of Catalan Numbers", arXiv:1408.5711, 2014.*

**One wrong line in 1758.** Johann Andreas von Segner counted in how many ways a polygon can be cut into triangles. He found a rule that leads from each number to the next, and worked out a table with it. But in one line, where 742,900 should stand, he made a mistake in the sum, and after that all larger numbers were wrong too. Leonhard Euler had Segner's paper printed, with a summary of his own in front, in which he praised it, corrected the table and carried it further.

*Source: I. Pak, "History of Catalan Numbers", arXiv:1408.5711, 2014.*
