---
title: One Switch at a Time
form: 2
quote: "For two seconds it was my turn. I am a quick man."
by: "The captain of Boat 7, in the complaints book"
---

Last Monday alone filled six pages of the complaints book at the ferry landing. All six were about three lamps, and the three lamps had been made by Nolbren.

They stand in a row on the roof of the arcade, where every ferry can see them. Eight boats go from the landing, and they have the numbers $0$ to $7$. They leave in this order, and after Boat 7 it is the turn of Boat 0 again. The lamps say whose turn it is. Each of them is dark or lit, and each has its own switch. We write $0$ for a dark lamp and $1$ for a lit one, so $011$ means: the left lamp is dark, the other two are lit. The first lamp can show two things, and so can the second and the third. That makes $2\cdot2\cdot2=8$ pictures, one for each boat.

![Figure 1. Nolbren at his three switches. The lamps show 011, and this is the picture of Boat 3.](figs/01-en.svg)

Nolbren had given the pictures to the boats in the order in which one counts with the digits $0$ and $1$.

| Boat | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Picture | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
| Switches to turn for the next boat | 1 | 2 | 1 | 3 | 1 | 2 | 1 | 3 |

On Monday Boat 3 had just left. To call Boat 4, Nolbren had to go from $011$ to $100$, and there all three lamps change. But he works the switches with one hand, because the other holds the ladder. So he turned the left switch, then the middle one, then the right one, and on the way the lamps showed two more pictures. They were $111$ and $101$. The captains of Boat 7 and Boat 5 had been waiting for this all morning.

![Figure 2. The way from Boat 3 to Boat 4. Between them the lamps call Boat 7 and Boat 5.](figs/02-en.svg)

Nobody was hurt, but three ferries met in the mouth of the harbour, which has room for one, and a bucket was lost.

::: {.verse}
**Boat Four Is Next**

| Boat Four was next. The lamps said so,
| But not before they chattered:
| "It's Seven's turn! No, Five may go!"
| And hull on hull they clattered.
|
| Said Seven, "I was called to sea."
| Said Five, "And so was I."
| Said Four, "If all the lamps agree,
| My boots may yet stay dry."
:::

"I need another order of the pictures," said Nolbren. "Which boat gets which one is all the same to me." His wishes were these. Each of the eight pictures comes exactly once. From each picture to the next, only one switch is turned. And from the last picture, one switch must lead back to the first, because after the eighth boat everything begins again.

Perhaps you would like to try before they do. Lay three coins in a row, heads for a lit lamp and tails for a dark one, and write down each picture that you have had.

## Seven steps that are right

Oliver took three coins and turned one at a time, always so that a picture came that he had not seen before. His list was

$$000,\ 001,\ 011,\ 010,\ 110,\ 100,\ 101,\ 111.$$

All eight pictures are there, none comes twice, and each step turns one coin. Then he wanted to go back to the start. From $111$ to $000$ three coins must be turned, and the three ferries would meet again, only at another time of the day.

