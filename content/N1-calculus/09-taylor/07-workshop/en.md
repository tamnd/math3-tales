---
title: Three Jobs before Supper
form: 2
quote: "Lost: one long curve. Please bring back the middle. The rest we can do ourselves."
by: "Card in the window of a copy shop"
---

The copyist had gone to her sister's for two days, and at the shop door hung a card: *Alice and Oliver know everything.* Neither of them had written it. By noon three people had believed the card, and on the counter lay a piece of a plate, a candle, and the drawing of a bell.

All three jobs can be done at a kitchen table. You need a plate, a ruler, a candle, a sheet of paper and a cup of cold coffee.

## The laboratory

### First experiment: how large was the plate?

The first customer had only one piece of the plate, about as long as a hand. The mice had been on the shelf. He wanted to know how large the plate was, so that he could buy a new one before anybody noticed.

Lay a round plate on paper, draw along its edge with a pencil, and take the plate away. Now forget that you know the middle. Put a dot on the curve: this is the nail. Lay the ruler there so that it only touches the curve. Then go along the ruler and measure how far the curve is from it. The customer's piece ends at about $7$ centimetres. With a whole plate you can go farther.

| Along the ruler | Gap for a plate of radius 12 cm | The copy $\frac{x^2}{2r}$ |
|---:|---:|---:|
| 2 cm | 1.7 mm | 1.7 mm |
| 4 cm | 6.9 mm | 6.7 mm |
| 6 cm | 16.1 mm | 15.0 mm |
| 8 cm | 30.6 mm | 26.7 mm |
| 12 cm | 120 mm | 60 mm |

![Figure 1. The ruler touches the piece of the plate at the nail. Four centimetres farther on the gap is about 7 millimetres.](figs/01-en.svg)

At the nail the height is $0$ and the slope is $0$. So the first number that says anything is the bend. In the copy it is divided by $2$. The circle gives us the copy without a derivative. Let $r$ be the radius and $g$ the gap at the distance $x$. In the triangle from the middle of the plate, $(r-g)^2+x^2=r^2$. Multiply out, and $r^2$ goes away on both sides. What is left is $2rg=x^2+g^2$. Divide by $2r$:

$$g=\frac{x^2}{2r}+\frac{g^2}{2r}.$$

The first piece is the copy $T_2$. It is half the bend times $x^2$, so the bend is $\frac1r$. The second piece is what the copy leaves, and near the nail it is tiny, because there $g$ is about as small as $x^2$, and $g^2$ as small as $x^4$.

Now turn the copy round. From one gap you get the radius, $r\approx\frac{x^2}{2g}$. Oliver measured $7$ millimetres at $4$ centimetres, so $\frac{16}{1.4}$, about $11.4$ centimetres. With the second piece it is $\frac{16+0.49}{1.4}$, because $0.7^2=0.49$. That is about $11.8$. The true radius was $12$.

Do it with your own plate and compare. If you read the gap wrong by half a millimetre, the first answer moves between $10.7$ and $12.3$. This mistake is larger than the mistake of the copy. A larger $x$ makes the reading better and the copy worse, so then take the second piece with you.

### Second experiment: a wave in the coffee

The second customer had brought a candle and asked for a wave to put on a tablecloth. Oliver knew a wave, but he had no table of sines. He had the coffee of the copyist, which had been standing there since yesterday.

Wrap a strip of paper once round a candle about $4$ centimetres thick. Hold the candle at a slant, halfway between upright and lying, and dip it into cold coffee for a moment, so that the paper is wet up to a slanted edge. Take it off at once and unroll it. The edge of the stain is a wave.

![Figure 2. The candle is held at a slant of 45 degrees. The coffee makes a slanted, level cut round it. Unrolled, its edge is a wave.](figs/02-en.svg)

It is the true sine. Take the radius of the candle as one unit. The way along the unrolled paper is a way round the candle, so it is an angle $x$. Now look at the round end of the candle. After the angle $x$ you are $\sin x$ to one side of the middle. The cut has a slant of 45 degrees, so each step to the side brings the edge of the stain up by the same step. At $x$ it is $\sin x$ higher than at the start.

Now copy it. Put the nail where the edge rises through its middle height. There the numbers are $0,1,0,-1,0,1$, so the copies are $x$, then $x-\frac{x^3}6$, then $x-\frac{x^3}6+\frac{x^5}{120}$. For a radius of $2$ centimetres Alice calculated this table.

| Along the paper | $x$ | Wave | $T_3$ | $T_5$ |
|---:|---:|---:|---:|---:|
| 1 cm | 0.5 | 0.96 cm | 0.96 cm | 0.96 cm |
| 2 cm | 1 | 1.68 cm | 1.67 cm | 1.68 cm |
| 3 cm | 1.5 | 1.99 cm | 1.88 cm | 2.00 cm |
| 4 cm | 2 | 1.82 cm | 1.33 cm | 1.87 cm |
| 6 cm | 3 | 0.28 cm | −3.00 cm | 1.05 cm |

