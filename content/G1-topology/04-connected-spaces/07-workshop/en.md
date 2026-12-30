---
title: The King Cannot Sleep
form: 2
quote: "Lost: one point. It has no length, no width and no other distinguishing marks."
by: "Professor Abel, note on the kitchen door"
---

At eleven at night the King came down to the kitchen in his dressing gown, because he could not stop thinking about string. Alice and Oliver were there already. Professor Abel had taken the sugar tongs to pieces and was looking for the point that was missing.

"I should like to do it all once with my own hands," said the King, "the cutting and the walking." The cook had gone to bed, and had locked up the cake. But she had left a candle, an egg, some string and a cloth, and that is enough for three experiments. This page tells you how they went, so that you can do them too.

## The laboratory

### First experiment: the egg and the candle

You need only things from a kitchen: a short candle, an egg in its cup, a teapot and a ruler. The candle stands on the table $90$ cm from the wall, and its flame is $3$ cm above the table. The egg in its cup is $9$ cm high. Put it between the candle and the wall. Its shadow on the wall is taller than the egg.

If the egg stands $10$ cm from the flame, the shadow is $57$ cm high. If it stands $60$ cm from the flame, the shadow is $12$ cm high. The teapot is $21$ cm high. Is there a place for the egg where its shadow is exactly as high as the teapot? The height of the shadow changes continuously when you move the egg, and $21$ lies between $12$ and $57$. So there is such a place, by the intermediate value theorem, the one about the kettle. But where is it?

Try the middle. If the shadow is too high there, the egg must go away from the flame, otherwise nearer to it. In both cases half of the stretch need not be searched any more. Then take the middle of the other half.

| Try | The place is between | Egg at | Shadow | Verdict |
|---:|---|---:|---:|---|
| 1 | $10$ and $60$ | $35$ | $18.4$ | too low, go nearer |
| 2 | $10$ and $35$ | $22.5$ | $27$ | too high, go away |
| 3 | $22.5$ and $35$ | $28.75$ | $21.8$ | too high, go away |
| 4 | $28.75$ and $35$ | $31.9$ | $19.9$ | too low, go nearer |
| 5 | $28.75$ and $31.9$ | $30.3$ | $20.8$ | too low, go nearer |

(The numbers are calculated and rounded. Your flame flickers, so yours will be a little different.)

![Figure 1. What is left of the stretch after each try. The dot is the middle that is tried next, and the line is the right place.](figs/01-en.svg)

After nine tries the stretch that is left is $50:2^9$ cm long, less than one millimetre. You need no formula for this, only two things: a continuous change, and one end too high and the other too low. Without the first it goes wrong. A lamp with a switch is dark or bright, and no halving will find a position of the switch where it is half bright.

Now it is your turn, with the King's jug, which is $33$ cm high. It stands in the next room, and a dotted mark on the wall shows its height. The kitchen is dark. The egg can stand at $501$ places, from $10.0$ cm to $60.0$ cm in steps of $0.1$ cm. You put it at one of them and light the candle, and only then you see the shadow. *Find the place where the shadow is as high as the jug. How often must you light the candle?* First guess a number that is always enough.

