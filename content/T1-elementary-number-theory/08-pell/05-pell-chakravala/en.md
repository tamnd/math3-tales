---
title: The Wheel That Turns by Itself
form: 2
quote: "If it squeaks, it is thinking. If it is quiet, please wake it."
by: "Card on the handle, in the hand of the middle cousin"
---

They did it with a wheel, said Professor Abel. He meant this as one speaks of the wheel of the year, but the middle cousin trusts everything that turns. He went to the old mill by the brook, and at breakfast he came back with a wheel that he had rebuilt in the night. It had three windows in a row and a handle with numbers round it.

In the first window stood the side of a large field, in the second the side of a small one, and in the third the miss, that is, $x^2-61y^2$. He had set it to $8$, $1$ and $3$, for $64$ is $61$ and $3$ more. If you pulled the handle, the three numbers changed. If you pulled it often enough, he said, a $1$ would come up in the third window.

Oliver found this hard to believe. The pair $(8,\ 1)$ is wrong. It misses by three square metres. How can a wheel make a right pair out of a wrong one, and always keep whole numbers?

![Figure 1. The wheel before the first turn and after it. The numbers in the windows are blue, and the orange 7 is the place of the handle.](figs/01-en.svg)

## What the handle does

When two pairs marry, their misses multiply. So if we want to change the miss $3$, we need a second pair for our wrong one. There is a whole row of cheap pairs: $(m,\ 1)$, with any number $m$. The miss of such a pair is $m^2-61$. This is the number on the handle. The wheel marries $(8,\ 1)$ to $(m,\ 1)$, and by the rule of the wedding the child is

$$(8m+61,\ \ 8+m)\quad\text{with the miss}\quad 3\,(m^2-61)$$

So far the miss has only grown. But there is a $3$ in it. If both sides of the child can be divided by $3$, then we do that. The squares are then divided by $9$, and the miss too, and what remains is $\frac{m^2-61}3$. This is the whole trick of the wheel: marry, and then divide by the old miss.

The new miss ought to be small, thought the middle cousin. So $m^2$ should lie as near to $61$ as possible, and that is $m=8$. He pulled.

## The wheel jams

There was a groan in the wood. In the third window came a $1$. Then a strip of turf fell out of the slot at the bottom, a third of a field wide, and the notary picked it up and asked whom it belonged to.

In the other windows stood $41\frac23$ and $5\frac13$. If one works it out, these two sides do give the miss $1$. But the will asks for whole metres.

Here is what the wheel shows for the five numbers on the handle that lie nearest to the root of $61$, which is about $7.8$:

| Handle $m$ | First window $\frac{8m+61}3$ | Second window $\frac{8+m}3$ | Third window $\frac{m^2-61}3$ |
|---:|---:|---:|---:|
| 6 | $36\frac13$ | $4\frac23$ | $-8\frac13$ |
| **7** | **39** | **5** | **−4** |
| 8 | $41\frac23$ | $5\frac13$ | 1 |
| 9 | $44\frac13$ | $5\frac23$ | $6\frac23$ |
| **10** | **47** | **6** | **13** |

With $7$ all is in order: $39^2=1{,}521$ and $61\cdot25=1{,}525$, so the miss is $-4$. With $10$ all is in order too, but the miss is $13$. So here is the rule for the handle. First strike out all places at which the wheel jams. Among the others take the one whose square is nearest to $61$.

::: {.verse}
**The Wheel Jams**

| He put the handle straight to eight.
|     It gave a dreadful sound.
| The third one showed a one. But wait:
|     Some broken sides were found.
|
| A strip of field came through the slot,
|     A third of one, with grass.
| The lady asked, "Whose is this plot?
|     I cannot let it pass."
|
| So put it back to seven, do.
|     With eight the sides were split.
| The sides that seven rolls to you
|     Are whole in every bit.
:::

## One window answers for all

Look down the column in the middle. At $7$ and at $10$ there is a whole number in it, and then there are whole numbers in the whole row. So the person at the handle need not test three windows. He tests the second, which is the easiest: is $8+m$ a multiple of $3$? The good places on the handle are therefore $1,\ 4,\ 7,\ 10$ and so on, always three further.

![Figure 2. The places on the handle. At the orange ones the wheel turns, and below them stands the new miss. We take the one whose square is nearest to 61.](figs/02-en.svg)

But why should the other windows obey the middle one? Look at the third window for $m=7$. It wants $3$ to divide $49-61$. Now $61$ is $64-3$, so $49-61=49-64+3=(7+8)(7-8)+3$. The first part contains the $15$ of the middle window, a multiple of $3$, and the second part is $3$ itself.

This works for all numbers. Let us write $x$, $y$ and $k$ for the numbers in the three windows, $d$ for the number of fields, and suppose that $k$ divides $x+ym$.

First the third window. It wants $k$ to divide $m^2-d$. When $y$ is not $1$, we multiply by $y^2$ and use that $dy^2$ is $x^2-k$:

$$y^2(m^2-d)=(ym)^2-x^2+k=(ym+x)(ym-x)+k$$

On the right side both parts are multiples of $k$, the first because it contains $x+ym$. So $k$ divides $y^2(m^2-d)$. And now the $y^2$ must go away again. That is allowed if $y$ and $k$ have no factor in common. Suppose that a prime were in both. Then it would be in $x^2=dy^2+k$, so in $x$ as well. If $x$ and $y$ have no common factor, this cannot be, and $k$ has to divide the other factor, $m^2-d$.

Now the first window. It is made of the two that we know already:

$$xm+dy=m\,(x+ym)-y\,(m^2-d)$$

Both parts are multiples of $k$, and so is the left side.

![Figure 3. The proof goes from the second window to the third and from there to the first. Below, the numbers for the first turn with 7 on the handle.](figs/03-en.svg)

