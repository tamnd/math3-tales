---
title: Three Months of Crumpled Maps
form: 2
quote: "I don't mind which country I live in, if both my arms may come too."
by: "The baker on the line"
---

By the third month nobody could remember the colour of the carpet in the map room. It lay under crumpled maps, up to the knees of the royal geographers, and a footman with the tea had to wade. The palace of Topolia stands on a low hill, and the man who built it had such a dislike of straight lines that the path from the gate winds round seven fountains, and round one of them twice. So Alice, Oliver and Professor Abel came late and a little giddy, and one more map flew past their ears.

The King had two children and one kingdom. He wished to give a part of it to each child, and he had put down on paper how it was to be done.

| | The wish of the King | His reason |
|---|---|---|
| 1 | Each child gets a part with somebody in it | Or there will be tears |
| 2 | Nobody belongs to both parts | Or there will be war |
| 3 | Nobody is left out | The King cannot bear leftovers |
| 4 | Each resident has a little room on all sides that is in the same part as he is | Nobody shall be abroad when he stretches his arms |

The geographers had tried for three months. Oliver looked at the four wishes, took a pencil, drew one line from north to south, and gave the pencil back. Why had nobody thought of that?

## The baker on the line

Somebody always lives on the line. This time it was a baker, and the geographers asked Oliver to which part he belonged.

Say that he belongs to the east. Then he needs a little room on all sides, and all of it must be in the east. It may be as small as you like, a hand's breadth will do. But he stands on the line, so the left part of his room is in the west, however small he makes it. The fourth wish is broken.

![Figure 1. The baker B lives on the line. Each room round him, large or small, has places on both sides.](figs/01-en.svg)

In Topolia such a set of residents has a name. A set is **open** if each of its residents has some room on all sides that still belongs to the set. Where the land itself ends, at a coast or at the end of a road, nobody asks for room beyond the end. Books call such a room a **neighbourhood**. So the fourth wish says that both parts must be open, and Oliver's east was not.

| Who gets the line? | What goes wrong |
|---|---|
| The east | The baker's left arm is in the west, wish 4 |
| The west | The baker's right arm is in the east, wish 4 |
| Both | The baker belongs to both, wish 2 |
| Nobody | The baker is left out, wish 3, and there is no bread |

Oliver moved the line. He bent it, and he drew it in a spiral. But each new line had somebody new on it, and at this point he looked down and understood the floor.

::: {.verse}
**The Man on the Border**

| "You live exactly on the line.
|     Which half would you like best?"
| "If I say East," said he, "that's fine,
|     But my left arm is West.
|
| And if I choose the West instead,
|     My right arm is next door."
| "Another map," the mapman said,
|     And threw it on the floor.
|
| They moved the line to Cobbler Street.
|     The cobbler's arms were wide.
| They moved it out among the wheat.
|     The scarecrow stood astride.
:::

## A walk from one child to the other

A hundred lines that fail prove nothing about the next one. Perhaps the King needs no line at all, but some cunning pattern of dots and islands. We need one reason that settles every division there could ever be, and the professor found it on a road.

Suppose that somebody has fulfilled all four wishes. The elder child lives in the west part, the younger in the east part, and a road joins the two houses. Set out from the elder child's door. The first steps are in the west, because the door has some room on all sides. Go on as long as you have not trodden on the east. At the younger child's door this must be over, so the first stretch, the one without any east in it, ends at some place on the road. Call this place $E$. To which part does it belong?

If $E$ belongs to the west, it is not yet the younger child's door, and it has room on both sides, all of it in the west. Then the road is still in the west a few steps after $E$, and the stretch did not end at $E$. If $E$ belongs to the east, it is no longer the elder child's door, and it too has room on both sides, all of it in the east. Then the road was in the east already a few steps before $E$, and the stretch ended sooner. So $E$ can be in neither part, and wish 3 is broken after all.

![Figure 2. Where the first stretch ends. If E is west, the stretch goes on. If E is east, it ended sooner.](figs/02-en.svg)

It does not matter how the parts look. Each division in the world has such a place $E$ on this road, and there the baker lives.

A division as the King wants it is called a **separation** of the space: two open parts, neither of them empty, with nothing in common and with nothing left out. A space that has no separation is called **connected**. The kingdom on the map is connected, for a road joins any two of its houses. The geographers had been asked for a thing that does not exist, and when the King heard this he was so relieved on their behalf that he ordered cake.

Look at what the reason needs. There has to be a road between the two houses. Two islands with water between them, where only the land counts, have no such road, and there the four wishes come true at once. And the road must have no gap. If one place is missing, the first stretch may end exactly in the hole, where nobody lives who could complain. Even a road that has a place for each fraction is not good enough. No fraction is equal to $\sqrt2$, so nobody lives at that spot. You can cut the road there, and all four wishes are fulfilled.

