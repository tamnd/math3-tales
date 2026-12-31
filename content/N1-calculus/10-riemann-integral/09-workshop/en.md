---
title: A River Bank on the Kitchen Table
form: 2
quote: "Before the experiment there were eleven pancakes. I can only speak for the area."
by: "Oliver, with sugar on his sleeve"
---

The man from the Road Office sat in Mrs Rood's kitchen with a napkin in his collar. He wanted an account of the whole matter that one can pick up, and they had put it on the table for him: a pancake, four posts of matchwood, a loaf tin and a bag of rice. For the pancake he had brought a fork.

## The laboratory

### 1. A pancake on squared paper

You need a plate, or a pancake that is as round as a plate, $20$ centimetres across. You also need paper with squares of one centimetre and two pencils of different colours. Mark a corner where four squares meet, put the middle of the plate on it, and draw round the edge. Now colour the squares that lie *wholly* inside. They are Alice's boards. Then colour all the squares through which the edge runs. Together with the first ones they are Mrs Rood's sheets.

Guess before you count: if the squares are half as wide, does the doubt become half as large, or a quarter?

| Side of a square | Squares inside | Squares on the edge | From inside (cm²) | From outside (cm²) | Doubt (cm²) |
|---|---:|---:|---:|---:|---:|
| 2 cm | 60 | 28 | 240 | 352 | 112 |
| 1 cm | 276 | 68 | 276 | 344 | 68 |
| half a cm | 1176 | 148 | 294 | 331 | 37 |

![Figure 1. The same plate on squares of two centimetres and of one centimetre. The orange squares lie inside, and the edge runs through the blue ones. The 17 darker squares belong to the quarter that the text counts, and the two dots are the corners through which the edge goes. The third size is not drawn.](figs/01-en.svg)

The doubt gets about half as large. A square with half the side has a quarter of the area, but the edge meets about twice as many of them. Here is the reason. Look at a quarter of the circle, from the top to the right, on squares of one centimetre. On its way the edge only falls. It crosses $9$ upright lines of the paper and $9$ level ones, and each time it comes into a new square. With the first square that makes at most $19$. If it goes exactly through a corner, it crosses two lines at once and saves a square. This happens twice here, at the corners that lie $6$ and $8$ squares from the two lines through the middle, because $6^2+8^2=10^2$. So there are $17$, and four times $17$ is $68$. On squares of half a centimetre there are twice as many lines, and so about twice as many squares on the edge.

The school formula gives $100\pi$, about $314.2$ square centimetres. It lies between the two numbers in each row. But the squares don't need a formula, and they work for a leaf too. A piece of edge that is no longer than the side of a square lies in at most four squares. So if the edge of the leaf is $60$ centimetres long, it meets at most $240$ squares of one centimetre, and at most $480$ squares of half a centimetre. These have only half as much area together. The smaller the squares, the smaller the doubt.

### 2. Four posts

This is the old meadow again, $100$ metres along the road, with the depth $20+\frac{x^2}{100}$. You have four posts, and that makes five strips. If you put them every twenty metres, the boards have $4400$ square metres, the sheets $6400$, and the doubt is $2000$. The next picture shows this row.

