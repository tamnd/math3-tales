---
title: Four Laws on One Table
form: 2
quote: "I have tied up parcels for thirty years. Not once has anybody asked what the string thinks of the contents."
by: "The woman at the parcel counter"
---

There was one label left in the drawer, and four things still had to be put away.

The next morning the hut would be closed for the winter. Until then the kitchen table had to be empty, and that was no small matter. The table is so large that it fits through none of the doors, because the hut was once built round it. All through the year people had put things down on it: a bell, a bent board, two soup bowls, a paper pinwheel. Sevlumma, who draws the maps of these mountains, read out from a list where each thing belonged, and Alice and Oliver carried it there.

Towards nine o'clock a rope, a garden bed on a baking tray, a net on a hoop and a box were left over. According to the list they belong together in one drawer, and on the drawer goes one label. On it there must stand what one knows about the things inside.

The label was as long as a thumb. What can one say about a rope, a bed, a net and a box that is true for all four and fits on a thumb?

## Left the edge, right the inside

Alice began with a draft on wrapping paper. For each of the four things she wrote on the left what one finds at its edge, and on the right what one finds inside.

*The rope* had lain on the map of the hut, from the hollow at $(-1,-1)$ to the summit at $(1,1)$. The edge of a rope is small: it is its two ends. The hollow lies at 800 metres and the summit at 1600. The end counts with plus and the start with minus, so the edge says $1600-800=800$. Inside, along the rope, one climbs bit by bit. By way of $(-1,0)$, the hut $(0,0)$ and $(1,0)$ the heights are 800, 1000, 1200, 1400, 1600, so the climbs are $200+200+200+200=800$. Another way may also go downhill between, and then those parts count with minus. In Chapter 12 each way from the hollow to the summit gave 800.

*The bed* is 2 long and 1 wide. The wind over it blows, at the place $(x,y)$, with the strength $y^2$ to the east and $3xy$ to the north. One walks round it with the bed on the left and adds up how much the wind blows along the way. On the south side $y=0$, and no wind blows along: 0. On the east side $x=2$, and going north one collects $6y$ from $y=0$ to $y=1$, which is 3. On the north side the wind blows with strength 1 to the east, and one walks 2 to the west: $-2$. On the west side $x=0$: 0. Together the edge says $0+3-2+0=1$. Inside, one adds what a small wheel would show, the turning. It is how fast $3xy$ grows to the east, less how fast $y^2$ grows to the north: $3y-2y=y$. That is $\frac12$ on average, on an area of 2, so 1.

![Figure 1. The rope on the map of the hut and the bed with its four sides. Blue is what is added at the edge, orange what is added inside. The 800 metres of the hollow count with minus, because the rope starts there.](figs/01-en.svg)

*The net* hangs on a hoop of radius 1 in the wind $(z,x,y)$ of Chapter 15. Along the hoop $z=0$, and the wind $(0,x,y)$ gives $\oint x\,dy$, which is the area that the hoop goes round: $\pi$. And the turning of this wind is $(1,1,1)$ everywhere. How much of it goes through the net was counted there, and it was $\pi$ too.

*The box* has the side 1 and one corner at $(0,0,0)$, and through it runs the stream $(x,y,z)$. Its edge is its skin of six sides. On the side $x=1$ the stream carries 1 out, and on the side $x=0$ it carries nothing. It is the same with the other two pairs, so the edge says 3. Inside, a source of the strength $1+1+1=3$ sits at every place, and the space is 1. That is 3.

![Figure 2. The net on its hoop and the box in the stream. Again the edge is blue: the hoop, and the skin with its six sides. Orange are the turning that goes through the net, and the stream that goes out through the skin. Three sides are hidden behind, and nothing goes through them.](figs/02-en.svg)

| The thing | Its edge | At the edge one adds | Inside one adds | Both say |
|---|---|---|---|---:|
| rope | two ends, $+$ and $-$ | the heights | the climbs | $800$ |
| bed | four sides, bed on the left | the wind along | the turning | $1$ |
| net | the hoop | the wind along | the turning through the net | $\pi$ |
| box | six sides, seen from outside | the stream through | the sources | $3$ |

Each line is a law of its own, and each has a name of its own. The first is the gradient theorem of Chapter 12, and for a rope that lies straight on a number line it is the main theorem of volume N1. The others bear the names of Green, Stokes and Gauss.

## The cat lies down

The wrapping paper lay on the table, warm from the lamp, and so Euclid lay down on it. He is a black cat, and a long one. He covered the four things on the left, and with his tail the four numbers on the right.

