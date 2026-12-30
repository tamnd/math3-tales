---
title: The Road That Was Paid For Twice
form: 2
quote: "Two countries count me as their own. You would think that one of them would mend the holes."
by: "The road between the two countries"
---

The two ambassadors were stuck in Edmund's door. Neither of them would go in second, so they had gone in together, and now Professor Abel pushed from the street while Oliver and Alice pulled from the shop. They came in with a noise like a cork, and each bowed to the other to show that nothing had happened.

One came from the Level Country, which is as flat as a table and goes on for ever to the east and west, the north and south. The other came from the Steep Country. It stands straight up like a wall, and also goes on for ever, up and down and along. The two countries touch, and where they touch there is a road.

Each of the ambassadors had a list with two keys. With these the brass pin can be brought to every place in his country, and to no other place. Now the two countries wanted one set of keys between them, and it had to be the smallest one. Two keys and two keys are four, so Edmund wrote down four. Then his eye fell on his own price list. There it said that the broom cupboard, where the pin can go in all three directions, costs three. How many keys do two countries need together?

## Two countries and one road

We let the pin start at a stone on the road. The first number says how far it goes along the road to the east, the second how far north, the third how far up. The Level Country $U$ then has all places $(x,y,0)$, and the Steep Country $W$ has all places $(x,0,z)$. Both are planes through the stone.

![Figure 1. The Level Country lies, the Steep Country stands. The road is in both.](figs/01-en.svg)

The road has the places $(x,0,0)$. It lies in $U$ and it lies in $W$. What lies in both spaces is called their **intersection**, written $U\cap W$. It is a space again. If two vectors are both in $U$ and both in $W$, then neither country lets their combinations out, and so these are also in both. The zero vector, our stone, is always there. Two countries that have nothing else in common have at least that.

The ambassadors had not noticed the road on their lists. Each of them noticed it now, and each explained that it had always belonged to his country. As a matter of fact they were both right.

::: {.verse}
**Whose Is the Road?**

| "The road is mine," the Level said,
|     "It lies as flat as flour."
| "It's mine," said Steep, "it is the bed
|     On which I build my tower."
|
| So each had paid, and each was proud
|     And put it in his sum,
| And Edmund counted, half aloud,
|     Four fingers and no thumb.
|
| "That's two and two," he said, "but see,
|     One road is counted twice.
| Take one from four and leave me three,
|     And three shall be the price."
:::

## Both together is more than both

Before we believe the poem, we must know what the two countries want to buy. Oliver thought that it was enough to reach every place in the one and every place in the other. But a set of keys does not stop at a frontier. If one key goes one step north, to $(0,1,0)$, and another goes one step up, to $(0,0,1)$, then somebody will turn them one after the other. The pin comes to $(0,1,1)$, and that place is in neither country.

![Figure 2. One step north in the one country, one step up in the other. The pin arrives at a place that belongs to neither.](figs/02-en.svg)

So the two countries simply thrown together are not a space. The smallest space that holds both has all places that one can reach with a vector $\mathbf u$ from $U$ and then a vector $\mathbf w$ from $W$. It is called the **sum** $U+W$. Here it is everything, because $(x,y,z)=(x,y,0)+(0,0,z)$. That is why the answer had to agree with the price of the broom cupboard.

## The road first

Edmund put the ambassadors' lists aside and began with the road. For the road alone he needs one key, $(1,0,0)$. An independent list can always be filled up to a basis. So he filled up for the Level Country with $(0,1,0)$, and then he began again at the road and filled up for the Steep Country with $(0,0,1)$. On the counter lay one key for the road, one more for the first country and one more for the second.

The same thing works with every two spaces, and it gives a rule. The keys for the common part are in the count of $U$ and in the count of $W$. If one adds the two counts, these keys have been counted twice, and they must be taken off once:

$$\dim(U+W)=\dim U+\dim W-\dim(U\cap W)$$

For the two countries this is $2+2-1=3$.

But is Edmund's set really without a spare? Suppose that his three keys make a round trip, and bring the key of the Steep Country to one side:

$$z\,(0,0,1)=-x\,(1,0,0)-y\,(0,1,0)$$

The left side is a place in the Steep Country. The right side is a place in the Level Country. It is the same place, so it is on the road, and the road key alone reaches it, with $t$ turns. Then $z\,(0,0,1)=t\,(1,0,0)$. But these two keys are a basis of the Steep Country, and in a basis no place has two recipes. So $z=0$. What remains is a round trip with the two keys of the Level Country, and these are a basis too. So $x$ and $y$ are $0$ as well.

