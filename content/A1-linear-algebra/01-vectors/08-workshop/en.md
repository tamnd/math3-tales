---
title: The Workshop of the Arrows
form: 2
quote: "They tell me that I have drawn a box. I looked for the inside, and there was none."
by: "The ant, who had hoped for a roof"
---

The ant was there first. It had climbed three flights of stairs for one grain of sugar, which Professor Abel had laid on a sheet of squared paper as its wages. Beside the sheet lay a pencil and a torch, and behind them stood the lamps.

Alice and Oliver had heard a good deal about arrows by now. They had not tried all of it. "You need not believe me," said the professor. "Only do not lean on the ant." He went down to his breakfast, and here are three experiments and ten puzzles for anybody who does not want to believe him either.

## The laboratory

### Five cards for five colours

The white sheet has two halves. On the right half is the colour of a card, and on the left half is the colour that your lamps make. The numbers on a card are the red, the green and the blue light, in marks from 0 to 10. A yellow lamp gives one mark of red and one mark of green light for each mark on its dial.

::: {.play #attic-lamps}
![Figure 1. The first card. The red and the green dial are at 2, the yellow one is at 0, and the left half is not yet right. Which dial would you turn?](figs/01-en.svg)

**Five cards for five colours.** Turn the dials until both halves are the same, or say that it cannot be done. On paper there are no dials to turn. Then play it as a game for two. One player writes a card with three numbers from 0 to 10. The other player has the lamps $\mathbf r=(1,0,0)$, $\mathbf g=(0,1,0)$ and $\mathbf y=(1,1,0)$, and finds three dials for this card or gives the reason why there are none. Then play it again with a blue lamp in the place of the green one.
:::

| Card | Light on the card | Lamps on the table |
|---|---|---|
| Orange | $(6,2,0)$ | Red, green and yellow |
| Apple green | $(3,6,0)$ | Green and yellow, for the red lamp has burnt out |
| Violet | $(5,0,9)$ | Red, green and yellow, for the cat lies on the blue lamp |
| Green | $(0,5,0)$ | Red, yellow and blue |
| White | $(9,9,9)$ | Red, green and blue |

Read the numbers of each card before you touch a dial, and guess which cards cannot be made. There is more than one, and they do not fail for the same reason. The answers are at the end of the puzzles.

### The wages of the ant

For this you need a sheet of squared paper, a pencil and one grain of sugar from the kitchen. An ant is useful, but a finger will do. Mark a point in the middle of the sheet as the origin. The ant makes three trips:

$$\mathbf a=(4,2),\qquad \mathbf b=(-1,3),\qquad \mathbf c=(2,-4)$$

The first number is squares to the right, and the second is squares up. A minus sign means to the left or down. Guess first: does the ant come to another place if it makes the same trips in another order? Then draw the trips, one after the other, tip to tail.

| Order | After one trip | After two trips | After three trips |
|---|---|---|---|
| $\mathbf a$, $\mathbf b$, $\mathbf c$ | $(4,2)$ | $(3,5)$ | $(5,1)$ |
| $\mathbf b$, $\mathbf c$, $\mathbf a$ | $(-1,3)$ | $(1,-1)$ | $(5,1)$ |
| $\mathbf c$, $\mathbf a$, $\mathbf b$ | $(2,-4)$ | $(6,-2)$ | $(5,1)$ |

There are three more orders, and they end at $(5,1)$ too. It was at this point that the professor had laid the sugar, and he had not waited to see what the ant would do. The numbers 4, −1 and 2 make 5 in any order, and 2, 3 and −4 make 1.

Now draw all six ways on one sheet, and something appears that nobody has drawn on purpose. It is a box.

![Figure 2. All six ways of the ant from the origin to the sugar. Together they look like a box made of wire.](figs/02-en.svg)

Here is the reason. At each stop, every trip is either done or not yet done. For three trips this makes $2\cdot2\cdot2=8$ stops, and these are the eight corners. An edge is one trip, from a stop where it is not yet done to a stop where it is done. So four edges are the arrow $\mathbf a$, four are $\mathbf b$ and four are $\mathbf c$. But it is only the picture of a box. All three arrows lie on the paper, and a box that is as flat as paper has the volume 0.

Measure the way as well. The three trips together are about 12.1 squares long, and the straight arrow $(5,1)$ is about 5.1 squares long.

::: {.verse}
**The Ant Asks for More**

| "Go four to the right, and then go two up,
|     Then one to the left, and up three,
| Then two to the right, and then four of them down:
|     It's five and then one, as you see.
|
| "And had I begun with the last of the trips,
|     I'd stand on the very same square.
| But I've walked for twelve, and I'm paid for five,
|     And I do not consider it fair."
:::

### Half a shadow

You need a torch, a pencil and a wall in a dark room. Put the torch on a table about three metres from the wall, so that it shines straight at the wall. Hold the pencil close to the wall, level and parallel to it. Its shadow is as long as the pencil itself. Now turn the pencil slowly, and keep it level, until it points straight at the torch. Then the shadow is only a spot.

Somewhere on the way the shadow has half of its length. At which angle? Oliver said 45°, because 45 is the half of 90. Say your own number, and then measure. With a pencil of 14 centimetres one gets this:

| Angle between pencil and wall | Cosine | Length of the shadow |
|---:|---:|---:|
| 0° | 1 | 14 cm |
| 30° | 0.87 | 12.1 cm |
| 45° | 0.71 | 9.9 cm |
| 60° | 0.50 | 7 cm |
| 90° | 0 | 0 cm |

![Figure 3. The pencil from above, with the light coming from below. At 60° half of the shadow is left.](figs/03-en.svg)

The half comes at 60°. A paper triangle shows why. Take one with three equal sides, so that each angle is 60°, and cut it down the middle. In each half, the side beside the angle of 60° is half of the longest side. So the cosine of 60° is exactly $\tfrac12$.

In the first 30° the shadow loses less than 2 centimetres, and in the last 30° it loses 7. The light keeps only the part of the pencil that lies along the wall, and this part is the length of the pencil times the cosine. It is the dot product of the pencil with an arrow of length 1 along the wall.

If your shadow is longer than your pencil, you have not found a mistake in the inequality of Cauchy and Schwarz. The pencil is too near to the torch. The light of a torch spreads out, so it does not fall on the wall at a right angle everywhere, and the shadow grows. That is why the torch stands far away and the pencil is close to the wall.

## Puzzles

If a puzzle stops you, look into the tale from which it comes. Puzzles 1 and 2 need the tales 1.1 and 1.2, puzzle 3 needs 1.3, puzzles 4 and 7 need 1.4, and puzzles 5 and 8 need 1.5. Puzzle 6 needs 1.4 and 1.6, puzzle 9 needs 1.3 and 1.6, and puzzle 10 needs 1.7. The hardest are 6, 7 and 9.

1. Somebody walks 3 kilometres to the east and then 4 kilometres to the north. Write the whole move as a vector. How far is this person from the start, and how long was the walk?
2. Two people pull at one ring, each with 50 newtons. At which angle between the ropes is the sum $\mathbf 0$? At which angle is the sum as strong as one person alone?
3. In one dot of a screen the red light and the blue light are at 10, and the green light is at 0. Write the vector and name the colour. What must one add to make the dot white?
4. Do $(3,4)$ and $(4,-3)$ make a right angle? Find all vectors of length 1 that make a right angle with $(3,4)$.
5. An ant starts at $(2,3)$ and makes the move $(1,2)$ three times. Where is it? If it goes on like this, does it ever come to $(20,38)$?
6. Two arrows have the dot product 0, and their cross product is $\mathbf 0$. What do you know about them?
7. Oliver says: if $\mathbf u\cdot\mathbf v=\mathbf u\cdot\mathbf w$ and $\mathbf u$ is not $\mathbf 0$, then one may cancel $\mathbf u$, and $\mathbf v=\mathbf w$. Test it with the lane $\mathbf u=(4,2)$, the rope $\mathbf v=(1,3)$ and the shadow of the rope.
8. How far is the origin from the plane $x+2y+2z=9$, and which point of the plane is nearest to it?
9. Do the three arrows $(1,2,0)$, $(0,1,1)$ and $(1,3,1)$ lie in one plane? Find two ways to see it.
10. A colour photograph has 100 rows of 100 dots, and each dot has a red, a green and a blue number from 0 to 10. In which $\mathbb R^n$ is the photograph? Two such photographs are alike, but in one of them a single dot is white and in the other one it is dark. What is the distance between the two?

::: {.answers}
**The five cards.** Orange $(6,2,0)$ can be made in more than one way, for example with 6 of red and 2 of green, or with 4 of red and 2 of yellow. The apple green $(3,6,0)$ needs no red lamp: 3 of yellow and 3 of green are enough. Violet $(5,0,9)$ cannot be made while the cat is on the blue lamp, because it is not in the span of the other three. Pure green $(0,5,0)$ without the green lamp is a different case. It is in the span, for it is $5\mathbf y-5\mathbf r$. But no lamp has a mark at $-5$. White $(9,9,9)$ takes 9 of each of the three.

**Puzzles.** 1. The move is $(3,4)$. The distance is $\sqrt{3^2+4^2}=5$ kilometres, and the walk was 7 kilometres long.

2. At 180° the sum is $\mathbf 0$, because each rope is the opposite of the other. At 120° the sum has 50 newtons, as for the two giants.

3. The vector is $(10,0,10)$, and the colour is a bright purple which is called magenta. Add $(0,10,0)$, that is, green light.

4. Yes, for $3\cdot4+4\cdot(-3)=0$. The length of $(4,-3)$ is 5, so $(\tfrac45,-\tfrac35)$ has the length 1. The opposite arrow $(-\tfrac45,\tfrac35)$ is the only other one, because in the plane only one line through the origin stands at a right angle to $(3,4)$.

5. It is at $(2,3)+3\,(1,2)=(5,9)$. It never comes to $(20,38)$. The first entry is 20 after 18 moves, and then the second is $3+36=39$.

6. At least one of them is $\mathbf 0$. If neither were, the dot product would say that they make a right angle, and the cross product would say that they lie along one line. Both at once cannot be.

7. The shadow is $\mathbf w=(2,1)$. Both dot products are 10, and yet $(1,3)$ is not $(2,1)$. The dot product with $\mathbf u$ sees only the shadow on $\mathbf u$. All arrows with the same shadow have the same dot product.

8. The normal is $(1,2,2)$, and its length is $\sqrt{1+4+4}=3$. The distance is $9/3=3$. One goes from the origin along the normal to the point $(1,2,2)$, and $1+4+4=9$ says that it is in the plane.

9. Yes. The third arrow is the sum of the other two, so it is in their span. Or calculate the triple product: $(1,2,0)\times(0,1,1)=(2,-1,1)$, and $(2,-1,1)\cdot(1,3,1)=2-3+1=0$. The box of the three is flat.

10. There are $100\cdot100\cdot3=30{,}000$ numbers, so it is in $\mathbb R^{30{,}000}$. The difference of the two photographs has 0 in all places but three, and there it has 10. So the distance is $\sqrt{10^2+10^2+10^2}\approx17.3$.
:::

## The notebook of the chapter

| Idea | Picture to remember | The question that it answers |
|---|---|---|
| Vector | The boat that comes to the reeds | How does one say a size and a direction together? |
| Sum and multiple | Two giants at one statue | What happens when two arrows act at the same time? |
| Linear combination and span | Three dials and one sheet | Where can we get to with the arrows that we have? |
| Dependent vectors | The yellow lamp | Which arrow can we do without? |
| Dot product | The shadow of a rope on a lane | How far does one arrow go along another? |
| Line and plane | An arrow with a clock, a sheet with a pencil | How does one write down a thing that has no end? |
| Cross product | The screw in the table leg | Which arrow stands upright on two others? |
| $\mathbb R^n$ | A sheet with a hundred numbers | What is left of all this when nobody can draw it? |

::: {.verse}
**Eleven Hens**

| We searched the land from hill to shore,
|     We searched by field and fen.
| We found no arrows, but we saw
|     A hen, and one more hen.
|
| And now the river carries one,
|     And one has turned the door,
| One pulls the cart, one is a list
|     A hundred long, or more.
|
| You lay them down from tip to tail,
|     You stretch them, and you find
| How far they reach, and which of them
|     May well be left behind.
|
| The dot tells how the shadow falls,
|     The cross will stand upright.
| And still there are eleven hens.
|     We counted them last night.
:::

## The next door

In the evening Alice took three of the arrow $\mathbf u=(2,1)$ and two of the arrow $\mathbf v=(1,3)$ and came to the point $(8,9)$. Then she rubbed out everything except the two arrows at the origin and the point, and she gave the sheet to Oliver. If we know where the mixture is, can we find out how much of each arrow went into it?

Oliver tried one and one, two and two, and three and three. Professor Abel looked up from his book. "Sometimes," he said. "Sometimes in many ways. And sometimes there is no way at all."

They had met all three cases already. In the crooked net each point has one recipe. With two different recipes for the same point, some multiple of $\mathbf u$ would be equal to some multiple of $\mathbf v$, and these two arrows are not parallel. The orange on the first card had many, because one lamp was not needed. And violet had none while the cat was asleep.

![Figure 4. One recipe, many recipes, or none.](figs/04-en.svg)

But how does one know which case it is, and how does one find the numbers without guessing? The professor said that this was a question for Mr Edmund, who has a shop in the square and weighs everything twice. They would go and see him in the morning.
