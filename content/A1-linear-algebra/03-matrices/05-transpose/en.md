---
title: The Mirror of Numbers
---

::: sofar
**The story so far.** The drawbridge of the castle must lie down on Saturday. The children cannot carry the big machines, but three slides from a cigar box make a turn, and the stretcher fits into a hand. So they have sent the two plates to Delia, who keeps the bridge, and she wanted to try them on her model. Oliver has pressed her only drawing flat, and he has not told her. On Thursday at six her answer comes, and it smells of onions.
:::

*Dear passengers,* said the letter. *I have tried your two plates on the model. The bridge did not lie down over the moat. It fell inwards, and then it grew. My supper stood there. Perhaps I held the plates the wrong way. I am not good with other people's tables. Delia.*

"She's saying sorry," said Alice. "And it's *her* soup."

Oliver looked out of the window.

They tried it once more in the roasting tin. The bridge turned to the left, it stretched, and it lay over the moat as it should. There was nothing wrong with the plates.

"Then she did it wrong," said Oliver, but he said it kindly, because it was a relief that it was somebody else.

Under her name Delia had written her sum. It was tidy, and they had never seen anything like it.

$$\begin{pmatrix}0&4\end{pmatrix}\begin{pmatrix}0&-1\\1&0\end{pmatrix}=\begin{pmatrix}4&0\end{pmatrix}$$

"The arrow is lying down," said Alice.

"And it stands in front of the plate. You can't do it from the front!"

"She has."

![Figure 1. Thursday, a quarter past five, in the kitchen of the castle.](figs/1-soup.svg)

## Eggs, candles, onions

The letter was written on the back of a shopping list. Alice turned it over, because she could not help it.

| | Monday | Tuesday |
| --- | ---: | ---: |
| Eggs | 12 | 10 |
| Candles | 8 | 14 |
| Onions | 15 | 9 |

"I know this one," said Oliver. "Edmund packs it every week. But in his book it lies the other way. Monday is a line. Twelve, eight, fifteen. Tuesday is the next line." He wrote it beside hers.

| | Eggs | Candles | Onions |
| --- | ---: | ---: | ---: |
| Monday | 12 | 8 | 15 |
| Tuesday | 10 | 14 | 9 |

They were the same six numbers. No onion had been lost. But what was a row for Edmund was a column for Delia.

"They read *downwards*," said Alice. "In the castle they read down! We go across. We take the arrow, and we go along the upper row, nought and minus one, and that gives the first number. And she takes the arrow and goes down the first column." She did it with her finger. "Nought times nought, and four times one. Four. To the right. Into the soup."

"So she did it right," said Oliver.

"She did it right, and we did it right. It's the same plate, and it's two machines."

![Figure 2. One plate, read in two ways. Across, it turns the bridge to the left. Downwards, it turns it to the right.](figs/2-two-ways.svg)

The professor had found the end of a loaf and was eating it over the sink. "When I was a student," he said, "I had a book that read across and a teacher who read down. I failed that examination in both directions."

## The glass on the diagonal

"Then we write it so that her down is our across," said Alice. "Each row has to become a column."

She took the shaving mirror from its nail and stood it on the plate. First she stood it beside the numbers. Left became right, and that was no good. She stood it below them. Up became down, and that was no good either. Then she put it across, from the corner at the upper left to the corner at the lower right. What was over the glass came down under it, and what was under it went up. The numbers on the glass itself stayed where they were.

$$\begin{pmatrix}0&-1\\1&0\end{pmatrix}\quad\longrightarrow\quad\begin{pmatrix}0&1\\-1&0\end{pmatrix}$$

"Now down is what across was," she said.

The stretcher came next. She put the glass on it and took it away. She put it back.

"It's broken," she said. "Nothing happens."

"It's got two over there and one over there," said Oliver, "and noughts on both sides. It looks the same from both sides of the glass. That's why it did nothing silly in the soup. It only made it longer."

![Figure 3. The mirror on the diagonal. A row of the first table is a column of the second one, and the stretcher is its own mirror image.](figs/3-diagonal.svg)

So there were two plates for the castle. Oliver wanted to be the one who wrote the card this time. The village line was still on the floor, with the stretcher on the left and the turner on the right, next to the arrow, because the turner goes first. He copied it from left to right, exactly as it stood, and he mirrored each plate:

$$\begin{pmatrix}2&0\\0&1\end{pmatrix}\begin{pmatrix}0&1\\-1&0\end{pmatrix}$$

"We could try it before Thomas runs," said Alice. "In the castle way."

They put $\begin{pmatrix}0&4\end{pmatrix}$ in front and read downwards. The first plate did nothing at all. The second one turned the bridge to the left. It was four long, and the matchbox stopped above the middle of the moat. The two raisins looked down. They had been there on Tuesday.

