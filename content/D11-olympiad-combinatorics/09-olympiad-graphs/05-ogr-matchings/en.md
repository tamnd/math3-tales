---
title: A Card Nobody Showed
form: 2
quote: "It was flat and it was warm. It did not tell me its name, and I did not ask."
by: "Euclid, lying on the third card"
---

The scarf was for the moustache. Magnus can carry two men under one arm, but he cannot keep a secret above his upper lip, and Professor Abel wanted no help from there. So Magnus sat at the edge of the ring, wrapped up to his eyes. In front of him lay eight playing cards, from the ace, which counts as 1, up to the 8.

He and Alice had promised a trick without words for the evening. This is how it goes:

- Somebody draws three of the eight cards and gives them to Magnus. Alice waits outside on the pier.
- Magnus puts one of the three face down on the table. He lays the other two next to it, face up, side by side. The open card that is nearer to the hidden one we call the *left* one.
- Alice comes in, looks at the two open cards and names the third one.

They may agree on a plan before. But nobody speaks, no card lies crooked, and the hidden card is always put on the same place. Is there a plan that never fails?

![Figure 1. Three cards have been drawn. Magnus has hidden one of them, and Alice sees a 5 and a 2.](figs/01-en.svg)

To try it you need eight cards and one other person. Agree on something, take turns, and see how far you get.

## Two orders for six cards

Oliver had his answer before the cards were shuffled. Alice sees two cards, so there are six that she does not see. With two open cards Magnus can say only one of two things: the smaller one lies on the left, or the larger one does. Two messages for six cards, that is not enough. He bet the washing-up that no plan exists.

Take the plan that most people think of first: Magnus always hides the largest card. Alice sees the 1 and the 2. The third card can be the 3, the 4, the 5, the 6, the 7 or the 8, and the order of two cards cannot tell six things apart. With this plan Oliver is right.

But he counted as if the hidden card were fixed before Magnus begins. Nobody has said which one Magnus must hide. If he gets 1, 2 and 7, he can hide the 1 or the 2 as well, and then Alice sees other cards. He has three choices for the hidden card and two orders for the rest. That makes $3\cdot2=6$ things that he can lay on the table, and so the choice is a message too. This is no plan yet. But it is no longer a proof that there is none.

## Hands and pairs

What is a plan in the end? For each hand of three cards it says what Magnus lays down: an *ordered pair*, that is two open cards, one left and one right. And two different hands must never get the same ordered pair. Otherwise Alice would see the same thing both times, and one time she would be wrong. More is not needed. If all the pairs are different, Alice could look them up in a list.

So Alice drew posts again. On the left each post is a hand, on the right each post is an ordered pair. A rope goes from a hand to a pair if this pair can be laid down from this hand. Gone are the scarf, the pier and the hearts on the cards.

![Figure 2. Left the hand 2, 5, 7. Right a piece of the net: this hand and its six ordered pairs, and the six hands that can lay down 5 and then 2.](figs/02-en.svg)

Now the question is this: can each hand have a partner at the end of one of its ropes, so that no two hands have the same one? In D1, Chapter 12 this was called a **matching**, and a *perfect* one if nobody is left over.

Count both sides. If one draws three cards one after the other, there are $8\cdot7\cdot6=336$ ways. Each hand comes in six orders, so there are 56 hands. For the ordered pairs there are 8 cards for the left place and then 7 for the right one, and this makes 56 too. What is it like with other packs?

| Cards in the pack | Hands | Ordered pairs | Left over |
|:-:|:-:|:-:|---|
| 5 | 10 | 20 | 10 pairs |
| 6 | 20 | 30 | 10 pairs |
| 7 | 35 | 42 | 7 pairs |
| 8 | 56 | 56 | nothing |
| 9 | 84 | 72 | 12 hands |

With nine cards there are more hands than pairs, and it is over. Whoever makes the plan, at least twelve hands go wrong. With eight cards both sides are equal, and not one pair may be wasted.

## Equal numbers of ropes

Equal sides alone do not help. If two wrestlers fit into the same belt only, it is no use that there is a second belt in the cupboard. Could it be that some group of hands must share too few pairs?

