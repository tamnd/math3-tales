---
title: The Summer of the Arrows
form: 2
quote: "I have been sorted twice, the first time as a soup spoon and the second time as a teaspoon."
by: "A fork, from the bottom of the drawer"
---

There was one page left in Alice's notebook, and a whole summer wanted to be on it. Oliver offered to write very small. Professor Abel said that before you draw the map of a place you should walk through it once more, and he sent them into the kitchen.

So this is a morning with three experiments, an afternoon with eight puzzles, and an evening at the old landing, where the summer had begun.

## The laboratory

### The line that sees most

On which line do the shadows of the five pumpkin leaves lie farthest apart? In tale 14.3 Alice found out with a ruler. Now it is your turn, and there is only one rule: guess the angle first. Then turn the line, and when you are content, press the button "This is my line".

::: {.play #widest-shadow}
![Figure 1. The line stands at 20°. Each dashed way goes from a leaf to its shadow. The dots below are the angles that somebody has tried.](figs/01-en.svg)

**The widest shadow.** Turn the line until the variance of the five scores is as large as you can make it. The green points are the leaves after centring, and the orange points are their shadows. *On paper:* draw the points $(1,2)$, $(3,4)$, $(4,5)$, $(5,8)$ and $(7,6)$ on squared paper, and lay a ruler through the middle, which is $(4,5)$. Slide a card along the ruler. When its edge meets a point, put a bean where its corner touches the ruler. Then measure from the middle to each bean, square the five lengths, add them, and divide by $4$.
:::

Look at the dots near the top of the hill. Between 40° and 50° the variance is always more than $8.9$, and the best is $9$. If you miss the best line by a few degrees, you lose almost no spread.

Now press "Let the pen slip". The width of leaf 3 becomes $14$ in place of $4$, and nothing else is changed. At 45° the variance is $19$, and the best line has moved to 11°, where it is $25.8$. The line now points almost at the leaf with the mistake and tells little about the other four. A variance is made of squares, so one point that lies far away can count for more than four that lie near. This is why you should look at the points before you trust the arrow.

On paper you can do the same. Move leaf 3 from $(4,5)$ to $(14,5)$. The average width is now $6$, so the ruler must go through $(6,5)$. Here are the variances for both tables, so that you can compare your results:

| Angle of the line | 0° | 11° | 20° | 45° | 70° | 90° | 135° |
|---|---:|---:|---:|---:|---:|---:|---:|
| The five leaves | 5 | 6.50 | 7.57 | 9 | 7.57 | 5 | 1 |
| With the slip of the pen | 25 | 25.77 | 25.23 | 19 | 9.91 | 5 | 11 |

### The drawer that sorts itself

For this you need a kitchen drawer, a ruler and squared paper. Take out three teaspoons, three soup spoons and three knives. Measure the length of each, and its width at the widest place. Our table has round numbers, with the averages $19$ and $3$. Yours will be less polite.

| | Teaspoons | Soup spoons | Knives |
|---|:---:|:---:|:---:|
| Length in cm | 13, 14, 15 | 19, 20, 21 | 22, 23, 24 |
| Width in cm | 3, 3, 3 | 4, 4, 4 | 2, 2, 2 |

Subtract the averages, draw the nine points, and look for the two principal directions. But guess first: will the score with the largest variance, all alone, put the three kinds into three heaps?

![Figure 2. The nine things after centring, with their two principal directions, and their scores on each of them. The ring is a fork that comes later.](figs/02-en.svg)

The first direction lies nearly along the length and holds 96 per cent of the total variance. On it the teaspoons stand apart. But from the last soup spoon to the first knife it is hardly farther than from one soup spoon to the next. The second direction lies nearly along the width and holds only 4 per cent. On it the soup spoons stand apart, and the teaspoons are close to the knives. To see three heaps you need both numbers.

You would have sorted the drawer by the width at once, because you know what a knife is. The method does not know. It looks for large differences, and it cannot say which difference makes a knife.

At the bottom of the drawer lies a fork, $20$ centimetres long and $2.5$ centimetres wide. Keep the old averages and the old arrows. The fork gets the scores $1.0$ and $-0.4$. The first number puts it among the soup spoons, and the second among the teaspoons. On the map with both directions it stands by itself.

If somebody writes the widths in millimetres, each difference in the width becomes ten times as large. Then the first direction lies nearly along the width. The first scores are now about $1$ for the teaspoons, $10$ for the soup spoons and $-10$ for the knives, so this one number makes the three heaps all alone. The drawer is the same as before. By choosing the unit, somebody has decided which difference counts. Try it before you put the spoons back.

### A cake for a thousand guests

Two directions were enough for the garden. How many does one need if there are a thousand? You can find out with a cake, or with a strip of paper 40 centimetres long.

The first guest takes a twentieth of the cake. The next guest takes a twentieth of what is left, and so does each one after that. A thousand guests stand in the queue. How many of them have been served when 95 per cent of the cake has gone? Make a guess and write it down.

| Guests who have been served | 1 | 14 | 28 | 59 | 1,000 |
|---|---:|---:|---:|---:|---:|
| Part of the cake that has gone | 5% | 51.2% | 76.2% | 95.2% | all but a crumb |

![Figure 3. The part that has gone. With pieces that become smaller, 59 guests take 95 per cent. With equal pieces it needs 950 guests.](figs/03-en.svg)

The cake is the total variance, each guest is a principal direction, and the piece is the share of that direction. So 59 directions out of a thousand keep 95 per cent. If a million guests stood in the queue, it would still be 59, because the pieces at the end are too small to matter. A cloud can live in a space with very many dimensions and still lie close to a flat with only a few directions.

But if the cake is cut into a thousand equal pieces, 95 per cent of it is 950 pieces. That is the ring of tale 14.3 again, with a thousand directions in place of two. No direction is better than another, and no small map is good. So write down the shares before you decide how many directions to keep. The shares of real tables can fall faster than in our cake, or more slowly. The number 59 belongs to this cake only.

## Puzzles

1. Somebody measures six features of 200 flowers. How many rows and columns has the data matrix? How large is the covariance matrix, and how many different numbers can it have at most?
2. Margaret copies her notebook, and by mistake she writes down every flower twice. What happens to the averages, to the variances and to the principal directions?
3. On an old label Oliver finds $S=\begin{bmatrix}4&3\\3&2\end{bmatrix}$. He says that this is the covariance matrix of some lost flowers. How can you see that it is not?
4. The first cloud has the points $(1,2)$, $(2,4)$, $(3,6)$, $(4,8)$ and $(5,10)$. The second has the points $(1,0)$, $(-1,0)$, $(0,1)$ and $(0,-1)$. How many scores does a point need in each of them, if nothing may be lost? What is the first principal direction?
5. The eigenvalues of a covariance matrix are $8$, $1$ and $1$. What share does the first direction hold? What share does a flat map with two directions hold? Is there only one such map?
6. In the whole garden, the covariance of sepal length and sepal width is $-0.04$. In each species alone it is positive: $0.10$, $0.09$ and $0.09$. Figure 4 shows the flowers. How can both be right?
7. Two features have been standardized, and their correlation is $0.8$. So their matrix is $\begin{bmatrix}1&0.8\\0.8&1\end{bmatrix}$. Show that $(1,1)$ and $(-1,1)$ are eigenvectors, and find the two eigenvalues. What do you get for another correlation $r$?
8. Take the five leaves once more. Between them there are ten distances. Square them all and add the squares. Then do the same with the five scores on the best line. Which share of the squares is left, and where have you met this number before?

![Figure 4. The sepals of the 150 irises. In each species the cloud rises, and the three clouds together do not. The four lines show the trends.](figs/04-en.svg)

::: {.answers}
**Answers.** 1. It has 200 rows and 6 columns. The covariance matrix has 6 rows and 6 columns, whatever the number of flowers is. It is symmetric, so it has at most 21 different numbers: 6 variances and 15 covariances.

2. The averages stay. All sums of squares and products are doubled, but one now divides by $2n-1$ and not by $n-1$. So each number in $S$ is multiplied by the same factor $\frac{2n-2}{2n-1}$, which is a little less than $1$. For five leaves it is $\frac89$. The directions and the shares stay as they were.

3. Take the mixture that is $2$ times the first feature minus $3$ times the second. Its variance would be $2^2\cdot4-2\cdot2\cdot3\cdot3+3^2\cdot2=16-36+18=-2$, and no variance is negative. Or calculate the correlation. It would be $3/\sqrt{4\cdot2}\approx1.06$, and no correlation is larger than $1$.

4. In the first cloud one score is enough, because all points lie on one line. The first direction is $(1,2)/\sqrt5$, and the eigenvalues are $12.5$ and $0$. In the second cloud each point needs two. Both eigenvalues are $\frac23$, each line through the middle has the same variance, and so there is no first direction.

5. The first holds 80 per cent, and two directions hold 90 per cent. There are many such maps. The second direction can be any direction at a right angle to the first, because each of them has the variance $1$. All these maps lose equally much.

6. Two kinds of differences are mixed. Inside a species, a large flower has sepals that are longer and also wider. Between the species it is the other way round: the sepals of setosa are shorter than the others, but wider. The covariance of the whole garden adds up both, and the second wins by a little. Before you speak of a trend, say which flowers you are speaking of.

7. The matrix makes $(1.8,\ 1.8)$ from $(1,1)$, and $(-0.2,\ 0.2)$ from $(-1,1)$. So the eigenvalues are $1.8$ and $0.2$. In general they are $1+r$ and $1-r$. With two standardized features the lines always stand at 45° and 135°, and only the shares tell something about the data. If $r$ is negative, the line at 135° comes first. If $r=0$, neither does.

8. The squares add up to $200$, and those of the scores to $180$. That is 90 per cent, the share of the first direction. For $n$ points the squares of all distances between two of them always add up to $n$ times the squares of the distances from the average, and here this is $5\cdot40$. So the map that keeps most of the variance also keeps most of these squares. That is why flowers which are far apart in the garden are, on the whole, far apart on the map.
:::

## The notebook of the chapter

| Tale | The question | The answer | Where it stops |
|---|---|---|---|
| 14.1 | Which flowers are alike? | Each flower is a point, and flowers that are alike are near each other | Another unit can change who is near |
| 14.2 | Do two features go together? | The sign of the covariance tells it, and the correlation says how near the points are to a straight line | It sees only straight trends, and it gives no cause |
| 14.3 | On which line do the shadows lie farthest apart? | On the line of the eigenvector of $S$ with the largest eigenvalue | One wrong number can turn it, and a small difference can be the important one |
| 14.4 | Can the table itself give the directions? | Yes, three machines give the directions, the strengths and the places | The table must be centred first |
| 14.5 | Which flat map loses least? | The one through the average along the same directions | A cloud that is curved does not fit on a flat |
| 14.6 | What does the map tell? | It shows groups, and the weights say what the axes mean | It knows no names, and what is near on the map can be far apart in the garden |

Under this table Alice wrote a poem that was meant for the whole book:

::: {.verse}
**One Page for a Summer**

| An arrow is a list of two,
|     Or ten, or ten times ten.
| A matrix moves it somewhere new,
|     And sometimes back again.
|
| Some keys will open every door,
|     And none repeats the rest.
| When witnesses agree no more,
|     The shadow is the best.
|
| Some arrows will not leave their line,
|     Where they may shrink or grow.
| A turn, a stretch, a turn combine
|     In each machine I know.
|
| A page is flat, a summer's not,
|     And part of it won't stay.
| I've kept the widest view I've got.
|     The rest points up and away.
:::

## The next door

In the evening they sat on the old landing, and Alice did with the summer what Margaret does with her flowers. She made a table with one row for each thing and the same columns for all of them.

| Chapter | Where they were | What one can say now |
|---:|---|---|
| 1 | The river and a boat | An arrow is a list of numbers, and arrows can be added and stretched |
| 2 | The scales in Edmund's shop | A system of linear equations has no solution, one, or infinitely many |
| 3 | The red brick shed | A matrix is a machine, and a product is two machines in a row |
| 4 | A kingdom with ten laws | Whatever obeys the laws of adding and stretching is a vector |
| 5 | The box of keys | A basis has no key too many and none too few |
| 6 | The hall of gates | The dimensions that a linear map loses and keeps add up to those that went in |
| 7 | The fields that stretched | One number says how much an area grows, and $0$ says that there is no way back |
| 8 | The rubber map | If an arrow keeps its line, the machine is only a number for it |
| 9 | The city that never slept | The same machine, again and again, can lead to rest, to growth or to an endless turn |
| 10 | The clock tower and its shadow | The nearest point of a line or a plane is the foot of a right angle |
| 11 | The witnesses who disagreed | If no answer is exact, the best one leaves an error at a right angle |
| 12 | The bowls of the potter | A symmetric matrix has axes at right angles |
| 13 | The three machines | Every matrix is a turn, a stretch and a turn, if a mirror counts as a turn |
| 14 | Margaret's garden | A table is a cloud of points, and its widest directions make the best small map |

Oliver worked out that the average chapter was number $7.5$, and he remarked that nothing at all had happened in it.

When the page was full, Alice saw that some rows leaned on others, and she drew the longest chain that she could find.

![Figure 5. One road through the summer. The number of each step is the number of its chapter, and each step uses one or more of the steps before it.](figs/05-en.svg)

The arrow of Chapter 1 goes into the machine of Chapter 3. The keys of Chapter 5 let one write both of them down in other numbers. Chapter 8 asks which arrows the machine leaves on their line. Chapter 10 finds the nearest point with a right angle, and in Chapter 11 this point is the best answer to the witnesses. In Chapter 12 the arrows of Chapter 8 stand at right angles, as soon as the machine is symmetric. Chapter 13 finds two symmetric machines in every matrix $A$, namely $A^{\mathsf T}A$ and $AA^{\mathsf T}$, and with them it shows that $A$ is made of three machines. (To calculate the three, one need not write these products down, as tale 14.4 has told.) In Chapter 14 the three machines draw the map of a garden, and the place of each flower on the lawn is a shadow.

The other five chapters stand beside the road, and each has the answer to something that one has to ask on the way. Is there a solution? For which things does all this hold? What gets lost? Can one go back? What happens after a hundred steps? These are Chapters 2, 4, 6, 7 and 9.

Was the page a good map? It was flat, and the eleven chickens of Chapter 1 were not on it, nor was the smell of the kitchen, nor the way in which Margaret says "pumpkin". By tale 14.5 all that is lost lies at a right angle to the page.

### The oak on the far bank

One row was not quite finished. On the first day Oliver had pointed the boat straight at the oak, and the river had put him into the reeds, 50 metres away from it. He had never yet stood under that tree. The boat was still tied to the landing, and it was still light.

In each second the river moves the boat by $(1,0)$, one metre to the east. If the boat is to reach the oak, which is due north, the two arrows together must have a $0$ in the first place. So the arrow of the oars must begin with $-1$. Oliver rows 2 metres in each second, and this is the length of his arrow. The second number is the missing side of a right-angled triangle: $\sqrt{2^2-1^2}=\sqrt3\approx1.73$.

| In each second | The first day | The last evening |
|---|:---:|:---:|
| The oars | $(0,\ 2)$ | $(-1,\ 1.73)$ |
| The river | $(1,\ 0)$ | $(1,\ 0)$ |
| The boat | $(1,\ 2)$ | $(0,\ 1.73)$ |
| Time for 100 metres | 50 seconds | 57.7 seconds |
| It lands | in the reeds, 50 metres from the oak | under the oak |

![Figure 6. The first day and the last evening. The oars and the river, one after the other, make the way of the boat.](figs/06-en.svg)

How far must the bow turn? Of the 2 metres of the oar arrow, 1 must go to the west, which is half of its length. In a triangle with three equal sides of 2 metres, the line from a corner to the middle of the opposite side cuts that side in half and the angle of 60° too. So the angle is 30°.

Oliver turned the bow 30 degrees to the west, against the current, and Alice held the watch. After 58 seconds the boat touched the bank. He got out and stood under the oak. He had wanted to do this since the first day, and he was a little surprised to find that it was a tree.

From there one could see the reeds. The heron was at the old place, and it stood on one leg. On that leg it wore Oliver's shoe. For a heron one shoe is the right number.

Alice was looking at the water. Near the bank the twigs went by slowly, and out in the middle they were in a hurry. So the river is not one arrow. It has an arrow at every place, and they are not all alike. This evening the slow ones and the quick ones had made up for each other, and that will not always happen. In a very small piece of the river the arrows are nearly equal, and there the page is a good guide. But how does one get from the small pieces to the whole river? How does one draw a map if the world is round, like the professor's blue ball? And what can one say about a coin, which obeys nobody? Those are other books.

"Then that was the last page," said Oliver.

Alice turned it over. The other side was empty.
