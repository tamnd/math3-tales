---
title: The Way Down Is the Way Up
form: 2
quote: "The height was right, and the soup was right. Only about the place there were three opinions."
by: "Professor Abel, with a spoon"
---

The order was clear: soup for one, at a height of one thousand metres. Imsoll had heard it from the fog with his own ears. He took the pot, opened the door of the hut, looked at the brass plate that said 1,000 m, and was there. Professor Abel was not.

Then Imsoll remembered that the path is at one thousand metres three times. He went down through the fog to the next such place, 570 metres away, and called. A thistle stood there. He went on to the last one. There sat the professor on a stone, with the height glass on his knee, and it said 1,000 to the metre. By the path it was more than a kilometre from the hut, but the path has many bends, and a voice goes straight.

"Exactly where I told you," he said, and he put the spoon in. The soup had gone cold at the thistle.

::: {.verse}
**Soup for One**

| "I'm at a thousand!" It was true.
|     The soup went out, still hot.
| The door was at a thousand, too,
|     But he was not.
|
| The next place was a thousand high.
|     A thistle stood there, and a snail
| Looked at the pot as it went by
|     And left its trail.
|
| The third one had a man in it,
|     Exactly, as he'd told.
| He took the spoon, and thought a bit,
|     And said: "It's cold."
:::

## From right to left

Let $h(x)$ again be the height of the path at $x$ metres from the bridge. You can write it as a table with the place on the left and the height on the right. Whoever knows the place reads from left to right and gets one height. The professor had asked for the opposite: he gave a height, and he wanted to have a place. That is reading from right to left, and at 1,000 there stood three places:

$$h(1056.25)=1000,\qquad h(1550)=1000,\qquad h(2120)=1000$$

A question with three answers is no order for soup. A table can be read backwards only if on its right side no number comes twice. Then to each height that occurs there belongs exactly one place, and this new function is called the **inverse** of $h$. It is written $h^{-1}$ and read "h inverse".

They made an agreement. In future the professor would shout only from the part of the path above the hollow, that is from $x=1800$ on. There the path has 974 metres, and from there it only goes up, to 1,300 metres at the chapel. No height comes twice on it. So this part has an inverse:

| Height in the shout | 980 m | 1,000 m | 1,100 m | 1,200 m | 1,300 m |
|---|---:|---:|---:|---:|---:|
| Place, about | 1,925 m | 2,120 m | 2,543 m | 2,859 m | 3,200 m |

Whoever takes a square root gives up a piece in the same way. The function $x^2$ has the value 4 twice, at 2 and at $-2$. If we keep only the $x$ from 0 on, one answer is left, and we call it $\sqrt4$.

![Figure 1. On the whole path the height 1,000 leads to three places. Above the hollow, to the right of the grey line, each height leads to one.](figs/01-en.svg)

## Does it have to go up all the time?

A function is **strictly increasing** if each step to the right makes it larger: from $x<y$ follows $h(x)<h(y)$. Then no value can come twice, and there is an inverse. If each step to the right makes it smaller, it is strictly decreasing, and that is just as good.

But is it necessary? Could a clever path go up and down and still never repeat a height? Suppose that it does so, that it is in one piece, and that it has no jump. Then somewhere it goes up and afterwards down, or down and afterwards up. Take the first case. There is a place in the middle that is higher than a place on its left and a place on its right. Choose a height a little below that of the middle, but above the other two. By the theorem of tale 6.1 the path takes this height on the way up. By the same theorem it takes it again on the way down. That is twice. The second case is the same upside down.

So a path in one piece and without a jump repeats no height only if it goes up all the time, or down all the time. For a path with a jump this is false. Go up from 0 to 1, jump to nearly 4, and go down to 3: you have been up and down, and no height came twice.

![Figure 2. Left: a hump without a jump takes some height twice. Right: with a jump one can go up and down and repeat nothing.](figs/02-en.svg)

## A sheet of butter paper

Alice drew the curve of $x^2$, from $x=0$ to $x=1.5$, on the paper in which the butter had come, because one can see through it. The inverse has the two numbers of each point exchanged: from $(1.2,\,1.44)$ it makes $(1.44,\,1.2)$. She folded the sheet along the slanting line through the points $(1,1)$ and $(2,2)$, the line $y=x$, and rubbed. The pencil line came through, and there stood the curve of $\sqrt x$. The inverse is the **mirror image**, and nobody had to calculate it.

![Figure 3. The curve of $x^2$ and its mirror image, the curve of $\sqrt x$. The fold is the dashed line.](figs/03-en.svg)

You can see something else on the paper. If the one curve is steep at a point, the other is flat at the mirror point, and the reverse. On the path this matters to Imsoll. On the steepest piece one metre of height is only about 3 metres of path. Just above the hollow, where the path is almost level, one metre of height is 50 metres of path. If the height glass is wrong by half a metre, Imsoll finds the professor within 2 metres on the steep piece. Above the hollow he has to look over 25 metres, with the pot. Where the ground is level, a height says little about the place.