Look at the ropes. Each hand has six. Each ordered pair has six as well, because the third card can be any of the six others. Now take any group of hands, for example ten of them. From these, 60 ropes go to the right. No pair can take more than six of them, so they arrive at ten different pairs or more. In the same way each group reaches at least as many pairs as it has hands. And this is enough. Hall's theorem in D1, Chapter 12 says: if no group of hands reaches fewer pairs than it has hands, then each hand can get a partner of its own.

![Figure 3. Ten hands send out 60 ropes, and each pair takes at most 6. So at least ten pairs are reached.](figs/03-en.svg)

So there is a plan. Magnus was glad, for about a minute. The theorem says that a good list with 56 lines exists. It does not say what stands on it, and somebody would have to learn it. Magnus has learned one song in his life, and he mixes up the verses.

## A rule for behind a scarf

Alice thought about what she really needs to know. She puts the six cards that she does not see into a row, from small to large, and counts their places from 1 to 6. The hidden card is at one of these places. If she knew that it is one of *two* places, then the order of the open cards could say which.

So the choice of the hidden card has to cut six places down to two. There are three choices. And if one divides by 3, there are three remainders. This is what Magnus has to do:

| The sum of his three cards, divided by 3, leaves | He hides |
|:-:|---|
| 0 | the smallest card |
| 1 | the middle card |
| 2 | the largest card |

Take 2, 5 and 7. The sum is 14, the remainder is 2, so he hides the 7. In the row of the six cards 1, 3, 4, 6, 7, 8 it has place 5. That is two less than its number, because two smaller cards, the 2 and the 5, are missing from the row. If he hides the middle card, only one smaller card is missing, and if he hides the smallest one, none is. So the place is always the number of the hidden card minus the remainder.

Now add the two open cards to the place. What you get is the sum of all three cards minus the remainder, and this can be divided by 3:

$$5+(5+2)=14-2=12.$$

![Figure 4. Three hands with the remainders 0, 1 and 2. The open cards are taken out of the row, and the hidden card moves forward by 0, 1 or 2 places.](figs/04-en.svg)

That is what Alice can use. She sees 5 and 2, together 7. The place plus 7 must be a number in the table of three. Among the places 1 to 6 only 2 and 5 do this, as $2+7=9$ and $5+7=12$. There are always exactly two such places, and they are three apart. The order says the rest: if the smaller card lies on the left, it is the earlier place, and if the larger one lies there, the later place.

| The two open cards together, divided by 3, leave | Smaller card left | Larger card left |
|:-:|:-:|:-:|
| 0 | place 3 | place 6 |
| 1 | place 2 | place 5 |
| 2 | place 1 | place 4 |

![Figure 5. What Alice thinks. The places 2 and 5 are possible, the larger card lies on the left, so it is place 5: the 7.](figs/05-en.svg)

::: {.verse}
**The Rule behind the Scarf**

| Add up your three, divide by three,
|     And look what stays behind.
| If nothing, let the smallest be
|     The one she has to find.
|
| If one is left, then turn around
|     The card between the two.
| If two, the largest, safe and sound,
|     Goes face down out of view.
:::

In the evening Oliver drew three cards. Behind the scarf somebody was adding. Magnus laid down the 5, then the 2, and Alice came in from the pier. She said that it was the 7. But nobody could turn the card over, as Euclid had lain down on it. One does not lift a sleeping cat for a proof, so everybody waited. When the smell of the soup came, he got up, and it was the 7. Oliver went through all 56 hands himself, and no two of them laid down the same pair. Then he went to the sink.

## Twelve lessons in three hours

Partners can do more than tricks. Over the sink hung the list for the next week, with four trainers and four pupils: Magnus, the baker, the gardener and the tailor each give three lessons to three different pupils, and each pupil has three different trainers. That is twelve lessons of one hour each, and nobody can be in two lessons at once. Oliver wondered how many evenings he would stand here. Are three hours enough, if there is room for all?

The trainers are the posts on the left, the pupils are the posts on the right, and each lesson is a rope. There are three ropes at each post. So, as with the cards, each trainer can get a pupil of his own. These four lessons are the first hour. Take their four ropes away, and two are left at each post. The same reason gives the second hour, and what then remains is the third one.

![Figure 6. Left the twelve lessons as ropes. Right the same ropes in three hours, and in each hour everybody has exactly one partner.](figs/06-en.svg)

It works like this whenever each post has the same number of ropes: one matching after the other can be taken out, until nothing is left.

## When one should look for partners

