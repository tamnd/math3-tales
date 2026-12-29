---
title: The Three Tools in the Cigar Box
---

::: sofar
**The story so far.** On Saturday the drawbridge of the castle must lie down. It needs the turner and the stretcher from the professor's shed. The driver of the coach takes only what fits on the knees, and the turner weighs ninety kilos. On Wednesday Oliver sent the only drawing of the clockwork through the press, and now it is a line in an envelope. He has begun a letter to Delia, who keeps the bridge. It says *Dear Delia*.
:::

On Thursday morning they lifted the turner. They lifted it by the thickness of a biscuit, and then they put it down again, on the biscuit.

"Ninety kilos," said Alice. She sat down on the floor. "And I've only got the two knees."

"We could sit side by side," said Oliver.

"That's four knees. It would still go through the coach."

The professor had watched them with interest. Now he pulled out the drawer below the bench and looked behind the string and the candles. "My aunt did not like to lift things either," he said. "When a machine on the wall broke down, she sat on that stool and mended it out of this."

It was a cigar box. On the lid somebody had written *Not cigars*.

In it, on green cloth, lay three little tools of brass. None of them was longer than a mouth organ. Each had a slot at one end, a slot at the other end, and a small plate. Beside them lay an old pack of cards with a string round it.

![Figure 1. The turner, the biscuit and the cigar box.](figs/1-box.svg)

Alice wrote $(2,3)$ on a strip of paper and pushed it through the first tool. It came out as $(3,2)$.

"Swap," she said. She wrote the numbers under each other, as the plates like them:

$$\begin{pmatrix}0&1\\1&0\end{pmatrix}\begin{pmatrix}2\\3\end{pmatrix}=\begin{pmatrix}3\\2\end{pmatrix}$$

The second tool gave $(4,3)$. "Twice the first one," said Oliver.

$$\begin{pmatrix}2&0\\0&1\end{pmatrix}\begin{pmatrix}2\\3\end{pmatrix}=\begin{pmatrix}4\\3\end{pmatrix}$$

The third tool gave $(2,9)$, and they had to look at that one for longer. The first number had not changed. But the second had got the first one on top of it, three times.

$$\begin{pmatrix}1&0\\3&1\end{pmatrix}\begin{pmatrix}2\\3\end{pmatrix}=\begin{pmatrix}2\\9\end{pmatrix}$$

"It has a screw for the three," said Alice. "You can set it to any number. It goes below nought too." She turned the tool over on its other side, and now the plate said 1 3 over 0 1. "And like this it adds the second number to the first. Oliver! We know these! It's Edmund's price book."

It was. For the whole of last week they had swapped two lines, or doubled a line, or taken one line three times away from another one.

"I miss it a little," said Oliver, who did not.

![Figure 2. What the three tools do to the arrow (2, 3): swap, stretch and slide.](figs/2-tools.svg)

## Things that do not turn

The stretcher was there, then. It had been in the box from the beginning, and it weighed as much as an egg. The turner was not there.

Alice wanted to make one. She put her house through the slide. The house leaned over. She put it through again, and it leaned over more. After six slides it lay almost flat, and it was so long that the chimney was in the next sheet.

"It won't," she said. "And I know why. When I slide a thing to the side, everything stays as high as it was. The roof goes far and the door goes nowhere, but the roof is *still up there*. If the bridge is to lie down, its top must come down. I can slide until Christmas."

"And the others?" asked the professor.

"One stretches and one is a mirror. None of them turns." She folded her arms. "You can't make a turn out of things that don't turn. That's like making milk out of forks."

It was a good reason. The professor wrote it down, which made her a little uneasy.

Oliver had not listened. He was supposed to be writing to Delia, so he had untied the pack of cards.

On the long side of the pack, across the edges of all fifty-two cards, somebody had drawn a small house in ink. "To see whether a card is in the wrong place," said the professor. "My aunt played patience, and she did not trust anybody." Oliver laid his hand on top and pushed. The highest card went farthest. The lowest one stayed where it was. The house leaned to the left, without a sound, and each card had only moved a little along the one below.

"This is your slide," he said.

"I know that it's my slide."

He pushed it back, and he pushed it again. Then he stood the pack on its end, like books on a shelf, and pushed once more. Now the cards slid up and down, and each one went a bit higher than its neighbour.

He stopped.

"Alice," he said. "You've only pushed it when it was lying down."

![Figure 3. A pack that lies slides to the side. A pack that stands slides up and down.](figs/3-cards.svg)

## Lean, lean, lean

He took squared paper and drew two arrows. The red one was the bridge, standing up, $(0,4)$. The blue one lay on the ground, $(4,0)$. "The turner takes the red one to $(-4,0)$ and the blue one to $(0,4)$," he said. "Those two are enough. You said so on Monday."

He laid the slide on its side and set the screw to −1. Each point went to the left, as many squares as it was high. The top of the bridge was four high, so it went four to the left. The blue arrow had no height, so it stayed.

