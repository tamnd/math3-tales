---
title: The Workshop in the Wash House
form: 2
quote: "I have been empty since six, or since two minutes to six, or since four minutes to six. I do not wish to say more."
by: "The bucket, at the end of the inquiry"
---

The lake stood ankle deep on the floor of the wash house. Under the stone basin a drain leads to the brook, and through this drain the water could have run off. But the basin was full, and the plug was in. So first the basin had to be emptied, and Oliver asked again where one pulls the plug. Professor Abel pointed at the grating in the east wall. A chain runs from the plug under the water to this grating, and its end hangs there, 5 metres from the south wall. The water had been snow an hour before. It was icy, and nobody wanted to wade.

You need a calculator, a bottle with straight sides, a strip of paper, a rubber band and four spoons of the same kind.

## The laboratory

### 1. The hook and the chain

Alice tied a fish hook to a loose cork and a long thread to the hook. The cork can be dropped anywhere along the west wall. The water carries it 3 metres to the east, and on the way it obeys the old rule $y'=y-x$. At the grating the hook must meet the chain, and it catches only if it comes within 10 centimetres of it. If it misses, one pulls it back by the thread, and that costs a cold hand each time. So it is a good idea to calculate first.

::: {.play #hook-chain}
![](figs/01-en.svg)

**Where must the cork be dropped so that it comes to the chain at 5 metres?** Choose a start and a step. The broken line shows what the calculation promises. Then drop the cork and see what the water does.

On paper: begin with a start $y$ at $x=0$ and make steps of 1 metre. In each step the new $y$ is the old $y$ plus $y-x$. After three steps compare with 5, and change the start until it fits. Then look into the table below, where the cork really goes. If your start is not in it, use this: each centimetre more at the start gives 20 centimetres more at the end.
:::

With steps of 1 metre the calculation says 1.125 metres: 1.125, 2.25, 3.5, and then 5. The cork does not come to the chain. It goes through the grating at 6.51, because the broken line stays behind the true curve and the cork is carried farther to the north than the line promised.

| Step | Start by the calculation | Where the cork arrives |
|---:|---:|---:|
| 1 m | 1.125 m | 6.51 m |
| 0.5 m | 1.088 m | 5.76 m |
| 0.25 m | 1.069 m | 5.38 m |
| formula | 1.050 m | 5.00 m |

The starts are rounded to millimetres here. The last column was calculated before the rounding.

The last row comes from the solution $y=x+1+Ce^x$ of 17.1. At $x=3$ it must be 5, so $Ce^3=1$ and $C\approx0.050$. But one gets there without the formula too. Two corks that start 1 centimetre apart arrive 20 centimetres apart. So if the cork arrives 1.51 metres too far to the north, move the start by a twentieth of this to the south, about 7.5 centimetres. That is 1.05 again. In this basin one correction is enough, because the factor 20 is the same for all starts. With other rules one repeats it a few times.

The factor has another side. To meet the chain within 10 centimetres, the hand must be right within half a centimetre. Oliver held the cork, Alice held Oliver, and at the second try the chain rattled. The professor shut off the brook, and the water in the basin began to sink.

### 2. The bottle that runs empty

Make a small hole near the bottom of the bottle and hold it shut with a finger. Stick the strip of paper on the side, with the 0 at the height of the hole. Fill the bottle up to 16 centimetres above the hole and leave the cap off, for the water runs out only if air can come in. Let go over the sink, and make a mark on the strip every half minute. Before that, write down your guess: if a quarter of the water is gone after some time, when will all of it be gone?

The rule is that of the bucket in 17.6: the water falls with a speed in proportion to the square root of its height. For a bottle with $h'=-2\sqrt h$, in centimetres and minutes, the marks would be these.

| Minutes | 0 | 0.5 | 1 | 1.5 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Height in cm | 16 | 12.25 | 9 | 6.25 | 4 | 1 | 0 |
| Root of the height | 4 | 3.5 | 3 | 2.5 | 2 | 1 | 0 |

![Figure 1. The heights lie on a curve, and their roots lie on a straight line. The dashed line shows what one expects from the first half minute.](figs/02-en.svg)

In the first half minute almost a quarter runs out. Whoever goes on like this expects an empty bottle after a little more than 2 minutes, and it takes 4. The heights are hard to continue by eye. Their roots are easy: they lose the same amount in each half minute. So take the root of each of your marks and draw the points. If they lie on a line, extend it to 0 and read off the end. Near the end your marks will leave the line, because the last water only drips. There the rule is no longer the right one.

In the wash house two measurements were enough. When the plug came out, the water in the basin stood 64 centimetres high, and after five minutes 49. The roots are 8 and 7. One goes in five minutes, so eight go in forty.

### 3. Four spoons on a rubber band

Hang one spoon on the rubber band, pull it down a little and let go. Count ten swings and stop the time. Then do the same with a larger swing. After that hang two spoons on the band, and at last all four. What do you expect for four spoons: the same time, twice the time, or four times?

By 17.5 a pull that is in proportion to the distance gives a time that does not depend on the size of the swing. The time goes with the root of the mass. With four times the mass it is twice as long, and with twice the mass $\sqrt2\approx1.41$ times. If one spoon needs 5 seconds for ten swings, two need $5\cdot1.41\approx7.1$:

| Spoons | 1 | 2 | 4 |
|---|---:|---:|---:|
| Ten swings, small or large | 5.0 s | 7.1 s | 10.0 s |

![Figure 2. One spoon with a small and a large swing, and four spoons. The size of the swing does not change the time, and the mass does.](figs/03-en.svg)

Your numbers will be near these and not equal to them. A rubber band has a weight of its own, and its pull is only roughly in proportion to the distance. With a steel spring it fits better. In any case hold a hand under the spoons, for the band can break.

## Puzzles

The puzzles go through the seven tales in their order.

1. Figure 3 shows four direction fields. Which one belongs to $y'=x$, which to $y'=-y$, which to $y'=y^2$ and which to $y'=x+y$? In which of them do two corks keep their distance?
2. Tea has 80 degrees in a room of 20 degrees. After 10 minutes it has 50. When does it have 35, and when 27.5? When is it less than 1 degree warmer than the room?
3. Solve $y'=2xy^2$ with $y(0)=1$ by sorting. How far does the solution go? And what happens with the start $y(0)=0$?
4. A pot holds 10 litres of clean water. In each minute 1 litre of salt water with 2 grams per litre flows in, the pot is stirred, and 1 litre flows out. How much salt is in it after $t$ minutes? When is it half of the final amount?
5. For $y''=-4y$ the start is $y(0)=3$ and $y'(0)=8$. How high does it go, and how long does one round take?
6. In the basin with $y'=y-x$ Alice drops a cork at 0.9 and Oliver one at 1. Why can the two never come to the same place? And why is this possible for $y'=2\sqrt y$?
7. For $y'=-10y$ with the start 1 make Euler steps with $h=0.05$, $h=0.1$ and $h=0.3$. For which steps do the numbers go to 0? Which step gives the wrong impression that all is over at once?

![Figure 3. Puzzle 1. Four fields, each for x and y from −2 to 2.](figs/04-en.svg)

::: {.answers}
**Answers.**

1. A is $y'=-y$: all lines in a row are alike, and they point to the middle from both sides. B is $y'=x+y$: there the lines are alike along slanting rows. C is $y'=x$, where all lines in a column are alike. D is $y'=y^2$: in a row all are alike, and none points down. The distance stays the same in C, because there the rule does not ask for $y$.
2. The difference from the room is halved every 10 minutes: 60, 30, 15, 7.5. So 35 degrees come after 20 minutes and 27.5 after 30. For less than 1 degree one needs $60/2^n<1$. Five halvings are too few, since $2^5=32$, and six are enough, since $2^6=64$. Exactly it is $n>\log_2 60\approx5.9$, and that is after about 59 minutes.
3. From $\frac{y'}{y^2}=2x$ follows $-\frac1y=x^2+C$, and the start gives $C=-1$. So $y=\frac1{1-x^2}$, and it lives only for $-1<x<1$. With the start $0$ one must not divide. There $y=0$ is the solution, for all $x$.
4. In each minute 2 grams come in, and a tenth of the salt in the pot goes out: $y'=2-\frac y{10}$ with $y(0)=0$. The solution is $y=20-20e^{-t/10}$. The final amount is 20 grams, and half of it is reached at $t=10\ln2\approx6.9$ minutes.
5. In 17.5 it was $y^2+(y')^2$. Here the rule has a 4, so we put it before the $y^2$: the slope of $4y^2+(y')^2$ is $8yy'+2y'y''=8yy'-8yy'=0$, and the number does not change. At the start it is $36+64=100$. At the highest place $y'=0$, so $4y^2=100$ and $y=5$. One round takes $\frac{2\pi}2=\pi\approx3.14$. The solution is $3\cos2x+4\sin2x$.
6. The rule of the basin has a rope with $L=1$, because the slopes for two heights differ exactly as much as the heights. So through each place there is exactly one way. If two ways had one place in common, they would be the same way, also at the start. For $2\sqrt y$ there is no rope near $0$. There a film that stays at $0$ and one that rises pass through the same place.
7. The factors of one step are $0.5$, $0$ and $-2$. The numbers go to $0$ if the factor lies between $-1$ and $1$, so for $0<h<0.2$. With $h=0.1$ the value is $0$ after a single step, and the true value is still $e^{-1}\approx0.37$.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| Does this curve obey the rule? | Compare its slope with the slope that the rule demands | At each place, not only at the start |
| Is there a formula? | For $y'=ky$, for time times amount, and with the right factor for $y'+py=q$ | Most rules have none that is made of known functions |
| Is there a tomorrow? | Yes, near the start, if the rule is continuous. We took this on trust | A solution can leave every bound at a finite time |
| Is there only one? | Yes, if the rule has a rope | The empty bucket has none |
| Does a small mistake at the start matter? | Look at how the difference of two solutions changes | In the rain it dies out, in the basin it grows by the factor 20 |
| How do I get near without a formula? | One step, and look again. Half the step, half the error | If the pull is strong, a long step goes wild |

::: {.verse}
**The Week in the Wash House**

| The snow goes slower when it's small,
|     The rumour when it's known.
| The bucket cannot tell at all
|     How long it stood alone.
|
| Two fields, one white, one nearly bare,
|     Come close beneath the rain.
| The pole goes up into the air,
|     Comes down, and starts again.
|
| The lake came in at quarter past,
|     As pencilled overnight.
| We watched the basin sink at last,
|     And all its roots were right.
:::

## The next door

In the evening the floor was dry, and they walked down to the Long River. At the village gate they met Lummane. At five in the morning 200 metres had been missing, and half of the rest each hour makes 2.4 centimetres at six in the evening. "Good evening," said Lummane. "I am expected inside, sooner or later."

They sat down on the bank. On the first page of Alice's notebook stood the question with which the book began: how can one catch a thing that is changing all the time, and how near is near enough? Now the last page was due, and she made one row for each chapter.

| Chapter | It asked | One can say now |
|---:|---|---|
| 1 | Is there a mark at every place of the rope? | Fractions leave holes, and one rule closes them all |
| 2 | When does the walker arrive? | Perhaps never, but what is left falls below any distance that one names |
| 3 | Does the water in the locks come to rest? | What only rises and has a ceiling does, even if nobody knows where |
| 4 | Has an endless sum a total? | Yes, if its partial sums come to rest, and some never do |
| 5 | What should stand at a hole? | The number that all the neighbours come near to, if there is one |
| 6 | Can a path leave out a height? | Not if it has no jump |
| 7 | How fast is it at this instant? | The mean speeds over shorter and shorter times come near to one number |
| 8 | What do the slopes tell about the whole curve? | Somewhere the slope is that of the chord, so a slope of 0 everywhere means no change |
| 9 | Can one copy a curve at one point? | Nearby a polynomial does it, and the error has a bound |
| 10 | How large is a meadow with a crooked side? | One number lies between all sums that are too small and all that are too large |
| 11 | What have slopes to do with areas? | Each undoes the other, if the slope is continuous |
| 12 | Which tool opens which integral? | Every rule for slopes is a tool for areas when it is read backwards |
| 13 | And if no tool fits? | Then one calculates a number and says how wrong it can be |
| 14 | What does a limit of curves keep? | No jump appears if all places come near together |
| 15 | How far can an endless polynomial (a power series) be trusted? | As far as its radius, and there it may be treated like a short one |
| 16 | Where do $e^x$, $\sin$ and $\pi$ come from? | From endless polynomials, with nothing borrowed from pictures |
| 17 | Does a rule of change know tomorrow? | With a start and a rope it knows exactly one, at least for a while |

Oliver found the table too straight for a river. He drew it once more, and this time each chapter flowed into those that need it.

![Figure 4. The 17 chapters as a river. An arrow goes from a chapter to one that uses it. Chapter 17 lies at the mouth. The smaller brooks are left out.](figs/05-en.svg)

So how does one catch a thing that never stands still? In none of the 17 chapters did anybody hold it fast. They calculated something next to it: a fraction, a mean speed, a sum of strips, a polynomial, a broken line. Where they could, they also said how far away from the thing this was at most. Where they could not, they said that too.

How near is near enough? The river does not know, and the one who calculates does not either. The one who asks has to say it. The village needed the time to within a few minutes. The steps of a quarter of an hour came five minutes late, which was too much, and with two looks at each step it was near enough. Another day somebody will need a second. If there is an answer to every such demand, however small, then the thing is caught, although nobody has touched it. That is what a limit is, and slope, area, endless sum and solution are all made with it.

A cork came down the river. Oliver was certain that it was the one he had thrown from the bridge before Chapter 7, and he greeted it. How fast was it now? Alice could have said it to within a hundredth, and she asked him how exactly he needed it. Then it was past the willows.

A brook has one direction to go. But a river is wide and deep, the water beside the bank is slower than in the middle, and a height above the map depends on two numbers and not on one. What is a slope there? That is another book. Lummane, 1 centimetre and 2 millimetres from the gate, said that they would wait for it. Alice shut the notebook. They stayed until it was quite dark, and listened to the river.
