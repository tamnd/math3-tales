---
title: A Weight on Each Thing
form: 2
quote: "Please do not ring for a number at random. Ring for milk."
by: "Notice beside the night bell of Bodmur's hotel"
---

Guests are absent-minded and lead is not, and so each key in Bodmur's hotel hangs on a lump of lead. Nobody has ever left town with a key in his pocket. The rooms are numbered $1,2,3$ and so on without end, the keys hang on one long board, and the board hangs on one nail. The nail holds one pound. It has never been asked to hold more.

The weights also have a second job. Each night exactly one guest rings down for a glass of warm milk. Before he rings, nobody knows who it will be. But the lead on a key says how likely it is that the bell will come from this room: half a pound for a chance of $\tfrac12$, a quarter of a pound for $\tfrac14$. Together the keys carry one pound, because somebody will ring.

Oliver looked along the board and saw that the first keys were heavy and the later ones light. It hurt his sense of justice. A guest in room $700$ gets just as thirsty. While the porter climbed the stairs under the trunk, Oliver took the lead down and began again at key $1$, with the same weight for each.

## The board comes down

A thousandth of a pound seemed modest to him. He hung it on key $1$, on key $2$, on key $3$. With key $1000$ the pound was full. Then he hung up key $1001$, and the nail came out of the wall.

It was not a matter of the thousandth. Take a smaller weight, as small as you like, as long as it is above $0$. A millionth fills the pound after a million keys. Some number of keys is always enough, and behind it there are still endlessly many without any lead. And if each key gets nothing at all? Then the board stays up very well. But then it carries $0+0+0+\cdots=0$, and not a pound, as if nobody would ever ring.

![Figure 1. The same weight on each key. Either the sum breaks through the pound, or it never leaves the 0.](figs/01-en.svg)

So there is no third way: **among endlessly many rooms that stand in a list, there is no fair choice.** Among a thousand rooms there is one, among a million too. Whoever says *think of any whole number, all are equally likely* has asked for something that does not exist. Bodmur was not surprised. In his experience fairness ends somewhere behind the first corridor.

## Which boards hold

But if not alike, then how? Bodmur had tried out many boards in his life. The nail is content with any of them, as long as two things are right: no weight is below $0$, and all together make one pound. Here are four, and in each row the sum is $1$.

| Board | Room 1 | Room 2 | Rooms 3, 4 | From room 5 on |
|---|---:|---:|---:|---:|
| Halves | 1/2 | 1/4 | 1/8, 1/16 | 1/16 |
| The slow board | 1/2 | 1/6 | 1/12, 1/20 | 1/5 |
| The first six of a die | 0.167 | 0.139 | 0.116, 0.096 | 0.482 |
| The judge has a cough | 0 | 0 | 1, 0 | 0 |

The first one we know from the porter's coin. The third one is made in the same way with a die: the first six comes at throw $1$ with the chance $\tfrac16$, at throw $2$ with $\tfrac56\cdot\tfrac16$, and so on. On the last board room $3$ has the whole pound, because the judge will ring for certain. That is a proper board too, although a dull one.

The slow board has the weight $\tfrac1{n(n+1)}$ on key $n$. Why is this one pound? Alice cut the strip again, this time at $\tfrac12$, at $\tfrac23$, at $\tfrac34$, at $\tfrac45$. From $\tfrac12$ to $\tfrac23$ it is $\tfrac16$, from $\tfrac23$ to $\tfrac34$ it is $\tfrac1{12}$. These are the weights. After key $n$ the strip is cut up to $\tfrac n{n+1}$, and the rest is $\tfrac1{n+1}$. So the rest gets below any scrap, and the sum is $1$.

![Figure 2. The slow board as a strip. After key n the rest is 1/(n+1).](figs/02-en.svg)

Both the first two boards begin with $\tfrac12$ and get lighter from key to key. Far back they are very different. How likely is it that the bell comes from room $10$ or from behind it? With the halves this is $\tfrac1{2^9}=\tfrac1{512}$, about $0.002$. On the slow board it is $\tfrac1{10}$, and even from room $1000$ on there is still $\tfrac1{1000}$. The night waiter should know which board is hanging there before he puts on his shoes.

![Figure 3. Two boards that begin alike. The last column holds all rooms from 10 on.](figs/03-en.svg)

