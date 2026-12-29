---
title: The Machine That Ran Backwards
---

::: sofar
**The story so far.** The drawbridge of the castle must lie down on Saturday, when the library lends its books. Two machines have fallen out of it, a turner and a stretcher. In the professor's shed the children have found out that the turner must go first. Now one plate, 0 −2 over 1 0, takes the bridge from $(0,4)$ to $(-8,0)$. But on Saturday night the bridge must also go up again, and no crank in the shed turns backwards.
:::

"A bridge that only goes down," said Alice, "is a floor."

It was Wednesday, and it rained. Oliver sat on the step of the shed and pulled at his left boot. The garden was so wet that he had walked through a part of it that was higher than his boots.

"If the crank won't turn back," said Alice, "then we need another machine. One that undoes it."

"There isn't one. I've read all the plates."

"There's the box." She took it down from the shelf. "The turner turns to the left. So I need a machine that turns to the right. And for the stretcher I need one that makes things half as wide." She wrote the two plates on the floor:

$$\begin{pmatrix}0&1\\-1&0\end{pmatrix}\qquad\qquad\begin{pmatrix}\tfrac12&0\\0&1\end{pmatrix}$$

"Yesterday we turned and then we stretched. So today we turn back, and then we push it together." She set the knobs to the first plate and put in the bridge, which lay over the moat as $(-8,0)$. Then she set the knobs to the second plate and put it in again.

The bridge stood up. It stood up and up. It was eight metres high, it was as thin as a noodle, and the biscuit tin looked very small beside it.

"$(0,8)$," said Alice. "Push together only works to the side. And it hasn't got a side. It's the *same thing again*."

"Of course it is," said Oliver from the step. He was purple in the face. "You took off the sock before the boot."

He held up his foot. The boot was still on it.

"In the morning I put on the sock and then the boot," he said. "In the evening I can't start with the sock. It's inside. The last thing I did has to come off first." He gave one more pull. The boot came off, a good deal of the garden came out of it, and then he took off the sock. "Last we stretched. So first push it together. *Then* turn it back."

They did it in that order. The bridge became four long, and then it stood up, four metres high and just as thick as it should be. The biscuit tin looked like a castle again.

![Figure 1. Up again. In the upper row the turning is undone first, and the bridge is twice as high as the gate needs. In the lower row the last thing is undone first.](figs/1-order.svg)

"One plate for both," said Oliver, who was now warm. He sent the two arrows through, and Alice wrote down where they landed:

$$\begin{pmatrix}0&1\\-1&0\end{pmatrix}\begin{pmatrix}\tfrac12&0\\0&1\end{pmatrix}=\begin{pmatrix}0&1\\-\tfrac12&0\end{pmatrix}$$

Down with one plate and up with the other. The matchbox drove over, the bridge went up behind it, and the raisins were safe in the castle for the night.

"Then each machine has one that undoes it," said Oliver. "You just do it backwards. You could undo *anything*." He looked out at the garden. "You could undo Sunday."

The professor was polishing his glasses. "I would keep Sunday," he said. "But go on."

## Three noughts

At eleven the postman came. He had a flat parcel under his cape, and a letter was pinned to it.

*Dear Professor, here is the drawing of the clockwork, so that you know where the machines go. My great-grandmother's sister drew it. It is the only one. Please bring it back on Saturday. Delia.*

They unfolded it on the bench. It had been folded eleven times, and each fold went through something important. There were wheels in it, and rods, and small numbers in brown ink. One could see that somebody had loved each tooth.

"I can't read this one," said Alice. "It's in a crease."

Oliver wanted to do something nice. He really did, and nobody ever said anything else afterwards.

The sixth machine in the row was a press. It had no handle and two rollers, and the professor's aunt had used it for tablecloths. Oliver looked at the plate, as he had learned to do.

$$\begin{pmatrix}1&0\\0&0\end{pmatrix}$$

"A one and three noughts," he said. "That one does hardly anything. It just takes out the creases."

He laid the drawing on the tray and turned the crank.

It took out the creases.

What came out on the other side was a line. It was exactly as long as the drawing had been wide, and it was as thin as a hair. It was a little brown in some places. Oliver turned it over. On the back it was a line too.

![Figure 2. The press has a one and three noughts on its plate.](figs/2-press.svg)

For a while there was only the rain.

"It's all right," said Oliver. "It's all right. We've got the box. I only have to undo it." He took hold of the knobs, and he was not purple now, he was white.

The box can be any machine with four numbers. Which numbers would you set, to get the drawing back? If you find some, test them on this: the press sends $(3,2)$ to $(3,0)$. Where does it send $(3,100)$? Try it before you read on.

## Two pictures, one line

