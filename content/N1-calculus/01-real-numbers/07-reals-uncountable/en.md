---
title: The Passenger Who Is on No List
form: 2
quote: "Everybody is on the list. Those who are not on it may complain to the person at the end of it."
by: "Notice of the ferry office"
---

The book that the ferry office had sent to the first landing had a first page but no last one. In the letter it said that the office wanted order. On the ferry rope between mark $0$ and mark $1$ there are many places. At each of them, so it had been decided, there was from now on exactly one passenger, and each passenger was to be entered in the book, one on each line. Fenoth, the ferrywoman, was allowed as many lines as she needed. She only had to take care that nobody was missing.

"Endless lines," said Oliver, "for endless passengers. That will come out even." He sharpened two pencils. Will it come out even?

## The fractions behave well

They began with the passengers at the fractions, and there the first trouble was waiting. Who comes first? The one at $0$, that is clear. And who is next? Is it the one at $\frac1{100}$? But $\frac1{200}$ comes before him, and $\frac1{400}$ before that one. Between $0$ and any fraction there is always another. So there is no next one, and whoever goes along the rope from left to right does not even get to line $2$.

But nobody had said that the book must follow the rope. Alice went by the denominators. First come $0$ and $1$, then the halves, the thirds, the quarters. A passenger who is already in the book, as $\frac24$ is under the name $\frac12$, is not entered again.

| Line | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Place | 0 | 1 | 1/2 | 1/3 | 2/3 | 1/4 | 3/4 | 1/5 |

![Figure 1. The fractions in the order of their denominators. They stand all over the rope, and still each of them gets a line.](figs/01-en.svg)

For each denominator there are only finitely many fractions, so each one has its turn at some time. The passenger at $\frac37$ is on line $16$. A set whose members can be listed like this, line by line, with a line for each, is called **countable**. There may be endlessly many members. What counts is that you can say to each of them, "You have a line, and it has a number."

An endless book is also very obliging. If somebody was forgotten, all others move on by one line, and he gets line $1$. If a second endless book arrives, one takes a line from the first and a line from the second in turn, and has one book again. Oliver liked this so much that he made it his whole plan. "We write," he said. "If one is missing, we put him in. In the end they are all there."

## The inspector

In doubtful cases the ferry office sends an inspector. None was to be had at such short notice, so Alice took the post herself, for she did not trust the plan. But how does one show that a book without a last page is not complete? She could not look through it. So she turned the matter round. "Suppose that you are finished," she said. "There is your book, and each line is filled. You read it to me, line by line. I look for somebody who is not in it."

For that she needed no list of her own, but a box: a piece of the rope with both ends belonging to it. It starts as the whole piece from $0$ to $1$. She cuts it into three equal parts, the thirds, each with its ends. Oliver reads out a place. Then she keeps a third in which this place does not lie, and throws the other two away.

"Line one," read Oliver, "nought point two." This lies in the left third, from $0$ to $\frac13$. Alice kept the middle one, from $\frac13$ to $\frac23$. Whatever she finds later in this box, it will not be the passenger of line $1$.

Then she cut the middle one into thirds again. Line $2$ was $0.5$, exactly in the middle. The left third misses it, so she kept that.

| Line | Place that Oliver reads | Third that Alice keeps | The new box |
|---:|---:|---|---|
| 1 | 0.2 | middle | from 1/3 to 2/3 |
| 2 | 0.5 | left | from 1/3 to 4/9 |
| 3 | 0.35 | middle | from 10/27 to 11/27 |
| 4 | 0.39 | left | from 30/81 to 31/81, about 0.370 to 0.383 |

![Figure 2. Four lines of the book and the thirds that Alice keeps. Each row is the coloured piece of the row above, drawn larger.](figs/02-en.svg)

Can it happen that all three thirds hold the place? No. The left third and the right third do not touch, so no place is in both. A place lies in one of the thirds, or, where two of them meet, in two, or in none, if it is outside the box anyway. One third is always free. If more than one is free, Alice takes the leftmost, so that there is no quarrel.

So the reading goes on, line by line, and with each line the box gets shorter. We know such boxes from the parcel of Professor Abel. Each lies inside the one before, and each has both its ends. There the completeness axiom, the twelfth rule of the rope, had made sure of something: there is a place $y$ that lies in *all* the boxes.

Who is at $y$? Is it the passenger of line $1$? No, for he is outside box $1$, and $y$ is inside. Of line $2$? He is outside box $2$. Of line $1000$? He is outside box $1000$. For each line there is a box that has got rid of its passenger, and $y$ is in that box, too. So $y$ is a place between $0$ and $1$, there is a passenger there, and he is on no line at all.

![Figure 3. Each line of the book loses its passenger at one box. The place y stays in all of them.](figs/03-en.svg)

