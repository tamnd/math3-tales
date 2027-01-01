---
title: Each Coat, One Hook
form: 2
quote: "I have been asked for a left glove, for the time and once for a husband, but nobody has ever asked me for two hooks."
by: "Loxenn, after fifty years behind the counter"
---

For fifty years the system of the opera cloakroom had been kept in one place only, and that place was the head of Loxenn. He was seventy-nine, with a white moustache so wide that he turned a little sideways to pass between the shelves. On Sunday he would retire, and his head would go with him. So on Monday the opera asked him, very politely, for the system in writing.

Loxenn could hang up a coat in the dark, but he did not like pens. He asked Alice and her friend Oliver to do the writing. It was a quiet evening with only five coats, and they hung on the short rail by the door, which had six brass hooks. Oliver began his list at the left end and Alice began at the right end, and they met in the middle at a fur coat.

It was a very large fur coat. It had two loops, and it hung over hook 3 and hook 4 at once, like a guest who takes two chairs. Oliver wrote down a 3, Alice wrote down a 4, and they put their two lists together without a look at them. Neither of them noticed the green raincoat, which had slid off its hook and lay on a chair.

Then the last song ended, and five guests came down the stairs and asked for their coats. What must be true of a list, so that it gives an answer to each of them?

## The evening of the fur coat

![Figure 1. The short rail on Monday evening. The fur hangs over two hooks, the raincoat lies on a chair, and two coats share hook 1.](figs/01-en.svg)

"The fur, please," said a lady. Oliver went to hook 3 and Alice went to hook 4, and both of them pulled. The fur left in two directions. It was the first time in its life that anybody had asked it to do so, and it said so with a noise at the back seam.

A gentleman asked for a green raincoat. They looked through the list from top to bottom, and the list had nothing to say about it. The gentleman waited. He was so polite that he would perhaps still be there if Alice had not sat down on his coat.

::: {.verse}
**The Fur and the Raincoat**

| The fur was down for number three,
| the fur was down for four,
| so Alice pulled it to the stove
| and Oliver to the door.
|
| The raincoat was on no one's list,
| it lay upon a chair.
| Its owner asked them for its hook
| and got no answer there.
|
| The red coat and the grey one shared
| hook one, as good friends do,
| and neither owner had to wait:
| one hook was right for two.
:::

When the hall was empty, Oliver looked at the list with a severe face. He found three faults: the fur stood there twice, the raincoat was missing, and the red coat and the grey coat were both down for hook 1. He was a boy who mends things at once, so he crossed out the 1 beside the grey coat and wrote a 2.

Loxenn watched him. Then he took the pencil, held it like a fish, and changed the 2 back into a 1.

## Who asks, and who answers

"When the owner of the grey coat came," said Loxenn, "did the list make him wait?"

It had not. The grey coat was on hook 1, and the list said so. That the red coat hung there as well was no trouble to anybody. So Alice did what Loxenn had just done: she asked the list for each coat in turn, and she counted the answers.

| The question | The answers of the list | How many |
|---|---|---:|
| Where is the red coat? | hook 1 | 1 |
| Where is the grey coat? | hook 1 | 1 |
| Where is the fur? | hook 3, hook 4 | 2 |
| Where is the raincoat? | none | 0 |
| Where is the brown coat? | hook 6 | 1 |

![Figure 2. The same question for each coat. A good list answers it exactly once.](figs/02-en.svg)

Only two lines are wrong, the one with a 2 and the one with a 0. A list must not give a coat two hooks, because then nobody knows where to go. It must not forget a coat, because then nobody knows anything. But two coats may well have the same answer. Oliver had asked the hooks whether they were lonely, and the list was never made for that question. It is made for the question that begins with a coat.

So they wrote the list again for the next time. The fur gets hook 3 and must be content with one loop, the raincoat gets hook 5, and the other three stay as they were. Now each coat has exactly one hook. A rule of this kind is called a **function**: it gives each thing of a first set exactly one thing of a second set. "Exactly one" is two promises in a short coat. There is at least one answer, and there is at most one.

## Two boxes and some arrows

![Figure 3. The repaired list. Exactly one arrow leaves each coat, but two arrows, one arrow or no arrow can arrive at a hook.](figs/03-en.svg)

The set with the questions, here the five coats, is the **domain**. The set from which the answers come, here the six hooks, is the **codomain**. If the function has the name $f$, then the hook of the red coat is written $f(\text{red})$, and one reads this "f of red". So $f(\text{red})=1$ and $f(\text{fur})=3$. The answer is also called the **value** of $f$ at the red coat.

