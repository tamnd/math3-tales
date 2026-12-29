---
title: The Arrow That Would Not Turn
---

::: riddle
| When all the land is pushed and pulled
| I keep the road I know.
| Find all of us, and you can tell
| where everything will go.

*Chapter 8. The Week after the Storm*
:::

::: sofar
**The story so far.** Behind the smallest door in Edmund's shop, Oliver and Alice have found the hall of gates, and they have learned to tell from one number how much a gate makes a field grow. They have still not reached the garden on the far bank. And now there has been a storm.
:::

In the night a great storm had crossed the town. By morning there were broken branches all over the road, and the weathervane on Professor Abel's roof was still spinning, although there was no wind. A dozen small boats had torn loose. They lay far out in the bay, and the odd thing was that they lay almost in a row.

"Somebody has tidied them," said Alice.

"In a storm?" said Oliver.

There was no time to think about it.

They ran across to ask if the professor needed any help. He did. It was not because of the storm. It was because of the cat.

In the middle of the laboratory stood a square wooden frame with a white rubber sheet stretched across it. The professor had stayed up late to draw twenty-four arrows on the sheet, all starting from the centre, as even as the spokes of a wheel. At about two in the morning there had been a loud clap of thunder, and Euclid had run through the ink.

"So now we have twenty-four arrows," said the professor, "and seven paw prints."

Euclid sat on top of the cupboard and studied the view from the window. He did not look like somebody who was involved.

![Figure 1. The rubber sheet that morning: the professor's twenty-four arrows and Euclid's seven paw prints.](figs/1-frame.svg)

"What does this machine do?" asked Alice.

The professor took hold of the crank. Two opposite corners of the sheet were pulled apart, while pegs held the other two in place. The squares slowly became diamonds, and the arrows began to move.

"I see," said Oliver. "It is a machine for turning arrows. If you pull the whole sheet, then everything on it has to turn. No arrow can escape."

"Are you sure?"

"I bet a week of washing-up."

The professor did not bet. He only took a piece of chalk and wrote on the blackboard: *Oliver: no arrow can escape.* He had a habit of writing down things that people were sure of. They often came in useful later.

## Oliver looks for proof

He began with an arrow that pointed east, one step long. It went in as $(1,0)$ and came out as $(2,1)$: longer, with its nose lifted by almost 27 degrees.

The arrow that pointed north went in as $(0,1)$ and came out as $(1,2)$. It leaned well over to the east.

"If you know those two, you know the machine," said the professor. "Every arrow is made of an east part and a north part. The machine changes each part and adds them together again."

"And every arrow turns," added Oliver, who felt that this was worth repeating.

He could have stopped there and gone to breakfast. But then he thought of a game. He took the arrow that had just come out and put it back in. Then he did it again. Alice sat beside him and wrote down the direction each time.

| Times through the machine | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Direction (degrees) | 0 | 26.6 | 38.7 | 42.9 | 44.3 | 44.8 |

![Figure 2. The same arrow after each trip through the machine, drawn shorter so that it fits on the page. It turns less each time.](figs/2-chase.svg)

"That's odd," said Oliver. "It still turns, but a little less each time. It is as if somebody in the northeast were calling it home."

"Who?" asked Alice.

Nobody could answer that, so the question stayed in the room.

## Alice stops trying things

Alice looked at the row of numbers for a long time.

"It keeps going towards 45 degrees and it never arrives," she said. "So what happens if we put an arrow there to begin with?"

She drew the arrow $(1,1)$ and turned the crank. The arrow that came out was $(3,3)$. It was three times as long, and it had not turned by a hair.

The room was silent. Oliver looked at the blackboard, and then at the pile of dishes.

"One arrow has escaped," said the professor. "Is there another?"

This time it was Euclid who answered. To be exact, it was one of his seven paw prints. The professor turned the crank once more, slowly, and six of the prints slid away, each in its own direction. The print in the lower right corner stayed exactly where it was, as if neither the storm nor the machine had anything to do with it.

Alice drew an arrow from the centre of the sheet to that paw print. It was the arrow $(1,-1)$. She sent it through the machine and got back $(1,-1)$. It had not turned, or grown, or shrunk.

![Figure 3. Before and after the crank is turned. The blue arrow is three times as long. The red arrow, and the paw print at its tip, have not moved at all. Every other arrow has changed direction.](figs/3-before-after.svg)

"So there are two ways to escape," said Alice. "One arrow escapes because it is pulled in exactly the direction that it was going anyway. The other escapes because nobody is pulling it."

Oliver was not ready to give in. He tried an arrow that was only one degree away from the red one. The first time it turned by just 2 degrees, and he was secretly pleased. After the seventh time it had run all the way round to the other side, and was less than 2 degrees from the blue one.

Now it is your turn at the crank.

