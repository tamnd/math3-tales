---
title: The Night of the Sugar Lamps
form: 2
quote: "The lamp got a cake when it was a year old. In my family one stands on the cake."
by: "The candle in the window"
---

The inspector had asked his question lying down, and he was asleep before anybody could answer. For which of the two is it worth the money to change it early, for the lamp over the door or for the candle in the window? It was past nine. The doors of the town were shut, and nobody could go home.

"We could try it out," whispered Alice. "But quietly."

So they went into the kitchen and took only things that make no noise: sugar, pencils and paper. The tea house has its sugar in one big loaf, and Oliver sawed the cubes himself. The inspector slept through the saw, and so it was counted as quiet. This page tells you what they did that night, so that you can do it too.

## The laboratory

### First experiment: lamps made of sugar

You need $60$ cubes of sugar, a pencil, a tray and a cloth to throw them on. (Dice are good too.) Mark one side of each cube with a cross. Each cube is a lamp now, and each round is a month.

1. Throw all the cubes. A cube with its cross on top has had an accident. Take it away.
2. Count the cubes that are left, write the number down, and throw them again.
3. Do this for twelve rounds.

Before you start, guess two numbers. How many of the $60$ are left after four rounds? And of the cubes that are left then, which share lives through four *more* rounds?

A cube has six sides, so in each round it has an accident with the chance $\frac16$. We assume that the cubes are fair, although Oliver sawed them, and that they do not disturb each other. Then five sixths are left after each round, on average.

| Round | 0 | 1 | 2 | 3 | 4 | 8 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $60\cdot(\frac56)^k$, the average | 60 | 50 | 41.7 | 34.7 | 28.9 | 14.0 | 6.7 |
| One evening | 60 | 48 | 41 | 34 | 29 | 15 | 6 |

(For this page a computer threw the cubes, with the start number 42. Your evening will have other numbers.)

![Figure 1. The tray after 0, 4 and 8 rounds. An empty place is a cube that has had its accident.](figs/01-en.svg)

On this evening $29$ of $60$ cubes lived through the first four rounds, a share of $0.48$. Of these $29$ old cubes $15$ lived through four more, a share of $0.52$. One expects $\left(\frac56\right)^4\approx0.48$ both times. A cube that has survived four rounds is a cube with a cross on one side, and that is all it was at the start.

Rounds are whole numbers, so this is the geometric law of Chapter 5. With more and more looks at smaller and smaller chances it becomes the law of the lamp, as in Tale 6.2.

### The two bills

Does it follow that one should never change a lamp before it goes out? Not yet. An accident in the fog can be expensive, and perhaps one should rather be careful. So let us put prices on it. They are our own invention, and you can take others.

- A new lamp costs $1$ coin, and so does a new candle.
- If one of them goes out by itself, the room is dark, a guest falls over the umbrella stand, and this costs $4$ coins more.
- In both cases a new one is lit at once.

The lamp over the door burns for $10$ months on average and forgets its age. The candle burns out at some moment between $8$ and $12$ hours, all moments alike, so on average it burns for $10$ hours. The two averages are the same number, and they do not help us to choose.

A rule names an age. When the lamp or the candle reaches it, it is changed, even if it still burns. *Find for each of the two the age at which light is cheapest: 100 hours of the candle and 100 months of the lamp.* Guess both ages and write them down. If you read this on a screen, set an age and press the button. If you read it on paper, the lines under the picture tell you how to make the bill.

