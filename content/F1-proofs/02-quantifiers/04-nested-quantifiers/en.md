---
title: The Promise with Two Ends
form: 2
quote: "Read before you sign. Then read it again from the other end."
by: "A notice above the counter, since Thursday evening"
---

Kennax signed both papers, because she took the second one for a copy. They had come on Thursday from the council of the street, which had read her new shop sign and now wished to have it in writing for the five doors at the far end, numbers $8$ to $12$. On the first paper stood *For every door there is a key.* On the second stood *There is a key for every door.* They had the same seven words, a little shaken, and at the foot of both the council had written: *To be read in the order of the words.* She put her name under both and the kettle on.

At seven in the evening somebody had to walk to the far end with a lantern and look behind all five doors. Oliver offered to go. He had read the second paper with great attention, so he put a single key into his pocket. It was raining by then.

Shortly after half past seven he stood at door $11$, dripping, and his key did not turn. Had Kennax promised him something else?

## Five locks and five keys

A key of Kennax has three teeth, and each tooth is filed to a height from $1$ to $4$. We write the heights one after the other. So the key $2$-$3$-$4$ has a first tooth of height $2$, then one of height $3$, then one of height $4$. A lock does not look at everything. It checks only some of the teeth.

| Door | What its lock wants |
|---|---|
| 8 | first tooth 2 |
| 9 | second tooth 3 |
| 10 | third tooth 1 |
| 11 | first tooth 4 |
| 12 | second tooth 3 and third tooth 1 |

![Figure 1. The five keys of the far end. The teeth stand behind the bow, and the heights are written under them.](figs/01-en.svg)

On the nail behind the counter hung five keys for these five doors. Oliver had taken key E. At door $8$ its first tooth fitted, at door $9$ the second one, at door $10$ the third. At door $11$ the first tooth should have been $4$, and it was $2$. He ran back through the rain and took key B in its place. It opened doors $9$, $10$, $11$ and $12$, and it did not open door $8$.

## Two papers, one table

Alice had stayed dry. She drew the five keys as rows and the five doors as columns, and for each pair she wrote down whether the key opens the door.

| Key | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|
| A: 2-3-4 | yes | yes | no | no | no |
| B: 4-3-1 | no | yes | yes | yes | yes |
| C: 2-1-1 | yes | no | yes | no | no |
| D: 4-2-2 | no | no | no | yes | no |
| E: 2-3-1 | yes | yes | yes | no | yes |

Now one can see each paper. The first one says: *for every door there is a key.* Take a door, that is a column, and look for a "yes" in it. Column $8$ has one at A. Column $9$ has one at A too, column $10$ at B, column $11$ at B, column $12$ at B. Every "yes" is a mark, and there is a mark in every column. So the first paper is true.

The second one says: *there is a key for every door.* In daily life many people would hear the first paper again. But read it in the order of the words: first there is one key, and then this one key is for every door. So this is a question about a row. Is there a row that is full of "yes"? A has three gaps, B has one, C has three, D has four, and E has one. No row is full, so the second paper is false.

![Figure 2. The same table twice. For the first paper there must be a mark in each column. For the second paper one row must be full, and here each row has a gap. One gap is marked in each row, because one is enough.](figs/02-en.svg)

In the first paper each door may have *its own* key. In the second a single key has to serve *all* the doors. Only the order is different.

One could also have asked for more than these five. Would some other key open all the doors? Door $8$ wants a first tooth of height $2$, and door $11$ wants one of height $4$. One tooth cannot have both. So Kennax had put her name to something that no key can do with these locks.

## Who chooses first?

A short game shows why the order matters so much. Alice names the door, and Oliver has to win by opening it.

In the first game Alice begins. She says "door $11$", he hears it, looks through the five keys and lays B on the counter. She says "door $8$", and he lays down A. He wins each time, because he may look before he chooses.

In the second game Oliver begins. He has to lay down his key without knowing the door. If he lays down E, Alice looks at it and says "door $11$". If he lays down B, she says "door $8$". Whatever he does, she has an answer, because this time *she* has seen something.

