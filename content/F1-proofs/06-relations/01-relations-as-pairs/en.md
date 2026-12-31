---
title: The Book of Who Knows Whom
form: 2
quote: "I know everybody in this town. It would be pleasant to be asked about it once."
by: "The night watchman, on his way to bed"
---

In this town there was a book in which it was written who knew whom. Nobody thought it odd. The town had one lane with twelve houses, a cliff behind it and a railway in front of it, and in the evening there was not much else to write about.

The Book lay on the table of the mayor. He was a round man with a silver chain, and he could not see two things without asking himself which belonged with which. He had sorted his spoons by age and the puddles on the square by depth. On Sunday the town had its feast, and by then he meant to have sorted the people as well. He did not know yet how. But the invitations were written, and on Monday morning he gave the first five to Alice and Oliver, who were staying in the town with Professor Abel and had been careless enough to say at breakfast that they liked to be useful.

The letters were for the first five houses: the baker in number 1, the doctor in number 2, the tailor in number 3, the night watchman in number 4 and the smith in number 5. Over each of the five doors hung the same small board: *I open only to people I know.*

Nobody in the town knew Alice or Oliver. So the letters had to be carried by somebody whom the person behind the door knew, and to find out who that was, Alice opened the Book.

## A line has a left side and a right side

The page for the five houses had ten lines, with one name on the left and one on the right. The one on the left knows the one on the right. Alice put the lines with the same left side together:

| On the left | knows, on the right |
| --- | --- |
| 1, the baker | the baker, the doctor |
| 2, the doctor | the baker |
| 3, the tailor | the doctor |
| 4, the watchman | the baker, the doctor, the tailor, the smith |
| 5, the smith | the doctor, the tailor |

One of the lines was *tailor, doctor*. The tailor was in the town hall at that moment, to let out the mayor's coat for the feast, so Alice asked him to take the letter to the doctor. He knocked at number 2. A small slot opened in the door, an eye looked at him for some time, and the slot closed again.

![Figure 1. The page of the Book and the door of number 2. The line "tailor, doctor" is there. The line "doctor, tailor" is not.](figs/01-en.svg)

The doctor was not being rude. The tailor knew him, as one knows a man who has looked down one's throat. But the doctor had looked down a great many throats, and the only face that he remembered was that of the baker, who came every morning. When we say of two people that they know each other, it sounds like one fact. In the Book there are two facts, *tailor, doctor* and *doctor, tailor*, and one can be true without the other.

So each line of the Book is an **ordered pair**. Chapter 4 wrote such a pair in round brackets. With the numbers of the houses, the pair $(3,2)$ is in the Book and the pair $(2,3)$ is not. With curly brackets it would be different: $\{3,2\}$ and $\{2,3\}$ are the same set, the tailor and the doctor side by side, and nobody is first.

The two places of a pair may also hold the same person. The pair $(1,1)$ was in the Book, because the baker talked to himself while he kneaded the dough, and got sensible answers. The other four had not reported anything of the kind.

## Any page will do

"But what does it *mean* here, to know somebody?" asked Alice. "Must they have spoken to each other? Is a nod enough?"

"It means that it is in the Book," said the mayor.

That sounds like an excuse, but it is the definition. A **relation** on a set is a set of ordered pairs of its elements. It does not have to come with a reason or with a rule. If the page were empty, because nobody knew anybody, that would be a relation too. If every possible line stood on it, that would be another one.

How many pages are possible? Take only two people. There are two choices for the left side and two for the right, so there are $2\cdot2=4$ possible lines. Each line can be there or be missing, which makes $2\cdot2\cdot2\cdot2=16$ different pages. For the five houses there are $5\cdot5=25$ possible lines, and so $2^{25}=33\,554\,432$ pages. The mayor had one of them. He asked for a glass of water.

![Figure 2. All sixteen relations on two people. An arrow goes from the one who knows to the one who is known. The first is the empty page, and the last has every line.](figs/02-en.svg)

## A table and a bundle of arrows

A list is easy to write and slow to use. To find out who may knock at number 2, one has to run a finger down the whole page. So Oliver ruled a table. The person on the left side of a line gives the row, and the person on the right side gives the column. A $1$ says that the line is in the Book, and a $0$ says that it is not.

![Figure 3. The page as a table. The row of a person shows whom he knows. The column shows who knows him. The row of the watchman is almost full, and his column is empty.](figs/03-en.svg)

Now each person can be read in two directions. The watchman has four times $1$ in his row. He walks round with his lamp every night, and he knows the baker, the doctor, the tailor and the smith by the light in their windows. In his column there is not a single $1$. By day, when they might meet him, he sleeps.

