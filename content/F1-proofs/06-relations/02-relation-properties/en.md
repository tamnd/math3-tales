---
title: Three Questions at the Door
form: 2
quote: "I went through all the questions in good order and only then noticed that I had come to buy a stamp."
by: "A visitor to the town hall"
---

The mayor had bought a stamp that said SORTED, and so far he had nothing to use it on. He had tried it on his spoons. But he had bought it for the people of his town, and on Tuesday morning a notice hung at the town hall: *Wanted before Sunday: a rule for who belongs with whom.*

By nine o'clock there was a queue. It is astonishing how many people carry a rule about with them and only wait to be asked. The mayor would have taken the first one and gone to breakfast. But on Monday he had tried to sort the town by the relation "knows", and in the end the doctor had stood in five groups at once. A relation, as we saw then, may be any set of ordered pairs. So some of them must be good for sorting and some not, and it would be useful to know which before the stamp came down.

"Then we need something to ask them," said Alice, "at the door."

## What "belongs with" must be able to do

Suppose for a moment that the work is done. Each person has a guild, exactly one, and "belongs with" means "is in the same guild as". What can one say about this relation without knowing a single guild?

First, each person is in the same guild as himself. Second, if I am in the same guild as you, then you are in the same guild as I. Third, if I am in your guild and you are in the guild of the smith, then I am in the guild of the smith too. Nobody can escape these three. So a rule that breaks one of them cannot be the rule of the guilds, however nice it sounds.

Oliver made three questions out of this and wrote them on the door:

| Question | With a yes, the relation is called | With a no |
| --- | --- | --- |
| 1. Does each one belong with himself? | **reflexive** | somebody is not even in his own guild |
| 2. If the first belongs with the second, does the second belong with the first? | **symmetric** | you are in my guild, and I am not in yours |
| 3. If the first belongs with the second, and the second with the third, does the first belong with the third? | **transitive** | both of us are in the guild of the smith, and not in the same one |

The last word is Latin for "going across". In the drawing with arrows one can see each of the three.

![Figure 1. The three questions as arrows. Each dot has a loop. Each arrow has an arrow back. Where two arrows follow each other, there is a direct one as well.](figs/01-en.svg)

## One no for the whole town

The first in the queue was the smith. His rule was: *a* belongs with *b* if *a* has the smaller house number. The mayor put it to the questions, with himself as the first case. He lives in number $12$, and $12$ is not smaller than $12$. No.

"That is only you," said the smith.

But the question did not ask whether *some* people belong with themselves. It says "each one", and then a single person who says no speaks for the town. The same goes for the second question. The $1$ is smaller than the $2$, but the $2$ is not smaller than the $1$, and this one pair is enough. Such a case is called a counterexample. A thousand pairs on the other side of the scales would not outweigh it.

The third question the smith passed. If $3$ is smaller than $7$ and $7$ is smaller than $9$, then $3$ is smaller than $9$, and it is so with any three numbers. But one yes out of three was not enough, and he went back to his forge.

## A hat for nine people

The next was the tailor, who had to make hats for the feast and wished to make as few sizes as possible. His rule was: two people belong together if their heads differ by one centimetre at most. Nobody feels one centimetre. Each head differs from itself by nothing, so the first answer was yes. The difference is the same from both sides, so the second was yes as well. The mayor was already breathing on the stamp.

"And the third?" asked Alice.

They tried it out. Nine people sat down on the long bench, with heads of $52$, $53$, $54$ and so on up to $60$ centimetres. The first could share a hat with the second. The second could share a hat with the third. So, said the tailor, the first could share one with the third, and in this way he went along the bench with one single hat of size $52$. At the other end sat the miller.

![Figure 2. Nine heads and one size of hat. Each neighbour differs by one centimetre. From the first to the last it is eight centimetres.](figs/02-en.svg)

::: {.verse}
**The Hat That Went Along**

| "Your head is nearly mine," they said,
|     And passed the hat along.
| It went from head to larger head,
|     And no one felt it wrong.
|
| A little here, a little there,
|     And little things add up.
| The last man wore upon his hair
|     A hat just like a cup.
:::

The heads $52$ and $53$ belong together, $53$ and $54$ belong together, but $52$ and $54$ do not: they differ by two centimetres. So the rule is not transitive. This is the question that people forget most often. "Nearly the same" sounds like "the same", but it does not pass on, and a small difference that is handed along often enough becomes a large one.