## A country on a list

So far we have drawn the kingdom on paper, and paper makes us think of gaps and distances. The four wishes speak only of open sets. To give a country it is enough to write down which sets are open.

Here is a very small one. It has two places, the hall $H$ and the cupboard $C$. The cupboard is so narrow that whoever stands in it and wants some room must take the hall as well. Somebody in the hall needs nothing from the cupboard. So the list says: open are the empty set, the set $\{H\}$ and the whole $\{H,C\}$. Can the King divide this country? There are only two places, so the parts would have to be $\{H\}$ and $\{C\}$. But $\{C\}$ is not on the list. The country has two places, you can count them, and it is connected.

| Country | Its open sets, besides $\varnothing$ and the whole | A separation |
|---|---|---|
| Hall and cupboard | $\{H\}$ | none, it is connected |
| Two rooms, each with its own window | $\{H\},\ \{C\}$ | $\{H\}$ and $\{C\}$ |
| Three rooms $1,2,3$ | $\{1\},\ \{3\},\ \{1,2\},\ \{1,3\}$ | $\{1,2\}$ and $\{3\}$ |

![Figure 3. Three small countries. Each dashed bubble is an open set of the list. The orange line marks a separation.](figs/03-en.svg)

## Open and closed at once

In the corner hung a plan of two houses, the Observatory and the House of History, with a corridor between them. The professor took his eraser and rubbed out the corridor. Now the two houses were the whole world.

Each house is open, since everybody in it has some room, and this room lies in the house. A set is **closed** if what is left over is open. What is left over when you take the Observatory away is the House of History, and that is open. So the Observatory is closed as well. Oliver protested, because a shop is either open or closed. But in Topolia the word "closed" says something about the others, about those outside the set, and nothing prevents them from having room too.

![Figure 4. With the corridor the plan is connected. Without it each house is open and closed.](figs/04-en.svg)

The empty set and the whole space are open and closed in each country. Any other set that is both is a part for the King, and what is left over is the second part. So a space is connected exactly when no other set is open and closed.

There is a third way to say it, and Alice liked it best, because one can play it. Each resident gets a flag, red or blue. The rule is that each resident has a little room in which all flags have his colour. Then the red ones are an open set, and the blue ones too. If both colours occur, that is a separation. So in a connected country all the flags have one colour. We shall call this the **flag test**.

It means that you can go from the small to the large. If a thing never changes within a little room round each resident, then in a connected country it is the same everywhere, for people who have never met. In a country in two pieces it may well be red here and blue there.

The flag test also lets us build large connected sets from small ones. Let two connected sets have one place in common. Inside each of them all flags agree with the flag of this place, so all of them agree.

The second way adds single places at the edge. Let $A$ be a connected set, and $p$ a place such that each room round $p$, however small, has some resident of $A$ in it. In a small room round $p$ all flags are like the flag of $p$. Somebody of $A$ is in this room, so $p$ has the flag of $A$. You may add such places to $A$, one of them or all, and the set stays connected.

![Figure 5. Two ways to build. A common place carries the colour across, and a place at the edge gets the colour of its neighbours.](figs/05-en.svg)

## The thermometer that could not skip

The tea was made. The water in the kettle had $20$ degrees at the beginning and $80$ at the end. Nobody had looked in between. Did it ever have exactly $50$?

It did, and the reason is the King's trouble turned round. The temperature changes with time, and it changes **continuously**. A small enough room of time round a moment brings only temperatures as near to the one at that moment as you like. Suppose that $50$ was skipped. Give each moment a flag, blue if the water was below $50$ and red if it was above. If the water has $49.9$ degrees at some moment, it is below $50$ for a little while before and after as well, so the rule of the flags is kept. The first moment has a blue flag, the last a red one. But the time from the first moment to the last is a road without gaps, so all its flags are the same. That cannot be, and so $50$ was not skipped.

![Figure 6. The water goes from 20 to 80 degrees. It may even fall back on the way, but it cannot avoid 50.](figs/06-en.svg)

The same reason works far from any kettle. A map $f$ gives each place $x$ of one space a place $f(x)$ of another, and it is continuous if each room round $f(x)$, however small, catches all that comes from some room round $x$. The places $f(x)$ together are the **image**. Suppose that somebody divides the image into a red part and a blue part. Then give each $x$ the flag of $f(x)$. A small enough room round $x$ lands in the part of one colour, so the rule of the flags is kept, and both colours occur. Then the first space is divided too. So **the image of a connected space is connected**.

On the line this is the **intermediate value theorem**. The connected sets of numbers are the ones without holes, the intervals: as soon as a number between two of its numbers is missing, one can cut the set there. A continuous function on an interval has an image without holes, so it takes each value between any two of its values.

