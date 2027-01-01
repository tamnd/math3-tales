---
title: No Hook Shared, No Hook Empty
form: 2
quote: "Fifty years, and nobody has ever counted me."
by: "The old attendant, about his coat"
---

Loxenn had two wishes, and he used one breath for both. "No two coats on one hook and no hook without a coat," he said on Thursday morning, screwed one more hook to the end of the short rail, and went to polish the numbers. On Sunday, after fifty years, he would stop, and somebody had to write such things down.

Alice wrote them down in two lines. Oliver took the pencil and joined the lines with a bracket. It was one wish, he said, and the old man had only said it twice, as old men do. If each coat has a hook of its own, then the coats fill the rail, and that is that.

It sounds sensible. Are the two wishes one wish?

## Four evenings on paper

One finds this out best with few coats. Alice drew four small evenings. In each of them each coat gets exactly one hook, so in each of them there is a function from the coats to the hooks, as in section 5.1.

![Figure 1. Four evenings. In the first no hook is shared, in the second no hook is empty, in the third both are true, and in the fourth neither.](figs/01-en.svg)

| Evening | Coats and hooks | Is a hook shared? | Is a hook empty? |
|---|---|---|---|
| first | 3 coats, 4 hooks | no | yes, hook 3 |
| second | 4 coats, 3 hooks | yes, hook 2 | no |
| third | 3 coats, 3 hooks | no | no |
| fourth | 3 coats, 3 hooks | yes, hook 3 | yes, hook 2 |

All four cases occur. So there are two wishes, and each needs a name. A function is called **injective** if no hook is shared, that is, if different coats have different hooks. It is called **surjective** if no hook is empty, that is, if each hook gets at least one coat. If both are true, it is **bijective**, and then each hook has exactly one coat.

Oliver rubbed out his bracket. He had seen only the third evening in his head, because it is the tidiest.

## How to be sure of 120 tickets

With three hooks one simply looks. For the long rail one has to know it before anybody comes. There the coat of ticket $n$ hangs on hook $2n-1$: one doubles the number and takes one away. Do two tickets ever get the same hook?

Oliver tried the tickets 1 to 10 and got ten different odd numbers. That is a good sign, but it says nothing about ticket 87. He wanted to compare all pairs of different tickets, and for 120 tickets there are more than seven thousand of them.

So Alice turned the sentence round. Think of passports. "Different passports have different numbers," says the office. "The same number, so the same passport," says the man at the border. Only one thing could make the first sentence false, two different passports with one number, and exactly the same thing would make the second one false. So the two sentences are true together or false together. For the coats this gives: "if the hooks are the same, then the coats are the same". Such a sentence begins with an equation, and from an equation one can calculate. Take two names, $a$ and $b$, for tickets that lead to the same hook. Then

$$2a-1=2b-1,$$

so $2a=2b$, so $a=b$. The two names were two names for one ticket. Nothing was used about 87 or 120, and so all pairs are done at once.

![Figure 2. Two names lead to one hook. The proof shows that both are names of the same ticket.](figs/02-en.svg)

To refute it is easier. One single pair of coats on one hook is enough.

The other wish has another form of proof. Somebody points to a hook, to any hook at all, and one must name something that hangs there. With the coats alone this fails at hook 2, since all coat hooks are odd. One empty hook is enough to refute it. But count the umbrellas too. For an odd hook $h$ the answer is the coat of ticket $\frac{h+1}{2}$. For an even hook $h$ it is the umbrella of ticket $\frac h2$. For each hook from 1 to 240 this gives a ticket from 1 to 120, so on a rainy evening with all tickets in use no hook is empty.

## The seventh coat

At half past six the first guests came, six of them, and each gave one coat to Alice. She hung them on the short rail, which had seven hooks since the morning. Then she went to fetch the pencil. When she came back, Oliver was standing in front of the rail and looked happy. No hook was shared. No hook was empty. Both wishes of the old man had come true, before the overture and without any trouble.

Alice looked at her list. Six names. She looked at the rail. Seven hooks.

![Figure 3. The short rail on Thursday. Six coats have a ticket, and one has none.](figs/03-en.svg)

