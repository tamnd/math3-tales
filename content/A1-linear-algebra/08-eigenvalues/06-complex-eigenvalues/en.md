---
title: The Arrow in the Imaginary World
---

::: sofar
**The story so far.** The barge is afloat, and the starting sail hangs on its hooks. But the second winch had one road only, and Oliver has lost his bet. The pin of the starting sail is in Alice's pocket. "Is there a machine that has no road at all?" he asked at dawn. The professor looked up at his own roof, where the weathervane has been turning since Monday, and there was no wind.
:::

The storm had been over for five days, but it had not left Professor Abel's house.

They slept until three in the afternoon, and then they went to look. Under the roof, between the chimney and the apple shelves, there was a small room that the children did not know. A round table was painted there with the sea, the coast, and the names of the winds. On it lay a brass button. Two iron rods held the button, one for east and west and one for north and south, and they ran up through the ceiling to the weathervane.

"This is my wind table," said the professor. "The wind pushes the button. The harder it blows, the farther out the button goes. Up there, the arrow points the same way. And once a minute, a clockwork pulls the button back halfway to the middle, so that the table forgets the old wind and is ready for a new one."

There was no wind. The button was nearly at the edge of the table, in the east. The clockwork ticked. The button went to the north. It ticked again, and the button went to the west.

Euclid sat beside the table and watched it as other cats watch a mouse.

