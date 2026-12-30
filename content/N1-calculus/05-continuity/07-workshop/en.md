---
title: The Workshop in the Gauge House
form: 2
quote: "Washing-up is an experiment that has been repeated very often and has never been published."
by: "Oliver, at the sink"
---

On Tuesdays the museum is closed. Then Gelsoth puts a table under the window of the loft, and whoever comes up the ladder may touch everything except the gaps. Today there are three sheets without names on the table. Next to them lie a teaspoon, a sheet of baking paper and a ruler, and Euclid is lying on the instructions.

## The laboratory

### 1. Three sheets without names

Each of the three sheets shows the last hour before noon, and somebody claims for each that the water goes to $240$. Two of the claims are true. Gelsoth names a closeness, and you answer with a window that ends at noon. Whatever you choose, he looks for the worst instant in it.

::: {.play #nameless-sheets}
![](figs/01-en.svg)

**Which sheet has no limit at noon?** Guess first, from the picture. Then choose a sheet and a closeness, and look for a window that wins.

On paper it goes like this. The coloured band in each picture is the closeness of $5$ centimetres. Lay a card on one of the three sheets so that it covers the left part. The strip that stays open, from the edge of the card to noon, is your window. Push the card to the right until you see no piece of the curve outside the band. On one of the sheets you will push until the strip has gone.
:::

This is what comes out. Read it after your guess. Five windows were tried: $60$, $30$, $12$ and $6$ minutes and $36$ seconds. The table gives the largest of them that wins.

| Closeness | Sheet 1 | Sheet 2 | Sheet 3 |
|---:|---:|---:|---:|
| 20 cm | 60 minutes | 60 minutes | 60 minutes |
| 5 cm | 30 minutes | 60 minutes | none |
| 1 cm | 6 minutes | 12 minutes | none |

Sheet 3 is the sheet of the quarrel, and it has no limit. Yet with a closeness of $20$ it wins like the others, because its waves are only $10$ centimetres high. A closeness so generous tells us nothing. With $5$ it loses in every window, because even the narrowest window has room for a whole wave. Sheet 1 looks just as wild. But its waves are the tired ones, and they go to $240$ between their two banks. Sheet 2 is the calm morning of Monday.

### 2. Six drops or six spoons

Cut a circle of baking paper, about as large as a dinner plate, fold it in half and then in half again, and open it into a cone, with three layers of paper on one side and one on the other. Stand it in a glass. Pour in water with a teaspoon, one level spoon after another. After each spoon dip a dry wooden skewer down to the tip, and measure how far it is wet.

Before you begin, guess: will each spoon lift the water by the same amount?

![Figure 1. The cone after one, two, three and eight spoons. The higher the water, the less one more spoon does.](figs/02-en.svg)

| Teaspoons of 5 millilitres | 1 | 2 | 3 | 8 |
|---|---:|---:|---:|---:|
| Level, in cm | 2.4 | 3.1 | 3.5 | 4.9 |
| The last spoon lifted it by | 2.4 | 0.6 | 0.4 | 0.2 |

A cone is narrow at the tip, so the first spoon has to climb high to find room. After $n$ spoons the level is about $2.43\cdot\sqrt[3]n$ centimetres. For one and two spoons that is $2.43$ and $3.06$, so the second spoon lifts the water by $0.63$, although the rounded levels in the table seem to say $0.7$. Your numbers will differ a little.

Now it is a bet. The level may be wrong by $1$ centimetre. How much water may you add by mistake? With eight spoons in it, six more spoons are still allowed. In the empty cone the answer is six drops. (Twenty drops make about a millilitre.) For a closeness of a millimetre even a hundredth of a drop is too much. Is the level then not continuous at the empty cone? It is. For each closeness there is an amount that is small enough, but it is much smaller than one likes. This is the pond with the closed gate once more.

### 3. A ruler above the rain

Take squared paper and draw a line of $10$ centimetres. Its left end is $0$ and its right end is $1$. Above each fraction put a dot, at the height of $10$ centimetres divided by its denominator: the half at $5$ centimetres, the thirds at $3.3$, the fourths at $2.5$, the fifths at $2$, the sixths at $1.7$ and the sevenths at $1.4$. The ends $0$ and $1$ have the denominator $1$, so their dots are at $10$ centimetres. Then draw a small square with sides of $5$ centimetres. Its diagonal is about $7.07$ centimetres long. Lay that off on the line from the left end, and mark the place. It is $\frac{\sqrt2}2$, and this is no fraction, because $\sqrt2$ is none (Chapter 1, "The Landing without a Mark").

Lay the ruler flat across the sheet, with its upper edge above all the dots, and move it slowly down. At each stop count the dots on the upper edge or above it, and measure how far your mark is from the nearest of them, along the line.

![Figure 2. The rain down to the sevenths. The upper edge of the ruler has stopped at 2 centimetres. Eleven drops are on it or above it. The ruler is drawn as if it were glass.](figs/03-en.svg)

| The ruler stops at | Drops on it or above | The nearest one | Its distance from the mark |
|---:|---:|---:|---:|
| 3.3 cm | 5 | 2/3 | 4 mm |
| 2 cm | 11 | 2/3 | 4 mm |
| 1.4 cm | 19 | 5/7 | 0.7 mm |

The height of the ruler is the closeness, and the space up to the nearest drop is the window. However low the ruler stops, the drops above it can be counted, so there is always some space. The mark itself has no drop. Now put the mark at $\frac12$, under the drop at $5$ centimetres. Does this drop count?

If you ask for the limit, it does not. Leave it out, and the ruler shows the limit $0$ as before. If you ask whether the function is continuous at $\frac12$, the drop is the value, and the closeness is measured from there. For a closeness of $1$ centimetre all neighbours would have to hang between $4$ and $6$ centimetres. But near $\frac12$ every other drop is at $3.3$ centimetres or lower. So the function is broken there.

## Puzzles

The first ones can be done standing up. For the last three you should sit.

1. What is the limit of $\dfrac{t^2+5t}t$ at $t=0$? Which window answers a closeness of $0.1$?
2. A sheet follows the rule $3+2t$. Write the card for the wall: which window at $t=0$ answers the closeness $\varepsilon$?
3. Find the limit of $\dfrac{\sqrt x-3}{x-9}$ at $x=9$ without trying any numbers.
4. A function is $x^2+c$ for $x<2$ and $3x$ for $x\ge2$. Which number $c$ makes it continuous at $2$? What kind of break is there for $c=0$, and how large is it?
5. A barrel is $100$ centimetres deep and only fills. How many jumps of more than $7$ centimetres can it have at most?
6. Two functions both have a jump at $0$. Can their product be continuous there?
7. In the rain of points Alice stands at $\frac13$, and Gelsoth names $\frac16$. How many drops between $0$ and $1$ are too high? Which window can she name for the limit $0$?
8. Write a card for the perfect pen, so that the function is continuous at $0$ and at $1$ and at no other time.
9. A function is continuous everywhere, and at each fraction its height is $0$. Can it have another height anywhere else?

::: {.answers}
**Answers.**

1. For $t\ne0$ the fraction is $t+5$, so the limit is $5$. It is wrong by exactly $|t|$, so the window $0.1$ wins.
2. The value there is $3$, and the mistake is $2|t|$. The card says $\delta=\varepsilon/2$.
3. The bottom is $(\sqrt x-3)(\sqrt x+3)$. So for $x\ne9$ the fraction is $\frac1{\sqrt x+3}$, and it goes to $\frac16$.
4. From the left comes $4+c$, from the right $6$. They agree for $c=2$. For $c=0$ there is a jump of size $2$.
5. At most $14$. Fifteen of them would need more than $105$ centimetres, and $14$ jumps of $7.1$ centimetres fit, since they need $99.4$.
6. Yes. Let $f$ be $1$ for $x\ge0$ and $-1$ for $x<0$. Then $f\cdot f$ is $1$ everywhere.
7. Thirteen have a denominator of at most $6$. One of them hangs above $\frac13$ itself and is not asked. The nearest of the others is $\frac25$, at a distance of $\frac1{15}$. This is a window that wins.
8. For example: height $t(1-t)$ if the time is a fraction, height $0$ if not. The factor $t(1-t)$ is $0$ at $0$ and at $1$ and nowhere else. At these two times the squeeze works. At any other time two different heights are left in every window.
9. No. Take any place $a$ and send a walker to it who steps only on fractions. There is one, because every window holds fractions. He reports $0,0,0,\ldots$, so the limit at $a$ is $0$. The function is continuous there, so its value is the limit.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| What belongs into a hole? | The limit: the number to which all neighbours come | The place itself is not asked |
| How is it proved? | For each closeness $\varepsilon$ a window $\delta$, in this order | A table of good windows is no proof |
| How does one find out that there is none? | Two walkers whose reports go to different numbers | Many walkers with one number prove nothing |
| What about a sum, a product, a quotient? | Take the limits of the parts | Not backwards, and not if the bottom goes to $0$ |
| And if a part has no limit? | Squeeze it between two banks that meet | The banks must really meet |
| When is nothing wrong at a place? | The value is there and is equal to the limit | The window can be different at each place |
| What can be wrong? | Removable, jump, essential | If a function only increases, each break is a jump |
| Is a drawing enough? | No, a function is a rule | Some rules cannot be drawn at all |

::: {.verse}
**What the Wire Taught**

| If you want to know the limit,
|     Ask the neighbours, left and right.
| Let the doubter name his closeness,
|     Then you choose your window right.
|
| If you fear there is no answer,
|     Send two walkers out to see.
| One such pair is worth a hundred
|     When the two do not agree.
|
| And if nothing there is wrong,
|     Dry the pen and hang the sheet,
| Wipe the ink up from the table,
|     And then wipe the cat's four feet.
:::

## The next door

The path from the village at $800$ metres up to the pass at $1300$ was still lying in the tray of the perfect pen. It has no jump. "So it goes past $1000$," said Oliver. "Where else should it go?" He looked at the pen while he said this, and then he did not say it again.

Alice tried to find a rule that slips through. She took the height $x^2$, from $x=1$ to $x=2$. It begins at $1$ and ends at $4$, so it ought to pass $2$ on the way. Then she remembered the brass machine and let the function have values at fractions alone. At each of them $x^2$ is continuous, by the product rule. At $\frac75$ its height is $1.96$, a little below $2$. At $\frac{17}{12}$ it is about $2.007$, a little above. And at no fraction at all is it $2$, because $\sqrt2$ is not a fraction.

![Figure 3. The height x² on a line that has only fractions. It comes from below 2 to above 2, and it is never 2. Only a few fractions are drawn, but every window holds some.](figs/04-en.svg)

There it was, a path without a jump that starts below a line and ends above it, and never stands on it. In the country of the fractions one can walk from the village to the pass and never have been at $1000$ metres. What do real numbers have that fractions have not? And is it enough to make sure that nobody slips through?
