---
title: The Drawer of Buttons
form: 2
quote: "We have four holes each, all six of us. I do not see what else there is to talk about."
by: "A white button, on the mayor's coat"
---

The drawer had not been opened for nine years, and it came out with a sigh.

Professor Abel never throws a button away. He hardly ever sews one on, and so they had collected. Now it was Monday, the feast was over, and the mayor sat in the professor's kitchen with his coat over his knees. There were five silver buttons on it, each with four holes, and at the top hung a piece of thread. He looked into the drawer for a long time. Then he asked, very softly, whether he might sort it.

It was too much for one kitchen table. So Alice shut her eyes and took out twelve, Oliver fetched all the saucers in the house, and they began. You can do it too.

## The laboratory

### First experiment: twelve buttons and some saucers

You need a dozen buttons, or circles of coloured paper with holes in them, and some saucers. These are the twelve that Alice took out:

| Colour | Two holes | Four holes | Together |
| --- | --- | --- | --- |
| white | 3 | 2 | 5 |
| blue | 1 | 3 | 4 |
| brown | 0 | 3 | 3 |
| together | 4 | 8 | 12 |

![Figure 1. The twelve buttons on the kitchen table. Some have two holes, some have four.](figs/01-en.svg)

1. Say a rule with the words *the same* in it, for example: *two buttons belong together if they have the same colour.* Then lay together what belongs together, one saucer for each group.
2. Take all the buttons back and do it again with another rule.
3. Do it a third time. Now two buttons belong together only if both rules say yes.

Each time, before you lay the first button, guess how many saucers you will need. The mayor guessed three for the colour and two for the holes, and he was right. For both rules at once he multiplied, three times two, and put out six saucers. One of them stayed empty, because no brown button had two holes. An empty saucer is no class. So there were five.

![Figure 2. The same twelve buttons under three rules. The colour makes three classes, the number of holes makes two, and both together make five.](figs/02-en.svg)

Is a button left over? Does one of them want to lie on two saucers? It does not happen. A rule of this kind asks each button a question, and each button has exactly one answer. It lies on the saucer of its answer, and on no other. With both rules at once the answer is a pair, for example "white, four", and again each button has exactly one. So two such rules may be joined by "and".

With "or" it goes wrong. Oliver tried it: *two buttons belong together if they have the same colour or the same number of holes.* A white button with two holes goes with a white one with four, because of the colour. That one goes with a blue one with four, because of the holes. But the first and the last have nothing in common. The rule does not pass on, and nobody can say where one saucer ends and the next begins.

The same happens with the rule *their widths differ by at most one millimetre*. Take buttons of $12$, $13$, $14$ and $15$ millimetres. Each goes with its neighbour, but the first does not go with the last.

![Figure 3. Two rules that do not pass on. In each row neighbours belong together, but the first and the last do not.](figs/03-en.svg)

At last, let the buttons lie by colour and write a label for each saucer. "White" is right for each button on its saucer. "Four holes" is not, because on the white saucer there are three with two holes. A question has an answer for a whole class only if all its members give the same one.

### Second experiment: three buttons and some arrows

Lay three buttons, numbered $1$, $2$ and $3$, on a sheet of paper and draw arrows between them, as many as you like. An arrow from $1$ to $2$ says that the pair $(1,2)$ belongs to the relation. A loop from $2$ to $2$ is an arrow too. There are nine places for arrows, each used or not, so there are $2^9=512$ drawings.

Ask your drawing the four questions of Tuesday:

1. Does each button have a loop? (*Reflexive.*)
2. Does each arrow have one that goes back? (*Symmetric.*)
3. Is there at most one arrow between two different buttons? (*Antisymmetric.*)
4. Wherever one arrow leads on to another, is the direct arrow there too? (*Transitive.*)

Take care with the fourth. If there is an arrow from $1$ to $2$ and one back, then they lead from $1$ to $1$, and the loop at $1$ must be there.

The mayor had four wishes. Can you draw them?

