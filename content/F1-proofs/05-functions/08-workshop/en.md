---
title: An Evening behind the Counter
form: 2
quote: "Please take only your own coat home. The others want to go home too."
by: "Notice above the exit of the opera"
---

On Sunday evening the opera played for three hours, and in the cloakroom there was nothing to do until the last song. It was Loxenn's last evening after fifty years. He sat on the counter and let his legs hang. Beside him lay what the week had left behind: a small rail, a bag of dry beans from the kitchen and two dice from a coat pocket with a hole in it. Whoever waits may try the things out.

## The laboratory

### 1. One fault, please

Loxenn has seen each kind of disorder, except one. He would like to see three coats on three hooks with one fault only: a shared hook but no empty one, or an empty hook but no shared one. Each coat must hang on exactly one hook.

::: {.play #one-fault}
![](figs/01-en.svg)

**Can you make exactly one fault?** Say yes or no aloud before you begin. Then try it.

On paper it goes like this. Draw three hooks, and cut three coats out of paper with the letters A, B and C. Lay each coat on a hook and ask two questions: is a hook shared, and is a hook empty? If you have tried enough, draw a fourth hook or cut out a fourth coat.
:::

Read this after your guess. The table counts all ways there are.

| Coats and hooks | All ways | No fault | One fault | Both faults |
|---|---:|---:|---:|---:|
| 3 coats, 3 hooks | 27 | 6 | **0** | 21 |
| 3 coats, 4 hooks | 64 | 0 | 24, a hook is empty | 40 |
| 4 coats, 3 hooks | 81 | 0 | 36, a hook is shared | 45 |
| 4 coats, 4 hooks | 256 | 24 | **0** | 232 |

With three coats and three hooks nobody can do it. If no hook is shared, the three coats use three different hooks, and then no hook is left empty. If a hook is shared, the three coats use at most two hooks, and then one is empty. So the two faults come together or stay away together. This holds whenever there are as many coats as hooks and their number is finite. With a fourth hook or a fourth coat the favour is possible, but then an evening without any fault is not.

### 2. Beans that know the way back

You need about thirty dry beans. Put four of them on the table. Rule one says: double them. Rule two says: add three. Do first one and then the other. Before you count, say whether the order matters.

![Figure 1. Four beans go through the two rules, in one order and in the other.](figs/02-en.svg)

| Beans at the start | 0 | 1 | 4 | 10 |
|---|---:|---:|---:|---:|
| First double, then add three | 3 | 5 | 11 | 23 |
| First add three, then double | 6 | 8 | 14 | 26 |

The second row is always 3 more, because there the three added beans are doubled as well: $2(n+3)=2n+6$, and the first order gives $2n+3$.

Now ask somebody to take a secret number of beans, to double it, to add three and to tell you the result. From 17 you go back like this: take three away, that leaves 14, then halve, that leaves 7. The last step comes off first.

And if the person says 8? Then somebody has counted wrong. Take three away, and 5 beans remain, which cannot be halved into whole beans. For the rule from beans to beans, 8 is an empty hook.

### 3. The throw behind the book

You need two dice, a red one and a blue one, and a friend with a large book. The friend throws both behind the book and tells you only the sum. You say what each die shows. How often will you be right?

The rule sends each pair, for example (red 2, blue 5), to its sum. There are $6\cdot6=36$ pairs and only 11 sums, from 2 to 12. So sums must be shared.

![Figure 2. All 36 throws and their sums. The throws with the sum 7 lie on one slanting line.](figs/03-en.svg)

| Sum | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Throws that give it | 1 | 2 | 3 | 4 | 5 | 6 | 5 | 4 | 3 | 2 | 1 |

The second row says how many throws lie in the preimage of each sum. Only for 2 and for 12 can you be sure. For each other sum you can choose one throw and always name this one. It is half a way back: the sum of your answer is always right, the throw only sometimes. Your list then has 11 throws, one for each sum. You are right exactly when the dice show a throw of your list, so for 11 of the 36 throws.

The same dice show why "and" is dangerous for images. If red shows 1, the sum lies between 2 and 7. If blue shows 1, it lies between 2 and 7 too. All six sums are on both lists. But if red **and** blue show 1, only the sum 2 is left.

## Puzzles


1. Which of these are functions? (a) Each person goes to their age in full years. (b) Each book goes to its author. (c) Each real number goes to a number whose square it is.
2. The coats A, B, C, D, E hang on the hooks 2, 4, 2, 1, 4, and there are four hooks. Find the image of $\{A,C\}$, the preimage of $\{1,4\}$ and the preimage of $\{3\}$.
3. Let $f(x)=x^2+1$ and $g(x)=3x-2$. Calculate $(g\circ f)(2)$ and $(f\circ g)(2)$, and find a formula for each composite.
4. Injective, surjective, both or neither? Here $\mathbb N$ stands for the numbers 0, 1, 2 and so on, and $\mathbb Z$ for all whole numbers, also the negative ones. (a) $n\mapsto3n$ from $\mathbb N$ to $\mathbb N$. (b) $n\mapsto n+7$ from $\mathbb Z$ to $\mathbb Z$. (c) $(a,b)\mapsto a+b$ from pairs of whole numbers to $\mathbb Z$.
5. How many functions are there from $\{1,2,3\}$ to $\{a,b\}$? How many of them are surjective, and how many are injective?
6. Oliver claims: "If $f$ is injective, then $g\circ f$ is injective." His proof has three lines. (i) Let $a$ and $a'$ be different. (ii) Then $f(a)$ and $f(a')$ are different. (iii) Then $g(f(a))$ and $g(f(a'))$ are different. Which line is wrong? Give a counterexample.
7. Let $f(x)=\dfrac{x+1}{x-1}$ for all real numbers $x\neq1$. Why is $f(x)$ never 1? So $f$ may go from the real numbers without 1 to the same set. Calculate $f(f(x))$. What is the inverse of $f$?
8. Guests get tickets, tickets get hooks, and in the end no two guests share a hook. Must it be that no two guests share a ticket? Must it be that no two tickets share a hook?
9. For the dice, the image of "and" was too small. Show: if $f$ is injective, then $f(S\cap S')=f(S)\cap f(S')$ for all sets $S$ and $S'$. Show also that it fails for some sets if $f$ is not injective.

**Hints.** 6: Ask of each line which fact it uses. 7: Put $\frac{x+1}{x-1}$ in the place of $x$, and work out the top and the bottom one at a time. 8: Draw two guests and three tickets. 9: Take a $b$ in both images and ask where it comes from.

::: {.answers}
**Answers.**

1. (a) is a function: at each moment each person has one age. (b) is none, since some books have two authors, and some name nobody. (c) is none: 4 has the two answers 2 and $-2$, and $-1$ has no real answer.
2. The image of $\{A,C\}$ is $\{2\}$. The preimage of $\{1,4\}$ is $\{B,D,E\}$. The preimage of $\{3\}$ is empty.
3. $g(f(2))=g(5)=13$ and $f(g(2))=f(4)=17$. The formulas are $3(x^2+1)-2=3x^2+1$ and $(3x-2)^2+1=9x^2-12x+5$.
4. (a) Injective, since $3a=3b$ gives $a=b$. Not surjective, since 1 is no value. (b) Both: from $a+7=b+7$ follows $a=b$, and $b$ is the value of $b-7$. (c) Surjective, since $b=0+b$. Not injective, since $(0,1)$ and $(1,0)$ have the same sum.
5. There are $2^3=8$. Two of them send everything to one letter, so 6 are surjective. None is injective, by the drawer principle: three things, two drawers.
6. Line (iii) is wrong. It uses that $g$ is injective, and nobody has said that. If $f(x)=x$ and $g(x)=0$ on the real numbers, then $f$ is injective, but $g\circ f$ sends everything to 0.
7. If $\frac{x+1}{x-1}=1$, then $x+1=x-1$, so $1=-1$, and this is false. For the second question, the top of the fraction is $\frac{x+1}{x-1}+1=\frac{2x}{x-1}$ and the bottom is $\frac{x+1}{x-1}-1=\frac{2}{x-1}$. The quotient is $x$. So $f(f(x))=x$, and $f$ is its own inverse.
8. The first yes: guests with one ticket would also have one hook. The second no: two tickets may share a hook if one of them was never given out.
9. The image of the common part always lies in both images. Now let $b$ be in $f(S)$ and in $f(S')$. Then $b=f(s)$ with $s\in S$ and $b=f(s')$ with $s'\in S'$. If $f$ is injective, then $s=s'$, so this element is in both sets, and $b$ is in $f(S\cap S')$. If $f$ is not injective, there are $a\neq a'$ with $f(a)=f(a')$. Take $S=\{a\}$ and $S'=\{a'\}$. Their common part is empty, but their images are equal and not empty.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| What is a function? (5.1) | Each element of the domain gets exactly one value in the codomain | Two elements may share a value |
| What arrives, and where does it come from? (5.2) | The image $f(S)$ and the preimage $f^{-1}(T)$ | With "and" the preimages behave well. The image of a common part can be smaller than the common part of the images |
| How do two rules follow each other? (5.3) | $(g\circ f)(x)=g(f(x))$, first $f$ | The other order gives another rule, or none |
| Is a hook shared, or empty? (5.4) | Injective: no shared one. Surjective: no empty one | The answer depends on domain and codomain |
| When can one go back? (5.5) | Exactly when $f$ is bijective | A shared hook loses the owner, an empty hook has no answer |
| What is an endless row? (5.6) | A sequence, a function on $\mathbb N$ | The set of values forgets the order |
| Who checks the proof? (5.7) | A program can check each step | It cannot know what was meant |

