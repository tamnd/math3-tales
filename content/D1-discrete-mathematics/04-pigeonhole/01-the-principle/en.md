---
title: Ten Pigeons, Nine Holes
form: 2
quote: "I have counted them three times, and I am sorry to report that the pigeons are right."
by: "Gurrisk, postmaster of the pigeons, in a letter to the Head Office"
---

Until that Thursday, Alice and Oliver had believed that one must look at things in order to count them. Then they climbed up to the pigeon house.

It stands on the smallest island of the Archipelago, at the top of forty steps, and it belongs to the post. It is a wooden wall with nine round holes in three rows of three, numbered from 1 to 9, and behind each hole is a small room with straw. The pigeons that carry the letters sleep there. Gurrisk, who looks after them, is a small and gentle man with crumbs in all his pockets. The punctual pigeons are fed from his left pocket and the late ones from his right, and he takes care that the crumbs are the same, so that nobody is hurt.

That evening he stood in front of his wall with a letter from the Head Office. It was short, as letters are when they come from people who have never met a pigeon. *In each hole at most one pigeon.*

On the rail sat Ada, Bix, Coro, Dot, Elma, Fitz, Gus, Hob, Ivy and Juno. That is ten.

![Figure 1. The rule, the wall with nine holes, and the ten pigeons on the rail.](figs/01-en.svg)

## An evening with a ladder

Oliver said that it was only a question of order. He had once put a tent back into its own bag, and since then he believed that everything in the world will fit if you fold it properly. He took the ladder, and he made a plan. Then he made another one.

| Attempt | Oliver's plan | Where it went wrong |
|---|---|---|
| 1 | By the alphabet, from hole 1 | Hole 9 has Ivy and Juno |
| 2 | The smallest pigeons first | Hole 4 has two |
| 3 | The politest pigeons first | Hole 1 has two, and both say "after you" |
| 4 | Two by two, to save time | Holes 1 to 5 have two each |
| 5 | With his eyes shut | Hole 7 has three |

Whenever he took a pigeon out of a full hole, it had to go somewhere, and wherever it went, somebody was already at home. The trouble moved about on the wall like the last wrinkle in a carpet: you can tread on it, but then it comes up in another place.

![Figure 2. The five attempts. The number in each hole is the number of its pigeons, and the holes with two or more are orange.](figs/02-en.svg)

Alice had sat down on the top step with her back to the wall, because pigeons do not like to be watched while they go to bed. She heard the ladder being moved for the sixth time.

"You need not tell me how it ends," she said. "Two of them are in the same hole."

She had not turned round. Gurrisk was so surprised that he gave a crumb to Oliver.

## How to know it with your back to the wall

Suppose, said Alice, that Oliver has done it, and each hole has one pigeon or none. Then walk along the wall and add up. Hole 1 gives at most one pigeon, hole 2 gives at most one more, and so on to hole 9:

$$1+1+1+1+1+1+1+1+1=9$$

So there are at most nine pigeons in the wall. But ten went in. The sum of the holes has to be the number of the pigeons, because each pigeon sits in one hole and in no other. (In Chapter 1 this was the sum rule: if a heap is cut into parts and no part overlaps another, the sizes of the parts add up to the size of the heap.) So what we supposed cannot be true, and some hole has at least two pigeons.

![Figure 3. If no hole has a second pigeon, the wall is full at nine. The tenth has to make a pair somewhere.](figs/03-en.svg)

This is called the **pigeonhole principle**. If more things are put into holes than there are holes, then some hole gets at least two of the things.

It looks like something that a pigeon could have thought of. But notice that Alice did not need to know the plan. Her sum speaks about the five attempts that failed, and also about all those that nobody had made yet. How many are there? We want to know which pigeon is where, and holes may be shared. So each pigeon can go to any of nine holes. In Chapter 1 we multiplied such choices, so ten pigeons can go to bed in

$$9^{10}=3\,486\,784\,401$$

ways. At one attempt a minute, day and night, Oliver would have been busy for more than $6600$ years. Alice's line of addition speaks about all of them.

## The tenth pigeon finds a way out

At that moment there was a shout from the ladder. Oliver had done it. He asked everybody to look, and everybody looked, and it was true: he went along the wall with his finger, hole by hole, and there was one pigeon in each and never two.

