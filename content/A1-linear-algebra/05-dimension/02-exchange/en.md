---
title: One Comes In, One Goes Out
form: 2
quote: "They gave me away because I was small. Ask them how many boxes they have opened since."
by: "The up key, from the customer's pocket"
---

In Edmund's shop there is a rule that is older than Edmund. A board hangs in the large cupboard, with three hooks on it and a key on each hook, and whoever wants to hang up a new key must first take down an old one. "One comes in, one goes out" is painted across the top. Nobody knows who painted it. It may have been a person with a lot of keys and a small cupboard.

On the first day of the market a customer put a handsome new key on the counter. She did not want money for it. She wanted an old key in exchange, and she did not mind which. Edmund had gone to look for his spectacles, so Oliver served her. He looked along the three hooks and gave her the smallest key, because it seemed to be worth the least.

By noon there was a queue of people whose boxes would not open. What is the right way to pay for a new key with an old one?

## The board that opens everything

The boxes on this market have a lid that can rise. In the lid stands a brass pin, and a key pushes it: east, north, or up. One turn pushes the pin by the arrow of the key, half a turn by half of it, and a turn back the other way. The box opens when the pin has come to a certain place.

![Figure 1. The board before the swap. Each hook has one key, and beside the key stand its three numbers: squares east, squares north, steps up.](figs/01-en.svg)

The key $\mathbf e_1=(1,0,0)$ pushes east, $\mathbf e_2=(0,1,0)$ pushes north, and $\mathbf e_3=(0,0,1)$ pushes up. With them the pin can go everywhere. If it must go to $(3,5,1)$, the turns are $3\mathbf e_1+5\mathbf e_2+\mathbf e_3$. Such a sum is a **linear combination** of the keys, and we shall call it a recipe. The numbers of turns are its **weights**.

When every place has a recipe from the keys on the board, we say that these keys **span** the space. That is the one thing that Edmund promises his customers.

## A new key is made of old ones

The new key is $\mathbf w=(2,1,0)$. It looks like a stranger, but it also pushes the pin to a place, and every place has a recipe. So the board already knows it:

$$\mathbf w=2\mathbf e_1+1\,\mathbf e_2+0\,\mathbf e_3$$

![Figure 2. One turn of the new key does the work of two turns of the east key and one turn of the north key. The up key has no part in it.](figs/02-en.svg)

Now read this line the other way round. The north key is in the recipe of $\mathbf w$, so we can get it out again. Take the two turns east away from $\mathbf w$, and the north key is left: $\mathbf e_2=\mathbf w-2\mathbf e_1$. For the east key we take one turn north away from $\mathbf w$ and then divide by $2$. For the up key there is nothing to take out. Its weight is $0$, and nobody can divide by $0$.

| Old key | Its weight in $\mathbf w$ | Made from $\mathbf w$ and the others | May it leave? |
|---|---:|---|---|
| $\mathbf e_1$, east | $2$ | $\mathbf e_1=\tfrac12\mathbf w-\tfrac12\mathbf e_2$ | Yes |
| $\mathbf e_2$, north | $1$ | $\mathbf e_2=\mathbf w-2\mathbf e_1$ | Yes |
| $\mathbf e_3$, up | $0$ | Not possible | No |

If the north key leaves, no place is lost. Wherever an old recipe says $\mathbf e_2$, we write $\mathbf w-2\mathbf e_1$ in its stead. The place $(3,5,1)$ had the recipe $3\mathbf e_1+5\mathbf e_2+\mathbf e_3$. Its new recipe is $-7\mathbf e_1+5\mathbf w+\mathbf e_3$, and the pin comes to the same place by a different road.

This is the rule of the exchange. **An old key may leave when its weight in the recipe of the new key is not $0$.** Then the new board spans too.

## What Oliver had done

Oliver had paid with $\mathbf e_3$. The board held the keys east, north, and a mixture of east and north.