Draw the copies onto the stain with a pencil, and mark where you can first see a gap. A pencil line is about half a millimetre wide. The straight line $T_1$ leaves the wave by that much after $1.1$ centimetres, $T_3$ after $2.5$, and $T_5$ after $4$.

![Figure 3. The edge of the stain in brown and the three copies on it. The marks show where each copy is wrong by the width of a pencil line.](figs/03-en.svg)

You could go on like this once round the candle. It does not matter how far from the nail you want to go. At first more numbers can make a far place worse, but with enough of them the copy fits there too.

### Third experiment: the bell that would not be copied

The third customer was the bell-founder. He was content with his five numbers, but now he wanted the whole bell. His drawing showed the curve $\frac1{1+x^2}$, and only its top was still clear. Alice found this the easiest job of the day, because she had more than five numbers. With $q=-x^2$ the slide of the first tale, $1+q+q^2+\dots$, gives at once

$$\frac1{1+x^2}=1-x^2+x^4-x^6+\dots$$

The bell has no wall. It is smooth everywhere, never higher than $1$, and it runs out gently on both sides. So she ordered more and more pieces, and she promised it for four o'clock.

::: {.play #copies-of-the-bell}
![Figure 4. The bell in grey and its copies of degree 4 and degree 10 in blue. Near the nail they hold on to the bell. They leave it before the dashed lines, and outside they fly off.](figs/04-en.svg)

**How far from the nail can a copy of the bell come within a hundredth, if you may take as many numbers as you like?** Guess first. Then try the places $0.5$, $0.8$, $1$ and $1.2$.

On paper it goes like this. At the place $x$ start with $1$, subtract $x^2$, add $x^4$, subtract $x^6$, and write down each sum. Beside it write the true height $\frac1{1+x^2}$. At $0.5$ your first sums are $1$, $0.75$, $0.8125$ and $0.7969$, and the truth is $0.8$. Now do the same at $1$ and at $1.2$.
:::

Read on when you have tried.

| Place | Bell | $T_4$ | $T_{10}$ | $T_{20}$ | Within a hundredth from |
|---:|---:|---:|---:|---:|---|
| 0.5 | 0.80 | 0.81 | 0.80 | 0.80 | degree 6 |
| 0.8 | 0.61 | 0.77 | 0.57 | 0.61 | degree 18 |
| 0.9 | 0.55 | 0.85 | 0.40 | 0.61 | degree 38 |
| 1 | 0.50 | 1 | 0 | 1 | never |
| 1.2 | 0.41 | 1.63 | −3.24 | 23.04 | never |

Below $1$ more numbers help, but near $1$ one needs very many. At $1$ the sums jump between $1$ and $0$, and the truth is exactly in the middle. Beyond $1$ each new piece makes it worse. The reason can be seen in what is left over. For an even $n$ the mistake has the size

$$\frac{x^{n+2}}{1+x^2}.$$

The bottom stays the same, whatever $n$ is. So the power on top decides alone: below $1$ it dies away, at $1$ the mistake is always one half, and above $1$ it grows without end.

With the slide one could see what stopped the copies: the wall at $1$. With the bell nothing is to be seen on the whole line. There is a wall all the same. It stands where $1+x^2$ is zero, thus at numbers whose square is $-1$, and these do not lie on our line but beside it, at the distance $1$ from the nail. This we can only say here and ask you to take on trust, because such numbers need a second direction.

What did Alice do at half past three? She put in a second nail at $1$. The two numbers beside the line are farther from it, at the distance $\sqrt2$, about $1.4$. So the copies from there are good up to about $2.4$, and for the rest she put in a third nail. The founder came at four and did not find the seam.

## Puzzles

1. A curve is a polynomial of degree at most $3$. Its scrap comes from the nail at $2$ and says: height $1$, slope $0$, bend $-6$, third number $12$. Which curve is it? Is the nail on a hill, and is this the highest place of the curve?
2. Find $\cos0.1$ without a machine, with a promise. How many digits after the point are certain?
3. Find the cube root of $1010$ with a pencil. How wrong can you be at most?
4. Hollow, hill or shelf at $0$? First $\sin x-x$, then $\cos x-1+\frac{x^2}2$.
5. Near $0$, which of these are right, whatever pieces you take out of the baskets? a) $x\cdot o(x^2)=o(x^3)$. b) $x^2=o(x^2)$. c) $o(x)+o(x^3)=o(x^3)$. d) $x^3=o(x^2)$.
6. Where does $\frac{e^x-1-x}{x^2}$ go when $x$ goes to $0$? And $\frac{\cos x-1+\frac{x^2}2}{x^4}$?
7. A pocket machine that cannot do powers uses $\frac{1+x/2}{1-x/2}$ for $e^x$. Up to which number do both curves have the same scrap at $0$?
8. Find ten different curves whose scrap at $0$ holds only zeros.

