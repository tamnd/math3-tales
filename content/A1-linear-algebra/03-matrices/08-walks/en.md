---
title: How Many Ways to the Castle?
---

::: sofar
**The story so far.** It is Saturday, and at noon the drawbridge of the castle must lie down. The children know where the lost machines go. The tools for it lie in a cigar box, and a list with a hundred weights has been with Delia since midnight. Only one thing is missing, and that is the ride. The coach of the library leaves the square at seven. Jonas drives it. His horse gets one bag of oats for each stretch of the road, and he has never driven the same way twice.
:::

At seven o'clock the coach stood on the square. At ten past seven it still stood there.

It was yellow, with a roof of black oilcloth. On the box stood a man in a blue coat, with a beard, and beside him lay three bags of oats. The horse looked at the bags. The man looked at the road to the wood. Then he looked at the road to the mill.

"Mr Jonas?" said Alice. "It's ten past."

"I have been here since five," said Jonas. "I am looking for the third way."

He was not a man of many words, and it took them some time to get it out of him. The library lends its books on one day of the year, and so he drives to the castle once a year. This was his fifth time. In the first two years he had taken two bags with him, and in the next two years he had taken three. The horse eats one bag after each stretch. It never goes on without a bag, and he may not bring one home, because then the horse knows that there was one more.

"And why can't you go the same way again?" asked Oliver.

Jonas thought about it. "Then I would have *been* there," he said.

Thomas had drawn a map for him on the back of an envelope. There were four places on it, the square, the wood, the mill and the castle, and five roads between them.

![Figure 1. Saturday, ten past seven. The horse is ready.](figs/1-square.svg)

"Three bags are three stretches," said Oliver. "Square to castle. That can't be many." He counted on his fingers. He used the left hand for the places and the right hand for the stretches, and he got three. He counted again and got one. The third time he counted aloud, and it was four.

"It's a different number each time," he said, "but each time I'm quite sure."

Now it is your turn. A is the square, B is the wood, C is the mill and D is the castle. A road may be driven in both directions, and one may turn round and come back. How many ways are there from A to D with exactly three stretches? Try it before you read on.

![Figure 2. The envelope of Thomas. Four places and five roads.](figs/2-map.svg)

## The last place

Alice did not count at all. She looked at the castle.

"Where are we when there's *one* bag left?" she asked.

"How should I know?" said Oliver. "Anywhere."

"Not anywhere. The castle has two roads. So for the last bag we're standing in the wood, or we're standing at the mill. There isn't anything else." She held up two fingers, and she did not need any more. "So I don't have to find the ways to the castle. I only have to know how many ways there are to the wood with two bags, and how many to the mill with two bags. And then I add them."

"You're just pushing it away from you."

"Yes," said Alice. "Until it's small."

With two bags to the wood: one must come from a place that has a road to the wood, and that had to be the mill. One way. With two bags to the mill: over the wood. One way.

"One and one," said Oliver. "Two. A, B, C, D and A, C, B, D."

Jonas nodded. "Wood, mill, castle," he said. "That was last year. Mill, wood, castle. That was the year before."

So the third way was not there, and he had been looking for it since five. The horse shifted from one leg to the other.

## On the door of the coach

The coach had not been washed since last summer. Oliver put his finger on the door and wrote into the dust.

He wrote down a one if there was a road between two places, and a nought if there was none. The square had roads to the wood and to the mill, so the row of the square was 0 1 1 0. He made such a row for each place.

$$M=\begin{pmatrix}0&1&1&0\\1&0&1&1\\1&1&0&1\\0&1&1&0\end{pmatrix}$$

"That's the map," he said. "Only without the trees. And now your last place, for all of them. Not just for the castle." He began with what one can reach from the square with one bag: 0 1 1 0. With two bags it was 2 1 1 2. The two at the front were the ways to the wood and back, and to the mill and back. With three bags it was 2 5 5 2.

![Figure 3. From the square. Each number is the sum of the numbers one step before it, wherever there is a road.](figs/3-rows.svg)

"There may not be one more bag," said Alice slowly. "But what if there were?"

Oliver looked at the last row. He looked at the column of the castle, which said nought, one, one, nought, because one cannot get there from the square or from the castle itself, but from the wood and from the mill.

"Two times nought," he said. "And five times one. And five times one. And two times nought. That's ten." His finger stayed on the door. "Alice. This is a row, and this is a column."

"Oh," said Alice.

"We've done nothing else since Tuesday! First one machine and then the other. We went from arrow to arrow, and it's the same sum. This table times itself is all the ways with two bags. Times itself once more is all the ways with three."

He went on writing until he reached the wheel.

$$M^2=\begin{pmatrix}2&1&1&2\\1&3&2&1\\1&2&3&1\\2&1&1&2\end{pmatrix}\qquad M^3=\begin{pmatrix}2&5&5&2\\5&4&5&5\\5&5&4&5\\2&5&5&2\end{pmatrix}$$