With two other spaces there are three groups in place of three keys: the common keys, the extra keys of $U$ and the extra keys of $W$. Take a round trip of all of them. What the extra keys of $W$ do in it, keys of $U$ can do as well. So it lies in $U\cap W$, and the common keys alone can do it. The common keys and the extra keys of $W$ are a basis of $W$, so no extra key of $W$ was turned. What remains is a round trip with a basis of $U$, and there no key was turned either. The set is independent. It also reaches each $\mathbf u+\mathbf w$, because it holds a basis of $U$ and a basis of $W$. So it is a basis of $U+W$.

Then the two governments ordered keys for their treasuries. The locks there have ten bolts, so a key is a list of ten numbers. The one treasury needs five keys, the other four, and the part that both sets can open needs two.

![Figure 3. Five keys and four keys, and two of them in both lists. One needs seven.](figs/03-en.svg)

This time Edmund wrote $5+4-2=7$ at once, and he looked at the ambassadors as if he had never done it in any other way.

## Two lists without a common key

"And how should I have seen it from the lists?" asked Edmund, for he does not like to be corrected by his own door. He laid them side by side.

| The Level Country | The Steep Country |
|---|---|
| $\mathbf u_1=(1,1,0)$ | $\mathbf w_1=(1,0,1)$ |
| $\mathbf u_2=(1,-1,0)$ | $\mathbf w_2=(1,0,-1)$ |

There is no key that stands on both lists, so one finds nothing to take off. But many lists of keys belong to the same country. To find the common part one has to ask for the places that both lists reach:

$$a\mathbf u_1+b\mathbf u_2=c\mathbf w_1+d\mathbf w_2$$

The second number of each vector gives $a-b=0$, the third gives $0=c-d$, and the first gives $a+b=c+d$. So all four weights are equal, and there is one free choice. For the weight $1$ both sides are $(2,0,0)$, a place on the road.

![Figure 4. The keys of the two lists, each pair turned once. The two lists have no key in common, and still they meet on the road.](figs/04-en.svg)

So one either looks for a basis of the common part, or one puts all four keys into a matrix and counts the pivots. Here there are three, and the fourth key is a recipe: $\mathbf w_2=\mathbf u_1+\mathbf u_2-\mathbf w_1$.

## When two spaces have to meet

The rule can also be read from the other end. Two planes through the same point of our own space cannot make more than dimension $3$ together. So their common part has at least the dimension $2+2-3=1$, and they share a whole line. Try to put two sheets of card through each other so that they have only one point in common. If the sheets are large enough, it cannot be done.

| Two spaces | $\dim U$, $\dim W$ | In common | Together |
|---|---|---|---|
| The same line twice | $1$, $1$ | $1$ | $1$ |
| Two different lines | $1$, $1$ | $0$ | $2$ |
| A plane and a line that is not in it | $2$, $1$ | $0$ | $3$ |
| Two different planes in space | $2$, $2$ | $1$ | $3$ |
| Two planes in a space of dimension $4$ | $2$, $2$ | at least $0$ | at most $4$ |

![Figure 5. Two lines, a plane and a line, two planes. What is common is orange.](figs/05-en.svg)

In the last row the rule forces nothing. In dimension four the plane of all $(x,y,0,0)$ and the plane of all $(0,0,z,w)$ have only the zero vector in common. One cannot put that on a table, but one can calculate with it.

Large spaces meet even if nobody has arranged it. Two observatories write down each day as a list of ten numbers. All days of the one are combinations of seven independent patterns, and all days of the other of seven other independent patterns. Then the two spaces share at least $7+7-10=4$ dimensions, and one knows this without having seen a single pattern.

If only $\mathbf 0$ is in common, nothing is taken off, and the sum is called **direct** and written $U\oplus W$. Then each vector of the sum is $\mathbf u+\mathbf w$ in one way only. Two ways would differ by a vector that is in both spaces, and only $\mathbf 0$ is. So it was with the settings of the machine at the college, with the part that it hears and the part that it does not. Our two countries are different, for $(1,1,1)$ is $(1,1,0)+(0,0,1)$ and also $(0,1,0)+(1,0,1)$. The step along the road can be made in either country.

## A third ambassador