::: {.answers}
**Answers.**

1. The pieces are $1$, $0$, $-\frac62(x-2)^2$ and $\frac{12}6(x-2)^3$, so $1-3(x-2)^2+2(x-2)^3$. A polynomial of degree at most $3$ is equal to its copy $T_3$. The bend is negative, so the nail is on a hill. But at $4$ the height is $1-12+16=5$. The hill is only the highest place near the nail.
2. $1-\frac{0.01}2=0.995$. This is also $T_3$, because the third number is $0$. All derivatives of the cosine stay between $-1$ and $1$, so the mistake is at most $\frac{0.1^4}{24}$, less than $0.0000042$. The true value lies between $0.995$ and $0.9950042$, since the next number is positive on the way. So five digits are certain: $0.99500$.
3. $\sqrt[3]{1010}=10\sqrt[3]{1.01}$, and with the nail at $1$ the numbers of the cube root are $1$, $\frac13$ and $-\frac29$. The copy is $T_2=1+\frac{0.01}3-\frac{0.0001}9$. That gives $10.0332222$. The third derivative is $\frac{10}{27}$ at $1$, and beyond $1$ it is smaller. So the mistake is at most $10\cdot\frac{10}{27\cdot6}\cdot0.01^3$, less than $0.0000007$.
4. For $\sin x-x$ the height, the slope and the bend are $0$, and the third number is $-1$. The first number that is not zero has an odd place, so it is a shelf. For the second curve the first number that is not zero is the fourth, and it is $1$. Even place and positive: a hollow.
5. a) is right. b) is wrong, because $x^2$ divided by $x^2$ stays $1$. c) is wrong: $x^2$ is $o(x)$, and it is not small beside $x^3$. The coarser piece decides, so the sum is $o(x)$. d) is right.
6. Put the copies in. The top of the first is $\frac{x^2}2+o(x^2)$, so it goes to $\frac12$. The top of the second is $\frac{x^4}{24}+o(x^4)$, so it goes to $\frac1{24}$.
7. The fraction is $\bigl(1+\frac x2\bigr)\bigl(1+\frac x2+\frac{x^2}4+\frac{x^3}8+\dots\bigr)=1+x+\frac{x^2}2+\frac{x^3}4+\dots$. The horn has $\frac{x^3}6$ in this place. So height, slope and bend are the same, and the third number is not. At $0.2$ the fraction gives about $1.2222$, and the horn is about $1.2214$ high.
8. Take the floor of the dance hall $f$, and then $2f$, $3f$ and so on up to $10f$. All derivatives at $0$ are only multiplied by the same number, and zero stays zero.
:::

## The notebook of the chapter

After closing time Alice wrote the chapter on the back of the card from the door.

| The question | What the chapter answers | What to watch out for |
|---|---|---|
| Which copy fits best at the nail? | $T_n$, with the pieces $\frac{f^{(k)}(a)}{k!}(x-a)^k$. It has the same numbers as the curve up to $n$. | Good near the nail. Farther out nothing is promised yet. |
| How wrong can it be? | At most $\frac{M\lvert x-a\rvert^{n+1}}{(n+1)!}$, if $M$ is a cap for the derivative of order $n+1$ on the way. | Without a cap no signature. |
| How many digits are certain? | Those that both ends of the interval share. | The rounding makes mistakes too. |
| Hollow, hill or shelf? | The first number after the slope that is not zero decides. Even place: hollow or hill. Odd place: shelf. | Only if the slope is zero, and only near the nail. |
| What may be swept away? | $o(h^n)$: whatever is small beside $h^n$ when $h$ goes to $0$. | The basket names no size for a given $h$. |
| Does one point know the whole curve? | A polynomial, the horn and the wave: yes. In general: no. $R_n(x)\to0$ decides. | No copy of the bell reaches beyond $1$. The copies of the floor stay at zero. |

::: {.verse}
**Closing Time**

| We keep the nail. We keep a sheet
|     With numbers, row by row.
| From these we draw your curve complete,
|     As far as copies go.
|
| The corner says how wrong we are
|     At most, and it is signed.
| But if you want it copied far,
|     Then tell us first its kind.
:::

## The next door

The copyist came back on the evening of the second day. She read the card, drank a little of the coffee, and asked no questions.

But the landlord of the dance hall had left a letter. He still wanted to know how many carriages fit on his meadow, the one with the brook. For a carriage he reckoned one square. Alice drew the meadow on squared paper and counted $40$ squares that lay wholly inside. Oliver counted all squares that he needed to cover it, and he came to $54$. Then they drew the squares half as wide, and four small ones counted as one. Now it was $43.5$ and $51.25$.

![Figure 5. The meadow with the brook. Dark squares lie wholly inside. The light ones are needed as well, if nothing is to stay uncovered.](figs/05-en.svg)

The one number had grown and the other had fallen. Somewhere between them was the size of the meadow. Will the two meet, if the squares become smaller and smaller? And what is it that they meet at?