"But the plates are right!" said Oliver. "I mirrored them both. You watched me."

Both plates are right. There are only two of them, and there is one mistake. What would you change on the card? Try it before you read on.

## What the glass does to a line

Oliver looked for a wrong sign. He looked twice. Alice did not look at the plates any more. She had the mirror in her hand, and she had stood it on the floor at the end of the line, only to see what it did.

The line in the glass ran the other way. The arrow, which had been the last thing on the right, was now the first thing on the left.

"Oliver," she said. "Where does the arrow stand, for us?"

"On the right. The plate next to it goes first."

"And for her?"

"On the left." He stopped. "In front."

"So she begins on the *other side*. And the plate next to it goes first there too. If the arrow moves from the end to the front, then everybody else has to turn round as well. Like a queue, if they open the other door."

He wiped out the two plates with his sleeve and wrote them down again.

$$\begin{pmatrix}0&4\end{pmatrix}\begin{pmatrix}0&1\\-1&0\end{pmatrix}\begin{pmatrix}2&0\\0&1\end{pmatrix}=\begin{pmatrix}-8&0\end{pmatrix}$$

Down over the moat. The raisins went across.

![Figure 4. A line of plates in front of a mirror. Above, Oliver has mirrored each plate and left the order. Below, the order has turned round too.](figs/4-order.svg)

Alice wanted to know whether the short way was the same. On Tuesday they had made one plate out of the two, 0 −2 over 1 0. She put the glass on its diagonal, and then she worked out the two mirrored plates in the new order. Both times she got 0 1 over −2 0.

"It has to be," she said. "It can't matter whether you look into the mirror before you cook or after."

"It matters for the soup," said Oliver.

