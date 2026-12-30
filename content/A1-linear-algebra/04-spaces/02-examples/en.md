---
title: When a Song Becomes a Vector
form: 2
quote: "Two very loud songs met on our stairs one night. It was the best sleep of my life."
by: "The baby on the second floor, years later"
---

Clara could make a lamp in any colour you liked, except black. Black, she said, was what you had before you came in.

Her workshop lay at the end of the lane. It had one long white wall, on which the lamps were tried out, and a grinding wheel that hummed the same low note from breakfast until supper. Professor Abel had sent the children there with the sheet of music under Alice's arm and yesterday's question on top of it. How does one add a song to another song? Clara had never added songs, but she had added colours all her life, and she thought that one might as well begin with those.

## A lamp that shines darkness

A lamp of Clara's has three knobs, for red, for green and for blue. Each knob goes from $0$ to $255$, and the number says how much light of that colour comes out. A lamp is therefore a list of three numbers. If two lamps shine on the same spot of the wall, the amounts of light add up, colour by colour:

$$(200,60,30)+(55,120,10)=(255,180,40)$$

Oliver had brought the constitution of worlds with him, and at law 5 he stopped. Everybody has an opposite. So there had to be a lamp $(-200,-60,-30)$, which shone darkness, and he wished to buy one. He would hang it over his bed for the summer mornings.

Clara was a careful person, and she looked. Then she sold him something that was nearly as good:

::: {.verse}
**An Order for Darkness**

| "I'd like a lamp," the young man said,
|     "That makes a room less bright.
| I'd hang it by the other lamp
|     And cancel all its light."
|
| She looked behind the lemon ones,
|     She looked behind the red.
| "We're out of those. We always are.
|     I'll sell you this instead."
|
| It was a switch. He pressed it once,
|     And looked about, and found
| The darkness he had come to buy
|     Was lying all around.
:::

So the lamps are not a world. No lamp that shines has an opposite, because a knob does not turn below $0$. Not even law 1 holds. Two lamps like the first one give $(400,120,60)$ together, and no single lamp can do that, since no knob turns so far.

But nothing is wrong with the lists. Take away the ends of the knobs, let all three numbers be any real numbers, and each law holds. This is the world $\mathbb R^3$, and the lists of $n$ numbers make the world $\mathbb R^n$ in the same way. The real lamps fill a box in one corner of it. It is still worth having the whole world. A list with a minus in it is not a lamp, but it can be a change from one lamp to another: a little less red, a little more blue.

![Figure 1. Red and green of the lamps, without the blue. The sum of the two lamps is still in the box. The double and the opposite are arrows of the plane, but they are not lamps.](figs/01-en.svg)

## A wall of lamps

On the wall itself hung nine small white lamps in three rows of three, and Clara used them to write. A picture on this wall is a table of nine numbers, one for each lamp. Alice had made an upright line. Oliver had made a line that lies down, because it was that kind of afternoon. Clara switched on both pictures together, and each lamp got the sum of its two numbers.

![Figure 2. Two pictures and their sum. The number in a square says how brightly the lamp shines.](figs/02-en.svg)

Two lines make a plus sign, and its middle is the brightest place, with $3+2=5$. Tables of the same size are added place by place and multiplied place by place. A table with $m$ rows and $n$ columns is a list of $mn$ numbers that somebody has folded into rows, so the ten laws hold for the same reason as before. This world is called $\mathbb R^{m\times n}$. Two tables of different sizes have no sum, because some lamps would have no partner. They live in two different worlds.

With half of one picture and half of another you get a mixture, in which both can be seen faintly. A black and white photograph with $100$ rows and $100$ columns is one vector with $10{,}000$ numbers in it.

## The hum

Now for the song. While Clara talked, the wheel went on humming, and a hum is a movement of the air. The pressure of the air at your ear goes a little above its average, then a little below, then above again. At each moment it is one number, positive or negative. So a sound is a **function**: you put in a time $t$, and you get out a number $f(t)$.

Let $f$ be the hum of the wheel. Its pressure rises and falls in a smooth wave, and one wave takes $8$ thousandths of a second. Let $g$ be a second sound, half as strong, whose waves take only $4$ thousandths. (Such a smooth curve is called a **sine curve**. We need only its heights, and they stand in the table. The number $1$ is the highest pressure of $f$.) If both sounds are in the room, the air has to obey both of them at once, and their pressures add up.

