---
title: None Missing, None Too Many
form: 2
quote: "Both messengers were right. That is exactly what made us suspicious."
by: "One of the guards, in his report"
---

The red velvet box came by post, and it was empty. A letter was tied to it, from a lady who lived where the railway line stops because it cannot think of anywhere else to go. She wanted a set of keys for her treasure chest. The chest had a flat lid with a brass pin, like all good chests, and she had two conditions.

First, the keys must be able to bring the pin to every place on the lid. Secondly, there must be only one way to do it. She had underlined "one" three times, and the third line had gone through the paper.

Edmund understood the first condition. The second he had never heard before, for who minds having a choice? He gave the box to Oliver and Alice. What do you pack for a customer who wants to reach each place, and each place in one way only?

## A box that is too light

Oliver began with one key, because the postage goes by weight. He took $\mathbf w=(1,1)$, which pushes the pin one square east and one square north at the same time, and he thought that a key that can do two things would be enough.

It could not do them separately. With any number of turns the pin stayed on one slanting line. It came to $(2,2)$ and to $(-5,-5)$, but the place $(3,2)$, two fingers away from the line, had no recipe at all. By a **recipe** we mean a sum such as $3\mathbf u+2\mathbf v$, in which each key has its number of turns, its **weight**.

So something was missing, and Oliver went to the other end of the matter. He put in $\mathbf u=(1,0)$ for the east, $\mathbf v=(0,1)$ for the north, and $\mathbf w$ too, so that nobody could complain.

## A box that is too full

Alice read the letter again and found, on the back, what had happened with the last set. That box had had just these three keys. Every night the lady chose a place, and every night two messengers ran from the tower down to the chest, by different stairs, in case one of them fell. One night the place was $(3,2)$. The first messenger called three turns of $\mathbf u$ and two of $\mathbf v$. The second called one turn of $\mathbf u$ and two of $\mathbf w$.

![Figure 1. Two recipes for one place. The blue and green path has three turns of u and two of v. The orange path begins with one turn of u and goes on with two of w.](figs/01-en.svg)

The guards took one of them for a thief. They could not agree which one.

::: {.verse}
**The Two Messengers**

| "Three turns of u," the first one cried,
|     "And two of v, no more."
| "One turn of u," the next replied,
|     "And two of w," he swore.
|
| They argued till the soup was cold
|     And till the lamps were out.
| The chest stood open. Both had told
|     The truth without a doubt.
|
| And when the one is from the other
|     Subtracted, what is there?
| Some turns that cancel one another
|     And get the pin nowhere.
:::

The last verse is worth doing on paper. Both recipes lead to the same place, so their difference leads to no place but home:

$$(3\mathbf u+2\mathbf v)-(\mathbf u+2\mathbf w)=2\mathbf u+2\mathbf v-2\mathbf w=\mathbf 0$$

Keys have turned, and the pin is at home. Such a round trip means that the three keys are **linearly dependent**. It also works in the other direction. If there is a round trip, one can add it to any recipe, once, twice or a hundred times, and the pin still comes to the same place. So a dependent set has endless recipes for each place that it reaches, and an independent set has never more than one.

## At least one and at most one

Now the lady's two conditions have names. "Every place has a recipe" says that the keys **span** the space. "No place has two recipes" says that they are **linearly independent**. A list of vectors that does both is a **basis** of the space.

| In the box | Recipes for the place $(3,2)$ | Spans the lid? | Independent? | What the lady would write |
|---|---|---|---|---|
| $\mathbf w$ | None | No | Yes | Something is missing |
| $\mathbf u,\mathbf v,\mathbf w$ | More than one can count | Yes | No | Something is too many |
| $\mathbf u,2\mathbf u$ | None | No | No | Both |
| $\mathbf u,\mathbf v$ | One: $3\mathbf u+2\mathbf v$ | Yes | Yes | Thank you |

Look at the third row. This box has two keys, as the last one has, but both push along the same line. Two is the right number for a flat lid, but the two must also push along different lines. The two tests ask for different things, and a box can fail one, or the other, or both.

Why does the lady want all this? With a basis she can send a place as two numbers, and she can be sure that every place has its numbers and that nobody will read them in another way. A basis turns places into lists of numbers and back.

## Not the only right box

