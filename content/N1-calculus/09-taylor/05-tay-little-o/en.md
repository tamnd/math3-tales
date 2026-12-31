---
title: Smaller than Small
form: 2
quote: "Nobody has ever complained about my size to my face. They could not find it."
by: "A flea, asked about its career"
---

Oliver had been helpful since eight o'clock. Under the copyist's desk stood two waste-paper baskets, both almost full, and he had tidied the desk as well. From a little drawing for the railway station he had swept away everything that was thinner than a millimetre. At ten the wall painter came back from the station. He had enlarged the drawing a thousand times, as he always did, and painted on the wall the piece of banister that was missing on the stairs. Now the painted banister ended a hand's width below the real one. An elderly gentleman had already reached for it and had then complained to the wall.

The drawing had been only one millimetre wide, from the nail to its edge. Oliver had taken a piece of a tenth of a millimetre from the edge. On the wall the millimetre became a metre, and the tenth became ten centimetres.

But the copyist throws pieces away too, every day, and nobody complains. When is a thing so small that one may leave it out?

## Small beside what?

A tenth of a millimetre is small beside a hand. Beside a millimetre it is a tenth, and it stays a tenth however much one enlarges. So one cannot see from a piece alone whether it is small. One must say beside what. For a copy this is the distance from the nail. Call it $h$, measured in metres.

The copyist put three pieces to the test. The first was Oliver's, a tenth of $h$. The second was $h^2$. The third was $100h^2$, and it looked by far the worst. She came nearer and nearer to the nail, and each time the drawing was enlarged until $h$ was one metre on the wall. How long is each piece there?

| Distance $h$ | $h/10$ on the wall | $h^2$ on the wall | $100h^2$ on the wall |
|---|---:|---:|---:|
| 0.1 | 10 cm | 10 cm | 10 m |
| 0.01 | 10 cm | 1 cm | 1 m |
| 0.001 | 10 cm | 1 mm | 10 cm |
| 0.0001 | 10 cm | 0.1 mm | 1 cm |
| 0.00001 | 10 cm | 0.01 mm | 1 mm |

Oliver had expected the third piece to ruin every wall. At first it did, and reached over the roof of the station. But ten times nearer it was ten times shorter, and it went on in this way. His own tenth stayed as it was.

![Figure 1. The three pieces on the wall, for five distances. The scale goes in steps of ten. Two of them shrink for good, the tenth stays.](figs/01-en.svg)

## The two baskets

So the question is about the way to the nail, not about one distance. It is a bet, like the bets of Chapter 3. One person names a share of $h$, as small as he likes. The other must then name a distance, and from there up to the nail the piece must be at most this share.

Oliver named a hundredth. For $h^2$ the copyist answered $h=0.01$, because from there on $h\cdot h$ is at most a hundredth of $h$. For $100h^2$ she answered $h=0.0001$. He named a thousandth, and she moved ten times nearer. She has an answer to each share. But for $h/10$ she loses already at a twentieth. A tenth is more than a twentieth at every distance.

| Share that Oliver names | Answer for $h^2$ | Answer for $100h^2$ | Answer for $h/10$ |
|---|---:|---:|---|
| a tenth | 0.1 | 0.001 | every distance |
| a hundredth | 0.01 | 0.0001 | none |
| a thousandth | 0.001 | 0.00001 | none |

The order matters. The share comes before the distance. If the copyist had to begin, $h^2$ would lose as well, for at each fixed distance there is a share that is too small.

A piece with which the copyist wins every such bet is called **little o of $h$**, and one writes $o(h)$. It goes into the left basket, and what lies there may be left out of a ramp. In the right basket are the pieces that are at most some fixed number times $h$, near the nail. This is **big O of $h$**, written $O(h)$. A piece like $h/10$, or like $7h$, belongs there. Those pieces are small, but they are as small as $h$ itself, and they are needed. (Whatever is allowed in the left basket would be allowed in the right one too. The copyist sorts strictly.)

Oliver had put his tenth into the wrong basket.

![Figure 2. The two baskets. On the left is what loses each share of h on the way to the nail. On the right is what keeps a share.](figs/02-en.svg)

::: {.verse}
**Beside a Cow**

| A flea is small beside a cat,
|     A cat beside a cow.
| But who can say how small is that
|     Which has no neighbour now?
|
| So lead them both towards the nail
|     And weigh them on the way.
| The one whose share is bound to fail
|     May go. The rest must stay.
:::

## A kind and not a number

On the basket one reads $o(h)$, and it is tempting to calculate with it as if it were a number. Oliver tried $o(h)-o(h)=0$. The copyist took $h^2$ out of the basket, and then $h^3$, and asked him to subtract. What remained was $h^2-h^3$, and that is not zero.

The sign $o(h)$ is the name of a kind, as "a hat" is. "This is $o(h)$" means: this is one of those. Two pieces from the basket may be different, but their difference falls into the same basket again. For this there are rules, and each one is a bet won:

- **Adding.** If each of two pieces is at most half of the share, both together are at most the share. So $o(h)+o(h)$ is $o(h)$ again, and the same with minus.
- **Multiplying by a fixed number.** $100h^2$ has shown it. One only has to go nearer.
- **Multiplying.** A piece that is smaller than each share of $h$, times $h$, is smaller than each share of $h^2$. So there is a basket for $h^2$ too, called $o(h^2)$, one for $h^3$ and so on. $h^3$ lies in the basket $o(h^2)$, and $h^2$ itself does not.
- **Dividing.** One piece of the basket must not be divided by another. $h^2$ and $h^3$ are both in the first basket, but $\frac{h^2}{h^3}=\frac1h$ grows beyond all bounds near the nail. Dividing by a known power is allowed. A piece from the basket $o(h^2)$, divided by $h^2$, goes to $0$ near the nail, for this is just what the bet says.

## What a ramp leaves behind

Now the word "tangent" gets a sharp meaning. The horn $e^h$ with the nail at $0$ has the ramp $1+h$. Beside it Alice put another line through the nail, the line $1+1.1h$, which looks just as good. She looked at what each of them leaves, as a share of $h$.

| $h$ | $e^h-(1+h)$ | share of $h$ | share left by $1+1.1h$ |
|---|---:|---:|---:|
| 0.1 | 0.00517 | 0.0517 | −0.0483 |
| 0.01 | 0.0000502 | 0.0050 | −0.0950 |
| 0.001 | 0.0000005 | 0.0005 | −0.0995 |

At $h=0.1$ the wrong line is even a little better. But its share stays near a tenth for good, and the share of the ramp dies away. A curve has a derivative at the nail exactly when there is a line through the nail that leaves only $o(h)$. There is never more than one such line, and it is the tangent.

![Figure 3. What the two lines leave of the horn, as a share of h. At 0.1 the wrong line is ahead. At the nail only the ramp comes down to zero.](figs/03-en.svg)

The better copies do better. The second tale of the chapter found for $T_2$ a mistake of at most $\frac{Mh^3}{6}$, where $M$ is a cap on the third derivative. Its share of $h^2$ is at most $\frac{Mh}6$, and that goes to zero. So $T_2$ leaves $o(h^2)$, and $T_n$ leaves $o(h^n)$ in the same way. This is even true without any cap, as long as the numbers under the nail exist. The secret at the end sketches the reason.

One must not confuse this with the promise. The promise says: at this place, wrong by at most so much. The basket has no number on it. It says what happens on the way to the nail, and at a given distance it says nothing. The painter needs the promise. The copyist uses the basket to find a copy with little work, as she did that afternoon.

## The bell

At two a bell-founder came with an order. The outline of his new bell was $\frac1{1+x^2}$, with the nail at the top. He wanted the numbers under the nail up to the fourth, and he wanted them before tea. Alice began with the derivatives. They grew longer and longer, and the fourth was

$$\frac{24\,(5x^4-10x^2+1)}{(1+x^2)^5},$$

and it took her a sheet of paper and most of her patience.

The copyist needed one line. The slide from the first tale has a copy that one knows by heart, $\frac1{1-u}=1+u+u^2+\frac{u^3}{1-u}$. She put $-x^2$ in the place of $u$:

$$\frac1{1+x^2}=1-x^2+x^4-\frac{x^6}{1+x^2}.$$

The last piece is at most $x^6$. Its share of $x^4$ is at most $x^2$, so it goes into the basket $o(x^4)$. What is left is $1-x^2+x^4$, a polynomial of degree four. It differs from the bell only by a piece that lies in the basket $o(x^4)$.

But is it the copy $T_4$? Perhaps there is a second polynomial, just as good and with other numbers. There is none, and the reason is short. Suppose two polynomials of degree at most two both miss the same curve by $o(h^2)$. Then their difference $a+bh+ch^2$ is in the basket $o(h^2)$ too. At the nail this difference settles at $a$, so $a$ has to be $0$. Of what is left, the share of $h^2$ is $\frac bh+c$. If $b$ were not $0$, this would grow without end, so $b=0$. Then the share is $c$ at every distance, so $c=0$ as well. The two polynomials are the same. With degree four one takes two more steps of this kind.

So it does not matter how a copy was found. If it has degree at most $n$ and leaves only $o(x^n)$, it is $T_n$. The number at the nail for the power $k$ is $k!$ times the coefficient, so under the nail of the bell stand $1,\,0,\,-2,\,0,\,24$. Alice put $x=0$ into her long fraction and got $24$.

![Figure 4. The bell in grey and its copy, found without a single derivative.](figs/04-en.svg)

In the same way one multiplies two copies. For $\frac{\sqrt{1+x}}{1-x}$ up to $x^2$ one takes the copy of the root and the copy of the slide, multiplies each piece with each, and drops whatever has $x^3$ or a higher power.

![Figure 5. The product of two copies. The grey fields go into the basket. The coloured ones give 1, then three halves of x, then eleven eighths of x squared.](figs/05-en.svg)

$$\frac{\sqrt{1+x}}{1-x}=1+\frac32x+\frac{11}8x^2+o(x^2).$$

