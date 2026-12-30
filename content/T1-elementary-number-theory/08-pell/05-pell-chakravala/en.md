---
title: The Wheel That Turns by Itself
form: 2
quote: "If it squeaks, it is thinking. If it is quiet, please wake it."
by: "Card on the handle, in the hand of the middle cousin"
---

They did it with a wheel, said Professor Abel. He meant this as one speaks of the wheel of the year, but the middle cousin trusts everything that turns, and before anybody could explain he had gone to the old mill by the brook. At breakfast he came back with a wheel that he had rebuilt in the night. It had three windows in a row and a handle with numbers round it.

In the first window stood the side of a large field, in the second the side of a small one, and in the third the miss, that is, $x^2-61y^2$. He had set it to $8$, $1$ and $3$, for $64$ is $61$ and $3$ more. If you pulled the handle, the three numbers changed. If you pulled it often enough, he said, a $1$ would come up in the third window.

Oliver found this hard to believe. The pair $(8,\ 1)$ is wrong. It misses by three square metres, and what is wrong one throws away and looks for something better. How can a wheel make a right pair out of a wrong one, and always keep hold of whole numbers?

![Figure 1. The wheel before the first turn and after it. The handle stood at 7.](figs/01-en.svg)

## What the handle does

We remember how two pairs marry. Their misses multiply. So if we want to change the miss $3$, we need a second pair for our wrong one, and we should like to have a choice.

There is a whole row of very cheap pairs: $(m,\ 1)$, with any number $m$. The miss of such a pair is $m^2-61$. This is the number on the handle. The wheel marries $(8,\ 1)$ to $(m,\ 1)$, and by the rule of the wedding the child is

$$(8m+61,\ \ 8+m)\quad\text{with the miss}\quad 3\,(m^2-61)$$

That is no progress so far, for the miss has only grown. But there is a $3$ in it. If both sides of the child can be divided by $3$, then we do that. The squares are then divided by $9$, and the miss too, and what remains is $\frac{m^2-61}3$. The old miss has moved from above the line to below it. This is the whole trick of the wheel: marry, and then make smaller.

The middle cousin considered which number he should put on the handle. The new miss ought to be small. So $m^2$ should lie as near to $61$ as possible, and that is $m=8$. He pulled.

## The wheel jams

There was a groan in the wood. In the third window came a $1$. Oliver shouted. Then a strip of turf fell out of the slot at the bottom, a third of a field wide, and the notary picked it up and asked whom it belonged to.

In the other windows stood $41\frac23$ and $5\frac13$. If one works it out, these two sides do give the miss $1$. But a field that is $41\frac23$ metres long does not count, for the will asks for whole metres, and with fractions it was never difficult.

Here is what the wheel shows for the five numbers on the handle that lie nearest to the root of $61$, which is about $7.8$:

| Handle $m$ | First window $\frac{8m+61}3$ | Second window $\frac{8+m}3$ | Third window $\frac{m^2-61}3$ |
|---:|---:|---:|---:|
| 6 | $36\frac13$ | $4\frac23$ | $-8\frac13$ |
| **7** | **39** | **5** | **−4** |
| 8 | $41\frac23$ | $5\frac13$ | 1 |
| 9 | $44\frac13$ | $5\frac23$ | $6\frac23$ |
| **10** | **47** | **6** | **13** |

With $7$ all is in order: $39^2=1{,}521$ and $61\cdot25=1{,}525$, so the miss is $-4$. With $10$ all is in order too, but the miss is $13$. So the nearest number is not always the right one. The right one is the nearest of those at which the wheel does not jam.

::: {.verse}
**The Wheel Jams**

| He put the handle straight to eight.
|     It gave a dreadful sound.
| The third one shone, the third was great,
|     The first two were not round.
|
| A strip of field came through the slot,
|     One third of it, with peas.
| The lady asked, "Is this a lot?
|     Then sign for it here, please."
|
| So put it back to seven, do,
|     Though eight is nearer. Why?
| The fields that seven rolls to you
|     Are whole, and they are dry.
:::

## One window answers for all

Look down the column in the middle. At $7$ and at $10$ there is a whole number in it, and then there are whole numbers in the whole row. This is lucky for the person at the handle. He need not test three windows. He tests the second, which is the easiest: is $8+m$ a multiple of $3$? The good places on the handle are therefore $1,\ 4,\ 7,\ 10$ and so on, always three further.

![Figure 2. The places on the handle. At the orange ones the wheel turns, and below them stands the new miss. The one nearest to the root is taken.](figs/02-en.svg)

But why should the other windows obey the middle one? Let us write $x$, $y$ and $k$ for the numbers in the three windows, $d$ for the number of fields, and suppose that $k$ divides $x+ym$.

First the third window. It wants $k$ to divide $m^2-d$. We cannot see this at once, but we can see something near it. Multiply by $y^2$ and use that $dy^2$ is $x^2-k$:

$$y^2(m^2-d)=(ym)^2-x^2+k=(ym+x)(ym-x)+k$$

On the right side both parts are multiples of $k$, the first because it contains $x+ym$. So $k$ divides $y^2(m^2-d)$. And now the $y^2$ must go away again. That is allowed if $y$ and $k$ have no factor in common. Suppose that a prime were in both. Then it would be in $x^2=dy^2+k$, so in $x$ as well, and the pair could have been made smaller from the start. If $x$ and $y$ have nothing in common, then $k$ has to divide the other factor, $m^2-d$.

Now the first window. It is made of the two that we know already:

$$xm+dy=m\,(x+ym)-y\,(m^2-d)$$

Both parts are multiples of $k$, and so is the left side. That was all. Each window hands the good news to the next one.

![Figure 3. The good news goes from the second window to the third and from there to the first. Below, the numbers for the first turn with 7 on the handle.](figs/03-en.svg)

The condition has not been put there for ornament. Somebody could start with $(16,\ 2)$. That is our $(8,\ 1)$ taken twice, and its miss is $256-244=12$. Put $10$ on the handle: $16+2\cdot10=36$, and $12$ divides it. The middle window shows a clean $3$. And yet the wheel jams, for in the first there is $23\frac12$ and in the third $3\frac14$. The two sides had a factor in common, and it was enough to spoil everything. The wheel itself never makes such a pair. If it is given sides without a common factor, the new ones have none either, and so it can be turned again.

## Once round for thirteen

What happens if we go on? For sixty-one the numbers soon become long, so the middle cousin first set the wheel to thirteen fields. The root of $13$ is about $3.6$, so he began with $(4,\ 1)$, which misses by $16-13=3$. This time he let it run, and at each turn Alice looked for the good places on the handle and took the one with the smallest result.

| Turn | Handle | First window | Second window | Third window |
|---:|---:|---:|---:|---:|
| start | | 4 | 1 | 3 |
| 1 | 2 | 7 | 2 | −3 |
| 2 | 4 | 18 | 5 | −1 |
| 3 | 4 | 137 | 38 | −3 |
| 4 | 2 | 256 | 71 | 3 |
| 5 | 4 | 649 | 180 | 1 |

After five turns there stood the pair $(649,\ 180)$, which we once found with so much trouble. The sides grow and grow, but the third window remains small. This is due to the handle. The good places on it have the distance $k$, so if $k$ is small, there is always one not far from the root, and then $m^2-d$ is small, and it is divided by $k$ on top of that.

And when we turn the wheel once more, a $3$ comes up, and all misses follow in the same order as before. A method that goes round like this is called cyclic, and the people in India had their own word for it: **chakravala**.

![Figure 4. The third window for thirteen fields. After the 1 comes the 3 with which it began.](figs/04-en.svg)

## Thirteen turns for sixty-one

Then came sixty-one. The third window never showed anything larger than $5$, above zero or below. After six turns it was at $-1$. After thirteen turns there was a $1$ in it, and in the other windows $1{,}766{,}319{,}049$ and $226{,}153{,}980$. The person at the handle had only divided by $3$, $4$ and $5$ all that time.

![Figure 5. The third window for sixty-one fields, from the start to the thirteenth turn. After the −1 the misses come back in the opposite order.](figs/05-en.svg)

It is the same giant that the tower gave, but the tower needed twenty-two floors for it. Alice laid the two lists side by side. Each pair of the wheel is also a pair of the tower. But the wheel leaves out some of them, the first one, $7/1$, then $125/16$, then $1{,}070/137$. Oliver found out which ones. Wherever a $1$ stands on a floor, the wheel does not stop on the floor below it. A one is a very small step, and the wheel takes it together with the one before.

![Figure 6. The 22 floors of the tower for 61. The wheel stops at the 14 blue ones, with the start, and jumps over the 8 white ones.](figs/06-en.svg)

One can save even more. If $-1$ comes up, or $2$ or $-2$, one need not turn on. One squares the pair, as we did with chalk on the barn door, and is finished.

| Fields | Floors of the tower | Turns of the wheel | Turns until one can square |
|---:|---:|---:|---:|
| 13 | 10 | 5 | 2 |
| 61 | 22 | 13 | 6 |
| 67 | 10 | 7 | 3 |
| 103 | 12 | 7 | 3 |

So that was how they did it without a tower. They never needed a decimal of the root, only a neighbour of it on the handle, and the work fits on a slate.

One question the middle cousin did not want to hear. Will a $1$ come for each number of fields? He had tried twenty, and it came twenty times. But twenty times is not a proof, and neither is two thousand. There is a proof that the wheel always arrives. It is long, and we shall not give it here, and shall say so openly. What we have proved is that no turn ever spoils anything: the windows stay whole, for as long as one may turn.