| Time $t$, in thousandths of a second | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| First sound $f$ | 0 | 0.71 | 1 | 0.71 | 0 |
| Second sound $g$ | 0 | 0.5 | 0 | −0.5 | 0 |
| Both together | 0 | 1.21 | 1 | 0.21 | 0 |
| Opposite of $f$ | 0 | −0.71 | −1 | −0.71 | 0 |

That is the answer to the question on the sheet of music. One adds two songs moment by moment, and $(f+g)(t)=f(t)+g(t)$ says exactly this. To multiply a song by $3$ means to multiply each of its numbers by $3$. It is the same song, three times as strong, and it sounds louder.

![Figure 3. Two sounds and their sum. At each moment the height of the third curve is the sum of the two heights above it.](figs/03-en.svg)

The zero of this world is the function that is $0$ at each moment, and that is silence. And what no lamp could do, a sound can. The opposite of $f$ goes below the average whenever $f$ goes above it, and $f+(-f)$ is silence. Oliver was very much taken with this, and somebody has indeed built it into headphones. A small microphone listens to the noise, and the loudspeaker plays the opposite. It must be the opposite at each moment, though. If it comes a little late, the numbers no longer cancel, and a part of the noise is left. If it comes very late, the noise even grows.

![Figure 4. A sound, its opposite, and what is left when both are played at the same time.](figs/04-en.svg)

::: {.verse}
**Two on the Stairs**

| A tune went up the stairs at ten,
|     Its opposite came down.
| The one wore every smile it had,
|     The other every frown.
|
| They met upon the middle stair
|     And sang with all their might.
| The baby on the second floor
|     Slept soundly through the night.
:::

## A slit in a sheet of paper

May one be sure that all ten laws hold for songs? A song has infinitely many moments, and nobody can check them all. Alice cut a narrow slit in a sheet of paper and laid the paper over the two curves. Now only one moment could be seen, and at that moment each curve is one number. For numbers the laws are known: $0.71+0.5$ is the same as $0.5+0.71$. Then she moved the slit. At the next moment there are two other numbers, and the same law holds for them. No moment is different, so $f+g=g+f$ as whole songs. The other nine laws are read through the slit in the same way.

![Figure 5. Through the slit one sees one moment, and there the songs are only numbers.](figs/05-en.svg)

The argument never uses that $t$ is a time. It uses only that a song gives one number to each moment. But the list $(200,60,30)$ does this too, for it gives one number to each knob. A picture gives one number to each lamp. A sequence gives one number to each of $1,2,3,\dots$ without an end. So all these are functions, and the slit works for them all. Let $S$ be the set of the places, whatever they are, as long as there is at least one. The functions that give a number to each member of $S$ are a world, and it is called $\mathcal F(S)$.

![Figure 6. A list with 4 entries, a list with 16 entries, and a function with an entry at each moment.](figs/06-en.svg)

## The page of algebra

A polynomial such as $1+2x+3x^2$ is a function too. The number in front of $1$, of $x$ and of $x^2$ is called a **coefficient**, and the highest power that is there is the **degree**. Here the degree is $2$. To add two polynomials, nobody has to know what $x$ is. Whatever number it is, $2x$ and $1x$ make $3x$, because law 10 lets us add the $2$ and the $1$ first. So the coefficients do all the work.

| | $1$ | $x$ | $x^2$ |
|---|---:|---:|---:|
| $1+2x+3x^2$ | 1 | 2 | 3 |
| $4+x+2x^2$ | 4 | 1 | 2 |
| Their sum | 5 | 3 | 5 |
| Twice the first one | 2 | 4 | 6 |

The table adds three knobs at a time, only that these knobs have no end. A computer keeps a polynomial in this way, as a list of coefficients. All the polynomials of degree at most $2$ are a world, called $\mathcal P_2$, and with "at most $n$" it is $\mathcal P_n$.

Oliver did not like "at most". Why not take the polynomials of degree exactly $2$, and know what one has? He took two of them, $x+x^2$ and $1-x^2$, and added them. The squares cancelled, and what he had was $1+x$, a straight line. So this collection breaks law 1. It has no zero either, since the polynomial $0$ has no $x^2$ in it. The words "at most" keep a place for all that can be left over.

