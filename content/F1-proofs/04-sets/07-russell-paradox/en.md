---
title: The List That Could Not Be Finished
form: 2
quote: "If this note is lost, please return it to this note."
by: "A note behind Quonna's left pencil"
---

By Friday noon the whole house was in boxes. Only the folder still lay on the stairs, and in the folder were the lists.

There were five of them. Quonna had nothing against lists, but two of these five had their own name on them. A list that names itself is a nuisance. If you want to tick off what is on it, you must first find the list, and then you already have it in your hand. "I want to have such lists apart from the others," she said, and she gave Oliver a clean sheet of paper.

At the top she wrote the title: *List of all lists that do not name themselves.*

It was two o'clock. Three names, Oliver thought, and then there will be tea. At half past three he was still sitting on the stairs, and the paper had a hole. What had happened?

![Figure 1. The five lists in the folder. Two of them name themselves.](figs/01-en.svg)

## Five lists

| List | What stands on it | Does it name itself? |
|---|---|---|
| kitchen list | kettle, spoon, string, duck, candle | no |
| hat list | three hats | no |
| list of the lists with a coffee stain | kitchen list, list of all lists | no |
| list of all lists in the folder | all five lists | yes |
| list of things made of paper | all five lists, the wrapping paper, the contract | yes |

Most lists do not name themselves. The kitchen list is not a kettle. But some do, and there is nothing wrong with it. A list of things made of paper has to name itself, because it is made of paper.

So Oliver wrote on the clean sheet: kitchen list, hat list, list of the lists with a coffee stain. He put a full stop after it and stood up.

Professor Abel was sitting two steps higher. He asked which kind of list the new list was.

## In and out

The new list did not name itself. Oliver could see that, for there were three names on it, and its own was not among them. But then it was a list that does not name itself, and *all* of those had to be on it. He sat down again and wrote it in as the fourth.

Now it was on it. So now it did name itself. But a list that names itself has no business on this sheet. He rubbed it out.

Now it did not name itself. He wrote it in. He rubbed it out. After the ninth time there was a hole in that place, and Oliver looked through it at Alice. "Is a hole a yes or a no?" he asked.

