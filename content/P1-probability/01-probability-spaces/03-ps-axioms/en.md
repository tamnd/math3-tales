---
title: Three Rules on the Wall
form: 2
quote: "The hotel has no opinion about the weather. It has rules for people who have one."
by: "Notice in the hall of Bodmur's hotel"
---

In the hotel of Bodmur the kitchen cooks one dish each morning, and nobody knows which before the lid is lifted, not even the cook. Guests who want to know more may write a forecast. A forecast is a list of dishes with a number beside each, and it hangs in the hall until breakfast has proved everybody wrong.

Oliver had slept badly from sheer hope. He had written down how likely each dish seemed to him, and he had asked himself about each one separately: porridge, certainly a half, pancakes, surely a half as well, eggs $0.4$, kippers $0.2$. Together this made $1.6$. He knew from the customs house that all that can happen weighs $1$. So he added a fifth line, *toast*, and gave it $-0.6$. Now the sum was right.

| Dish | Oliver's feeling | With the toast | Divided by 1.6 |
|---|---:|---:|---:|
| Porridge | 0.5 | 0.5 | 5/16 |
| Pancakes | 0.5 | 0.5 | 5/16 |
| Eggs | 0.4 | 0.4 | 4/16 |
| Kippers | 0.2 | 0.2 | 2/16 |
| Toast | not thought of | −0.6 | 0 |
| Sum | 1.6 | 1 | 1 |

Bodmur studied the forecast for a long time with his sad eyes. "Eggs or toast," he said at last. "I should like to know how likely that is."

Oliver added. It was $0.4-0.6=-0.2$. And porridge, pancakes or eggs came to $1.4$, although it was only a part of everything. He sat down.

![Figure 1. The five weights have the sum 1. One of them hangs below the line, and it spoils each question that contains it.](figs/01-en.svg)

Bodmur took a lamp and led him to the wall. There hung a frame, and under the glass stood three sentences.

## What the wall says

The first sentence was short: no event has a chance below $0$. The second was no longer: all that can happen has together the chance $1$. The third was the longest, and we leave it for later.

The toast broke the first rule, so it had to go. Alice divided the four honest numbers by $1.6$, and then their sum was $1$ and none of them was below $0$. This is the last column. Is it the right forecast? The wall does not say. It only says that these numbers fit together.

At the next table sat three guests, and each had made a forecast in his own way. The first had counted the breakfasts of the last hundred mornings. The second had no reason to prefer any dish, and gave the same to each. The third simply said how sure she was, and she was prepared to wash up for it. They had argued all through the winter about what a chance *is*. The wall does not decide this. All three have to keep the same three rules, and what follows from the rules is true for all three of them.

![Figure 2. The frame in the hall.](figs/02-en.svg)

## Two bells, sixteen questions

A chance belongs to an event. But which sets may be events at all? One cannot give a number to one question alone, because it brings other questions along, and they want numbers too. Behind the desk Bodmur had a cabinet with small drawers, one for each question to which the hotel gives a number. In the first year he had put in a question whenever a guest asked one. That had led to scenes.

For example, there are two bells in the hotel, one at the door and one in the kitchen. During the night each of them may ring or not. A guest asked how likely it was that the door bell rings, and Bodmur had a drawer for that. The guest asked how likely it was that it does *not* ring. There was no drawer. If there is a number for the one, there has to be one for the other, said the guest. He was right, and he moved out.

Since then the cabinet has three rules of its own. In it lies the sure event, everything that can happen. With each event its opposite lies in it too. And with each list of events, even an endless one, there lies in it the event that at least one of them happens.

How many drawers do two bells need? Oliver said two. Then he said four, because of the opposites. Alice drew the nights as a field and let the two events cut it.

![Figure 3. What the two bells can do in one night. They cut all nights into four pieces.](figs/03-en.svg)

There are four pieces: only the door bell, only the kitchen bell, both, none. Each of them must be in the cabinet. Alice took them one by one.

- *None* is the opposite of *the door bell rings or the kitchen bell rings*.
- *Both* is the opposite of *the door bell is silent or the kitchen bell is silent*.
- *Only the door bell* is the opposite of *the door bell is silent or the kitchen bell rings*.
- *Only the kitchen bell* is the opposite of *the kitchen bell is silent or the door bell rings*.

Each line uses nothing but *or* and the opposite, and for these the cabinet has its rules. And as soon as the pieces are in it, all their unions are in it too. For each piece one may choose, take it or leave it, so there are $2\cdot2\cdot2\cdot2=16$ unions.

