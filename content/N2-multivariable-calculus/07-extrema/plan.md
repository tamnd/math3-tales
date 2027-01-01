# Plan: Three Kinds of Flat

This is the plan of Chapter 7 for its writers and reviewers. The place is the Round Hut and the ground around it. The guest is the keeper of the hut. In Vietnamese he has one title, "bác giữ nhà gỗ". Alice and Oliver are in every tale, and Professor Abel comes only where he has something to do. The chapter asks one question: the board lies level here, so what kind of place is this?

## The knowledge list

| Section | Idea | Wrong belief | Scene |
|---|---|---|---|
| 7.1 | Local maximum and minimum; strict; at an inner extremum with slopes all slopes are 0; critical point; a level board does not decide; points without a board; the edge | Where the marble lies still, there is the summit | A summit sign is put up in the hollow |
| 7.2 | Near a critical point the height is a quadratic form; four kinds; one circle decides; completing the square; determinants; the uniform bound | A bowl that rises to the east, west, north and south holds soup | Three carved bowls and a wet slipper |
| 7.3 | The second derivative test and its reason; the third order loses against the square; the sign of D; the mixed bend | Two positive bends make a hollow | Wooden shapes on four poles for people in the fog |
| 7.4 | The test is silent at D = 0; twins with the same bends; saddle as a name for critical without extremum; monkey saddle; straight lines do not decide; what the bends still rule out | If every straight walk goes up, the place is a hollow | A circus orders a saddle for a monkey |
| 7.5 | On a closed and bounded set a highest and a lowest place exist; the three lists; the edge as a function of one variable; without the edge or without a bound it can fail; functions that grow far away | One looks for the level boards and is finished | A goat on the fence of a round pasture |
| 7.6 | Sum of squared misses; its gradient; the normal equations; the minimum is global; when it is the only one; the mean as the smallest case | The best board touches as many poles as possible | Nine poles in the snow and a saw |
| 7.7 | Gradient descent; the length of the step; factors 1 minus step times bend; backtracking; convex functions; a level place of a convex function is a lowest place | Longer steps arrive sooner | A walk down in fog with one rule |

## The way in and the end of each tale

| Tale | Way in | Comic event | The question at the end |
|---|---|---|---|
| 7.1 | A sign comes up, tied to a cheese | A cow reads SUMMIT in the hollow | Where does the soup run out? |
| 7.2 | The soup is in the slipper | Oliver has tested four directions, and the soup took another one | What decides if the ground is no pure square? |
| 7.3 | The order for four wooden shapes | The cap is taken for a hat | What if the test says 0? |
| 7.4 | A letter from a circus | The mule finds the way down between all straight lines | How does one know that a lowest place exists? |
| 7.5 | A goat asks nobody | The goat stands at the highest place with its chin over the fence | How does one come near to nine poles at once? |
| 7.6 | A board that must lie on nine poles | Oliver brings a saw | What if no equation can be solved? |
| 7.7 | The keeper's rule for the fog | Long steps climb out of the valley | Which stride would you take if you did not know the bends? |

## The numbers that must agree

| Thing | Numbers |
|---|---|
| Map of the hut | $h=1200+100(p(x)+p(y))$, $p(t)=3t-t^3$; summit (1, 1) 1600, hollow (-1, -1) 800, passes (1, -1) and (-1, 1) 1200, hut 1200 |
| Slopes and bends | $300(1-x^2)$ and $300(1-y^2)$; $-600x$ and $-600y$, mixed 0 |
| Bowls | $x^2+xy+y^2$, $x^2+3xy+y^2$, $(x+y)^2$; determinants 3/4, -5/4, 0 |
| Saddles | $x^3-3xy^2$ and $(y-x^2)(y-2x^2)$ |
| Pasture | $x^2+2y^2-x$ on the disc of radius 1; -1/4 at (1/2, 0); 9/4 at $(-1/2,\pm\sqrt3/2)$ |
| Poles | 1, 2, 3 in the south, 1, 3, 5 in the middle, 1, 4, 7 in the north; board $3+2x+y$; sum of squares 4 |
| Valley | $\frac12(x^2+10y^2)$ from (4, 1) |

The file `01-ext-critical/land.py` has the helpers for contour lines and surfaces. The other programs of the chapter load it.
