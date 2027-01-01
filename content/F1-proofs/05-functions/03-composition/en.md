---
title: First the Coat, Then the Number
form: 2
quote: "I did both things that I was told. I do not see why the order should be my business."
by: "Alice, with a wet sleeve"
---

"Your number, please!" said Oliver to the first guest on Wednesday, before anybody had touched the guest's coat. He had seen that the attendants of all great cloakrooms say this, and he wished to say it too.

The guest looked at his coat, then at Oliver, and asked what number that might be. It was a fair question. A guest has no number. He has a coat, the coat gets a hook, and the hook has a number. Whoever wants the number must first go by way of the coat.

Loxenn, the keeper of the cloakroom, said nothing. He took the coat, hung it up, and wrote "5" on a slip of paper. Then he looked out of the window. It had begun to rain, and in one hour a hundred and twenty people would come in with a coat **and** an umbrella each.

Two steps, one after the other: that sounds like something which cannot go wrong. But does it matter which one is the first?

## Two rules make one rule

There were three early guests: a doctor, a baker and a painter. A first list, call it $f$, said which coat belongs to which guest. A second list, call it $g$, said on which hook each coat hangs. Alice held the two lists side by side.

![Figure 1. First f, from the guests to the coats, then g, from the coats to the hooks. The long arrow below does both at once.](figs/01-en.svg)

| Guest | Coat, by the rule $f$ | Hook, by the rule $g$ |
|---|---|---|
| doctor | black | 5 |
| baker | green | 2 |
| painter | striped | 4 |

If one covers the middle column with a hand, there is still a list. It leads from each guest directly to a number, and it gives exactly one number, because $f$ gives exactly one coat and $g$ gives this coat exactly one hook. So two functions, one after the other, make a new function. It is called the **composition** of the two.

For this the middle must fit. Each coat that $f$ hands over must be a coat which $g$ knows. If the painter had come in a tent, the first list would have said "tent", and the second list would have looked the other way.

And here only one order has a sense at all. Nobody can obey "first the hook, then the coat". The second list knows coats and no guests, so it cannot be asked first, as Oliver had found out.

## The rule for the long rail

For the crowd there was the long rail, with 240 hooks for 120 tickets. The hooks belong together in pairs. Hooks 1 and 2 are for ticket 1, hooks 3 and 4 are for ticket 2, and so on. In each pair the coat hangs on the first hook and the umbrella on the second, so that the water runs down beside the coat.

![Figure 2. The first pairs of the long rail. Ticket n has the coat on the hook before 2n and the umbrella on hook 2n.](figs/02-en.svg)

"Umbrella: double the number," said Loxenn. "Coat: double it, then take one away." Ticket 3 has its umbrella on hook 6, and its coat one hook before that, on hook 5. Oliver took the umbrellas and Alice took the coats.

Alice had good reasons to hurry. She thought that she could take the one away at the beginning, while the number was still small, and double afterwards. The same two steps, she thought, and less to carry in the head.

| Ticket | Double, then take one away | Take one away, then double | Umbrella |
|---:|---:|---:|---:|
| 1 | $2-1=1$ | $0\cdot2=0$ | 2 |
| 2 | $4-1=3$ | $1\cdot2=2$ | 4 |
| 3 | $6-1=5$ | $2\cdot2=4$ | 6 |
| 4 | $8-1=7$ | $3\cdot2=6$ | 8 |

The coat of ticket 3 came to hook 4. There the umbrella of ticket 2 was hanging already, and it let its water run into the left pocket. The coat of ticket 4 came to hook 6, to the umbrella of ticket 3. So it went on along the rail: from ticket 2 on, each coat shared a hook with the wet umbrella of the ticket before. And with the coat of ticket 1 Alice walked up and down in front of the rail, for she was looking for hook 0. To the left of hook 1 there was a wall.

![Figure 3. The wrong order. The coats of tickets 2, 3 and 4 share a hook with the umbrella of the ticket before, and for the coat of ticket 1 there is no hook.](figs/03-en.svg)

::: {.verse}
**Hook Number Nought**

| "Now double it, then take one off,"
| was what the old man said.
| But Alice took one off at first
| and doubled that instead.
|
| Umbrella one dripped on coat two,
| and two dripped on coat three.
| And coat one looked for number nought,
| a hook that could not be.
:::