Oliver had seen the sign $h^{-1}$ and had taken it for "one divided by $h$". He had calculated $\frac{1}{h(1000)}=\frac1{990}$ and had looked for the professor one millimetre from the bridge. The small $-1$ is an unlucky sign, but it is an old one. $h^{-1}(1000)$ is the place where the height is 1,000. For $f(x)=x^3$, $f^{-1}(8)$ is 2, and $\frac1{f(8)}$ is $\frac1{512}$.

## How well must he read?

The path does not jump. Does the way back jump either? If two shouts are almost the same, are the two places almost the same?

Play the bet once more, with the roles of place and height exchanged. Imsoll wants to be wrong by less than 50 metres of path. How well must the professor read? Say the shout belongs to the place 2120, at the height 1,000. Go 50 metres to each side:

| Place | 2070 | 2120 | 2170 |
|---|---:|---:|---:|
| Height | 993 m | 1,000 m | 1,009.2 m |

If the shouted height is between 993 and 1,009.2, then the place is between 2070 and 2170. Why? If it were at 2070 or farther left, the height would be 993 or less, because the path only goes up. On the right it is the same. So the professor may be wrong by less than 7 metres, and Imsoll still finds him within 50. For another allowed error we go to other neighbours, and they always have different heights, one lower and one higher. So one can always answer the bet, and $h^{-1}$ is continuous.

![Figure 4. The bet for the way back. The allowed stretch on the ground gives two heights, and each shout between them leads into the stretch.](figs/04-en.svg)

## Where the bridge was

Read the reason again, and look for the place where we used that the *path* has no jump. We did not use it at all. We used that it goes up all the time, and that there *is* a path 50 metres to the left and to the right.

What happens if a piece is missing? Behind the hut there is a second path. It goes up evenly from 900 metres to 1,000 metres in its first kilometre. Then came a level footbridge over the gorge, one kilometre long. After it the path goes on, from 1,000 metres to 1,100. In spring the river took the bridge, together with the first post, so that the place at 1 kilometre is gone as well. What is left goes up all the time and has no jump. Each height from 900 to 1,100 occurs exactly once. In the list of the heights you do not see that something is missing.

But whoever shouts "999.9 metres" is at 0.999 kilometres, on this side of the gorge. Whoever shouts "1,000 metres" is at 2 kilometres, on the other side. Ten centimetres of height make a difference of one kilometre, and in between there is no way for a man with a pot.

![Figure 5. Left: the path without its bridge has a gap on the ground. Right: its inverse has a jump at 1,000 metres.](figs/05-en.svg)

So what is wrong with the one is wrong with the other too, but it changes its form:

| The path | The way back |
|---|---|
| Jumps over some heights | Has gaps: these heights have no place |
| Has a gap on the ground | Jumps over the gap |
| Is level for a while | Does not exist: one height has many places |

If the path is in one piece, has no jump and goes up all the time, all three are excluded, and the inverse has the same three properties.

## Roots, and instruments

For $x$ from 0 on, $x^3$ is continuous and strictly increasing. It begins at 0 and becomes larger than any number that you name. So by tale 6.1 it takes each value $y\ge0$, and it takes it only once. This place is the **cube root** $\sqrt[3]y$. So the cube root of 10 exists, although no fraction hits it (it is about 2.154), and if you change the 10 a little, the root changes a little. The same is true for each $x^n$, and so for all roots at once. If $n$ is odd, we may even keep the negative $x$, and $\sqrt[3]{-8}=-2$.

It works too when there is no sign for the inverse. $f(x)=x^3+x$ goes up all the time, because both parts do. So the equation $x^3+x=y$ has exactly one solution for each $y$. For $y=2$ it is 1, for $y=10$ it is 2, and for $y=5$ it is about 1.516. The inverse is there, even if nobody has given it a name.

And the height glass? It does not measure a height. It measures how strongly the air presses. The higher you go, the less the air presses, all the time and without a jump, and so the maker of the glass could write heights on its scale. He needed what we needed: always up or always down, and never level for a while. (The pressure changes with the weather too. So one sets the glass anew at a place whose height one knows, for example at a brass plate.)

## The road so far

![Figure 6. When a table can be read backwards. The last box is the case of the gorge.](figs/06-en.svg)

Alice wrote on the back of the butter paper:

::: {.verse}
**The Way Back**

| From place to height the way is plain.
| From height to place you ask in vain
| As long as any height comes twice.
| Keep to one climbing piece: that's nice,
| One place for each. Then fold the sheet
| So that the two old axes meet.
| Now what was steep is lying flat,
| And nothing jumps because of that,
| Unless the bridge is gone. Then stop,
| And do not let the dinner drop.
:::