::: {.verse}
**What the Rail Knows**

| One coat, one hook: the rule is plain,
| and it asks nothing more.
| Two rules together make a chain:
| the first one goes before.
|
| If coats share hooks, the rule forgets
| whose coat it was that came.
| If hooks stay bare, the asker gets
| no coat and not a name.
|
| But if each hook holds one, just one,
| then turn the rule about:
| undo the last thing that was done,
| and every coat walks out.
:::

## The next door

At eleven o'clock the last coat had gone. On the short rail by the door only one was left, dark red, with a hole in the left pocket. It was the coat that Loxenn hung up whenever just one hook was left over, so that the rail did not look like a mouth with a missing tooth. He put it on. Then he stood for a while in front of the hook.

Oliver understood. He took the list of the week, seven pages with all rules and all ticks, and hung it there.

On the way out Loxenn said good night to the porter, to two singers and to Professor Abel. He knew half the town, and half the town knew him. Alice wanted to write this down as a rule too, but it would not go. A hook joins a coat to one number. Loxenn was joined to four hundred people, some of these were joined to each other, and each of them knew at least himself.

![Figure 3. On the left each coat has one hook. On the right people know each other, and each one knows himself or herself.](figs/04-en.svg)

It was no function, and yet one could draw it with arrows. What does one call a thing like this, if one thing may be joined to many, to none, or to itself?