If no hook is shared, there are at least as many hooks as coats, for each coat takes one hook away from the others. If no hook is empty, there are at least as many coats as hooks. If both are true, the numbers are equal. "Seven hooks, so seven coats," said Oliver slowly, "and six guests. Then one coat came without a person in it."

They felt the sleeves, one after the other, and found a coat that nobody had brought. It was dark red and had a hole in the left pocket. It was Loxenn's own. He had come out of the back room and was looking at the floor. With one empty hook, he said at last, a rail looks like a mouth with a missing tooth. And so for fifty years, whenever just one hook was left over, he had hung his own coat there.

::: {.verse}
**The Seventh Coat**

| Six guests came in and gave to us
| six coats to hang with care.
| Of seven hooks upon the rail
| not one of them was bare.
|
| So who had brought the seventh coat?
| No ticket bore its name.
| The keeper, who dislikes a gap,
| had filled it when he came.
:::

It was his second wish, and when one coat was missing, he had made it come true himself.

## When counting decides, and when it does not

The counting can also be used before anything is hung up. If eight people come to a rail with seven hooks, somebody will have to share. No skill helps, and one does not know who it will be. This is called the **drawer principle**: more things than drawers, so one drawer gets at least two things.

| Things | Drawers | What is certain |
|---|---|---|
| 8 coats | 7 hooks | two coats share a hook |
| 13 people | 12 months | two of them have their birthday in the same month |
| 367 people | 366 days of the longest year | two of them have the same birthday |

If there are as many coats as hooks, say seven and seven, the two wishes hang together. If two coats share a hook, only five coats are left for the other six hooks, so one hook stays empty. And if one hook is empty, seven coats hang on at most six hooks, so somebody shares. Either both wishes come true or both fail. Perhaps Oliver had meant this. But it needs two conditions, equal numbers and an end of the rail. Think of a rail without an end, with hooks 1, 2, 3 and so on, and a coat on each. Now each coat moves one hook to the right. No hook is shared, and yet hook 1 is empty.

![Figure 4. A rail without an end. The coats move from n to n + 1, no hook is shared, and hook 1 becomes empty.](figs/04-en.svg)

## One rule and four answers

Is the rule $x\mapsto x^2$ injective? Professor Abel, who had come early and had been listed as guest number four, asked this. The honest answer is a question: from where to where?

![Figure 5. On the left from all numbers to all numbers. The line at height 1 meets the curve twice, a shared hook, and the line at height −1 meets it nowhere, an empty hook. On the right from 0 upwards to 0 upwards. Each line meets the curve once.](figs/05-en.svg)

| From | To | No hook shared? | No hook empty? |
|---|---|---|---|
| all real numbers | all real numbers | no: $-1$ and $1$ both go to 1 | no: nothing goes to $-1$ |
| numbers from 0 upwards | all real numbers | yes | no: nothing goes to $-1$ |
| all real numbers | numbers from 0 upwards | no | yes |
| numbers from 0 upwards | numbers from 0 upwards | yes | yes |

From 0 upwards a greater number has a greater square, so no two of them share one. And each number $b$ from 0 upwards is the square of $\sqrt b$. (That such a root always exists is a fact about the real numbers, which we only borrow here.) The rule was the same four times, and the answers were not. So a function always carries its domain and its codomain with it.

Two rules can also follow each other, as in section 5.3. If different guests give different coats, and different coats get different hooks, then different guests get different hooks. With the other wish it is the same: if each hook has a coat, and each coat has a guest, then each hook has a guest.

Whoever sells seats on a train makes the same two wishes. He must promise the first, since nobody wants to sit on a stranger. The second he can only hope for.

## The road so far

![Figure 6. Two wishes, and how each of them is shown and refuted.](figs/06-en.svg)

::: {.verse}
**Two Wishes**

| If two names lead to just one hook,
| they name one coat, not two.
| Point out a hook, whichever one,
| I name a coat for you.
|
| The first wish fears a crowded hook,
| the second fears a gap.
| You may have both, or one, or none.
| To mix them is a trap.
:::