The condition is needed. Somebody could start with $(16,\ 2)$. That is our $(8,\ 1)$ taken twice, and its miss is $256-244=12$. Put $10$ on the handle: $16+2\cdot10=36$, and $12$ divides it. The middle window shows $3$. And yet the wheel jams, for in the first there is $23\frac12$ and in the third $3\frac14$.

The wheel itself never makes such a pair. Multiply the old sides and the new ones crosswise: $8\cdot5-1\cdot39=1$. A number that divides both $39$ and $5$ would have to divide this $1$. It is so at each turn, for $x\,(x+ym)-y\,(xm+dy)=x^2-dy^2=k$, and after the division by the miss there remains $1$ or $-1$. So the wheel can always be turned again.

## Once round for thirteen

For sixty-one the numbers soon become long, so the middle cousin first set the wheel to thirteen fields. The root of $13$ is about $3.6$, so he began with $(4,\ 1)$, which misses by $16-13=3$. Now the miss is sometimes below zero. Then the sides are divided by the miss without its sign, by $3$ and not by $-3$, so that they stay positive. Only in the third window the sign counts. At each turn Alice looked for the good places on the handle and took the one whose square is nearest to $13$.

| Turn | Handle | First window | Second window | Third window |
|---:|---:|---:|---:|---:|
| start | | 4 | 1 | 3 |
| 1 | 2 | 7 | 2 | −3 |
| 2 | 4 | 18 | 5 | −1 |
| 3 | 4 | 137 | 38 | −3 |
| 4 | 2 | 256 | 71 | 3 |
| 5 | 4 | 649 | 180 | 1 |

After five turns there stood the pair $(649,\ 180)$, which we once found with so much trouble. The sides grow and grow, but the third window remains small. This is due to the handle. The good places on it have the distance $k$, so there is always one not far from the root. Then $m^2-d$ is not large, and it is divided by $k$ on top of that.

And when we turn the wheel once more, a $3$ comes up, and all misses follow in the same order as before. A method that goes round like this is called cyclic, and the people in India had their own word for it: **chakravala**.

![Figure 4. The third window for thirteen fields. After the 1 comes the 3 with which it began.](figs/04-en.svg)

## Thirteen turns for sixty-one

Then came sixty-one. The third window never showed anything larger than $5$, above zero or below. After six turns it was at $-1$. After thirteen turns there was a $1$ in it, and in the other windows $1{,}766{,}319{,}049$ and $226{,}153{,}980$. All that time one had only divided by $3$, $4$ and $5$, or by $1$.

![Figure 5. The third window for sixty-one fields, from the start to the thirteenth turn. After the −1 the misses come back in the opposite order.](figs/05-en.svg)

It is the same giant that the tower gave, but the tower needed twenty-two floors for it. Alice laid the two lists side by side. Each pair of the wheel is also a pair of the tower. But the wheel leaves out some of them, the first one, $7/1$, then $125/16$, then $1{,}070/137$. Oliver found out which ones. In the tower for $61$, wherever a $1$ stands on a floor, the wheel does not stop on the floor below it. The floor with the $1$ is only a short step, and the wheel takes it together with the one before. For thirteen, where four ones stand in a row, this rule does not hold.

![Figure 6. The 22 floors of the tower for 61. The wheel stops at the 14 blue ones, with the start, and jumps over the 8 white ones. The small grey numbers count the floors.](figs/06-en.svg)

One can save even more. If $-1$ comes up, or $2$ or $-2$, one need not turn on. One squares the pair, as we did with chalk on the barn door, and is finished.

| Fields | Floors of the tower | Turns of the wheel | Turns until one can square |
|---:|---:|---:|---:|
| 13 | 10 | 5 | 2 |
| 61 | 22 | 13 | 6 |
| 67 | 10 | 7 | 3 |
| 103 | 12 | 7 | 3 |

So that was how they did it without a tower. They never needed a decimal of the root, and the work fits on a slate.

One question the middle cousin did not want to hear. Will a $1$ come for each number of fields? He had tried twenty, and it came twenty times, but that is not a proof. There is a proof that the wheel always arrives. It is long, and we do not give it here. What we have proved is that the windows stay whole for as long as one may turn.

## The road so far

![Figure 7. From a wrong pair to the giant, by small steps.](figs/07-en.svg)

In the afternoon the wheel was used for churning butter, which it did well, except at $m=8$. The notary read what stood in the windows twice and wrote it down. Beside it she copied the verse with which the middle cousin counts his turns:

::: {.verse}
**Thirteen Turns**

| Don't throw a crooked pair away.
| Go, find it somebody today:
| Some number m, with one beside,
| Will do for bridegroom or for bride.
|
| But first ask window number two.
| If that is whole, the rest is too.
| Among the places passing this
| Take that which gives the smallest miss.
|
| The sides grow long, the miss stays low.
| Round comes the wheel, and round we go,
| And thirteen turns will bring the one
| With which the giant's work is done.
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
| Ask the second window only | A chain from window to window | Test one number instead of three |
| No common factor in $x$ and $y$ | $(16,\ 2)$ jams the wheel | The condition on which the proof stands |
| The allowed $m$ with $m^2$ nearest to $d$ | Orange places on the handle | Few turns and small divisions |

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

**A method without a proof.** Bhaskara II said that the windows become whole together, but he gave no reason. He seems to have known from experience, and not from a proof, that the wheel arrives. At $-1$, $2$, $-2$, $4$ or $-4$ he left the wheel and took a short cut. In the 14th century Narayana wrote a commentary on his book and turned the wheel for $103$ and for $97$. For $103$ the third window shows $-3$, $-6$, $9$ and $2$, and then one can square.

*Source: MacTutor, "Pell's equation".*
