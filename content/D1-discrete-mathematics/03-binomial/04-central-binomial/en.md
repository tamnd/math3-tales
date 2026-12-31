---
title: The Largest Stone in the Middle
form: 2
quote: "My coin is fair. I asked it ten times, and it said yes six times and no four times."
by: "The owner of a coin"
---

Oliver put his lunch on fifty. He was ready to bet it that among a hundred rowers most of the possible crews have exactly fifty people. The keeper took the bet, and because no one can call out so many crews, she emptied her purse on the kitchen table.

"Each coin is a rower," she said. "Heads goes, tails stays."

That is a fair exchange. A coin that is thrown falls on one of its two sides, and both sides are equally likely. A list of a hundred tosses is then exactly a crew of a hundred rowers, and each of these lists is as likely as each other. So the question was now this one: what is the chance of exactly half heads?

## Ten coins

They began with ten coins and twenty throws. After each throw one of them counted the heads.

![Figure 1. Twenty throws of ten coins. Each dot is one throw. Five heads came five times.](figs/01-en.svg)

Five heads came five times out of twenty, which was not even half of the throws. "Bad luck," said Oliver. But luck can be calculated here. Ten coins fall in $2\cdot2\cdots2=2^{10}=1024$ ways, if one can tell the coins apart. The number of ways with five heads is the number of crews of five out of ten, and this stone lies on step $10$ in the middle, at place $5$:

$$\binom{10}5=252,\qquad \frac{252}{1024}\approx0.246.$$

So half heads comes in about one throw out of four, and five times in twenty throws is just what one should expect. The number $\binom{2n}n$ in the middle of an even step is called the **central binomial coefficient**. Oliver was right in one point: it is the largest number of its step. But largest is one thing, and most is another.

![Figure 2. Step 10 as a row of bars. The middle bar is the highest, and three quarters of all cases still lie beside it.](figs/02-en.svg)

## Why the middle is the largest

One can see it in the picture of step $10$. But a picture of one step says nothing about the next one, so Alice asked for a reason.

Go along the step from left to right and ask at each stone how the next one grows out of it. At place $4$ stands $210$, the number of crews of four. Each of these crews can take in one more person from the $6$ on the quay. That gives $210\cdot6=1260$ pairs of a crew and a new person. How often does each crew of five appear there? Each of its $5$ people can have been the last to come, so it appears $5$ times. And in fact $1260:5=252$. From $210$ to $252$ the number is multiplied by $\frac65$.

At every place one can count in this way. The upper number is the number of people on the quay, and the lower number is the size of the new crew.

| From place | To place | Factor | Number |
|---|---|---|---|
| $0$ | $1$ | $\frac{10}1$ | $1\to10$ |
| $1$ | $2$ | $\frac92$ | $10\to45$ |
| $2$ | $3$ | $\frac83$ | $45\to120$ |
| $3$ | $4$ | $\frac74$ | $120\to210$ |
| $4$ | $5$ | $\frac65$ | $210\to252$ |
| $5$ | $6$ | $\frac56$ | $252\to210$ |

The upper number falls and the lower number rises, so the factor gets smaller at each place. As long as more people stand on the quay than the new crew has, the factor is larger than $1$ and the stones grow. Then it is below $1$ for good, and they shrink. The change happens just once, and it happens in the middle.

![Figure 3. From stone to stone on step 10. Up to the middle each factor is larger than 1, and after it each factor is smaller.](figs/03-en.svg)

An odd step has no stone exactly in the middle. On step $9$ the factor from place $4$ to place $5$ is $\frac55=1$. So two stones share the first place there, $126$ and $126$.

::: {.verse}
**Fifty**

| A hundred coins, and I guessed right:
| No guess is better, day or night.
| I named the middle, fifty-fifty,
| The highest stone, and thought it thrifty.
| The coins came down. I lost my bread.
| "The best guess often fails," she said.
:::

## Two more coins

And with a hundred coins? Alice did not want to multiply numbers with thirty digits. She asked only what two more coins do to the chance.