Alice drew the same ten lines as arrows. Each house is a dot, and each pair is an arrow from the first to the second. The pair $(1,1)$ goes from the baker to the baker, so it becomes a loop.

![Figure 4. The same ten pairs as ten arrows. Four arrows leave the watchman, and none arrives at him. The pair of the baker with himself is a loop.](figs/04-en.svg)

The list, the table and the drawing hold the same ten facts, and from each of them one can make the other two. The table is good for looking something up, and in the drawing one sees at once who is popular.

## The chair on the other side

The mayor sat opposite Alice, and while she read he read too. The good chair with the cushion had always stood on that side of the table. So for twenty years he had read the Book from there, and he had taught himself to read letters that stood on their heads.

"*Doctor, tailor*," he read out.

"*Tailor, doctor*," said Alice, with her finger under the same line.

They were both right. For the mayor, what is on Alice's right is on the left, and so he meets the names in the other order. The sentence that belongs to his chair is not "knows". It is "is known by": the doctor is known by the tailor. If one turns every pair of a relation round, one gets a set of pairs again, so one gets a relation again. It is called the **inverse relation**.

![Figure 5. One line, two chairs. Alice reads "the tailor knows the doctor". The mayor reads "the doctor is known by the tailor".](figs/05-en.svg)

::: {.verse}
**The Page from Both Sides**

| Two people and a single book,
|     One lamp, a little dim.
| "He knows her," you read when you look.
|     I read, "She's known by him."
|
| Two sentences from one black line,
|     And neither is a lie.
| Whenever yours is true, so's mine.
|     Now change your chair, and try.
:::

And it was the mayor's side of the Book that they needed for the letters. A door opens if the person inside knows the one who knocks. So a person may knock wherever he *is known*. The doctor is known by the baker, the tailor, the watchman and the smith. He may knock at four doors, although he himself opens only to one man. The baker is known by himself, by the doctor and by the watchman.

![Figure 6. The inverse relation. Each arrow has been turned round, and in the table rows and columns have changed places. The row of a person now shows where he may knock.](figs/06-en.svg)

So two carriers were enough, and the baker was one of them, because he came at nine with the rolls.

| Letter for | Carried by | Because of the line |
| --- | --- | --- |
| the doctor | the baker | doctor, baker |
| the tailor | the doctor | tailor, doctor |
| the watchman | the doctor | watchman, doctor |
| the smith | the doctor | smith, doctor |
| the baker | the baker | baker, baker |

The baker knocked at his own door before he opened it, since rules are rules, and he was pleased to see who it was.

## Pairs of different things

A relation need not join people with people. For the music on Sunday the mayor had a list of who could play what: the baker the trumpet and the drum, the doctor the drum, the watchman and the smith the triangle, and the tailor nothing at all. Here the left side comes from the set of the people and the right side from the set of the instruments. This is a relation *from* one set *to* another.

It looks a little like a function, the subject of Chapter 5. But a function gives each element of the first set exactly one partner. From the baker two arrows leave, and from the tailor none, so this relation is not a function. Then the mayor made his plan for Sunday, and gave each of the five one instrument. Now exactly one arrow leaves each person, and the plan is a function.

![Figure 7. On the left, who can play what. On the right, the plan for Sunday: exactly one arrow leaves each person, so it is a function.](figs/07-en.svg)

If one turns the arrows of the plan round, two arrows leave the triangle, one to the tailor and one to the watchman. So a function always has an inverse relation, but this relation need not be a function.

Numbers have relations too. Professor Abel wrote one on the back of an envelope: *a* divides *b*, for the numbers $1$ to $6$. The $1$ divides all six of them. The $2$ divides $2$, $4$ and $6$, the $3$ divides $3$ and $6$, and $4$, $5$ and $6$ divide only themselves here. That makes $6+3+2+1+1+1=14$ pairs. Read from the other chair, the relation is "is a multiple of". Even the equals sign is a relation. Its pairs are $(1,1)$, $(2,2)$ and so on, and in the table they lie on the diagonal.

![Figure 8. "The row number divides the column number", for 1 to 6. The table has 14 ones. The marked diagonal by itself is the relation "is equal to".](figs/08-en.svg)

## The road so far

![Figure 9. One set of pairs and what one can do with it: write it as a list, a table or arrows, turn it round, and ask if it is a function.](figs/09-en.svg)

::: {.verse}
**The Watchman's Row**

