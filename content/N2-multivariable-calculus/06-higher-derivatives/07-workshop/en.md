---
title: The Warden's Day Off
form: 2
quote: "By noon they had found three uses for me. None of them was lunch."
by: "A plate, formerly round"
---

On the kitchen table lay a note. "I am in the valley until tonight. Please find out which tower is wrong, how large the plate was, and what the ice will do. Do not start a fourth thing." Next to the note stood four small towers of coins, and beside them lay a piece of a plate. Oliver knew how the plate had broken, and he waited until somebody asked him.

Each of the three jobs can be done at your table too. Guess first. The results stand behind the puzzles, under the letters A, B and C.

## The laboratory

### 1. The card on four towers

You need a stiff piece of cardboard, as large as a saucer and with four corners, and some equal coins. Build four towers of 3, 5, 4 and 8 coins, as in the picture, so that each corner of the card lies on one tower. Press on the corners in turn. The card rocks. The snow warden's note asks which tower is wrong.

![Figure 1. The four towers from above, with their numbers of coins. North is at the top.](figs/01-en.svg)

Say your guess aloud: which tower must be changed, and by how many coins, so that the card lies still? Then look for a second answer. How many towers can be the guilty one?

Now a larger building site. Put nine towers in three rows and three columns. In column $x$ and row $y$ the tower gets $x\cdot y$ coins, with $x$ and $y$ from 1 to 3. This needs 36 coins, or sugar cubes if the coins run out. A small card that lies on four neighbouring towers rocks, and if it rests on three of them, a gap of one coin remains under the fourth corner. A large card lies only on the four towers at the outer corners, and the five others must be taken away first. How large is its gap? Guess before you calculate.

### 2. The size of a broken plate

Somebody has to buy a new plate of the same size, and there is only a piece of the old one. The round edge still has about the length of a hand.

Take a whole round plate, and behave as if you had only a piece. Lay it on paper and draw along the edge. Put a ruler so that it touches the curve at one place. From there go 4 centimetres along the ruler. Measure the gap from this mark straight to the curve, at a right angle to the ruler. The ruler is the flat board of 6.4, and the gap is what the flat board misses.

![Figure 2. A piece of a plate and the ruler that touches it. The gap at the way t grows like the square of t.](figs/02-en.svg)

By 6.4 the gap is about $\frac12qt^2$, where $q$ is the bend of the curve at the place where it touches. A round edge of radius $R$ has the bend $\frac1R$ there. Result B says why. So

$$R\approx\frac{t^2}{2\cdot\text{gap}}.$$

Alice measured at 2, 4, 6 and 8 centimetres. Nobody reads a gap more exactly than to about half a millimetre. Which of the four ways will give her the best radius: the shortest, because the formula is made for short steps, or the longest, because there the gap is easy to read? Measure your own plate at all four, and check at the end with the whole plate.

### 3. The quiet pond

On this pond the south bank is warm and has the number 16. On the other three banks it is 0. Inside stand four poles, or nine, if you take the larger pond. At the beginning they are all cold and have the number 0. If you touch a pole, it takes the mean of its four neighbours, as they are at that moment. The others wait. Oliver would begin at the warm bank. Professor Abel would go from row to row, as one reads a book, and Euclid the cat takes the pole that is nearest to its paw.