One thinks of a matching when everybody on one side needs somebody of his own on the other side, and only some partners are possible. First count the sides. If there are too few partners, nothing helps, as with nine cards. Then count the ropes. If there are equally many at each post, it works.

If the numbers of ropes are different, this count says nothing. Three pupils and three trainers can be there, and yet two of the pupils want to learn only from the tailor. Then one must look at the groups one by one. And one thing the theorem does not do: it promises a plan, but it does not look for a good rule.

## The road so far

![Figure 7. From two orders to a rule with remainders.](figs/07-en.svg)

The 7 stayed on the table, full of black hairs, and next to it lay a sheet of paper:

::: {.verse}
**The Third Card**

| A cat sat down upon a card,
|     The public had to wait.
| To lift him up is much too hard,
|     He sleeps from six to eight.
|
| But Alice had no need to peep,
|     Two cards had told her all:
| One choice, one order. Let him sleep
|     Till supper in the hall.
:::

When Magnus put the cards back into the drawer, he found two balls of string in it, a red one and a blue one. On the wall hung a board of cork with six nails. In D1, Chapter 14 each two of six guests were friends or strangers, and there were always three of one kind. With nails and string this is a triangle of one colour. Oliver was ready to bet on this triangle. Alice asked whether there was only one. How many are there at least?

## The mathematical secret

> **Equal numbers of edges:** let a graph have its vertices on two sides, with edges only from one side to the other. If each vertex has the same degree $d\ge1$, then there is a perfect matching.
>
> **Reason:** any $k$ vertices on the left have $dk$ edges. Each vertex on the right takes at most $d$ of them, so at least $k$ are reached. The rest is Hall's theorem.
>
> **One after the other:** all edges of such a graph can be divided into $d$ perfect matchings.
>
> **The trick:** if the open cards are $x$ and $y$, and the hidden one has place $p$ among the six others, then $p+x+y$ can be divided by 3. The order of $x$ and $y$ says which of the two possible places it is.

A graph with two such sides is called bipartite. Hall's theorem says: everybody on the left can get a partner of his own if and only if each group on the left reaches at least as many vertices on the right as it has members.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The choice is a message too | Three cards, one of them goes down | Three times two is six |
| Hands left, pairs right | 56 posts on each side | To see what a plan is |
| Equal ropes | 60 ropes, at most 6 for each | A matching exists, without looking for it |
| A promise is no rule | The list with 56 lines | To know that there is still work to do |
| Divide by 3 | The hidden card moves forward in the row | To carry the plan in one's head |
| Take out again and again | Three hours of lessons | A timetable without gaps |

## Think about it

1. You are Alice. On the table you see a 4 on the left and an 8 on the right. What is the hidden card?
2. The 7 and the 8 have been lost. Does the trick still work with the cards 1 to 6?
3. Professor Abel allows one more sign: the hidden card may lie on the left, in the middle or on the right of the open ones, as Alice sees them. For how many cards at most can there be a plan now?

::: {.answers}
**Answers.** 1. Together 12, and the remainder is 0. The smaller card is on the left, so it is place 3 in the row 1, 2, 3, 5, 6, 7. The hidden card is the 3. Test: $3+4+8=15$ leaves 0, and the 3 is the smallest. 2. Yes. Each hand from these six cards is also a hand from the eight cards, and for those the rule always works. 3. Each pair can now be laid down in three ways, so there are $3\cdot n(n-1)$ of them for $\frac{n(n-1)(n-2)}6$ hands. This is enough as long as $n-2\le18$, so for at most 20 cards. And with 20 cards there is a plan, as each hand has 18 ropes and each way to lay down has 18 too.
:::

## History notes

**Fitch and his five cards.** A famous relative of this trick uses a whole pack of 52. Five cards are drawn, four of them are shown in some order, and the helper names the fifth. Wallace Lee printed it in 1950 in his book *Math Miracles* and named William Fitch Cheney as the inventor. Cheney was born in San Francisco in 1894 and worked for banks for eight years. In 1927 he got the first doctor's degree in mathematics that MIT ever gave. On the stage he was called Fitch the Magician. His son tells that he could write an equation with both hands at once, from both ends, and meet himself at the equals sign.

*Source: M. Kleber, "The Best Card Trick", The Mathematical Intelligencer 24, no. 1, 2002.*
