---
title: Marbles That Push
form: 2
quote: "I have nothing against the others. I only wish that they were somewhere else."
by: "Marble C, first in the left bowl and then in the right one"
---

There were seven marbles, and each of them had a magnet inside and somebody whom it could not bear. This is not unusual among marbles, and among people it is the reason why dining tables are made so long.

They lay in two bowls that stood rim to rim, four in the left bowl and three in the right one, and each had a letter scratched into its glass. Some pairs push each other, and others do not mind each other at all. Between the bowls is a little gate, and it has one rule:

**If a marble is pushed by more marbles in its own bowl than in the other bowl, it hops through the gate into the other bowl. The gate lets only one marble through at a time. If several want to hop, any one of them may go first.**

![Figure 1. Seven marbles in two bowls. A line joins two marbles that push each other. An orange line lies inside one bowl, and a grey line goes across from one bowl to the other.](figs/01-en.svg)

It was late. Corbren is the last one in the hall each evening, and he puts out the lamp only when nothing moves any more, for a marble that rolls in the dark is not found again until spring. Now he sat on his stool beside the two bowls with his coat on. Would he get home today? Would he ever get home?

You can play this with seven slips of paper and two plates. Write a letter on each slip. The eleven pairs that push each other are AB, AC, AE, BC, BE, CD, CE, CG, DF, EF and FG. Look for a marble that wants to hop, move it over, and begin again.

## The marble that came back

Alice and Oliver took the marbles one by one. F lay in the right bowl, where D and G pushed it. In the left bowl only E pushed it. Two is more than one, so F hopped.

![Figure 2. The first hop. In the right bowl F is pushed by two marbles, in the left bowl only by one.](figs/02-en.svg)

Let us call a marble **restless** if the rule sends it over. Oliver thought that rest must come when the restless marbles run out, and so he counted them before each hop. At the start there were five. After F had hopped there were four, and after C there were three. Then E went over, and only one was left. He had already taken Corbren's cap from its hook for him when he saw which one it was. It was C. It had hopped to the right a moment ago, E had come after it, and now it wanted to go back.

![Figure 3. The bowls at the start and after each of the five hops F, C, E, C, B. The marble with the dark ring hops next. After the last hop no marble is restless.](figs/03-en.svg)

C hopped back to the left. There it pushed A and B, who had been lying peacefully, and now two marbles were restless instead of one. Oliver hung the cap on its hook again.

This is the place where counting the restless marbles breaks. Each marble that hops looks after itself, and in its new bowl it may disturb marbles that were at rest. Nobody hops for the last time and knows it. A marble can come back, and as far as Oliver could see the whole company could hop round in a ring until spring.

::: {.verse}
**Good Neighbours**

| "I cannot live with B," said C,
|     "I cannot live with A."
| It packed its magnet in its glass
|     And rolled itself away.
|
| But G and D were waiting there,
|     And E came close behind.
| So C went home to A and B,
|     And B made up its mind.
:::

## Count the quarrels and not the marbles

"How many of them are angry?" asked Oliver.

"It takes two to push," said Alice.

She meant this. A marble alone is not restless. It is restless because of others, so what one ought to count lies between two marbles. Alice looked at the lines instead of the letters. She counted the pushing pairs that lie **inside** a bowl, together, and she called their number $f$. At the start six such pairs lay in the left bowl, AB, AC, AE, BC, BE and CE, and two in the right one, DF and FG. So $f=8$.

What does one hop do to $f$? Only the lines of the marble that hops can change. Say that it is pushed by $a$ marbles in its old bowl and by $b$ marbles in the other one.

![Figure 4. The third hop, seen from marble E. Its three orange lines stretch across and turn grey. Its one grey line comes inside and turns orange. D and G are pale, because they have no line to E.](figs/04-en.svg)

The $a$ lines that lay inside now go across. The $b$ lines that went across now lie inside. All other lines stay what they were. So

$$f\ \longrightarrow\ f-a+b,$$

and the rule lets a marble hop only if $a$ is more than $b$. Both are whole numbers, so $f$ falls by at least $1$.