## The road so far

![Figure 7. From a wrong pair to the giant, by small steps.](figs/07-en.svg)

The wheel was put up in the yard, and in the afternoon it was used for churning butter, which it did well, except at $m=8$. The notary read what stood in the windows twice and wrote it down. Beside it she copied the verse with which the middle cousin counts his turns:

::: {.verse}
**Thirteen Turns**

| Don't throw a crooked pair away.
| Go, find it somebody today:
| Some number m, with one beside,
| Will do for bridegroom or for bride.
|
| But first ask window number two.
| If that is whole, the rest is too.
| Of all the places that are right
| Take that which keeps the third one slight.
|
| The sides grow long, the miss stays low.
| Round comes the wheel, and round we go,
| And thirteen turns will bring the one
| That took us half a barn undone.
:::

But she had stopped at the sixth turn. There had been $-1$ in the third window, with the pair $(29{,}718,\ 3{,}805)$. These are sides that a person can still walk along. The large field was then one square metre smaller than the sixty-one, and not larger. Whose will would that be?

## The mathematical secret

> **Theorem (one turn of the chakravala).** Let $x^2-d\,y^2=k$ with $k\ne0$, where $x$ and $y$ have no common factor. Let $m$ be a whole number such that $k$ divides $x+ym$. Then
>
> $$x'=\frac{xm+dy}{|k|},\qquad y'=\frac{x+ym}{|k|},\qquad k'=\frac{m^2-d}{k}$$
>
> are whole numbers, $x'$ and $y'$ have no common factor, and $x'^2-d\,y'^2=k'$.
>
> **The method.** Start with the whole number $x$ nearest to $\sqrt d$ and with $y=1$. In each turn choose among the allowed $m>0$ the one for which $|m^2-d|$ is smallest. Stop when $k=1$.

How to read the signs: $x'$, read "x prime", is the new number in the window of $x$. $|k|$ is $k$ without its sign, so $|{-4}|=4$. "$k$ divides $x+ym$" means that no remainder is left. That the new sides have no common factor follows from $xy'-yx'=\pm1$. That the method always reaches $k=1$ is true, but we have not proved it here.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Marry a wrong pair to $(m,\ 1)$ | The handle | Change the miss instead of beginning again |
| Then divide by the old miss | The child becomes smaller | Keep the miss small while the sides grow |
| Ask the second window only | Good news goes from window to window | Test one number instead of three |
| No common factor in $x$ and $y$ | $(16,\ 2)$ jams the wheel | The condition on which the proof stands |
| The allowed $m$ nearest to the root | Orange places on the handle | Few turns and small divisions |

## Think about it

1. For $67$ fields one starts with $(8,\ 1)$, and the miss is $-3$. Which places on the handle are good, and which of them does one take?
2. After two turns for $13$ there is $-1$ in the third window. How does one finish without turning on?
3. Somebody says: "The wheel has worked for the first two thousand numbers, so it works always." What would you answer? And what do we know for certain about each single turn?

::: {.answers}
**Answers.** 1. $8+m$ must be a multiple of $3$, so $m=1,4,7,10,\ldots$ The values of $m^2-67$ are $-66$, $-51$, $-18$, $33$. One takes $7$ and gets $(41,\ 5)$ with the miss $-18/(-3)=6$. 2. One squares $18+5\sqrt{13}$: $18^2+13\cdot25=649$ and $2\cdot18\cdot5=180$. 3. The number two thousand and one has not been asked. For certain we know that a turn with an allowed $m$ always gives whole numbers without a common factor, and that they fit together. That the wheel arrives needs a proof of its own.
:::

## History notes

**Sixty-one, twice.** In 1150 the Indian mathematician Bhaskara II described the cyclic method. One of his examples was the equation with $61$. He put $7$ on our handle, found the pair $(39,\ 5)$ with the miss $-4$, and then stopped turning. For a miss of $4$ or $-4$ Brahmagupta had already had a short cut. So he reached the pair with $1{,}766{,}319{,}049$ after a single turn. Five hundred years later, in 1657, Pierre de Fermat challenged the mathematicians of Europe, and one of his problems was the same equation with the same $61$. The work from India was unknown to them.

*Source: MacTutor, "Pell's equation".*

**A method without a proof.** Bhaskara II said that the windows become whole together, but he gave no reason. He seems to have known from experience, and not from a proof, that the wheel arrives. There is an argument for this. At $-1$, $2$, $-2$, $4$ or $-4$ he left the wheel and took the short cut. A proof would have shown him that one can also go on turning until the $1$ comes. In the 14th century Narayana wrote a commentary on his book and turned the wheel for $103$ and for $97$. For $103$ the third window shows $-3$, $-6$, $9$ and $2$, and then one can square.

*Source: MacTutor, "Pell's equation".*