Loxenn's coat stayed where it was, and Alice gave it a line of its own on the list. Behind the wall the orchestra began to play. In three hours the doors would open, and then nobody would come with a coat and ask for a number. They would come with a number and ask for a coat. Can one go from the hook back to the guest?

## The mathematical secret

The sign $a'$ is read "a prime". It is only a second name, and it may turn out to belong to the same element. The strokes in $|A|$ mean the number of elements of $A$. As in section 5.3, $g\circ f$ means: first $f$, then $g$.

> **Injective.** A function $f:A\to B$ is injective if for all $a,a'\in A$: if $f(a)=f(a')$, then $a=a'$. To prove it, start with $f(a)=f(a')$ and arrive at $a=a'$. To refute it, give two different elements with the same value.
>
> **Surjective.** The function $f$ is surjective if for each $b\in B$ there is an $a\in A$ with $f(a)=b$. To prove it, take any $b$ and give such an $a$. To refute it, give one $b$ that is no value.
>
> **Bijective.** The function $f$ is bijective if it is injective and surjective: for each $b\in B$ there is exactly one $a\in A$ with $f(a)=b$.
>
> **Counting.** Let $A$ and $B$ be finite. If $f$ is injective, then $|A|\le|B|$. If $f$ is surjective, then $|A|\ge|B|$. So if $|A|>|B|$, then no function from $A$ to $B$ is injective. This is the drawer principle.
>
> **Two in a row.** Let $f:A\to B$ and $g:B\to C$. If both are injective, so is $g\circ f$: from $g(f(a))=g(f(a'))$ follows $f(a)=f(a')$, and from this $a=a'$. If both are surjective, so is $g\circ f$: for $c\in C$ there is a $b$ with $g(b)=c$, and for this $b$ there is an $a$ with $f(a)=b$.


## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Injective | No hook shared | To know that a number belongs to one coat only |
| "Same hook, so same coat" | Two names that lead to one hook | To prove it with an equation |
| Surjective | No hook empty, no missing tooth | To know that each place is reached |
| Bijective | Exactly one coat on each hook | To pair the things of two sets |
| Drawer principle | Eight coats and seven hooks | To be certain of a pair without finding it |

## Think about it

1. Show that $f(x)=3x+2$, from the real numbers to the real numbers, is bijective.
2. Take the whole numbers from 0 upwards, and the rule that halves an even number, and halves an odd number after taking one away. So 4 and 5 both go to 2. Is the rule injective? Is it surjective?
3. The five fingers of a hand lie on an accordion that has only four buttons. Each finger touches one button. What is certain, and what is not?

::: {.answers}
**Answers.** 1. No value is shared: from $3x+2=3y+2$ follows $3x=3y$ and then $x=y$. None is missed: for a real number $b$ take $x=\frac{b-2}{3}$, and then $3x+2=(b-2)+2=b$. 2. It is not injective, for 4 and 5 have the same value. It is surjective, for each $m$ is the value of $2m$. 3. It is certain that two fingers touch the same button. It is not certain which two, and also not that each button is touched: all five fingers may be on one button.
:::

## History notes

**Three words from a French book.** The words injection, surjection and bijection stand together on page 80 of a book about sets from 1954. Its author was Nicolas Bourbaki, and this was the name of a whole group of mathematicians, most of them French. In English people said "one-to-one" and "onto". In 1959 the logician Robin Gandy wrote in a review that standard words for these were badly needed, and asked whether the three from the French book would prove acceptable. They did, though the older expressions are still in use. But "one-to-one" has a weakness: some people mean injective by it, and others mean bijective. The new words name the two wishes one by one.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", entries "injection" and "onto", MacTutor.*

**Drawers and pigeonholes.** The idea that more things than places must lead to a crowd is often connected with Peter Gustav Lejeune Dirichlet, and the year 1834. In German it is called "Schubfachprinzip", which means the principle of drawers. The English name speaks of a pigeonhole, a small open box for letters. Raphael Robinson used it in a paper which he presented in 1940, with the German word beside it. The principle says that there is a pair and does not say which pair, and exactly this makes it useful: one can be certain without having searched.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", entry "pigeonhole principle", MacTutor.*