Without "continuous" it is false. There were five cakes on the King's plate. The next time anybody looked there were three, and there had never been four, because the King takes cakes in pairs.

What is it for? You can find out that an equation has a solution without knowing the solution. If a continuous function is negative at one end of an interval and positive at the other, it is zero somewhere in between. Then halve the interval, keep the half in which the sign changes, and you come as near to the zero as you like. The workshop at the end of the chapter does this with a candle.

## The road so far

![Figure 7. From the four wishes to the thermometer.](figs/07-en.svg)

The King may still give his children the crown and the sceptre. The land stays in one piece, and neither better geographers nor three more months would help. On each road from one part to the other there would be a baker with no country.

::: {.verse}
**All of One Colour**

| Give each a flag of blue or red,
|     And let the neighbours see
| That round each cottage, barn and shed
|     The colours all agree.
|
| Then walk as far as roads will run,
|     Through town and field and dew:
| If red's the flag where you've begun,
|     You'll never meet a blue.
:::

The King ate the next cake all by itself, to show that he could. If a land cannot be cut in two, he said, there were other things in a palace. From the chapel came a long, deep note that seemed to have no end at all. Can one divide something that has infinitely many parts to begin with?

## The mathematical secret

> **Connected.** A separation of a topological space $X$ is a pair of open sets $U,V$ with $U\neq\varnothing$, $V\neq\varnothing$, $U\cap V=\varnothing$ and $U\cup V=X$. The space is connected if it has no separation. A subset is connected if it is connected with the subspace topology, in which only the part of each open set that lies in the subset counts.
>
> **Three equal tests.** $X$ is connected $\iff$ only $\varnothing$ and $X$ are both open and closed $\iff$ each continuous map $X\to\{0,1\}$ is constant, where $\{0,1\}$ has the discrete topology.
>
> **Rules.** If $X$ is connected and $f:X\to Y$ is continuous, then $f(X)$ is connected. If connected sets $A_i$ have a common point, their union is connected. If $A$ is connected and $A\subseteq B\subseteq\overline A$, then $B$ is connected.
>
> **On the line.** The connected subsets of $\mathbb R$ are the intervals, the single points and $\varnothing$. So a continuous $f:[a,b]\to\mathbb R$ takes each value between $f(a)$ and $f(b)$.

The numbers $0$ and $1$ are the two colours of the flags. The discrete topology is the list in which each set is open, so the two colours have nothing to do with each other. $\overline A$ is the closure of $A$: the set $A$ together with all places that have somebody of $A$ in each neighbourhood. $\iff$ is read "exactly when".

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Separation | The four wishes of the King | Say exactly what "in two pieces" means |
| Connected | A baker with no country on each road | Know that no border will ever be found |
| Open and closed | Two houses without a corridor | Find the pieces from the list of open sets |
| Flag test | One colour in each little room | Go from "the same nearby" to "the same everywhere" |
| Continuous image | A kettle that cannot skip $50$ degrees | Show that an equation has a solution |
| Common point, edge points | A colour that is passed on | Build large connected sets from small ones |

## Think about it

1. A space has only two open sets, $\varnothing$ and the whole space. Is it connected?
2. Alice takes the road from $0$ to $3$ and removes the place $1$. Give a separation. Is the set of the numbers from $0$ to $1$, without $1$, still open when only this new road counts?
3. The King's lift goes from the cellar, floor $-1$, to the third floor. Must it pass the level of the garden, floor $0$? May one say the same about the number of people in the lift, which was $1$ in the cellar and is $3$ now?

::: {.answers}
**Answers.** 1. Yes. A separation needs two open sets that are not empty and have nothing in common, and there is only one open set that is not empty. 2. The two parts are the numbers from $0$ up to $1$ and the numbers from $1$ up to $3$, both without $1$. The first part is open in the new road: each of its places has some room on both sides, and at $0$ the road itself ends, so there is no other side to ask for. It is closed too, because the other part is open. 3. The lift moves continuously, so it passes floor $0$. The number of people jumps. If two came in at the same moment, there were never $2$ people in the lift.
:::

## History notes

**A proof for something that nobody doubted.** Bernard Bolzano of Prague was one of twelve children, and only he and one brother grew up. In 1817 he published a paper called "Pure analytic proof". It has a proof of the intermediate value theorem, the theorem about our kettle. He wanted to free the calculus from vague pictures of the infinitely small, and in the same work he defined what is now called a Cauchy sequence, four years before Cauchy. His ideas became well known only after his death. A historian writes that Bolzano saw "the need to refine and enrich the concept of number itself". Our road needs the same: at the place $E$, where the first stretch ends, there must be a number and not a hole.

*Source: J. J. O'Connor and E. F. Robertson, "Bernard Bolzano", MacTutor History of Mathematics Archive.*