Out of four tosses, $\binom42=6$ lists have half heads, and $6:16=0.375$. Out of six tosses there are $\binom63=20$, and $20:64\approx0.313$. The number of all lists has become four times as large. The middle stone could not quite keep up:

$$\frac{20}{64}=\frac6{16}\cdot\frac56.$$

Where does the $\frac56$ come from? The formula of Chapter 2 gives $\binom42=\frac{4\cdot3\cdot2\cdot1}{(2\cdot1)(2\cdot1)}$. For $\binom63$ there come two new factors above, $6\cdot5$, and two below, $3\cdot3$. With the factor $4$ for all lists one gets $\frac{6\cdot5}{3\cdot3\cdot4}$, and this is $\frac56$. For the next two coins it is $\frac{8\cdot7}{4\cdot4\cdot4}=\frac78$, and so it goes on. So one can write the chance of half heads as a product, for ten tosses for example

$$\frac12\cdot\frac34\cdot\frac56\cdot\frac78\cdot\frac9{10}=\frac{252}{1024}.$$

Each factor is smaller than $1$, so the chance falls with every two coins. But the factors come closer and closer to $1$. Perhaps the chance stops somewhere, at one in five for example?

The keeper wrote a second product under the first one, with fractions that fit between those of the first.

$$\frac23\cdot\frac45\cdot\frac67\cdot\frac89\cdot\frac{10}{11}$$

Each fraction below is a little larger than the one above it: $\frac23$ is larger than $\frac12$, $\frac45$ is larger than $\frac34$. So the second product is larger than the first. But multiply the two products with each other. Then the $2$ cancels the $2$, the $3$ the $3$, and so on up to the $10$. Only $\frac1{11}$ is left.

![Figure 4. The two products fit into each other. Only the first 1 and the last 11 are left.](figs/04-en.svg)

So the first product times itself is smaller than $\frac1{11}$. For a hundred tosses the same calculation ends at $\frac1{101}$. A number whose square is smaller than $\frac1{101}$ is smaller than $0.1$, because $0.1\cdot0.1=\frac1{100}$, and that is already more than $\frac1{101}$. For a million tosses the square is less than one millionth, and so the chance is less than one in a thousand. It falls below every limit.

| Tosses | Middle stone | All lists | Chance of half heads |
|---|---|---|---|
| $2$ | $2$ | $4$ | $0.5$ |
| $4$ | $6$ | $16$ | $0.375$ |
| $10$ | $252$ | $1024$ | $0.246$ |
| $20$ | $184\,756$ | $1\,048\,576$ | $0.176$ |
| $100$ | a number of $30$ digits | a number of $31$ digits | $0.080$ |

A machine worked out the last row. Exactly fifty heads out of a hundred comes in about eight cases out of a hundred, which is less than one time in twelve.

## So where are the others?

Oliver had lost his lunch, but he did not understand it yet. On the evening before, at the slate, the two had learned that nearly all crews of a hundred rowers have between forty and sixty people. Now only eight in a hundred should have fifty?

Both are true. There are $21$ numbers from $40$ to $60$, and they share the cases among themselves. Forty-nine heads has a chance of $0.078$, nearly as much as fifty. From $45$ to $55$ heads there are eleven stones, and together they have about $73$ cases out of a hundred.

![Figure 5. A hundred tosses. The orange bar is exactly fifty, and the bars from 45 to 55 hold about 73 of 100 cases.](figs/05-en.svg)

One can also say how large the middle stone is without a product. On step $2n$ it is about $4^n$ divided by the square root of $\pi n$, where $\pi$ is the number of the circle. For a hundred tosses this gives $0.0798$ instead of $0.0796$. What a circle is doing among coins must be taken on trust here. N1 Chapter 12 shows it.

## The road so far

![Figure 6. The best guess, and what it is worth.](figs/06-en.svg)

The keeper ate half of the lunch and gave the other half back, since half was what he had wanted. Fifty was still the best guess of all. Anyone who has to name exactly one number should name it, and should not put a lunch on it.

But Oliver had noted the coins of one throw one after the other, and now he looked at the order. There were six heads and four tails, and heads had been ahead from the first coin to the last. Is this what usually happens when one side wins with six to four?

