---
title: The First Mark Not Too Small
form: 2
quote: "Lost on this ferry: one sock. Also one sock. Also one sock."
by: "Board of lost things, first landing"
---

Fenoth, the ferrywoman, has never lost a passenger, but she has lost a great many socks. To be exact, it is the passengers who lose them, and always one at a time. In all the years nobody has come back for a single one. The baskets were full, the ferry house smelled, and on washing day Fenoth pegged the whole collection on the rope, one sock to each mark, because the rope has a mark for each fraction and so there was room.

Being a tidy person, she sorted them by colour. A mark before the gate got a red sock, and a mark behind the gate got a blue one. She hung them only from the start on, for behind the start the rope runs into the house, and the house smelled enough. For the marks from $0$ on there is a quick test: the mark $q$ is before the gate if its square is less than $2$, and behind it if its square is more. The gate itself got none, for no fraction has the square $2$, and there is no mark there to put a peg on.

Oliver had come to repair exactly this. He had the order form of the rope makers in his hand. "One further mark," it said, "to be set at the following place", and then came a small box, just large enough for a fraction. Oliver wrote $7/5$ and crossed it out. He wrote $41/29$ and crossed it out. How do you order a mark for a place that has no name?

## A place that nobody passes

Alice looked along the rope, where the red socks and the blue socks were flapping, and said that perhaps one need not name the place. One could describe it. The reds have an end, even if no red sock hangs there.

She began with a shorter washing line, so as to see the idea before the wind got into it. On it hung socks at $0$, $1/2$, $2/3$, $3/4$, $4/5$ and so on, one at $1-\frac1n$ for each whole number $n$ from $1$.

![Figure 1. The short line. The socks hang at 0, 1/2, 2/3, 3/4 and so on, and none of them passes 1.](figs/01-en.svg)

If you stand at $2$, no sock is beyond you. At $1.5$ no sock is beyond you either. A place that no member of a set has passed is an **upper bound** of the set. To be an upper bound is not difficult. A hundred is one, and so is the moon, if it hangs on the right side. The art is to be one and to stand as near as possible. Which is the smallest of all these places?

"The last sock," said Oliver at once. In a drawer he would have been right. If the numbers are $3,-1,7,2$, then nobody passes $7$, and $7$ is one of them. But the short line has no last sock. After $3/4$ comes $4/5$, and after each sock comes the next one, always a little farther on. Whichever sock Oliver takes hold of, somebody has passed it.

So the smallest place that nobody passes has no sock. It is $1$. Alice felt sure of it, and Oliver wanted to see it.

## The bet about one step back

"Take a step back from $1$," said Alice, "as small as you like, and I will show you a sock that has passed you."

| Oliver steps back by | He stands at | Alice shows the sock at |
|---:|---:|---:|
| 0.3 | 0.7 | 3/4 = 0.75 |
| 0.1 | 0.9 | 10/11, about 0.909 |
| 0.001 | 0.999 | 1001/1002, about 0.999002 |

She had a method. The sock number $n$ hangs $\frac1n$ before $1$. If Oliver steps back by $0.001$, she needs only a number $n$ with $\frac1n<0.001$, and each $n$ above $1000$ will do. Whatever step he takes, some $n$ is large enough.

![Figure 2. One step back from 1. Oliver stands at 0.7, and all socks from 3/4 on are beyond him.](figs/02-en.svg)

The game has a fixed order: first the step, and then the sock. Oliver, who was losing, proposed to change it. Let Alice show her sock first, and let him step afterwards. She showed $10/11$. He stepped back by $0.05$ to $0.95$, looked round, and there was the sock behind him. Whatever sock she showed, he took a step that was small enough, and so he won each round. In this new order Alice could win only with a sock at $1$ itself, and there is none. That would be a different question, namely whether the set has a largest member.

Now the idea can have its name. The **supremum** of a set, or its **least upper bound**, is the place $s$ with two properties:

1. No member of the set is beyond $s$.
2. However small a step you take back from $s$, some member is beyond you.

The first says that $s$ is far enough out. The second says that it is not a hair too far. A tiny step is usually called $\varepsilon$, which is a Greek e and is read "epsilon", so the second property says: for each $\varepsilon>0$ there is a member larger than $s-\varepsilon$.

Could a set have two such places? Suppose there are two, and one is before the other. Step back from the farther one to the nearer one. By the second property some sock has passed you there. But the nearer one, too, is a place that no sock passes. So there is never more than one, and we may say "the" supremum and write $\sup$. The short line has the supremum $1$, and nobody lives there. If a member does stand at the supremum, it is the largest member and is called the **maximum**.

![Figure 3. Four sets and their upper ends. Only the first one has a largest member.](figs/03-en.svg)