He tried big numbers. The line got longer. He tried other numbers, and the line leaned to the left or stood on its head. It never got any wider. He turned the knobs for half an hour, and everything that came out of the box was a line.

Alice did not help him, but she did not go away either. She sat on the floor and drew her house, three squares wide. She put it through the press. Then she drew a cow. It was a very high cow, but it was three squares wide too, and she put that through the press as well. She laid the two lines side by side on the bench.

"Oliver," she said. "Which one is the cow?"

He looked at them. He turned them over. He held them against the light, as he had done with the houses on Monday.

"I don't know," he said. "They're the same."

"And which one is the clockwork?"

He did not say anything.

![Figure 3. A house, a cow and a clockwork go through the press. Which line belongs to the cow?](figs/3-same-line.svg)

"Look," said Alice, quite low. She wrote on the floor:

$$\begin{pmatrix}1&0\\0&0\end{pmatrix}\begin{pmatrix}3\\2\end{pmatrix}=\begin{pmatrix}3\\0\end{pmatrix}=\begin{pmatrix}1&0\\0&0\end{pmatrix}\begin{pmatrix}3\\100\end{pmatrix}$$

"Three to the right and two up comes out as $(3,0)$. Three to the right and a hundred up comes out as $(3,0)$ too. Now I give your machine a $(3,0)$. What should it give back?"

"The two."

"Or the hundred. It can't know. Nobody can know. If I give it the line, it has to give me back the house *and* the cow *and* the clockwork, all out of one line. It's one machine, and it has one answer."

Oliver let go of the knobs.

"So it isn't that we haven't found the numbers," he said.

"No."

"There aren't any."

"No," said Alice.

The professor had not said a word. Now he took the line from the bench, rolled it round his finger like a piece of thread, and put it into an envelope. He wrote on the envelope *Clockwork, from above*, which was true.

"My aunt pressed a letter in it once," he said. "She told me that it was from somebody she had liked very much. She kept the line."