The basket also helps where a calculator gives up. What happens to $\frac{\sqrt{1+x}-1-\frac x2}{x^2}$ near $0$? At $x=0.00001$ a calculator with ten places after the point says $0$, because the top is only about $-0.0000000000125$ and has fallen off the end of the display. The copy of the root says that the top is $-\frac{x^2}8+o(x^2)$. Now we divide by the known power $x^2$. The first part gives $-\frac18$, the part from the basket goes to $0$, and so the fraction settles at $-\frac18$.

The bell-founder had his five numbers before the water boiled. In the evening the copyist lit the stove with the paper from the left basket. This time there was nothing in it that anybody would miss.

## The road so far

![Figure 6. The way of this tale. From the bet two baskets come, and the left one has three uses.](figs/06-en.svg)

::: {.verse}
**Two Hats**

| "A hat less a hat," said Oliver, "is nought,
|     For one takes the other away."
| But the one was of straw, and the other he'd bought
|     For rain, on a thunderous day.
|
| So small less a small is not nothing at all,
|     A small thing is what will remain.
| You may add and subtract, and the answer is small,
|     But divide them, and nothing is plain.
:::

At the bottom of the basket lay one more scrap, and Oliver held it to the light before it could burn. The height was zero, the slope was zero, the bend was zero, and so on down to the edge of the paper. Nothing seemed to be missing if one threw it away. But can a scrap full of zeros belong to a curve that is not flat?

## The mathematical secret

> **Little o.** $f(x)=o(g(x))$ as $x\to a$ means: for each $\varepsilon>0$ there is a $\delta>0$ with $|f(x)|\le\varepsilon|g(x)|$ whenever $0<|x-a|<\delta$.
>
> **Big O.** $f(x)=O(g(x))$ as $x\to a$ means: there are $C>0$ and $\delta>0$ with $|f(x)|\le C|g(x)|$ whenever $0<|x-a|<\delta$.
>
> **Taylor's theorem with the remainder of Peano.** Let $n\ge1$, let $f$ be $n-1$ times differentiable on an open interval around $a$, and let $f^{(n)}(a)$ exist. Then $f(x)=T_n(x)+o\big((x-a)^n\big)$ as $x\to a$.
>
> **Only one.** If moreover $p$ is a polynomial of degree at most $n$ and $f(x)=p(x)+o\big((x-a)^n\big)$, then $p=T_n$.

In words: $\varepsilon$ is the share that Oliver names, and $\delta$ is the distance that the copyist answers. The sign $=$ is read only from left to right here, as "is of the kind".

The idea for Peano's theorem with $n=2$: call the mistake $R=f-T_2$. Its slope $R'$ is what the ramp of $f'$ leaves of $f'$, so it is $o(h)$. On the short way to the nail $|R'|$ is thus at most $\varepsilon|h|$, and by the mean value theorem $R$ is at most $\varepsilon|h|\cdot|h|$. In the same way one climbs from each $n$ to the next.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Small beside something | The banister on the station wall | Ask for the share before throwing away |
| $o(h)$ is a bet on each share | $100h^2$ over the roof, and then a millimetre | Say what may be left out near the nail |
| $o$ is a kind | A hat less a hat | Add and multiply, but do not divide one by another |
| The ramp leaves only $o(h)$ | The share that dies away | Know the tangent among all lines |
| Only one copy | The bell before tea | Find $T_n$ without derivatives |

## Think about it

1. In which basket does $5h^2+h^3$ belong, and in which $3h+h^2$?
2. Find $T_2$ of $\frac{(1+x)^2}{1-x}$ with the nail at $0$, without a derivative.
3. Oliver says: "The mistake is $o(h)$, and $h$ is one tenth, so the mistake is below one hundredth." What is wrong?

::: {.answers}
**Answers.** 1. $5h^2+h^3$ goes into the basket $o(h)$, because its share of $h$ is $5h+h^2$ and goes to zero. $3h+h^2$ keeps a share near $3$, so it belongs in $O(h)$. 2. $(1+2x+x^2)(1+x+x^2)=1+3x+4x^2+o(x^2)$, so $T_2=1+3x+4x^2$. 3. The sign $o(h)$ gives no number for one distance. At $h=0.1$ the piece $100h^2$ is $1$, and it is $o(h)$ too. For a number he needs a promise.
:::

## History notes

**One sign was found, the other was added.** Edmund Landau wrote in 1909, in a handbook on the prime numbers, that he had first met the sign $O$ in the work of Paul Bachmann. The sign $o$ he added himself. Before that he had used curly brackets for the same thing. Today both are often called the signs of Landau, and computer science uses them to say how the time of a program grows.

*Source: E. Landau, "Handbuch der Lehre von der Verteilung der Primzahlen", volume 2, 1909; P. E. Black, "little-o notation", NIST Dictionary of Algorithms and Data Structures.*

**One listener.** Landau was a professor in Göttingen and came from a Jewish family. On 2 November 1933 he wanted to begin his lecture. In the entrance hall stood 80 to 100 students, who let him pass. In the lecture room sat one person. The others had been kept out by guards at the door. He was retired on 7 February 1934, and after that he gave lectures only outside Germany.

*Source: J. J. O'Connor and E. F. Robertson, "Edmund Landau", MacTutor.*
