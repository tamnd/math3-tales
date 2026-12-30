---
title: The Chord of the Cave
form: 2
quote: "Four of my voices were in good order this morning. The fifth had a hat in it."
by: "Pirrakarr, after choir practice"
---

Pirrakarr had told the children that he sang in a choir, and he had not told them that he was the whole of it. The choir practised in the Cave of Echoes. In its round back wall there are niches, and a note that goes into a niche comes back a little later. Five niches were in use that day, with the numbers $0$ to $4$. He asked everybody to be quiet, held on to his hat, and sang one long, low note with all his strength.

Nobody heard anything. His beard trembled, his face became red, and from all five niches the echoes came back, each as loud as the others. The cave was as still as before. The professor, after some hesitation, clapped his hands. "That was the easy piece," said Pirrakarr. "Now I shall do it with the squares." And he hung his hat into niche $0$.

How can five loud echoes be silence, and what have the squares of a dial to do with it?

![Figure 1. The five niches of the choir. Each echo comes back a fifth of a swing later than the one before.](figs/01-en.svg)

## Five arrows

A note is a swing of the air, to and fro, again and again. The echo from niche $1$ comes a fifth of a swing after the one from niche $0$, the echo from niche $2$ comes two fifths after it, and so on. To draw this, take a round for one full swing. An echo becomes an arrow: its length is the loudness, and its direction says how far on in the swing it is. All five arrows have length $1$, and they point to the corners of a regular pentagon.

What one hears is the sum of the arrows. One adds arrows by walking along them, each from the tip of the one before. Two echoes half a swing apart are opposite arrows. One pushes the air while the other pulls it, and the walk goes one step out and one step back. That is silence. With five arrows the walk goes round a pentagon and ends where it began, which is silence again.

![Figure 2. The five arrows as a star, and the same arrows put one after another. The walk comes back to its start.](figs/02-en.svg)

There is a reason that needs no drawing. Turn the whole star by a fifth of a round. Each arrow lands where its neighbour was, so the star looks the same as before, and its sum is the same. But the sum has also been turned by a fifth of a round. The only arrow that does not change when it is turned is the one of length nothing. The reason needs all five. If one niche is stopped, the other four add up to an arrow of length $1$, just opposite the one that is missing.

We write $\zeta$ for the arrow of niche $1$. The sign is a Greek z and is called zeta. To multiply two arrows of length $1$ is to add their turns, as we know from the complex numbers. So the arrow of niche $2$ is $\zeta\cdot\zeta=\zeta^2$, that of niche $a$ is $\zeta^a$, and $\zeta^5=1$, one full round. Now we see why there is a dial in the cave: the exponents are numbers on a dial with five marks. And the silence is written like this:

$$1+\zeta+\zeta^2+\zeta^3+\zeta^4=0.$$

::: {.verse}
**The Choir of One**

| He drew a breath, he shut his eyes,
|   he sang till he was red.
| Five echoes came, of equal size,
|   and nothing. "Well?" he said.
|
| The first one pushed, the second tried,
|   the third one pulled it back,
| the fourth and fifth leaned to the side,
|   and so the air went slack.
|
| A bat that slept upon the wall
|   slept on and did not hear
| that five had sung, and sung it all,
|   and sung it in its ear.
:::

## The squares step forward

On the dial with five marks $1$ and $4$ are squares, and $2$ and $3$ are not. The number $0$ is left out, for which purpose one has a hat. Pirrakarr went to the niches $2$ and $3$ and took out a board at the back. From a niche that is open behind, he said, the echo comes back upside down: when the others push, it pulls. So the arrows of $2$ and $3$ are turned by half a round and get a minus sign. The sign of a niche is the sign of its number, $1$ for a square and $-1$ for a number that is none.

Alice expected silence as before, because there were as many minus signs as plus signs. Oliver expected four echoes, as loud as four. Pirrakarr sang, and it was neither. There was a sound, clear and not very loud.

He went on his knees to measure it. On the sand of the floor he drew the four arrows one after another, each as long as one ell of his rope, and then he stretched the rope from the start to the end. The arrows of $1$ and $4$ lie as mirror images, one up and one down. Together they lead $0{.}618$ to the right. The turned arrows of $2$ and $3$ together lead $1{.}618$ to the right. That makes $2{.}236$ ells, and Oliver, who multiplies whatever he is given, multiplied it by itself. He got $5$.

![Figure 3. The four signed arrows for five marks, and the ten for eleven marks. Blue arrows are squares, orange ones are turned round.](figs/03-en.svg)

Other dials have other niches, and the whole afternoon was spent with hat and rope.

| Marks $p$ | 3 | 5 | 7 | 11 | 13 | 17 |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| Length of the sum | 1.732 | 2.236 | 2.646 | 3.317 | 3.606 | 4.123 |
| The same, squared | 3 | 5 | 7 | 11 | 13 | 17 |
| It points | up | right | up | up | right | right |

