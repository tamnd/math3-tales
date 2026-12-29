---
title: When Many Secrets Have One Name
---

::: sofar
**The story so far.** The barge is afloat and the harbour is open. Oliver has learned that a machine becomes simple on a map of the roads that it does not turn, and he has written under it, in ink: *Every machine has such a map.* He has bet the pin of the starting sail on that sentence. The professor has pushed a pack of cards so that it slid, and has not said why. It is nearly one o'clock in the morning.
:::

Nobody who has just won wants to hear that there is a second winch.

It stood at the end of the second pier, between two masts, and it was small and old. Its only work in the whole year was to lift the starting sail. The sail hung from a long wooden bar. One rope went to the left end of the bar and one rope to the right end, and high up on the masts, twenty-four feet above the planks, two iron hooks waited for the two ends.

"At four the fishing boats go out," said Sorrel. "If the sail is on its hooks, they tell every harbour along the coast that there's a regatta on Sunday. If it isn't, they tell them that too." She put down the lamp. "But both ends have to come up level. If one of them is a hand too high, the hooks miss the bar, and the whole thing comes down on our heads."

"And what is wrong with the winch?" asked Oliver.

"Nothing was. It was the best winch in the harbour. Each turn, each drum winds on as much rope as it already has. You wind six feet on the left and six on the right by hand, then you turn it twice. Six, twelve, twenty-four." She turned the lamp to the left drum. A small wheel hung there that had no business to be there. "Now the left one doubles too, but it also takes as much as there is on the *right*."

![Figure 1. The second winch. The left drum has caught a wheel that belongs to the right one, and so the left end of the bar goes up too fast.](figs/1-sail.svg)

They tried it with one foot on each drum, and they turned it slowly.

| Turn | Left | Right |
| --- | --- | --- |
| 0 | 1 | 1 |
| 1 | 3 | 2 |
| 2 | 8 | 4 |
| 3 | 20 | 8 |
| 4 | 48 | 16 |

The sail hung like a flag on a broken pole. Sorrel said a word that is not in this book.

## The same number twice

Oliver rubbed his hands. He was tired, but he knew the way now, and he liked to walk on a road that he knew.

"We ask it for its numbers," he said, and wrote.

$$A=\begin{pmatrix}2&1\\0&2\end{pmatrix}\qquad\det(A-\lambda I)=(2-\lambda)(2-\lambda)$$

"Two," he said. "And two again."

"Is that good?" asked Sorrel.

"It's the best thing that can happen! Nell's drum said the number 1 twice, and in the drawer was a whole wall. This one says 2 twice. So there'll be a wall in that drawer as well, and in a flat place a wall is everything there is. Every road is a street. We can use whatever map we like." He looked at Alice, and he tried not to smile. "Shall I open it?"

"Open it," said Alice.

He took 2 away from the slope.

$$A-2I=\begin{pmatrix}0&1\\0&0\end{pmatrix}\qquad\text{so}\qquad y=0$$

He looked at it for some time. Then he wrote it down again underneath, more neatly, as if it had been a matter of handwriting.

"One question," said Alice gently. "And two choices. It leaves one."

There was one road in the drawer. It was the road of an empty right drum. If there is no rope on the right, the left drum has nothing extra to take, and it only doubles. Every other road bends towards that one.

"But the equation said it *twice*," said Oliver.

"The winch before the storm said it twice too," said the professor. "Work it out."

Oliver did. Before the storm there had been a zero where there was now a one. The equation was the same, down to the last sign. For that winch, every road had been a road of its own, and for this one, a single road was left. And the equation had not noticed any difference.

![Figure 2. The same number twice. Each arrow shows which way the end of a rope pair is pulled. Before the storm, every arrow keeps its road. After the storm, only the two on the level line do.](figs/2-before-after.svg)

## A strip of sailcloth

"I haven't lost yet," said Oliver.