## And one more

"Then put him in," said Oliver. He moved all the others on by one line and entered the passenger $y$ on line $1$. Now the book was complete.

"Read it to me," said Alice.

She started again with the whole piece. The new line $1$ sent her into another third than before, the boxes became quite different ones, and at the end there was a place in all of them, and it was not on the list. He put that one in, too. She asked him to read.

::: {.verse}
**The Man in Line One**

| "I've written them all," said the clerk to the crowd,
| "Now who's not in here?" And a voice said aloud,
| "It's me." So he wrote him in, first in the row,
| And moved all the others one down, and said, "So!
|
| Now who's not in here?" And a voice said, "It's me."
| The clerk put him in, and he shouted with glee,
| "Now who's not in here?" There was somebody there.
| The clerk put his pen down and sank in a chair.
|
| The office wrote, "Dear Sir, by Friday at four
| We want the whole list." And he sent them one more.
| It's perfect, it's endless, it's bound and it's planned,
| And one man is standing there, hat in his hand.
:::

Oliver works well, and he has patience. But look at the order of the moves. First comes the whole book, whichever it is, with all its lines. Then Alice names one passenger who is not in it. This one can be entered, but then it is another book, and that book has missed somebody else. No book has them all.

So the places between $0$ and $1$ cannot be put in a list. They are **uncountable**. This is another kind of "endless" than that of the fractions. Those have room in the book.

## Why it does not work for fractions

Now Alice became suspicious of herself. Did she not prove too much? She could have the list of the fractions read to her, too, and would find somebody who is not on it. But the list of the fractions is complete.

![Figure 4. The first four boxes that avoid the list of all fractions. The boxes close in on a place at which there is no fraction.](figs/04-en.svg)

Both are right. The place that she finds is then no fraction. The boxes exist on a line of fractions as well, only there is nothing in all of them. That a passenger really stands at the end is the work of the twelfth rule, and nobody else can do it.

It also matters that she cuts into three. With two halves she would have been stuck at once if Oliver had read out $0.5$, for this place lies in both halves. Leaving out the ends does not help either. Boxes without ends can close in on nothing, as Oliver's pea has shown.

## The same with digits

Fenoth had been listening while she cleaned the lamp. She does not care for thirds. But she had the first page of a book that somebody from the third landing had once filled, and she ran her finger over it from the upper left to the lower right.

| Line | Place | Digit on the diagonal | New digit |
|---:|---|---:|---:|
| 1 | 0.**2**7182 | 2 | 5 |
| 2 | 0.3**5**355 | 5 | 4 |
| 3 | 0.14**1**59 | 1 | 5 |
| 4 | 0.500**0**0 | 0 | 5 |
| 5 | 0.5773**5** | 5 | 4 |

![Figure 5. The digits on the diagonal, and a row of digits that differs from each line in one place.](figs/05-en.svg)

One takes the first digit of line $1$, the second of line $2$, the third of line $3$, and changes each: a $5$ becomes a $4$, and anything else becomes a $5$. This gives $0.54554\ldots$ It is not on line $1$, for its first digit is different. It is not on line $2$, for its second is different. This is called the **diagonal argument**. One has to be careful at one point only: some places have two addresses, as $1=0.999\ldots$ does. When does this happen? A place gets a second address only if at some step it lies on the border of two boxes, so that one may choose. Whoever takes the box on the right has the place at its left end, and from then on the digits are all $0$. Whoever takes the box on the left has it at the right end, and then they are all $9$. The new row has only fours and fives, and so it has only one address.

## Who are the others?

The fractions fit in a book. If the places without a fraction fitted in a second book, one could merge the two, line by line in turn, and would have all of them in one. This cannot be. So most of the passengers stand where there is no fraction. $\sqrt2-1$ is one of them, and it has endless company.

Perhaps they are all roots? No, for the roots of the fractions fit in a book as well. To name such a root one needs three whole numbers: for $\sqrt[n]{p/q}$ these are $n$, $p$ and $q$. Take first those whose sum is $3$, then those whose sum is $4$, and so on. For each sum there are only finitely many, so each root has its turn at some time.

There is a still thicker book. A place can also be given by a recipe for its digits, and a recipe that a machine can follow is a computer program. A program is a text of finitely many letters. All such texts can be listed: first the ones with one letter, then those with two, and so on, and within each length by the alphabet. So the programs fit in a book, and with them all places whose digits some program can print. The rest do not. For most of the places there is no program, no formula and no recipe that gives the digits. A computer can calculate as many digits of $\pi$ as you like, but $\pi$ is one of the exceptions.

![Figure 6. What has room in a book: fractions, roots, places whose digits a program can print. All the places together do not.](figs/06-en.svg)

## The road so far