"In the row of the square and the column of the castle there's the two," said Alice. "And this five here is from the wood to the mill, and nobody has asked for it."

"Everything is in there," said Oliver. "Even where nobody wants to go."

Jonas had climbed down from the box. He read his own door from the left to the right. "Ten," he said. "With four bags."

"Ten," said Oliver.

"But I have three. Mr Edmund does not open until eight."

It was twenty past seven. Then somebody behind them cleared his throat. Professor Abel had come to wave to them, and he was in his slippers. "What does the horse think about porridge oats?" he asked.

He went home and came back with a paper bag. It was his breakfast, for about a week.

## The forgotten box

Jonas did not say which of the ten he would take. He laid the fourth bag next to the other three. He looked at the horse, and the horse looked at him, and one could see that it was getting ideas. Then they drove to the wood.

The wood was dark and green. The horse got its first bag. Oliver put his hand under the seat, and then he put it under the other seat.

"The box," he said.

It lay on the edge of the fountain. He had put it down there because he needed a finger for the dust.

"We have to go back!" cried Alice. "Mr Jonas! We've left the bridge on the square!"

"We are going back," said Jonas.

He had already turned the coach round. "Wood, square, mill, castle," he said. "I have never had that."

On the square the professor was sitting on the edge of the fountain. He had his shoes on now. On his knees he held the cigar box, and on the cigar box lay Euclid. "Four of the ten come through here once more," he said. "So I thought that I would wait a little before I ran."

He got in. A box and a cat are not more than what fits on the knees.