::: {.play #mirror}
![](figs/play-still.svg)

**A card for the castle.** Above is the line as the village writes it, with the arrow at the end. Below is the line for the castle, with the arrow in front. Mirror the plates, or let them change places, until the castle gets the same machine. In one job Thomas has already glued the plates to the card, so they cannot change places. If you think that a job cannot be done, there is a button to say so.
:::

## The mathematical secret

If the rows of a matrix $A$ become the columns of a new one, the new one is called the **transpose** of $A$, and it is written $A^{\mathsf T}$. A matrix with $m$ rows and $n$ columns gets $n$ rows and $m$ columns. Whoever does it twice has the old matrix again.

$$\begin{pmatrix}12&8&15\\10&14&9\end{pmatrix}^{\mathsf T}=\begin{pmatrix}12&10\\8&14\\15&9\end{pmatrix}$$

The transpose turns the order of a product round:

$$(AB)^{\mathsf T}=B^{\mathsf T}A^{\mathsf T}$$

A matrix that is its own mirror image, $A^{\mathsf T}=A$, is called **symmetric**. The stretcher is one. But be careful: the product of two symmetric matrices is mostly not symmetric, because its mirror image has the other order.

An arrow that stands is a matrix with one column, and its transpose is a row. A row times a column is one number, and it is an old friend from the first week, the dot product:

$$\begin{pmatrix}2\\3\end{pmatrix}^{\mathsf T}\begin{pmatrix}4\\5\end{pmatrix}=\begin{pmatrix}2&3\end{pmatrix}\begin{pmatrix}4\\5\end{pmatrix}=2\cdot4+3\cdot5=23$$

## Try it at home: a square of words

Write a table on thin paper, for example Edmund's list. Take the sheet at the upper left corner and at the lower right corner, turn it over, and look through it from the back against a lamp. The rows are columns now. (The digits are back to front. Everybody has to suffer a little.)

Some squares do not change when you do this. Write BIT, ICE and TEN under each other, one letter in each box. Now read downwards. Can you find three words for a square of your own? The first letter of the second word must be the second letter of the first word, and so on. Four words are hard work, and five are in the drawer of the professor.

Postmen have such a square too. This is what hangs over the letter box of Thomas, with the kilometres between the square, the wood, the mill and the castle:

![Figure 5. The table of Thomas. The blue numbers and the green numbers are mirror images, because a road is as long there as it is back.](figs/5-roads.svg)

"On paper," says Thomas.

## Puzzles

1. Four plates of the shed are $\begin{pmatrix}0&1\\1&0\end{pmatrix}$, $\begin{pmatrix}3&-1\\0&2\end{pmatrix}$, $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ and $\begin{pmatrix}2&1\\1&3\end{pmatrix}$. Which of them could go to the castle as they are? Mirror the others.
2. Delia wants one plate for "first the turner, then the leaner". For us the leaner is $\begin{pmatrix}1&1\\0&1\end{pmatrix}$. What must be on the plate for the castle? Test it with $\begin{pmatrix}2&3\end{pmatrix}$.
3. Take $A=\begin{pmatrix}1&2&3\\4&5&6\end{pmatrix}$ and multiply it by its own mirror image, $AA^{\mathsf T}$. The result is symmetric. Is this luck?

::: answers
**1.** The first, the third and the fourth, because they are symmetric. The second becomes $\begin{pmatrix}3&0\\-1&2\end{pmatrix}$. **2.** The turner must be next to the arrow, so it stands on the left: $\begin{pmatrix}0&1\\-1&0\end{pmatrix}\begin{pmatrix}1&0\\1&1\end{pmatrix}=\begin{pmatrix}1&1\\-1&0\end{pmatrix}$. In the castle $\begin{pmatrix}2&3\end{pmatrix}$ becomes $\begin{pmatrix}-1&2\end{pmatrix}$, and in the village $(2,3)$ becomes $(-1,2)$ too. **3.** You get $\begin{pmatrix}14&32\\32&77\end{pmatrix}$. It is no luck. The mirror turns the order round and mirrors both of them, so $AA^{\mathsf T}$ becomes $AA^{\mathsf T}$ again.
:::

## Where the story is not quite true

A shaving mirror also turns the digits back to front, and the transpose does not do that. It only changes their places. And a castle is not needed for this quarrel. In real books most people let the arrow stand and write the matrix on its left. Some let it lie and write the matrix on its right, and computer programs do both. Nobody is wrong. You only have to find out which it is before supper.

## On the landing

Thomas had his cap on already. "Seven kilometres," he said. "And seven back. On paper."

Alice gave him the card with the two plates, the turner on the left. Oliver held the pencil. He read once more what Delia had written. *Perhaps I held the plates the wrong way.*

Then he tore out a clean page.

*Dear Delia,* he wrote. *You did not do anything wrong. It was our table. And I put your drawing into the press, because of the creases. It is a line now. It was me and not the professor. I am sorry. Oliver.*

It was eleven o'clock when somebody knocked. Thomas was out of breath, and under his arm he had a roll as thick as a stovepipe.

::: verse
| A row in the village, as everyone knows,
| is a column up there, where the other wind blows.
| But hold a whole line to the glass, and you'll find
| that the one at the front is the last one behind.
:::

*Dear Oliver,* said the note on it. *I was cross for half an hour. Thomas can tell you. Then I remembered that my great-grandmother's sister did not trust her own drawings, and wrote down the numbers as well. Here they all are. There are a hundred and forty-four. Delia.*

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**Go and see · The square that reads both ways**

In the Corinium Museum in Cirencester, England, is a piece of red plaster from a Roman wall, 19 centimetres high. It was found in 1868. Somebody has scratched five words into it, one under the other: ROTAS, OPERA, TENET, AREPO, SATOR. Read them across or downwards, forwards or backwards, and you get the same words. They may mean "Arepo the sower holds the wheels carefully", but nobody has met the name Arepo anywhere else. The square was popular. It has also been found in Pompeii, where it must be older than the year 79, and at Dura Europos, where it is from the third century.

*Source: Roman Inscriptions of Britain, RIB 2447.20, romaninscriptionsofbritain.org.*
:::

::: card
**Somebody was wrong · Half a table is enough**

In 1625 John Norden published a guide for people who travelled in England. For each county it had a table of distances, and the table was a triangle, because the other half would only say the same again. The title page called it "invented and collected" by him, and books have called him the inventor. In 2001 Peter H. Meurer showed that the idea was older. Matthäus Nefe drew such a triangle for Silesia in 1565, and David Seltzlin had them printed on maps of Swabia in 1572 and of Franconia in 1576. Norden himself asked his readers to send him their corrections.

*Source: P. H. Meurer, "The early history of the distance triangle", Cartographica Helvetica 24 (2001), summary; Old Hampshire Mapped, "Norden's Guide for Travellers, 1625".*
:::

::: links
**Next tale:** 3.6, *The Factory with Many Rooms*. A hundred and forty-four numbers need a large floor.

**Look back:** 3.2, *Two Machines That Would Not Change Places*. There the machine next to the arrow went first. It still does, but the arrow has moved.

**A postcard from the station S3** (Multiplying and Dividing): *"Dear Alice, three rows of four eggs were stolen, and four rows of three eggs were found. The policeman wants to know whether this is the same crime. Edmund & Sons, Egg Market."*

**A postcard from the station F14** (Monoidal Categories): *"Dear Oliver, we thread our beads by the window, and across the street they see the last one first. We have stopped waving instructions. Edmund & Sons, String Branch."*

**In the Math3 Handbook:** A1, section 3.5, definition `def:transpose`, the propositions `prop:transpose-rules` and `prop:transpose-product`, and definition `def:symmetric-matrix`.
:::