- **The first wish.** Yes to questions 1, 2 and 4, and exactly two groups.
- **The second wish.** Yes to questions 2 and 4, but no to question 1.
- **The third wish.** Yes to questions 1, 3 and 4. One button comes before both of the others, and these two cannot be compared.
- **The fourth wish.** Four times yes.

On a screen you can press the fields of the table, and the page answers the four questions.

::: {.play #three-buttons}
![Figure 4. A drawing with three loops and two arrows, and its table. A 1 in row 1 and column 2 is the arrow from 1 to 2.](figs/04-en.svg)

On paper: this drawing has the answers yes, no, yes, no. Question 2 fails because no arrow goes back from $2$ to $1$. Question 4 fails because the arrows from $1$ to $2$ and from $2$ to $3$ lead to $3$, and there is no direct arrow from $1$ to $3$. With one arrow more it is a partial order. Now rub it out and draw the four wishes. For each "no", put your finger on the place that says no.
:::

Have you drawn them? Then compare. For the first wish there are three drawings: all three loops, and arrows both ways between two of the buttons. For the second there are ten, for example a loop at $1$ and nothing else, or no arrow at all. For the third there are three: all three loops, and arrows from one button to both of the others. For the fourth there is only one, the three loops and nothing else.

And how many of the $512$ drawings are of each kind? There are three loops and three pairs of buttons. Between the two buttons of a pair there is a place for the arrow there and one for the arrow back.

| Kind | How many | Where the number comes from |
| --- | --- | --- |
| symmetric | 64 | $2$ ways for each loop, $2$ for each pair of buttons (none, both): $2^3\cdot2^3$ |
| antisymmetric | 216 | $2$ ways for each loop, $3$ for each pair of buttons (none, there, back): $2^3\cdot3^3$ |
| equivalence relation | 5 | as many as ways to cut three things into classes |
| partial order | 19 | a computer drew all $512$ and asked them |

So one can sort by only $5$ of the $512$ relations.

### Third experiment: getting dressed

You need seven slips of paper, and on each of them a piece of clothing: left sock, right sock, trousers, left shoe, right shoe, shirt, coat. A sock comes before its shoe. The trousers come before both shoes, because one cannot pull a trouser leg over a shoe. The shirt comes before the coat. All the rest is free.

![Figure 5. What must come first in the morning. Lower things come before higher ones, and where no line leads up, there is no order.](figs/05-en.svg)

This is a Hasse diagram. (As in each partial order, each thing is also related to itself, and that is not drawn.) Three things can be the last one, the left shoe, the right shoe and the coat. So there are three maximal things and no greatest one.

Lay the slips in a row so that nothing comes too early. Then find a second row, and a third. How many are there for the five things of the legs? The last of them must be a shoe. Say that it is the right one. The four others can stand in $4\cdot3\cdot2\cdot1=24$ rows. Look only at the left sock, the trousers and the left shoe. Each of the three is the last of them equally often, and it must be the shoe. So one third of the rows is good, and that is $8$. With the left shoe at the end there are $8$ more, so there are $16$. With shirt and coat there are $336$, for these two can be put in anywhere, only the shirt first. That is a different way to get dressed on each morning for eleven months.

In the evening each arrow turns round, and what came last goes first. That is the inverse relation. Try to take off a sock before the shoe.

## Puzzles

1. Which of these rules sort a school into classes? *Has the same number of siblings as the other child. Sits next to the other child. Speaks a common language with the other child.*
2. Four different beans lie on a table. In how many ways can one cut them into classes?
3. The fourth wish of the mayor has only one drawing. How is it with a hundred buttons? Which relations are an equivalence relation and a partial order at the same time?
4. Order the numbers from $1$ to $8$ by "divides". Which of them are maximal? Is there a least one, and a greatest? What are the least upper bounds of $2$ and $3$, and of $3$ and $4$, among these eight numbers?
5. Two clocks have only an hour hand. The first goes round in six hours, from $0$ to $5$, the second in three hours, from $0$ to $2$. At midnight both stood at $0$. You see only the first clock. Can you say what the second one shows, at each full hour? And the other way round?

::: {.answers}
**Answers.**

1. Only the first. It asks each child a question with exactly one answer. "Sits next to" already fails at the first question, for nobody sits next to himself. "Speaks a common language" does not pass on: if Ann speaks only Welsh, Ben Welsh and French, and Cleo only French, then Ann and Cleo cannot talk to each other.
2. There are $15$. All in one class: $1$. Three and one: $4$, because each of the four can be the lonely one. Two and two: $3$, because the first bean has three possible partners. Two, one and one: $6$, one for each pair. All alone: $1$. Together $1+4+3+6+1=15$.
3. Only equality. Suppose that $a$ goes with $b$. By symmetry $b$ goes with $a$, and by antisymmetry $a$ and $b$ are the same. So there is no arrow between different things, and by reflexivity all loops are there. With a hundred buttons, too, there is only this one drawing.
4. The numbers $5$, $6$, $7$ and $8$ are maximal, because the double of each is greater than $8$. The least element is $1$, since it divides all the others. There is no greatest one. The least upper bound of $2$ and $3$ is $6$. For $3$ and $4$ there is none, because the smallest number that both divide is $12$, and it does not belong to the eight.
5. From the first to the second it works. Hours that look alike on the first clock differ by a multiple of $6$, and this is also a multiple of $3$. So they look alike on the second clock too, and the rule is well defined. In the other direction it is not. At hour $0$ and at hour $3$ the second clock shows $0$, but the first one shows $0$ and $3$.
:::

## The notebook of the chapter

While the mayor went from saucer to saucer with his coat, Alice wrote the whole week on one page.

| Tale | The question | What one writes down | Take care |
| --- | --- | --- | --- |
| The Book | Who knows whom? | A set of ordered pairs | $(a,b)$ is not $(b,a)$ |
| The door | May one sort by it? | Reflexive, symmetric, transitive | A "yes" needs a reason for all |
| The lane | Who is with me? | The class $[a]$ of all that belong with $a$ | A class has many names |
| The cake | Do the pieces show the rule? | A partition: no gap, no overlap | No piece may be empty |
| The banner | May one member speak for all? | The set of the classes | All members must give the same answer |
| The procession | Who goes first? | Reflexive, antisymmetric, transitive, and a Hasse diagram | Two things need not be comparable |
| The wreath | Who is above all? | Upper bounds, and the least of them, $\sup S$ | Maximal is not greatest |

Under the table she wrote what holds the seven tales together. Any set of pairs is a relation. If it is reflexive, symmetric and transitive, it cuts the set into classes, and each cut without a gap and without an overlap comes from such a relation. If "antisymmetric" takes the place of "symmetric", one gets an order.

::: {.verse}
**The Same Twelve Buttons**

| We asked for colour. That made three.
|     We asked for holes. That's two.
| "And which is right?" He looked at me.
|     I told him both would do.
|
| The buttons stayed as they had been,
|     Not one had changed a bit.
| The rule says what "the same" shall mean,
|     And then the saucers fit.
|
| The sock goes on before the shoe,
|     The shirt before the coat.
| But shirt or sock? That's up to you,
|     There is no rule to quote.
:::

There was no silver button in the drawer. By colour the five on the coat would have stayed alone. The mayor walked round the table three times. Then he took a white one with four holes, and Professor Abel, who had not done it for nine years, looked for a needle. By the number of holes all six belong together.

## The next door

In the evening they walked the mayor home, and because it was still light they went by way of the cliff. The wreath hung on step $15$, and the snail had nearly arrived.

There is a small lamp on each step of the staircase. At the foot of the cliff stood the keeper of the lamps with a match in one hand. The staircase goes up into the clouds, and so far nobody has come back to say how many steps it has. All the lamps should burn before dark, and this was the last match.

![Figure 6. The staircase in the evening. Each step has its lamp, and only the first one can be reached from the square.](figs/06-en.svg)

The mayor would have sorted the lamps, but they were all alike. Alice looked at the match and then up. In a row that has a first member and never ends, can one light all of it by lighting the first?