Oliver packed $\mathbf u$ and $\mathbf v$, one straight east and one straight north, and supposed that he had found the basis of the lid. Edmund took two crooked keys from the drawer and asked whether they would do as well: $\mathbf p=(1,1)$ and $\mathbf q=(1,-1)$.

One turn of each together is $(2,0)$, so half a turn of each is one square east. Half a turn of $\mathbf p$ and half a turn back of $\mathbf q$ is one square north. They can do the work of $\mathbf u$ and of $\mathbf v$, so they reach the whole lid. They lie on different lines, so neither can be made of the other, and they are independent too. For the place $(3,2)$ the only recipe is $\tfrac52\mathbf p+\tfrac12\mathbf q$.

![Figure 2. Two bases for one lid. Each net has one path to the marked place: three and two turns on the left, two and a half turns and half a turn on the right.](figs/02-en.svg)

The keys of a basis do not need to be straight, or equally long, or at a right angle. Any two keys that do not lie on one line are a basis of a flat lid. So one says "a basis" and not "the basis", and if somebody gives us two numbers for a place, we must ask which basis he used.

## Walking along the row

There was time left before the post, and Edmund had an untidy bench with four keys for the rising kind of lid, where the third number says how far up. He wanted to throw out the ones that were not needed.

Alice walked along the row from the left. She asked each key the same question: can the keys that I have kept so far do your work? If they could, she passed it by. If they could not, she kept it.

![Figure 3. Four keys on the bench. Alice keeps a and c. The key b is two turns of a, and the key d is one turn of a and one of c.](figs/03-en.svg)

This is a good way, and here are the reasons. Each key that she passed by was a recipe of the kept ones, so no place was lost. And the kept ones are independent. If they had a round trip, we could look at the last key in it that turns. The others would do its work, and they stand to its left. But then she would have passed it by, and she kept it. So there is no round trip.

The same walk from the right to the left would have kept $\mathbf d$ and $\mathbf c$ instead. That is another basis, and just as good.

With long rows nobody can see such recipes, and elimination asks the questions for us. We stand the keys up as the columns of a matrix $A$, which is a table of numbers, and work down to the reduced form $R$ of Chapter 2. There each stair begins with a $1$, the **pivot**, and all other numbers in the column of a pivot are $0$. A column with a pivot belongs to a key that Alice keeps.

![Figure 4. The four keys now stand upright, as columns, before and after elimination. The first and the third column have a pivot. The keys to keep are the columns of A, on the left.](figs/04-en.svg)

Look at the second column. In $A$ it is twice the first, since $\mathbf b=2\mathbf a$, and in $R$ it is twice the first too. There is a reason. The round trip $2\mathbf a-\mathbf b=\mathbf 0$ is a solution of $A\mathbf x=\mathbf 0$, where the list $\mathbf x=(2,-1,0,0)$ holds the turns (Chapter 3). Elimination keeps all solutions, so both tables have the same round trips and the same recipes.

The columns themselves do change, and here Oliver made a common mistake. He had the pivot columns of $R$ cut in brass, $(1,0,0)$ and $(0,1,0)$. These two keys never lift the pin, and the keys on the bench did. So $R$ tells us which columns to keep, and we take them from $A$.

A box can also be too light. The keys $\mathbf a$ and $\mathbf c$ are independent, but they reach only a tilted plane in the space above the lid. Then we look for a place that they do not reach, for example $(0,0,1)$, and add a key that goes there. The set is still independent, because the new key is not a recipe of the old ones. We go on until nothing is missing. This must come to an end, because in a space that three keys span, no more than three can be independent.

## Nine lamps

The chest was ready to go. But a basis is good for more than chests. On Edmund's wall there is a sign with nine lamps in three rows, and with it he writes one letter after another for people who pass by.

![Figure 5. The letter T is the sum of five single lamps. The other four lamps have the weight 0.](figs/05-en.svg)

A picture on this sign is a matrix with nine numbers, and each number says how bright a lamp is. The nine pictures with one lamp lit are a basis. They span, since every picture is a sum of lamps, and they are independent, since no lamp can be lit by the others. A broken lamp would be a missing key. If the lamp in the middle broke, there would be no T any more. Two switches for one lamp would be a key too many, and two people could write down the same letter in different ways.

