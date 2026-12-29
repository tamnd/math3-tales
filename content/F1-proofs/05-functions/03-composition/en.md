---
title: First the Coat, Then the Number
---

::: sofar
**The story so far.** On Saturday the season begins, and 312 coats must find their owners. Fovenna, who kept the cloakroom for forty-one years, has retired and has taken her system along. On Tuesday Oliver and Alice found a slip of paper in every pocket that they put their hands into. On each slip is a letter, then left or right, and then a number. *C right 5. K left 11.* And in the dark hall behind the curtain a seat folded up all by itself.
:::

The seat had been Euclid. He had slept on it, he had got up, and so it had folded.

It was the fifth seat to the right of the aisle, in the third row. On its back was a small brass plate, and on the plate was *C 5*. When Alice held up the slip next to it on Wednesday morning, she did not have to say anything.

"They aren't hooks," said Oliver. "They're *seats*."

The hall has thirteen rows, from A to M. In the middle goes the aisle, and on each side of it there are twelve seats, and one counts from the aisle outwards. Whoever has been going to the opera for years has the same seat for years. Fovenna had put the seat into each pocket. A coat could go to Loxenn, or to the moon, and one would still know where its owner sits.

![Figure 1. Wednesday morning in the hall. Euclid shows them C right 5.](figs/1-hall.svg)

"Then we're finished!" said Oliver. "The people come and say their seat."

"And on which hook does the seat hang?" asked Alice.

## The line on the wall

Rail C had to be for row C, that much they found out alone. There are thirteen rails and thirteen rows. But on a rail there is no left and no right, only the numbers from 1 to 24.

They looked for half the morning. They looked under the counter and in the lamp, and in the end they found it where one looks last, because one has it before one's eyes all day. It was on the wall next to rail A. The painters had gone over it in June with yellow paint, and it had come through again. It was written in pencil, in small upright letters.

*Twice. On the left, one less.*

"Is that all?" said Oliver.

"She did say that it was simple," said the professor. He had to go to the stage then, because the singer wanted to know whether one can faint on a high C.

They shared the work. Alice took the coats of the left side, 156 of them, and Oliver took those of the right side. For the right side the rule was short: twice. C right 5 goes to hook C10. Alice had more to do. She took the first slip, *K left 11*. On the left, one less, that is 10. Twice, that is 20. She hung the coat on K20, and it hung there very nicely.

She was quick. After an hour she had hung up all but thirteen of her coats. These thirteen lay on the counter. They all belonged to seat 1 on the left, one from each row, and something was the matter with them. One less than 1 is 0, and twice 0 is 0. She had been along all the rails with the lantern, but there was no hook 0. "Perhaps they painted over it," she said.

Then Oliver came with his half. He wanted to hang *K right 10* on hook K20. There was a coat there already. On K18 there was a coat too, and on K16. He went from rail to rail with a hundred and fifty-five coats on a trolley, and on each rail only one of his hooks was free, the very last one.

"You're on my hooks," said Oliver.

"I did what it says!" said Alice. "Everything that it says!"

And she had. Look at the line on the wall once more, and at what she did with seat 11, and with seat 1. She left nothing out and she put nothing in. What went wrong?

## Snow and a brush

While they were standing there, there was a crash behind the stage.

The snow at the opera is made of flour. There is a flat tray of it by the stage door, for the third act, and next to it, across the way, there is a round brush as high as a cat, which turns when one pulls a cord. The actors hold their shoes against it before they go home. The second violin was just pulling the cord. And Euclid had seen a mouse.

He shot through under the brush, he jumped, and he landed in the tray. When he came out at the other end, he was white. He was a white cat with two green eyes, and he looked as if somebody had said something unkind to him. He went straight across the counter, over the thirteen coats, and on each of them he left four white paws.

"But he's been under the brush!" cried the second violin. "I saw it myself! That's what it's *for!*"

"Yes," said Oliver. "Before."