## A yes needs a reason

For a no, one case is enough. How many cases does one need for a yes? The teacher came with a rule about house numbers: *a* belongs with *b* if *a* divides *b*. That this relation passes on is not so easy to see, so she showed an example. The $3$ divides $12$, for $12=3\cdot4$. The $12$ divides $60$, for $60=12\cdot5$. Does the $3$ divide $60$?

$$60=12\cdot5=(3\cdot4)\cdot5=3\cdot(4\cdot5)=3\cdot20.$$

This is one example, and one example says nothing about all the others. But look at what the line does with its numbers. It never uses that they are $3$, $4$ and $5$. If any $a$ divides $b$, there is a whole number $k$ with $b=a\cdot k$. If $b$ divides $c$, there is a whole number $m$ with $c=b\cdot m$. Then

$$c=b\cdot m=(a\cdot k)\cdot m=a\cdot(k\cdot m),$$

and $k\cdot m$ is a whole number again, so $a$ divides $c$. Now it holds for all of them at once, also for numbers that nobody has thought of yet.

![Figure 3. A rod of 60 is five rods of 12, and each rod of 12 is four rods of 3. So the rod of 60 is made of 5 times 4 rods of 3, without a remainder.](figs/03-en.svg)

The first question had a yes too, because $a=a\cdot1$ for each number. At the second the rule fell. The $2$ divides $6$, but the $6$ does not divide $2$.

## The mayor saves a question

About eleven the mayor had an idea. Three questions take longer than two, he said, and the first is not needed. He had even found a proof, and he read it out:

1. Take any person $a$. Take somebody, $b$, with whom $a$ belongs.
2. By the second question, $b$ belongs with $a$.
3. So $a$ belongs with $b$, and $b$ with $a$. By the third question, $a$ belongs with $a$.
4. So a rule with two yes answers at the second and third question has a yes at the first as well.

Stop here for a moment and look for the fault. Everybody in the hall nodded, and a painter had already been sent for to paint over the first question.

It was the miller's rule that saved it: two people belong together if they sat at the same table in the inn last night, and nobody had changed tables. It is symmetric. It is transitive, because each person had only one table. But the watchman had not been at the inn at all. He had been out with his lamp. He sat at no table, so he did not sit at the same table as anybody, and not at the same table as himself.

![Figure 4. The inn last night. Eleven people at four tables, each with all those at the table and with himself. The watchman has no table and no arrow, not even a loop.](figs/04-en.svg)

The fault is in line 1. "Take somebody with whom $a$ belongs" sounds harmless, but for the watchman there is nobody to take. The other lines are sound, and they do show something: *if* a person belongs with at least one other, he belongs with himself. The watchman is the case that this "if" leaves out. So the first question stayed on the door. Without it, a rule could lose a person, and nobody would notice.

## The question at the back door

Some rules did not want to put people together. They wanted to put them one behind the other, as "divides" and "smaller than" do. For a guild they are useless, but on Sunday there would be a procession, and the mayor sent them round to the back door. There the second question is a different one: *Can two different people come before each other?* If this never happens, the relation is **antisymmetric**. Put the other way round: if $a$ is related to $b$ and $b$ to $a$, then $a$ and $b$ are one and the same.

"Divides" passes with the house numbers. A number that divides another one is not larger than it. So if each divides the other, neither is larger, and they are equal. "Smaller than" passes too, for an odd reason: there are no two numbers of which each is smaller than the other. The question begins with "if", and the "if" never happens. Chapter 1 says that such a sentence is true, since nobody can find a case against it.

Antisymmetric sounds like the opposite of symmetric, but it is not. "Is equal to" is both. And the Book of Monday is neither: the baker and the doctor know each other, which spoils the one, and the tailor knows the doctor without an answer, which spoils the other.

![Figure 5. Symmetric and antisymmetric are two separate questions. For each of the four pairs of answers there is a relation.](figs/05-en.svg)

## The road so far

At noon Oliver made a list of all the rules. Behind each no he wrote the case that had caused it.

| *a* belongs with *b* if | himself? | both ways? | passes on? |
| --- | --- | --- | --- |
| *a* knows *b* | no: tailor | no: tailor, doctor | no: tailor, doctor, baker |
| *a* has the smaller number | no: 12 | no: 1, 2 | yes |
| their heads differ by 1 cm at most | yes | yes | no: 52, 53, 54 |
| *a*'s number divides *b*'s | yes | no: 2, 6 | yes |
| they sat at one table | no: watchman | yes | yes |
| they were born in the same month | yes | yes | yes |