The new list never names hooks 2 and 4. Oliver wanted to leave them out of the drawing, since no arrow came to them. But a rail does not lose a hook when a guest stays at home, and on the next evening somebody will ask which hooks are free. So all six hooks belong to the codomain. The hooks that the list does name, here 1, 3, 5 and 6, form a smaller set, the **range**. The codomain says which answers are allowed. The range says which answers occur.

The same list can be drawn as a map. The coats stand along the bottom and the hooks along the side, and each line of the list becomes a dot.

![Figure 4. The list as a graph. In the column of each coat there is exactly one dot. In a row there can be two dots, or none.](figs/04-en.svg)

This picture is the **graph** of the function. It is a set of pairs, and each pair has a coat in the first place and its hook in the second place. The test is now a matter for the eye: go through the columns, and in each column there must be exactly one dot. Nobody has to look at the rows at all.

## The same test for rules with numbers

By now Professor Abel had come for his hat, and he stayed, as he does when he sees a list. He put a card on the counter with four rules on it. In each rule the question is a number. The natural numbers are $0,1,2,3$ and so on, and the real numbers are all numbers on the number line, also the negative ones and the fractions. "Which of them keep the two promises?" he asked, and he said no more.

Oliver tried the first rule with 1, with 2 and with a million, and it always had an answer. That sounded good. But there is no end of numbers, so nobody can try them all, and one number without an answer is enough to break the promise. They went to look for that one.

| The rule | A number that tests it | A function? |
|---|---|---|
| To a real number belongs 1 divided by it | 0 gets no answer, for nobody can divide by 0 | no |
| To a natural number $n$ belongs the natural number $n-5$ | 2 gets $-3$, and this is not a natural number | no |
| To a number $x\ge0$ belongs a number whose square is $x$ | 4 gets 2, and it gets $-2$ too | no |
| To a natural number $n$ belongs $n^2$ | none can be found | yes |

The first rule forgets a coat. The second one sends a coat to a hook that is not in the building. The third one hangs a coat on two hooks, exactly as the fur had hung. Each of them can be repaired: one takes 0 out of the domain, or allows negative answers, or says which of the two roots is meant, for example "the one that is not negative".

And why is the fourth rule safe? Ten minutes without a bad number are no reason. It is safe because $n^2$ means $n\cdot n$, and a multiplication of two natural numbers has always one result, which is again a natural number. This reason speaks about all $n$ at once.

If the numbers fill a whole line, the dots of the graph can join into a curve, and the columns become vertical lines. A vertical line that is moved across the picture must always meet the curve exactly once.

![Figure 5. Left: the curve of x². Each vertical line meets it once, so to each x belongs one height. Right: the line at 3 meets the circle at 4 and at −4, so the circle is not the graph of a function of x.](figs/05-en.svg)

## Two sentences, one function

Before they locked up, Alice and Oliver each wrote down a rule for the numbers $0,1,2,3,\dots$ and found that they did not agree. Alice's rule said "add one, then multiply the result by itself". Oliver's rule said "multiply the number by itself, add the number twice, and add one".

| The number | Alice | Oliver |
|---:|---|---|
| 0 | $1\cdot1=1$ | $0+0+1=1$ |
| 1 | $2\cdot2=4$ | $1+2+1=4$ |
| 2 | $3\cdot3=9$ | $4+4+1=9$ |
| 3 | $4\cdot4=16$ | $9+6+1=16$ |

![Figure 6. A square with side n + 1 is a square with side n, two strips and one small square. So both rules always give the same number.](figs/06-en.svg)

Four numbers do not speak for all of them, but Figure 6 does: $(n+1)^2=n^2+2n+1$ for each $n$. The sentences are different, and the answers are the same for each question. Then we say that it is one function. A function does not remember in which words it was explained to us. It consists of its domain, its codomain and its answers. The codomain counts too, because it decides whether a hook stays empty.

The five coats have gone home, but the test is used all day long. A hospital keeps a list that sends each patient to a blood group. Many patients share a group, and this is no fault. But a patient with two groups in the list, or with none, is in danger, so a good program refuses such a line before anybody can save it. The number of a parcel leads to one address, and a barcode in the shop to one price. In each case somebody has to make sure that no question gets two answers and that no question gets none.

## The road so far

![Figure 7. From the fur coat to the test for each rule.](figs/07-en.svg)

::: {.verse}
**One Arrow Out**