He had not counted his cap. Alice wrote this on the back of the letter:

::: {.verse}
**The Tenth**

| Nine pigeons went to bed at nine,
|     Nine heads upon the straw,
| And Juno looked from hole to hole
|     And cleaned one dainty claw.
|
| "I've done it!" cried the happy boy.
|     "No hole has more than one!"
| "Then who is sitting on your cap
|     And finishing my bun?"
|
| "If caps are holes," said Alice then,
|     "You have ten holes, it's true,
| And all the birds can sleep alone,
|     And one can see the view."
:::

The principle had not been broken. It speaks about ten pigeons that are all *in holes*, and Juno was in none.

![Figure 4. Nine pigeons in nine holes, and one on a cap. The principle says nothing about pigeons that are not in a hole.](figs/04-en.svg)

So there are two things to check before anybody uses the principle. There must be more things than holes, and each thing must really be in one of the holes. If the cap is counted as a hole, there are ten places for ten pigeons, and nobody has to share. They may still share, if they are fond of each other. With nine pigeons and nine holes the principle is silent in the same way: perhaps each has its own hole, and perhaps two sit in one and another hole is empty.

## What it does not say

Juno was carried in, and hole 6 now had two pigeons. Gurrisk asked whether he might tell the Head Office that it would always be hole 6. Alice looked at the five attempts again and made a list for him.

| What one would like to know | Does the principle say it? |
|---|---|
| Which hole is shared | No. It was hole 9, then 4, then 1 |
| Who shares | No |
| That only one hole is shared | No. In attempt 4 there were five |
| That nobody sits three to a hole | No. In attempt 5 hole 7 had three |
| That no hole is empty | No. In attempt 4 four holes were empty |
| That some hole has at least two pigeons | Yes, on every evening with all ten in the wall |

It is as if somebody told you that there is a coin in one of your coats, and would not say in which. A sentence of this kind is called a statement of **existence**: the thing is there, and how to find it is another question. Often this is enough.

![Figure 5. Four ways to put ten pigeons into nine holes. The principle is true in all four, and it does not tell them apart.](figs/05-en.svg)

The principle also works in the other direction. Suppose that somebody on another island writes a letter: all his pigeons are in their holes, and no two of them share one. How many pigeons does he have? At most as many as he has holes, for with more pigeons two of them would share. We know this without a visit.

There is a word for such an order. A rule that gives each thing a place, and never gives two different things the same place, is called **injective**. The Head Office had asked for an injective rule from ten pigeons to nine holes. There is none, so nobody could obey.

## Holes without straw

A hole need not be made of wood. Take thirteen people and ask each one for the month of the birthday. The people are the pigeons, the twelve months are the holes, and $13$ is more than $12$. So two of them have their birthdays in the same month, and you know it before anybody has answered.

Here the holes were ready to use. Often one has to make them. Gurrisk's pigeons wear rings with the numbers from 1 to 10, one number each, and six of the ten fly in the morning. He had noticed that two of the six always had neighbouring numbers, such as 3 and 4, and he took it for friendship.

Alice wanted holes in which only neighbours meet. So she put the ten numbers into five pairs: 1 with 2, 3 with 4, 5 with 6, 7 with 8, and 9 with 10. These are the holes. Six numbers go into five pairs, so one pair gets two of them, and the two numbers of a pair are neighbours.

![Figure 6. Five pairs are five holes. Above, six numbers are chosen, and one pair is full. Below, five numbers are chosen, and no pair has to be full.](figs/06-en.svg)

Six is needed. With five numbers one can avoid it, for example with 1, 3, 5, 7 and 9. This has to be shown separately, because the principle promises something for six and is silent about five. One example is enough.

So each use of the principle has the same three questions.

| What are the things? | What are the holes? | What does sharing mean? |
|---|---|---|
| Ten pigeons | Nine holes | Two sleep in one hole |
| Thirteen people | Twelve months | Two birthdays in one month |
| Six numbers from 1 to 10 | Five pairs of neighbours | Two chosen numbers are neighbours |
| Two million people of a city | The numbers from 0 to 999 999 | Two have equally many hairs |