::: {.play #post-bet}
![](figs/02-en.svg)

**Can you make the doubt smaller than 2000 with the same four posts?** There are three tasks. First get below $2000$. Then get below $1850$. At last do the opposite and look for the worst places, with a doubt of more than $9000$. Say first where you would put the posts, and why.

On paper, write the five strips in a table: left post, right post, width, depth at the left, depth at the right. The doubt of a strip is its width times the difference of the two depths. Four matches laid on the picture help you to choose. For two players: each puts up four posts, and the smaller doubt wins.
:::

Here are some cases with their answers. Cover them until you have tried.

| Four posts | Boards | Sheets | Doubt |
|---|---:|---:|---:|
| 20, 40, 60, 80 | 4400 | 6400 | 2000 |
| 32, 53, 70, 86 | 4512.0 | 6333.9 | 1821.9 |
| 1, 2, 3, 4 | 2015.5 | 11,600.3 | 9584.8 |
| 96, 97, 98, 99 | 2380.3 | 11,235.5 | 8855.2 |

Near the gate the edge is almost flat, and a wide strip adds little doubt there. At the far end it is steep, so the strips should be narrow. The second row is the best that one can do with posts at whole metres. A computer has tried all the cases for us. The surprise is how little it helps: all this care saves about $178$ square metres. One post more, with six *equal* strips, brings the doubt down to about $1667$.

The third row is the worst if each post stands at a whole metre of its own. Four posts near the gate leave a strip of $96$ metres, and it carries almost the whole difference in depth.

### 3. Rice in the loaf tin

You need a loaf tin about $30$ centimetres long and $10$ wide, half a kilo of rice, some card and a few toothpicks. Cut three pieces of card, each as long as the tin, with these upper edges:

- a straight slope, from $0$ to $3$ centimetres high;
- a river bank, with the heights $0$, $\frac13$, $\frac43$ and $3$ centimetres at $0$, $10$, $20$ and $30$ centimetres, and a smooth curve between them;
- a step, $1$ centimetre high in the left half and $2$ in the right half.

Lean one card against the long side and pour in the rice until its surface follows the edge of the card. How high will the rice be when you have shaken it level? Mark your guess on the tin. Then stick a toothpick where you think that the height will stay as it is. Take the card out and shake.

Loose rice can't stand upright like a wall. So for the step put one more piece of card across the tin, between the two halves. Pull it out only when you begin to shake.

| Shape | Lowest and highest (cm) | Level height (cm) | Where the height stays |
|---|---:|---:|---|
| slope | 0 and 3 | 1.5 | in the middle, at 15 cm |
| river bank | 0 and 3 | 1 | at about 17.3 cm |
| step | 1 and 2 | 1.5 | nowhere |

![Figure 2. The three cards with the level of the rice. On the step a card stands across the tin, and no place has this height from the start.](figs/03-en.svg)

The level height is the area of the card divided by its length. The slope and the river bank begin and end at the same heights, and still their levels differ, because the river bank is low for a long way. Its area is a third of the rectangle that is $30$ centimetres long and $3$ high. That is $30$ square centimetres, and $30:30=1$. On squared paper you can check it by counting. The step has a jump, and it jumps over just the height that it would need. If your rice ends a millimetre lower, it is no mistake in the integral. Shaken rice packs closer.

## Puzzles

The first two are quick. Puzzle 3 needs the count of the first experiment again, and the last two take the longest, so there is still some tea in the pot.

1. The function $x^2$ on $[0,3]$ gets posts at $0,1,2$ and $3$. Find the lower and the upper sum. Then put in one more post at $2.5$. What are they now?
2. Two friends measure the same land. The one gets $57$ square metres from inside with his posts, the other one $55$ from outside with hers. What do you say to them?
3. The plate of the first experiment is drawn on paper with squares of one millimetre. How large can the doubt be at most?
4. Find $\int_0^4(x-1)\,dx$ from a drawing, without strips. How much area lies between the graph and the axis, if one counts all of it as land?
5. What is the mean of $x^2$ on $[0,3]$, and where is it taken? A function is $1$ on $[0,2]$ and $7$ from there to $3$. What is its mean, and where is that taken?
6. The meadow is cut into $40{,}000$ strips of different widths, and in each somebody sits down at any place. The widest strip is two centimetres wide. How far from $5333\frac13$ can the sum be at most?
7. A blade of one metre stands at each place between $0$ and $1$ that can be written with finitely many digits after the point, such as $0.5$ or $0.125$. At all other places there is nothing. Has this bed an integral?
8. A function is continuous on $[a,b]$ and never negative, and its integral is $0$. Show that it is $0$ everywhere. Where does the proof need that it is continuous?

*Hints.* 3: Count the lines that the edge crosses in one quarter. 7: The number $\frac13$ can't be written like this. 8: Suppose that somewhere it is $2h$ high, and look for a board that is not empty.

::: {.answers}
**Answers.**

1. The lower sum is $0+1+4=5$, and the upper sum is $1+4+9=14$. With the new post they are $0+1+2+3.125=6.125$ and $1+4+3.125+4.5=12.625$. The integral, $9$, lies between them each time.
2. One of them has made a mistake. For the same land no sum from inside is larger than a sum from outside, also with different posts.
3. The radius is $100$ squares. In a quarter the edge crosses at most $99$ upright and $99$ level lines, so it meets at most $199$ squares, and in the whole circle at most $796$. Each has a hundredth of a square centimetre. The doubt is at most $7.96$ square centimetres.
4. Above the axis lies a triangle with the area $\frac{3\cdot3}2=\frac92$, below it one with the area $\frac12$. The integral is $\frac92-\frac12=4$. Counted as land it is $5$.
5. The integral of $x^2$ is $9$, so the mean is $3$, and it is taken at $\sqrt3$. The second function has the integral $2\cdot1+1\cdot7=9$, and its mean is $3$ too, but it is taken nowhere, because there is a jump.
6. At most $100\cdot0.02=2$ square metres, because the depth only grows, by $100$ metres in all. The number of the strips does not matter.
7. No. Tenths, hundredths, thousandths and so on fall into every strip, so each strip has a blade. And in each strip there are places without a blade, for example numbers that are not fractions. So the boards are $0$ and the sheets are $1$ for all posts. The places *with a blade* have measure zero, but that does not help, because the depth jumps at all places.
8. Suppose that at some place the height is $2h$, with $h>0$. The function is continuous, so on some short strip round this place, or on one side of it if it is an end, it is higher than $h$. If this strip is $w$ wide, a board of the area $hw$ fits under it. Since nothing is negative, the lower sum with these posts is at least $hw$, and so the integral is not $0$. Without continuity this fails: a single blade of grass has a height, and its integral is $0$.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to take care |
|---|---|---|
| How large is a meadow with a crooked side? | Boards from inside, sheets from outside, and the number between them | It must be the same number for both |
| Do more posts help? | One post added to a row never makes the doubt larger | A thousand posts in one corner hardly help |
| When has $f$ an integral? | For each difference there are posts that beat it | First the difference, then the posts |
| Which functions have one? | All monotone and all continuous ones on $[a,b]$ | The interval has both its ends |
| How does one calculate with it? | Pieces add up, sums and multiples go through | Land below the axis counts as a debt |
| What is a mean? | The integral divided by the length | With a jump it may be taken nowhere |
| May one measure at any point? | Yes, if the widest strip is narrow and there is an integral | One good choice proves nothing |
| How many jumps are too many? | A bounded $f$ is integrable if they have measure zero, and only then | This theorem was taken on trust |

::: {.verse}
**An Account for the Road Office**

| Item one is a pancake. We counted it twice,
| Once inside, once outside. Item two is the rice:
| It was low on the left, it was high on the right,
| And we shook it till both had the very same height.
|
| Item three: there are four little posts in a row.
| Where the river is steep, that is where they should go.
| Item four is a plate, and the plate is now bare.
| It's the only thing here with no doubt anywhere.
:::

## The next door

The man from the Road Office signed the account and folded his napkin. "A meadow keeps still," he said at the door. "But I also have the river."

His Office has a gauge under the bridge. Each minute somebody reads there how fast the water goes by, and writes it down. One morning it was $20$ cubic metres a minute at the start, and after $x$ minutes it was $20+\frac{x^2}{100}$. How much water went by in the first hundred minutes?

Alice drew it, and they all knew the picture. The road is now the time, and the depth is how fast the water goes by. A strip is one minute wide, and its area is the water of this minute: so many cubic metres a minute, times one minute. The boards say what went by at least, and the sheets what went by at most. So it was $5333\frac13$ cubic metres, the same number as for the meadow.

![Figure 3. The meadow as a picture of flowing water. Each strip is ten minutes wide here, and its area is the water of these ten minutes.](figs/04-en.svg)

"And for the whole month of March?" asked the man. March has $44{,}640$ minutes, and in none of them did the water keep to such a neat rule. Oliver looked at his cushion. They could measure a strip for each minute, and the sum would be nearly right. But after March comes April. Is there a way to know how much has gone by without adding up all the strips?