![Figure 3. Alice's table after the cat had lain down on it. The things and the numbers are gone, and the four lines are built alike.](figs/03-en.svg)

Alice wanted to lift him off, and then she left him where he was. There was no rope any more, no bed, no net and no box. And nothing was missing. In each line still stood: *at the edge one adds something, inside one adds what has been made of it, and both give the same.*

::: {.verse}
**What the Cat Left Over**

| A rope, a bed, a net, a box
|     Had each a law to keep,
| And Alice wrote them in a row,
|     And Euclid went to sleep.
|
| He hid the rope, he hid the box,
|     He hid the net and bed.
| "Go round the edge, or count inside,
|     It is the same," it read.
|
| We had four laws, and now have one.
|     The cat was not impressed.
| He takes out what one does not need.
|     The paper keeps the rest.
:::

"But what has been made of what?" asked Oliver. He is careful with labels since he once sent a goose to the wrong aunt. "From the heights you made the climbs. From the wind you made the turning, and from the stream the sources. Those are three machines."

That was a fair question, and it grows worse if one looks closely. Take one and the same field of arrows, $(x,y,z)$. Read as a stream through the sides of the box, it has the source 3 at each place. Read as a wind that one walks along on a hoop, it gives nothing at all: its turning is $(0,0,0)$. So nobody can say what the machine should make of these arrows, unless one says first what they are for.

![Figure 4. The same arrows, seen from above. On the left somebody walks along and adds what blows along his way. On the right somebody stands at the fence and adds what goes across it.](figs/04-en.svg)

Professor Abel was drying the soup bowls, and he said that one should then not ask the arrows. One should ask the thing that stands under the integral sign, because there it is written what one does with them. "Along" means that one feeds a step into it, and the number depends on the step. "Across" means that one feeds a small window into it, and that takes two steps, one for each of its sides. Such a thing, which waits at each place for a certain number of steps and makes a number of them, is called a **differential form**. The word has nothing to do with the shape of a thing, and nothing with a form that one fills in at an office.

| What is added | It waits for | It lives on | The machine makes of it |
|---|---|---|---|
| a height | no step | places | climb, for one step |
| wind along | one step | ropes, hoops | turning, for two steps |
| stream through | two steps | beds, nets, skins | source, for three steps |

Now one machine is enough. It takes a form and makes a form that waits for one step more.

## One sentence

Oliver wrote, in his smallest hand:

$$\int_M d\omega=\int_{\partial M}\omega.$$

Here $M$ is the thing on the table, whichever it may be, and $\partial M$ is its edge. The round letter $\partial$ stood for a derivative until now. In front of a piece of land or a net it means "edge of", and one can tell the two apart by what comes after it. The Greek letter $\omega$, omega, stands for the form, for whatever is added over the edge. It is the last letter of the Greek alphabet and suits a last chapter. The $d$ is the machine. The sign $\int$ means "add up over", and for the two ends of a rope this is only "end minus start".

The label said all this, and there was room left for a string.

What does one gain, apart from ink? For one thing, the sentence needs no mountains. With four numbers, like the loads of four mules, a turning needs one number for each pair of directions: 12, 13, 14, 23, 24, 34. These are six, and six numbers are no arrow in four directions. There the turning is no arrow any more, but the sentence goes on. For another thing, the forms take care of the signs by themselves. How they do it will be seen in the third tale of this chapter.

And nothing has been proved yet. We have four laws from four chapters, and a sentence that looks like all of them. That it holds for a cube, and for everything that can be put together from bent cubes, will be shown in the sixth tale. What $d$ does with a form, the fourth tale will say.

## The edge of the edge

"And what stands at the edge of the hoop?" asked Oliver, who likes to finish a thing. He went along the hoop with one finger to find its end. After the third time round he gave the hoop back.

The hoop has no ends. The skin of the box has none either: one can walk about on it as long as one likes and never comes to a brink. The bed looks different at first, because its edge consists of four sides, and a side does have two ends. But now count them, each end with plus and each start with minus, as with the rope.

| Corner | A side arrives | A side leaves | Together |
|---|---:|---:|---:|
| $(0,0)$ | west side $+1$ | south side $-1$ | $0$ |
| $(2,0)$ | south side $+1$ | east side $-1$ | $0$ |
| $(2,1)$ | east side $+1$ | north side $-1$ | $0$ |
| $(0,1)$ | north side $+1$ | west side $-1$ | $0$ |

![Figure 5. The four sides of the bed, drawn a little apart. At each corner one side arrives and one leaves.](figs/05-en.svg)

Whoever walks round something arrives at each corner as often as he leaves it. So the edge has no edge:

$$\partial(\partial M)=\varnothing.$$

The sign $\varnothing$ means "nothing at all", the empty set. For the skin of a box, this will be counted rod by rod in the sixth tale.

## The road so far

![Figure 6. From one label to one sentence.](figs/06-en.svg)

Sevlumma tied the label to the drawer. On the back Professor Abel had added something in pencil:

::: {.verse}
**For the Drawer**

| A rope has got an end, a start,
|     A bed has sides to go,
| A net is hanging on its hoop,
|     A box has skin to show.
|
| Go round the edge and add it up.
|     The inside gives it too,
| If what you add in there was made
|     From what the edge went through.
|
| And if you seek the edge's edge,
|     Then look at each of these:
| A corner has one in, one out.
|     They cancel, if you please.
:::

The drawer was shut, and Alice was still standing in front of it. On the label there was a letter for something that nobody at this table had ever looked at closely. What does a thing look like that sits at one place, waits for a step and makes a number of it?

## The mathematical secret

> **One sentence, the general theorem of Stokes:** $\displaystyle\int_M d\omega=\int_{\partial M}\omega$. Here $M$ is a bounded piece with $k$ directions and a side chosen, $\partial M$ is its edge, $\omega$ is a form that waits for $k-1$ steps, and $d\omega$ is the form that waits for $k$ steps and is made from $\omega$.
>
> **Curve $C$ from $A$ to $B$** ($k=1$): $\displaystyle\int_C\nabla f\cdot d\mathbf r=f(B)-f(A)$.
>
> **Green, flat region $D$** ($k=2$): $\displaystyle\iint_D\Bigl(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\Bigr)dA=\oint_{\partial D}P\,dx+Q\,dy$.
>
> **Stokes, surface $S$ in space** ($k=2$): $\displaystyle\iint_S\operatorname{curl}\mathbf F\cdot d\mathbf S=\oint_{\partial S}\mathbf F\cdot d\mathbf r$.
>
> **Gauss, body $E$** ($k=3$): $\displaystyle\iiint_E\operatorname{div}\mathbf F\,dV=\iint_{\partial E}\mathbf F\cdot d\mathbf S$.
>
> **The edge of an edge** is empty: $\partial(\partial M)=\varnothing$.

On the left of each line stands the inside, on the right the edge. The arrow $\nabla f$ holds the slopes of $f$. In the flat field $(P,Q)$ the first number is the wind to the east and the second the wind to the north. $\operatorname{curl}$ is the turning and $\operatorname{div}$ the source, $d\mathbf r$ is a small step, and $d\mathbf S$ is the pole of a small window, as long as the area of the window. The signs are fixed beforehand: end plus and start minus, the region on the left, hoop and poles by the right hand, the poles of a skin outward. The functions must have continuous derivatives on all of $M$ and on its edge.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| One pattern | The cat on the wrapping paper | Keep four laws as one |
| The edge of a curve | Two ends of a rope, plus and minus | See the theorem of volume N1 as the first case |
| Along or across | The same arrows, a walker and a fence | Know which derivative is meant |
| Differential form | A thing that waits for steps | Put into one word what is added |
| $\partial$ and $d$ | The edge, and the machine | Read the one sentence aloud |
| The edge of the edge | One arrives, one leaves | Know that nothing is left |

## Think about it

1. Write the theorem of volume N1 for $G(x)=x^3$ on the piece from $1$ to $2$ in the form of the label. What is $M$, what is $\partial M$ with its signs, what is $\omega$, and what number comes out?
2. In five directions a turning needs one number for each pair of directions. How many are they? And for which number of directions are there as many pairs as directions?
3. Another rope lies in a circle, and its end is tied to its start. What does the edge say about the climbs along it?

::: {.answers}
**Answers.** 1. $M$ is the piece $[1,2]$. Its edge is the two points, $2$ with plus and $1$ with minus. The form $\omega$ is the function $G$, which waits for no step, and $d\omega$ is made from its slope $3x^2$. Both sides give $2^3-1^3=7$. 2. The pairs are 12, 13, 14, 15, 23, 24, 25, 34, 35, 45, so ten. There are $\frac{n(n-1)}2$ pairs of $n$ directions, and this is $n$ only for $n=3$. That is why the turning looks like an arrow in our mountains. 3. The rope has no end and no start any more, so its edge is empty and says $0$. All climbs and falls along a round way make $0$ together.
:::

## History notes

**In passing.** In 1899, in the third volume of his work on the mechanics of the heavens, Henri Poincaré wrote down a theorem of Stokes for any number of directions: to each form belongs another one with one step more, and the sum of the first over the edge is the sum of the second over the inside. He also remarked that doing this twice "gives nothing". The historian and mathematician Hans Samelson, who looked for the first places of these theorems, notes that Poincaré said both quite casually. Even before that, in 1889, Vito Volterra had stated such a formula in other words.

*Source: H. Samelson, "Differential Forms, the Early Days; or the Stories of Deahna's Theorem and of Volterra's Theorem", The American Mathematical Monthly 108 (2001), pp. 522 to 530.*
