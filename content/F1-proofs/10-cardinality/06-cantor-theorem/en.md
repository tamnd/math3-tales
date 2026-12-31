---
title: The Club That Has No Room
form: 2
quote: "Our club has met every evening for forty years. So far we have no members and no quarrels."
by: "Minutes of the Club of Nobody"
---

The next morning the porter took three guests to the old gatehouse, gave each of them a room, and asked them to found all the clubs they could think of.

The gatehouse has only the rooms 0, 1 and 2, so it was the smallest house at hand. A club, the porter explained, is known by its members and by nothing else. It needs no flag and no purpose. If the chess club and the choir have the same members, they are one club. The three guests founded busily, and then the guest of room 2 remembered the Club of Nobody. It has no members, and it has never lost a game.

| Members | Clubs | How many |
|---|---|---:|
| nobody | the Club of Nobody | 1 |
| one guest | 0 alone, 1 alone, 2 alone | 3 |
| two guests | 0 and 1, 0 and 2, 1 and 2 | 3 |
| all three | 0, 1 and 2 | 1 |

![Figure 1. The eight clubs of three guests. A full circle is a member, and an empty one is not.](figs/01-en.svg)

Eight clubs and three rooms! The number eight is no accident. When one more guest arrives, each old club can be kept as it is, or it can take the new guest in. So each new guest doubles the number of clubs.

| Guests | 0 | 1 | 2 | 3 | 4 | 10 |
|---|---:|---:|---:|---:|---:|---:|
| Clubs | 1 | 2 | 4 | 8 | 16 | 1024 |

Even the empty house has the Club of Nobody, one club for no rooms at all. Each new guest brings one more room and at least one more club. So in a house with finitely many rooms there are always more clubs than rooms.

That was clear, said the porter, but it was clear by counting. The hotel cannot be counted, and for the hotel one needed the drummer's list. And what about a house with one room for each drum pattern? Its rooms can neither be counted nor put on a list. Must one look for a new reason for each new kind of house? He was afraid so.

## The Club of the Sleepless

For the beginning he made a plan for the gatehouse. In each room one club would meet in the evening, whether the guest of that room was a member or not.

| Room | The club that meets there | Is the guest of this room a member? |
|---|---|---|
| 0 | guests 0 and 1 | yes |
| 1 | guests 0 and 2 | no |
| 2 | guest 1 alone | no |

The evening went badly. Guest 0 sat in his own room with his own club and was content. Guest 1 lay in bed with the blanket over her head while two members of a club that was not hers moved her chairs. And in room 2 the only member of the third club practised the trombone.

![Figure 2. The plan of the gatehouse. Guest 0 belongs to the club in his room. Guests 1 and 2 lie in bed while a club of others meets in their rooms.](figs/02-en.svg)

::: {.verse}
**Song of the Sleepless**

| There's a club in my room, and I do not belong.
| They have moved all my chairs, and they start on a song.
| I have pulled up the blanket as high as it goes,
| With a cushion on both of my ears and my nose.
|
| There's a tap on the wall from the lady next door.
| She has strangers as well, and she counted a score.
| Let us found our own club, all the guests who can't sleep,
| And we'll ask for a room that is ours and to keep.
:::

This they did. The **Club of the Sleepless** has as its members all guests who do not belong to the club in their own room, and no others. In the gatehouse these are the guests 1 and 2. They went to the porter and asked for a room.

He looked at his plan. Did their club already have one? It does not meet in room 0, for the club of room 0 has guest 0 as a member, and theirs has not. It does not meet in room 1, for guest 1 belongs to the sleepless and not to the club of room 1. It does not meet in room 2, for the same reason with guest 2. So this club has no room.

Perhaps the plan was only a bad one? There are eight clubs for each of the three rooms, so there are $8\cdot8\cdot8=512$ plans. A program has tried them all, and each time the club of the sleepless was left without a room. But no program can try all plans of the hotel. For that one needs a reason.

## One reason for all houses

Take any house you like, and any plan that gives each room one club. Now suppose that the Club of the Sleepless has a room, say room 7. Knock at the door of guest 7, and ask only this: "Are you a member of the sleepless?"

If guest 7 says yes, then guest 7 is a member of the club that meets in room 7. But whoever belongs to the club in his own room is *not* one of the sleepless. So the answer must be no.

If guest 7 says no, then the club in room 7 is a club of others. That is exactly what makes a guest sleepless. So the answer must be yes.

![Figure 3. The question to guest 7. The answer yes leads to no, and the answer no leads to yes, so the club cannot be in room 7.](figs/03-en.svg)

