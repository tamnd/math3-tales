---
title: The Way Back
form: 2
quote: "I asked for my hat, and I was given a dark room."
by: "A small gentleman, at the counter"
---

When the last song has ended, the guests of an opera house come down the stairs all at once, and each of them wants a coat before the others. Loxenn met them as he always did. He did not wait to be asked. He walked along the long rail, took one coat after the other from its hook, and called out the number of the ticket to which it belonged.

On Friday evening Oliver walked behind him and listened. "Nineteen!" called the old man at hook 37, and a lady with ticket 19 stepped forward. No list was in his hands. The rule for hanging up says that ticket $n$ goes to hook $2n-1$: double, then take one away. It leads from the ticket to the hook. Loxenn went the other way, and he went fast.

Can every rule be walked backwards like this?

## The last step comes off first

Oliver was allowed to try. He stood at hook 37 and thought: hanging up was "double, then take one away", so taking down is "halve, then add one". Half of 37 is 18.5, and one more makes 19.5. He called for ticket nineteen and a half, in a clear voice, and nobody came.

Both of his steps were right, and their order was wrong. When the coat was hung up, one was taken away **last**. This is the step that lies on top, so it has to come off first. Add one: 38. Then halve: 19.

![Figure 1. The way there above, and the way back below. The last step of the way there is the first one of the way back.](figs/01-en.svg)

| Hook | Halve, then add one | Add one, then halve | Ticket |
|---:|---:|---:|---:|
| 5 | 3.5 | $\frac62=3$ | 3 |
| 37 | 19.5 | $\frac{38}2=19$ | 19 |
| 239 | 120.5 | $\frac{240}2=120$ | 120 |

With shoes and socks everybody knows this. In the morning the socks go on before the shoes, and in the evening the shoes come off before the socks. Whoever has tried it in the morning's order knows why.

In signs, one asks for the $n$ with $2n-1=h$ and solves: $2n=h+1$, so $n=\frac{h+1}2$. A rule that leads back like this is called the **inverse function**. To be sure of it, one walks both round trips. From the ticket to the hook and back: $\frac{(2n-1)+1}2=n$. From the hook to the ticket and back: $2\cdot\frac{h+1}2-1=h$. One lands where one began, for each ticket from 1 to 120 and for each odd hook from 1 to 239. Only the odd ones count here, since the even hooks are for umbrellas.

## The hats

While the coats went out, Oliver looked for something of his own to do, and he found it in the hats. Five had been left on the counter. He wished to be useful, and so he sorted them by colour. He had four shelves for this: black, brown, grey and white. Each hat got exactly one shelf, so this was a function, and it looked splendid.

Then a small gentleman came and asked for his hat, a black one. Oliver went to the black shelf, and there his way ended, for three hats lay on it. He took the first. It went down over the gentleman's ears, over his eyes and as far as his chin, and from the inside he remarked that it had grown dark early. The tall man next to him was given the smallest of the three.

![Figure 2. Five hats on four shelves. The black shelf has three hats, and the white shelf has none.](figs/02-en.svg)

::: {.verse}
**The Small Man and the Large Hat**

| A little man came for his hat.
| "It's black," was what he said.
| He got a hat that reached his chin
| and swallowed all his head.
|
| The tall man got the smaller one,
| it sat there like a pea.
| The shelf remembered only "black",
| and that was true of three.
:::

What had gone wrong here? Not the order of the steps, for there was only one step. The shelf knows the colour, but neither the size nor the owner. This was lost when three hats were laid on one shelf, and no cleverness brings it back.

The white shelf has another fault. If somebody asks which hat belongs to it, there is no answer at all.

| Fault | One asks | What one gets | What the rule has lost |
|---|---|---|---|
| shared shelf | whose hat lies here? | too many answers | which of the three it was |
| empty shelf | whose hat lies here? | no answer | nothing: here one asks for something that never was |

## No hook shared, no hook empty

Alice put the two evenings side by side: Loxenn's coats, where the way back works, and Oliver's hats, where it does not. In section 5.4 there were two wishes, no hook shared and no hook empty. They were nice to have. Now one sees what they are good for.

Suppose that both are true. Then on each hook there hangs exactly one coat. So the question "which coat hangs here?" has exactly one answer for each hook, and this is just what a function needs. It leads back, and both round trips end where they began.