"It's leaning," said Alice. "It's still four high."

"Now the other way up." He turned the tool over and set the screw to 1. Now each point went up, as many squares as it was to the right. The point of the blue arrow was four to the right, and it went up to $(4,4)$. The top of the bridge was four to the *left*. So it did not go up, it went down, by four.

It lay on the ground, at $(-4,0)$. It was four long, and it had come down without a turn.

Alice unfolded her arms.

"But the blue one is wrong," she said. "It should stand up at $(0,4)$. It's at $(4,4)$. You've got a bridge and it's crooked."

"I've got one more go," said Oliver. "Nobody's counting."

One more slide, then. It must bring $(4,4)$ to $(0,4)$, and it must leave the bridge at $(-4,0)$ in peace. Should the tool lie or stand, and which number goes on the screw? Try it before you read on.

"The bridge is on the ground," said Alice slowly. "And what's on the ground doesn't move when you slide to the side. The lowest card stays. You can push as much as you like, and the bridge won't notice!"

Oliver was already turning the screw. The tool lay on its side, and the number was −1, the same as in the beginning. The blue arrow went back by four and stood up straight.

They tried it with a house, to be sure. The house leaned to the left. It leaned upwards and looked terrible. It leaned to the left once more, and there it was, on its back, with every corner square and the door on the proper side.

$$\begin{pmatrix}1&-1\\0&1\end{pmatrix}\begin{pmatrix}1&0\\1&1\end{pmatrix}\begin{pmatrix}1&-1\\0&1\end{pmatrix}=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$$

![Figure 4. Lean, lean, lean. The red arrow comes down with the second slide, and the third one puts the blue arrow straight.](figs/4-lean.svg)

"It has turned," said Alice. "And nothing in it has turned." She looked at the plate of the big machine and then at the tool, which lay in Oliver's palm. "*Milk*," she said.

The professor crossed something out in his notebook, very neatly. "I had written it down," he said, "because I thought the same for eleven years."

::: {.play #slides}
![](figs/play-still.svg)

**Lean, lean, lean.** You have three slides: one to the side, one up and down, and one more to the side. Set the three screws until the golden house lies exactly on the dashed one. There are five jobs. Not all of them can be done with slides, and if you think so, there is a button to say it. On paper you can play it with two arrows, as Oliver did.
:::

## Inside the lid

Alice tied the string round the cards, and that was how she saw the writing inside the lid. It was small and in pencil, and it was the hand from the first page of the book.

*With these three I have made every machine on the wall, except number six.*

"Number six is the press," said Oliver. He did not have to look.

"Then that's a list of good machines," said Alice. She thought about it. "Each of the small ones can be undone. Swap, and swap back. Twice, and half. Slide, and slide back. So whatever you make out of them, you can undo it too, the last one first. Like boots. You could never get the press by accident."

"And if a machine can be undone, can you always make it out of these?" the professor asked. "My aunt said so. But an aunt can be wrong."

They took the plate from Oliver's sum of last week, 1 2 over 3 7, and tried to clean it. They used the slides on it until only 1 0 over 0 1 was left, the machine that does nothing.

$$\begin{pmatrix}1&0\\-3&1\end{pmatrix}\begin{pmatrix}1&2\\3&7\end{pmatrix}=\begin{pmatrix}1&2\\0&1\end{pmatrix}\qquad\begin{pmatrix}1&-2\\0&1\end{pmatrix}\begin{pmatrix}1&2\\0&1\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}$$

Two slides, and it was clean. So they went back the same way, from the end to the beginning, and the two slides had made the machine.

"Twenty-six letters," said Oliver, "and they fill a library. And here you only need three."

"Two and a half," said Alice. "The swap was in a corner and nobody asked it." This was not quite fair, as you will see in the play.

## The mathematical secret

The three tools are the **elementary matrices**. You get each of them if you do one row operation on the matrix that does nothing: swap two rows, multiply a row by a number that is not zero, or add a multiple of one row to another row.

And they do the same to every other matrix. If you multiply $A$ by an elementary matrix *from the left*, its row operation happens to $A$. So all the cleaning of Chapter 2 is a product. The first operation stands next to $A$:

$$E_k\cdots E_2E_1A=U$$

Each tool can be undone by a tool of the same kind. A square matrix has an inverse exactly when it can be cleaned until $U=I$. Then you can walk back, and $A$ itself is a product of elementary matrices:

$$A=E_1^{-1}E_2^{-1}\cdots E_k^{-1}$$

For Oliver's plate this says:

$$\begin{pmatrix}1&2\\3&7\end{pmatrix}=\begin{pmatrix}1&0\\3&1\end{pmatrix}\begin{pmatrix}1&2\\0&1\end{pmatrix}$$

In the plane this is a picture. Every machine that can be undone is a row of mirrors, stretches and slides. The press can never be cleaned, because it has a whole row of noughts, and there is nothing in it to work with.

## Try it at home: an F that lies down