There can be no such guest, and so the club is not in room 7. The number 7 is only the name of a room here. The same words are true for room 0, for room 1000, and for a room that is named after a drum pattern. No counting is needed, and no list.

What if all guests sleep well? The porter tried this too. He gave room 0 the club of guest 0, room 1 the club of the guests 0 and 1, room 2 the club of the guests 0 to 2, and so on. Everybody was at home in his own club. Then the sleepless are nobody, and theirs is the Club of Nobody. And where does it meet? Nowhere, because in each room there is a club with at least one member.

In the hotel he could also move all clubs one room on and put the sleepless into room 0. But that is a new plan. In the new plan other guests lie awake, and *their* club has no room.

## The slanting line again

Alice took the drummer's book and read it as a plan for the hotel. Page 4 strikes at the prime numbers, so the club of the prime numbers meets in room 4.

| Room | Its club | Is the guest a member? | Sleepless? |
|---|---|---|---|
| 0 | all guests | yes | no |
| 1 | nobody | no | yes |
| 2 | the even numbers | yes | no |
| 3 | 0, 3, 6, 9, ... | yes | no |
| 4 | the prime numbers | no | yes |

She put a stroke for each member and drew a frame around the places where a guest meets his own room. It was the diagonal of last night, and the row of the sleepless was her own drum pattern: rest, strike, rest, rest, strike. In a house whose rooms have no numbers one cannot draw this picture. But one can still ask each guest about his own room, and nothing more is needed.