![Figure 7. Two curves of degree 2. Their sum is a straight line.](figs/07-en.svg)

## The road so far

![Figure 8. One rule, from three knobs to all functions: add place by place.](figs/08-en.svg)

| World | One member | How to add | The zero |
|---|---|---|---|
| $\mathbb R^n$ | $(200,60,30)$ | knob by knob | $(0,\dots,0)$ |
| $\mathbb R^{m\times n}$ | a picture | lamp by lamp | the black picture |
| $\mathcal F(S)$ | a song | moment by moment | silence |
| $\mathcal P_n$ | $1+2x+3x^2$ | coefficient by coefficient | the polynomial $0$ |

This is what it is good for. A sound engineer who turns the violin up to twice its strength and the drum down to half, and adds the two, is doing arithmetic with vectors. Whatever this book proves about vectors will be true of the songs on the desk, of photographs and of polynomials, and no one has to prove it again for each of them.

When they left, Clara was mending a pair of lamps for the baker. One was red and one was green, and somebody had joined their two knobs with a stick, so that they always turned together. They could still shine in any strength from dark to full. But they could no longer shine in any colour, and Alice looked back at them from the door. Suppose the knobs had no ends. Would the colours of this one poor stick be a world of their own?

## The mathematical secret

> **Definition.** For a set $S$ that is not empty, $\mathcal F(S)$ is the set of all functions $f:S\to\mathbb R$, with $(f+g)(s)=f(s)+g(s)$ and $(af)(s)=a\,f(s)$ for all $s\in S$ and $a\in\mathbb R$.
>
> **Theorem.** $\mathcal F(S)$ is a real vector space. Its zero is the function that is $0$ at each $s\in S$, and the opposite of $f$ has the values $-f(s)$.
>
> **Examples.** The lists $\mathbb R^n$, the tables $\mathbb R^{m\times n}$ and the sequences are of this kind, with $S$ the set of places. The polynomials $a_0+a_1x+\dots+a_nx^n$ of degree at most $n$, together with the polynomial $0$, are a vector space $\mathcal P_n$. The polynomials of degree exactly $n$ are not a vector space, for any $n$.

How to read the signs: $f:S\to\mathbb R$ says that $f$ takes a member of $S$ and gives back a real number. The small numbers in $a_0,a_1,\dots$ only tell the coefficients apart, so $a_2$ is the one that stands before $x^2$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\mathbb R^n$ | Knobs without an end | Colours, prices, places, each as one vector |
| $\mathbb R^{m\times n}$ | Two lines that make a plus sign | Photographs and all other tables |
| $\mathcal F(S)$ | Two curves, added height by height | Sounds and everything that changes with time |
| Zero and opposite of a song | Silence, and the tune that goes down when the other goes up | Take a noise out of the air |
| Laws for functions | One slit in the paper, moved along | Prove infinitely many cases at once |
| $\mathcal P_n$ | Three knobs named $1$, $x$, $x^2$ | Work with polynomials as with lists |

## Think about it

1. In $\mathcal P_2$, which polynomial must be added to $2-x+3x^2$ to give the zero?
2. Take all functions on the line that have the value $0$ at the place $1$. Is every sum of two of them again such a function? What about the functions that have the value $1$ there?
3. Oliver turns his opposite sound up too far, and plays $-2f$ against $f$. What does one hear?

::: {.answers}
**Answers.** 1. The opposite, $-2+x-3x^2$, because the coefficients must cancel one by one. 2. Yes for the value $0$, because $0+0=0$. No for the value $1$, because the sum has the value $1+1=2$ there. 3. The sum is $f+(-2f)=-f$. This is the opposite sound at full strength, so the room is as loud as before.
:::

## History notes

**An engineer sells silence.** In January 1933 Paul Lueg asked for a German patent for a process of silencing sound, and in 1936 the American patent followed. A microphone takes up the noise, and a loudspeaker plays it with opposite phase. Each time a thickening of the air comes to the microphone, the patent says, the loudspeaker answers with a thinning of the air, and "the two sound waves will silence each other or dampen each other". The words "or dampen" are careful ones for a patent.

*Source: P. Lueg, "Process of silencing sound oscillations", US Patent 2,043,416, 9 June 1936.*