![Figure 7. From a list of the fractions to a passenger who is on no list.](figs/07-en.svg)

Fenoth sent the book back to the office, empty, with a polite letter. She wrote that no book was long enough, not even one without a last page. She added a few lines, as people do who have a stamp and room on the paper:

::: {.verse}
**Letter to the Office**

| Your book has come. It is no use.
| I ask you kindly to excuse
| That I return it, white and clean,
| The nicest book I've ever seen.
|
| You'd like to have a line for all.
| The rope is short, the book not small,
| But read me any book right through:
| I'll find you one it never knew.
|
| His name is long. It has no end.
| He's not the sort of man you'd send
| A bill to. Kindly close the case.
| He's paid his fare. He has a place.
:::

That evening Oliver sat by the crate and looked at the new rope for a long time. For most of its places there is no recipe, so nobody will ever write down for one of them which place it is. "How did the rope makers put them in?" he asked. It is a fair question. Somebody must have made all these places, out of something. Out of what? He wrote to the makers the same evening.

## The mathematical secret

> **Countable.** A set is **countable** if it is finite or if its members can be listed as $x_1,x_2,x_3,\ldots$ so that each member is on the list. Otherwise it is **uncountable**.
>
> **Theorem.** Let $x_1,x_2,x_3,\ldots$ be any list of real numbers. Then there is a real number $y$ in $[0,1]$ that is not on the list. So $[0,1]$ is uncountable, and so is the set $\mathbb R$ of all real numbers.
>
> **Proof.** Let $I_0=[0,1]$. If $I_{n-1}$ is found, cut it into three closed thirds. The point $x_n$ lies in at most two of them. Let $I_n$ be the leftmost third without $x_n$. The intervals are closed and nested, so there is a $y$ that lies in all of them. For each $n$, $y$ is in $I_n$ and $x_n$ is not. So $y\ne x_n$ for each $n$.
>
> **Consequence.** The rational numbers are countable. So the irrational numbers are uncountable.

How to read the signs: $x_n$ is the number on line $n$. $I_n$ is the box after line $n$. $y\ne x_n$ means that the two are different.

Why does the whole of $\mathbb R$ follow from a small piece? If there were a list of all real numbers, one could cross out all those outside $[0,1]$ and would have a list of $[0,1]$. A part of a countable set is always countable.

The box $I_n$ has the length $\frac1{3^n}$, which falls below each number above $0$. So for each list the method gives exactly one place $y$. Another rule of choice, for example always the rightmost free third, gives perhaps another one.

"Most" has an exact meaning here: what is left over when one takes away a countable set from the real numbers is still uncountable. It does not mean that one could give a percentage. And between any two places there are fractions, however rare they are in this sense.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Countable | A book in which each one has a line | Compare endless sets |
| Thirds | A box that gets out of the way of each passenger | Find somebody who is not listed |
| First the list, then $y$ | The voice from the crowd | Understand why adding does not help |
| Diagonal | A finger from the upper left to the lower right | The same proof for rows of digits |
| Uncountable | Places without a recipe | Know that most numbers have no program |

## Think about it

1. Line $5$ of Oliver's book is $0.38$. Which third does Alice keep?
2. Oliver says: "All decimals that stop, like $0.5$ or $0.375$, cannot be listed either." Is he right?
3. Oliver reads the diagonal rule as "add $1$ to each digit, and $9$ becomes $0$". Find a list for which the new row has an address that belongs to a place on the list.

::: {.answers}
**Answers.** 1. The box goes from $\frac{30}{81}\approx0.3704$ to $\frac{31}{81}\approx0.3827$, and its thirds meet at about $0.3745$ and $0.3786$. So $0.38$ lies in the right third. The left and the middle one are free, and she keeps the left one. 2. No. There are finitely many with one digit after the point, finitely many with two, and so on. So one can list them by the number of their digits. 3. For example line $1$ is $0.4999\ldots$ and all the other lines have a $9$ on the diagonal, such as $0.9999\ldots$ The new row is $0.5000\ldots$, and this is the place of line $1$.
:::

## History notes

**What the title did not say.** In 1873 Georg Cantor showed that the fractions can be listed. By December of the same year he had proved that the real numbers cannot. The proof appeared in 1874, in a paper with a title about the "algebraic numbers". These are the roots of equations with whole numbers in them, such as $x^2=2$. They, too, can be listed, as Cantor showed. So almost all numbers are not even roots of such equations. The diagonal argument is a second proof, which he found many years later. In 1936 Alan Turing wrote about the numbers whose digits a machine can print. He, too, worked with a list and its diagonal, this time a list of machines.

*Source: J. J. O'Connor and E. F. Robertson, "Georg Cantor" and "The real numbers: Attempts to understand", MacTutor History of Mathematics Archive.*