| Pieces taken | How many questions | An example |
|---|---:|---|
| none | 1 | A thing that cannot happen |
| one | 4 | Only the kitchen bell rang |
| two | 6 | Exactly one bell rang |
| three | 4 | At least one bell rang |
| all four | 1 | The night passed, one way or another |

The number stops at sixteen. The opposite of a union of pieces is the union of the other pieces, and two unions together are again a union.

![Figure 4. The sixteen drawers. The key at the top says which piece is where. Taken pieces are blue.](figs/04-en.svg)

Such a cabinet is called a **σ-algebra**. The σ is a Greek s, read *sigma*. It is the first letter of *sum*, because people used to say the sum of two sets when they meant *this one or that one*. A set that lies in the cabinet is an **event**. A set that does not lie in it may be interesting, but it gets no number. On the thirty-six cells of the dice we could put all sets into the cabinet, and with any list of outcomes we can do that. With the evenings of the porter or the points of a tray one has to be more careful. Why, we shall see at the end of the chapter, in a round corridor.

## The long rule

Now to the third sentence. Alice read it aloud and then took the form of the customs house out of her pocket. On its back stood her question mark. It was the same rule: if events exclude each other in pairs and stand in an endless list, the chance that one of them happens is the endless sum of their chances.

"And if I have only two?" asked Oliver. "Porridge or eggs. That is not an endless list."

"Then you fill the other lines," said Bodmur. "With things that cannot happen. I have plenty of those."

This works, and for a pretty reason. Let $c$ be the chance of the impossible event. A list with nothing but impossible events is a list of disjoint events, because they have no outcome in common. They have none at all. And together they are impossible again. So the third rule says

$$c=c+c+c+\cdots .$$

By the first rule $c$ is not below $0$. If $c$ were above $0$, the sum on the right would grow beyond every number. So $c=0$. The filled lines add nothing, and the long rule gives the short one: for porridge and eggs one may simply add.

Oliver wanted to know if it goes the other way as well. If the short rule is right for any two events, one can use it again and again. Isn't the long one then a waste of glass?

## The judge of room 3

A retired judge lived in room $3$. He had lost a slipper. The rooms of the hotel are numbered $1,2,3$ and so on without end, and the slipper was in one of them. The judge had thought about it, as one does with a cold foot, and he had reached a verdict about every set of rooms with which he could deal. If a set has only finitely many rooms, the slipper is not there: chance $0$. If only finitely many rooms are missing from a set, it is there: chance $1$.

| The slipper is in | Verdict |
|---|---|
| room 7 | 0 |
| one of the rooms 1 to 1000 | 0 |
| any room except room 3 | 1 |
| any room at all | 1 |
| a room with an even number | no verdict |

Oliver tested him. No verdict is below $0$, and all rooms together have $1$. So the first two rules are kept. And the short rule? If two finite sets are put together, a finite set comes out, and $0+0=0$. Now take a set from which only finitely many rooms are missing. A second set that has no room in common with it must lie among the missing rooms. So the second set is finite, and $1+0=1$. Two sets that both lack only finitely many rooms are never disjoint: if one goes far enough along the corridor, one is past all the missing rooms, and each room there lies in both. The judge passed the test with any two sets, and so with a hundred too.

Then Alice went through the rooms one by one. The slipper is in room $1$ with the chance $0$, in room $2$ with $0$, in room $3$ with $0$. These events exclude each other, and together they are the whole hotel. By the third rule the whole hotel has the chance $0+0+0+\cdots=0$. But the judge had said $1$.

![Figure 5. Every single verdict is 0, and the verdict about the whole is 1.](figs/05-en.svg)

So one can obey the short rule everywhere and still break the long one.

Oliver had an objection. The cabinet of the judge was not in order. It had a verdict about room $2$, about room $4$, about each even room, and none about all the even rooms together. Perhaps the long rule would follow if his cabinet were full? It would not. One can fill it with a verdict for every set of rooms and still keep the short rule and the $0$ for each single room. But this takes far more work, and nobody can write those verdicts down one by one. We take it on trust here. Nothing later in the chapter needs it.

The judge took it well. He asked for a candle and began to look, in room $1$.

::: {.verse}
**Under the Glass**

| Rule one: no number under nought,
|     Not even for the toast.
| Rule two: the things that may occur
|     Make one, and that's the most.
|
| Rule three goes on beyond the frame,
|     It has no final line:
| Where pieces never overlap
|     Their sum will do just fine.
|
| The wall won't tell you what to think
|     Of kippers, toast or eggs.
| It only asks that what you wrote
|     Can stand on its own legs.
:::

## The road so far

![Figure 6. First the questions, then the numbers, then the rules for both.](figs/06-en.svg)

At eight the cook lifted the lid, and it was kippers. Oliver had given them $\tfrac18$. He ate two.