::: {.play #egg-shadow}
![Figure 2. The candle, the wall and the jug behind it. The egg is drawn at two places, to compare: the nearer it is to the flame, the higher is its shadow.](figs/02-en.svg)

On paper: light goes straight. From the flame to the top of the egg it rises by $9-3=6$ cm on the distance $d$, so up to the wall it rises by $6\cdot90:d$ cm. The shadow is $3+540:d$ cm high. Halve the stretch from $10$ to $60$ until it is shorter than one centimetre, and then calculate the exact place.
:::

### Second experiment: two fingers

You need a string, the same string tied to a ring, and a tablecloth. Alice puts a finger on the left end of the string, Oliver puts one on the right end. Each has to get to the other end without leaving the string. They may go fast or slowly, stop, or turn back. Can they do it without ever touching each other?

Try it before you read on. On the string they always meet. At the start Alice is on the left of Oliver, at the end she is on his right. Give each moment a flag, red if she is on his left and blue if she is on his right. If they never meet, each moment has a flag, and a small time before and after it the flag is the same. But time from start to end is in one piece, so there is only one colour. Yet the flag at the start is red and the flag at the end is blue.

On the ring let the fingers start at two opposite places and change places. Now it is easy: both go round clockwise, and neither ever catches the other. On the cloth one of them makes a small detour. So with nothing but two fingers one can feel that the string is another space than the ring or the cloth.

![Figure 3. Two fingers change places on a string, on a ring and on a cloth. Only on the string do they have to meet.](figs/03-en.svg)

The King had a use for this at once. A ramp without steps winds up his tower, to a height of $24$ m. On Monday the butler had carried a cake up, from eight to nine o'clock. On Tuesday, also from eight to nine, he had carried the empty plate down. Was he on both days at the same height at the same time of day?

| Time | Height on Monday, in m | Height on Tuesday, in m | Monday minus Tuesday |
|---|---:|---:|---:|
| 8.00 | $0$ | $24$ | $-24$ |
| 8.15 | $8$ | $22$ | $-14$ |
| 8.30 | $8$ | $12$ | $-4$ |
| 8.45 | $18$ | $9$ | $9$ |
| 9.00 | $24$ | $0$ | $24$ |

Put both days on one page. Then two butlers walk on the same ramp, one up and one down, and they must meet. The difference in the last column goes from negative to positive, and since both heights change continuously it is zero in between. (On stairs one must take care, because the number of the step jumps.) The table even says between which times. If he walked evenly from $8.30$ to $8.45$, it was at about $8.35$, at a height of about $11$ m. The meeting has nothing to do with his speed. He may rest on Monday and eat on the way, and it happens all the same.

![Figure 4. The butler's Monday and Tuesday on one page. The two lines cross between 8.30 and 8.45.](figs/04-en.svg)

### Third experiment: the builder of bridges

You need eight coins, matches and paper. The coins are islands, and in the sea between them there are twelve places where a bridge can stand. Three bridges are built: $AB$, $BC$ and $CD$. So the land has five pieces.

*First wish: make one piece of it, with as few bridges as possible.* The three that stand are counted too. Guess the number before you begin, and then try to do it with one fewer.

*Second wish: if a storm takes away any one bridge, it shall still be one piece.* A bridge whose loss would cut a piece in two is called **weak** here. So no bridge may be weak. How many bridges does that need?

::: {.play #bridge-builder}
![Figure 5. The eight islands. Three bridges are built, and nine more places are dotted. A weak bridge is orange, and now all three are weak. In the play a bridge that is not weak is blue.](figs/05-en.svg)

On paper: lay a match for each bridge and count the pieces of land after each match. Then take away each match once and see if the number grows. The twelve places are $AB$, $AG$, $AH$, $BC$, $BG$, $CD$, $CF$, $CG$, $DE$, $DF$, $EF$ and $GH$. The answers stand at the end of the puzzles.
:::

Oliver had thought of a ring for the second wish, eight islands and eight bridges. It is a good thought, and it is worth finding out why this sea does not allow it.

## Puzzles

1. Is a space with a single point connected?
2. Two circles touch at exactly one point. Is the figure in one piece? Which single point must the sugar tongs take, so that it falls in two?
3. Can a connected space have a subset that is not connected?
4. A continuous map goes from the circle to a space in which each set is open. How many different values can it have?
5. An organ has only three rods. The places where the first rod can stand form $2$ separate stretches, those of the second form $3$, and the third can stand anywhere on one stretch. Into how many pieces do the settings of the organ fall?
6. A country has three places, and its open sets are $\varnothing$, $\{1\}$, $\{1,2\}$ and $\{1,2,3\}$. Is it connected? Can one walk from $3$ to $1$?
7. In a space each component is a single point. Oliver says that then each point is an open set. Is he right?
8. The set $A$ is connected. Its **closure** is $A$ together with all places that have somebody of $A$ in each neighbourhood. Its **interior** consists of the places that have a whole neighbourhood inside $A$. Must the closure be connected? And the interior? (Think of two discs that touch.)
9. The number $x^5+x-1$ is about $-0.0127$ at $x=0.75$ and about $0.0136$ at $x=0.76$. Why is there a solution of $x^5+x-1=0$ between them? How often must you halve until you know it up to $0.001$?

::: {.answers}
**Answers.**

1. Yes. For a separation one needs two parts with somebody in them, and one point is not enough for two.
2. Yes. Each circle is connected, and the common point carries the flag across. It must be this point: without it two circles are left, each with one point missing. If any other point is missing, the rest still hangs together.
3. Yes. On the line, which is connected, the two points $0$ and $1$ are a subset in two pieces.
4. One. The image of a connected space is connected, and in such a space only single points are connected.
5. In $2\cdot3\cdot1=6$. For each choice of one piece for each rod the settings are a product of connected spaces, so they are connected. Settings with different choices can be parted by looking at one rod.
6. It is connected, because each open set that is not empty contains $1$, so no two of them are without a common place. One can walk: at the moment $0$ in $3$, at each later moment in $1$. An open set which contains $3$ contains everything.
7. No. The dust from the King's ribbon has only single points as components, and round each grain there are others, as near as you like.
8. The closure is connected, because a place that is added has somebody of $A$ in the neighbourhood where all flags agree with its own, so it takes the colour of $A$. The interior need not be. Two full discs that touch at one point are connected. Their interior is two open discs without the point, and that is two pieces.
9. The function is continuous and changes its sign, so it is zero in between. The stretch is $0.01$ long. After $3$ halvings it has $0.00125$, after $4$ it has $0.000625$. So four are enough.

*The jug.* The place is $540:30=18$ cm from the flame. There are $501$ places for the egg. One look at the middle leaves at most $250$ of them, the next one $125$, and then $62$, $31$, $15$, $7$, $3$ and $1$. The ninth look is at the last one. So it is always enough to light the candle nine times.

*The bridges.* The first wish needs $7$. There are eight pieces without a bridge, and one bridge takes away one piece at most. Whoever builds only bridges between different pieces reaches one piece with seven, in many ways. Then each of the seven is weak. The second wish needs $9$. Each island needs two bridges, or its only one is weak. That makes at least $8$, and with $8$ each island would have exactly two. Then walk from $A$, and leave each island by the bridge by which you did not come. At some time you reach an island for the second time, and it can only be $A$, because at the others both bridges are used up. So your walk is a ring, no further bridge goes out from it, and as the land is in one piece, all eight islands lie on it. But the islands $D$, $E$ and $F$ have bridges to the others only at $C$, and a ring comes through $C$ only once. So nine are needed, and two rings through $C$ do it: $AB$, $BC$, $CG$, $GH$, $AH$ and $CD$, $DE$, $EF$, $CF$. No single bridge can be missed there. The island $C$ can: with $C$ under water the land falls in two.
:::

## The notebook of the chapter

At half past one the King dictated, Alice wrote, and Oliver held the candle, which was now very short.

| Tale | The question | What one finds | What it is for | Take care |
|---|---|---|---|---|
| The crumpled maps | Can the land be cut in two? | Connected: the land is not the union of two open parts that share nobody and are not empty. All flags agree | From "the same nearby" to "the same everywhere", and solutions of equations | The list of open sets decides, not the drawing |
| The organ | Can the settings be cut? | A product of connected spaces is connected | One proof for all rods, also for infinitely many | False for the box topology |
| The islands | How many pieces? | Components, the largest connected parts | Counting pieces of networks and pictures | Single points as pieces do not mean separate points |
| The shaking road | Can I get there? | Path-connected gives connected | The easiest way to show "one piece" | Not the other way round |
| The flea | And seen from very near? | Locally connected. If there are ways in the small, one piece can be walked | Open parts of the plane: one piece can be walked | The whole says nothing about the small |
| The bent letters | Is it the same space? | Take points out and count the pieces | Line and plane are different | Equal numbers do not prove "the same" |

![Figure 6. What gives what. Each full arrow is always true. The dotted arrow needs the condition written beside it.](figs/06-en.svg)

::: {.verse}
**The Night in the Kitchen**

| The King cut string, the King cut ring,
|     The candle burned down low.
| "What is it, then, that holds a thing?"
|     He asked. "I'd like to know."
|
| "No knife can find a place to part,
|     That's one way to be whole.
| The other is: from where you start
|     A road leads to your goal.
|
| Who has the road need fear no knife,
|     But do not turn it round:
| A road can shake, and all your life
|     You walk and gain no ground."
:::

Then the candle went out. In the dark one heard the sugar tongs, and the professor saying that he had found the point, or at least a point.

## The next door

The next morning old Bernard, the librarian of Topolia, asked for help. He carried a key so large that Oliver took it for the key of the town. The King wanted to travel, and he wanted to take the whole kingdom with him, in a suitcase, because he does not like to miss anything.

Bernard showed them two pieces of string on his table. Both were one metre long. The first had its two ends. From the second the ends were missing, only the two last points, and with the naked eye one saw no difference. The first one, he said, could be packed. With the second one he had tried all night, and something always slipped out at the edge.

![Figure 7. Two pieces of string of the same length. The first has its two ends, the second lacks them.](figs/07-en.svg)

Both strings are in one piece, both can be walked, and both have infinitely many points. The sugar tongs can tell them apart, because only the first has places that leave one piece. But why the one can be packed and the other cannot, nothing in this chapter explains. How can a suitcase with a finite size hold a world with infinitely many points?
