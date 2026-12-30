---
title: The Night of the Sixty Beans
form: 2
quote: "The other fifty-nine are a law of nature. I am Arthur."
by: "The red bean"
---

Arthur lives over the café in Clock Square, in a kitchen with one lamp, one table and four saucers that do not belong together. Every evening he asks his coin whether there will be soup. For nine evenings running the coin had said no, and so there was a bag of white beans on the shelf, soaked, dried again and a little offended.

"Can one make a thing forget its start, here on this table?" asked Alice.

Arthur looked at his coin, and the coin was in favour. He put three of the saucers on the table, gave the fourth to Oliver to hold, and trimmed the lamp. They stayed until it was light. This page tells you what they did, so that you can do it too.

## The laboratory

### First experiment: beans that walk

You need $60$ dry white beans, a pen, three saucers and a cup. Mark one side of each bean with a dot. Now each bean is its own coin. Colour one bean red, for it has a part of its own. (Arthur's red bean was called Arthur. He raised his hat to it.)

1. Put the saucers in a ring, and all sixty beans into the first one.
2. Shake the beans of one saucer in the cup and tip them out beside it. A bean with its dot up goes back into its saucer. A bean with its dot down goes on to the next saucer.
3. Do this for all three saucers before you mix anything. That is one round. Count, write down, and begin again.

Before you start, guess. How many beans will there be in each saucer after eight rounds? And where will the red one be?

The matrix $P$ of the three squares answers the first question. Its answers stand in the second column. The third column is one evening.

| Round | What $P$ expects | One evening | The red bean is in saucer |
|---:|---|---|---:|
| 0 | 60, 0, 0 | 60, 0, 0 | 1 |
| 1 | 30, 30, 0 | 29, 31, 0 | 2 |
| 2 | 15, 30, 15 | 13, 31, 16 | 3 |
| 3 | 15, 22.5, 22.5 | 16, 21, 23 | 1 |
| 5 | 20.6, 18.8, 20.6 | 17, 22, 21 | 3 |
| 8 | 19.9, 20.2, 19.9 | 20, 20, 20 | 1 |
| 11 | 20.0, 20.0, 20.0 | 26, 23, 11 | 2 |

(For this page a computer threw the beans, with random numbers. Your evening will have other numbers.)

![Figure 1. The three saucers after 0, 1, 3 and 8 rounds. The red bean is one of the sixty.](figs/01-en.svg)

After the eighth round there were twenty beans in each saucer. Oliver wanted to stop there and have it framed. Alice insisted on another round, and then it was $23$, $17$ and $20$.

So the heaps do not freeze at $20$. They stay near it. With sixty beans a heap is usually three or four beans away, and now and then it is nine. With a hundred times as many beans each heap is a hundred times as large, but it wobbles by only about ten times as many beans. Most of those that stray to one side are balanced by others that stray to the other side. So the shares become steadier and steadier. $P$ knows these shares. Of the red bean it knows nothing, and the red bean goes on walking to the last.

![Figure 2. The first saucer in twelve rounds. The line is what P expects, the dots are the evening, and the dashed line is at 20.](figs/02-en.svg)

Now try the three things that taught Oliver most. Begin with all beans in the last saucer: after six rounds nobody can tell. Let every bean go on, whichever side is up: the sixty run round in one heap and never forget. And if your beans fall more often on one side than on the other, do not throw them away. As long as all of them do it in the same way, and sometimes stay and sometimes go, the end is still twenty, twenty and twenty.

Then give the three saucers three different rules. Arthur's favourite question was this one. *Fountain Square, the middle one, is to have half of all the beans in the long run. What must its coin be like?* Guess first. If you read this on a screen, press the coins until the red line is reached. If you read it on paper, the lines under the picture tell you how to calculate it.

::: {.play #three-squares}
![Figure 3. The three squares in a ring. Each has a coin of its own, and the red line stands at one half.](figs/03-en.svg)

On paper: a square whose coin says "stay" with the chance $s$ gives away the part $1-s$ of its heap in each round. At rest the three streams are equal. So the heaps are as $\frac1{1-s_1}:\frac1{1-s_2}:\frac1{1-s_3}$. Find coins for which the middle number is the sum of the two others. If you use only the chances $0$, $\frac14$, $\frac12$ and $\frac34$, there are just two ways.
:::

### Second experiment: a warm house at the end of the street

You need a pencil and squared paper. Five houses stand in a row, and a pipe joins each house to the next. The first house has $100$ degrees, and the four others have $0$. In each round, one fifth of the difference between two neighbours goes through the pipe between them. All pipes work at the same moment, so always take the numbers of the last round.

| Round | House 1 | House 2 | House 3 | House 4 | House 5 |
|---:|---:|---:|---:|---:|---:|
| 0 | 100 | 0 | 0 | 0 | 0 |
| 1 | 80 | 20 | 0 | 0 | 0 |
| 2 | 68 | 28 | 4 | 0 | 0 |
| 3 | 60 | 31.2 | 8 | 0.8 | 0 |
| 4 | 54.2 | 32.3 | 11.2 | 2.1 | 0.2 |
| 20 | 27.4 | 24.5 | 19.9 | 15.4 | 12.7 |

The sum is $100$ in each row, up to the rounding, and in the end every house has $20$. House 5 feels nothing for three rounds. That is no fault. In one round heat goes through one pipe, and there are four pipes between the stove and the last bed.

![Figure 4. The five houses after 0, 4 and 20 rounds. The dashed line is at 20 degrees.](figs/04-en.svg)

It takes $54$ rounds until no two houses differ by a degree. The street has money for one more pipe. Where should it go? Oliver wanted it to run from house 1 to house 3, because the heat is in house 1. Work it out before you look.

| New pipe | Second eigenvalue $\lambda_2$ of $L$ | Rounds until the houses differ by less than 1 degree |
|---|---:|---:|
| none | 0.38 | 54 |
| 1 to 3 | 0.52 | 36 |
| 2 to 4 | 0.70 | 31 |
| 1 to 4 | 0.83 | 20 |
| 1 to 5 | 1.38 | 14 |

In this street the best pipe joins the two houses that are farthest apart. It turns the street into a ring, and then no house is more than two pipes away from any other. (On another map one must calculate again.) The number $\lambda_2$ comes from the tale of the bridges, and a computer calculated it here. In this table a larger $\lambda_2$ always goes with fewer rounds. But it is a guide and no clock: the pipe from 2 to 5 is the mirror image of 1 to 4 and has the same $\lambda_2$, and yet it needs $26$ rounds, because the heat starts in house 1.

### Third experiment: the spoon and the two numbers

Hang a spoon on a string as long as your forearm, and push it. Count two things: how many times it swings to and fro in ten seconds, and after how many swings it goes only half as far. Then tie a postcard to the spoon, so that it must push the air aside, and count again. It dies much sooner, but in ten seconds it swings nearly as often as before.

So a swing has two numbers that do not have much to do with each other. In $\lambda=a\pm bi$ they are written side by side. The place of the spoon is $e^{at}\cos bt$, where $a$ says how it dies and $b$ how fast it swings. In the last tale $e^{\lambda t}$ was a point that runs round in a plane. The place of the spoon is its first coordinate, and the second one is its partner, $e^{at}\sin bt$. On a screen you can move $a$ and $b$ one at a time in the machine below. On paper you take squared paper and the lines under the picture. *Make a lamp that swings to and fro at least three times in the first ten seconds, and after these ten seconds has no more than one twentieth of its swing left.* Which of the two numbers must you change for the second half of the wish?

::: {.play #pushed-lamp}
![Figure 5. A lamp with a = −0.15 and b = 1.5. On the left its place in time, on the right the path of the point in the plane. After ten seconds the curve should stay inside the grey band, which is one twentieth wide on each side.](figs/05-en.svg)

On paper: three swings in ten seconds need $10b\ge3\cdot2\pi$, so $b$ must be at least $1.89$. One twentieth needs $e^{10a}\le\frac1{20}$, so $a$ must be at most $-0.30$. (The lamp in the picture makes $2.4$ swings and keeps $22$ per cent, so it misses both.) The second condition has no $b$ in it. And with an $a$ greater than $0$, however small, no $b$ in the world will save you.
:::

## Puzzles

1. In a town there is only sun or rain. After a day of sun the next day has sun with the chance $0.7$. After a day of rain the next day has rain with the chance $0.6$. Fill in the two missing numbers of the matrix. On how many days in a week is there sun, in the long run?
2. Clara pours water of $90$ and $30$ degrees into her two vessels. Where do they end? Does it take them longer than with $80$ and $20$?
3. A beetle walks on the four corners of a table. Each minute it goes along an edge to one of the two next corners, and a coin decides which. Is there a steady state? Does each start go to it? What changes if the beetle sometimes rests for a minute?
4. Ada names Ben. Ben names Cleo. Cleo names Ada and Ben. Nobody jumps. Who is the most famous, and what are the weights?
5. A map of islands and bridges was lost in a fire. On the back of an envelope there are still the eigenvalues of its matrix $L$: $0,0,0,2,2$. Draw the map. (The sum of the eigenvalues is the sum of the main diagonal.)
6. Mr Hobb has the numbers $-2$, $-0.5$, $0.5$ and $1.2$. Which of them make a push die if they belong to a speed? Which if they belong to a step?
7. A system $\mathbf x'=A\mathbf x$ has the eigenvector $(1,0)$ with $-2$ and the eigenvector $(0,1)$ with $-5$. A tea leaf starts at $(1,1)$. Where is it after one second, and along which line does it come home?
8. The plate on a clock is blank, so $A$ is the matrix with nothing but zeros. Oliver says that $e^{tA}$ is then zero too. What does the clock do, in truth?
9. The machine that takes Clara's tea to minute five is $\begin{pmatrix}0.612&0.388\\0.388&0.612\end{pmatrix}$. Arthur says that it could be one of his. Is he right? What is its steady state?

::: {.answers}
**Answers.**

1. Each column adds up to $1$, so after sun there is rain with $0.3$, and after rain there is sun with $0.4$. At rest the two streams are equal: $0.3$ of the sun is $0.4$ of the rain. So the shares are $\frac47$ and $\frac37$, four days of sun in a week.
2. Both end at $60$. It takes just as long, because the gap is $60$ degrees both times, and only the gap has to die.
3. The steady state is $\frac14$ in each corner. But from one corner the beetle is always at an even corner after an even number of minutes, and at an odd one after an odd number. So the chances jump to and fro and do not settle. If it sometimes rests, this order is broken, and each start goes to $\frac14$ in each corner.
4. Give Cleo $2$. She hands $1$ to Ada and $1$ to Ben. Ada hands her $1$ to Ben, so he has $2$, and he hands it to Cleo. That fits. The shares are $\frac15,\frac25,\frac25$: Ben and Cleo are equally famous, although Ben was named twice and Cleo once.
5. Five eigenvalues mean five islands, and three zeros mean three parts. The sum is $4$, and it counts each bridge at both of its ends, so there are two bridges. The map is two pairs of islands, each with a bridge, and one island alone.
6. For a speed $-2$ and $-0.5$, because they are negative. For a step $-0.5$ and $0.5$, because their size is less than $1$.
7. It is at $(e^{-2},e^{-5})\approx(0.135,\,0.007)$. The second part has nearly gone, so the leaf comes home along the line of $(1,0)$. The slower part shows the way at the end.
8. $e^{tA}=I+0+0+\cdots=I$. The hand stays where it is, whatever the time. Zero would throw each hand into the middle of the dial.
9. He is right. No number is negative and each column adds up to $1$, so it is a stochastic matrix with no zeros. Its steady state is $(\frac12,\frac12)$: in the long run half of the heat is in each vessel.

*The coins for Fountain Square.* The two ways are $0,\frac12,0$ with the heaps $1:2:1$, and $\frac12,\frac34,\frac12$ with the heaps $2:4:2$.
:::

## The notebook of the chapter

Towards four in the morning Alice copied the whole chapter on one page, and Arthur held the lamp.

| Tale | The question | What one writes down | What becomes of it | Take care |
|---|---|---|---|---|
| The coin | Where is Arthur? | The chances, $\mathbf x_{k+1}=P\mathbf x_k$ | They go to $\mathbf q$ with $P\mathbf q=\mathbf q$ | Some power of $P$ must have no zero |
| The famous | Whose vote counts? | $G=\alpha M+(1-\alpha)\frac Jn$ | The weights settle after some rounds | It says who is recommended, not who is good |
| The bridges | Does the map hang together? | $L=D-A$ | One level in each connected part | Count the zeros among the eigenvalues, not the bridges |
| The tea | How does it go between two ticks? | The speed, $\mathbf x'=A\mathbf x$ | Each eigenvector runs alone, with $e^{\lambda t}$ | The matrix gives a speed, not the next state |
| The clock | Is there one machine for all starts? | $e^{tA}=I+tA+\frac{t^2}2A^2+\cdots$ | It takes each start to the time $t$ | Not number by number, and mind the order |
| The watchman | What comes back to rest? | The eigenvalues | For a speed $\operatorname{Re}\lambda<0$, for a step $\lvert\lambda\rvert<1$ | First it may go up |

Under the table she wrote what the six tales have in common. If there are enough eigenvectors, divide the start into them, let each part go by itself, and ask of each part whether it stays, dies or grows.

::: {.verse}
**The City That Never Slept**

| All night the beans go round and round,
|     All night the lamps are lit.
| And yet each heap, as Arthur found,
|     Has hardly changed a bit.
|
| Cut any start in parts, and mark
|     What each of them will do.
| This one goes out, a tiny spark,
|     That one goes on with you.
|
| So ask the city, when it's three
|     And everyone's about:
| "Which part of you will always be,
|     And do the rest go out?"
:::

When it was light the coin was asked about the soup, and it said yes. Fifty-nine beans went into the pot. The red one Arthur put into his waistcoat pocket, because one does not cook one's namesake.

## The next door

On the next afternoon Professor Abel took Alice and Oliver up the hill behind the city. At the top there is an old stone tower. Nobody knows how high it is, because the stairs fell in long ago and the owls have never been asked.

Oliver wanted a very long rope. Alice was looking at the grass, where the shadow of the tower lay, quite flat and easy to walk along. She pushed a stick upright into the ground and looked at the shadow of the stick.

The professor took a small square of brass out of his pocket, the kind that carpenters use, and held it into the corner between the stick and the ground. It fitted. This corner, he said, would keep them busy for a whole week, and it could be used in places where nobody had ever put up a stick.

![Figure 6. The tower, the stick, and two shadows. The small square marks the right angle.](figs/06-en.svg)

Far below in the city the band of the fire brigade was practising, and in a house near the river Eleanor had opened her piano, for the first time in years, to drown it. On the hill one heard both. Now and then they went together, then again they had nothing at all to do with each other. Alice looked at the brass square in the professor's hand. Can one measure the angle between two pieces of music?
