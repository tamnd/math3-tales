---
title: Three Parts, Three Rooms
---

::: sofar
**The story so far.** A recipe with eight beats makes Number Eight quiet, wherever one starts. For the one start that they have tried, seven beats are enough: *t*⁷ + *t*⁶ + 2*t*⁵ + *t*⁴ + *t*³. Seven or eight, that is the question. Oliver has lost a proof and found a better one. Ninety-three strokes are left on the brake lever.
:::

On the twenty-eighth Dunmirra did the washing. She came with a basket and held out her hand.

"The dress," she said. "One can see everything on it that you've eaten since Advent."

"All but the sleeve," said Alice.

"The sleeve above all."

On the left sleeve, between a drop of soup and some machine oil, there was still something in pencil from the day of the cake: *x*² + *x* + 1. Alice had not wanted to lose it. She had written it there because the paper with the cake was the baker's, and because she liked it. It looked like a stair for somebody small.

"I'll copy it first," she said. She pulled the paper with the long recipe towards her, because it lay on top and had room at the edge. She wrote *t* now and not *x*, as that was the custom here. It was another hour before the dress went into the basket.

![Figure 1. Dunmirra wants the sleeve, and Alice needs it. On the paper in front of her is the recipe of Number Eight.](figs/1-sleeve.svg)

"*t* three times you can see from here," she told Oliver. "Each jar has at least three of it. I take it out, and then *t*⁴ + *t*³ + 2*t*² + *t* + 1 is left. And now I'm dividing that by my sleeve."

"By your sleeve," said Oliver.

"*t*² times the sleeve is *t*⁴ + *t*³ + *t*². Take it away. Then *t*² + *t* + 1 is left. And that is the sleeve again."

There was not one crumb left over.

$$\begin{gathered}t^7+t^6+2t^5+t^4+t^3\\{}=t^3\,(t^2+1)\,(t^2+t+1)\end{gathered}$$

"Three parts," said Alice. "The machine is baked out of three parts!"

## The slips under the table

"And what does one do with the parts of a recipe?" asked Dunmirra. She had sat down on the basket.

Nobody knew. But Oliver had been sweeping since yesterday, and under the table he had found the slips of the trainer from Christmas Day. That was the small machine with three dials that never got quiet. Its recipe had had two parts, *t* and *t*² + 1. He laid down slip nought and slip two, because he wanted to see what happened if one did only one of the parts.

$$\underbrace{(1,0,1)}_{\text{slip 0}}+\underbrace{(-1,0,0)}_{\text{slip 2}}=(0,0,1)$$

"The two that go round have cancelled," he said. "And the third dial stands there as if nothing had been done to it. As it was at the start!" He put his finger on it. "I've got it out. I've got only *that one* out of the machine. By adding up!"

"You've left out the *t*," said Alice slowly. "What does the *t* do? It kills the third dial. If you leave it out, the third dial's the only one that isn't killed." She looked at the long recipe with the three parts, and then she drew three squares below it. "Those are rooms. In each room there's one part that makes it quiet. *t* three times is for the first one, that's the one with the four quiet dials. And the four that never rest aren't one room at all. They're two!"

| Room | is quiet after | what goes on in it |
| --- | --- | --- |
| the first | *t*³ | gone after three beats |
| the second | *t*² + 1 | after two beats the opposite, as with a quarter turn |
| the third | *t*² + *t* + 1 | three slips in a row cancel, as with a third of a turn |

"How big are they?" asked Dunmirra. She had made doors all her life.

"The second one is two wide," said Oliver. "There slip nought and slip one are new, and slip two is slip nought upside down. The third one's the same. That's four, and four are left for the first."

## Only one room

And now they wanted to do with Number Eight what they had done under the table. To hear only the second room, one had to make the first and the third quiet. So they left out *t*² + 1 and did the two others.

$$t^3\,(t^2+t+1)=t^3+t^4+t^5$$

"Slip three plus slip four plus slip five," said Oliver. "Those we've got. It costs nothing."

"But is it still *what it was*?" asked Alice. "With the trainer it was untouched. Here it has gone round by three beats and four beats and five."

She drew the second room as a clock with one hand. Up is slip nought. At each beat the hand goes a quarter further. Slip three points to the left, slip four up, slip five to the right. Left and right cancel. What is left points up.

"As on slip nought," said Oliver. "Exactly! It has gone round and has come home again."

Now the third room. There the hand goes a third further at each beat. If one makes the first and the second quiet, then slip three plus slip five comes out, and in the third room that points somewhere, but not up.

Stop here for a moment and take a pencil. Which of the slips three, four, five and six do you have to add so that the second room is quiet and the hand in the third room points up again? And if you have that: how do you get the first room alone?

