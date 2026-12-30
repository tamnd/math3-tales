---
title: The Gate That Kept Two Rules
form: 2
quote: "I was put on a tray and pushed through a gate, and I came out one step to the right. I had not planned to go anywhere."
by: "Nothing, on the tray"
---

Edmund had owned his shop for thirty years before he moved the largest cupboard and found a door behind it. This hurt his feelings, because he was a locksmith as well as a trader, and he had believed that he knew all his doors by name.

Behind the door was a hall with a floor of white stone, ruled into squares one step wide. Along the walls stood gates of brass, and each of them hummed to itself, like a kettle that has not yet made up its mind. Edmund pushed a square of wood into the first gate, and a rectangle came out on the far side. A wheel went into the second gate and came out oval. A wooden cube went into the third gate and came out so flat that you could have posted it.

![Figure 1. Three gates. The thing on the left goes in, and the thing on the right comes out.](figs/01-en.svg)

Edmund knew at once what to do with a hall like that. He put up a notice: *One push, one penny.*

Two children were in the shop on most afternoons: Oliver, who tried things, and Alice, who drew them. Oliver had two arrows that he wanted to send through, and he had one penny. He turned the penny over, in case there was another one on the back.

"If I tie the two arrows together and push once," he asked, "is that the same as pushing them one by one?"

Edmund did not know. He weighed the penny twice while he thought about it. For some gates the answer turns out to be yes and for some it is no, and most of what one can do with a gate depends on it.

## What goes in and what comes out

In front of each gate there was a brass nail in the floor, and behind it there was another one. An arrow lay with its tail on the nail. Its tip was so many steps to the right and so many steps forward, and these two numbers say everything about it. The arrow $(3,2)$ goes three steps to the right and two forward. A minus sign means to the left, or backward. A list of numbers like this is a **vector**. The arrow $(0,0)$ has no length at all. It is the nail itself, and it is called the **zero vector**, $\mathbf 0$.

The first gate doubled the first number and left the second one in peace. In this tale we call the gate $T$ and write its habit in one line. (Later tales use the letter $T$ for whichever gate they look at.)

$$T(x,y)=(2x,y)$$

In the brackets on the left is what goes in. After the equals sign is what comes out.

| Goes in | Comes out |
|---|---|
| $(3,2)$ | $(6,2)$ |
| $(-1,4)$ | $(-2,4)$ |
| $(0,3)$ | $(0,3)$ |
| $(0,0)$ | $(0,0)$ |

![Figure 2. The stretch gate at work. Each arrow keeps its height, and its width is doubled.](figs/02-en.svg)

A rule that gives exactly one output for each input is called a **map**. All the things that may go in form the **domain**, and the space in which the results lie is the **target space**. They need not be alike. The third gate takes in solid things with three measurements and gives out flat things with two.

## One push for two arrows

Oliver's arrows were $\mathbf u=(1,2)$ and $\mathbf v=(3,1)$. To add two arrows, you lay the tail of the second one on the tip of the first. In numbers, you add first to first and second to second. So he tied them together, got $\mathbf u+\mathbf v=(4,3)$, and spent his penny. Out came $(8,3)$.

Alice had two pennies, and she tried the honest way. She pushed $\mathbf u$ through and got $(2,2)$. She pushed $\mathbf v$ through and got $(6,1)$. Then she laid the results tail to tip on the far side, and the tip was at $(8,3)$ too.

![Figure 3. Two roads to the same place. Oliver adds and then pushes. Alice pushes and then adds.](figs/03-en.svg)

This was not luck. Oliver doubled $1+3$, and Alice added the doubles of $1$ and $3$. Doubling the whole is the same as doubling each part, whatever the numbers are. So for this gate, and for all pairs of arrows:

$$T(\mathbf u+\mathbf v)=T(\mathbf u)+T(\mathbf v)$$

That is the first rule. The second one is about stretching. Take $\mathbf w=(2,1)$ and make it three times as long before the gate: $(6,3)$ goes in and $(12,3)$ comes out. Or push $\mathbf w$ through first, get $(4,1)$, and stretch that three times: $(12,3)$ again. It works in the same way for seven times, for half, and for minus one, which turns an arrow round. For each number $c$:

$$T(c\,\mathbf u)=c\,T(\mathbf u)$$

![Figure 4. The second rule. Three times as long before the gate, or three times as long after it.](figs/04-en.svg)

A gate that keeps both rules for all arrows and all numbers is called a **linear map**. Now see what this does to Edmund's income. Alice has paid for $\mathbf u$ and for $\mathbf v$. Suppose somebody wants to know what becomes of $5\mathbf u-2\mathbf v$. She does not need the gate any more:

$$T(5\mathbf u-2\mathbf v)=5\,T(\mathbf u)-2\,T(\mathbf v)=5(2,2)-2(6,1)=(-2,8)$$

Two pennies had bought the answer for every arrow that can be made from $\mathbf u$ and $\mathbf v$ by stretching and adding. On this floor that is every arrow, because $\mathbf u$ and $\mathbf v$ do not lie on one line. This is what the two rules are for. A few answers, honestly paid for, give all the others.