| Space | A basis | How one reads the weights |
|---|---|---|
| Pictures on nine lamps | Nine pictures with one lamp each | The brightness of each lamp |
| Polynomials $a+bx+cx^2$ | $1,\ x,\ x^2$ | The numbers $a$, $b$, $c$ |
| The tilted plane $x+y+z=0$ | $(-1,1,0)$ and $(-1,0,1)$ | The numbers $y$ and $z$ |

In the third row we may choose $y$ and $z$ as we like, and then $x$ must be $-y-z$. So each free choice gives one vector of the basis: set that one to $1$ and the other to $0$.

## The road so far

![Figure 6. A set with too few keys is filled up, a set with too many is cut, and both roads lead to a basis.](figs/06-en.svg)

Oliver laid the keys $\mathbf u$ and $\mathbf v$ in the red velvet. They looked a little lost in so large a box, but the lady had asked for one way to each place, and there it was.

::: {.verse}
**What to Pack**

| Too few, and there's a place that's lost,
| However hard the pin is tossed.
| Too many, and two people may
| Each reach a place a different way.
| So walk along and ask each key:
| "Could those I've kept do this for me?"
| If yes, it need not come along.
| If no, to leave it would be wrong.
| And when the row has reached its end,
| On those you kept you can depend:
| They bring the pin to every place,
| One recipe for every case.
:::

A week later came a bill of complaint, not from the lady but from a rival locksmith. He declared that Edmund had cheated her. Two keys were wasteful, he wrote, and a cleverer man would have packed a complete set with only one. Can one complete set have fewer keys than another?

## The mathematical secret

> **Definition.** Vectors $\mathbf v_1,\dots,\mathbf v_n$ form a **basis** of the space $V$ if they span $V$ and are linearly independent.
>
> **Theorem.** This is the case exactly when each $\mathbf v$ in $V$ can be written as
>
> $$\mathbf v=c_1\mathbf v_1+\dots+c_n\mathbf v_n$$
>
> with one and only one list of weights $c_1,\dots,c_n$.
>
> **Cut and fill up.** In a space that finitely many vectors span, each list that spans contains a basis, and each independent list can be made longer to a basis. For the columns of a matrix $A$, the columns of $A$ that get a pivot in elimination are a basis of all that the columns span.

The numbers $c_1,\dots,c_n$ are the turns of the keys. "One" comes from the spanning, and "only one" from the independence, because two different lists for one $\mathbf v$ would give a round trip when they are subtracted.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Basis | The red box with $\mathbf u$ and $\mathbf v$ | Give each place one list of numbers |
| It spans | No place without a recipe | Be sure that nothing is missing |
| It is independent | Two recipes, subtracted, leave a round trip | Be sure that nobody reads it in another way |
| Many bases | A straight net and a slanted net on one lid | Choose the one that suits the work |
| Pivot columns | A walk along the bench, from left to right | Cut a long list to a basis |

## Think about it

1. Is the list $(1,0),(1,1),(1,2)$ a basis of the flat lid? If not, make one from it.
2. The keys $\mathbf p$ and $\mathbf q$ are $(1,1)$ and $(1,-1)$. What are the turns for the place $(4,0)$?
3. Somebody adds the vector $\mathbf 0$ to a basis, "because it does no harm". What becomes of the recipes?

::: {.answers}
**Answers.** 1. No. It spans, but it is dependent: $(1,0)+(1,2)=2(1,1)$. Take away any one of the three, and the other two are a basis. 2. Two turns of each: $2\mathbf p+2\mathbf q=(4,0)$. 3. Each place gets endless recipes, since $\mathbf 0$ can have any weight. The list still spans, but it is dependent and so no basis.
:::

## History notes

**A basis that nobody has seen.** Georg Hamel published in 1905 a basis for the real numbers, that is, all the numbers on the ruler. The weights in it must be fractions, and each number has just one recipe, with finitely many turns. Such a basis cannot be cut out of a list by walking along a bench, for the list would have no end that anybody could reach. Hamel used the axiom of choice, a rule that promises that such a set exists but does not show it. The conditions are those of the lady with the velvet box: every number must have a recipe, and no number may have two.

*Source: "Georg Karl Wilhelm Hamel", MacTutor.*

**The word.** The word "basis" is found in this sense in 1879, in a paper by Georg Frobenius and Ludwig Stickelberger. They wrote about groups, which are also worlds that are built from a few elements.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter B, MacTutor.*
