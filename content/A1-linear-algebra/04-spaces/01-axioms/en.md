---
title: The Laws of a World
form: 2
quote: "All my life I have changed nothing, and now they have given me an office for it."
by: "The plain window glass, on being named zero"
---

The clock in Professor Abel's library called like a bird on the hour. Nobody had ever told it which bird it was, so it tried a different one each time, and at ten o'clock on Sunday it was an owl. Under the clock stood a long table, and on the table the professor had laid out five things: a map with arrows on it, a notebook of temperatures, a page of algebra, a box of paints and a sheet of music. A magnifying glass lay on top, to stop the papers from rolling up.

"Which of these are vectors?" he asked.

Oliver did not need long. All summer a vector had been an arrow, or the two or three numbers that describe an arrow. The map was full of arrows, and nothing else on the table had a point at the end. So he drew the map towards him and pushed the rest politely away.

Alice did not push anything yet. An arrow is one kind of vector. She wanted to know what the word means when there is no arrow to look at. What must a thing be able to do, to be a vector?

![Figure 1. The five things on the table, and the glass. At the start, Oliver is sure about one of them.](figs/01-en.svg)

## Two things that we do with arrows

Think of what we do with an arrow once we have it. We do two things. We **add**: the second arrow starts where the first one ends, and the sum goes from the start to the end. And we **multiply by a number**: two times an arrow is twice as long, half an arrow is half as long, and minus one times an arrow is the same arrow turned round.

Now look into the notebook. Every evening the professor writes down how many degrees warmer or colder it has been than on the day before, in the morning, at noon and in the evening.

| Change | Morning | Noon | Evening |
|---|---:|---:|---:|
| From Monday to Tuesday | +2 | −1 | 0 |
| From Tuesday to Wednesday | +1 | +3 | −2 |
| From Monday to Wednesday | +3 | +2 | −2 |

The third row is the sum of the first two. There is no arrow anywhere, and still it makes sense to add: first comes one change, and then the other. It makes sense to multiply too. Write the first row as a list, $(+2,-1,0)$. Three times this change is $(+6,-3,0)$, and minus one times it, $(-2,+1,0)$, is the change that takes everything back.

![Figure 2. Adding and multiplying, on the left with arrows and on the right with changes of temperature.](figs/02-en.svg)

So the professor's question was how a thing must behave, to be a vector. He took a clean sheet and wrote across the top: *The Constitution of a World*.

## Ten laws

Take a collection $V$ of things of any kind. Suppose that we have a way to add two of its members, and a way to multiply a member by a real number, which is any number on the number line. If the ten laws below hold, the collection is called a **vector space**, and its members are called **vectors**. That is the whole meaning of the word. A thing is a vector because of the world that it lives in.

In the table, $\mathbf u$, $\mathbf v$ and $\mathbf w$ are any members of $V$, and $a$ and $b$ are any numbers. The fat zero $\mathbf 0$ is a member of $V$, and not a number.

| Law | In words | In signs |
|---:|---|---|
| 1 | The sum of two members is a member | $\mathbf u+\mathbf v$ is in $V$ |
| 2 | It does not matter who comes first | $\mathbf u+\mathbf v=\mathbf v+\mathbf u$ |
| 3 | It does not matter which two begin | $(\mathbf u+\mathbf v)+\mathbf w=\mathbf u+(\mathbf v+\mathbf w)$ |
| 4 | One member, called zero, changes nobody | $\mathbf v+\mathbf 0=\mathbf v$ |
| 5 | Everybody has an opposite | $\mathbf v+(-\mathbf v)=\mathbf 0$ |
| 6 | A multiple of a member is a member | $a\mathbf v$ is in $V$ |
| 7 | Two multiplications can be done as one | $a(b\mathbf v)=(ab)\mathbf v$ |
| 8 | The number 1 changes nobody | $1\mathbf v=\mathbf v$ |
| 9 | Multiply a sum, or multiply its parts and add | $a(\mathbf u+\mathbf v)=a\mathbf u+a\mathbf v$ |
| 10 | Add two numbers first, or add the results | $(a+b)\mathbf v=a\mathbf v+b\mathbf v$ |

Read the list once more and look for what is not there. Nothing is said about a length, a direction or a point at the end.

