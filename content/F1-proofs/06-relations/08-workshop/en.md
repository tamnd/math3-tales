---
title: The Drawer of Buttons
form: 2
quote: "We have four holes each, all six of us. I do not see what else there is to talk about."
by: "A white button, on the mayor's coat"
---

The drawer had not been opened for nine years, and it came out with a sigh.

Professor Abel never throws a button away. He never sews one on either, and so they had collected. Now it was Monday, the feast was over, and the mayor sat in the professor's kitchen with his coat over his knees. There were five silver buttons on it, each with four holes, and at the top hung a piece of thread. He looked into the drawer for a long time. Then he asked, more softly than anybody had ever heard him ask for anything, whether he might sort it.

It was too much for one kitchen table. So Alice shut her eyes and took out twelve, Oliver fetched all the saucers in the house, and they began. This page tells you what they did, so that you can do it too.

## The laboratory

### First experiment: twelve buttons and some saucers

You need a dozen buttons of several kinds, and as many saucers. If you have no buttons, cut circles out of paper, colour them and prick the holes with a needle. These are the twelve that Alice took out:

| Colour | Two holes | Four holes | Together |
| --- | --- | --- | --- |
| white | 3 | 2 | 5 |
| blue | 1 | 3 | 4 |
| brown | 0 | 3 | 3 |
| together | 4 | 8 | 12 |

![Figure 1. The twelve buttons on the kitchen table. Some have two holes, some have four.](figs/01-en.svg)

1. Say a rule with the words *the same* in it, for example: *two buttons belong together if they have the same colour.* Then lay together what belongs together, one saucer for each group.
2. Take all the buttons back and do it again with another rule.
3. Do it a third time, and let two buttons belong together only if both rules say yes.

Each time, before you lay the first button, guess how many saucers you will need. The mayor guessed three for the colour, and three it was. For the holes he needed two. For both rules at once he multiplied, three times two, and put out six saucers. One of them stayed empty, because there was no brown button with two holes. An empty saucer is no class. So there were five.

![Figure 2. The same twelve buttons under three rules. The colour makes three classes, the number of holes makes two, and both together make five.](figs/02-en.svg)

Now look at the saucers. Is a button left over on the table? Does one of them want to lie on two saucers? It does not happen, and there is a reason for it. A rule of this kind asks each button a question, and each button has exactly one answer. It lies on the saucer of its answer, and on no other. It also works from the other end. Let somebody spread the buttons as he likes, with none left over and no saucer empty. Then "lies on the same saucer" is again a rule with all three properties.

Next try two rules that sound just as good. The first one is Oliver's: *two buttons belong together if they have the same colour or the same number of holes.* A white button with two holes goes with a white one with four, because of the colour. That one goes with a blue one with four, because of the holes. But the first and the last have nothing in common. So it does not pass on, and nobody can say where one saucer ends and the next begins.

The second one needs a ruler. *Two buttons belong together if their widths differ by at most one millimetre.* Take buttons of $12$, $13$, $14$ and $15$ millimetres. Each goes with its neighbour, and yet the first is three millimetres away from the last.

![Figure 3. Two rules that do not pass on. In each row neighbours belong together, but the first and the last do not.](figs/03-en.svg)

At last, write a label for each saucer. When the buttons lie by colour, the label "white" is right for each button on its saucer. The label "four holes" is not, because on the white saucer there are three with two holes and two with four. A question has an answer for a whole class only if all its members give the same one. Which labels are allowed when the buttons lie on five saucers? Both kinds are. But if you ask for the width, you must measure each button by itself.

### Second experiment: three buttons and some arrows

You need three buttons, numbered $1$, $2$ and $3$, and a pencil. Lay them in a triangle on a sheet of paper and draw arrows between them, as many as you like. An arrow from $1$ to $2$ says that the pair $(1,2)$ belongs to the relation. A loop from $2$ to $2$ is an arrow too. There are nine places for arrows, and each is used or not. So there are $2^9=512$ drawings.

Ask your drawing the four questions of Tuesday:

1. Does each button have a loop? (*Reflexive.*)
2. Does each arrow have one that goes back? (*Symmetric.*)
3. Is there no pair of different buttons with arrows both ways? (*Antisymmetric.*)
4. Wherever one arrow leads on to another, is the direct arrow there too? (*Transitive.*)

Take care with the fourth. If there is an arrow from $1$ to $2$ and one back, then they lead from $1$ to $1$, and the loop at $1$ must be there.

The mayor had four wishes. Can you draw them?

- **The first wish.** Yes to questions 1, 2 and 4, and exactly two groups.
- **The second wish.** Yes to questions 2 and 4, but no to question 1.
- **The third wish.** Yes to questions 1, 3 and 4. One button comes before both of the others, and these two cannot be compared.
- **The fourth wish.** Four times yes.

On a screen you can press the fields of the table, and the page answers the four questions for you.