::: {.play #quiet-pond}
![](figs/03-en.svg)

**Bring the ice to rest. Does it depend on the order of the poles how it ends?** Say your guess aloud, and then touch the poles in any order you like. In the larger pond there is a second thing to guess: which number will the pole in the middle have at the end?

On paper it goes like this. Draw four poles in a square and write 0 at each. South of them write 16 twice, and on the other three sides 0, twice on each side. Choose a pole, cross out its number and write down the mean of the four numbers next to it, rounded to one tenth. Go on until nothing changes any more. Then begin again in another order, or with 16 at all four poles. The rounding can shift the last digit by one, so two ends that differ by 0.1 count as the same. For the larger pond draw nine poles in three rows, with three times 16 in the south and three times 0 on each other side.
:::

## Puzzles

1. Oliver makes a signpost for the ground $f=x^2y$ at the place $(2,1)$. What are the slopes EAST and NORTH, and the four small numbers? What will the two slopes be 0.1 farther east, by the small numbers, and what are they exactly?
2. Three poles stand in a row, each one step from the next. Their heights are 50, 53 and 58. How large is the bend? If it stays the same, how high are the next pole and the pole before the first?
3. Somebody has written down the slopes of a mountain, EAST $2xy+y$ and NORTH $x^2$. Why can there be no such mountain? Change the second rule so that there is one.
4. A sledge run is level up to $x=0$, and after that its height is $x^4$. In which classes is it, and in which is it not?
5. Find the fifth power of 1.1 almost in your head. It is the value of $f=x^2y^3$ at $(1.1,1.1)$, for $1.1^2\cdot1.1^3=1.1^5$. So start at $(1,1)$ and take the step $(0.1,0.1)$. What does the flat board say, and what the bent one?
6. How many labels are there for the fourth derivatives in three directions, and how many lists? What factor belongs to $f_{xxyz}$ in the Taylor polynomial?
7. Is $x^2+y^2-2z^2$ harmonic in space? And $x^2+y^2-z^2$? Look at the bends in all three directions.
8. A round pond has a round island. The bank of the island is the circle of radius 1, and there the ice has the number 0. The outer bank is the circle of radius 4, with the number 10. At rest the number depends only on the distance $r$ from the middle, and its rule is $c\ln r$ with a fixed $c$. Find $c$. At which distance does one find the 5? Show also that $\ln r=\frac12\ln(x^2+y^2)$ is harmonic.

![Figure 3. The round pond from above. The circle with the number 5 is not halfway between the banks.](figs/04-en.svg)

::: {.answers}
**Answers.**

**A. The card.** Opposite corners belong together. North-east and south-west have $8+3=11$ coins, the other two $5+4=9$. A flat card needs two equal sums, because its middle lies halfway between both pairs of corners. So 2 coins are too many in the first pair or too few in the second. Each of the four towers can be the guilty one: take 2 from north-east or from south-west, or add 2 to south-east or to north-west. One can also take one coin from north-east and one from south-west. Even a single coin is enough, if it goes from one pair to the other: from north-east to south-east, for example, and both sums are 10. So the four numbers do not tell which tower is wrong, and Alice wrote that on the note. The number 2 is the wobble of 6.2.

The large card on the nine towers has a gap of $9+1-3-3=4$ coins. That is the sum of the four small gaps, for in this sum each inner tower occurs as often with a plus as with a minus. The ground $xy$ has the mixed derivative 1 everywhere, and the large field has four times the area.

**B. The plate.** Let the radius be $R$ and the gap $g$. Draw the line from the middle of the plate to the place where the ruler touches. From the measured place on the edge go to this line at a right angle. The middle, the foot and the measured place are the corners of a triangle with the sides $R-g$, $t$ and $R$, and it has a right angle. So $(R-g)^2+t^2=R^2$, and from this $R=\frac{t^2}{2g}+\frac g2$. For a small $t$ the last part is tiny. Without it one gets $g=\frac12\cdot\frac1R\cdot t^2$, and that is a bend $\frac1R$.

For a plate of radius 12 the table shows the gap, the radius from the short formula, and the same radius if one has read half a millimetre too much:

| Way t | Gap | Radius by the formula | With half a millimetre too much |
|---:|---:|---:|---:|
| 2 cm | 1.7 mm | 11.9 cm | 9.2 cm |
| 4 cm | 6.9 mm | 11.7 cm | 10.9 cm |
| 6 cm | 16.1 mm | 11.2 cm | 10.9 cm |
| 8 cm | 30.6 mm | 10.5 cm | 10.3 cm |

At 2 centimetres the formula is good, but half a millimetre is almost a third of the gap. At 8 centimetres the half millimetre hardly matters, but the formula itself is wrong by 1.5 centimetres. So 4 or 6 centimetres are the best choice here. If one adds the part $\frac g2$ again, the long way is the best.

**C. The pond.** The order does not matter, as long as no pole is forgotten for ever. In the small pond the ends are 6 and 6 in the south, 2 and 2 in the north. Whoever rounds to tenths and begins with 16 stops at 6.1 and 2.1. Only the rounding makes this difference.

Why must it be so? Let all begin cold. The first pole that one touches can only rise, for it was 0. Each later mean is made of numbers that are as large as the last time or larger, and so no number ever falls. But none can rise above 16. So the steps must become smaller and smaller, and the numbers come as close as one likes to numbers at rest, even if they never quite arrive.

If all begin with 16, no number ever rises, and for the same reason they come close to numbers at rest. By 6.6 two ponds at rest with the same edge are the same inside. So both beginnings lead to the same end. Any other beginning has numbers from 0 to 16. After each touch its numbers lie between those of the cold pond and those of the warm one, and so they must go to the same end too.

In the larger pond the ends are, to one tenth:

| | West | Middle | East |
|---|---:|---:|---:|
| North | 1.1 | 1.6 | 1.1 |
| Middle | 3.0 | 4.0 | 3.0 |
| South | 6.9 | 8.4 | 6.9 |

The 4 in the middle could be known beforehand. Turn the pond by a quarter, and again, and once more, so that each bank is the warm one once. Add the four ponds. Now it is 16 on the whole edge and so 16 everywhere inside. Each of the four ponds gave the middle the same part, and a quarter of 16 is 4.

**The puzzles.**

1\. The slopes are $2xy=4$ and $x^2=4$. The small numbers are $f_{xx}=2y=2$, $f_{xy}=f_{yx}=2x=4$ and $f_{yy}=0$. So 0.1 farther east one expects $4+0.2=4.2$ and $4+0.4=4.4$. Exactly it is $4.2$ and $2.1^2=4.41$.

2\. The climbs are 3 and 5, so the bend is 2. The next climb is 7 and the one before is 1. The heights are 65 and 49.

3\. The slope EAST changes by $2x+1$ for each step to the north, the slope NORTH by $2x$ for each step to the east. By 6.2 both should be the same, for none of them jumps. With NORTH $x^2+x$ it is right, and the height is $x^2y+xy$.

4\. On the right the derivatives are $4x^3$, $12x^2$, $24x$ and $24$. The first three begin with 0, as on the left. The fourth jumps from 0 to 24. So the run is in $C^0$, $C^1$, $C^2$ and $C^3$, and not in $C^4$.

5\. The slopes are 2 and 3, so the flat board says $1+0.2+0.3=1.5$. The bends are 2 and 6, and the mixed derivative is 6. Together they bring $\frac12(2+2\cdot6+6)\cdot0.01=0.1$. The bent board says 1.6. Exactly it is 1.61051.

6\. Four beads and two sticks have $\frac{6\cdot5}2=15$ arrangements. There are $3^4=81$ lists. The label is $(2,1,1)$, its factorial is 2, and so the factor is $\frac12$.

7\. The first one is, for $2+2-4=0$. The second one is not, for $2+2-2=2$.

8\. On the outer bank $c\ln4=10$, so $c=\frac{10}{\ln4}\approx7.21$. Since $\ln4=2\ln2$, one finds $c\ln2=5$. The 5 lies at the distance 2, and not at 2.5. The bend of $\frac12\ln(x^2+y^2)$ to the east is $\frac{y^2-x^2}{(x^2+y^2)^2}$, and to the north the same with $x$ and $y$ exchanged. The sum is 0.
:::

## The notebook of the chapter

| Question | Answer | When to be careful |
|---|---|---|
| 6.1 How does the slope change? | Four numbers tell it: two slopes, each in two directions | They belong to one place only |
| 6.2 Are the two mixed numbers equal? | Yes, both are the wobble of a small field for its area | The mixed derivatives must not jump |
| 6.3 How smooth is a ground? | $C^k$ counts how often one may take derivatives without a jump | To exist is less than not to jump |
| 6.4 Which bent board fits best? | Height, slopes, and half of each of the four small numbers | In general it is good for small steps only |
| 6.5 How to write many terms? | Count how often east and how often north, and divide by the factorials | Far from the place a higher degree can make it worse |
| 6.6 What is at rest? | A function whose bends cancel everywhere. On a net each number is the mean of its four neighbours | Cancelling is not being flat |

Under the table somebody had left room for a poem, and Alice filled it:

::: {.verse}
**What the Signpost Learned**

| The slopes I name are true right here,
| But not at places lying near.
| Four smaller numbers, painted low,
| Will tell you how they change and grow.
|
| Two of the four will always match
| If neither jumps, and that's the catch.
| A bend brings half, because the slope
| Begins with nothing on the rope.
|
| Count north and east, and write the two:
| One label, and no list, will do.
| Where bends add up to nought all round,
| No summit stands on inner ground.
:::

## The next door

In the evening the warden came back with the mail and with a new plate. It was 24 centimetres wide, and Oliver had telephoned the number down to the valley. She read the answers, took away two coins and laid the card on the towers. Then she went to the door, because fog was coming up, and looked for the mountain that one could no longer see.

Up there is a place where the board lies level. The signpost says 0 to the east and 0 to the north, and in the fog that is all one can read from it at first. It may be the summit, and then one can eat one's bread. It may be a hollow, and then one should not stay, for the cold air gathers there. Or it may be the pass, with a way down on both sides and a way up on both others. The four small numbers on the post know something about it. Do they always know enough?