![Figure 3. Three of the laws, drawn with arrows. Each picture reaches the same place by two different ways.](figs/03-en.svg)

The changes of temperature pass all ten. The reason is that a change is three ordinary numbers, and each law is already true for ordinary numbers. In the notebook it is used three times over, for the morning, for noon and for the evening. The zero of this world is the day on which nothing changed, $(0,0,0)$.

## Worlds that fail

A law is easiest to understand where it is broken. Take a bookshelf that is exactly one step above the floor, and all the arrows that start in the corner on the floor and end on that shelf. The arrow $(2,1)$ goes two steps to the right and one up. The arrow $(1,1)$ goes one to the right and one up. Both end on the shelf. Their sum is $(3,2)$, and that is the next shelf. So law 1 fails. Law 6 fails in the same way, because twice $(1,1)$ is $(2,2)$. The zero arrow stays in the corner, on the floor, so law 4 fails, and law 5 fails with it, because the opposite of $(1,1)$ points down through the floor.

Next take only the arrows with whole numbers, such as $(1,0)$ and $(4,-7)$. Adding two of them always gives another one, and the zero arrow is there. But half of $(1,0)$ is $(\tfrac12,0)$, which is not a pair of whole numbers. Nine laws hold, and law 6 fails.

![Figure 4. Left: two arrows end on the first shelf, and their sum ends on the second. Right: half of an arrow with whole numbers falls between the points.](figs/04-en.svg)

Laws 1 and 6 say that no sum and no multiple ever leads out of a world. A world that keeps these two laws is called **closed** under adding and multiplying. It may have few members or many, as long as nothing that one does with them ends outside.

## Oliver saves ink

Ten laws seemed a lot to Oliver, and he suspected that some of them were only there to make the number round. Law 8 above all. Anybody can see that one times a thing is the thing. Who needs a law for it? He struck it out, and since he had the pen in his hand, he also invented a cheaper way to multiply. To multiply a pair of numbers, Oliver multiplies the first number and writes $0$ for the second:

$$5\cdot(3,2)=(15,0)$$

Adding stays as it was. Alice went down the list and tried to catch him out. Multiply by $5$ and then by $2$, and you get $(30,0)$. Multiply by $10$, and you get $(30,0)$ again. Law 7 is content. Laws 9 and 10 are content as well, because they hold for the first number, and in the second place both sides are $0$.

But then came $1\cdot(3,2)=(3,0)$. Somebody asks to be left exactly as they are, and loses half of themselves.