And what about the trouble that a marble makes in its new bowl? It is counted already. When C comes back in the fourth hop, its lines to A and B come inside. These are the $b=2$ new quarrels. But for them $a=3$ old ones are over, with D, E and G.

| Hop | Marble | Pushed in its old bowl | Pushed in the other bowl | Pairs inside, $f$ |
|---|---|---:|---:|---:|
| start | | | | 8 |
| 1 | F | 2 | 1 | 7 |
| 2 | C | 3 | 2 | 6 |
| 3 | E | 3 | 1 | 4 |
| 4 | C | 3 | 2 | 3 |
| 5 | B | 2 | 1 | 2 |

Look at the fourth hop in the table. C is back in the bowl where it began, and yet nothing has been undone, because $f$ was $7$ when it left and is $3$ now that it has returned. The marble has come back. The position has not, and it never will.

![Figure 5. The two counts after each hop. The number of restless marbles goes up once. The number of pairs inside only falls.](figs/05-en.svg)

## Why Corbren gets home

The number $f$ is a **monovariant**, and like the total of the board with the bells it never stands still: it falls at every hop. But does a thing that always falls have to stop?

Here it does, for two reasons together. It is a whole number, and it cannot fall below $0$, since nobody can have fewer than no quarrels. From $8$ a whole number can step down at most eight times. So, from this start, Corbren will see at most eight hops, no matter who goes first. Today there were five.

The same reason works far away from marbles:

**If each move makes a whole number smaller, and this number is never negative, then there are at most as many moves as the number says at the start.**

Take away one of the two conditions, and the promise is gone. Corbren, who was feeling better, had opened a tin and given Oliver a biscuit. There was only this one, so Oliver wanted it to last. He resolved never to eat more than half of what was there. He ate half, and then half of the rest, and then half of that. What was left was

$$1,\quad \frac12,\quad \frac14,\quad \frac18,\quad \frac1{16},\ \ldots$$

![Figure 6. What is left of the biscuit. The number falls at each bite, it is never below 0, and it need not stop, because the steps get smaller and smaller.](figs/06-en.svg)

This number falls too, and it is never negative. But it is no whole number, and its steps shrink along with it. There is always another half, so the falling number promises no end, and after six bites Oliver was sitting in front of a sixty-fourth of a biscuit, full of good will. If he had eaten at least one crumb of a fixed size each time, it would have been over long ago. So fractions do no harm in themselves. What we need is a least step that stays the same.

| What falls | How it falls | Is there a floor? | Must it stop? |
|---|---|---|---|
| The pairs inside the bowls | By at least 1 | Yes, 0 | Yes |
| The biscuit, eaten by halves | By half of what is left | Yes, 0 | No |
| The biscuit, eaten by crumbs of one size | By one crumb | Yes, 0 | Yes |
| 2, 1, 0, −1, −2 and so on | By 1 | No | No |

::: {.verse}
**The Well-Kept Biscuit**

| He ate one half, he kept one half,
|     And halved the half once more.
| Each time the piece upon his plate
|     Was smaller than before.
|
| "It's getting less!" "It always is,"
|     Said Alice, "that is clear.
| But if the bites grow smaller too,
|     You'll still be here next year."
:::

## What lies in the bowls at the end

At the end C, A and F lay in the left bowl, and B, D, E and G in the right one. No marble was restless, so each had at least as many pushers in the other bowl as in its own. Add this up over all seven marbles. Each pair is then counted twice, once from each of its two marbles, both for the pairs inside and for the pairs across. So at least as many pairs go across as lie inside, and this means that **at least half of all pairs are kept apart**. In our bowls it is nine of eleven, and only AC and BE still lie together.

The last $f$ need not be the smallest one that the bowls allow. If A hops first, then B and then F, all marbles are at rest after three hops, and $f$ is $3$. The falling number promises rest, and not the best way to divide the marbles.

