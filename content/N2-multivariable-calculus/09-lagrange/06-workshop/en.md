---
title: The Last Bench
form: 2
quote: "Today I went round the hut three times and climbed more than three thousand metres. I am as high as this morning."
by: "The postman, about the round path"
---

The engraver had become careful. On the plate of the last bench stood only the word HERE.

The bench was meant for the round path that the mender of paths had laid about the hut the evening before. Her train left at noon, and it was seven o'clock in the morning. Oliver carried the bench, Alice the map and Professor Abel the sandwiches, and nobody could say where HERE was.

So this is a morning with three experiments and eight puzzles for the platform. The notebook has to be finished before the train comes.

## The laboratory

### Six places and one bench

The round path has the hut in its middle. Everywhere on it one is $\sqrt3$ kilometres from the hut, or about $1.73$. The summit at $(1,1)$ is only $\sqrt2\approx1.41$ kilometres away, so the path runs round behind it. As everywhere on this map, the height in metres is

$$h(x,y)=1200+100\,(3x-x^3+3y-y^3)$$

Angles are counted from the east, counterclockwise: $0°$ is due east of the hut and $90°$ due north. Where does the bench belong? Guess an angle first and write it down. Then start walking.

::: {.play #round-walk}
![Figure 1. The round path on the map of the hut, with a contour line for every 50 metres. The walker stands at 200°. The blue line joins all places that are as high as hers, $986$ metres.](figs/01-en.svg)

**The round walk.** Walk round the hut and put the bench on the highest place of the whole path. The line under the picture tells you the height, and whether the next metre leads up or down. When you are content, press "My bench stands here". *On paper:* put a finger on the black point in the picture and follow the path. While the path crosses one contour line after another, it climbs or falls. At some places it comes near the next line, or just touches it, and then turns from climbing to falling or from falling to climbing. Make a pencil dot at each of these places. Then read the two numbers of each dot at the edge of the map and calculate its height.
:::

On paper you should find six dots. At each of them the path has the same direction as the contour line, and the arrow of the height stands square to the path. The arrows do not tell which of the six is the highest.

Oliver ran his finger along the path on the map and had found a place for the bench after two minutes. Alice's finger went all the way round, and that took ten minutes. She came to another place than Oliver. Which mistake can one make in two minutes? The heights of all six places stand with the answers of the puzzles.

### A loop of string

For this you need a piece of string, four pins and a sheet of paper with squares of one centimetre. Tie the string to a loop that is $40$ centimetres long. Stretch it with the four pins into a rectangle, and count the squares inside. The loop is the constraint: two neighbouring sides always make $20$ centimetres together.

Which rectangle holds most? And how much more would it hold, if the two sides together had $21$ centimetres? Guess both before you read on.

| Sides in cm | 1 and 19 | 5 and 15 | 8 and 12 | 10 and 10 |
|---|---:|---:|---:|---:|
| Squares inside | 19 | 75 | 96 | **100** |

![Figure 2. Four rectangles with the same loop round them. The numbers are the squares inside.](figs/02-en.svg)

With the sides $x$ and $y$ the area is $xy$, and its arrow is $(y,x)$. The constraint $x+y=20$ has the arrow $(1,1)$. They lie on one line only for $x=y=10$, and the number between them is $10$. So for one centimetre more the price promises about $10$ squares more. Tie a loop of $42$ centimetres and count: $10.5\cdot10.5=110.25$. The promise was good to a quarter of a square.

Then Euclid came and lay down in the loop. The pins fell over, and the string went round him as it liked. So pull out the pins, push the loop of $40$ centimetres from inside until it is as round as a plate, and count once more. Now there are about $127$ squares in it.

The multiplier has not made a mistake. It found the best of all **rectangles**, because that was what we had asked. With the four pins we had forbidden all other shapes ourselves, and the multiplier cannot know that there is a better one among them. That no shape at all holds more than the round one is true, but here we only take it on trust.

### A marble that leans

The goat looked for the highest place. A marble looks for the lowest, and we can watch it at a fence too. Take a round bowl, a marble and a piece of cardboard. Cut the lower edge of the cardboard so that it follows the bowl, and put it upright into the bowl, $6$ centimetres beside the middle. Let the marble go on the outer side. It would like to go to the middle, and the cardboard is its fence.

At which place of the cardboard will it come to rest? And what will it do if you push the fence slowly to the middle and beyond?

![Figure 3. The bowl from the side and from above. In the first two pictures the marble leans on the cardboard. In the third the cardboard has passed the middle, and the marble lies free at the lowest place.](figs/03-en.svg)

It rests where the cardboard is nearest to the middle. There the cardboard touches one of the circles of equal height. Put the cardboard in crooked, and the marble rolls along it to the new nearest place. The shortest line from the middle to the cardboard ends there, and it meets the cardboard at a right angle, like the pipe at the stream in the fourth tale.

Real bowls have no formula, but one can be drawn that rises by $\frac1{20}(x^2+y^2)$ centimetres at the distance $\sqrt{x^2+y^2}$ from its middle. If we count the marble as a point, it has these numbers:

| Cardboard | 6 cm before the middle | 4 cm before it | 2 cm before it | at the middle | beyond it |
|---|---:|---:|---:|---:|---:|
| Height of the marble in cm | 1.8 | 0.8 | 0.2 | 0 | 0 |
| Steepness of the bowl there | 0.6 | 0.4 | 0.2 | 0 | 0 |

The last row is the price of the fence. If the cardboard stands at $4$ centimetres and is moved by a small piece towards the middle, the marble sinks by about $0.4$ times this piece.

In the fifth tale the price at a **lowest** place was $0$ or less, and here it stands without a minus sign. The reason is what we count. The height of the marble changes by $-0.4$ for each centimetre, so for the height the price is $-0.4$. We have counted how much **depth** the marble gains, and the depth is **greatest** at this place. So for the depth the price is $0.4$.

Your finger can feel this number behind the cardboard. In a bowl without friction the marble presses on its fence with $0.4$ times its own weight. Near the edge of the bowl it presses harder. When the cardboard has passed the middle, it does not press at all. Then the fence is not touched, and its price is $0$, as the line $\lambda\,(g-c)=0$ says.

## Puzzles

1. At some place on a mountain the arrow of the height is $(30,-40)$. A path runs through this place in the direction $(4,3)$ and goes on beyond it on both sides. Can it be the highest place of the path? And what if the path runs in the direction $(3,4)$?
2. Figure 4 shows a round hill with its contour lines and a trail from $A$ to $E$. Which of the five places is found by looking for a touching? Which is the highest of the trail, and which is the lowest?
3. A farmer has $40$ metres of fence and a long straight wall. He fences in a rectangle that needs no fence along the wall. Which is the largest, and about how much does one more metre of fence bring?
4. An open box without a lid is to be made from $12$ square decimetres of cardboard. Its bottom has the sides $x$ and $y$, and its height is $z$. Which box holds most?
5. Oliver looks for the highest and the lowest value of $x+y$ on the curve $xy=1$. The equations give him the places $(1,1)$ and $(-1,-1)$. "So the highest value is $2$ and the lowest is $-2$," he says. Try the place $(10,\frac1{10})$. What has he forgotten?
6. If a fence has a price above $0$, the goat touches it. Is the opposite true too: does a fence that the goat touches always have a price above $0$? Think of the fence $x+y\le2$ on the map of the hut.
7. Two places on a path are both touched by contour lines, one at the height of $900$ metres, the other at $1000$. Must the higher one be a highest place, at least among its neighbours?
8. Calculate the number $\lambda$ for the place of the last bench, with the constraint $x^2+y^2=3$. What does its sign mean? Where would the goat stand if the round path were the fence of a field?

![Figure 4. A round hill and a trail. At B the trail runs level for a moment, and at C and D it has sharp corners.](figs/04-en.svg)

::: {.answers}
**Answers.** The round walk. The six places lie at about these angles:

| Angle | 45° | 111° | 159° | 225° | 291° | 339° |
|---|---:|---:|---:|---:|---:|---:|
| Height in metres | **1567** | 1100 | 1300 | 833 | 1300 | 1100 |

![Figure 5. The height along the whole round. Three tops, three low places, and one of the tops is the highest.](figs/05-en.svg)

The bench belongs at 45°, at about $(1.22,1.22)$. Oliver had started at the black point, in the direction in which the path climbed, and had gone on as long as it climbed. At 159° it began to fall, and there his finger stopped, $267$ metres too low. He had found a local maximum. To know which top is the highest, one has to compare all of them, and there are three. The place at 45° is not hard to hit: whoever misses it by 4° loses less than $5$ metres.

If you want to check the table, call the sum $x+y$ by the name $u$. On this path $xy=\frac12(u^2-3)$, and the height becomes $1200+50\,(u^3-3u)$. The sum $u$ itself lies between $-\sqrt6$ and $\sqrt6$. The slope of $u^3-3u$ is $3u^2-3$, and it is $0$ for $u=1$ and $u=-1$. Each of these values belongs to two places on the path, which makes four. The other two are the ends of the range: $u=\sqrt6$ at 45° and $u=-\sqrt6$ at 225°.

1. Yes, it can, because $30\cdot4-40\cdot3=0$: the arrow is square to the path. In the direction $(3,4)$ the product is $90-160=-70$. So the path falls there, and if one walks it backwards, it climbs. Since it does not end there, that place is not the highest.

2. Only $B$, where the trail touches a contour line. The highest place is $D$, a sharp corner, and no touching tells you so. The lowest is $A$, the beginning of the trail, at $100$ metres. The other end $E$ lies a little below the line of $140$. At $C$ the trail has only a low place among its neighbours. So with ends and corners one must look for oneself.

3. Let $x$ be the side that stands out from the wall, and $y$ the side along it. The constraint is $2x+y=40$ with the arrow $(2,1)$, and the area has the arrow $(y,x)$. So $y=2\lambda$ and $x=\lambda$, and $4\lambda=40$. The rectangle has the sides $10$ and $20$ metres and holds $200$ square metres. It exists, since $x$ runs from $0$ to $20$ and the area is $0$ at both ends. One more metre brings about $10$ square metres. Exactly it is $10.125$.

4. The constraint is $xy+2xz+2yz=12$, and the volume is $xyz$. The equations are $yz=\lambda(y+2z)$, $xz=\lambda(x+2z)$ and $xy=\lambda(2x+2y)$. Multiply the first by $x$ and the second by $y$. The left sides are equal then, so $2xz=2yz$ and $x=y$. The third now says $x=4\lambda$, and the second $z=2\lambda$, so $z=\frac x2$. Then $3x^2=12$. The bottom is a square with sides of $2$ decimetres, the height is $1$, and the box holds $4$ cubic decimetres. That there is a largest box at all we take on trust here.

5. At $(10,\frac1{10})$ the value is $10.1$, and it can be as large as one likes. The curve goes on for ever and does not lie in a bounded field, so nobody had promised a highest value. In truth $2$ is the smallest value on the branch with positive numbers, and $-2$ the greatest on the other branch. The first step of the method is to ask whether a best place exists.

6. No. The fence $x+y=2$ runs exactly over the summit. The goat stands at $(1,1)$ and touches it, but the ground is level there, and the price is $0$. The equation $\lambda\,(g-c)=0$ allows that both factors are $0$.

7. No. It can also be a low place between two higher pieces of the path, or a place where the path runs level for a moment and then climbs on. On the round path the low places at 111° have $1100$ metres, and another path may have a top at $900$.

8. The place is $(a,a)$ with $a=\sqrt{1.5}$. The arrow of the height has the two numbers $300(1-1.5)=-150$, and that of the constraint has $2a\approx2.45$. So $\lambda\approx-61.2$. A wider round path would have a lower best place, because it would lead still farther behind the summit. For a field with $x^2+y^2\le3$ a highest place on the fence would need $\lambda\ge0$. So the goat does not stand at the fence. She stands on the summit, inside the field, and looks down on the bench.
:::

## The notebook of the chapter

| Tale | The question | The answer | Where it stops |
|---|---|---|---|
| 9.1 | Where is the highest place of a path? | Where the path touches a contour line, and the two arrows lie on one line | At ends and sharp corners one must look for oneself |
| 9.2 | What is the number between the arrows? | A price: how fast the best value grows when the constraint is loosened | It holds only for the first small piece |
| 9.3 | And if there are two constraints? | The arrow is mixed from the arrows of both, and each gets its own number | The arrows must be independent |
| 9.4 | What can be found with it? | The largest box, the shortest way, the eigenvalues of a symmetric matrix | The equations also give false places, so compare |
| 9.5 | And if one may stand inside the fence too? | No price is negative, and a fence that is not touched has the price 0 | A price above 0 does not yet prove a best place |

Alice wrote the poem on the back of the work order, sitting on the bench.

::: {.verse}
**Once Around**

| The path goes up, the path goes down,
| Six times it seems to rest.
| Three tops it has, and each a crown,
| And only one is best.
|
| Don't choose the first one that you meet,
| However fine the view.
| Walk all the way on both your feet
| And try the others too.
:::

## The next door

At half past eleven the bench stood at $(1.22,1.22)$. Whoever sits on it has the back of the summit before his eyes, and behind him the whole valley, which he cannot see. The mender of paths read the word HERE once more and was satisfied. Then she ran for her train.

At one o'clock it began to snow. By the evening the whole map was white. Alice and Oliver had gone out with a ruler, and they had found a simple rule: for every $20$ metres of height the snow was one centimetre deep.

| Place | Hollow | Hut | First bench | Summit |
|---|---:|---:|---:|---:|
| Height in metres | 800 | 1200 | 1475 | 1600 |
| Snow in centimetres | 40 | 60 | about 74 | 80 |

Now they knew how deep the snow was at each place of the map, and even where on a path it was deepest. But the stationmaster asked something else. He wanted to send a snowplough, and he asked how much snow there was altogether.

"We add up the depths of all places," said Oliver, and he began a list with the hut. By bedtime he had got as far as the woodpile.

Alice looked for a way to be wrong, but not by too much. The map is $4$ kilometres wide and $4$ kilometres high, and that is $16$ million square metres. Nowhere is the snow deeper than $80$ centimetres, so there are at most $12.8$ million cubic metres. Nowhere is it less deep than $40$, so there are at least $6.4$ million.

![Figure 6. The snow on the line from west to east through the hut. It fits between a low box and a high one.](figs/06-en.svg)

Between the two numbers there is still room for a great many snowmen. But nobody says that one must take the whole map at once.

So far we looked at one place at a time. How much is there altogether?