![Figure 1. The professor's house on Friday afternoon. Two rods join the brass button on the wind table to the arrow on the roof. Out at sea, the guests are waiting.](figs/1-house.svg)

"It goes round," said Oliver.

"It has gone round since Sunday night. That is the last gust of the storm. It came in, and it cannot get out."

On the stairs they heard somebody small with a large voice.

"Thirty sails!" cried Sorrel, and she was in the room. "From nine harbours! They've come for the regatta, and they are lying outside the bay and will not come in, because of *that*!" She pointed at the ceiling. "On the whole coast, an arrow that goes round means whirlwind, stay out. They're too far away for my voice, and that is a thing I don't often say. The tide will bring them in until sunset. After sunset it will take them home."

It was twenty minutes to sunset.

## Nothing to find

The rods had jumped across, and they had rusted there. The east rod now pushed the button to the north, and the north rod pushed it to the west. Oliver wrote it down before anyone had asked him.

$$R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\qquad\begin{pmatrix}1\\0\end{pmatrix}\mapsto\begin{pmatrix}0\\1\end{pmatrix}\mapsto\begin{pmatrix}-1\\0\end{pmatrix}\mapsto\begin{pmatrix}0\\-1\end{pmatrix}\mapsto\begin{pmatrix}1\\0\end{pmatrix}$$

"Look for what does not turn," he said. "That has helped us all week."

"But everything turns," said Alice. "It's a quarter of a circle, for every arrow there is. You can see it without a sum." She did the sum all the same.

$$\det(R-\lambda I)=\lambda^2+1=0\qquad\lambda^2=-1$$

"A number times itself is never less than zero. So there's no number, and no drawer, and no road. That was your question this morning, Oliver, and here's the answer. There are machines that have none, and this is one of them. There is nothing to find."

She was right about a good deal of this. And because she had won on Thursday, she stopped there.

"Then we'll do it without numbers," she said. She took the button between two fingers, pushed it into the middle of the table, and let go. The clockwork ticked. The button stayed where it was.

"The middle does not turn," said Alice.

Sorrel ran to the window and drew a deep breath, to shout the news over the town. At that moment Euclid put out one black paw and touched the button. It moved by the width of a thumb. *Tick.* It was in the north. *Tick.* It was in the west. On the roof the arrow began to go round again.

"It will do that for every breath of wind and for every fly," said the professor. "It forgets nothing. A table must be able to forget."

## Twice

Oliver had not looked at Alice, nor at the cat. He was looking at the button.

He had learned on Thursday night that an equation can say more than there is. So perhaps, he thought, it could also say less. He held up two fingers and counted along: east, *tick*, *tick*, west. North, *tick*, *tick*, south.

"I don't know what it does in one tick," he said slowly. "But I know what it does in *two*. It turns every arrow straight round. That's a road! It's every road. In two ticks it has a whole wall, and the number is minus one."

$$R^2=\begin{pmatrix}-1&0\\0&-1\end{pmatrix}=-I$$

![Figure 2. One tick is a quarter turn, and no arrow keeps its road. Two ticks turn every arrow straight round, and that is the number −1.](figs/2-twice.svg)

"Two ticks, yes," said Alice. "But we asked for one."

"One is half of it. If two ticks are the number minus one, then one tick is some number that you must take *twice* to get minus one."

"There is no such number."

"There isn't one on a ruler," said Oliver. "But the button isn't on a ruler. It's on a table!"

It became quiet under the roof. Alice looked at the button in the east, where the number 1 would be. She looked at the west, where minus one would be. You could get from the one to the other in two equal steps, if you did not walk through the middle but went round.

"It is standing beside the ruler," she said. "Your number. A quarter turn away from the one."

"Has it got a name?" asked Oliver.

"It is called $i$," said the professor. "For a long time people thought it was not a real number, and so they called it *imaginary*. I have always felt a little sorry for it. It does one thing only, and it does it better than any other number."

$$i\cdot i=-1$$

## A road that no shoe can walk

"If it's a number," said Alice, "then it must have a drawer." This was her way to say that she had been wrong, and Oliver knew it. She took the pencil and did what they had done all week. She took $i$ away from the slope.

$$R-iI=\begin{pmatrix}-i&-1\\1&-i\end{pmatrix}\qquad\text{so}\qquad y=-ix$$

"One foot east," she read, "and minus $i$ feet north." She put her finger on the table and did not know where to go with it. "Where is that?"

"Not on my table," said the professor.

"But is it right?" asked Sorrel, who had begun to count the minutes.

They sent the arrow through the machine, by hand, as they would have done with any other.

$$\begin{pmatrix}0&-1\\1&0\end{pmatrix}\begin{pmatrix}1\\-i\end{pmatrix}=\begin{pmatrix}i\\1\end{pmatrix}=i\begin{pmatrix}1\\-i\end{pmatrix}$$

It came out on its own road, and it was $i$ times as long. For $-i$ there was a second one, $(1,i)$. The machine without roads had two of them. No shoe would ever walk on them, but they were there, and the sum came out.

"And what do they tell us?" cried Sorrel. "It is ten minutes to sunset!"

Alice looked at the number. On Thursday, a hundred turns of the great winch had eaten up nearly two thirds of all that was crooked, because the number of the crooked part was a little less than one.

"How large is it?" she asked. "How far is $i$ from the middle?"

"One step," said Oliver. "Just like one."

"Then that's why! After a hundred ticks it's still one step. It doesn't grow, and it doesn't die. That is why the storm is still here." She put down the pencil. "We don't have to stop the button. We must only make the number *smaller*."

## Two screws

At the side of the table there were two brass screws. The professor had not touched them for years.

The first screw set how much each rod passed on *straight*, to its own side. The storm had turned it to 0. The second one set how much the rods passed on *across*. It stood at 1 and it was full of rust. With both hands and his whole weight, Oliver got it down to 0.6, and there it stuck for good.

"Now open the straight one, as far as it goes!" said Sorrel. "Each rod must do its own work again. That's how you get order on a pier."

It sounded so sensible that they did it. They turned the straight screw to 0.8. The button left the edge, and it no longer jumped by a quarter circle but by much less, and it went round, and round, and it was still exactly as far from the middle as before.

"Eight tenths straight and six tenths across," said Alice. "The number is $0.8+0.6i$. So it is eight steps east, and six steps north, and then from there back to the middle..."

"Ten," groaned Oliver. "Three, four, five. It's *one* again!"

"More of the good thing," said Sorrel, "and it does not get better?"

The clockwork ticked. Through the window they could see that the sun was sitting on the edge of the sea. In five minutes it would be gone.

Five minutes are five ticks. The button is at the edge of the table, at one step from the middle, and the arrow on the roof lets go when the button is less than a tenth of a step from the middle. Set the screws yourself.

::: {.play #storm-dial}
![](figs/play-still.svg)

**The last gust.** Set the two screws, and let the clockwork tick. After five ticks, the button must lie inside the small ring. The rusty screw does not go below 0.6. On paper: with $a$ straight and $b$ across, each tick takes the button from $(x,y)$ to $(ax-by,\ bx+ay)$. Start at $(1,0)$.
:::

"Close it," said Oliver. "The straight one. All the way."

"But then *nothing* goes where it should!" cried Sorrel.

"It doesn't have to go where it should. It only has to go home."

They shut the straight screw. *Tick.* The button jumped to the north, but it landed at six tenths. *Tick.* It was in the west, and nearer. It still went round by a quarter each time, like a dog that turns before it lies down.

$$1\longmapsto0.6\longmapsto0.36\longmapsto0.216\longmapsto0.1296\longmapsto0.07776$$

At the fifth tick, it lay down.

On the roof, the arrow stood still for the first time since Sunday. Then they heard a sound that none of them knew. It came from the sea, and it was small at first. Thirty ships were ringing their bells, and they were coming in.

The professor wrote his sentence into the notebook that lay nearest, and it was Alice's:

> *A machine that keeps no road still has its numbers. Ask how large they are, and you know how it ends.*

## The mathematical secret

The number $i$ has the square $-1$. A number like $a+bi$ is called a **complex number**. You can draw it as the point $(a,b)$ on a table: the ordinary numbers lie on the line from west to east, and $i$ stands one step to the north. Its **size** is the distance from the middle:

$$|a+bi|=\sqrt{a^2+b^2}$$

If you multiply by $a+bi$, you turn by its angle and you stretch by its size. That is what the wind table does. The machine with $a$ straight and $b$ across has the eigenvalues $a+bi$ and $a-bi$, and the size of these numbers decides what happens to a gust.

$$\begin{pmatrix}a&-b\\b&a\end{pmatrix}\qquad(\lambda-a)^2+b^2=0\qquad\lambda=a\pm bi$$

| Straight | Across | Number | Size | One tick turns by | The gust |
| --- | --- | --- | --- | --- | --- |
| 0 | 1 | $i$ | 1 | 90° | goes round for ever |
| 0.8 | 0.6 | $0.8+0.6i$ | 1 | about 37° | goes round for ever |
| 0.9 | 0.6 | $0.9+0.6i$ | about 1.08 | about 34° | grows |
| 0 | 0.6 | $0.6i$ | 0.6 | 90° | dies |

![Figure 3. The same gust with three settings of the screws. A size of less than 1 brings the button home, the size 1 keeps it on a circle, and a size of more than 1 drives it out.](figs/3-three-fates.svg)

If all the entries of a machine are real numbers, its complex eigenvalues come in pairs, $a+bi$ and $a-bi$, like an arrow and its reflection in still water. Each flat machine without a real road is a wind table that somebody has drawn on a crooked map: on the right map it turns and stretches, and does nothing else.

Now Oliver's question has two answers. Among the ordinary arrows, there are machines that keep no road. But if we allow $i$, the equation of a machine with $n$ rows always has $n$ roots, if we count each root as often as it is called. So every machine has at least one road. This rests on a famous theorem, the fundamental theorem of algebra, and the station N5 is the best place to see why it is true.

There is one more surprise. In space, a machine with three rows and real entries always keeps a real road, because its complex roots come in pairs, and three is an odd number. When you turn a ball in your hands, however you do it, there is a line through the ball that ends up where it began.

## Puzzles

1. The professor's button starts in the east, with the screws at 0 and 1. Where is it after 99 ticks?
2. The machine $\begin{pmatrix}3&-2\\4&-1\end{pmatrix}$ has no real road. Find its two numbers and their size. What happens to a gust? And what happens if somebody makes each entry 0.42 times as large?
3. The rusty screw stands at 0.6. For which settings of the straight screw does a gust die in the end, even if it takes all night?
4. A flat machine has real entries, and its determinant is less than zero. Alice says at once: "This one keeps two roads." How does she know?

::: answers
**1.** Four ticks are a full circle, and $99=4\cdot24+3$. So it is three quarter turns away from the east, and that is the south. **2.** The slope adds up to 2 and the determinant is 5, so $\lambda^2-2\lambda+5=0$ and $\lambda=1\pm2i$. The size is $\sqrt5$, about 2.24, so the gust grows. With 0.42 the size is about 0.94, and the gust dies slowly, on a spiral. **3.** For all settings below 0.8, since $a^2+0.36$ must be less than 1. **4.** The determinant is the product of the two numbers. A pair $a+bi$, $a-bi$ has the product $a^2+b^2$, which is never less than zero. So both numbers are real. One is positive and one is negative, so they are different, and different numbers bring different roads.
:::

## Where the story is not quite true

There were wind tables with rods that ran up to the roof, but no clockwork ever kept a storm in a house for five days. Friction would have stopped the button by Monday morning. The rescue also has a price. With the screws at 0 and 0.6, the table stands still when there is no wind, but in a steady wind its button comes to rest about 31 degrees beside the truth. Somebody must still take the rust off the rods. And the bells: thirty crews would look twice at an arrow before they trusted it.

## On the landing

Tonight the landing was the roof. They sat on the ridge, one on each side of the arrow, and watched the lamps of the guests come in. It was not allowed, and the professor had carried up the cushions himself.

"I said that there was nothing to find," said Alice.

"There was nothing on the table," said Oliver. "You were right about the table."

He was in a good mood again. He took out his notebook and wrote under the sentence with the two crossed-out words:

::: verse
| Round and round on the ridge of the roof,
| and never a road for me.
| Turn me twice, and I look straight back:
| so what can the one turn be?
:::

Alice was looking for the red boat. In the last light she found it, and she wrote down four and an eighth squares east, and one and seven eighths north. Yesterday it had moved by a quarter of a square to the west, and today by an eighth. By now she could have written it down before she looked. She was on the point of saying so.

"Does Edmund have a fence?" asked Oliver.

"Round the rabbits, yes. Why?"

"Because it's lying down."

She turned round. On the other side of the hill, where the farm was, the grass was moving. It was moving everywhere, and there was still no wind. And up the road came Edmund, who never ran. He was running, he had no hat on, and he was holding a notebook over his head.

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**How it happened · The man who measured Denmark**

Caspar Wessel was born in Vestby in Norway in 1745, as the sixth of fourteen children. He became a surveyor, and by 1796 he had finished the net of triangles for the first really accurate map of Denmark. A person who draws maps thinks of a direction and a distance as one thing. In 1797 a paper of his was read to the Danish academy in Copenhagen. In it, such arrows were added and multiplied, and the number whose square is minus one had a place on the paper, at a right angle to the one. It was printed in 1799, and hardly anybody noticed. Argand found the same idea in 1806, and Gauss wrote about it in 1831. Wessel's paper was discovered again in 1895. He had been made a knight in 1815, for the maps.

*Source: MacTutor, "Caspar Wessel".*
:::

::: card
**Go and see · The wind on the wall**

In the King's Gallery of Kensington Palace in London, above the fireplace, hangs a dial from the year 1694. In its middle is a map of the north-west of Europe, and over the map moves a pointer. Chains and pulleys joined it to a vane on the roof. Robert Morden made it for King William III. From his gallery, the king could see how the wind stood, and so where his navy was likely to be heading and when the post would come. A visitor wrote in 2013 that the pointer had been taken off the vane for safety. So for the time being it does what the professor's table could not do, and stands still.

*Source: Historic Royal Palaces, guide to the King's State Apartments, 2018; Discovering Clocks, "Kensington Palace Part II", 2013.*
:::

::: links
**Next tale:** 8.7, *Edmund's Rabbits*. The fence is down, and Edmund has ordered too few cabbages.

**Look back:** 8.1, *The Arrow That Would Not Turn*, where the arrow on the roof begins to turn, and 8.4, *The Machine Becomes Simple*, where a number just below one works for a hundred turns.

**A postcard from the station S23** (The Harbour Compass): *"Dear Oliver, we teach your number here, two years before the winches. You have met it from the hard side. Come and turn it by hand. Edmund & Sons, Compass Branch."*

**A postcard from the station N5** (The Plane of Turning Numbers): *"Dear Alice, on our plane every equation has all its roots, and we can prove it in one afternoon. Bring no ruler. Edmund & Sons, Quarter Turn Branch."*

**In the Math3 Handbook:** A1, section 8.6, theorem `thm:trace-det-eigenvalues` and propositions `prop:eig-conjugate` and `prop:eig-real-form`.
:::