While they were still counting, a third ambassador came up the steps, and Oliver at once began to subtract for three. With three rings of keys one may do that: add the three, take off what is common to each pair, and add what is common to all. With spaces it goes wrong. Take three roads through the stone, all in the Level Country: one to the east, one to the north, and one to the north-east. Any two of them share only the stone. So there is nothing to take off, and the count is $1+1+1=3$. But all three lie in one plane, and two keys are enough.

![Figure 6. Three roads through one point. Any two have only the point in common, and all three lie in one plane.](figs/06-en.svg)

The third road has only the stone in common with each of the others, but it lies in the sum of the two, and no comparison of pairs can show that. One must go step by step. First make one space of the first two, and then use the rule for this space and the third: $2+1-1=2$.

## The road so far

![Figure 7. The way to count the keys for two spaces.](figs/07-en.svg)

The ambassadors paid for three keys, and each of them paid half of the road. They went out through the door one after the other, since Alice had thought of asking them to bow in the doorway, and a person who bows has to stand still.

::: {.verse}
**How to Count Two Countries**

| First take the land that both possess
| And cut its keys, no more, no less.
| Then cut what else the first will need,
| And then the second, and take heed:
| If still a third comes up the stair,
| Make one large country of the pair,
| And let it meet the third, and then
| Begin to count the same again.
:::

Where the road leaves the two countries there is a gate with a customs house. Whoever comes through it, says Edmund, comes out changed, the tall and the short, the level and the steep, and all by the same rule. What happens to a world when all of it goes through a gate?

## The mathematical secret

> **Sum and intersection.** Let $U$ and $W$ be subspaces of a space $V$. Then these are subspaces too:
>
> $$U+W=\{\mathbf u+\mathbf w:\mathbf u\in U,\ \mathbf w\in W\},\qquad U\cap W=\{\mathbf v:\mathbf v\in U\text{ and }\mathbf v\in W\}$$
>
> **Theorem.** If $U$ and $W$ have finite dimension, then
>
> $$\dim(U+W)=\dim U+\dim W-\dim(U\cap W)$$
>
> **Consequence.** If $V$ has dimension $n$, then $\dim(U\cap W)\ge\dim U+\dim W-n$.
>
> If $U\cap W=\{\mathbf 0\}$, the sum is **direct**, written $U\oplus W$, and each vector in it is $\mathbf u+\mathbf w$ in exactly one way.

The sign $\in$ means "is in", and the braces with a colon mean "all of these for which that is true". The sign $\ge$ in the consequence is there because $U+W$ may be smaller than all of $V$, and then the two share more.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Intersection | The road that lies in both countries | Find what two spaces share |
| Sum | One step north, then one step up | The smallest space that holds both |
| The formula | The road key first, and then what each still needs | Count without counting twice |
| Compare spaces, not lists | Two pairs of keys that meet on the road | Find a common part that no list shows |
| Forced meeting | Two sheets of card through one point | Know that a common part exists |
| Three spaces | Three roads in one plane | Remember to go step by step |

## Think about it

1. Two spaces of dimension $4$ lie in a space of dimension $6$. How much do they share at least?
2. One plane is spanned by $(1,0,0)$ and $(0,1,1)$, another by $(1,1,1)$ and $(0,0,1)$. Find a vector, not $\mathbf 0$, that lies in both.
3. When is $U+W$ no larger than $U$? What does the formula say then?

::: {.answers}
**Answers.** 1. At least $4+4-6=2$ dimensions. 2. For example $(1,1,1)$, which is the sum of the first two keys. The planes are different, so they share only the line through it. 3. When all of $W$ lies in $U$. Then $U\cap W=W$, and the formula says $\dim U+\dim W-\dim W=\dim U$.
:::

## History notes

**Another Alice.** Alicia Boole was born in Cork in 1860, and her friends called her Alice. She had no formal education. When she was about eighteen, her sister's later husband Howard Hinton brought a lot of small wooden cubes to the house, and with them she began to think about space with four dimensions. She found that there are exactly six regular convex solids in it. She followed how such a solid changes while it passes through our own space, and she made the slices out of cardboard. In 1895, when she was Mrs Stott, she sent photographs of her models to Pieter Schoute, who was studying the same slices, and after that they worked together for almost twenty years. The formula of this tale was already in the work of Hermann Grassmann. In Alice's four dimensions it is the reason why two planes need not share more than one point.

*Source: "Alicia Boole Stott" and "Hermann Grassmann", MacTutor.*