Oliver did not laugh, since it was not his sleeve. He wrote the two ways down for a ticket $n$ and found the place where they part. If one doubles first, one gets $2n$, and then one is taken away: $2n-1$. If one takes the one away first, one gets $n-1$, and then the whole of this is doubled, the missing one too. Now two are missing: $2(n-1)=2n-2$. So Alice was always one hook too far to the left, for each ticket, and she had not made a single mistake in her sums.

## The cat makes it clear

While they hung the coats up again, the cat Euclid went for a walk. In front of the door was a puddle, and on a chair lay a velvet cape. He lay down on the cape, slept a little, and then walked through the puddle. The cape stayed dry. A little later he did it the other way round: he walked through the puddle, and then he lay down on the cape.

![Figure 4. Two steps in two orders. Cape, then puddle: the cape is dry. Puddle, then cape: the cape is wet.](figs/04-en.svg)

He had done the same two things both times, and one could see from the cape in which order. One counterexample is enough, so the sentence "the order never matters" is false.

For some pairs it does not matter. "Add 2" and "add 3" can change places, because both orders add 5. With another pair one has to look again.

In a shop the order can cost money. A thing costs 100 coins, and one has a discount of 20 percent and a voucher for 10 coins.

| Order | First step | Second step |
|---|---|---|
| discount, then voucher | $100-20=80$ | $80-10=70$ |
| voucher, then discount | $100-10=90$ | $90-18=72$ |

In the second order the discount is only 20 percent of 90, and this is 18. Both bills are correct, each for its own rule. Whoever writes a program or a contract must say which step is the first.

There is a sign for "one after the other", a small ring. If $f$ comes first and $g$ second, one writes $g\circ f$ and reads "g after f". The first step stands on the right, and that looks as if somebody had put it the wrong way round. But look at the two lists of the evening. The hook of the doctor is $g(f(\text{doctor}))=g(\text{black})=5$. The rule $f$ stands closest to the doctor, so it is asked first and hands its answer to $g$. One reads such a line from the inside to the outside.

For the long rail let $d$ be the rule "double" and $s$ the rule "take one away". Then Loxenn's rule is $s\circ d$, and for ticket 3 it gives $s(d(3))=s(6)=5$. Alice had used $d\circ s$.

## Three steps and one that does nothing

Professor Abel came in out of the rain, held out ticket 3, and saw the lists. From him to his ticket was one step, "double" was the second, and "take one away" was the third. He wanted to know whether they would join the first two steps or the last two.

Alice joined the first two into one rule. It led from the professor to 6 at once, and then from 6 to 5. Oliver joined the last two. He went from the professor to 3, and then from 3 to 5 at once. Both came to hook 5, for the road was the same, with the same three steps in the same order. Brackets only say which two steps are joined first. So one may leave them out and write $s\circ d\circ p$, where $p$ is the first step.

There is also a step that does nothing. In summer, when the opera is closed, the rule of the cloakroom is "each thing stays where it is". This is the **identity**. It is for functions what adding 0 is for numbers. One needs it to say that a thing came back unchanged: a guest hands in his coat and gets the same coat again, so the two steps together are the identity.

## The way back

Which guests have coats on hooks 5, 6 or 7? Walk back, and undo the last step first. Before one was taken away, the numbers were 6, 7 or 8. Before they were doubled, they were 3 or 4, and for 7 there is nothing, because no ticket number doubled gives 7.

![Figure 5. The way back from the hooks 5, 6 and 7 to the tickets 3 and 4. The last step is undone first.](figs/05-en.svg)

## The road so far

![Figure 6. From two lists to one rule, and what the order does.](figs/06-en.svg)

::: {.verse}
**The Puddle and the Cape**

| The cape at first, the puddle next:
| the velvet cape stays dry.
| The puddle first, and then the cape:
| the paw prints tell you why.
|
| The rule that stands beside the n
| is always first to go.
| You may put brackets where you like.
| The order matters, though.
:::

At ten o'clock all coats hung on the right hooks, and those that had been wet were nearly dry. Oliver walked along the rail and looked for a hook with two coats, but he found none. Was that luck on this evening? Or can one know, before anybody comes, that two tickets never get the same hook?

## The mathematical secret