| Set | Upper bounds | Supremum | Maximum |
|---|---|---|---|
| $3,\ -1,\ 7,\ 2$ | $7$ and all above | $7$ | $7$ |
| $0,\ 1/2,\ 2/3,\ 3/4$ and so on | $1$ and all above | $1$ | none |
| $1,\ 2,\ 3$ and so on | none | none | none |
| The empty set | each number | none | none |

The last line made Oliver laugh. If there are no socks at all, nobody has passed you, wherever you stand. So each place is an upper bound, you can step back for ever, and there is no smallest place. An empty washing line has no end of the washing.

## The box on the form

Then they went back to the long rope. The reds are all the marks $q$ from $0$ on with $q^2<2$. There are reds, for example the one at $1$. And nobody passes $2$, because a number above $2$ has a square above $4$. So the reds do have upper bounds. Where is the smallest?

![Figure 4. The red socks and the blue socks near the gate. For each fraction that no red sock passes there is a smaller one that no red sock passes.](figs/04-en.svg)

At no fraction. The reason is a recipe that turns the mark $q$ into the mark $\frac{2q+2}{q+2}$. It leaves a mark on its side of the gate and moves it nearer. So a red mark cannot be the place, for the recipe gives a red mark farther on, and that sock has passed it. Then try the blue ones. No red passes $3/2$. But the recipe turns $3/2$ into $10/7$, which is smaller, and no red passes that one either, and after it comes $17/12$. For each blue mark there is a blue one that is nearer. On a rope with only fractions, the reds have plenty of upper bounds and no least one. That is the hole, said without a gate and without a river.

And so Oliver knew what to put in the box. He wrote it very small, and it went round the corner and up the side:

"At the first place that no red sock has passed."

He was about to lick the envelope when Alice asked about the landings farther down the river. There must be others without a mark, and nobody knew how many. Would they send a form for each? Oliver turned the paper over, thought of all the envelopes he would have to lick, and wrote the best order of his life on the back. The washing meanwhile had turned to other matters:

::: {.verse}
**The Lost Socks**

| One sock was green and one was grey,
| And one had lost its toe,
| And where the second sock might be
| They said they did not know.
|
| So Fenoth pegged them on the rope,
| A sock for every mark,
| And red hung here and blue hung there
| From breakfast until dark.
|
| "And which is last of all the reds?"
| We walked and looked and tried.
| For every red that we called last,
| One farther on replied.
:::

## The twelfth board

This was the order on the back:

"For each set of marks that is not empty and that has an upper bound, please set a mark at the first place that none of them passes."

Professor Abel read it, took off his hat, and asked Fenoth for a small board and a pencil. Twelve nails were in the wall of the ferry house, and eleven boards with the rules for adding, multiplying and ordering had been hanging there for as long as anybody could remember. Now the last nail got its board: each set that is not empty and that has an upper bound has a least one. The new rule is called the **completeness axiom**. A set of numbers that obeys all twelve rules is called the **real numbers**, and its sign is $\mathbb R$.

An **axiom** is a rule that you lay down and do not prove. Could one not have found it among the other eleven, if one had looked harder? No. The fractions obey the eleven, and they do not obey this one. So it says something new. And the other eleven stay on the wall. The new marks, too, must be added, multiplied and put in order like the old ones. How a rope maker does that is his own business for now. We shall look into the workshop at the end of the chapter.

![Figure 5. The rope before and after the order. With fractions alone the reds have no end mark. With the twelfth rule they have one.](figs/05-en.svg)

Look at the two conditions in it, for both are needed. If the set is empty, there is no least upper bound, as we saw. If the set runs on for ever, as $1,2,3$ and so on, there is no upper bound at all, and so there cannot be a least one. In all other cases the rope makers have to deliver.

What about lower ends? The socks at $1,\ 1/2,\ 1/3$ and so on come down towards $0$ and never get there. Here $0$ is the **greatest lower bound**, the **infimum**. It needs no board of its own. Go to the other bank and look at the rope from there: left has become right, $x$ has become $-x$, and the lower end of the set is now an upper end.

![Figure 6. The same socks from this bank and from the other bank. The lower end becomes an upper end.](figs/06-en.svg)

People who build things need this idea, often without its name. How wrong can a pair of scales be, over all the weights that one could put on it? Perhaps there is no worst weight, because for each bad one there is another that is a little worse. The engineer still has a number to print on the label: the smallest one that no error passes.

## The road so far

![Figure 7. From a box that was too small to the twelfth rule.](figs/07-en.svg)

The new rope came on Thursday, in a crate. One could not see the difference, and Oliver complained about this. So Fenoth unrolled it along the bank, beside the washing, and let him set the iron tooth on it at the first place that no red sock had passed. The tooth dropped, and it bit.