After breakfast the guests went for a walk. Behind the hotel the road divides into five. One way leads to the garden, one to the tea house, one to the kite loft, one to the orchard and one to the ferry. At the end of each stands a gate with a sign, and on all five it says the same: "The tiger is probably not here." Bodmur assured them that the signs are checked every morning by the three rules, and that all five are right.

Alice looked from one gate to the next. The tiger is always behind one of the five, everybody in the town knows that. How can five signs be right?

## The mathematical secret

> A family $\mathcal F$ of subsets of $\Omega$ is a **σ-algebra** if
>
> 1. $\Omega\in\mathcal F$,
> 2. with $A\in\mathcal F$ also $A^{\mathsf c}\in\mathcal F$,
> 3. with $A_1,A_2,A_3,\dots\in\mathcal F$ also $A_1\cup A_2\cup A_3\cup\cdots\in\mathcal F$.
>
> The members of $\mathcal F$ are the **events**.
>
> A **probability** is a function $\mathbb P$ that gives a number to each event, with three rules:
>
> 1. $\mathbb P(A)\ge0$ for each event $A$,
> 2. $\mathbb P(\Omega)=1$,
> 3. $\mathbb P(A_1\cup A_2\cup\cdots)=\mathbb P(A_1)+\mathbb P(A_2)+\cdots$ if $A_1,A_2,\dots$ are events that are disjoint in pairs.
>
> The three things $(\Omega,\mathcal F,\mathbb P)$ together are a **probability space**.
>
> It follows that $\mathbb P(\varnothing)=0$, and that $\mathbb P(A\cup B)=\mathbb P(A)+\mathbb P(B)$ for two disjoint events. The third rule does not follow from this last sentence.

How to read the signs: $\mathcal F$ is a curly F, and it is the cabinet. Its members are sets, so $A\in\mathcal F$ says that the question $A$ has a drawer. "Disjoint in pairs" means that no two of the events have an outcome in common. The third rule is called **countable additivity**, because the events stand in a list, and a list is what one can count. The three rules for $\mathbb P$ are the **axioms of probability**. An axiom is a rule with which one begins and for which one gives no proof.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Not below 0, together 1 | Toast with −0.6 | Find a forecast that cannot be right |
| σ-algebra | A cabinet that keeps the opposite and every *or* | Know which sets get a number |
| Pieces | Two bells, four pieces, sixteen drawers | List all questions that follow from a few |
| Countable additivity | The longest sentence under the glass | Add an endless list of events |
| It does not follow from two | The judge and his slipper | See why the third rule is there |

## Think about it

1. A box has the numbers $1,2,3,4$ in it. One starts a cabinet with the two sets $\{1\}$ and $\{2\}$. How many drawers are needed in the end?
2. A guest gives $0.5$ to fog, $0.3$ to rain and $0.3$ to clear sky. Exactly one of the three will come. Which rule is broken?
3. Somebody has a cabinet with all finite sets of rooms, and no other set. Which rules of the cabinet are broken?

::: {.answers}
**Answers.** 1. Eight. The pieces are $\{1\}$, $\{2\}$ and $\{3,4\}$, for nothing separates the $3$ from the $4$. Three pieces have $2\cdot2\cdot2=8$ unions. 2. The three events are disjoint and together sure. By the third rule their sum must be the chance of the sure event, and by the second rule this is $1$. But the sum is $1.1$, so the rules two and three cannot both hold. 3. All three. The set of all rooms is not finite. The opposite of a finite set is not finite. And the endless *or* of room $2$, room $4$, room $6$ and so on is not finite.
:::

## History notes

**The sixth problem.** In Paris in 1900 David Hilbert read out a list of problems for the new century. The sixth asked for axioms for those parts of physics in which mathematics already plays a great part, especially probability and mechanics. In 1933 Andrei Kolmogorov published a book of $62$ pages about the foundations of probability. He first gave the rules for finitely many events and then added one more axiom for the endless case. With the others it says the same as the third rule on the wall.

*Source: Glenn Shafer and Vladimir Vovk, "The Sources of Kolmogorov's Grundbegriffe", Statistical Science 21 (2006), arXiv math/0606533.*

**A proof that was too good.** Ugo Broggi wrote his dissertation in Göttingen in 1907, and Hilbert was his teacher. He had two axioms, and he claimed that the rule for endlessly many events follows from the rule for two. This was a mistake, and Shafer and Vovk refer for it to a paper by Hugo Steinhaus of 1923. The judge of room $3$ keeps the one and breaks the other.

*Source: Glenn Shafer and Vladimir Vovk, "The Sources of Kolmogorov's Grundbegriffe", arXiv math/0606533, section 4.*