Now the other direction. Suppose that somebody has a way back for which both round trips are right. Can two coats have shared a hook? The way back begins at the hook and gives one coat only. Both coats would come home as this one, and for one of them the round trip would be wrong. Can a hook have been empty? The way back sends this hook to some coat, and this coat must lead to the hook again. So something does hang there.

So a rule can be read backwards when no hook is shared and no hook is empty, and only then.

![Figure 3. If two coats share a hook, one of them comes home as the other. If a hook is empty, its way back ends on a different hook.](figs/03-en.svg)

There is also never more than one way back. If two attendants each know a right one, send them to the same hook. There hangs exactly one coat, and both must name it.

## Half a way back

Loxenn had taken the hat off the small gentleman. He said that one can live with a broken rule if one knows which of the two round trips still works.

Take a row with an empty hook but without a shared one. Here each coat can still come home. Each hook with a coat sends back this coat. The empty hook must answer too, for a way back is a function, and a function has an answer for each hook. So let it send any coat at all, the red one for example. This answer does no harm, since no coat ever leads to that hook. There must be at least one coat, or there is nothing to send.

Now take shelves of which none is empty, but one has too many hats. Here each shelf can still be found again. For each shelf choose one hat, once and for all. If one goes from a shelf to its hat and back, one is on the right shelf. The hats that were not chosen do not come home.

| Fault of the rule | Way out | Right round trip | Wrong round trip |
|---|---|---|---|
| a hook is empty, none is shared | send it to any coat | coat, hook, coat | hook, coat, hook |
| a shelf is shared, none is empty | choose one hat for each shelf | shelf, hat, shelf | hat, shelf, hat |

![Figure 4. Two ways out. On the left the empty hook 3 sends any coat, here the red one, and both coats still come home. On the right one hat is chosen for the shelf.](figs/04-en.svg)

"Choose one hat for each shelf" sounds harmless, and for four shelves it is. For endlessly many shelves without any rule for the choice, it does not follow from the other basic rules about sets. One has to add it as a rule of its own, the **axiom of choice**. We take this on trust here.

## A square and its root

Professor Abel wrote $\sqrt{(-3)^2}$ on the back of his ticket and asked if the root is the way back of the square. Oliver was sure that it was. The square makes 9, and the root of 9 is 3. A minus three had gone in, and a three came home.

By now he saw why. The numbers $-3$ and $3$ share the value 9. Among all numbers the square cannot be read backwards. If one allows only numbers from 0 upwards, on both sides, then no value is shared and none is missed, and the root is the inverse.

![Figure 5. The square from 0 upwards and its inverse, the root. Each point (a, b) of one curve has the partner (b, a) on the other, on the opposite side of the dashed line.](figs/05-en.svg)

On a drawing the way back is a mirror. If $a$ leads to $b$, then $b$ leads back to $a$, so the point $(a,b)$ becomes $(b,a)$. The two numbers change places, and the picture is folded over along the line $y=x$.

Whoever reads a foreign thermometer walks backwards as well. From Celsius to Fahrenheit one multiplies by 1.8 and then adds 32. So from 68 degrees Fahrenheit one first takes 32 away, which gives 36, and then divides by 1.8. That is 20 degrees, a pleasant evening. But a photograph that was made smaller by leaving out details is a black shelf. Two photographs that differ a little can give the same small file, and then no program knows which one it was.

## The road so far

![Figure 6. How one finds a way back, and when there is one.](figs/06-en.svg)

::: {.verse}
**The Way Back**

| You put your socks on, then your shoes,
| and when the day is through,
| the shoes come off before the socks,
| whatever else you do.
|
| One coat, one hook, and none left bare:
| then back the road will run.
| But where two coats have shared a hook,
| the hook can't tell which one.
:::

At midnight all coats were gone, and the small gentleman had his hat, because he had tried on all three. The long rail was bare, 240 hooks from the door to the stove. Loxenn went along it with a cloth, up to the last hook, and there he stopped. Tomorrow a builder would come and make a new rail for the foyer. What if a row of hooks has no last one?

## The mathematical secret