::: {.play #one-room}
![](figs/play-still.svg)

**One room alone.** Take slips until only one of the three rooms still shows something, and it must show what it showed at the start. On paper: draw a hand for each slip, a quarter further for the second room and a third further for the third, and join them up like arrows.
:::

![Figure 2. The hands of slips three to six. In the second room four in a row cancel, in the third room three in a row. So three slips open the one, and four slips open the other.](figs/2-hands.svg)

"Four in a row," said Alice. "In the second room they go once all round, and that's nothing. In the third room three go once round, and the fourth stands alone and points up. Slips three, four, five and six."

"And the first room?" asked Dunmirra.

Oliver had the slips in both hands. "The first is what's *left*," he said. "Slip nought has all three rooms in it. I take away the second, and I take away the third. Finished."

$$\begin{aligned}\text{second room}&=t^3+t^4+t^5\\\text{third room}&=t^3+t^4+t^5+t^6\\\text{first room}&=1-2t^3-2t^4-2t^5-t^6\end{aligned}$$

They worked it out for all eight dials. That made three new slips, and they looked like any others. If one laid them on top of each other, slip nought came out.

## Seven

"But that's all only the one start," said Alice. "Slip nought, the way the dials stood when we came. If somebody starts elsewhere, it could be that *t* three times isn't enough. In the long recipe it's there four times."

Oliver groaned. "So do we have to crank all the starts after all?"

Alice got up and went over to the record card. It hung on its nail by the lever, with four lines on it, and she read it as one reads a letter that has been in the house for a month. She came to the second line, and there she stayed.

*One beat forgets two directions. Six are left.*

"Which room do they lie in, the two?" she asked.

"What two?"

"The two directions that one beat forgets. Not in the second. There, two beats make the opposite of everything, so nothing gets lost. And not in the third, there it's back after three. So both are in the *first*." She was talking fast now. "And suppose somebody in the first room needed *four* beats before he was quiet. Then he'd have four slips on the way, all of them new. The room has only four directions. So it would be full of him! One long stair and nothing beside it. And if one makes one beat then, only the last step drops out. *One* direction. Not two."

It was quiet in the hall. The professor had taken off his glasses.

"But it's two," said Oliver.

"It's two. So nobody needs four beats. Three are enough for all. Seven, and not eight!"

"We measured that in the first week of December," said Dunmirra. "In the steam. And you all complained about it."

## Is she quiet now?

"Then you can write it on the card," said Oliver.

"No," said Dunmirra. "Nothing goes on the card that the dials haven't seen. That's a rule, and it's older than I am." She took the key from her belt. "Give me the slip for your first room."

So she set the eight dials to the first room alone. Each hand stood somewhere. Oliver put on his gloves and took hold, and the professor took the other handle.

One turn. Something turned over in its sleep. One turn. One turn.

Oliver let go of the handle. He listened. He looked as if he did not trust himself to say it.

"Is she quiet now?" he asked.

Alice went along the dials with the lamp, from the first to the eighth. She did it slowly, because she had said the other word two hundred times.

"Yes," she said.

There were eight dials, and they showed 0.00 eight times. For the first time all of Number Eight had come to rest by herself, and not because of a brake. One could hear the water in the wall and Gessolk's pot on the stove.

![Figure 3. Eight times 0.00. Only Euclid looks a little longer at the first dial.](figs/3-quiet.svg)

"I cranked *two hundred turns* for that," said Oliver. "And it was three. If one only knows which room."

Then Dunmirra set the third room. Three turns, and each hand was back where she had put it, to the hair. They did not try the second one. Oliver said that he believed it, and he looked at his gloves.

Eighty-seven strokes were left. Alice took the card from the nail and wrote below the four lines, in her best hand:

*The shortest recipe that ends in silence has seven beats, and not eight. It is made of t three times, of t² + 1 and of t² + t + 1.*

"What does one call such rooms?" she asked, when the ink was dry.

"**Primary components**," said the professor. "And the taking apart is called the **primary decomposition**. The word means nothing worse than this: one part of the recipe for each room, and in no room two different ones."

"And the riddle," said Oliver, "comes off the door tomorrow."

Alice blew on the card once more. "Why is *t* there three times," she asked, "and the others only once?"

Then Dunmirra got the dress.

## The mathematical secret

Two recipes $p$ and $q$ without a common factor are called **coprime**. For those there are recipes $r$ and $s$ with $r\,p+s\,q=1$; one finds them with the division of tale 5.1, read backwards. Put the machine $T$ in:

$$r(T)\,p(T)\,v+s(T)\,q(T)\,v=v$$

Suppose $p(T)\,q(T)=0$. Then $q(T)$ makes the first piece quiet, because $q\cdot p$ stands there. And $p(T)$ makes the second one quiet. So each $v$ is a sum of a piece from $\ker q(T)$ and a piece from $\ker p(T)$. If a $v$ is in both, then both pieces are nought, and so $v=0$. The space splits into two rooms, and the recipes $s\,q$ and $r\,p$ are the **projections** onto them. They open one room and make the other one quiet.

With more factors one does this again and again. This is the **primary decomposition**: for

$$m_T=p_1^{e_1}\cdots p_k^{e_k}$$

with different irreducible $p_i$, the space is the direct sum of the rooms $V_i=\ker p_i(T)^{e_i}$. Each room is kept by $T$, and in $V_i$ the shortest recipe is $p_i^{e_i}$. Each projection is a polynomial in $T$.

A small example shows how little one needs for it. The plate $A$ has the rows $4\;-2$ and $1\;1$, and the recipe $t^2-5t+6=(t-2)(t-3)$. From $(t-2)-(t-3)=1$ one reads the projections

$$\begin{aligned}3I-A&=\begin{bmatrix}-1&2\\-1&2\end{bmatrix}\\A-2I&=\begin{bmatrix}2&-2\\1&-1\end{bmatrix}\end{aligned}$$

The first one sends everything to the line of $(1,1)$, where $A$ doubles. The second one sends everything to the line of $(2,1)$, where $A$ triples. Nobody has solved an equation for an eigenvector.

## Puzzles

1. Take the plate $A$ from the example and the start $(3,2)$. Which part lies in the room of the doubling, and which in the room of the tripling? What do the dials show after ten beats?
2. The plate with the rows $1\;1$ and $0\;2$ has the recipe $(t-1)(t-2)$. Find the two projections, and the two rooms.
3. A machine has the recipe $t^3-t$. It has three rooms. In one of them everything is gone after one beat. Which slips open this room alone, untouched?

::: answers
**1.** $3I-A$ gives $(1,1)$ and $A-2I$ gives $(2,1)$, and together that is $(3,2)$. After ten beats there is $2^{10}(1,1)+3^{10}(2,1)=(119122,60073)$. **2.** $2I-A$ has the rows $1\;-1$ and $0\;0$, and its room is the first axis. $A-I$ has the rows $0\;1$ and $0\;1$, and its room is the line of $(1,1)$. **3.** $t^3-t=t(t-1)(t+1)$. Slip 0 minus slip 2, thus $1-t^2$. At the parts $t-1$ and $t+1$ this is nought, and in the room of $t$ only the 1 is left of it.
:::

## Where the story is not quite true

The drawing with the hands is prettier than the machine. In a real room for *t*² + *t* + 1 the three slips need not stand at equal distances, and they need not be equally long. That depends on the ruler. But that three in a row cancel is true with any ruler, and nothing else was used.

And one must know the factors. Alice had one of them on her sleeve. For whole numbers in the spoons there are good methods, but if the spoons are only known roughly, then two factors that lie close together cannot be told apart, and the rooms run into each other.

## On the landing

The dress hung over the stove. The sleeve was clean. Alice wore a jacket of Dunmirra's in which there would have been room for two.

::: verse
| Three people talk all at one time,
| and you hear only din.
| Add what they said at beat three, four and five,
| and one voice alone will come in.

| It isn't by listening harder,
| it isn't by shutting a door.
| You let all the others say Yes and then No,
| till nobody hears them any more.
:::

"I'd like that for breakfast," said Oliver.

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**Who was it? · The world champion**

The first primary pieces come from a man whom most people know for something else. Emanuel Lasker became world champion in chess in 1894 and stayed it for twenty-seven years. In between he was a mathematician too. He wrote his thesis in Erlangen in 1900, advised by Max Noether. In 1905 he showed that certain systems of polynomials can be taken apart into primary pieces, much as a number can be taken apart into powers of primes. He played little chess in those years. Sixteen years later Emmy Noether built a whole theory on it. In 1933 Lasker had to flee from Germany because he was Jewish.

*Source: "Emanuel Lasker", MacTutor History of Mathematics Archive, University of St Andrews.*
:::

::: card
**At work today · One voice out of many**

At the start of the 1950s the pilots' voices came out of one loudspeaker in the control tower, all at the same time. The controllers had to pick out the right one. In 1953 Colin Cherry examined how people do this, and he called it the "cocktail party problem". He played two messages of the same speaker at once. That is "a babel", he wrote, "but nevertheless the messages may be separated". His listeners could do it, though with difficulty. Forty years later people still asked how a machine could do it. Our rooms are the friendly case: there one knows the recipe for each voice.

*Source: Barry Arons, "A Review of The Cocktail Party Effect", MIT Media Lab.*
:::

::: links
**Next tale:** 5.6, *Each Factor Only Once*, about the question that Alice asks at the end.

**Look back:** 5.1, *Dividing a Recipe*, where the sleeve gets its writing, and 2.6, *A Row of Halls*, for the second line of the card.

**A postcard from the station C6** (Signal Processing): *"Dear Alice, we too can take one voice out of a choir. On Sunday we took out the one that sang flat. It was the conductor. Edmund & Sons, Single Voice Branch."*

**In the Math3 Handbook:** A2, section 5.5, lemma `lem:minp-coprime-kernels`, theorem `thm:minp-primary-decomposition`, examples `ex:minp-primary-2x2` and `ex:minp-primary-r4`, algorithm `alg:minp-primary-projections`.
:::