::: {.play #oat-walks}
![](figs/play-still.svg)

**The bags of Jonas.** You drive, and you begin on the square. Click on a place that has a road to the place where you are. Each stretch costs one bag, and with the last bag you must be where the job wants you to be. Find all the ways, each of them once. When you think that there are no more, say so with the button. The row at the bottom may help you. It says how many ways there are to each place when one bag is left. In one of the jobs there is no way at all.
:::

## Noon

Seven kilometres is the shortest way to the castle. They had driven thirteen, and it was a quarter past ten when the horse got the porridge oats in front of the moat.

The bridge stood on the other side and pointed at the sky. Beside it on the wall stood a small old person in a green coat, with a thimble on one finger. Over the moat hung a washing line with a basket on it. That was how her letters came out, and how Thomas got his soup.

"Which of you is the one with the press?" called Delia.

Oliver put up his hand.

"You write a good letter," said Delia, and she pulled the line.

The basket took the cigar box across. They heard her on a staircase, and then between the wheels, and then for a long time nothing. Alice said "between C and H" to herself. The professor looked at his watch, and Euclid looked at the water.

At noon the clock in the tower struck, and something behind the wall said *clack*.

The bridge leaned. It leaned far out over the moat, all its boards on the slant, like a pack of cards that somebody pushes. It leaned a second time, and its tip came down until it was level with the road. It was quite crooked. It leaned a third time. The tip did not move at all, only the boards pulled themselves straight with a crack. There it lay, four metres long, and it had never turned.

"Now the stretcher," whispered Oliver.

It slid out of itself, brass out of brass, until it bumped against the stones in front of the horse. Eight metres. Two weights went up at the back, two and a half on the left and two on the right.

![Figure 4. Noon. Three slides and a stretch, one after the other.](figs/4-bridge.svg)

Jonas took up the reins. "This part is always the same," he said, and he was not pleased about it. They drove across, and it did not tip.

## The mathematical secret

A map of places and roads is called a **graph**. Its **adjacency matrix** $M$ has a row and a column for each place. In row $i$ and column $j$ is a 1 if a road goes from $i$ to $j$, and a 0 if not.

A **walk** is a journey over the roads, one after another. It may come back to a place, and it may use a road twice. Jonas needed all walks with exactly $n$ stretches, and they are all in one table:

$$(M^n)_{ij}=\text{the number of walks with }n\text{ stretches from }i\text{ to }j$$

Why does a product count? Take two stretches from $i$ to $j$. Between them there is a place $k$ in the middle. If both roads are there, then $M_{ik}M_{kj}=1\cdot1=1$, and if one of them is missing, it is 0. Now add over all places in the middle:

$$(M^2)_{ij}=\sum_kM_{ik}M_{kj}$$

This is row times column. For longer walks it is Alice's question, again and again. All walks with $n+1$ stretches come through some last place $k$. To get there one has $(M^n)_{ik}$ ways, and then $M_{kj}$ says if there is a road for the last stretch. In a product one multiplies along a way and adds over the ways.

![Figure 5. The ten walks with four stretches from A to D. Five have their last stop in the wood, and five have it at the mill.](figs/5-ten.svg)

Nobody has to list the walks, and this is the good thing about it. With six bags there are already 58 of them. With a thousand places instead of four, the rule remains the same, and only the table is larger. Railways and pages with links are such maps too.

## Try it at home: your own town

Draw five places on a sheet: your bed, the kitchen, the front door, the baker, and somewhere you would like to be. Connect some of them. Then write the table with noughts and ones.

Now put a finger on your bed and let somebody say how many steps you have, for example three. Where can you be at the end, and in how many ways? Write one number next to each place. Begin with a 1 at the bed and noughts everywhere else. For each step, each place gets the sum of the numbers of its neighbours. After three steps, check two of the numbers with your finger. If the finger and the table do not agree, it is probably the finger.

## Puzzles

1. In $M^2$ the row of the wood and the column of the wood meet in a 3. Which three walks are these? What does the diagonal of $M^2$ tell you about a place?
2. How many walks with four stretches go from the square to the *wood?* You need only one row of $M^3$.
3. A tree has fallen, and the road between the wood and the mill can only be driven from the wood to the mill. Which number in $M$ changes? How many ways with three stretches does Jonas have now from the square to the castle?

::: answers
**1.** Out and back: BAB, BCB and BDB. On the diagonal of $M^2$ is the number of roads at each place, because one can go out and back on each road. **2.** The last place before the wood is the square, the mill or the castle. The row of the square in $M^3$ is 2 5 5 2, so there are $2+5+2=9$. **3.** In the row of the mill and the column of the wood the 1 becomes a 0, and the table is no longer its own mirror image. Only ABCD is left, so there is one way.
:::

## Where the story is not quite true

Three things. First, a walk is not always what one calls a sensible way. Of the ten walks, four go to the castle, turn round in front of it and come back again. If no place may come twice, there is not one way with four stretches. To count only such ways is much harder, and a power of a table cannot do it. Second, Jonas needed only one row of the table, and Oliver filled the whole door. If you want to know only the ways from the square, one row is enough for each bag, as in Figure 3. And third, a real horse does not count bags. It gets its ideas from the smell of the stable, and that one can smell from the mill.

## On the landing

The library of the castle was one long room, and each reader could take one book. Oliver read the backs of them from one end to the other. He took a thin grey one, because of its name: *The Laws of a World*.

Delia put a stamp in it. "Due in a week," she said.

"But the coach only comes again in a year!"

"Thomas comes every day," said Delia. "He has a bag."

Then she gave them back the cigar box. In it were the three tools and an onion. In the autumn they let the water out of the moat, she said, and then she would get the two machines herself.

::: verse
| How many ways lead to the gate on the hill?
| Just ask for the last place, the wood or the mill.
| Then go one step back, and then ask it once more,
| and add up the ways that have led to its door.
:::

A horse that goes home needs no oats. On the way back it chose the road itself, and Jonas looked at the other side. Oliver opened the book. He had hoped for a map.

"There isn't one," he said. "There isn't even a *place* in it."

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**Where the word comes from · The Chinese postman**

In 1960 Mei-Ko Kwan was 26 years old and a young lecturer at Shandong Normal University in China. He published a paper about a postman. The postman must walk through all the streets of his neighbourhood and then go back to the post office. Which way is the shortest? The paper was in Chinese, and two years later it was translated into English. Jack Edmonds read it and brought the question to people outside China. The authors of our source say that he was also the first to call it the Chinese postman problem. The name does not mean the postman. It was given in honour of Kwan.

*Source: M. Grötschel and Y. Yuan, "Euler, Mei-Ko Kwan, Königsberg, and a Chinese Postman", Documenta Mathematica, Extra Volume ISMP (2012), pp. 43 to 50.*
:::

::: card
**Nobody knows yet · The walk that never comes back**

Walk on squared paper from corner to corner, and never step on a corner twice. With one step there are 4 ways, then 12, 36, 100, 284, 780. In the long run each further step multiplies the number by about 2.638. But nobody knows this number exactly. In their lectures of 2012, four mathematicians wrote that one could prove only that it lies between 2.62 and 2.68. On paper with six-sided cells, as in a honeycomb, it is known. There Hugo Duminil-Copin and Stanislav Smirnov proved that it is $\sqrt{2+\sqrt2}$.

*Source: R. Bauerschmidt, H. Duminil-Copin, J. Goodman and G. Slade, "Lectures on Self-Avoiding Walks", arXiv 1206.2092; H. Duminil-Copin and S. Smirnov, arXiv 1007.0575; OEIS, A001411.*
:::

::: links
**Next tale:** 4.1, *The Laws of a World*. Ten sentences, and none of them is about anything.

**Look back:** 3.2, *Two Machines That Would Not Change Places*. There a row times a column was first one machine and then the other.

**A postcard from the station D3** (Graph Theory): *"Dear Oliver, we have only dots and lines here, and still nobody finds the way out. Your door has arrived. We are not washing it. Edmund & Sons, Web of Roads Branch."*

**A postcard from the station S21** (Counting and Probability): *"Dear Alice, we also count with our fingers, but we wear gloves, and then nobody sees it. Always ask who came last. Edmund & Sons, Masked Ball Branch."*

**In the Math3 Handbook:** A1, section 3.8, definition `def:adjacency-matrix`, theorem `thm:walks`, example `ex:graph-walks`, and the pitfall `pit:walk-not-path`.
:::