He stood quite still. Then he picked up the cat, carried him at arm's length round to the other side, and let him run back. Now the tray came first and the brush after it. It was the same tray and the same brush. Euclid ran through, and he came out black, with a parting down the middle.

![Figure 2. The same cat, the same flour and the same brush, twice.](figs/2-euclid.svg)

"He did both, each time," said Oliver slowly. "First the flour and then the brush: black. First the brush and then the flour: white. Nothing is left out. It's only the other way round." He turned to the wall. "What does it say *first?*"

"Twice," read Alice. And after a moment, very quietly: "Oh."

First twice, then one less. K left 11 is 22 and then 21. And left 1 is 2 and then 1. There had never been a hook 0. There was hook 1, the first on each rail, and she had been looking past it with the lantern the whole time.

"How many of them are wrong now?" asked Oliver.

She did not want to work it out, but it worked itself out. Doubled and then one less, or one less and then doubled: that made one hook's difference, for each of them. "All of them," said Alice. "All hundred and fifty-six. And each of them only by one."

![Figure 3. The rule of the wall, and what Alice made of it.](figs/3-orders.svg)

It took until the evening. The hooks on a rail have two sides, and now one could see why. The odd hooks look to the left and the even ones to the right, and where two people sit side by side with only the aisle between them, their coats hang back to back, on 1 and 2. The paw prints came out of twelve of the coats. On the thirteenth they are still there today, if one knows where to look.

## The mathematical secret

If the result of one function is what a second one begins with, one can do them one after the other. For $f\colon A\to B$ and $g\colon B\to C$ the **composition** is the function

$$g\circ f\colon A\to C,\qquad (g\circ f)(a)=g(f(a)).$$

One says "$g$ after $f$". The $f$ is on the right, and still it comes first, because it is nearest to the $a$. "Then it's written the wrong way round," said Oliver, when the professor put it on the back of a poster. "Yes," said the professor. "One gets used to it. Not quite, but nearly."

With coats: let $s$ take each coat to the seat on its slip, and let $h$ take each seat to its hook. Then $h\circ s$ takes each coat to its hook. First the coat, then the number. The other way round there is nothing at all, for $s$ wants a coat, and $h$ would hand it a hook.

With numbers both ways often exist, and they need not agree. Let $d(k)=2k$ and $m(k)=k-1$. On the wall it says $m\circ d$. Alice did $d\circ m$:

| Seat $k$ on the left | 1 | 2 | 6 | 12 |
| --- | --- | --- | --- | --- |
| first twice, then one less: $2k-1$ | 1 | 3 | 11 | 23 |
| first one less, then twice: $2(k-1)$ | 0 | 2 | 10 | 22 |

So in general $g\circ f\neq f\circ g$. What does not matter is the brackets. With three steps,

$$h\circ(g\circ f)=(h\circ g)\circ f,$$

for both sides give $h(g(f(a)))$. Euclid can rest before the last station or after the first one. He only must not take them in another order.

And there is one step that one can put in anywhere without anybody noticing: doing nothing. It is called the **identity**, $\operatorname{id}(a)=a$, and $f\circ\operatorname{id}_A=f=\operatorname{id}_B\circ f$. Oliver had it the whole time. On the right side one doubles, and then comes the step for which there is nothing written on the wall.