And a whole set of rooms, for example all rooms with an even number? One adds the lead on their keys. With the halves this is $\tfrac14+\tfrac1{16}+\cdots=\tfrac13$, as we saw at the porter's bet. It need not be a half only because every other room is even. The lead decides.

## Keys on the floor

Now everything lay on the floor, endlessly many keys with their lead. Bodmur wanted the halves again. They picked the keys up as they found them: first key $2$, then $1$, then $4$, then $3$, then $6$ and $5$. Oliver called out the sums, and he was worried. If endlessly many numbers are added in another order, does the same come out?

| Picked up | 2 | 1 | 4 | 3 | 6 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Weight | 1/4 | 1/2 | 1/16 | 1/8 | 1/64 | 1/32 |
| Sum so far | 1/4 | 3/4 | 13/16 | 15/16 | 61/64 | 63/64 |

It looked good, but a row of six keys is no reason. Alice found one, and it works for any order. Whatever Oliver has in his arms at some moment is a finite bunch of keys. The highest number in it may be $578$. Then the bunch lies within the first $578$ keys of the old board, so it weighs no more than these, and so less than the pound. In this way no order gets more than the old one. But the old order is itself only another order of the new one, and the same reason goes backwards. So neither gets more than the other, and both get the same.

![Figure 4. The same keys in two orders. The pieces have changed places, and the strip gets just as full.](figs/04-en.svg)

Where did she use that no weight is below $0$? In the place where a smaller bunch weighs no more than a larger one. A toast with $-0.6$ would spoil this. And it does go wrong: $1-\tfrac12+\tfrac13-\tfrac14+\cdots$ runs to about $0.693$. If one takes the same numbers in another order, always two from the plus side and then one from the minus side, it runs to about $1.040$. A computer added up both, and the reason belongs to the study of endless sums. The first rule on the wall is not mere politeness.

So the weight of a set of rooms is a safe thing. It does not matter who picks up the keys.

## Baskets

But do such weights keep all three rules? The first two are plain, no weight is below $0$ and all make one pound. The third is about endless lists of sets, and for this Bodmur fetched baskets, endlessly many of them. Into the first go the keys of the odd rooms, into the second $2,6,10$ and so on, into the third $4,12,20$ and so on. Each key lands in exactly one basket, and in each basket lie endlessly many.

![Figure 5. Endlessly many keys in endlessly many baskets. The first three hold 2/3, 4/15 and 16/255 of the pound.](figs/05-en.svg)

If one weighs each basket and adds up the weights, does one get the weight of all the keys? *Not less*: any finite bunch of keys comes from finitely many baskets, so it weighs at most as much as these baskets. *Not more*: take the first hundred baskets, and out of each a finite handful that weighs nearly as much as the basket. All these handfuls are one finite bunch, and it weighs at most as much as all the keys. The *nearly* can be made as small as one likes, and instead of a hundred one may take any number. So the sum over the baskets is the weight of all, and it was not important how the keys were shared out. This is the third rule.

It goes the other way too. If somebody comes with a probability for all sets of rooms, then it gives a number to each single room, and we hang this on the key as lead. Each set is the *or* of its rooms, and the rooms stand in a list. So by the third rule the set has the sum of its lead. **On a list the weights of the single outcomes tell everything**, and every set may be asked about.

::: {.verse}
**What the Nail Said**

| *Give every key an equal weight,*
|     Said Justice, *let it be.*
| The nail held out a thousand keys,
|     And then it set them free.
|
| *Then give them nothing, all alike.*
|     The board was light as air,
| With endless noughts on endless hooks,
|     And not one pound was there.
|
| So some weigh more and some weigh less,
|     However long they run.
| There's lead enough for every key,
|     And all of it is one.
:::

## The road so far

![Figure 6. The board of Bodmur from the nail to the baskets.](figs/06-en.svg)

At midnight a guest rang for milk. It was room $1$. Bodmur said that this proves nothing, and warmed the pan.

On the shelf above the stove stood a kettle, and it was cold now. It sings every evening at some time between eight and nine, before the gong, and nobody in the hotel can say when. Oliver looked at it and thought of all its moments. He had some lead left over. How much of it belongs on one moment?

## The mathematical secret