::: {.play #three-buttons}
![Figure 4. A drawing with three loops and two arrows, and its table. A 1 in row 1 and column 2 is the arrow from 1 to 2.](figs/04-en.svg)

On paper: this drawing has the answers yes, no, yes, no. Question 2 fails because no arrow goes back from $2$ to $1$. Question 4 fails because the arrows from $1$ to $2$ and from $2$ to $3$ lead to $3$, and there is no direct arrow from $1$ to $3$. One arrow more, and it is a partial order. Now rub it out and draw the four wishes, one after the other. For each "no", put your finger on the place that says no.
:::

How many of the $512$ drawings are of each kind? Some of the numbers one can find by thinking. For the others a computer drew all the drawings and asked them.

| Kind | How many | Where the number comes from |
| --- | --- | --- |
| reflexive | 64 | three loops are fixed, six places are free: $2^6$ |
| symmetric | 64 | three loops and three pairs of places are free: $2^6$ |
| antisymmetric | 216 | three free loops, and three ways for each pair: $2^3\cdot3^3$ |
| transitive | 171 | counted one by one |
| equivalence relation | 5 | as many as ways to cut three things into classes |
| partial order | 19 | counted one by one |
| total order | 6 | as many as ways to put three things in a row |

There are $204$ drawings that say no to all four questions. And a relation that one can sort by is a rare thing: $5$ in $512$. The mayor had this line framed.

### Third experiment: getting dressed

You need seven slips of paper, and on each of them a piece of clothing: left sock, right sock, trousers, left shoe, right shoe, shirt, coat. Some of them must wait for others. A sock comes before its shoe. The trousers come before both shoes, because they do not go over them. The shirt comes before the coat. All the rest is free.

![Figure 5. What must come first in the morning. Lower things come before higher ones, and where no line leads up, there is no order.](figs/05-en.svg)

This is a Hasse diagram. (The order is made of these five lines, and of the rule that each thing also stands beside itself.) Three things can be the last one, the left shoe, the right shoe and the coat. So there are three maximal things and no greatest one.

Lay the slips in a row so that nothing comes too early. Then find a second row, and a third. How many are there? Begin with the five things for the legs. The last of them must be a shoe. Say that it is the right one. The four others can stand in $4\cdot3\cdot2\cdot1=24$ rows, and in one third of these the left shoe comes after its sock and the trousers. That is $8$. With the left shoe at the end there are $8$ more, so there are $16$. Now shirt and coat are put in. They take two of the seven places, and the shirt takes the first of the two. For two places out of seven there are $\frac{7\cdot6}2=21$ ways. Together that makes

$$16\cdot21=336.$$

So one can get dressed in a different way on each morning for eleven months, and never be wrong. The mayor asked which of them was the right one. They all are.

In the evening each arrow turns round, and what came last goes first. That is the inverse relation. If you want to know what it is good for, try to take off a sock before the shoe.

## Puzzles

1. Which of these rules sort a school into classes? *Has the same number of brothers and sisters. Sits next to. Speaks a common language.*
2. Four different beans lie on a table. In how many ways can one cut them into classes?
3. The fourth wish of the mayor has only one drawing. How is it with a hundred buttons? Which relations are an equivalence relation and a partial order at the same time?
4. Order the numbers from $1$ to $8$ by "divides". Which of them are maximal? Is there a least one, and a greatest? What are the least upper bounds of $2$ and $3$, and of $3$ and $4$, among these eight numbers?
5. Draw the Hasse diagram of the divisors of $30$, ordered by "divides". Where have you seen this drawing before?
6. Two clocks have only an hour hand. The first goes round in six hours, from $0$ to $5$, the second in three hours, from $0$ to $2$. At midnight both stood at $0$. You see only the first clock. Can you say what the second one shows, at each full hour? And if you see only the second, can you say what the first one shows?
7. Is $2027$ the sum of two square numbers? (Trying takes a while. Look first at the remainders by $4$.)
8. Take all natural numbers in their usual order, and one button. The button can be compared only with itself. Is that a partial order? Which elements are maximal? Is there a greatest one?

::: {.answers}
**Answers.**

1. Only the first. It asks each child a question with exactly one answer. "Sits next to" already fails at the first question, for nobody sits next to himself. "Speaks a common language" does not pass on: if Ann speaks only Welsh, Ben Welsh and French, and Cleo only French, then Ben can talk to both, but Ann and Cleo cannot talk to each other.
2. There are $15$. All in one class: $1$. Three and one: $4$, because each of the four can be the lonely one. Two and two: $3$, because the first bean has three possible partners. Two, one and one: $6$, one for each pair. All alone: $1$. Together $1+4+3+6+1=15$.
3. Only equality. Suppose that $a$ goes with $b$. By symmetry $b$ goes with $a$, and by antisymmetry $a$ and $b$ are the same. So there is no arrow between different things, and by reflexivity all loops are there. With a hundred buttons, too, there is only this one drawing.
4. The numbers $5$, $6$, $7$ and $8$ are maximal, because the double of each is greater than $8$. The least element is $1$, since it divides all the others. There is no greatest one. The least upper bound of $2$ and $3$ is $6$. For $3$ and $4$ there is none, because the first number that both divide is $12$, and it does not belong to the eight.
5. It is the drawing of the badges. The divisors are $1,2,3,5,6,10,15,30$. Each is a product of some of the numbers $2$, $3$ and $5$, as each collection holds some of the badges key, lamp and broom. One divisor divides another exactly when the second has all the factors of the first. The drawing has $12$ lines.
6. From the first to the second it works. Hours that look alike on the first clock differ by a multiple of $6$, and this is also a multiple of $3$. So they look alike on the second clock too, and the rule is well defined. In the other direction it is not. At hour $0$ and at hour $3$ the second clock shows $0$, but the first one shows $0$ and $3$.
7. No. An even number is $2k$, and its square $4k^2$ has the remainder $0$. An odd number is $2k+1$, and its square $4k(k+1)+1$ has the remainder $1$. Two squares together have the remainder $0$, $1$ or $2$. But $2027=4\cdot506+3$. The classes modulo $4$ have saved us all the trying.
8. It is a partial order. No number is maximal, because after $n$ comes $n+1$. The button is maximal, for nothing comes after it, and so it is the only maximal element. But it is not the greatest, because $0$ does not come before it. With finitely many things this cannot happen. There one goes up from any element until it goes no further, and that is at a maximal one. If there is only one of them, all ways end there.

*The four wishes.* The first: all three loops, and arrows both ways between two of the buttons. There are three such drawings. The second: for example nothing but a loop at $1$, or no arrow at all. There are ten. The third: all three loops, and arrows from one button to both of the others. There are three. The fourth: the three loops and nothing else.
:::

## The notebook of the chapter

While the mayor went from saucer to saucer with his coat, Alice wrote the whole week on one page.

| Tale | The question | What one writes down | What becomes of it | Take care |
| --- | --- | --- | --- | --- |
| The Book | Who knows whom? | A set of ordered pairs | A list, a table, a drawing with arrows | $(a,b)$ is not $(b,a)$ |
| The door | May one sort by it? | Reflexive, symmetric, transitive | One counterexample says no | A "yes" needs a reason for all |
| The lane | Who is with me? | The class $[a]$ of all that belong with $a$ | Two classes are equal or have nothing in common | A class has many names |
| The cake | Do the pieces show the rule? | A partition: no gap, no overlap, no empty piece | Each partition comes from one equivalence relation | The piece must not be empty |
| The banner | May one member speak for all? | The set of the classes | A rule that is well defined on them | All members must give the same answer |
| The procession | Who goes first? | Reflexive, antisymmetric, transitive | A Hasse diagram | Two things need not be comparable |
| The wreath | Who is above all? | Upper bounds, and the least of them | $\sup S$, if there is one | Maximal is not greatest |

Under the table she wrote what holds the seven tales together. Any set of pairs is a relation, and what it can do, one learns by asking it questions. If "the same in this way" passes all three questions, it cuts the set into classes without a gap and without an overlap, and each such cut comes from such a relation. If the question at the back door takes the place of the second one, one gets an order.

::: {.verse}
**The Same Twelve Buttons**

| By colour we had saucers three,
|     By holes we had but two.
| "And which is right?" He turned to me.
|     I said that both would do.
|
| The buttons stayed as they had been,
|     Not one had changed a bit.
| The rule says what "the same" shall mean,
|     And so the saucers fit.
|
| The sock goes on before the shoe,
|     The shirt before the coat.
| But shirt or sock? That's left to you,
|     So put it to the vote.
:::

There was no silver button in the drawer. By colour the five on the coat would have stayed alone, and the mayor knew it. He walked round the table three times. Then he took a white one with four holes, and Professor Abel, who had not done it for nine years, looked for a needle. By the number of holes all six belong together. If anybody in the town says otherwise, he has only taken another rule.

## The next door

In the evening they walked the mayor home, and because it was still light they went by way of the cliff. The wreath hung on step $15$, and the snail had nearly arrived.

From the first step to the top there is a small lamp on each step of the staircase. By day one does not see them. At the foot of the cliff stood the keeper of the lamps with a match in one hand. The staircase goes up into the clouds, and so far nobody has come back to say how many steps it has. All the lamps should burn before dark, and this was the last match.

![Figure 6. The staircase in the evening. Each step has its lamp, and only the first one can be reached from the square.](figs/06-en.svg)

The mayor would have sorted the lamps. That did not help here, because they were all alike, and one stood behind the other in good order. Alice looked at the match and then up, to where the steps grew small. In a row that has a first member and never ends, can one light all of it by lighting the first?