::: {.play #two-machines}
![](figs/play-still.svg)

**One machine after the other.** A number goes in on the left. You put the machines in a row, and at the end the number must be the one that the director wants. There are four wishes, and one of them cannot be granted. On paper, write each machine on a slip, and change the order of the slips until it comes out right.
:::

## Try it at home: the folded sheet

You need a sheet of paper, a pair of scissors and a pencil. Do these two things: *fold the sheet in half* and *cut off one corner* (not one on the fold). First do it in this order, and unfold the sheet. Then take a new sheet and do it in the other order. How many corners are missing now? Then look for two things in the kitchen which one can do in either order, and nobody can taste it.

## Puzzles

1. Let $f(x)=x+3$ and $g(x)=2x$. What are $(g\circ f)(4)$ and $(f\circ g)(4)$? What are $g\circ f$ and $f\circ g$ as formulas?
2. Somebody writes $(x+1)^2=x^2+1$. Which two steps have they exchanged? Try it with $x=3$. Is there a number for which it is right by accident?
3. In a family there is the function *mother of*. What is *mother of* after *mother of*? And is *mother of* after *father of* the same as *father of* after *mother of*?

::: answers
**1.** $14$ and $11$. $(g\circ f)(x)=2(x+3)=2x+6$, and $(f\circ g)(x)=2x+3$. **2.** On the left one first adds 1 and then squares, on the right it is the other way round. For $x=3$ this gives $16$ and $10$. It is right only for $x=0$, where both give 1. **3.** The mother of the mother is one grandmother. The mother of the father is the other grandmother, and the father of the mother is a grandfather. So the two are not the same.
:::

## Where the story is not quite true

Not all steps are as touchy as the flour and the brush. Whether you first double and then multiply by three, or the other way round, you get the same. One has to look each time. And a real cat would have gone round the tray, and the brush, and the second violin.

## On the landing

At ten in the evening the rails looked like a rail should look: a coat on each hook, row after row, on both sides. Oliver walked along with the lantern and counted. Rail A, rail B, and so on, and at the very back rail M.

::: verse
| First into the flour, then under the brush:
| he's black as before, and there's no need to rush.
| But first through the brush and then into the flour:
| you'll be cleaning your trousers for more than an hour.
:::

"Finished?" asked the director from the door.

"Almost," said Oliver.

There was one hook without a coat. It was M24, right at the end, in the corner. That would have been no trouble at all, for there was also a coat without a hook. It lay on the counter, all alone. It was small and brown, and one of its pockets had been mended with a different thread.

"Then hang it there," said the director, "and good night."

"But there's no slip in it," said Alice.

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**In their own words · Like a garden hose**

On 11 October 1964 Doug McIlroy of Bell Labs in America wrote down on one page what mattered most. The first point was: "We should have some ways of connecting programs like garden hose". Whoever needs another step should be able to screw in another piece. Some years later the system Unix got its pipes, and they do just that: what comes out of one program runs straight into the next. Dennis Ritchie, one of the two who began Unix, kept the page on the wall of his office, held by a magnet. McIlroy, he says, came very near to using his power as a manager to get the pipes.

*Source: Dennis Ritchie, "Prophetic Petroglyphs", Bell Labs.*
:::

::: card
**How it happened · The arrow is young**

Euler wrote $f(x)$ in 1734. For the arrow in $f\colon X\to Y$ people had to wait another two hundred years. According to Saunders Mac Lane it came up in topology about 1940, probably in papers or lectures of Witold Hurewicz. Before that some wrote $f(X)\subset Y$. The arrow spread fast. With it one can draw functions, one after the other, like stations on a line, and see at a glance which of them can be joined. Mac Lane says that here a way of writing led to a new idea: from the arrows came the theory of categories.

*Source: Saunders Mac Lane, Categories for the Working Mathematician, 1971, p. 29, quoted in Jeff Miller, Earliest Uses of Function Symbols.*
:::

::: links
**Next tale:** 5.4, *No Hook Shared, No Hook Empty*. Two people want something, and it sounds the same.

**Look back:** 5.1, where a coat was put back on the hill and got a second hook. There the trouble was two answers for one coat. Here it is two steps for one answer.

**A postcard from the station F6** (Category Theory): *"Dear Oliver, here we no longer ask what is inside the things. We look only at the arrows, and at which of them fit together. It is very quiet. Yesterday somebody put up an arrow that does nothing, and we were all quite moved. Edmund & Sons, Arrow Department."*

**In the Math3 Handbook:** F1, section 5.3, the definitions `def:composition` and `def:fun-identity`, the examples `ex:fun-compose-formulas` and `ex:fun-composite-machine`, and the proposition `prop:fun-comp-assoc`.
:::