He walked round the winch, and round it again. Then he took a strip of old sailcloth from a barrel and wound it round the right wheel, so that the wheel became a little thicker.

"Now the right drum winds on a little more than it has. Not twice, but 2.1 times. So the numbers are 2 and 2.1, and they're *different*, and different numbers always bring different roads." His pencil flew. "The old road is $(1,0)$. The new one is $(10,1)$, because it makes $(21,2.1)$. Two roads! There's your map."

This was a good idea. It was such a good idea that nobody spoke for a moment, and even Sorrel looked at the strip of cloth with respect.

"Draw it," said the professor.

Oliver knelt on the planks with the chalk. The first street ran straight along the pier. The second one started at the same corner and went off to one side, but only a little, like two people who have quarrelled and still have to walk home the same way.

"Where does one foot on each drum live?" asked Alice.

He calculated. "Number one in the new street," he said slowly. "And minus nine in the old one."

$$\begin{pmatrix}1\\1\end{pmatrix}=\begin{pmatrix}10\\1\end{pmatrix}-9\begin{pmatrix}1\\0\end{pmatrix}$$

"That's a long walk, for one foot," said Sorrel.

"The cloth is too thick. It isn't really *this* winch, with the cloth. I'll take something thinner." With a page from his notebook, the wheel wound 2.01 times. Now the house number was minus ninety-nine. With the silver paper from Sorrel's last chocolate, which is as near to nothing as a thing can be, it was minus nine hundred and ninety-nine, and at the far end of the pier you could have covered the two streets with one shoe.