In the last row a person goes to the hole with the number of his or her hairs. We take it on trust from the barbers that nobody has a million hairs or more. Then there are a million holes for two million people, and somewhere in the city two people have exactly the same number of hairs. They have not been introduced.

## The road so far

![Figure 7. The road of this tale. The two checks come before the answer.](figs/07-en.svg)

It was dark when Gurrisk sat down to answer the letter. He was afraid of sounding rude, so he wrote in verse, and he put a crumb into the envelope.

::: {.verse}
**An Answer to the Head Office**

| Dear Sirs, I have your rule to hand.
|     I read it on the stair.
| I read it to the birds as well,
|     Who thought that it was fair.
|
| I have nine holes, I have ten birds,
|     And all are in the wall.
| If no hole held a second bird,
|     There would be nine in all.
|
| So somewhere two are sharing straw,
|     Although I can't say where.
| It's not the birds who are to blame:
|     One hole is just not there.
|
| So send a saw, and I shall cut
|     One hole beside the door.
| With kind regards and crumbs, I am
|     Your Gurrisk, as before.
:::

The Head Office did not send a saw. It sent a timetable. On Saturday was the great race, and all the pigeons that took part would spend the night with Gurrisk. There would be a hundred of them. That two would share a hole was not much of a comfort now. How full would the fullest hole be?

## The mathematical secret

> **The pigeonhole principle.** If more than $n$ things are put into $n$ holes, then some hole has at least two of the things.
>
> **The reason.** If each hole had at most one thing, then there would be at most $n$ things in all.
>
> **For maps.** Let $A$ and $B$ be finite sets with $\lvert A\rvert>\lvert B\rvert$, and let $f\colon A\to B$ be a map. Then there are $a\ne a'$ in $A$ with $f(a)=f(a')$.
>
> **The other direction.** If $f\colon A\to B$ is injective, then $\lvert A\rvert\le\lvert B\rvert$.

How to read the signs: a set is a collection of things, and it is finite if one can count them to the end. $\lvert A\rvert$ is the number of things in the finite set $A$. A map $f\colon A\to B$ is a rule that sends each thing of $A$ to one place in $B$, so $f(a)$ is the hole of the pigeon $a$. The dash in $a'$ only makes a second name. Injective means that different things go to different places.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Pigeonhole principle | Ten on the rail, nine in the wall | To be sure that two things share |
| Its reason | A sum of nine ones | To settle all cases at once |
| The two checks | Juno on the cap | To see when the principle is silent |
| Existence | A coin in one of the coats | To know that something is there |
| Injective | One pigeon to a hole | To compare two numbers without counting |
| Choosing the holes | 3 and 4 in one pair | To turn a question into pigeons |

## Think about it

1. There are ten pigeons and nine holes, and Oliver says: "So hole 5 is not empty." Is he right? Why, or why not?
2. A bag has socks in five colours, many of each. How many must you take out in the dark to be sure of two with the same colour? What changes if somebody adds socks in a sixth colour?
3. Take six different numbers from 1 to 10 again. This time the pairs are 1 and 10, 2 and 9, 3 and 8, 4 and 7, 5 and 6. What do you now know about the six numbers?

::: {.answers}
**Answers.** 1. No. The principle says that some hole has two pigeons, and nothing about hole 5. In attempt 4 hole 5 had two, but another time all ten could sit in hole 1. 2. Six. The socks are the things and the five colours are the holes. With five socks it can happen that each has another colour. With six colours you need seven. 3. Two of them add up to 11, because six numbers go into five pairs, and the numbers of each pair have the sum 11. Other holes give another answer from the same six numbers.
:::

## History notes

**Hairs and gold coins.** The principle is older than its name. In 1622 Jean Leurechon published a book of mathematical statements at Pont-à-Mousson. On its second page he says in Latin that two men must have the same number of hairs, and that it is the same with gold pieces and similar things. Two years later the sentence came back in a French book of mathematical games, with explanations that use the principle. In 1842 Peter Gustav Lejeune Dirichlet used it in a proof about fractions that come close to a given number. In many languages the principle still has his name.

*Source: Mathematical Garden, "Finite Sets and their Cardinalities" (2020), section on the pigeonhole principle, which cites Benoît Rittaud and Albrecht Heeffer, The Mathematical Intelligencer 36 (2014), 27 to 29.*