> Let $\Omega$ be a set whose members can be put in a list, a finite or an endless one. Give each outcome $\omega$ a weight $p(\omega)\ge0$, so that
>
> $$\sum_{\omega\in\Omega}p(\omega)=1 .$$
>
> For each set $A\subseteq\Omega$ let
>
> $$\mathbb P(A)=\sum_{\omega\in A}p(\omega).$$
>
> Then $\mathbb P$ keeps the three rules, and each set $A$ is an event. This is a **discrete probability space**. Each probability on all subsets of $\Omega$ comes from such weights, with $p(\omega)=\mathbb P(\{\omega\})$.
>
> The order of adding does not matter, because no weight is below $0$: the sum over $A$ is the smallest number that no finite bunch of $A$ exceeds.
>
> **No fair choice.** If $\Omega$ is endless, the weights cannot all be the same. If each is $0$, the sum is $0$. If each is $c>0$, more than $\dfrac1c$ outcomes already weigh more than $1$.
>
> **Two examples** on $1,2,3,\dots$:
>
> $$\sum_{n=1}^{\infty}\frac1{2^n}=1,\qquad \sum_{n=1}^{\infty}\frac1{n(n+1)}=1 .$$

How to read the signs: $\omega$ is the small Greek letter omega, one single outcome, and $\Omega$ is the set of all of them. The sum with $\omega\in A$ below it goes over the outcomes in $A$, in any order. *Discrete* means *in separate pieces*. It is a different word from *discreet*, although the keys keep quiet as well.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Weights | Lead on keys, one pound in all | Describe any chance on a list |
| No fair choice | The nail at key 1001 | Ask back when somebody says *any number* |
| Rest far back | The two boards from room 10 on | See how seldom the seldom is |
| Any order | Keys picked up from the floor | Add as it suits you |
| Baskets | Odd rooms, then 2, 6, 10 | See why the third rule holds |

## Think about it

1. On the slow board, how likely is it that the bell comes from one of the rooms $5$ to $9$?
2. Someone wants to hang $\tfrac c{3^n}$ on the rooms $n=1,2,3,\dots$, so each weight is a third of the one before. Which $c$ makes this one pound?
3. Oliver says: *I choose a whole number between $1$ and a thousand, all alike, then between $1$ and a million, then ever higher. In the end I have a fair choice among all numbers.* What happens to the chance of the number $7$?

::: {.answers}
**Answers.** 1. From room $5$ on it is $\tfrac15$, from room $10$ on $\tfrac1{10}$. So for the rooms between it is $\tfrac15-\tfrac1{10}=\tfrac1{10}$. 2. $\tfrac13+\tfrac19+\tfrac1{27}+\cdots=\tfrac12$: the strip shows it, because of three equal parts one goes to the first room, one is left over, and the third part is shared out in the same way. So $c=2$. 3. It is $\tfrac1{1000}$, then a millionth, and it runs to $0$. The same happens to each number. In the end every number has the chance $0$, and the sum is $0$ and not $1$. Each of the choices is fair, but they do not run to a choice.
:::

## History notes

**An example without a paper.** A hotel with endlessly many rooms appears in lectures that David Hilbert gave in the winter of 1924 to 1925. If it is full and a new guest comes, each guest moves one room further. Hilbert did not publish the lectures, and for him the hotel was only an example. It became known through a book of George Gamow in 1947. The historian Helge Kragh first thought that Gamow had invented it. He corrected this when Hilbert's lectures were printed in 2013. Bodmur's hotel is of the same kind, and its keys show that a full hotel can never be fair about the milk.

*Source: Helge Kragh, "The True (?) Story of Hilbert's Infinite Hotel", arXiv 1403.0059.*

**Dirty first pages.** In 1881 the astronomer Simon Newcomb wrote a note of two pages. In books with tables of logarithms the first pages are dirtier than the last ones, so people look up numbers with a small first digit more often. In 1938 the physicist Frank Benford made the same observation, and he tested it on about $20\,000$ numbers from twenty fields. He did not mention Newcomb. So numbers that come from the world are not weighted alike by their first digit either.

*Source: Tariq Ahmad Mir and Marcel Ausloos, "Benford's law: a 'sleeping beauty' sleeping in the dirty pages of logarithmic tables", arXiv 1702.00554.*