The sign $f^{-1}$ has two uses, and one has to look at what stands behind it. With a set, $f^{-1}(T)$ is the preimage from section 5.2, and it exists for each function. With an element, $f^{-1}(b)$ is the value of the inverse, and it exists only if $f$ is bijective. It is never the fraction $\frac1{f(b)}$. The function $\mathrm{id}_A$ is the identity of section 5.3, which leaves each element of $A$ where it is.

> **Inverse function.** Let $f:A\to B$. A function $g:B\to A$ is an inverse of $f$ if $g\circ f=\mathrm{id}_A$ and $f\circ g=\mathrm{id}_B$. In words: $g(f(a))=a$ for each $a\in A$, and $f(g(b))=b$ for each $b\in B$. There is at most one inverse, and it is called $f^{-1}$.
>
> **When it exists.** The function $f$ has an inverse if and only if $f$ is bijective. Then $f^{-1}(b)$ is the only $a\in A$ with $f(a)=b$.
>
> **At most one.** If $g$ and $k$ are both inverses of $f$, then for each $b\in B$ we have $g(b)=g(f(k(b)))=k(b)$. The first step uses $b=f(k(b))$, and the second uses that $g$ undoes $f$.
>
> **Reverse order.** If $f:A\to B$ and $g:B\to C$ are bijective, then $(g\circ f)^{-1}=f^{-1}\circ g^{-1}$.
>
> **One side only.** If some $g:B\to A$ has $g\circ f=\mathrm{id}_A$, then $f$ is injective. If some $k:B\to A$ has $f\circ k=\mathrm{id}_B$, then $f$ is surjective. The other way round, if $f$ is injective and $A$ is not empty, then there is such a $g$. If $f$ is surjective, then there is such a $k$. For infinite $B$ this last statement needs the axiom of choice.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Inverse function | Loxenn calls the ticket at the hook | To read a rule backwards |
| Last step first | Shoes and socks | To undo several steps |
| Shared hook | Three black hats on one shelf | To see what a rule has thrown away |
| Empty hook | The white shelf | To see for which places nothing was hung up |
| Two round trips | Ticket, hook, ticket, and hook, ticket, hook | To check a way back |

## Think about it

1. Find the inverse of $f(x)=5-2x$ on the real numbers, and check both round trips.
2. A list gives each day of the year its day of the week. Can one read it backwards? What is lost?
3. A coat A hangs on hook 1 and a coat B on hook 3, and hook 2 is empty. How many ways back are there for which each coat comes home?

::: {.answers}
**Answers.** 1. From $b=5-2x$ follows $2x=5-b$, so $f^{-1}(b)=\frac{5-b}2$. There and back: $\frac{5-(5-2x)}2=x$. Back and there: $5-2\cdot\frac{5-b}2=b$. 2. No. More than fifty days of the year are Mondays, and from "Monday" one does not learn which it was. The date is lost. No day of the week is empty, so one could choose one day for each and have half a way back. 3. Two. Hook 1 must send A and hook 3 must send B. Hook 2 is free and can send A or B.
:::

## History notes

**The evening on which all passwords were visible.** In 1966, at the Massachusetts Institute of Technology, an administrator edited two files of a large shared computer at the same moment, and the files were mixed up. From then on each user who logged in was shown the list of all passwords as the greeting of the day. It was five o'clock on a Friday. One user noticed it and crashed the machine on purpose, and all passwords had to be changed. Later one began to store passwords in a changed form, by a rule that is easy to use forwards and that nobody knows how to use backwards. When somebody types a word, the computer uses the rule again and compares. A weak password is still not safe, for one can use the rule on all common words and compare as well.

*Source: T. Van Vleck, "The IBM 7094 and CTSS", multicians.org.*

**Three letters for one building block.** The living cell reads its plan in groups of three letters, called codons. There are 64 of them. Three are stop signs, and the other 61 name the building blocks of proteins, the amino acids. But there are only 20 of these. So this is a function with many shared hooks: from the codon one always finds the amino acid, and from the amino acid one often cannot tell which codon was there. In 1956 Francis Crick wrote in his notes about proteins and information: "Once information has got into a protein it can't get out again."

*Source: National Human Genome Research Institute, Talking Glossary, "Codon" and "Amino Acids"; M. Cobb, "60 years ago, Francis Crick changed the logic of biology", PLOS Biology, 2017.*