In the evening the fog sank into the valley, and one could hear the river again. We now know much about a function on a piece of the line: it leaves nothing out, it has a highest place, one rope serves for all of it, and sometimes we can read it backwards. But all this was about *where*. Down there the river was running. "How fast is it just now?" asked Oliver. "Now" lasts no time at all, and in no time the water goes no distance at all. First there is the workshop of this chapter. Then we go down to the river.

## The mathematical secret

> **Inverse function.** If $f$ takes no value twice on its domain $D$, then $f^{-1}(v)=x$ means $f(x)=v$. The domain of $f^{-1}$ is the set of all values of $f$.
>
> **No value twice.** Let $f$ be continuous on an interval. Then $f$ takes no value twice if and only if $f$ is strictly increasing or strictly decreasing.
>
> **Continuity of the inverse.** If $f$ is continuous and strictly increasing on an interval $I$, then its values form an interval $J$, and $f^{-1}$ is continuous and strictly increasing on $J$. The same holds for "decreasing".
>
> **Roots.** For each $n\ge1$ and each $y\ge0$ there is exactly one $x\ge0$ with $x^n=y$, and $\sqrt[n]y$ is continuous in $y$.

How to read the signs: the $-1$ in $f^{-1}$ is not a power. $f^{-1}(v)$ is a place, and $\frac1{f(v)}$ is 1 divided by a number. $\sqrt[n]y$ is read "the $n$th root of $y$". A function that takes no value twice is also called one-to-one, or **injective**.

The proof of the third box, for a place $c$ inside $I$: let $v=f(c)$, and let $\varepsilon>0$ be so small that $c-\varepsilon$ and $c+\varepsilon$ lie in $I$. Then $f(c-\varepsilon)<v<f(c+\varepsilon)$. Take for $\delta$ the smaller of the two distances from $v$. Whoever is nearer to $v$ than $\delta$ has his place between $c-\varepsilon$ and $c+\varepsilon$. If $c$ is an end of the interval, one side is enough.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Inverse | A table read from right to left | From the height back to the place |
| No value twice | Three places for one soup | See whether the way back exists |
| Cut down the domain | Only shout from above the hollow | Make an inverse, as for $\sqrt x$ |
| Mirror | Butter paper, folded at $y=x$ | Draw the inverse, and see steep and flat change |
| Continuous inverse | Two neighbours, one lower and one higher | A small error in the height is a small error in the place |
| Gap and jump | The river took the bridge | Ask first whether the path is in one piece |

## Think about it

1. Somebody hides all of a clock except the hour hand. Can you read the time? And if only the minute hand is left?
2. Which function is the inverse of $x^2$, if one keeps only the $x$ that are at most 0?
3. A function on the piece from 0 to 1 is strictly increasing, but it jumps at $\frac12$. Does it have an inverse? What is the matter with it?

::: {.answers}
**Answers.** 1. With the hour hand, yes, if you know whether it is morning or afternoon. In twelve hours it goes round once, all the time forward, so each position comes once. The minute hand is in the same position twelve times in twelve hours. It tells you the minutes and is silent about the hour. 2. It is $-\sqrt x$. The value 4 now belongs to $-2$, and the curve is the other half of the mirror image. 3. It has one, because no value comes twice. But the numbers that are jumped over have no place, so the inverse has a gap in its domain. Where it has a value, it is continuous, because in our reason we never used that the path has no jump.
:::

## History notes

**The sign with the little one.** In 1813 John Herschel wrote $\cos^{-1}$ for the inverse of the cosine in a paper in London, and a footnote over a whole page explained why. The idea is good: if doing something twice is written with a small 2, then undoing it deserves a small $-1$. A German named Burmann had already had it before him. On the continent of Europe people preferred the name $\arccos$. The two ways of writing still live side by side, and on many calculators the button says $\cos^{-1}$. So each year pupils take it for "one divided by the cosine", as Oliver did with the path.

*Source: "Earliest Uses of Symbols for Trigonometric and Hyperbolic Functions", MacTutor, after F. Cajori, "A History of Mathematical Notations", vol. 2.*

**The height in the steam.** Water boils sooner on a mountain than at the sea, because the air presses less on it. "Hints to Travellers", a book by the Royal Geographical Society for people on long journeys, describes a thermometer for this in 1921. It sits in the steam of boiling water, and since it was used almost only to find heights, it is usually called a hypsometer, from the Greek word for height. The traveller reads a temperature, finds the pressure in a table, and gets the height from the pressure. So he reads two tables backwards, because on the mountain it is the height that sets the pressure, and the pressure that sets the temperature. The book prefers fine thermometers with marks for each fiftieth of a degree. They are needed: one whole degree is about 300 metres of height.

*Source: E. A. Reeves (editor), "Hints to Travellers, Scientific and General", vol. 2, Royal Geographical Society, 10th edition, 1921.*