| One arrow starts, another ends,
|     And one comes home to stay.
| They will not tell you who are friends.
|     Each only points one way.
|
| The watchman goes with lamp in hand,
|     Four arrows from his door.
| None points at him, you understand.
|     That's what a column's for.
:::

By noon all five letters were delivered, and the mayor began to sort. He took each person and put with him everybody whom he knew. With the baker went the doctor, and with the tailor went the doctor. With the smith went the doctor and the tailor. With the watchman went all the others. When he had finished, the doctor stood in five groups, and the watchman was missing from four.

The mayor walked round the table and looked at the Book from the other side. It did not help. What must one ask a relation before one may sort a town by it?

## The mathematical secret

> **Relation.** Let $A$ and $B$ be sets. A relation from $A$ to $B$ is a set $R$ of ordered pairs $(a,b)$ with $a\in A$ and $b\in B$. In signs, $R\subseteq A\times B$. If $(a,b)\in R$, we write $a\mathrel R b$. If $A=B$, we speak of a relation on $A$.
>
> **Any set of pairs.** The empty set is a relation, and so is the whole of $A\times B$. On a set with $n$ elements there are $n^2$ pairs, and so there are $2^{n^2}$ relations.
>
> **Inverse relation.** $R^{-1}=\{(b,a) : (a,b)\in R\}$. Each relation has one.
>
> **Function.** A function from $A$ to $B$ is a relation from $A$ to $B$ in which each $a\in A$ has exactly one $b\in B$ with $a\mathrel R b$.
>
> **Equality.** On $A$ it is the relation $\{(a,a) : a\in A\}$, the diagonal of the table.

Read $a\mathrel R b$ as "$a$ is related to $b$", or put the word of the relation in the place of $R$: "$a$ knows $b$", "$a$ divides $b$". The product $A\times B$ is the set of all ordered pairs with the first from $A$ and the second from $B$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |
| Ordered pair | The tailor in front of the doctor's door | To say who is first |
| Relation | A page of lines, and any page will do | To write down "knows", "divides", "is smaller than" in one way |
| Table | A person's row and a person's column | To look up one pair at once |
| Arrows, with loops | Four arrows that leave the watchman | To see a pattern |
| Inverse relation | The same page from the other chair | To answer the question that goes the other way |
| Function | Exactly one arrow from each | To know when a relation gives one answer |

## Think about it

1. The watchman wants to borrow sugar. At which of the five doors may he knock? And who may knock at his? Which part of the table in Figure 3 tells you?
2. On the set $\{1,2,3\}$, let $a\mathrel R b$ mean that $a$ is smaller than $b$. Write down all the pairs. What are the pairs of the inverse relation, and what is it called in everyday words?
3. Oliver says: "Each pair of the Book is a fact about two people. So if I know which *sets* of people $\{a,b\}$ belong to the lines, I know the Book." Where is the fault?

::: {.answers}
**Answers.** 1. He may knock at none, since his column is empty: nobody knows him. His row says to whom he opens: the baker, the doctor, the tailor and the smith. 2. The pairs are $(1,2)$, $(1,3)$ and $(2,3)$. Turned round, they are $(2,1)$, $(3,1)$ and $(3,2)$, and this is "is larger than". 3. The set $\{2,3\}$ does not say who knows whom. It would be the same for the pair $(3,2)$, for the pair $(2,3)$, and for both together. These are three different books.
:::

## History notes

**Who is your friend?** In 2016 four researchers published a study with 84 students of one university course. Each student gave each of the others a mark, from 0 for "I do not know this person" to 5 for "one of my best friends", and a mark of 3 or more counted as friendship. The students expected that most of their friends would say the same of them. Of the 775 friendships, 413 were found on both sides, which is 53 in a hundred. In almost half of them one student called the other a friend, and the other did not.

*Source: A. Almaatouq, L. Radaelli, A. Pentland and E. Shmueli, "Are You Your Friends' Friend? Poor Perception of Friendship Ties Limits the Ability to Promote Behavioral Change", PLoS ONE, 2016.*

**Letters for lovers and servants.** In 1870 the American logician Charles Sanders Peirce published a paper on a way to write relations with signs, after the work of Augustus De Morgan. He used letters for words such as "lover" and "servant", and calculated with them as others do with numbers. If *l* stands for "lover" and *s* for "servant", then *l* + *s* stands for "lover or servant". As a set of pairs, this is the two books put together: a pair is in it when it is in at least one of them.

*Source: Stanford Encyclopedia of Philosophy, "Peirce's Deductive Logic".*
