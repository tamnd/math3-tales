---
title: The Book That Was Too Thick
---

::: sofar
**The story so far.** The shadow of Oliver stands on the far wall of the hall, thin and bent, but whole. Whatever gate it went through, nothing of it is forgotten. To undo what the gate did, one has to know which gate it was. The keeper says that it is in the book. Somewhere.
:::

By half past nine on Wednesday they had read as far as page twelve.

"How many pages are there?" asked Oliver.

"I have never got to the end," said the keeper. "It keeps growing. For each rod that anybody has ever pushed through a gate, I write down where it began and where it ended. There is a page for the stretching gate on which you will find your sister, on Sunday, with one to the left and four up."

Alice looked at the page. She stood between a visitor with an umbrella and a rod that had been pushed through by mistake.

"And where does it say *which gate* my shadow went through?" asked Oliver.

"On the page of that gate," said the keeper patiently. "I heard the note jump on Sunday, and I wrote it down at once. I only do not remember where the page is." The keeper weighed the book in both hands and sighed. "I would give a great deal to have it thinner. If somebody made it thinner, I would find your gate in a minute."

The professor sat down on a step and got out his pipe, which he never lit. One could see from this that he intended to say nothing for a while.

## Two rods are enough

For the arrow gates it took them an hour.

"We know this one from the shed," said Alice. "Each machine there had a plate with four numbers, and the plate is only a list of what happens to one step to the right and one step up. We don't need any other rod. So we don't need any other line."

She took the thickest page in the book, a gate with three hundred and six lines. She copied two of them on a card and laid it down beside the book.

$$(1,0)\mapsto(2,1)\qquad(0,1)\mapsto(1,3)$$

"And the others?" asked the keeper anxiously. "Here is one from last spring, four to the right and two up. A gentleman with a stick. It came out at ten and ten."

"Four times $(2,1)$ and twice $(1,3)$," said Alice. "That makes $(8,4)$ and $(2,6)$. Ten and ten."

![Figure 1. On the left is the old page, and on the right the card that takes its place. The green arrow is the gentleman with the stick.](figs/1-two-rods.svg)

The keeper tried nine more lines, and then a tenth one in secret. They were all right. Then the keeper tore out three hundred and four lines, folded them and put them into the grey cloak, because one does not throw a thing like that away.

By eleven o'clock the arrow gates were done. The book had become as thin as a prayer book, except for one lump at the back, as thick as a loaf.

"And what's that?" asked Oliver.

"That is the dark room," said the keeper. "You need not try. There it does not work."

## The dark room

It lay at the side, behind a curtain, and there was no floor with squares in it. There was only a wall with squares, and on the wall hung garlands of small lamps. One was level. One climbed. One hung through, like a washing line, only that it was very exact about it. The gates here were as narrow as picture frames. One took a garland off its hook, held it in front of a gate, and on the far side there appeared another garland.

"Nobody sends arrows here," said the keeper. "They send garlands, and no two are the same. I have to draw every one of them."

They stopped at the first gate, and it had no note but a sort of whistle. The keeper sent the level garland through, and out came the one that lies on the ground, at nought. A garland that climbed one step at each square came out level, at the height of one. The one that hung through came out quite straight, and it climbed two steps at each square.

"It asks how steep they are," said Oliver. "At each place. A level one isn't steep anywhere, so nought. The next one is equally steep everywhere, so it comes out level. And the bent one gets steeper and steeper."

Alice had already fetched a rod for one step to the right. She held it to the gate. It did not go in at all.

"Then I look at the garland as an arrow," she said. "It starts here, at this height, and goes off in that direction. That is an arrow. I send only those." But then the keeper took two garlands from the wall that began at the same height and in the same direction, and one stayed straight and the other bent away. They were not the same, and they did not come out the same. Alice put her rod back. "There aren't any arrows in here," she said, and she was annoyed.

"As I said," said the keeper. "Every one of them." The keeper was a little proud of how thick that lump was.

Is the keeper right? On the wall hang all garlands of the kind that one gets from a level one, a climbing one and one that hangs through. There are endlessly many. How many of them must one send through this gate to know what it does with *all* of them? Try it before you read on.