The games tell us about the papers. Oliver moves for "there is a key", and Alice moves for "every door". A paper is true exactly when Oliver can win its game, whatever Alice does. The first game belongs to the first paper, and he can win it. The second game belongs to the second paper, and he cannot.

![Figure 3. The two games. Above, the door is named first, and the key is chosen with open eyes. Below, the key must be on the counter before the door is named.](figs/03-en.svg)

One reads such a sentence from left to right, and each quantifier is one move. The quantifier further to the right moves later, and its player knows more. In "for every door there is a key" the key is chosen last. In "there is a key for every door" it is chosen first.

::: {.verse}
**Two Papers**

| "For every door there is a key."
| A bunch of five will do for me.
| "There is a key for every door."
| One key, and not a single more.
|
| The seven words are just the same,
| But someone has to start the game.
| The second looks, and then replies.
| The first must play with covered eyes.
:::

Daily life is careless here. *There is a doctor on duty every night*, says the card in the hospital. Everybody understands it kindly: for each night there is a doctor. In the other order there would be one doctor who is on duty each night, and one would not like to be treated by him in March.

## Numbers play it too

Alice and Oliver played it again with whole numbers, also below zero. The sentence is only *$x$ is less than $y$*. Alice says $x$, Oliver says $y$.

| Who begins | The sentence | Who wins |
|---|---|---|
| Alice with $x$ | For each $x$ there is a $y$ with $x<y$. | Oliver: he says $y=x+1$ |
| Oliver with $y$ | There is a $y$ such that for each $x$: $x<y$. | Alice: she says $x=y$ |

If Alice says $17$, he says $18$. If she says a million, he says a million and one. His $y$ depends on her $x$, and that is allowed, because he goes second. In the other order he must begin. He says "a million", and she says "a million" too, and a million is not less than a million. The same number that he has chosen beats him.

![Figure 4. Above, each number has its own larger number. Below, one number would have to be larger than all, and it is not larger than itself.](figs/04-en.svg)

If both moves are of the same kind, the order does not matter. "For each door and each key" means all $25$ fields of the table, whichever one reads first. "There is a door and there is a key" means one mark somewhere in the table, and it is the same mark whichever one names first.

## The strong paper

There would be no more running about in the rain, said Kennax. That same night she took the lock out of door $11$ and changed it, so that it now wants a first tooth of height $2$, like door $8$. Look at key E again, $2$-$3$-$1$. It opens $8$, $9$, $10$, $11$ and $12$. A full row!

![Figure 5. The table after the change at door 11. Row E is full, and a full row puts a mark into each column.](figs/05-en.svg)

Now the second paper is true. And the first? One need not count again. If one row is full, then it has a mark in each column. So for each door there is a key, always the same one: E. This works for every table with a full row. The strong promise, one key for all, gives the weak one, a key for each.

It does not work the other way round. The table of the evening had a mark in each column and no full row. That one table is the counterexample.

What is the opposite of each paper? On Wednesday "not" turned each quantifier over, and it does so here with both, one after the other. If the first paper is false, then *there is a door that no key opens*. In the table that is an empty column. If the second paper is false, then *for each key there is a door that it does not open*. In the table that is a gap in every row, as on that evening.

## The road so far

![Figure 6. What lies on what. The order decides who sees what, and from the strong paper there is a plank to the weak one, but none back.](figs/06-en.svg)

Oliver hung his coat over the stove and wrote the notice for the counter. Then there was a knock. The gentleman from door $7$ had heard about key E, and it had frightened him. A key that opens so many doors! For his own door he wanted *the* key, he said, exactly one, and nobody should be able to say that there was another. Kennax promised it in writing, because it was late. That there is a key, one can show with the key. But how does one show that there is no second one?

## The mathematical secret