This sum, $\left(\frac1p\right)\zeta+\left(\frac2p\right)\zeta^2+\dots+\left(\frac{p-1}p\right)\zeta^{p-1}$, is called the **Gauss sum** of $p$, said Professor Abel, and it is written $g$. The symbol $\left(\frac ap\right)$ is no fraction but the sign of $a$ on the dial of $p$. It seems, then, that $g$ has the length $\sqrt p$. "Seems" was the word that Pirrakarr did not like. He looked at his rope and said that a rope has an end, but primes have none.

## Sixteen pairs

If the square is so simple, let us not look for $g$ but for $g\cdot g$. For $p=5$ this is the product of two brackets,

$$g^2=(\zeta-\zeta^2-\zeta^3+\zeta^4)(\zeta-\zeta^2-\zeta^3+\zeta^4).$$

One chooses a term $a$ from the first bracket and a term $b$ from the second. That makes sixteen pairs. The pair $(a,b)$ gives the arrow $\zeta^{a+b}$, with the product of the two signs. So we sort the pairs by the place of $a+b$ on the dial.

| Place of $a+b$ | Pairs with plus | Pairs with minus | Together |
|:---:|:---|:---|:---:|
| 0 | (1,4), (4,1), (2,3), (3,2) | none | $4$ |
| 1 | (3,3) | (2,4), (4,2) | $-1$ |
| 2 | (1,1) | (3,4), (4,3) | $-1$ |
| 3 | (4,4) | (1,2), (2,1) | $-1$ |
| 4 | (2,2) | (1,3), (3,1) | $-1$ |

At the places $1$ to $4$ there is the same number, $-1$. So

$$g^2=4-(\zeta+\zeta^2+\zeta^3+\zeta^4)=4+1=5,$$

because the four arrows in the bracket are the choir without niche $0$, and they add up to $-1$. All the crooked numbers are gone, and what is left has been counted.

![Figure 4. All pairs for five marks. Each cell shows the sign of the pair, and cells of one colour have the same place of a + b.](figs/04-en.svg)

Is it always so? Take any odd prime $p$, and go through the places.

- **Place 0.** Here $b=-a$. The product of the signs of $a$ and $-a$ is the sign of $-1$, whatever $a$ is. Call it $\varepsilon$, a Greek e. There are $p-1$ such pairs, and together they give $\varepsilon(p-1)$.
- **All other places give the same number.** Multiply both parts of each pair by one number $t$ that is not $0$. Two signs change or none, so the sign of the pair remains. The pairs of place $1$ become the pairs of place $t$, and none is lost. So place $t$ has the same sum as place $1$. Call it $c$.
- **The whole table gives 0.** In each row there are as many plus signs as minus signs, because half of the numbers $1$ to $p-1$ are squares. So $\varepsilon(p-1)+c(p-1)=0$, and $c=-\varepsilon$.

And as the arrows $\zeta$ to $\zeta^{p-1}$ always add up to $-1$, we have

$$g^2=\varepsilon(p-1)-\varepsilon\cdot(-1)=\varepsilon p.$$

That holds for each odd prime, and no rope is needed. If $p$ leaves $1$ on division by four, then $-1$ is a square and $\varepsilon=1$. So $g^2=p$. If $p$ leaves $3$, then $g^2=-p$. Squaring doubles the turn of an arrow, so an arrow whose square points to the left must itself point straight up or straight down, and that is what the table says about $3$, $7$ and $11$.

The square does not tell everything. It does not say whether $g$ is $\sqrt5$ or $-\sqrt5$, up or down. In our table it is right or up each time, and it is always so. But this is much harder to prove than all we have done, and we take it on trust. We shall not need it.

## Everybody sings the part of another

What is such a chord good for? Move all niches at once. For $p=5$ let each niche send its echo twice as late, so that $a$ has the arrow $\zeta^{2a}$ but keeps its sign. Niche $1$ now sings the part of $2$, niche $2$ that of $4$, niche $3$ that of $1$, and niche $4$ that of $3$. The sum is

$$\zeta^2-\zeta^4-\zeta+\zeta^3=-(\zeta-\zeta^2-\zeta^3+\zeta^4)=-g.$$

The chord has the same length and points the other way. With $4$ instead of $2$ it does not change at all. The reason is the product of signs. The arrow that used to belong to $2a$ now comes with the sign of $a$. The two signs differ exactly by the sign of $2$. So for each number $b$ that is not $0$ on the dial of $p$, the chord with the arrows $\zeta^{ab}$ is $\left(\frac bp\right)g$. Whoever wants to know if $b$ is a square can hear it: either nothing happens or the chord turns over.

![Figure 5. The chord for five marks, and the chord after each niche has taken the part of its double. It points the other way.](figs/05-en.svg)

With nine marks the art fails. Leave out $0$, $3$ and $6$, which have a common factor with nine. The squares are $1$, $4$ and $7$, and the others are $2$, $5$ and $8$. But $1$, $4$, $7$ stand evenly round the dial, a third of a round apart, and they are silent by themselves. So are the other three. The whole chord is $0$, and $0$ has no length $\sqrt9$. In our reason the step with $t$ breaks: from place $1$ one cannot reach place $3$ and come back, because nothing on the dial with nine marks turns $3$ into $1$.

![Figure 6. Nine marks. The three squares add up to nothing, and so do the three others.](figs/06-en.svg)