![Figure 3. Oliver's list as a ring. Seven steps turn one switch. The step from the last picture to the first one turns three.](figs/03-en.svg)

With three coins one can go on trying, and after a while one finds an order that closes. But on the workbench lay another order, from the harbour office. They wanted the same thing for ten lamps. Ten lamps have $1{,}024$ pictures, and whoever makes a mistake at the thousandth can begin again. Something had to be found that does not depend on luck.

When a task comes in sizes, there is a good question to ask: does the large one contain a smaller one of the same kind?

## The board with a hinge

One lamp is no trouble. Its list is $0,1$, and one switch leads on and back again.

Now two lamps. Nolbren took a board that can be folded like a book, with the hinge across the middle. On the upper half he painted the list for one lamp in wet paint, one picture under the other: dark, lit. Then he folded the board and opened it. The paint had printed itself on the lower half, and the print was upside down: lit, dark. Now he painted a new lamp to the left of each line, dark above the hinge and lit below it. He read from top to bottom: $00$, $01$, $11$, $10$.

To talk about the switches, Alice gave them letters. The switch of the lamp at the right is $a$, the next one to the left is $b$, and each new lamp at the left gets the next letter. So the way through the new list is: turn $a$, then $b$, then $a$, and $b$ once more to come back to the start.

![Figure 4. From one lamp to two. The list is painted above the hinge, the fold prints it backwards below, and the new lamp at the left is dark above and lit below. The letter between two lines names the switch that is turned there.](figs/04-en.svg)

He washed the brush and did the same again. Above the hinge came the finished list for two lamps, below the hinge its print, and at the left a new lamp, dark above and lit below.

$$000,\ 001,\ 011,\ 010\mid110,\ 111,\ 101,\ 100$$

![Figure 5. From two lamps to three. The letter between two lines names the switch that is turned there.](figs/05-en.svg)

Is this list right? Alice checked it in the way in which one checks a piece of furniture, at the joints. The new lamp now has the letter $c$.

| Where | What is turned | Why |
|---|---|---|
| Above the hinge | one old switch | $c$ stays dark, and the list for two lamps is right already |
| Below the hinge | one old switch | $c$ stays lit. A step that turns one switch forwards also turns one switch backwards |
| Across the hinge | only $c$ | The two lines beside the hinge are prints of each other |
| From the last line to the first | only $c$ | The last line is the print of the first |

And nothing is missing or twice. Each picture of the two old lamps stands once above the hinge and once below. Above it has $c$ dark and below it has $c$ lit, so the two are different, and together these are all $2\cdot4=8$ pictures.

Boat 3 now has $010$ and Boat 4 has $110$, and between them only one switch is turned. Such a list is called a **Gray code**.

## Ten lamps without a look at the list

Does Alice's check hold only for three lamps? Read it again and say "the old lamps" in each place where it says "two lamps". Every line stays true. She used only that the list for the old lamps is right. So whoever has a right list for three lamps gets a right list for four with the same brush and the same hinge, and then one for five, and so on.

![Figure 6. The list for four lamps, read from left to right. Each column is one picture, and below it stands the switch for the next step.](figs/06-en.svg)

| Lamps | 1 | 2 | 3 | 4 | ... | 10 |
|---|---:|---:|---:|---:|---|---:|
| Lines of the list | 2 | 4 | 8 | 16 | ... | 1,024 |

Each fold doubles the number of lines, and after nine folds the board for the harbour office has $1{,}024$ of them. Nobody has to go through these lines to know that they are right. The list for one lamp is right, and a right list always gives the next right list. A proof of this form, with a first case and a step that leads from each case to the next, is called **induction**. Here it does a second job. The step of the proof is also an instruction for the workshop: paint, fold, add a lamp.

Look at the letters in Figure 6. The $a$ stands at every second place, and the $d$ comes only twice. The switch of the newest lamp is turned only at the hinge and at the end, and between these two places the old list runs once forwards and once backwards.

Gray codes are also good for a wheel that has to report how far it has been turned. Paint the pictures on eight sectors, with one ring for each lamp: the inner ring for $c$, the middle one for $b$, the outer one for $a$. Beside the wheel stands an arm that does not turn. It has a feeler on each ring, and where the feeler touches colour, its lamp is lit. If the wheel stops with the arm exactly between two sectors, only one ring is in doubt. So the lamps show the one picture or the other, but never a third one.

![Figure 7. The list for three lamps on a wheel, read from the inside outwards. The arm stands between 001 and 011, and only the middle ring is in doubt.](figs/07-en.svg)

## Two switches at each step

Nolbren has two hands when he leaves the ladder. Could he turn exactly two switches at each step and still see all eight pictures? Oliver tried it from $000$ and always came back to the same few. This alone proves nothing, so they looked at what a step can do to the number of lit lamps.

| The two lamps before the step | After it | The number of lit lamps |
|---|---|---|
| both dark | both lit | goes up by $2$ |
| one dark, one lit | one lit, one dark | stays the same |
| both lit | both dark | goes down by $2$ |

There is no fourth case, and in all three an even number stays even. From $000$, with $0$ lit lamps, only the pictures with $0$ or $2$ lit lamps can come, and these are $000$, $011$, $101$ and $110$. The other four never come.

![Figure 8. With two switches at each step, the upper four pictures are reached from 000. The lower four have an odd number of lit lamps and are never reached.](figs/08-en.svg)

So the board with the hinge serves for one switch at each step, and for two switches there is no such list at all. On the next Monday the complaints book stayed shut. Captain Seven, they say, was a little sad about it.

## The road so far

![Figure 9. From one lamp to a list of any length.](figs/09-en.svg)

::: {.verse}
**The Board with a Hinge**

| One lamp alone is dark, then bright,
| And anyone can see that's right.
| Then paint it wet and fold the wood:
| The print runs back, and back is good.
| Above the fold the new lamp's dark,
| Below the fold it is a spark.
| Each joint has just one switch to turn,
| The last one too, for the return.
| And fold by fold the list will grow,
| And all is right from top to toe.
:::

Here the workshop knew exactly what the next step had to be. Often one knows much less. Nolbren then has a simple habit: of all the pieces that fit, he takes the largest. Does that always lead to an end, and to a good one?

## The mathematical secret

> **The list $L_n$ for $n$ lamps.** $L_1$ is $0,1$. To get $L_{n+1}$, write $L_n$ with a $0$ in front of each word, and after it $L_n$ backwards with a $1$ in front of each word.
>
> **Claim.** For each $n\ge1$ the list $L_n$ contains each of the $2^n$ words of $n$ digits exactly once. Two neighbours in the list differ in exactly one place, and so do the last word and the first word.
>
> **Base.** $L_1=0,1$ has these properties.
>
> **Step.** Suppose that $L_n$ has them. Inside each half of $L_{n+1}$ the first digit stays, and the rest changes in one place. At the middle and from the end to the start the rest stays, and only the first digit changes. Each word of $n$ digits comes once with $0$ and once with $1$ in front of it.
>
> **Two switches.** If exactly two digits change at each step, the number of ones stays even or stays odd.

How to read the signs: a word is a row of digits $0$ and $1$, and it is the same as a picture of the lamps. The letter $n$ is the number of lamps. The number $2^n$ is the product of $n$ twos, so $2^3=8$ and $2^{10}=1024$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| One switch at each step | Three ferries in the mouth of the harbour | No wrong picture appears on the way |
| The large task contains the small one | The board with a hinge | Build a list for one more lamp |
| Check the joints | The two lines beside the hinge | Prove that the new list is right |
| Induction | Paint, fold, add a lamp | Be sure of lists that nobody can read through |
| Gray code | The wheel with three rings | Number the positions of a wheel |
| Even stays even | The four pictures that never come | See when another rule allows no list |

## Think about it

1. In the list for three lamps, which boat gets the picture $101$, if Boat 0 gets $000$?
2. In the list for four lamps, how often is the switch $d$ of the newest lamp turned in one full round, and where?
3. Oliver wants to go through all eight pictures, start at $000$, end at $111$, and turn one switch at each step. He does not want to come back. Is this possible?

::: {.answers}
**Answers.** 1. Boat 6. The list is $000$, $001$, $011$, $010$, $110$, $111$, $101$, $100$, and the numbers begin with $0$. 2. Twice: once at the hinge, from line 8 to line 9, and once from the last line back to the first. 3. Yes. His own list in the story does it: seven steps, and the last picture is $111$.
:::

## History notes

**A code without a name.** In November 1947 the Bell Telephone Laboratories applied for a patent on a device that turns the strength of a signal into pulses. The inventor was Frank Gray. A small error of the beam in the device should never become a large error of the number. So neighbouring numbers get symbols that differ in one place only. The patent says that the code can be built from the usual one "by a sort of reflection process", and that it "has as yet no recognized name". It calls it the reflected binary code.

*Source: F. Gray, "Pulse code communication", [US patent 2,632,058](https://patents.google.com/patent/US2632058A/en), filed in 1947, granted on 17 March 1953.*

**Eight words on a ring.** Write the digits $00010111$ around a circle, and read three neighbours at a time, from each of the eight places. You get all eight words of three digits, each once. Such rings exist for every length of the words. Nicolaas de Bruijn wrote about them in 1946, in the years when he worked at the Philips laboratories in Eindhoven, and they are called de Bruijn sequences. In the workshop of this chapter you can lay one with coins.

*Source: MacTutor History of Mathematics Archive, University of St Andrews, [Nicolaas de Bruijn](https://mathshistory.st-andrews.ac.uk/Biographies/De_Bruijn/).*