You need squared paper and a pencil. Colour an F out of whole squares, five high. Give each row a number, and begin with 0 for the lowest row. Now draw the F again, but move each row to the left by its number.

Then number the columns of the new picture. The column in which the foot of the F stands has the number 0, those to the left are −1, −2 and so on. Draw it again, and move each column up by its number, so −2 means two squares down. In the end do the rows once more, with the same numbers as in the beginning, but let the lowest row of the first picture still be row 0.

The two pictures in the middle look like something that has been sat on. The last one is a perfect F that lies on its back, and not one square is missing.

![Figure 5. The F after each of the three slides. The dot marks the square that never moves.](figs/5-squares.svg)

## Puzzles

1. Send the arrow $(5,1)$ through each of the three tools, with the screw at 3. Which setting undoes each of them?
2. Oliver sets the three screws to 1, −1 and 1. Where do $(1,0)$ and $(0,1)$ go, and which machine has he built?
3. Clean the plate $\begin{pmatrix}2&6\\1&4\end{pmatrix}$ with the tools until only 1 0 over 0 1 is left. Then try it with $\begin{pmatrix}2&6\\1&3\end{pmatrix}$. What goes wrong?

::: answers
**1.** The swap gives $(1,5)$, and it undoes itself. The stretch gives $(10,1)$, and half of the first number undoes it. The slide gives $(5,16)$, and the same slide with the screw at −3 undoes it. **2.** $(1,0)$ goes to $(0,-1)$ and $(0,1)$ goes to $(1,0)$. It is the quarter turn to the right, which undoes the turner. **3.** Halve the upper row: 1 3 over 1 4. Take the upper row away from the lower one: 1 3 over 0 1. Take the lower row three times away from the upper one, and it is clean. The second plate becomes 1 3 over 0 0. The lower row is all noughts, and no tool brings a one back into it. It is a kind of press.
:::

## Where the story is not quite true

A real pack of cards is not thick enough for this. If you want to slide the picture on its edge a second time, up and down, you need other cards that stand, and the picture has to get from one pack to the other. This is why Oliver takes paper. The bridge has the same problem. It is made of brass and does not like to be crooked, not even for a moment. In a drawing nobody minds what a house looks like on the way.

## On the landing

Three small tools fit on two knees, and there was room for a sandwich. Alice wrote the two plates on a card for Delia, 0 −1 over 1 0 and 2 0 over 0 1, first the one, then the other. She asked her to try them on the model.

"You could write something below," she said to Oliver.

He took the pencil, and he wrote *Kind regards*. Then he gave the card to Thomas very quickly.

At six Thomas was back. The answer was in an envelope, and there was a round spot on it, and it smelled of onions.

::: verse
| One push to the left, and one push to the sky,
| one push to the left, and you see the bridge lie.
| Not one of the three ever turned it around,
| and yet there it is, with its back on the ground.
:::

"That's soup," said Alice.

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**At work today · A turn made of slides**

Computers do Oliver's trick with pictures. A picture is a table of small dots, and a slide only has to move whole rows of dots to the side or whole columns up and down. A guide for a program library puts it like this: three slides, by turns to the side and up and down, "can be used to rotate an image perfectly by any angle". That is true if the dots are infinitely small. Real dots have a size, so sharp edges get little steps. The program can also turn the picture in its own place, without a second sheet. For the dots that become free at the border you can choose white or black.

*Source: "Rotation by Sampling and Shear", notes on an image library, idc-online.com, opened 29 December 2026.*
:::

::: card
**Who was it? · Heron, who lifted things**

Heron taught in Alexandria, most likely in the first century. Some of his books look like the notes for his lessons. In the second book of his *Mechanica* he explains how to lift heavy things with a few simple tools: a lever, a pulley, a wedge or a screw. In the third book come sledges, cranes and wine presses. He also described a ball that spins because steam comes out of its bent tubes. We do not know when he was born. People have argued about it for a long time, and two of the proposed dates were later shown to rest on wrong arguments.

*Source: J. J. O'Connor and E. F. Robertson, "Heron of Alexandria", MacTutor History of Mathematics, University of St Andrews.*
:::

::: links
**Next tale:** 3.5, *The Mirror of Numbers*. Delia has tried the plates on her model, and it was standing next to her supper.

**Look back:** 3.3, *The Machine That Ran Backwards*. The last thing must be undone first, and the press cannot be undone. Now you can see it from the other side.

**A postcard from the station S16** (Euclidean Geometry): *"Dear Alice, in the night somebody pushed the far fence of our long field ten paces to the side. We have mown it, and it is the same hay as before. Edmund & Sons, Garden Branch."*

**A postcard from the station A3** (Groups): *"Dear Oliver, here every step can be undone, and two steps make a step. We have danced since noon with three steps only, and nobody has done the same dance twice. Edmund & Sons, Ballroom Branch."*

**In the Math3 Handbook:** A1, section 3.4, definition `def:elementary-matrix`, the propositions about row operations as products, and the theorem `thm:invertible-elementary`.
:::