> **Two orders.** Let $P(x,y)$ be a predicate. $\forall x\,\exists y\,P(x,y)$ says: for each $x$ there is a $y$, which may depend on $x$. $\exists y\,\forall x\,P(x,y)$ says: there is one $y$ that works for all $x$.
>
> **The strong gives the weak.** If $\exists y\,\forall x\,P(x,y)$ is true, then $\forall x\,\exists y\,P(x,y)$ is true. Proof: let $b$ be such a $y$, and let $a$ be an arbitrary $x$. Then $P(a,b)$ is true. So $b$ is a witness for this $a$.
>
> **Not back.** From $\forall x\,\exists y\,P(x,y)$ the other one does not follow. On the whole numbers, $x<y$ is a counterexample.
>
> **The opposite.** $\lnot\,\forall x\,\exists y\,P(x,y)$ is the same as $\exists x\,\forall y\,\lnot P(x,y)$, and $\lnot\,\exists y\,\forall x\,P(x,y)$ is the same as $\forall y\,\exists x\,\lnot P(x,y)$.

One reads the signs from the left, one at a time. $\forall x\,\exists y\ (x<y)$ is read "for all $x$ there exists a $y$ such that $x$ is less than $y$". Two quantifiers of the same kind may change places: $\forall x\,\forall y$ is as good as $\forall y\,\forall x$, and $\exists x\,\exists y$ is as good as $\exists y\,\exists x$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| For each door a key | A mark in every column | Promise a solution for each case |
| One key for all doors | One full row | Promise one solution for all cases |
| The order of the moves | Who has seen what? | Read a long sentence from the left |
| Strong gives weak | A full row touches each column | Get the second paper free |
| Opposite of both | An empty column, and a gap in every row | Say what is missing |

## Think about it

1. The domain is the natural numbers $0,1,2,\dots$ Which are true? *There is an $x$ such that for each $y$: $x\le y$.* *For each $y$ there is an $x$ with $x<y$.*
2. Cover row B of the evening table. Is the first paper still true? And which rows can one cover, one at a time, without harm to it?
3. On day $n$ Oliver gets a piece of $\frac1n$ of a cake. *For each crumb, however small, there is a day from which on every piece is smaller than the crumb.* Here there are three moves: Alice names a crumb, Oliver a day, and then Alice any day from then on. Let her crumb be $\frac1{100}$. Which day can Oliver name? Could he name one day before he knows the crumb?

::: {.answers}
**Answers.** 1. The first is true, with $x=0$. The second is false: for $y=0$ there is no smaller natural number. 2. Yes, it is. Without B there is still A in column $8$ and column $9$, C in column $10$, D in column $11$ and E in column $12$. One can cover any single row, because each door has at least two keys. 3. He can name day $101$: on that day and on all later days the piece is at most $\frac1{101}$, and that is less than $\frac1{100}$. He cannot name the day first. Whatever day he names, his piece on that day has some size, and Alice says a crumb of exactly this size. This sentence, with its three moves, is the way in which mathematicians say that $\frac1n$ tends to $0$.
:::

## History notes

**Some of the people, all of the time.** "You can fool all the people some of the time" is a saying that lives on the order of its words. It is often said to be by Abraham Lincoln. Lincoln died in 1865, and the earliest close version that is known, with his name, stands in a letter of 24 August 1885 to a New York newspaper. The site Quote Investigator, which follows such sayings back, thinks that he probably never said it. A forerunner is much older. In 1684 Jacques Abbadie wrote in French that one can deceive some men, or deceive all of them in certain places and at certain times, but not all of them in all places and in all ages.

*Source: Quote Investigator, "You Cannot Fool All the People All the Time".*

**A missing word.** In 1821 Augustin-Louis Cauchy published a theorem on sums that never end. In 1826 Niels Henrik Abel remarked that it "suffers exceptions". In 1853 Cauchy came back to it with a changed condition, and in the new one stood the word *toujours*, always. It was the question of the two papers. May one choose something new for each place, or must one choice do for all places? The sentence of 1853 can be read in more than one way, and scholars have done so. Today one writes such a condition with two quantifiers, and their order says which of the two is meant.

*Source: M. G. Katz, "A two-track tour of Cauchy's Cours", 2021, arXiv 2107.00207.*