| One arrow out of every coat,
| not two of them, not none.
| But when you look along the rail,
| a hook may hold just one,
|
| or two, or five, or none at all,
| and still the list is right.
| Ask any coat, and it will name
| one hook for it tonight.
:::

Loxenn read the new list twice and hung it on a nail. It answers each question that begins with a coat. Only then did Alice think of the other end of the arrows. What does the list say when somebody puts a finger on a hook and asks whose coats hang there?

## The mathematical secret

> **Function.** A function $f$ from a set $A$ to a set $B$, written $f:A\to B$, gives to each element $a$ of $A$ exactly one element of $B$. This element is written $f(a)$ and is called the value of $f$ at $a$. The set $A$ is the domain, and $B$ is the codomain. The word "map" means the same as "function".
>
> **Two promises.** Each $a\in A$ gets a value, and no $a\in A$ gets two different values. Nothing is promised about the elements of $B$: an element of $B$ can be the value at one element of $A$, at several or at none.
>
> **Graph.** The graph of $f$ is the set of all pairs $(a,f(a))$ with $a\in A$. A set $G$ of pairs $(a,b)$ with $a\in A$ and $b\in B$ is the graph of a function from $A$ to $B$ if and only if each $a\in A$ stands in the first place of exactly one pair of $G$. This is the test with the columns.
>
> **Range.** The range of $f$ is the set of all values $f(a)$. It is a subset of the codomain, and it can be smaller.
>
> **Equality.** Two functions are equal if and only if they have the same domain and the same codomain, and the same value at each element of the domain.

The arrow with a foot, $\mapsto$, tells what happens to one element: $n\mapsto n^2$ is read "n goes to n squared". The arrow $\to$ stands between the two sets.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Function | Exactly one arrow leaves each coat | To know that a question has one clear answer |
| Domain, codomain | The box of coats, the box of all hooks | To say what may be asked and which answers are allowed |
| Range | The hooks that the list names | To see what really occurs |
| Graph | One dot in each column | To test a rule with the eye |
| Equal functions | Two sentences that send each coat to the same hook | To replace a long rule by a short one |

## Think about it

1. A list sends each month to its number of days, in a year that is not a leap year. Is it a function? What are the values, and do months share a value?
2. Somebody turns this list round and says: "To a number of days belongs the month that has so many days." Which promises does this rule break, if the numbers are 28, 29, 30 and 31?
3. Oliver has a rule that gives the value 0 for 0, for 1 and for 2. He says: "So it is the rule that always gives 0." Is this a reason?

::: {.answers}
**Answers.** 1. Yes, for each month has exactly one number of days. The values are 28, 30 and 31. Seven months share the value 31 and four share the value 30, and this is allowed. 2. It breaks both. The number 29 gets no month, and the number 31 gets seven of them. Only 28 has exactly one answer, February. 3. No. The rule $n\mapsto n(n-1)(n-2)$ gives 0 for 0, 1 and 2, but for 3 it gives $3\cdot2\cdot1=6$. Two functions are equal only if they agree at each element of the domain.
:::

## History notes

**A word that meant a job.** In August 1673 Leibniz wrote about lines which, in a given figure, "perform some function". The word had its everyday meaning there: these lines had a job to do. In 1698 Johann Bernoulli used it for quantities that are built from the height of a curve, and Leibniz wrote to him that he was pleased that Bernoulli used the word in his sense. In 1748 Euler explained a function as an "analytic expression", which means a formula. In 1755 he gave a wider definition, in which one quantity depends on others. In a modern definition no formula is needed at all, just as none is needed for a coat and its hook.

*Source: J. J. O'Connor and E. F. Robertson, "The function concept", MacTutor History of Mathematics, 2005.*

**A rule that nobody can draw.** Mathematicians argued for a long time about what may count as a function. D'Alembert wrote about a string that swings, and he wanted one single formula for its shape. Euler did not accept this limit, since a string can be pulled into other shapes. In 1829 Dirichlet gave a rule that no pencil can follow: the value is one fixed number if $x$ is rational, which means a fraction of whole numbers, and another fixed number if $x$ is irrational. Between any two numbers of one kind there are numbers of the other kind. But each number is rational or irrational, and never both. So the rule gives each number exactly one value, and it is a function.

*Sources: O'Connor and Robertson, "The function concept"; P. G. Lejeune Dirichlet, paper on trigonometric series in Crelle's Journal 4, 1829, transcribed as arXiv:0806.1294.*