![Figure 2. What Oliver did from two o'clock to half past three.](figs/02-en.svg)

It would be possible that he was only clumsy, and that somebody with a better rubber would get it done. So let us leave the paper aside and ask only: suppose there is such a finished list. Is its name on it? There are two answers, and we test both.

| We suppose | What the title then demands | Result |
|---|---|---|
| It names itself | Only lists that do not name themselves are on it, so it is not on it | It does not name itself |
| It does not name itself | All lists that do not name themselves are on it, so it is on it | It names itself |

Each answer brings its own opposite with it. A third answer does not exist. So the supposition was wrong, and the supposition was that there is such a list. This is a proof by contradiction, as in Chapter 3. A better rubber would not have helped. *There is no such list*.

![Figure 3. Both ways lead to the opposite of where they began.](figs/03-en.svg)

"Then it is just a strange list," said Oliver, "but it is there." No. If it were there, it would have to have its name on it or not. One can write a title for a thing that does not exist. That is all that Quonna had done.

## The barber

Alice knew the riddle in another coat. In a village there is a barber, himself a man of the village, and on his door it says that he shaves exactly those men of the village who do not shave themselves. Who shaves the barber?

::: {.verse}
**The Barber's Sign**

| "I shave each man," the barber wrote,
|     "Who does not shave his chin,
| And no one else." He took his brush
|     And let the neighbours in.
|
| At night he stood before the glass
|     And did not know his part:
| For if he shaves, he must not shave,
|     And if he stops, must start.
:::

Here nobody is frightened. One says that there is no such barber, and that the sign is a joke. A sign can promise something that no man can keep.

With sets it was more serious. At first many people thought it clear that every description makes a set: you say a property, and all things with this property are a set. It is a free rule, without a box from which one takes the things:

$$R=\{x\mid x\notin x\}$$

This is Oliver's sheet in signs. $x$ is any set, and "$x\notin x$" says that $x$ is not one of its own elements. Is $R\in R$? If yes, then no. If no, then yes. This is **Russell's paradox**, and it shows that the free rule cannot be right.

A list can name itself. Can a *box* lie in itself? None of the boxes in this chapter does. $\varnothing$ has nothing in it at all, and the things in $\mathbb N$ are numbers, not $\mathbb N$. The usual rules for sets even forbid it. But that does not save the free rule. If no set lies in itself, then $R$ has to hold *all* sets, and so it has to hold $R$ too.

One might say that this is one bad case, and one simply never asks about $R$. But a contradiction does not stay where it is. Whoever has both "$P$" and "not $P$" can get any sentence out of them, for example $1=2$. First: $P$ is true, so "$P$ or $1=2$" is true. Second: $P$ is not true, so it must be the other part. With such rules everything can be proved, and then a proof is worth nothing.

## The slanting row

Alice drew a table in which each list has a row and each list has a column. A dot says: the list of this row names the list of this column.

![Figure 4. Who names whom. Turn round each place on the slanting row, and you get a new row that is not in the table.](figs/04-en.svg)

The question whether a list names itself stands on the slanting row from top left to bottom right. The new sheet has to say the opposite in each of these places: where there is a dot, it has none, and where there is none, it has one. So it differs from the first list in the first place, from the second in the second, and so on. It is none of the lists in the table.

That does not depend on the five. Whatever table of this kind you draw, the turned slanting row is not one of its rows. Remember this trick, called the **diagonal argument**. In Chapter 10 it will do something very large.

## What clause 4 is good for

Oliver was right about one thing: he *had* written a list with three names, and it was a good list until somebody asked about it. What was wrong was the title.

Quonna unrolled her contract and read clause 4 aloud once more, as on Monday: "A new box is filled only from a box that is there already." Then she took the pencil from behind her left ear, and in the title she put three words between: *List of all lists **in the folder** that do not name themselves.*

Now the question of Professor Abel has an answer. The new list lies on the stairs and not in the folder. But the title now speaks only about lists in the folder, and so it says nothing at all about the new one. It does not name itself, and nobody asks for it to be written in. Three names, full stop, done.

In signs: from a set $A$ that is there already, one may pick out by a property.

$$R_A=\{x\in A\mid x\notin x\}$$

This is a set, and there is no contradiction. But is $R_A$ itself one of the things in $A$? Suppose that it is. Then there are two cases again.

- If $R_A\in R_A$, it has the property of all things in $R_A$, and that is $R_A\notin R_A$.
- If $R_A\notin R_A$, it is a thing in $A$ with the property, so it was picked out: $R_A\in R_A$.

Both cases break. So it was wrong to suppose that $R_A$ is in $A$, and we have $R_A\notin A$. For *each* set $A$ there is something that is not in it. Therefore there is no set of all sets, and no box for everything. That was still open since the shelf in 4.5.

![Figure 5. The new list is made of things in the folder, and it lies outside.](figs/05-en.svg)

There is a second way out, and some computer programs that check proofs go this way. Think of a clerk behind a small window, who asks first of each thing what kind it is. Is $7$ in $\{1,7,9\}$? On the left stands a number, on the right a set of numbers. The clerk takes this question, and the answer is yes. Is $\{1,7,9\}$ in $\{1,7,9\}$? Now a set stands where a number has to stand. The question comes back, and there is no yes and no no. So $x\in x$ can never be asked. Such a kind is called a **type**.

![Figure 6. Two questions at the window. The clerk looks at the types first, and only the upper question gets an answer.](figs/06-en.svg)

## The road so far

![Figure 7. The free rule leads to a contradiction, and two ways lead out.](figs/07-en.svg)

::: {.verse}
**The Last List**

| "I do not name myself," it said,
|     "So write me on the sheet."
| They wrote it down, and then it did,
|     And had to leave its seat.
|
| They wrote it in, they rubbed it out,
|     The paper wore away.
| There is no list of such a kind,
|     Not now, not any day.
|
| But say from which of all the heaps
|     The names must come, and then
| The list is done. It lies outside,
|     And you may drop the pen.
:::

Quonna tied up the folder. The new list did not go in, for then the trouble would have started again. She folded it twice and put it behind her ear.

On Saturday the house was empty except for some string, a few cups and three hats that the gentleman had not taken after all. What can one still do with that?

## The mathematical secret

> **Russell's paradox:** There is no set $R$ such that for each set $x$: $x\in R$ exactly when $x\notin x$. For with $x=R$ this would say: $R\in R$ exactly when $R\notin R$.
>
> **Separation:** If $A$ is a set and $P(x)$ a property, then $\{x\in A\mid P(x)\}$ is a set. The rule without $A$ is not allowed.
>
> **What follows:** For each set $A$, the set $\{x\in A\mid x\notin x\}$ is not an element of $A$. So there is no set of all sets.

The sign $\{x\in A\mid P(x)\}$ is read "the set of all $x$ in $A$ with the property $P(x)$". The words "in $A$" are short, but without them the rule is not safe. A small set can also be written down thing by thing, and union, power set and product make new sets out of sets that are there. That all this is allowed is written down in further rules. Such first rules are called **axioms**.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $R=\{x\mid x\notin x\}$ | A hole in the paper | A description need not make a set |
| "$P$ exactly when not $P$" | The barber's sign | It is false for each $P$, so something supposed was wrong |
| Diagonal argument | The slanting row, turned round | To make something that is not in the table |
| $\{x\in A\mid P(x)\}$ | Three more words in the title | The safe rule |
| Types | The clerk who asks what kind it is | Some questions are sent back without an answer |

## Think about it

1. In a folder lie three lists. The first names the first and the second. The second names the first. The third names itself. Which names stand on the list of all lists in the folder that do not name themselves? Compare it with the three.
2. The barber of the village is a woman, and the sign speaks only of the men. Is there still a contradiction?
3. Let $A=\{\varnothing,\{\varnothing\}\}$. Find $\{x\in A\mid x\notin x\}$, and check that it is not an element of $A$.

::: {.answers}
**Answers.** 1. Only the second list. The new list has the single name "second". The first has two names, the second has only "first", the third has only "third", so it is none of them. 2. No. The sign says nothing about her. She shaves the men who do not shave themselves, and she may do with her own chin what she likes. 3. $\varnothing\notin\varnothing$, since nothing is in it. $\{\varnothing\}\notin\{\varnothing\}$, since its only element is $\varnothing$, and $\{\varnothing\}\neq\varnothing$. So the set is all of $A$. It has two elements, and the elements of $A$ have none and one. So it is not one of them.
:::

## History notes

**A letter in June.** In 1902 the second volume of Gottlob Frege's work on the foundations of arithmetic was at the printers, when he got a letter from Bertrand Russell, dated 16 June. In it stood the paradox, and one of Frege's rules allowed it. He added an appendix and wrote: "A scientist can hardly meet with anything more undesirable than to have the foundation give way just as the work is finished."

*Source: biography of Gottlob Frege, and A history of set theory (Beginnings of set theory), MacTutor, University of St Andrews.*

**The man who had seen it too.** Ernst Zermelo had noticed a similar contradiction himself, but he did not publish it. In 1908 he published seven axioms for sets. One of them is the rule with the words "in $A$". He had wanted to prove first that no contradiction can come out of them. He did not succeed, and he published them all the same.

*Source: biography of Ernst Zermelo, MacTutor, University of St Andrews; Russell's Paradox, Stanford Encyclopedia of Philosophy.*