This is more than a game with glass. Put in place of the marbles people who cannot stand each other, and in place of the bowls two tables. Or take plants that steal each other's light, and two flower beds. If there are chairs enough at both, one can begin with any seating plan, however foolish, and move one unhappy guest at a time. It must come to an end, and then nobody has more enemies at his own table than at the other one.

But "one at a time" is a part of the promise. Alice took two marbles that push each other, laid both into the left bowl, and opened the gate as wide as it would go. Both were restless, so both hopped at the same moment. Now they lay together in the right bowl, were as angry as before, and hopped back.

![Figure 7. With a wide gate two marbles hop at the same moment. The pair is inside before and after, so the number of pairs inside stays 1.](figs/07-en.svg)

Here $f$ is $1$ and stays $1$, and they would be hopping still. Each line was going to go across, if only the other end had waited. When Alice closed the gate again, one marble hopped, and there was peace.

## The road so far

So look for such a number wherever a rule is repeated "as long as" something is not in order. Ask what one move does to it, ask whether it is a whole number, and ask where its floor is.

![Figure 8. From the quarrel to the promise. The third box and the fourth box are both needed.](figs/08-en.svg)

Corbren put out the lamp. In the dark nothing rolled. Beside the door stood another board, which had no end at the bottom and was full of pegs, and at the top of it there was a place that no peg had ever reached. Can a number that only falls also tell us how far one can get?

## The mathematical secret

> **The rule.** A marble hops if it has $a$ pushers in its own bowl and $b$ in the other one, and $a>b$. Only one marble hops at a time.
>
> **The falling number.** Let $f$ be the number of pushing pairs inside the bowls. One hop changes $f$ to $f-(a-b)$, so $f$ falls by at least $1$.
>
> **The principle.** If a number $f$ is always whole, never negative, and smaller after each move, then from a start with the value $f_0$ there are at most $f_0$ moves.
>
> The principle holds also if $f$ is no whole number but falls each time by at least a fixed $\delta>0$. Then there are at most $f_0/\delta$ moves.
>
> **At the end** at least half of all pushing pairs go across from bowl to bowl.

The sign $\delta$ is the Greek letter delta, and it stands here for the least step. The small $0$ in $f_0$ says "at the start".

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Count pairs, not marbles | The lines between the letters | Find a number that no hop makes larger |
| One hop | $a$ lines go out, $b$ lines come in | See that the number falls by $a-b$ |
| Whole number with a floor | Eight steps down to 0 | Promise the end, and at most how many moves |
| Least step | Half a biscuit, and half of the rest | Know when a falling number promises nothing |
| One at a time | Two marbles in a wide gate | Remember that the promise belongs to the rule |

## Think about it

1. At the start five marbles are restless. Would the hall come to rest also if B hops first and not F?
2. Three marbles all push each other. Can one lay them into the bowls so that no pair lies inside?
3. Oliver walks to the door, which is ten metres away. Each step is at least $20$ centimetres long and brings him nearer by its full length. How many steps are there at most, and why does the biscuit not disturb this answer?

::: {.answers}
**Answers.** 1. Yes. The number $f$ falls at every hop that the rule allows, and nobody asked who begins. Only the last picture may be another one, and the last $f$ too. 2. No. There are three marbles and two bowls, so two of them lie in the same bowl, and these two push each other. One pair always lies inside. 3. At most $50$, because $1000:20=50$. His distance need not be a whole number, but it falls by at least a fixed amount each time. The bites of the biscuit had no such least size.
:::

## History notes

**A net that rolls downhill.** In 1982 the physicist John Hopfield described a net of nodes that can remember patterns. In this first work each node has the value 0 or 1, and the connections between the nodes have different strengths. The net goes through its nodes one by one and asks each time: does a number for the whole net, the energy, get smaller if this node changes its value? If it does, the node changes. Hopfield compared this with a ball that rolls through a landscape of peaks and valleys and stops in a valley. For such work he received the Nobel Prize in Physics in 2024, together with Geoffrey Hinton. Like our marbles, the nodes have their turn one after another.

*Source: The Nobel Prize, "They used physics to find patterns in information", popular science background to the prize in physics of 2024.*
