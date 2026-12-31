---
title: The Point Where It Balances
form: 2
quote: "Weigh everything twice. If the two answers agree, one of them was not needed, but nobody can tell you which."
by: "Mr Edmund, on training a new clerk"
---

There were two chairs in front of Mr Edmund's desk. One was for people to whom something had happened, and it was comfortable. The other was for people to whom something might still happen, and it was hard, because those people, Mr Edmund said, ought not to settle down before they knew. On the door stood "Edmund & Sons. We insure anything that can go wrong in a small way."

Alice took the hard chair. She had a new umbrella, and she had seen what the wind on the hill did to umbrellas. She wanted to buy a **policy**, which is a sheet of paper that costs a little now and pays you something later if things go wrong.

Mr Edmund first complained about the post, which had brought him a letter that he had sent himself. Then he wrote down what a policy for one umbrella pays for one month. If the wind breaks a rib, it pays 10 pennies. If the wind carries the whole umbrella out to sea, it pays 50 pennies. If nothing happens, it pays nothing. A second accident in the same month does not count, because the office has only one line for each umbrella.

"And what does this paper cost?" asked Alice.

"That is the only difficult question in my trade," said Mr Edmund. "It must have one price today, and you and I shall both be sorry about it at the end of the month, one of us at a time."

What he will have to pay is a number that nobody knows yet. It can be 0, 10 or 50. But the policy cannot cost "0, 10 or 50". Someone has to name one number for it.

## A book with a hundred umbrellas

Before anybody may speak of a price, they must say what can happen, and how much weight each case has. Mr Edmund had a book for this. In it were the last hundred umbrellas of the town, each with its fate.

| What happened | Payment in pennies | Umbrellas |
|---|---:|---:|
| Nothing | 0 | 90 |
| A broken rib | 10 | 6 |
| Lost at sea | 50 | 4 |
| Together | | 100 |

![Figure 1. The hundred umbrellas of the book. Each small umbrella is one line in it.](figs/01-en.svg)

From now on we treat Alice's umbrella as if somebody drew one line of this book with closed eyes, each line with the same chance. Then the chance that nothing happens is $90/100$, the chance of a broken rib is $6/100$, and the chance of a loss is $4/100$. This is an assumption, and Mr Edmund's whole business rests on it. If the wind changes its habits, the book is wrong and so is the price.

Now Oliver, who was sitting on the coal box, made two offers. Most umbrellas get 0, he said, so the policy is worth 0. Mr Edmund took off his glasses. At that price the office would pay for ten umbrellas in every such hundred and be paid for none. Then 25, said Oliver, because 25 is the middle between 0 and 50. This time it was Alice who protested. She would give 25 pennies for a paper that is nearly always worth nothing.

The two offers have the same fault. The first looks only at the most common case. The second looks only at the two ends. Neither of them has asked for all the weights.

## Mr Edmund hangs up the chances

Mr Edmund weighed things for a living, so he opened a drawer and took out a brass rod with marks from 0 to 50. The rod itself was so light that it hardly counted. He hung 90 grams on the mark 0, 6 grams on the mark 10 and 4 grams on the mark 50: one gram for each umbrella, at the place of its payment. Then he told Oliver to hold the rod up on one finger.

With the finger at 0, the rod fell to the right. With the finger at 25, it fell to the left, and the 90 grams landed in the ink.