::: {.play #undo}
![](figs/play-still.svg)

**The way back.** A house has gone through a machine, and you see on the left what came out. Turn the four knobs of the box until it gives the house back. The plate of the first machine is written beside it. If you think that there is no way back, say so. On paper you can play it with an arrow and two people. One names a machine, and the other one must name the machine that undoes it, or show two arrows that land in the same place.
:::

## The mathematical secret

The machine that does nothing has the plate 1 0 over 0 1. It is the **identity matrix** $I$. A square matrix $A$ has an **inverse** if there is a matrix $A^{-1}$ that undoes it, whichever of the two goes first:

$$A^{-1}A=I\qquad\text{and}\qquad AA^{-1}=I$$

For a square matrix it is enough to test one of the two. The other one is then true as well.

For two rows and two columns there is a recipe. Exchange $a$ and $d$, change the signs of $b$ and $c$, and divide all four by the number $ad-bc$:

$$\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$$

Do you remember the longest arrow of Monday? The machine at the window has the plate 2 1 over 1 3, and it made $(10,10)$ out of $(4,2)$. Here is the way back:

$$\frac{1}{2\cdot3-1\cdot1}\begin{pmatrix}3&-1\\-1&2\end{pmatrix}\begin{pmatrix}10\\10\end{pmatrix}=\frac15\begin{pmatrix}20\\10\end{pmatrix}=\begin{pmatrix}4\\2\end{pmatrix}$$

If $ad-bc$ is zero, the recipe asks you to divide by zero, and it is right to do so. Then the machine is a kind of press. Somewhere it lays two different arrows on one place, and there is no way back.

If you do $B$ first and then $A$, you undo $A$ first and then $B$. This is the rule of the boot and the sock:

$$(AB)^{-1}=B^{-1}A^{-1}$$

## Try it at home: a letter for two

Write a word and put numbers under the letters, 1 for A, 2 for B and so on up to 26 for Z. Take the numbers in pairs. Send each pair through the machine with the plate 2 1 over 1 1, and write down only what comes out. The word MEOW is 13, 5 and 15, 23. It leaves the machine as 31, 18 and 53, 38.

A friend who knows the plate can set up the machine that undoes it. It has the plate 1 −1 over −1 2. So $31-18=13$ and $-31+2\cdot18=5$, and there are the M and the E again.

![Figure 4. A secret letter. One plate shuts it and the other one opens it.](figs/4-letters.svg)

Now try the plate 1 2 over 2 4. Shut the letters E, A with it, which are 5 and 1. Then shut C, B, which are 3 and 2. Both times you get 7, 14. Your friend will never find out which of the two you wrote. As a lock it is very safe, but there is no key.

## Puzzles

1. The seventh machine leans things over and has the plate $\begin{pmatrix}1&1\\0&1\end{pmatrix}$. What is the plate of the machine that undoes it? And which machine undoes the mirror $\begin{pmatrix}0&1\\1&0\end{pmatrix}$?
2. Two machines are for sale, with the plates $\begin{pmatrix}2&3\\1&2\end{pmatrix}$ and $\begin{pmatrix}2&4\\1&2\end{pmatrix}$. One of them is a kind of press. Which one? Find two different arrows that it lays on the same place.
3. Somebody has shut a word with the plate 2 1 over 1 1 and hung it on a collar: 31, 26 and 18, 15 and 22, 13. What does it say?

::: answers
**1.** It is $\begin{pmatrix}1&-1\\0&1\end{pmatrix}$, which leans things over just as far to the other side. The mirror undoes itself, because whoever looks into two mirrors has right and left in their places again. **2.** The second one, because $2\cdot2-4\cdot1=0$. It sends $(2,0)$ to $(4,2)$ and $(0,1)$ to $(4,2)$ as well. For the first one $2\cdot2-3\cdot1=1$, so there is a way back, with the plate $\begin{pmatrix}2&-3\\-1&2\end{pmatrix}$. **3.** The machine that undoes it gives 5, 21 and 3, 12 and 9, 4. That is EUCLID.
:::

## Where the story is not quite true

A real press leaves the paper as it is and only makes it flat. The press of the aunt pushes the picture flat *in* the paper, from above to below, and no roller does that. Real things are also seldom lost so completely. Somebody can remember, or has a copy, or knows that it cannot have been a cow. But all this is knowledge from another place. In the line itself there is nothing left.

## On the landing

Thomas had waited under the roof of the shed until the rain was less. He had a second letter, and he had not wanted to give it to them before.

*To the passengers of Saturday,* it said. *Seven o'clock, from the square. Each passenger may take only what fits on the knees. This was so last year. Jonas, Driver.*

Alice looked at the row of machines. The turner was as high as a kitchen table and made of iron.

"How heavy is it?" she asked.

"My aunt weighed it once," said the professor. "Ninety kilos. She was proud of that."

Oliver was sitting on the step with one boot on. He had the envelope in his hand. The cat came along the wall, where it was dry, and sat down on his bare foot, and it stayed there until dark.

::: verse
| You put on a sock, and you put on a boot,
| and the boot must go first when you want a bare foot.
| But press a thing flat, and whatever you do,
| the line does not know if a cow has gone through.
:::

"I'll have to tell her," said Oliver.

He got out his notebook and began, *Dear Delia*. He got no further that evening.

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**Who was it? · Two people with a patent for secrets**

In February 1929 Louis Weisner and Lester S. Hill of New York applied for a patent. Their machine was called a *Message Protector*, and it was granted to them in 1932. It had printing wheels, gears and chains, and one worked it by hand. It took a row of numbers and computed what they called linear functions of them, several at the same time. So it was a matrix made of metal. When a sum got too big, it began again from the start, like the hours on a clock. It was meant for cheques, to show that nobody had changed them. It could also, they wrote, "translate a proposed message into cipher and back again".

*Source: L. Weisner and L. S. Hill, "Message Protector", United States Patent 1,845,947, 16 February 1932.*
:::

::: card
**At work today · The dimension that was lost**

An X-ray picture is a kind of press. Everything that lies on the way of a ray ends in one point of the film, and "the dimension of depth is lost". For this the Nobel committee gave its prize for medicine in 1979 to two people who had found a way round. Allan Cormack was a physicist, and Godfrey Hounsfield worked on the same thing and did not know of him. One picture cannot be undone, and they did not try. They let the rays go through the body from many directions. This gives a large number of equations with as many unknowns, and a computer finds how dense each small square is. The result is a table of numbers, and the committee called it by its name, a matrix.

*Source: The Nobel Assembly, press release, The Nobel Prize in Physiology or Medicine 1979, 11 October 1979.*
:::

::: links
**Next tale:** 3.4, *The Three Tools in the Cigar Box*. The turner weighs ninety kilos, and something must fit on the knees.

**Look back:** 3.2, *Two Machines That Would Not Change Places*. There the order was a surprise. Here the order must be turned round, and you can feel it in your foot.

**A postcard from the station C9** (Cryptography): *"Dear Alice, your letter reached us safely, and so did the key, on the same card. Next time please send them by two postmen. Edmund & Sons, Whispering Branch."*

**A postcard from the station N40** (Inverse Problems): *"Dear Oliver, we often get only the line. Then we ask what else is known: how high the paper was, and whether there were cows in the house. It helps more than one thinks. Edmund & Sons, Back Wall Branch."*

**In the Math3 Handbook:** A1, section 3.3, definition `def:inverse-matrix`, formula `eq:inverse-two`, and the proposition `prop:inverse-product`.
:::