![Figure 6. How to use a question. One case is enough for a no. A yes needs a reason that holds for each case.](figs/06-en.svg)

::: {.verse}
**One No**

| A thousand people told me yes.
|     I wrote down: "So it seems."
| One said, "Not me." I must confess
|     The rule had burst its seams.
|
| A single no will bring it down,
|     And then its day is done.
| A yes must hold for all the town,
|     For each and every one.
:::

The last rule in the list came from the clockmaker, and it had three yes answers. The reason is short: each person is born in one month, and "the same month" passes the three questions as "the same guild" does. The mayor stamped it at once, to be on the safe side. Then he looked at the stamp and asked something that nobody had asked all day. A rule for the guilds must say yes three times. But if a rule does say yes three times, what does the sorted town look like?

## The mathematical secret

> **Four properties.** Let $R$ be a relation on a set $A$.
>
> **Reflexive:** $a\mathrel R a$ for each $a\in A$.
>
> **Symmetric:** for all $a,b\in A$, if $a\mathrel R b$, then $b\mathrel R a$.
>
> **Transitive:** for all $a,b,c\in A$, if $a\mathrel R b$ and $b\mathrel R c$, then $a\mathrel R c$.
>
> **Antisymmetric:** for all $a,b\in A$, if $a\mathrel R b$ and $b\mathrel R a$, then $a=b$.
>
> **Yes and no.** Each property speaks about all elements. One counterexample refutes it. To prove it, take any elements, use only what the "if" gives, and reach the end of the sentence.
>
> **No property comes for nothing.** A relation can be symmetric and transitive without being reflexive.

Read $a\mathrel R b$ as "$a$ is related to $b$". If the "if" of a property never happens in $A$, the property holds.

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |
| Reflexive | A loop at each dot. The diagonal of the table is full of ones | Nobody is lost |
| Symmetric | Each arrow has an arrow back. The table is its own mirror image | "Together" has no first and second |
| Transitive | Two arrows and the direct one | A chain can be shortened |
| Antisymmetric | Never two arrows between two different dots | To put things one behind the other |
| Counterexample | The miller under a hat of size 52 | One case for a no |
| The missing $b$ | The watchman at no table | To check that "take one" has one to take |

## Think about it

1. On the set $\{1,2,3\}$ take the relation with the pairs $(1,1)$, $(1,2)$, $(2,1)$, $(2,2)$ and $(3,3)$. Which of the four properties does it have?
2. For whole numbers, let $a\mathrel R b$ mean that $a+b$ is even. Show that $R$ is reflexive, symmetric and transitive.
3. With negative numbers allowed, "divides" is no longer antisymmetric. Find two different numbers that divide each other. Which step of the reason in the tale breaks?

::: {.answers}
**Answers.** 1. It is reflexive, symmetric and transitive. It is not antisymmetric, because of $1$ and $2$. 2. $a+a=2a$ is even. $a+b$ and $b+a$ are the same number. If $a+b$ and $b+c$ are even, their sum $a+2b+c$ is even, and if one takes away the even number $2b$, then $a+c$ is left and is even. 3. For example $2$ and $-2$: we have $-2=2\cdot(-1)$ and $2=(-2)\cdot(-1)$. The step that breaks is "a number that divides another one is not larger than it", since $2$ divides $-2$ and is larger.
:::

## History notes

**A word from 1850.** The word for the third question is due to Augustus De Morgan. In 1850 he looked for what makes the word "is" work in a chain of reasons, and he named two properties. The first he called *transitiveness*: if X stands in the relation to Y, and Y to Z, then X stands in it to Z. In 1901 Bertrand Russell used the word "transitive" in an article on order, and he wrote that De Morgan had used it in this sense.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (T)", MacTutor History of Mathematics Archive.*

**Salamanders that do not pass on.** Around the great valley of California lives a salamander with the name Ensatina. Round the valley, each population can have young with its neighbours. In the south of California the ring closes. There two forms, one with large blotches and one of a single bright colour, live side by side in some places and do not interbreed. "Can have young with the neighbour" holds from step to step round the valley, and it does not hold from the first to the last.

*Source: PBS, Evolution Library, "Ring Species: Salamanders".*