The line $f:A\to B$ says that $f$ sends each element of $A$ to one element of $B$. The set $f^{-1}(T)$ is the preimage of $T$: all elements that $f$ sends into $T$.

> **Composition.** Let $f:A\to B$ and $g:B\to C$ be functions. The composition $g\circ f:A\to C$ is the function with $(g\circ f)(a)=g(f(a))$ for each $a\in A$. First $f$ is used, then $g$.
>
> **Order.** In general $g\circ f$ and $f\circ g$ are different functions, and often only one of them exists. One counterexample shows it: for $d(n)=2n$ and $s(n)=n-1$ on the whole numbers, $(s\circ d)(1)=1$ and $(d\circ s)(1)=0$.
>
> **Brackets.** For $f:A\to B$, $g:B\to C$ and $h:C\to D$ we have $h\circ(g\circ f)=(h\circ g)\circ f$. Proof: at each $a\in A$ both sides have the value $h(g(f(a)))$, and two functions with the same domain, the same codomain and the same values are equal.
>
> **Identity.** The identity of $A$ is the function $\mathrm{id}_A:A\to A$ with $\mathrm{id}_A(a)=a$. For $f:A\to B$ we have $f\circ\mathrm{id}_A=f=\mathrm{id}_B\circ f$.
>
> **Preimages go backwards.** For $T\subseteq C$ we have $(g\circ f)^{-1}(T)=f^{-1}(g^{-1}(T))$.

The last line is the walk back from hooks 5, 6 and 7. The last step was $s$, so it is asked first: $s^{-1}(\{5,6,7\})=\{6,7,8\}$. Then $d$ is asked: $d^{-1}(\{6,7,8\})=\{3,4\}$. These are the two tickets.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Composition $g\circ f$ | Guest, coat, hook, with a hand over the coat | To make one rule from two |
| The middle must fit | The painter in a tent | To see if two rules can be joined |
| Order | A wet cat on a velvet cape | To ask which step is the first |
| Brackets do not matter | From the professor to 5, in two ways | To split a long rule where it is convenient |
| Identity | The cloakroom in summer | To say "nothing has changed" |

## Think about it

1. The rule $t$ multiplies by 3 and the rule $u$ adds 2. Calculate $(u\circ t)(1)$ and $(t\circ u)(1)$. Is there a number for which both orders give the same?
2. A function sends each child to its mother, and another one sends each person to the year of birth. In which order can one join them, and what does the result tell?
3. Break the rule $x\mapsto\sqrt{x^2+1}$ into three steps and put them in order. Which step is undone first if one walks back?

::: {.answers}
**Answers.** 1. $(u\circ t)(1)=3+2=5$ and $(t\circ u)(1)=3\cdot3=9$. No. In the first order one gets $3x+2$, in the second $3(x+2)=3x+6$, and this is always 4 more. 2. First the mother, then the year: the result is the year in which the mother of the child was born. The other order has no sense, since a year has no mother. 3. First square, then add 1, then take the square root. If one walks back, the square root is undone first, because it was the last step.
:::

## History notes

**Programs like garden hoses.** On 11 October 1964 Doug McIlroy of Bell Laboratories wrote a memo about computer programs. "We should have some ways of connecting programs like garden hose," it says, so that one can screw in another segment when it becomes necessary to treat the data in another way. Dennis Ritchie later kept the page on the wall of his office, held by a magnet. The idea came to life in the system Unix as the "pipe": the result of one program flows directly into the next one. A line with three programs and two pipes is a composition, and there too the segments must fit and the order matters.

*Source: D. M. Ritchie, "Prophetic Petroglyphs", Bell Labs, with a picture of the page of 1964.*

**An arrow from about 1940.** The notation $f(x)$ was used by Euler as early as 1734. The arrow in $f:A\to B$ is about two hundred years younger. Saunders Mac Lane wrote in 1971 that it appeared in topology in about 1940, probably first in papers or lectures of Witold Hurewicz. It soon took the place of an occasional notation, $f(X)\subset Y$. Mac Lane remarked that a notation, the arrow, had led to a concept, the category, a theory in which composition is the main thing. With arrows one can see at once if the middle fits: the tip of the first must stand where the second begins.

*Source: J. Miller, "Earliest Uses of Function Symbols", MacTutor History of Mathematics, which quotes S. Mac Lane, "Categories for the Working Mathematician", 1971.*