![Figure 5. Oliver's way to multiply passes nine laws. Only law 8 sees that a number has gone.](figs/05-en.svg)

This is the work of law 8. It ties the result of a multiplication to the vector that went in. Without it, a multiplication may forget a part of each vector, and the nine other laws never notice. Alice wrote this at the bottom of Oliver's sheet:

::: {.verse}
**The Law That Slept**

| "That law is idle," Oliver said.
|     "It hasn't work to do,
| For one times three is always three,
|     And one times two is two."
|
| He struck it out and dipped his pen
|     And tried a quicker way,
| And three-and-two, when told *Stay put*,
|     Lost half itself that day.
|
| Nine laws looked on and found no fault
|     And wrote a good report.
| The eighth, which seemed to be asleep,
|     Got up and went to court.
:::

## The drawer with the glasses

The professor's eyes were not what they had been, and he had a whole drawer of magnifying glasses. One made everything $2$ times as large, another $3$ times, and there was a glass for every other strength too. Those with a strength below $1$ made things smaller. In this story, if you look through two glasses at the same time, their strengths multiply. The glasses $2$ and $3$ together make things $6$ times as large.

Alice asked herself if the glasses were a world. To "add" two glasses is to use them together. She drew a ring round the plus sign, so that nobody would take it for the usual one: $2\oplus3=6$. To "multiply a glass by $3$" is to use it three times, and this makes the strength $2\cdot2\cdot2=2^3=8$. The members of this world are all positive numbers.

What is half times the glass $2$? Two such halves, used together, must make the glass $2$ again. So it is the glass whose strength times itself is $2$, and that is $\sqrt2$, about $1.41$. Minus one times the glass $2$ must undo the glass $2$, so it is the glass $\tfrac12$. At school both are written as powers, $2^{1/2}=\sqrt2$ and $2^{-1}=\tfrac12$. In this world, $a$ times the glass $x$ is always the glass $x^a$.

Where is the zero? The number $0$ is not even in the drawer. But law 4 does not ask for the number $0$. It asks for a member that changes nobody, and that is the glass with strength $1$: a plain piece of window glass. The opposite of the glass $2$ is the glass $\tfrac12$, because $2\cdot\tfrac12=1$.

| | Changes of temperature | Glasses |
|---|---|---|
| Adding | $(2,-1,0)+(1,3,-2)=(3,2,-2)$ | $2\oplus3=2\cdot3=6$ |
| The zero | $(0,0,0)$ | $1$ |
| An opposite | of $(2,-1,0)$: $(-2,1,0)$ | of $2$: $\tfrac12$ |
| Three times | $(2,-1,0)$ gives $(6,-3,0)$ | $2$ gives $2^3=8$ |
| Law 7 says | $a(b\mathbf v)=(ab)\mathbf v$ | $(x^b)^a=x^{ab}$ |
| Law 10 says | $(a+b)\mathbf v=a\mathbf v+b\mathbf v$ | $x^{a+b}=x^a\cdot x^b$ |

All ten laws hold. In the world of glasses they are the rules for powers that one learns at school. So "zero" is the name of a job, and in each world it is done by the member that changes nobody.

![Figure 6. The world of the glasses. A step to the right makes things twice as large, and the zero of this world is at 1.](figs/06-en.svg)

## What the laws give for nothing

Could a world have two zeros? Suppose that two glasses, $\mathbf 0$ and $\mathbf 0'$, both say that they change nobody. Then use them together. Because $\mathbf 0'$ changes nobody, the result is $\mathbf 0$. Because $\mathbf 0$ changes nobody, the result is $\mathbf 0'$. There is only one result, so the two are the same.

![Figure 7. Two members both claim to be the zero. Their sum has to be each of them, so they are one.](figs/07-en.svg)

Nothing in this argument is about glass. It uses laws 2 and 4 and nothing more, so it is true in each world that keeps the laws. Other facts come in the same way.

- **Zero times anything is the zero.** By law 10, $0\mathbf v=(0+0)\mathbf v=0\mathbf v+0\mathbf v$. Now add the opposite of $0\mathbf v$ on both sides. Law 5 says that there is one, and laws 3 and 4 clear up what is left: $\mathbf 0=0\mathbf v$. Law 9 gives $a\mathbf 0=\mathbf 0$ in the same way, from $a\mathbf 0=a(\mathbf 0+\mathbf 0)=a\mathbf 0+a\mathbf 0$.
- **Minus one times a vector is its opposite.** By laws 8 and 10, $\mathbf v+(-1)\mathbf v=(1+(-1))\mathbf v=0\mathbf v=\mathbf 0$.
- **Nobody has two opposites.** If $\mathbf w$ and $\mathbf w'$ both undo $\mathbf v$, look at $\mathbf w+\mathbf v+\mathbf w'$. Begin on the left and it is $\mathbf w'$. Begin on the right and it is $\mathbf w$. So the two are the same.

This is why it is worth the trouble to have laws. Somebody proves a thing once, from the laws, and it is true for arrows, for temperatures, for glasses, and for worlds that nobody has thought of yet. The methods in the rest of this book are of that kind.

Now the table can be cleared. The arrows on the map are vectors, and so are the changes in the notebook. The page of algebra passes too, because $1+2x$ and $3-x$ have a sum, $4+x$, and multiples, and tale 4.2 checks the laws for it. Even the magnifying glass passes, although it was only there to hold the papers down. The box of paints does not. Red and blue make purple, but no paint, added to the purple, brings the empty plate back. Paint has no opposite, and law 5 fails.

## The road so far

![Figure 8. From five things on a table to laws that hold for all of them.](figs/08-en.svg)

The professor hung the constitution on the library door, and under it Alice pinned a notice for visitors who do not like long lists:

::: {.verse}
**Notice on the Door**

| You need not have a tip or tail,
| Nor weigh an ounce on any scale.
| But two of you must make a third
| Who lives here too. We want your word.
| And stretched by any number, you
| Must still be found a member too.
| There must be one whom we can add
| And still have only what we had.
| And each must have a twin, whose trade
| Is to unmake what it has made.
| One times yourself is you, no more.
| Five other laws hang on this door.
| If you will keep them, every one,
| Come in, with any shape or none.
:::

One thing was left on the table, and that was the sheet of music. The clock had just tried to be a nightingale, and it had not gone well. It would be useful to be able to add something to a song, or to take something away. But how does one add a song to another song?

## The mathematical secret

> **Definition.** A **real vector space** is a set $V$ with a sum $\mathbf u+\mathbf v\in V$ for all $\mathbf u,\mathbf v\in V$ and a multiple $a\mathbf v\in V$ for all $a\in\mathbb R$, $\mathbf v\in V$, such that for all $\mathbf u,\mathbf v,\mathbf w\in V$ and all $a,b\in\mathbb R$:
>
> $\mathbf u+\mathbf v=\mathbf v+\mathbf u$, $\quad(\mathbf u+\mathbf v)+\mathbf w=\mathbf u+(\mathbf v+\mathbf w)$, $\quad a(b\mathbf v)=(ab)\mathbf v$, $\quad1\mathbf v=\mathbf v$, $\quad a(\mathbf u+\mathbf v)=a\mathbf u+a\mathbf v$, $\quad(a+b)\mathbf v=a\mathbf v+b\mathbf v$,
>
> there is a $\mathbf 0\in V$ with $\mathbf v+\mathbf 0=\mathbf v$ for all $\mathbf v\in V$, and for each $\mathbf v\in V$ there is a $-\mathbf v\in V$ with $\mathbf v+(-\mathbf v)=\mathbf 0$.
>
> **Theorem.** In each vector space the zero is unique, each vector has only one opposite, $0\mathbf v=\mathbf 0$, $a\mathbf 0=\mathbf 0$ and $(-1)\mathbf v=-\mathbf v$.

How to read the signs: $\mathbb R$ is the set of all real numbers, and $\in$ means "is a member of", so $\mathbf v\in V$ says that $\mathbf v$ lives in $V$. Many books count eight laws and put laws 1 and 6 into the first sentence, as it is done here. The laws are the same.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Vector space | The list of laws on the library door | Say what vectors are without a drawing |
| Laws 1 and 6 | A sum stays on its shelf | Know that no result leaves the world |
| Law 8 | $(3,2)$ goes in and comes out whole | Stop a multiplication that forgets |
| The zero | A plain window glass | Know who changes nobody |
| The opposite | The glass $\tfrac12$ behind the glass $2$ | Take back what was added |
| A proof from the laws | One argument for all worlds | Do the work once |

## Think about it

1. Can a world have only one member?
2. Oliver improves his method. Now he writes $0$ for both numbers, whatever he multiplies: $5\cdot(3,2)=(0,0)$. Which laws are broken this time?
3. In some world there is a vector $\mathbf v$ with $5\mathbf v=\mathbf 0$. Can $\mathbf v$ be anything other than the zero?

::: {.answers}
**Answers.** 1. Yes, if that member is the zero. Then $\mathbf 0+\mathbf 0=\mathbf 0$ and $a\mathbf 0=\mathbf 0$, so nothing leads out, and each law says only that $\mathbf 0=\mathbf 0$. The empty collection is not a world, because law 4 asks for a member. 2. Only law 8 again. In the laws 7, 9 and 10 both sides are $(0,0)$, and only $1\cdot(3,2)=(3,2)$ goes wrong. 3. No. Multiply by $\tfrac15$. On the right, $\tfrac15\mathbf 0=\mathbf 0$. On the left, laws 7 and 8 give $\tfrac15(5\mathbf v)=1\mathbf v=\mathbf v$. So $\mathbf v=\mathbf 0$.
:::

## History notes

**A book ahead of its readers.** In 1888 Giuseppe Peano, who taught in Turin, published a book with laws for what he called a linear system. He did not say what its members are. He wrote only "objects", and he named earlier ideas that had led him there, among them those of Hermann Grassmann from 1844. The laws are nearly the ones on the library door, and one of them is $1a=a$, the law that Oliver struck out. For many years the book had little influence. In 1920 the doctoral thesis of Stefan Banach again built such spaces from laws. Peano also counted functions among his objects, and a function has no more of a point at the end than a song has.

*Source: "Abstract linear spaces" and "Giuseppe Peano", MacTutor History of Mathematics Archive.*