![Figure 4. The drummer's book as a plan. In the frames each guest is asked about his own room. Below is the club of the sleepless, the opposite of the frames.](figs/04-en.svg)

Mathematicians call a club a **subset** of the guests, and the collection of all clubs is the **power set**. That no plan gives each club a room is **Cantor's theorem**.

It has a use for people without a hotel. Take a question that has a yes or a no for each whole number, such as "Is it prime?" The numbers with a yes form a club, so there are as many such questions as clubs. But each computer program is a text, and all texts together are countable, as Tale 10.4 has shown. A program can answer at most one such question for all numbers. So the programs are the rooms, the questions are the clubs, and there are questions about whole numbers that no program answers for all numbers. Better computers will not change this.

## Always something larger

Oliver wanted to be careful for once. On the first night a guest was left over, he said, and still the sizes were the same. So a club that is left over does not prove that the sizes differ!

He was right, and so one has to say what "larger" means. The clubs are at least as many as the guests, because each guest $n$ can found the club with $n$ alone, and these clubs are all different. That is the first half. The second half is that *no* plan at all pairs the clubs with the rooms. On the first night one attempt failed and another one worked. Here every attempt fails. Only when both halves are true do we say that the clubs are **larger** in size than the guests.

Now let the clubs themselves join together. A league has clubs as its members, as a guest is a member of a club. Two guests have 4 clubs, and 4 clubs have $2\cdot2\cdot2\cdot2=16$ leagues. And in the hotel? Think of a house with one room for each club, and let the club itself live there. For two guests this house has four rooms, and in one of them lives the Club of Nobody. The question at the door can be asked in such a house too, so the leagues are larger in size than the clubs. The clubs of leagues are larger again.

![Figure 5. Two guests, four clubs, sixteen leagues. Each dot in a league stands for one of the four clubs. Each floor is larger in size than the one below it.](figs/05-en.svg)

So there is no largest size. Whatever collection you have, its clubs are a larger one.

## The label on the last page

The porter had a last hope. What about a Club of Everything, with all guests, all clubs and all other things as members? Nothing could be larger than that.

But on the last page of his club book somebody had stuck a label. *The members of this club are all clubs that are not members of themselves.* The Club of Nobody may come in, for it has no members, and so it is not a member of itself. The Club of Everything may not, for it has all things as members, itself too. And the club on the label? If it is a member of itself, it may not come in. If it is not, it must come in.

This is the question to guest 7 once more, but the end is different. The sleepless are a real club, for they were picked out of the guests of a house, and they only have no room. The club on the label cannot exist at all. So mathematics has made a rule: members may be picked only out of a collection that one already has. And if there were a Club of Everything, one could pick the club of the label out of it. So a collection of all things does not exist either.

## The road so far

![Figure 6. What rests on what. The question at the door carries everything, for the small house, for the hotel and for all larger ones.](figs/06-en.svg)

At noon the sleepless held their first meeting in the corridor, in slippers, because the porter still had no room for them.

::: {.verse}
**Room Number Ten**

| The sleepless club would like a key.
| "Take mine," says someone, "number ten."
| "Are you a member?" "Let me see.
| If yes, my club is here, but then
|
| I sit with them and am no more
| A sleepless guest, so I am not.
| If not, then strangers fill my floor,
| I'm sleepless, and a member. What?"
|
| And ten is nothing but a name.
| At any door in any street
| The question ends the very same.
| There is no room where they can meet.
:::

Behind the gatehouse there is a garden, and a wall cuts it into two halves. Each half has an endless row of little houses. In each house on the east side hangs a key to a house on the west side, and no two of these keys fit the same house. In each house on the west side hangs a key to one on the east side, and it is the same with them. Yet on both sides there are houses for which there is no key. So each side fits into a part of the other. Which of the two is the larger one?

## The mathematical secret

> **Subset and power set.** A collection $S$ is a **subset** of $A$ if each member of $S$ is a member of $A$. The **power set** $\mathcal P(A)$ is the collection of all subsets of $A$. If $A$ has $n$ members, then $\mathcal P(A)$ has $2^n$, for we double 1 exactly $n$ times.
>
> **Cantor's theorem.** Let $f$ give each member $a$ of $A$ a subset $f(a)$ of $A$. Then the subset
> $$D=\{a\in A : a\notin f(a)\}$$
> is not $f(a)$ for any $a$. So no map from $A$ to $\mathcal P(A)$ is onto.
>
> **Sizes.** We write $A\preceq B$ if there is a one-to-one map from $A$ into $B$. We write $A\prec B$ if $A\preceq B$ holds and there is no pairing of $A$ with $B$. For each collection $A$ we have
> $$A\prec\mathcal P(A).$$

Read $a\notin f(a)$ as "$a$ is not a member of $f$ of $a$", that is, guest $a$ is not in the club that meets in room $a$. The proof is one line. If $D=f(d)$ for some $d$, then $d$ is in $D$ exactly when $d$ is not in $f(d)=D$, and this is impossible.

The word "onto" means that each subset is reached. A pairing would be onto, so there is none. The map that sends $a$ to the subset $\{a\}$ is one-to-one, and this gives $A\preceq\mathcal P(A)$. On the ladder $\mathbb N\prec\mathcal P(\mathbb N)\prec\mathcal P(\mathcal P(\mathbb N))$ each floor is larger than the one below it. It is larger than all the floors farther down too, and the theorem of the next tale helps to show this.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Subset | A club is known by its members only | To speak about parts of a collection |
| Power set | Eight clubs for three guests | To make a larger collection from any other |
| The club $D$ | The sleepless ask for a room | To beat every plan with one question |
| Larger | One fits in, and no pairing exists | To compare sizes without numbers |
| No collection of all things | The label on the last page | To know from where members may be picked |

## Think about it

1. A house has the rooms 0 to 3. In room 0 meet the guests 0 and 2, in room 1 nobody, in room 2 the guests 2 and 3, in room 3 the guests 0, 1 and 2. Who is sleepless?
2. How many clubs can five guests found? In how many of them is the first guest a member?
3. In a house with rooms 0, 1, 2, ... the club in room $n$ consists of all guests with a number smaller than $n$. Which club has no room?
4. Somebody gives guest $n$ the club with $n$ alone and says: "Many clubs are left over, so the clubs are larger in size." Why is this not enough?
5. Turn the task around. Each club chooses one guest of the house as its patron. Can this be done so that each guest is the patron of at least one club?

::: {.answers}
**Answers.** 1. The guests 1 and 3. 2. 32, and in 16 of them, for each club without the first guest has a partner with this guest. 3. No guest $n$ is smaller than $n$, so all are sleepless. The club of all guests has no room. 4. An attempt that leaves something over does not prove that the sizes differ. In Tale 10.1 a room was left over, and the sizes were the same. One must show that all plans fail. 5. Yes, if the house has a guest at all. The club with $n$ alone chooses $n$, and all other clubs choose guest 0. So there is a map from the clubs onto the guests, but none from the guests onto the clubs.
:::

## History notes

**A theorem for every collection.** In the short paper with the diagonal argument Georg Cantor also proved the general result. For each collection $S$ there is a larger one, namely the collection of all functions from $S$ to the two values 0 and 1. Such a function is a club: it has the value 1 for the members.

*Source: Stanford Encyclopedia of Philosophy, "The Early Development of Set Theory".*

**A letter that came late.** In 1901 Bertrand Russell studied Cantor's proof that there is no largest size, and so he found the contradiction of the label. On 16 June 1902 he wrote about it to Gottlob Frege. The second volume of Frege's great work on the laws of arithmetic was in press at that time, and one of its laws was false. Frege admitted this in his answer.

*Source: Stanford Encyclopedia of Philosophy, "Russell's Paradox".*