![Figure 3. After Oliver's bargain all three keys lie flat on the lid. No turns bring the pin to a place above it.](figs/03-en.svg)

There were still three keys on three hooks, and all three were different. But each of them pushed the pin along the lid, and a sum of pushes along the lid is a push along the lid. A place one step up had been easy at breakfast. Now it could not be reached at all.

::: {.verse}
**The Smallest Key**

| He gave the up-key for the new.
|     "It's small," he said, "and plain."
| The pin went east, the pin went north.
|     It did not rise again.
|
| It could go far, it could go wide,
|     To any square it chose.
| But not the thickness of a hair
|     Above the lid it rose.
|
| So ask of every key that comes
|     Which old ones it contains.
| Let one of those go out instead,
|     And every place remains.
:::

Edmund found his spectacles, ran after the customer, and gave her the north key for the up key. She said that she had not minded in the first place.

## Three swaps

During the week three more customers came with new keys. Edmund liked the new keys, and he decided to give away only old ones. Each time Alice first wrote the recipe of the new key from the keys that hung on the board at that hour.

![Figure 4. The board on four days. In each swap the old key that leaves has a weight that is not 0 in the recipe of the new key. The new keys are orange.](figs/04-en.svg)

Let $\mathbf w_1=(2,1,0)$ be the first new key. The second is $\mathbf w_2=(1,1,1)$, and its recipe has $a$ turns of $\mathbf e_1$, $b$ turns of $\mathbf w_1$ and $c$ turns of $\mathbf e_3$. Of these three only $\mathbf w_1$ pushes north, so $b=1$. Only $\mathbf e_3$ pushes up, so $c=1$. To the east they push $a+2b$ squares, and this must be $1$, so $a=-1$. The recipe is $-\mathbf e_1+\mathbf w_1+\mathbf e_3$, and all the others are found in the same way.

Neither old key has the weight $0$, so either of them could go. This time the up key was allowed to leave, because the new key itself pushes up.

Then came a key with the numbers $(0,1,2)$, and there was trouble. Its recipe is $-\mathbf w_1+2\mathbf w_2$, and the only old key, $\mathbf e_1$, has the weight $0$. No old key could pay for it.

![Figure 5. Two keys that wanted the last old hook. The first is made of new keys only, so its weight on the east key is 0. The second needs the east key and can take its place.](figs/05-en.svg)

The key itself was at fault. It was made of the two new keys that were there already, so with them it formed a **linearly dependent** list: one of the list is a recipe of the others. A list in which no key is a recipe of the others is **linearly independent**. The customer went away, and another came with $\mathbf w_3=(0,1,1)$. Its recipe is $-\mathbf e_1+\mathbf w_2$, the east key left, and now three new keys hung on the board.

So as long as the new keys are independent, there is always an old key that can pay. If every old key had the weight $0$, the new key would be a recipe of the other new keys only, and an independent list has no such key.

## A fourth key

Oliver now believed that he understood the business. One needed only independent keys, and one could collect them without end. He stayed up late and invented a key with the ugliest numbers that he could think of, so that it should not be related to anybody: $(7,-4,9)$.

But who will pay for it? There are three hooks, each swap took away one old key, and after three swaps no old key was left. The three new keys on the board, $(2,1,0)$, $(1,1,1)$ and $(0,1,1)$, span the space, and so the fourth is a recipe of them:

$$(7,-4,9)=-13\,\mathbf w_1+33\,\mathbf w_2-24\,\mathbf w_3$$

In the up direction, for example, $33-24=9$. It could have been any other key, with any other numbers. Four independent keys cannot exist here, because the third swap uses up the last old key.

![Figure 6. Each new key drives out one old key. After three swaps no old key is left, and a fourth key is made of the three new ones.](figs/06-en.svg)

Nothing in this depends on the number three. Take one list that is independent and another that spans the same space. Then the first list is never longer than the second. This is the **exchange theorem**, and the swap that proves it is called the **exchange lemma** of Steinitz. Suppose now that some $n$ vectors in a space are independent and also span it, like the three keys on the first board. Then two facts are certain.

| Number of vectors | What is certain | Reason |
|---|---|---|
| More than $n$ | They are dependent | An independent list is not longer than the $n$ that span |
| Fewer than $n$ | They do not span | A list that spans is not shorter than the $n$ that are independent |

With just $n$ vectors nothing is certain. Oliver's bargain on market day left three keys on three hooks, and they did not span.

## Four colours from three pots

Next door to Edmund there is a paint shop with three pots: red, yellow and blue. The painter mixes one part of red and one part of yellow, and so on, and writes down the parts.

| Mixture | Red | Yellow | Blue |
|---|---:|---:|---:|
| Orange | 1 | 1 | 0 |
| Green | 0 | 1 | 1 |
| Violet | 1 | 0 | 1 |
| Brown | 1 | 1 | 1 |

Four mixtures are four vectors with three numbers, so without any calculation we know that they are dependent: one of them can be written with the others. Here brown is half of orange, half of green and half of violet. In other examples a weight may be negative, and then the sum is right on paper, but nobody can pour it.

The same is true for four polynomials $a+bx+cx^2$, which are built from $1$, $x$ and $x^2$. It is also true for equations. Take three equations with $0$ on the right and four unknowns. In front of each unknown stand three numbers, one in each equation, and they form a vector. Four such vectors are dependent, and the weights of their round trip are a solution that is not all zeros.

## The road so far

![Figure 7. How to pay for a new key, and why the swaps come to an end.](figs/07-en.svg)

So Oliver's customer could have had the east key or the north key, but not the smallest. The size of a key and its price have nothing to do with it. Only its weight in the new key counts.

::: {.verse}
**The Rule of the Hooks**

| Write down the new key as a sum
| Of turns from which its push has come.
| Let any key with turns in it
| Go out. The board won't lose a bit.
| But if a key has none, then wait:
| There's nobody to take its weight.
| And if no new key is a blend
| Of other new ones, to the end
| Each new one puts an old one out,
| Until no old one is about.
| And then the next, of any make,
| Is made of new ones, no mistake.
:::

That evening Edmund dusted the board, on which each hook had its key. A customer from far away had ordered just such a set, in a box, and wanted to be sure that it was complete. How does one see that nothing is missing, and that nothing is there twice?

## The mathematical secret

> **Exchange lemma.** Let $\mathbf v_1,\dots,\mathbf v_n$ span $V$, and let $\mathbf w=c_1\mathbf v_1+\dots+c_n\mathbf v_n$ with $c_j\ne0$. If $\mathbf v_j$ is replaced by $\mathbf w$, the list still spans $V$.
>
> **Theorem.** If $\mathbf w_1,\dots,\mathbf w_m$ are linearly independent in $V$ and $\mathbf v_1,\dots,\mathbf v_n$ span $V$, then $m\le n$.
>
> **Consequence.** More than $n$ vectors in $\mathbb R^n$ are always dependent. Fewer than $n$ vectors never span $\mathbb R^n$.

$V$ is the space, and $\mathbb R^n$ is the space of all lists of $n$ numbers. The condition $c_j\ne0$ says that the key number $j$ has a part in the new key. The proof of the theorem is the story: put in the $\mathbf w$'s one after the other. Independence gives, in each step, an old $\mathbf v$ with a weight that is not $0$. If $m$ were larger than $n$, there would be a step with no old $\mathbf v$ left.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| To span | A board from which each place has a recipe | Know that nothing is missing |
| Exchange | One key comes in, one that is part of it goes out | Get a new set without losing a place |
| Weight 0 | The up key, which has no part in a flat key | Know who must not leave |
| Independent new keys | Each finds an old key to drive out | See that the swaps do not get stuck |
| $m\le n$ | No old key is left, so the swaps stop | Know, without a calculation, that there are too many vectors |

## Think about it

1. The board has the keys $\mathbf e_1$, $\mathbf e_2$, $\mathbf e_3$, and a key $(0,0,5)$ comes in. Which old key may leave?
2. A new key has a weight that is not $0$ on each of the three old keys. How many different boards can we get with one swap?
3. Somebody tells you of five vectors that span a space, and of six independent vectors in the same space. What do you answer?

::: {.answers}
**Answers.** 1. Only $\mathbf e_3$. The new key is $5\mathbf e_3$, and the weights of $\mathbf e_1$ and $\mathbf e_2$ are $0$. 2. Three. Any one of the old keys may leave, and each of the three boards still spans. 3. That there is a mistake. An independent list is never longer than a list that spans, and $6$ is larger than $5$.
:::

## History notes

**An exchange that is older than its name.** The exchange theorem has the name of Ernst Steinitz (1871 to 1928), who published it in 1913. The historian Desmond Fearnley-Sander writes that Hermann Grassmann had proved it long before, in the theory that he published in 1844 and wrote again for a book of 1862. Grassmann was a schoolteacher in Stettin, and in 1842 he had published two schoolbooks, one on spoken German and one on Latin. Few mathematicians of his time read his theory. So two people found the same swap, and the name went to the one who came later.

*Source: "Hermann Grassmann" and "Ernst Steinitz", MacTutor.*