::: {.play #early-change}
![Figure 2. Candles one after another for 100 hours, each changed at the age of 10 hours if it still burned. The last one is only cut off by the end of the picture. Below are the two sheets for the bills, with the first point on each.](figs/02-en.svg)

On paper: take $1000$ candles and the age of $10$ hours. All of them are bought, for $1000$ coins. Half of them go out before, between $8$ and $10$ hours, and cost $4\cdot500=2000$ coins more. They give $9$ hours of light on average, and the other half gives $10$, together $9500$ hours. So $100$ hours cost $\frac{3000}{95}\approx31.6$ coins. Do the same for the ages $4$, $8$ and $12$. With $1000$ lamps the light is easier to count: Tale 6.2 found $10$ months of light for each accident. That also holds if one changes early, because each month of light has the same danger, whatever the age of the lamp. Before the age of $10$ months $632$ lamps go out. That makes $632\cdot10=6320$ months of light, $1000+4\cdot632=3528$ coins, and $55.8$ coins for $100$ months. Do the same for $3$, $20$ and $30$ months with the table of Tale 6.2, and for a lamp that is never changed early. Draw the points in the two sheets.
:::

### Second experiment: a hand that wants 10 centimetres

You need a pencil, paper and a ruler. The ruler stays in the drawer until the end. Draw a line that is $10$ centimetres long, by eye. Cover it, draw the next one, and go on until you have $30$ lines. Then take the ruler, measure each line to the nearest millimetre, and calculate the mean and the standard deviation.

Guess first: is the mean $100$ millimetres? And how many of your lines will lie within one standard deviation of the mean?

Alice did it. (Here too a computer lent her the hand, with the start number 9.) Her shortest line had $82$ millimetres and her longest $105$. The mean was $95$ and the standard deviation $5.5$.

| Distance from the mean | The hill expects, of 30 | Alice's lines |
|---|---:|---:|
| at most 1 standard deviation | 20.5 | 20 |
| at most 2 standard deviations | 28.6 | 29 |

![Figure 3. Alice's 30 lines in classes of 5 millimetres, and the hill with the mean 95 and the standard deviation 5.5. The dashed line is what she wanted.](figs/03-en.svg)

For so few lines the hill fits not badly, although it expects only about $4$ lines between $85$ and $90$, and there are $7$. But it does not stand over $100$. So her hand makes two kinds of error. One is the spread, and it changes from line to line. The other is a habit: she draws $5$ millimetres too short on average. If one squares all $30$ errors as the inspector does, the average square is $55.5$. Of this, $5^2=25$ belongs to the habit and $30.5$ to the spread, which is the variance. The habit she can cure by aiming at $105$. Against the spread this does not help.

### Third experiment: a pencil that will not settle down

You need squared paper and a pencil that spins well. Spin it on the sheet. When it lies still, its direction gives a line. How far does this line go up while it goes one centimetre to the right? This is its steepness, and if the line goes down, the number is negative. For a line that is nearly upright take a small piece: if it rises $10$ centimetres and goes only $0.5$ to the right, the steepness is $20$. It is the last column of the inspector, for all directions are alike here too.

Spin $20$ times. After $5$, $10$, $15$ and $20$ spins write down the average so far, and also the median so far: put the numbers in order and take the middle one, or halfway between the middle two.

| Spins so far | 5 | 10 | 15 | 20 |
|---|---:|---:|---:|---:|
| Average steepness | 1.14 | 0.71 | 0.39 | 3.42 |
| Median | 1.7 | 0.45 | 0.3 | 0.3 |

(Computer, start number 2.) For fifteen spins the average looked as if it wanted to come to rest near $0$. Then the sixteenth spin pointed almost straight up the sheet, with a steepness of $57.3$.

![Figure 4. The average and the median after each of the 20 spins. The sixteenth spin moves one of them and hardly touches the other.](figs/04-en.svg)

Now a bet. You name a number of drops: $1$, $10$, $100$ or $1000$. So many drops fall on the flower of Tale 6.5, and the average of their steepness is calculated. You win if this average lies between $-1$ and $1$. *With which number do you win at least 90 bets of 100?* Beside it the same bet is made with the errors forwards, and their curve is a hill. Guess for both.

::: {.play #steep-average}
![Figure 5. Two bets side by side. How long do the eight bars become?](figs/05-en.svg)

On paper: take your $20$ spins. How many of the $20$ numbers lie between $-1$ and $1$? Now put them in pairs, the first with the second, the third with the fourth, and so on. Take the average of each pair. How many of the $10$ averages lie between $-1$ and $1$? Has it helped to take two?
:::

## Puzzles

1. The soup is ready at some moment between six o'clock and half past six, all moments alike. At ten past six it is not ready. What is the chance that it is ready by a quarter past six? And how large is the density at six, and how large at ten past six, if one counts the time in hours?
2. Teapots in this house break only by accident, and an old teapot is as good as a new one. Of $1000$ teapots $800$ are whole after a year. How many are whole after two years, and how many after half a year? In which year is the number of whole teapots halved?
3. Buns are meant to weigh $80$ grams. Their weights have a hill with the mean $80$ and the standard deviation $5$. How many of $1000$ buns weigh between $75$ and $90$ grams?
4. The baker opens his shop when the third customer stands at the door. Customers come one by one and by chance, one in $4$ minutes on average. How long does he wait on average, and with which standard deviation? What is the chance that the shop is still shut after $8$ minutes?
5. On the market day the tea house is open from eight to four, and this time five guests came, each at any moment, all moments alike, and without knowing of the others. When does the last of them come, on average? How likely is it that all five were there before noon?
6. Five cups have the errors $+1$, $-2$, $0$, $+1$ and $0$, counted in steps. What is their average error, and what is the fine in coins? Is the fine unusual for the hand of the tea mistress?
7. The inspector wants to save his column. He writes down only the size of each steepness, without the sign, and he crosses out all sizes above $100$. Now the average settles, near $3$. His colleague crosses out only the sizes above $1000$, and his average settles near $4.4$. What have the two gentlemen measured?
8. The computer gives the numbers $U=0.0668$, $0.5$ and $0.9332$. Make from each of them a moment when the kettle sings, the life of a lamp with the mean of $10$ months, and a cup of tea. (The table of Tale 6.3 helps with the cups.)
9. Which law of this chapter would you try first, and what must be true so that it fits? (a) The place of the second hand when you happen to look at a clock. (b) The time until the next shooting star. (c) The time until the tenth shooting star. (d) The error of a good thermometer. (e) The share of a day on which the sun shines. (f) The size of pebbles that have been broken again and again.

::: {.answers}
**Answers.**

1. After ten past six the moment is uniform over the $20$ minutes that are left, so the chance is $\frac5{20}=\frac14$. At six the slice is half an hour long and the butter is $2$ thick. At ten past six a third of an hour is left, and the thickness is $3$.
2. After two years $1000\cdot0.8^2=640$, and after half a year $1000\cdot\sqrt{0.8}\approx894$. After three years there are $512$, after four about $410$. So the half is passed in the fourth year.
3. The weights lie between $1$ step below the mean and $2$ steps above. On the left of $2$ is the area $0.9772$, on the left of $-1$ it is $1-0.8413=0.1587$. The difference is $0.8185$, about $820$ buns of $1000$.
4. The wait is $\mathrm{Gamma}(3,\frac14)$. The mean is $3\cdot4=12$ minutes and the variance $3\cdot16=48$, so the standard deviation is about $6.9$. In $8$ minutes two customers come on average. The shop is shut if at most two have come: $e^{-2}\,(1+2+2)\approx0.68$.
5. The last of five has the law $\mathrm{Beta}(5,1)$ with the mean $\frac56$. Five sixths of eight hours are $6$ hours and $40$ minutes, so he comes at twenty to three on average. All five come before noon with the chance $\left(\frac12\right)^5=\frac1{32}$.
6. The average error is $0$, and the fine is $1+4+0+1+0=6$ coins. The fine for five cups has the law $\chi^2(5)$ with the mean $5$, the variance $10$ and the standard deviation $3.2$. So $6$ coins are nothing unusual.
7. They have measured where they put the line. Each further factor of ten brings nearly the same weight, about $0.73$ on each side of the balance, and without the sign both sides together bring about $1.5$. The more one keeps, the larger the average becomes, without end.
8. The kettle sings at $60\,U$ minutes after eight: 8:04, 8:30 and 8:56. The lamps burn for $-10\ln(1-U)$, that is $0.7$, $6.9$ and $27.1$ months. The areas belong to $-1.5$, $0$ and $1.5$ steps, so the cups hold $188$, $200$ and $212$ millilitres.
9. (a) Uniform from $0$ to $60$, if your look has nothing to do with the clock. (b) Exponential, if the shooting stars come independently and at the same rate all the time. (c) Gamma with $r=10$, under the same conditions. (d) Normal, if many small causes are added and the thermometer has no habit. (e) Beta, because it is a share. Which two numbers it has, only a list can tell. (f) Log-normal, if there were many independent blows and each left a chance part of the size. In all six cases one looks at a list before one believes it.

*The two bills.* The candle costs $25$ coins for $100$ hours if it is changed at $4$ hours, $12.5$ at $8$, $31.6$ at $10$, and $50$ if one lets it burn out. With these prices $8$ hours is the best age: before that one throws away good light, and after that the accidents begin. The lamp costs $78.6$ coins for $100$ months at the age of $3$ months, $55.8$ at $10$, $51.6$ at $20$, $50.5$ at $30$, and $50$ if one never changes it early. In $100$ months of light there are $10$ accidents on average, whatever the rule is, and they cost $40$ coins. An early change prevents none of them. It only adds lamps to the bill.

*The bet on the average.* With the errors forwards one wins about $68$ bets of $100$ with a single drop, more than $99$ with ten, and practically all with a hundred. With the steepness one wins about $50$ of $100$, with $1$, $10$, $100$ and $1000$ drops alike, because the average has the same law as a single steepness. In our $20$ spins $12$ numbers and $5$ of the $10$ pairs were between $-1$ and $1$.
:::

## The notebook of the chapter

Towards four in the morning Alice made one table of the whole chapter. She gave it a column for what each law remembers and one for what it forgets, and Oliver sharpened the pencil.

| Law | What it describes | What it remembers | What it forgets | Take care |
|---|---|---|---|---|
| Uniform | A moment between two fixed ends | The end: each silent minute brings the gong nearer | The start: all moments that are left are alike | The square of it is not uniform |
| Exponential | The wait for an accident | Nothing | Its age | $\lambda$ is the rate, and the mean is $\frac1\lambda$ |
| Normal | Errors around an aim | The aim $\mu$ and the spread $\sigma$ | Everything else about the hand | Look at the list first, there can be two hills |
| Gamma | The wait for guest number $r$ | How many chairs are taken | When those guests came | The variances add, not the standard deviations |
| Beta | Places in an order, and shares | How many come before and after | Which of the guests they were | Two numbers give many shapes |
| Chi-squared | The sum of $k$ squared errors | Only the sum of the squares | Each single error, and its sign | The errors must be independent |
| Cauchy | One error divided by another | The direction of the drop | The distance | It has no mean, but it has a median |
| Log-normal | Sizes made by multiplying | Only the product of all blows | Each single blow, and their order | The mean is larger than the median |

Below it she wrote down the way from one law to all the others. Take a uniform number $U$, go across to the curve $F$ and down to $T=F^{-1}(U)$. The numbers made in this way follow the curve.

::: {.verse}
**Four in the Morning**

| The kettle has one hour to sing
|     And must be done by nine.
| The lamp remembers not a thing,
|     And, old or new, will shine.
|
| Five chairs just count the guests who come,
|     The hill keeps width and place.
| The fine keeps nothing but a sum,
|     And of the signs no trace.
|
| Ask first, before you change a light
|     That burns as well as new:
| "Of all the hours that passed tonight,
|     Which ones still count for you?"
:::

The candle in the window had been lit at nine in the evening. At five in the morning the tea mistress got up, blew it out and lit a new one, although it still burned very well. The lamp over the door she did not touch.

The inspector had woken up. He read the two bills twice, and then he sat for a while on his bench without a word. Under his office, he said at last, there was a cellar full of lamps that had been changed in good time.

## The next door

When the doors were opened, Alice and Oliver walked home along the river. Over the roofs, where the fog was thin, stood a single kite. One could not see who held it.

"How high is it?" asked Oliver, and that was the easy question, because for a height there are curves enough. But the string was tight and hummed. So there was a second number as well: how hard the wind pulled. One could fill a list with a thousand heights and find its curve, and fill another list with a thousand pulls and find the curve of that.

![Figure 6. One kite, one string and two numbers: its height and its pull.](figs/06-en.svg)

Alice went on looking at the string. Both numbers came from the same wind, and both hung on the same kite. If somebody tells you that it is very high today, do you still know as little about the pull as before? To answer this one has to look at both numbers at once, and this chapter has no curve for that.