![Figure 2. Oliver's two offers as places for the finger. At 0 the rod tips to the right. At 25 it tips to the left.](figs/02-en.svg)

A weight pulls more strongly when it hangs farther from the finger. This is how a small child at the end of a seesaw can lift an uncle who sits near the middle. The pull is the weight times the distance. So there should be one place for the finger where the pull on the left is just as strong as the pull on the right, and there the rod must stay level.

Alice did not search for it with her finger. She searched for it on paper. All the payments of the book together are

$$90\cdot0+6\cdot10+4\cdot50=260$$

pennies. Shared equally among a hundred umbrellas, that makes $2.6$ pennies for each. Oliver put his finger there, a hair's breadth after the mark 2. The rod trembled and stayed level.

![Figure 3. The rod is level when the finger stands at 2.6. No weight hangs there.](figs/03-en.svg)

| Side | Weight times distance | Pull |
|---|---|---:|
| Left of the finger | $90\cdot2.6$ | $234$ |
| Right of the finger | $6\cdot7.4+4\cdot47.4$ | $234$ |

Why did the sharing give the right place? Call the place of the finger $m$. A weight at 50 has the distance $50-m$ on the right side. A weight at 0 has the distance $m$ on the left side, so we write it as $0-m$, with a minus. If the rod is level, then all weights times all these differences add up to $0$. But this sum is the $260$ pennies, less $m$ for each of the hundred umbrellas:

$$90\,(0-m)+6\,(10-m)+4\,(50-m)=260-100\,m$$

It is $0$ when $m$ is $2.6$, and for no other $m$. So sharing equally and balancing are the same thing.

## A price that nobody is ever paid

This is the fair price: $2.6$ pennies. It favours neither side, because what can be gained and what can be lost pull equally hard on it. Instead of grams, we can hang up the chances themselves. Then each weight is a hundred times smaller, all together weigh $1$, and the finger stays where it was:

$$0\cdot\tfrac{90}{100}+10\cdot\tfrac{6}{100}+50\cdot\tfrac{4}{100}=2.6$$

So here is the rule. Take each value that the number can have, multiply it by its chance, and add everything up. The result is called the **mean**, or the **expectation**, and it is written $\mathbb{E}[X]$, where $X$ is the name of the number that nobody knows yet. Read it as "the mean of $X$".

Take care with the word "expectation". If you expect a guest at home, you think that he will come. Nobody at all should expect to get $2.6$ pennies from this policy. Alice will get 0, or 10, or 50. The mean is not what will happen, and it is not what happens most often either. It is the point at which all the things that can happen are in balance.

::: {.verse}
**The Finger**

| Ninety hang where nothing's paid,
| Six where ribs are broken,
| Four far out, where brims have strayed
| And no farewell was spoken.
|
| Put your finger where they're most:
| Down the rod goes swinging.
| Put it halfway, post to post:
| Now the ink is springing.
|
| Find the mark where left and right
| Pull alike, and linger.
| Nothing hangs there, large or light,
| Nothing but your finger.
:::

## The grand umbrella

Suppose that one of the ninety quiet umbrellas in the book had been a different one: large and silver, with a whistle in the handle, lost at sea, and insured for 500 pennies. Would you bother to change the price for one line of a hundred?

The payments are now $260+500=760$, so the fair price is $7.6$. One umbrella has moved it to almost three times its old place.

![Figure 4. One gram at the mark 500 pulls the finger from 2.6 to 7.6. The rod had to be ten times as long.](figs/04-en.svg)

The rod does not only ask how often something happens. It asks how often times how far. Something rare can weigh a good deal if it hangs far out, and that is why the office looks so carefully at whistles.

The smallest policy of the house shows the opposite. It pays 1 penny if anything happens to the umbrella, and 0 if not. Its mean is $1\cdot\frac{10}{100}+0\cdot\frac{90}{100}=0.1$, and this is just the chance that something happens. So a chance is itself a mean: the fair price of a paper that pays 1 if the thing comes true.

There are also two ways to do the sum. You can go through the book umbrella by umbrella, a hundred lines, each with the weight $1/100$. Or you can put equal payments together first, and then there are only three hooks. The pieces are the same, only in another order, so both ways give $2.6$.

## A rod that leaves the room

The next customer was a gentleman who throws a coin at breakfast until the first head appears, and who loses 1 penny for each throw. He wanted to insure the pennies. He needs one throw with the chance $\frac12$, two throws with the chance $\frac14$, three with the chance $\frac18$, and so on without end. The rod for this has a hook at every whole number, and it leaves the office through the wall of the accountant.

Can a rod without an end have a balance point? The hook at $k$ adds $k$ times $\frac1{2^k}$. Let us add the first hooks and see:

| Hooks so far | 1 | 2 | 3 | 5 | 10 |
|---|---:|---:|---:|---:|---:|
| Sum so far | 0.5 | 1 | 1.375 | 1.781 | 1.988 |
| Still missing to 2 | 1.5 | 1 | 0.625 | 0.219 | 0.012 |

After $n$ hooks, $\frac{n+2}{2^n}$ is missing to $2$. You can test this with the table, and the next hook always takes its share so that the rule stays true:

$$\frac{n+2}{2^n}-\frac{n+1}{2^{n+1}}=\frac{n+3}{2^{n+1}}$$

The gap closes, because the bottom doubles each time while the top grows only by 1. So the mean is 2 throws, and the gentleman pays 2 pennies. The far hooks are far, but their weights shrink much faster than their distances grow.

Not every endless rod is so kind. An old lady came about her hiccups. She wanted 1 penny for each hiccup of an attack, and she had kept a table for it all her life: exactly one hiccup with the chance $\frac12$, exactly two with $\frac16$, exactly three with $\frac1{12}$, and exactly $k$ with $\frac1{k(k+1)}$. The first $n$ of these chances add up to $1-\frac1{n+1}$, so all of them together make 1, and every attack stops. But the hook at $k$ adds $k\cdot\frac1{k(k+1)}=\frac1{k+1}$, and so the sum is

$$\tfrac12+\bigl(\tfrac13+\tfrac14\bigr)+\bigl(\tfrac15+\tfrac16+\tfrac17+\tfrac18\bigr)+\dots$$

Each bracket is larger than $\frac12$, since none of its parts is smaller than its last one, and there is always a next bracket. The sum passes every number. Whatever price Mr Edmund names, it is too low. One says that this mean is **infinite**, and it is no price at all.

![Figure 5. The sum of the pulls after more and more hooks. For the coin it stays below 2. For the hiccups it passes every line that you draw.](figs/05-en.svg)

It becomes stranger still with gains and losses on one rod. Suppose that the lady receives a penny for each hiccup when their number is odd, and pays one for each when it is even. Then the pieces are $+\frac12$, $-\frac13$, $+\frac14$, $-\frac15$ and so on. Two clerks added them up on a machine. One took them in this order and came to about $0.31$. The other took two gains before each loss, left nothing out, and came to about $0.65$. When the result depends on who does the adding, there is no fair price.

So there is a condition, and Mr Edmund has it framed on the wall. Put a plus on every pull, on both sides of the 0. The sum of all of them must be finite. Then the order does not matter, and there is one balance point. We take this last sentence on trust here. It is a theorem about sums without end, and its proof is in the volume on analysis, N1. For a table with finitely many hooks there is nothing to fear, since a finite sum is the same in every order.

## The road so far

![Figure 6. The way from a policy to its fair price.](figs/06-en.svg)

Alice bought her policy. It cost 3 pennies, because $2.6$ was for the wind and the rest was for ink, paper and the post. Mr Edmund never pretended that 3 was the fair price. He said it was the price of the fair price.

Then he picked up the letter that the ferry company had sent him, and sighed. They wished to be paid for the minutes by which the ferry is late. He took the brass rod and looked for the first hook. A delay can be 10 minutes, or 10.2 minutes, or anything in between. What do you hang up when there are no hooks, and no single value has any weight at all?

## The mathematical secret

> Let $X$ be a number that depends on chance, with the values $x_1,x_2,\dots$ (finitely many, or an endless list) and the chances $p(x)=\mathbb{P}(X=x)$.
>
> **Mean:** if $\displaystyle\sum_x\lvert x\rvert\,p(x)$ is finite, then $\displaystyle\mathbb{E}[X]=\sum_x x\,p(x)$.
>
> **Balance:** $\displaystyle\sum_x (x-m)\,p(x)=0$ exactly when $m=\mathbb{E}[X]$.
>
> **A chance is a mean:** if $X=1$ when the event $A$ happens and $X=0$ when it does not, then $\mathbb{E}[X]=\mathbb{P}(A)$.
>
> **No bound:** if all values are $\ge0$ and the sum grows without bound, one writes $\mathbb{E}[X]=\infty$. If gains and losses both grow without bound, there is no mean.

The sign $\sum_x$ says "add over all values $x$", and $\lvert x\rvert$ is $x$ without its minus sign. The word "exactly" in the second line works in both directions: the mean balances the rod, and nothing else does.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Mean | A finger under a rod with weights | Name one number for a thing that is not yet known |
| Pull | Weight times distance | See why a rare, large value matters |
| Not a value | No hook at 2.6 | Remember that a mean is no forecast |
| Mean of 1 or 0 | The one-penny policy | Turn chances into means |
| Condition | The hiccups | Know when there is no fair price |

## Think about it

1. All payments of the umbrella policy are doubled: 20 and 100 pennies. What happens to the fair price? And what if instead every customer gets 4 pennies more, also those to whom nothing happened?
2. In Figure 3, someone moves the 6 grams from the mark 10 to the mark 0. Where does the finger go?
3. A game pays 1000 pennies with the chance 1 in 1000, and 0 if not. Another one pays 1 penny for sure. Compare the fair prices. Are the games the same?

::: {.answers}
**Answers.** 1. The price doubles to $5.2$. With 4 more for everybody all the weights move by 4 marks, and the finger with them, to $6.6$. 2. Only $4\cdot50=200$ pennies are left for a hundred umbrellas, so the finger goes to $2$. 3. Both have the mean 1. They are not the same: in the first game you nearly always get nothing. The mean does not see this difference, and in 4.5 we will need a second number for it.
:::

## History notes

**What is my hope worth?** In 1657 Christiaan Huygens wrote a small book on games of chance. His own Dutch text speaks of the "value" of a game. The Latin translation by van Schooten used the word *expectatio*, and from there "expectation" came into other languages. The first rule of the book says, in an old English version: if I expect $a$ or $b$, and have an equal chance of gaining either of them, my expectation is worth $(a+b)/2$. That is the finger in the middle of a rod with two equal weights.

*Source: Earliest Known Uses of Some of the Words of Mathematics, entry "Expectation", MacTutor, University of St Andrews.*