"A mark," said Fenoth. "But is it the gate? I hang no passenger on a maybe." Nobody could tell her. The order had asked for the end of the red socks, and not for a number whose square is $2$. So the old rope stayed over the river, and the new one went back into its crate. In the evening the wind was very low, and the place itself seemed to be saying:

::: {.verse}
**The Place Called Least**

| No sock has ever passed my post,
| And that is half my claim.
| For any post that's far enough
| Could truly say the same.
|
| But take one little step from me
| Back to the crowded side,
| And some red sock has passed you there
| And flaps at you with pride.
|
| I need not be a member there,
| No sock need hang from me.
| I am the first that's not too small,
| And that's enough for me.
:::

Whether this place is the one whose square is $2$ has still to be checked, and that is a piece of work of its own. But Alice was worried by something else. A rope with so many new marks might have places that are out of all reach. If the cat walks along it with steps that are all the same, and if the steps are very short, does he get past each mark in the end? Or can a place be so far away that no number of steps will do?

## The mathematical secret

> Let $S$ be a set of numbers in an ordered field.
>
> **Upper bound.** $b$ is an upper bound of $S$ if $x\le b$ for each $x$ in $S$. If there is one, $S$ is **bounded above**.
>
> **Supremum.** $s=\sup S$ is the least upper bound: it is an upper bound, and $s\le b$ for each upper bound $b$. This is the same as: $x\le s$ for all $x$ in $S$, and for each $\varepsilon>0$ there is an $x$ in $S$ with $x>s-\varepsilon$. There is at most one.
>
> **Maximum.** If $\sup S$ belongs to $S$, it is $\max S$.
>
> **Lower ends.** The infimum $\inf S$ is the greatest lower bound, and $\inf S=-\sup(-S)$, where $-S$ is the set of all $-x$ with $x$ in $S$.
>
> **Completeness axiom.** Each set that is not empty and is bounded above has a supremum. An ordered field with this property is called **complete**. The **real numbers** $\mathbb R$ are a complete ordered field.
>
> $\mathbb Q$ is not complete: the set of the rational $q>0$ with $q^2<2$ is not empty, is bounded above, and has no supremum in $\mathbb Q$.

How to read the signs: $x\le b$ allows $x=b$, so an upper bound may be a member of the set. Why are the two descriptions of $s$ the same? A number below $s$ can be written as $s-\varepsilon$. To say that some member is beyond it is to say that it is not an upper bound. So "each smaller number fails" and "$s$ is the smallest that does not fail" are one statement.

You may ask where a complete ordered field is to be had. For the moment it is only ordered and not yet built, like the crate before Thursday. In particular one must say how its new members are added and multiplied. It can be built out of the fractions, and there is only one, up to the names of its members.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Upper bound | A place that no sock has passed | Say that something stays within limits |
| Supremum | The first place that is not too small | An end, even if no last member is there |
| The bet | First the step back, then the sock | Test whether a bound is the least one |
| Completeness axiom | The board on the twelfth nail | No holes in the rope |
| Infimum | The same rope from the other bank | Lower ends without a new rule |

## Think about it

1. Which numbers are the supremum and the maximum of the set of all $x$ with $x<5$? And what about its infimum?
2. Alice bets that $2$ is the supremum of the short line $0,1/2,2/3$ and so on. Which of the two properties holds, and with which step back does Oliver win?
3. The set $S$ has the supremum $4$. You add $10$ to each member. What is the supremum now? And if you multiply each member by $-1$, which end do you know?

::: {.answers}
**Answers.** 1. The supremum is $5$, and there is no maximum, because $5$ itself does not belong to the set, and for each member there is a larger one. There is no infimum, because the set has no lower bound. 2. The first property holds: no sock passes $2$. The second one fails. Oliver steps back by $0.5$ to $1.5$, and no sock is beyond him. 3. The supremum is $14$. After the multiplication you know the lower end: the infimum is $-4$.
:::

## History notes

**An end that had to be proved.** In 1817 Bernard Bolzano, a priest and professor in Prague, published a paper with the title "Pure analytic proof". He wanted to free calculus from quantities that are said to be infinitely small, and he showed there that a bounded sequence whose members close in on each other has a least upper bound. This was more than fifty years before anybody published a way to build the real numbers. It did not make him famous. In December 1819 he was suspended from his post under pressure from the government, was put under house arrest, and was not allowed to publish. His ideas became well known only after his death.

*Source: J. J. O'Connor and E. F. Robertson, "Bernard Placidus Johann Nepomuk Bolzano" and "The real numbers: Stevin to Hilbert", MacTutor History of Mathematics Archive.*