::: {.play #thin}
![](figs/play-still.svg)

**Fill in the plate.** Behind the frame is a gate that you cannot see into. It takes in garlands with three numbers and gives out garlands with two. Send as many as you like, and then write the six numbers of the plate. Use as few garlands as you can. On paper, let somebody think of six secret numbers and answer your questions.
:::

## Three garlands

Oliver looked at the wall for so long that he began to see spots.

"William has a board for this," he said. "For the garland over the gate, do you remember? It has three handles. One for how high, one for how much it climbs, and one for how much it bends. He can make every one of these with it."

"But that's William's board," said Alice. "What does the gate care about William's board?"

"The gate cares about the two rules." Oliver took the level garland off its hook, and the climbing one, and the bent one. "We never needed *arrows*. We needed a few things out of which one can make all the others. In the field it's one step to the right and one step up, because there one makes everything from steps. And in here one makes everything from *these*." He held them up. They lit up his chin from below. "They're keys. The keys of this room."

"So if I know what comes out of the three," said Alice slowly.

"Then you know it for all of them. Five of this one, three of this one and four of this one go in. So what comes out is five times this, three times this and four times this. It *has* to. It's written over the stairs."

He wanted to see it, all the same. He made the garland on the wall that starts at five, climbs with three and bends with four, and he held up his fingers.

"Five times the level one. It comes out as nothing, so five times nothing. Three times the climbing one makes three times the level. Four times the bent one makes four times the one that climbs by two. So it should come out at three when it starts, and it should climb by eight."

He pushed the garland through the whistling gate. It came out quite straight. At the start it hung at three, and it climbed by eight.

![Figure 2. Three keys of the dark room, and what the gate of steepness makes of them. Below it the garland that is made of five, three and four of them.](figs/2-garlands.svg)

"Now write it down," said the professor, and pointed with the pipe.

This was harder than it sounds. On the near side they needed three keys: the level garland, the climbing one and the bent one. On the far side, where nothing bent came out, two were enough. For each of the three keys Oliver wrote down what came out of it, one below the other: how much level, how much climbing. The level one gave 0 and 0, the climbing one 1 and 0, and the bent one 0 and 2.

$$\begin{pmatrix}0&1&0\\0&0&2\end{pmatrix}$$

"That's a plate," said Alice. "It looks just like the ones in the shed. Only wider."

"It is only a plate if one knows the keys," said Oliver. "On both sides. Otherwise it's six numbers."

The keeper took the lump out of the book, two hundred and eleven drawings of garlands, and laid Oliver's card in its place. Then the keeper opened and shut the book a few times. It closed with a small clap, which it had not done for years.

"And what do I do with the winter evenings?" asked the keeper.

## The page with the petal

"Now to your gate," said the keeper, and it did indeed take less than a minute, because there was a bookmark in it.

The bookmark was a dry petal.

Alice and Oliver looked at each other. They had seen a petal like this before. It had lain in the red brick shed, on a clean square with a bolt hole at each corner, where a machine was missing.

"This one was not always here," said the keeper. "One morning I came in with the lantern and there it stood. It does not even hum like the others. It rattles a little. I have never found out what it is called."

The machine stood between two gates like a guest who has come in his work clothes. It was painted green. It was screwed to the white stone with four bolts. And on its front was a plate, and it was polished as smooth as a spoon.

"No numbers," said Alice. "In the shed each of them had numbers."

"Then we'll *make* the numbers," said Oliver. "Two rods."

One step to the right came out two to the right and one up. One step up came out one to the right and one up.

$$\begin{pmatrix}2&1\\1&1\end{pmatrix}$$

![Figure 3. The machine that is missing in the shed. The plate is blank, and two rods are enough to fill it in.](figs/3-machine.svg)

"And the shadow?" asked the professor.

Alice wrote it on the stone with chalk. When it left the red gate, the shadow had its feet at $(1,0)$, its head at $(1,3)$ and its hand at $(2,2)$. She used the plate on all three of them.

| | Before the machine | After the machine |
|---|---|---|
| Feet | $(1,0)$ | $(2,1)$ |
| Head | $(1,3)$ | $(5,4)$ |
| Hand | $(2,2)$ | $(6,4)$ |

Nobody had to say anything. On Tuesday Alice had counted the squares on the far wall, as well as one can count on a stamp.

"It's this one," said Oliver. "It *went* through here. We know what was done to it, and in four numbers." He was already standing. "Now we fetch it."

"Who has brought this machine here?" the professor asked the keeper.

"I hoped that *you* would tell me," said the keeper.

## An hour and a half

The far wall came nearer very slowly. First it was a stamp, then a postcard, then a door. Oliver walked in front. He had thought about what one says to one's shadow when one comes to fetch it, and he had decided on "Good afternoon".

When the lantern lit up the whole wall, it was empty.

It had squares, and it was white from the skirting board to the top. Alice put her hand on the place where the feet had been, as if the shadow might be behind it.

"It's not there," she said, which everybody could see.

Oliver did not say "Good afternoon". He looked down, because he did not want to look at anybody, and so he was the first to see it. On the white stone in front of the wall lay pins. They did not lie anyhow. They lay in a row, one beside the other, all with their heads on the same side, as if somebody had taken them out of a cushion one by one, had used some and had meant to come back for the others.

![Figure 4. The far wall on Wednesday afternoon. The squares are still there.](figs/4-pins.svg)

## The mathematical secret

Let $T$ be a linear map from $V$ to $W$. Choose a basis $\mathcal{B}=(\mathbf{v}_1,\dots,\mathbf{v}_n)$ of $V$ and a basis $\mathcal{C}$ of $W$, which are the keys on both sides. Then each $\mathbf{v}$ is a mixture $c_1\mathbf{v}_1+\dots+c_n\mathbf{v}_n$, and the two rules give

$$T(\mathbf{v})=c_1T(\mathbf{v}_1)+\dots+c_nT(\mathbf{v}_n)$$

So the whole map is known from the $n$ things $T(\mathbf{v}_1),\dots,T(\mathbf{v}_n)$. Write each of them with the keys of $\mathcal{C}$, as a column. The columns side by side are the **matrix of $T$** in these bases, and it does with the numbers what $T$ does with the things:

$$[T\mathbf{v}]_{\mathcal{C}}=[T]_{\mathcal{C}\mathcal{B}}\,[\mathbf{v}]_{\mathcal{B}}$$

The gate that asks for the steepness is the derivative. In the keys $1,x,x^2$ and $1,x$ it is the plate that Oliver wrote, and the garland $5+3x+4x^2$ goes through like this:

$$\begin{pmatrix}0&1&0\\0&0&2\end{pmatrix}\begin{pmatrix}5\\3\\4\end{pmatrix}=\begin{pmatrix}3\\8\end{pmatrix},\qquad D(5+3x+4x^2)=3+8x$$

A step of calculus has become a step with a plate. It makes no difference if arrows go through the gate, or curves, or something that nobody can draw. With $n$ keys on the near side and $m$ on the far side, a plate of $m$ rows and $n$ columns is enough.

And if two gates stand one behind the other, their plates are multiplied, just as in the shed.

## Try it at home: the secret shop

One person is the shop. The shop thinks of three things, for example an apple, an egg and a bun, and writes down in secret for each of them a price and a weight. The other one is the customer and may only ask for whole baskets: "What do *three apples and two buns* cost, and what do they weigh?" The shop answers with two numbers.

![Figure 5. Three baskets, and none of them has one single thing in it. They are enough all the same.](figs/5-baskets.svg)

How many baskets do you need until you can work out every bill in advance? Try it with these three: an apple and an egg, an egg and a bun, an apple and a bun. Then try one apple and one egg, then two and two, then three and three, and see why you do not get any further. The customer has won who can say price and weight for three apples, two eggs and five buns before the shop has worked it out.

## Puzzles

1. A gate for arrows sends $(1,0)$ to $(3,1)$ and $(0,1)$ to $(0,2)$. What is on its plate? Where does $(2,5)$ go?
2. For another gate the keeper has only two lines: $(1,0)$ goes to $(1,2)$, and $(1,1)$ goes to $(3,3)$. Is this enough? What does the gate do to $(0,1)$?
3. In the dark room, Oliver could have taken other keys: the garlands $1$, $1+x$ and $1+x+x^2$. On the far side he keeps $1$ and $x$. What does the plate of the same gate look like now?

::: answers
**1.** The columns are what comes out of the two steps, so the plate has the rows $3\ \ 0$ and $1\ \ 2$. The arrow $(2,5)$ goes to $2\cdot(3,1)+5\cdot(0,2)=(6,12)$. **2.** It is enough, because $(1,0)$ and $(1,1)$ are also good keys. The step up is the second one minus the first one, so it goes to $(3,3)-(1,2)=(2,1)$. **3.** The three keys give $0$, $1$ and $1+2x$. So the plate has the rows $0\ \ 1\ \ 1$ and $0\ \ 0\ \ 2$. It is the same gate, and it has a different plate. Keep this in mind until tomorrow.
:::

## Where the story is not quite true

The dark room holds only garlands that bend in one way. A wave that bends twice needs a fourth key, and a garland that may bend as it likes needs endlessly many. Then no card is wide enough for the plate, although the gate of steepness still keeps the two rules. And the keeper is lucky that all of them do. With a gate that keeps no rules, two rods tell you about two rods, and for such a gate the thick book was right.

## On the landing

They came back late. The keeper had given them something to take along. On the first page of the thin book there was room now, and Alice had written a verse on it, so that it would never get thick again. She had to copy it out for the professor.

::: verse
| Don't write down the thousands who go through the gate,
| the short and the long ones, the early, the late.
| Write only the few out of which all are made,
| then shut up the book and sit down in the shade.
:::

"Sit down in the shade," said Oliver. "That's what I have been doing since Sunday."

Sorrel came along the jetty with the list of boats. She saw what he was turning over in his fingers, and she took it out of his hand and held it against the sky.

"That's not from my nets," she said. "It's far too good for that. It's a dressmaker's pin." She gave it back. "Where I found one of those, I wouldn't hang my head, boy. Nobody pins down a thing that they mean to throw away."

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**How it happened · The lesson he remembered**

In the summer of 1925 Werner Heisenberg had hay fever, took leave and gave a paper to Max Born in Göttingen. In it he multiplied square arrays of numbers by a rule that he had guessed from examples. The rule would not leave Born alone. After a week he "suddenly remembered an algebraic theory which I had learned from my teacher, Professor Rosanes, in Breslau". The arrays were matrices, and mathematicians had known them for a long time. Born wrote that he was as excited as a sailor who sees "from afar, the longed-for land". In the new theory of the atom, a thing that one can measure is given by such a plate.

*Source: Max Born, "The Statistical Interpretation of Quantum Mechanics", Nobel Lecture, 11 December 1954, nobelprize.org.*
:::

::: card
**At work today · One shot tells the room**

A large room is almost a gate with two rules: two sounds at once come back as their echoes together, and a louder sound comes back louder. So it is enough to know what the room makes of one short bang. The acoustics engineer Trevor Cox did this in an empty oil tank at Inchindown in Scotland, which had once held 5.6 million gallons. The bang came from a starting pistol. For the low notes near 125 hertz the sound took 112 seconds to die away. Whoever has the recording can work out how any song would have sounded in there.

*Source: Trevor Cox, The Sound Blog, posts of 20 and 31 January 2014 on the oil tank at Inchindown.*
:::

::: links
**Next tale:** 6.5, *One Gate, Two Descriptions*, where a weaver and a dressmaker have not agreed about four numbers for nineteen years.

**Look back:** 6.3, *The Account Book of the Gates*. The gate of steepness takes in three numbers and gives out two. So what does it forget?

**A postcard from the station S17** (Functions and Graphs): *"Dear Oliver, in our house each curve has a floor of its own, and the lift stops at all of them. If you press 'higher', it goes up. If you press 'steeper', hold on to your hat. Edmund & Sons, Lift House Branch."*

**In the Math3 Handbook:** A1, section 6.4, theorem `thm:matrix-of-map`, definition `def:matrix-of-map`, proposition `prop:matrix-coordinates` and theorem `thm:composition-matrix`.
:::