![Figure 3. Oliver's map. The thinner the strip on the wheel, the nearer the second street comes to the first, and the farther you must walk to get anywhere. Without the strip there is one street.](figs/3-streets.svg)

Oliver sat back on his heels.

"If I take it off," he said, "they're the same street."

Nobody answered. He took the silver paper off the wheel and gave it back to Sorrel. It was twenty past two.

"It has no map," he said. "I was wrong. The pin is yours."

Alice had thought that she would be pleased.

## The pack of cards

"It still has to go up," said Sorrel. "Map or no map."

The professor said nothing. But he had put Monday's pack of cards on the barrel, and once again he gave it a push with one finger.

Alice looked at the cards, and then at the table with one foot on each drum.

"It doubles," she said. "Whatever else it does, it always doubles. So let us take the doubling out." She divided the first row of turns by 2, the next by 4, the next by 8.

| Turn | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Left, without the doubling | 1 | 1.5 | 2 | 2.5 | 3 |
| Right, without the doubling | 1 | 1 | 1 | 1 | 1 |

"The right one stands still," said Oliver. He had not meant to look, but he could not help it. "And the left one goes up by a half. By *the same* half, each time."

"It's the pack," said Alice. "It slides. That is all that the storm has done to it. Each turn it doubles everything, and then it slides the left end forward by half of what is on the right. It has no second road, but it has a step."

And what do you do with somebody who always goes half a step too far?

This time it is your turn to load the winch. Do not look at the bottom of the page yet.

::: {.play #level-sail}
![](figs/play-still.svg)

**The starting sail.** Wind rope on the two drums by hand, and then turn the winch. Both ends of the bar must stop at 24 feet. There is more than one way to do it. Which way needs the least rope by hand? On paper: each turn, the new left is twice the left and once the right, and the new right is twice the right.
:::

"You let them start behind," said Alice. "Two turns are two half steps. That is one whole right side. So the left end has to start one whole right side behind."

"Six on the right," said Oliver. "Then the left needs six less than six." He stopped. "That's nothing. You want to wind *nothing* on it?"

"I want to wind nothing on it."

Sorrel looked at the bar, which lay on the planks. One rope was wound on tight, and the other hung down like a shoelace. In thirty years she had never seen a sail go up like that, and she said so. Then she turned the crank.

$$\begin{pmatrix}0\\6\end{pmatrix}\longmapsto\begin{pmatrix}6\\12\end{pmatrix}\longmapsto\begin{pmatrix}24\\24\end{pmatrix}$$

The right end rose alone, six feet, nine, twelve, and the bar stood up like a ladder. Then the left end woke up and came after it, faster and faster. For one moment both were at the same height, and in that moment the two hooks said *click*.

The starting sail opened in the night wind, red and white, and it hung as straight as a picture.

The professor wrote one sentence that night, and this time he wrote it in both notebooks:

> *The equation tells you how often a number is called. Go to the drawer, and count who comes.*

## The mathematical secret

For each eigenvalue there are two ways to count, and they have two names.

The **algebraic multiplicity** is the number of times that the equation says the number. For $(\lambda-2)^2$ it is 2. The **geometric multiplicity** is the number of independent roads in its drawer, which is the dimension of $E_\lambda$. The equation counts the first one, and you must open the drawer to count the second one.

| Machine | Number | The equation says it | Roads in the drawer |
| --- | --- | --- | --- |
| The second winch before the storm | 2 | twice | 2 |
| The second winch after the storm | 2 | twice | 1 |
| The drum with three ropes | 1 | twice | 2 |
| The pack of cards | 1 | twice | 1 |

The two counts are not free to do what they like:

$$1\le\text{geometric}\le\text{algebraic}$$

There is at least one road, because without a road the number would not be an eigenvalue. And there are never more roads than calls. If the drawer of $\lambda$ has $g$ independent roads, make them the first $g$ streets of a map. On that map $\lambda$ stands $g$ times on the slope, so the equation must say it at least $g$ times.

Now Oliver's sentence can be put right. If all roots of the equation are real numbers, a machine has a map of its own roads exactly when, for every number, as many roads come as were called. If a number is called once, nothing can go wrong. You need to look into the drawer only when a number is called twice or more.

And when there is no map, there is still a step. Split the winch into the part that doubles and the part that slides:

$$\begin{pmatrix}2&1\\0&2\end{pmatrix}=2I+N\qquad N=\begin{pmatrix}0&1\\0&0\end{pmatrix}\qquad N^2=0$$

If you slide twice with $N$ alone, nothing is left. That is why the step always stays the same size, and why $n$ turns are so easy to write down:

$$\begin{pmatrix}2&1\\0&2\end{pmatrix}^n=\begin{pmatrix}2^n&n\,2^{n-1}\\0&2^n\end{pmatrix}$$

Every machine whose roots are all there can be split like this, into parts that stretch and parts that take steps. This is called the **Jordan form**. Alice wrote the name on the last page of her notebook, where she keeps the things for next year.

## Puzzles

1. A machine for three ropes has the numbers $\begin{pmatrix}3&1&0\\0&3&0\\0&0&3\end{pmatrix}$. How often does the equation say 3, and how many roads come?
2. The machine $\begin{pmatrix}3&1\\-1&1\end{pmatrix}$ does not look like the second winch at all. Find its number and its road.
3. Sorrel wants to turn the winch once, not twice. How much rope must she wind on each drum? And why can she not turn it three times?
4. For which numbers $b$ does the machine $\begin{pmatrix}1&b\\0&4\end{pmatrix}$ have a map?

::: answers
**1.** Three times, but only two roads come: $y$ must be zero, and $x$ and $z$ are free. So it has no map. **2.** The slope adds up to 4 and the determinant is 4, so the equation is $(\lambda-2)^2=0$. The number is 2, and its only road is the one through $(1,-1)$. It is the same kind of machine, seen on another map. **3.** Six on the left and twelve on the right, which is eighteen feet by hand and not six. For three turns the right drum needs 3 feet, and the left one would have to start with $-1.5$. A drum cannot hold less than nothing. **4.** For all of them. The numbers 1 and 4 are different, each is called once, and so two roads come.
:::

## Where the story is not quite true

No real winch winds on as much rope as it already has. A drum that did this would be full after a few turns, and that is why the winch in the tale makes only two. The bar would also not wait politely while it stands up like a ladder. But Oliver's strip of cloth is truer than it looks. Almost every machine has a map, and if you meet one without a map, a change as thin as silver paper gives it one. It is only a map that nobody can use. A computer that works with two streets so close together must subtract very large house numbers from each other, and it loses its last digits when it does so.

## On the landing

At four o'clock the fishing boats went out. They passed under the starting sail one after another, and each of them rang its bell.

Oliver did not ring anything. He sat on the barrel with his notebook open at the page with the frame. He crossed out one word. Then, because he was honest even at four in the morning, he wrote it all down:

::: verse
| The equation said it twice,
| the drawer could show it once:
| who counts the calls and not the roads
| will be tonight's dunce.
:::

*~~Every machine~~ A machine has such a map if enough roads come*, it said underneath.

"The cloth was a very good idea," said Alice.

"It was a good idea for another winch."

She did not know what to say to that, so she sat down beside him on the barrel. There was room for one and a half. The pin of the starting sail was in her pocket. It was made of iron and was heavier than it looked.

"It could have been worse," said Sorrel, who was not good at comforting people. "One road is a road."

"Can it be worse?" asked Oliver. "Is there a machine that has none?"

Alice wanted to say no. But the professor had turned round, and he was looking up at the hill, to his own house. There was not a breath of wind now. The first grey light was on the roof, and up there the weathervane was turning, and turning, and turning.

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**Who was it? · The engineer and his two namesakes**

Camille Jordan was born in Lyon in 1838. He was trained as an engineer and worked as one, first in Privas, then in Chalon-sur-Saône and then in Paris, while he wrote mathematics. His large book about substitutions came out in 1870, and in it is the form that Alice wrote on her last page. He had eight children, and three of his six sons were killed in the First World War. Two other names in mathematics look like his and are not. The Jordan of "Gauss-Jordan elimination" is Wilhelm Jordan, who measured land in Germany. The Jordan of "Jordan algebras" is the physicist Pascual Jordan. Three people have one name, so you must open the drawer to see who comes.

*Source: MacTutor, "Camille Jordan"; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", J.*
:::

::: card
**How it happened · Cloth and books**

If you push a pack of cards so that it slides, it becomes crooked, but it still has the same cards. So it still takes up the same amount of space. Bonaventura Cavalieri, who taught mathematics in Bologna, built a whole method on thoughts of this kind. In 1647, the year in which he died, he asked his readers to think of flat figures as cloth that is woven of parallel threads, and of solid bodies as books that are made of parallel pages. He knew what was wrong with the picture, and he said so at once: real threads and pages have some thickness, and there is only a finite number of them. In China, Zu Chongzhi and his son had used the same idea for the volume of a ball more than a thousand years earlier.

*Source: Cavalieri, Exercitationes geometricae sex, 1647, pages 3 and 4, in translation; Wikipedia, "Cavalieri's principle".*
:::

::: links
**Next tale:** 8.6, *The Arrow in the Imaginary World*. The weathervane has no road at all, and Alice says that there is nothing to find.

**Look back:** 8.1, *The Arrow That Would Not Turn*, where you can push the pack of cards yourself, and 8.3, *A Family of Arrows That Stay*, where a number that is called twice brings a whole wall.

**A postcard from the station F1** (The Kingdom of Why): *"Dear Oliver, we keep a shelf for sentences that begin with Every. Most of them come back with one word crossed out. Yours is in good company. Edmund & Sons, Crossroads Branch."*

**A postcard from the station A2** (The Invisible Dimensions): *"Dear Alice, the name on your last page is waiting here. It comes with a set of small staircases, and no two rooms have the same ones. Edmund & Sons, Attic Branch."*

**In the Math3 Handbook:** A1, section 8.5, definitions `def:algebraic-multiplicity` and `def:geometric-multiplicity`, theorem `thm:multiplicity-bound` and remark `rem:eig-jordan`.
:::