## The mathematical secret

> **Definition.** The **central binomial coefficient** is $\binom{2n}n$, the number in the middle of step $2n$.
>
> **The largest number of a step.** For $0\le k<n$ we have
>
> $$\binom n{k+1}=\binom nk\cdot\frac{n-k}{k+1}.$$
>
> The factor is larger than $1$ as long as $k+1<n-k$, and it is smaller than $1$ as soon as $k+1>n-k$. So the numbers of a step grow up to the middle and then fall. If $n$ is even, the one number in the middle is the largest. If $n$ is odd, the two numbers in the middle are equal and largest.
>
> **Half heads.** In $2n$ tosses of a fair coin, with $n\ge1$, the chance of exactly $n$ heads is
>
> $$p_n=\frac{\binom{2n}n}{4^n}=\frac12\cdot\frac34\cdot\frac56\cdots\frac{2n-1}{2n}.$$
>
> **How fast it falls.** For $n\ge1$ we have
>
> $$\frac1{4n}\le p_n^2<\frac1{2n+1}.$$
>
> The right half is the calculation with the second product. The left half comes from a third product, $\frac12\cdot\frac23\cdot\frac45\cdots\frac{2n-2}{2n-1}$, which is not larger than $p_n$ and gives $\frac1{4n}$ when it is multiplied by $p_n$. For $n=50$ the two bounds say that the chance lies between $0.0707$ and $0.0996$. All chances are fractions with equally likely lists: the good lists stand above, and all lists stand below.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Factor from stone to stone | A crew takes in one more person | It gives the next stone without the steps above |
| Largest stone | The factor falls below $1$ just once | It finds the best guess |
| Central binomial coefficient | The highest bar | It counts the lists with exactly half heads |
| Product for the chance | Two more coins | It shows that the chance falls |
| Second product | Fractions that fit into each other | It shows that the chance falls below every limit |

## Think about it

1. In a family with four children, are two girls and two boys more likely than three of one kind and one of the other? Let girls and boys be equally likely.
2. On step $20$ the number in the middle is $184\,756=4\cdot11\cdot13\cdot17\cdot19$. Why must all prime numbers between $10$ and $20$ be in it?
3. Why is the largest of the eleven numbers on step $10$ at least $1024:11$, even if one knows nothing about the step but its sum?

::: {.answers}
**Answers.** 1. No. There are $16$ equally likely lists. Two and two happens in $6$ of them. Three girls and one boy happens in $4$, and three boys and one girl also in $4$, together $8$. The middle stone is the largest, but it stands against two others here. 2. Take the formula of Chapter 2: above stands $20\cdot19\cdots11$, and below stands $10\cdot9\cdots1$. The primes $11$, $13$, $17$ and $19$ stand above. Below there are only numbers up to $10$, and none of them can cancel such a prime. So they stay in the number. 3. If all eleven numbers were smaller than $1024:11$, then their sum would be smaller than $1024$. So at least one of them is as large as the average or larger, about $93$. The true number is $252$.
:::

## History notes

**A pamphlet in Latin.** Abraham de Moivre asked what happens to the middle numbers of a step when the step lies very far down. He printed his answer in a pamphlet, and it is dated 13 November 1733. In it stands the curve that people call the bell curve today. One constant he could give only as a number at first. James Stirling found out that a circle is hidden in it, namely the square root of $2\pi$, and de Moivre thanked him for that in the second edition of his book in 1738.

*Source: MacTutor, "Abraham de Moivre", https://mathshistory.st-andrews.ac.uk/Biographies/De_Moivre/*

**Primes in the middle stone.** In 1845 Joseph Bertrand conjectured that between a number $n$ from $2$ on and its double there is always a prime number. Pafnuty Chebyshev proved it in 1850. Later Paul Erdős found a short elementary proof as a student of eighteen in Budapest. The central binomial coefficient does the work in it, because all primes between $n$ and $2n$ divide this number, as on step $20$. If there were no such primes, the number would be too small for its place in the middle.

*Source: MacTutor, "Paul Erdős", https://mathshistory.st-andrews.ac.uk/Biographies/Erdos/*