## The road so far

![Figure 7. The road so far.](figs/07-en.svg)

::: {.verse}
**The Chord**

| The squares sing as they always did,
|   the others upside down,
| and where the common silence hid
|   a chord comes into town.
|
| It is not nought, it is not four,
|   the rope runs in between,
| but square it, and upon the floor
|   a perfect five is seen.
:::

In the evening Pirrakarr took his hat out of the niche and put it on. From the other side of the valley came one stroke of a bell. It was hard to say if it was applause.

Alice was still at her table. Once she had multiplied the chord by itself, and it had become a plain number. Now she wanted to multiply it by itself again. That would be the power $3$, and three is a prime number too, with a dial of its own. When one takes the chord of $5$ to the power $3$, what does $3$ have to say about it?

## The mathematical secret

> **The arrows:** let $p$ be an odd prime and $\zeta=\cos\frac{2\pi}p+i\sin\frac{2\pi}p$. Then $\zeta^p=1$ and
> $$1+\zeta+\zeta^2+\dots+\zeta^{p-1}=0.$$
>
> **Gauss sum:**
> $$g=\sum_{a=1}^{p-1}\left(\frac ap\right)\zeta^a.$$
>
> **Its square:**
> $$g^2=\left(\frac{-1}p\right)p,$$
> so $g^2=p$ if $p$ leaves $1$ on division by $4$, and $g^2=-p$ if it leaves $3$.
>
> **The shift:** for each integer $b$ that $p$ does not divide,
> $$\sum_{a=1}^{p-1}\left(\frac ap\right)\zeta^{ab}=\left(\frac bp\right)g.$$

The number $i$ is the arrow of length $1$ that points straight up, and $\frac{2\pi}p$ is a $p$-th part of a full round. The sign $\sum$ with $a=1$ below and $p-1$ above says: put $1,2,\dots,p-1$ for $a$ and add. The symbol $\left(\frac ap\right)$ is $1$ or $-1$ and not a fraction.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Equal voices, evenly spaced | The star that is turned and looks the same | Makes sums of arrows vanish |
| Signs of the squares | Two niches without a back wall | Turns silence into the chord $g$ |
| $g^2=\pm p$ | A rope of $2{.}236$ ells | Finds $\sqrt p$ in the dial of $p$ |
| Sort by $a+b$ | Sixteen cells in five colours | Proves it, with nothing but counting |
| The shift | Each niche sings the part of another | Makes the sign of $b$ audible |
| Nine marks | Three voices that are silent by themselves | Shows why $p$ must be prime |

## Think about it

1. Write down the chord $g$ for $p=7$, with its signs. What is $g^2$, and in which two directions can $g$ point?
2. For $p=7$ each niche $a$ takes the part of $3a$. What happens to the chord? And if it takes the part of $2a$?
3. Pirrakarr forgets his hat, and niche $0$ sings too, with a plus sign. What is the length of the chord for $p=5$ now, and why is its square no longer a whole number?

::: {.answers}
**Answers.** 1. The squares on this dial are $1$, $2$ and $4$. So $g=\zeta+\zeta^2-\zeta^3+\zeta^4-\zeta^5-\zeta^6$. As $7$ leaves $3$ on division by four, $g^2=-7$, and $g$ points up or down. Measured, it points up. 2. The number $3$ is no square on the dial of $7$, so the chord turns over and becomes $-g$. The number $2$ is a square, $3\cdot3=9$ stops at $2$, so the chord stays as it is, although each single arrow has moved. 3. The arrow of niche $0$ points to the right and has length $1$, and so the chord has length $1+\sqrt5$, about $3{.}236$. Its square is $1+2\sqrt5+5$, and there $\sqrt5$ remains. The hat is part of the reason: with $0$ in the table the signs would not add up to $0$.
:::

## History notes

**Four years for a sign.** In May 1801 Gauss wrote in his diary that he knew the value of this sum, but he could not prove whether the root had to be taken with plus or with minus. He came back to it for years. On 30 August 1805 the proof was there, and a few days later he wrote to his friend Olbers: "As the lightning strikes the riddle was solved." He could not say himself what had led him to it. The proof was printed in 1811. For the square of the sum one only has to count pairs. For its direction even Gauss had to wait.

*Source: S. J. Patterson, "Gauss Sums", in C. Goldstein, N. Schappacher and J. Schwermer (eds.), The Shaping of Arithmetic after C. F. Gauss's Disquisitiones Arithmeticae, Springer 2007.*

**Squares above our heads.** Satellites of the navigation system GPS send, among other signals, one with the name L1C. Its code is made from a list of $10\,223$ signs, one for each number on a dial with $10\,223$ marks, and the rule is the one of this tale: one sign for a square, the other for the rest. The document that describes the signal calls the list a Legendre sequence. Seven more signs are put into it, at a place that differs from satellite to satellite. A list like this has little in common with itself as soon as it is shifted, just as in our table all places except $0$ have the same small sum.

*Source: IS-GPS-800J, NAVSTAR GPS Space Segment, User Segment L1C Interfaces, 1 August 2022, section 3.2.2.1.1.*