::: {.play #rubber-sheet}
![](figs/play-still.svg)

**Professor Abel's laboratory.** Drag the dark arrow to change its direction. The pale arrow is what comes out of the machine. On paper or on an e-reader, use Figure 3 and a protractor.
:::

Professor Abel opened Oliver's notebook and wrote one sentence in it:

> *To understand a machine, do not look at the arrows that it turns. Look for the arrows that it cannot turn.*

## The mathematical secret

The professor's machine can be written down with four numbers. The first column is where the east arrow goes, and the second column is where the north arrow goes:

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$$

A vector $\mathbf v$ that is not zero is called an **eigenvector** of $A$ if the machine only multiplies it by a number:

$$A\mathbf v=\lambda\mathbf v$$

The number $\lambda$ is called its **eigenvalue**. The word *eigen* is German and means "own": the arrow keeps to a road of its own.

Today's machine has two eigenvalues: $\lambda=3$ for the arrow $(1,1)$, and $\lambda=1$ for the arrow $(1,-1)$. In other machines, $\lambda$ has other stories to tell.

| Eigenvalue | What happens to the arrow |
|---|---|
| $3$ | It becomes three times as long |
| $1$ | Nothing |
| $\tfrac12$ | It shrinks to half its length |
| $0$ | It disappears |
| $-1$ | It turns back, but stays on its old road |

"And the arrow with no length?" asked Oliver. "That one never turns either. I think I should get a point back for it."

"That arrow escapes from every machine," said the professor, "so it can tell us nothing about any of them. That is why nobody counts it."

## Two arrows that know the future

"But what are they good for, once you have found them?" asked Oliver.

The professor wrote the east arrow as a sum of the two special ones:

$$(1,0)=\tfrac12(1,1)+\tfrac12(1,-1)$$

Each trip through the machine makes the first part three times as long and leaves the second part alone. So after ten trips the first part has been multiplied by $3^{10}=59{,}049$:

$$\tfrac12\cdot 59{,}049\,(1,1)+\tfrac12(1,-1)=(29{,}525,\ 29{,}524)$$

Oliver checked this by turning the crank ten times. It took him almost an hour. It had taken the professor half a minute.

"And now you can answer Alice's question," said the professor. "Who was calling Oliver's arrow?"

The children looked at the two parts on the blackboard. One part grew three times as long each time, and the other stood still. Soon, beside the first, the second was too small for anybody to see.

"The blue arrow," said Alice. "It wasn't calling. It was just growing faster."

## Try it at home: the sliding cards

Take a pack of cards or a thick pile of paper. Draw a star of eight arrows on the *side* of the pile. Push it gently so that the whole pile slides over. Which arrows keep their direction?

![Figure 4. The pile before and after the push. Each layer slides by an amount that is proportional to its height.](figs/4-cards.svg)

Only the arrows that lie along the cards. This machine has one road that does not turn, and not two. The number of roads depends on the machine.

## Puzzles

1. A record turns by exactly a quarter of a circle. Which arrows on it keep their direction?
2. What if it turns by exactly half a circle?
3. A mirror stands along the east-west line. Which arrows have the eigenvalue $1$, and which have $-1$?

::: answers
**1.** None. But that is not the end of the story: see tale 8.6. **2.** All of them, with the eigenvalue $-1$: each arrow turns back along its own road. **3.** The arrows east and west lie along the mirror and have the eigenvalue $1$. The arrows north and south are flipped over and have the eigenvalue $-1$.
:::

## Where the story is not quite true

Real rubber that is pulled one way gets narrower the other way, which is why the professor needs pegs for the other two corners. And today's two special arrows are at a right angle, but only because the four numbers of this machine are symmetric. Most machines are not like that. Chapter 12 tells that story.

## On the landing

That evening Oliver did the washing-up. Euclid was given a fish as a reward. It was not one that the professor had caught. Since a week is long, Oliver had made himself a song.

::: verse
| Sing a song of arrows, a bottle full of ink,
| four and twenty arrows and seven paws, I think.
| When the crank was turning, twenty swung about.
| Four stayed on the roads they had: two roads, and none left out.
:::

"Four?" said Alice, who was drying. "I counted two."

"You counted roads. I counted arrows. Each road has one at both ends."

Alice went over it in her head, and it was so. The opposite of an arrow that does not turn does not turn either. It annoyed her a little that she had learned this from a song about dishes.

And something else would not leave her alone. They had been lucky today, because there had been a paw print in the right place. The professor had written a verse on the first page of her notebook, and it began to look like homework: *Find all of us*, it said.

"What if there is no cat?" she said. "How do you find those arrows without trying every direction there is?"

Oliver looked out of the window over the sink. The tide had come in and gone out again. The boats in the bay lay a little straighter than in the morning, and nobody had touched them.

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**Where the word comes from · Why "eigen"?**

In 1904 David Hilbert wrote about certain numbers that belong to an equation, and he called them *Eigenwerte*, "own values". English could not decide. For half a century people wrote proper, characteristic, latent and secular values. In 1883 James Joseph Sylvester had explained "latent" like this: they are there as vapour is in water, or smoke in a tobacco leaf. In the end English kept half of the German word and translated the other half.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter E, MacTutor.*
:::

::: card
**Who was it? · The real Abel**

The professor of this tale is invented. The real Niels Henrik Abel was born in Norway in 1802. At school he believed that he had found a formula for all equations of degree five. A professor asked him for an example, and while he was working one out he found his own mistake. In 1824 he proved that no such formula made of roots exists. He was poor all his life, and he died after a long illness at 26. Two days later a friend in Berlin, who did not know, wrote to tell him that a post had been found for him at last.

*Source: MacTutor, "Niels Henrik Abel".*
:::

::: links
**Next tale:** 8.2, *The Equation That Finds the Special Arrows*. The boats are explained in 8.8, and the weathervane in 8.6.

**Look back:** 3.1, *The Box with Four Numbers*, where Alice learns to read the four numbers of a machine.

**A postcard from the station N4** (Differential Equations): *"Dear Oliver, we do not turn a crank here. The machine runs all the time, day and night. And your two arrows still keep to their roads. Edmund & Sons, River Branch."*

**A postcard from the station C14** (Quantum Mechanics): *"Each atom can sing only certain notes. We have found the list of the notes. It is a list of eigenvalues."*

**In the Math3 Handbook:** A1, section 8.1, definitions `def:eigenvector` and `def:eigenvalue`.
:::