## The red gate

At the end of the row stood a red gate. It took whatever you gave it and set it down one step farther to the right:

$$F(x,y)=(x+1,\ y)$$

Oliver said that this was the only decent gate in the hall. The others pulled wheels into eggs and squashed cubes. This one bent nothing and stretched nothing, so if any gate was linear, it was the red one. To prove it, he borrowed a tray from Edmund and put nothing on it. He carried the nothing to the nail and pushed it through. From the far side Alice called that it had come out one step to the right of the other nail.

::: {.verse}
**Nothing on a Tray**

| He carried Nothing on a tray
|     And held it rather tight.
| He pushed it through, and there it lay,
|     One step towards the right.
|
| "But Nothing has no feet," she said,
|     "And never cared to roam.
| A gate with both rules in its head
|     Leaves Nothing safe at home."
|
| So push a Nothing through a door
|     Before you trust the rest:
| If Nothing moves across the floor,
|     The gate has failed the test.
:::

The verse has a reason behind it. Stretch any arrow $0$ times, and only the nail is left. If the second rule holds, then $T(\mathbf 0)=T(0\,\mathbf u)=0\,T(\mathbf u)=\mathbf 0$. So a linear map always leaves zero at zero, and the red gate does not.

It breaks the first rule too. Oliver's two arrows come out as $F(1,2)=(2,2)$ and $F(3,1)=(4,1)$, and together that is $(6,3)$. The bundle $(4,3)$ comes out as $(5,3)$. Each push adds one step, so two pushes add two steps, and one push for the bundle adds only one:

![Figure 5. The red gate with Oliver's two arrows. Added after the gate they reach (6, 3). Added before it they reach (5, 3).](figs/05-en.svg)

A pure shift, or a linear map with a shift behind it, is called **affine**. Such maps are useful, and one of them will move a whole village in tale 6.7. But the bargain with the pennies does not hold for them. The word is a trap for everybody who remembers school, because $y=2x+3$ is called a linear function there. Its graph is a straight line, yet the $3$ is a shift, so in this hall it is only affine.

## Two more gates that fail

Is a gate linear if it leaves zero alone? Oliver, who had learned his lesson, now tested everything with the tray, and the next gate passed. Nothing went in, and nothing came out, just where it should. Then Alice laid a broomstick across the floor and pushed that through. It came out as a smile.

![Figure 6. The bending gate keeps the zero vector where it is, but a straight broomstick comes out curved.](figs/06-en.svg)

This gate pushes everything forward by a quarter of the square of its first number: $B(x,y)=(x,\ y+x^2/4)$. The arrow $(2,0)$ comes out as $(2,1)$. The arrow twice as long, $(4,0)$, ought to come out as $(4,2)$, but it comes out as $(4,4)$. So a gate that moves the zero vector is not linear, but a gate that keeps it may still break the rules.

The broomstick is a better test, because a linear map keeps straight lines straight. Take a stick through the places $(0,1)$, $(1,2)$ and $(2,3)$. To get from one place to the next, you add the arrow $(1,1)$ each time. The stretch gate sends the three places to $(0,1)$, $(2,2)$ and $(4,3)$, and now you add $(2,1)$ each time. That is $T(1,1)$, as the first rule says. By the second rule, half of $(1,1)$ becomes half of $(2,1)$, and so on for every piece of the stick. So all places of the stick come out on one straight line. There is one exception: if the arrow along the stick comes out as zero, the whole stick becomes a point. Lines with the same direction come out with the same direction as well.

The last gate was sulky. It let an arrow through unchanged if the arrow lay exactly along the row of tiles to the right or left. Everything else it swallowed, and gave back $\mathbf 0$. Stretch an arrow, and it still lies flat or still does not, so the second rule holds. But the first rule fails. Sent one by one, $(1,0)$ comes out as $(1,0)$ and $(0,1)$ comes out as nothing, which makes $(1,0)$ together. Tied together they are $(1,1)$, and the gate swallows the bundle whole. So a gate can keep one rule and break the other, and we must ask for both.

## Honest gates outside the hall

The two rules speak only of adding and stretching. So they make sense for everything that can be added and stretched, and there are maps of this kind in places where nobody has seen an arrow. The first two in the table are at work next door, where a baker turns shopping lists into bills.

| What goes in | What comes out | The two rules |
|---|---|---|
| A shopping list | The bill | Kept. Two lists, $11$ and $18$ pence, make one list for $29$ pence |
| A shopping list | The bill with $2$ pence for delivery | Broken. Two orders pay the $2$ pence twice, one order pays them once |
| A curve | Its slope at each place | Kept. The slope of a sum is the sum of the slopes |
| The side of a square | Its area | Broken. Sides $1$ and $1$ have areas $1$ and $1$, but side $2$ has area $4$ |

The slope of a curve at a place says how steeply it climbs there: how many steps up for one step to the right. In school it is called the derivative, and taking it is a linear map. The delivery charge does what the red gate does. It is added once for each push, however much is in the bundle.

## The road so far

![Figure 7. What to ask a gate. The first question is quick, but only the two rules decide.](figs/07-en.svg)

So Oliver has his answer. If the gate is linear, one push for the bundle is as good as two. Edmund changed his notice to *One push, two pence*, and Alice chalked these lines under it:

::: {.verse}
**The Two Rules**

| Join two and push, or push and join,
| The place is one, so save a coin.
| Stretch first or last, by three or ten,
| The far side finds them equal then.
| A shift is out, though straight and neat:
| It moves the nought beneath your feet.
| A curve is out, though nought may stay:
| It bends the broom that came that way.
| And one rule kept will never do,
| For linear means keeping two.
:::

Meanwhile Oliver had stood his umbrella upright in front of the third gate, the one that made cubes flat, and pushed. There was no umbrella on the far side. There was only a dot. Where does a thing go when it comes out as nothing?

## The mathematical secret

> **Linear map.** Let $V$ and $W$ be vector spaces. A map $T:V\to W$ is **linear** if for all vectors $\mathbf u,\mathbf v$ in $V$ and all numbers $c$
>
> $$T(\mathbf u+\mathbf v)=T(\mathbf u)+T(\mathbf v)\qquad\text{and}\qquad T(c\,\mathbf u)=c\,T(\mathbf u).$$
>
> **Consequences.** $T(\mathbf 0)=\mathbf 0$, and $T(a\mathbf u+b\mathbf v)=a\,T(\mathbf u)+b\,T(\mathbf v)$. If $S:W\to U$ is linear too, then "first $T$, then $S$" is linear.
>
> **Affine map.** A map $\mathbf v\mapsto T(\mathbf v)+\mathbf b$ with $T$ linear and $\mathbf b$ fixed. It is linear only if $\mathbf b=\mathbf 0$.

Read $T:V\to W$ as "$T$ takes things from the space $V$ and gives things in the space $W$". A vector space is any collection of things that can be added and stretched by the usual laws: arrows, lists, curves. The sign $\mapsto$ stands between what goes in and what comes out.

The first rule gives the second one for whole numbers, because $3\mathbf u$ is $\mathbf u+\mathbf u+\mathbf u$. It gives it for fractions too: two halves of $\mathbf u$ make $\mathbf u$, so $T(\frac12\mathbf u)$ taken twice is $T(\mathbf u)$, and $T(\frac12\mathbf u)$ must be half of $T(\mathbf u)$. But $\sqrt2$ is not a fraction, and no such adding of equal parts reaches it. So the definition asks for both rules.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Map | One thing goes into a gate, one thing comes out | Say exactly what depends on what |
| First rule | Two roads that meet at $(8,3)$ | Push a sum in one go |
| Second rule | Three times as long, before or after | Know all lengths from one |
| Zero stays | Nothing on a tray | A quick first test: a gate that moves zero is not linear |
| Lines stay lines | A broomstick | See with your eyes that a gate cheats |
| Affine map | One step on top for each push | Shifts, and bills with a delivery charge |

## Think about it

1. A gate sends $(1,2)$ to $(5,0)$ and $(2,4)$ to $(9,0)$. Without another push, can you say whether it is linear?
2. Why does the bill with the delivery charge pass neither of the two rules? What would the baker have to do to make it linear again?
3. The mirror gate turns $(x,y)$ into $(-x,y)$. A right hand comes out as a left hand. Is the gate linear all the same?

::: {.answers}
**Answers.** 1. It is not linear. $(2,4)$ is twice $(1,2)$, so the second rule asks for $(10,0)$. 2. The $2$ pence are added once for each order. Two orders together pay them once and not twice, and an order three times as large does not pay them three times. Without the charge, or with the charge hidden in the price of each roll, the bill is linear. 3. Yes. It changes the sign of the first number, and the opposite of a sum is the sum of the opposites. A linear map need not keep the shape, and it need not keep left and right.
:::

## History notes

**A book that came too early.** In 1888 Giuseppe Peano, who taught in Turin, published a book about calculating with geometric things. In one chapter he wrote down the laws for objects that can be added and multiplied by numbers, without saying what the objects are. Among his examples are functions, and not only arrows. He also defined the linear maps between such systems and how to add them and carry them out one after another. The historians of MacTutor write that it is hard to believe the text is from 1888, and that the book seems to have had little influence for many years. Edmund's two rules were in print, and few people read them.

*Source: J. J. O'Connor and E. F. Robertson, "Abstract linear spaces", MacTutor History of Mathematics Archive.*

**Long letters on the road.** A British manual for road markings says how to paint the word SLOW. The capitals are enlarged and, where appropriate, stretched to one of two standard sizes: 1,600 millimetres where the speed limit is 40 miles per hour or less, and 2,800 millimetres on faster roads. From a driver's seat the road is seen at a flat angle and everything on it looks short, so a long letter looks nearly right. Stretching in one direction only is the work of the first gate in Edmund's hall, except that his gate makes things wider and the painters make them longer.

*Source: "Traffic Signs Manual", chapter 5, Road Markings, 2003, sections 22.2 and 22.45, Wikisource.*
