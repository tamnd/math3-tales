---
title: The Two Prices Meet
form: 2
quote: "My smallest coin is a penny. My smallest doubt is a good deal smaller."
by: "Professor Abel, with his purse on the table"
---

The paper of the Road Office had one line for the price, and two people stood ready to fill it in. Alice had the price from inside: she lays boards on the meadow, as deep as each strip allows without touching the river, and at $3$ crowns for $100$ square metres the boards have a price. Mrs Rood had the price from outside, from the sheets that hide the whole meadow. The rule at the foot of the paper said that nobody may sign unless both prices are the same.

"Then we need more posts," said Oliver. They had them in the cart. They cut the meadow into ten strips of equal width, then into a hundred, then into a thousand, and in the evening they were still not allowed to sign.

| Strips | Price of the boards | Price of the sheets | Difference |
|---:|---:|---:|---:|
| 10 | 145.50 | 175.50 | 30 |
| 100 | 158.505 | 161.505 | 3 |
| 1000 | 159.85005 | 160.15005 | 0.30 |

With $n$ equal strips the difference is $\frac{300}n$ crowns, and this is never zero. Unequal strips do not help either, because the meadow gets deeper all the way, and so in each strip the sheet is deeper than the board. No row of posts will ever make the two prices the same. And still one feels that there is only one price here. What does this feeling mean?

## Two crowds on one line

Mrs Rood drew a line for the prices. She put an orange dot at the price of the boards for each row of posts, and a blue dot at the price of the sheets. The last tale showed why no orange dot lies to the right of any blue one: for two rows of posts one takes all the posts together.

![Figure 1. Prices from inside in orange and from outside in blue, for six rows of posts. The two crowds never mix.](figs/01-en.svg)

In this meadow there is no last orange dot. Whichever you take, more posts bring another one farther right. But the orange crowd has walls in front of it: each blue dot is a number that no orange dot exceeds. Chapter 1 took on trust, as a property of the numbers, that among all such walls there is one that stands farthest to the left. It is the least number that no orange dot exceeds. We call it **the best price from inside**, because the boards can come as near to it as one likes. In the same way there is a greatest number that no blue dot falls below, and this is **the best price from outside**.

![Figure 2. The crowd from inside has no last dot, but it has a nearest wall. It is the least number that none of these dots exceeds.](figs/02-en.svg)

So there are two numbers now in place of two crowds, and the best price from inside is not larger than the best price from outside. For take any blue dot. No orange dot exceeds it, so this blue dot is one of the walls. The best price from inside is the nearest wall, so it is at most as large as this blue dot. The same is true for each blue dot. So no blue dot falls below the best price from inside. And the best price from outside is the greatest number that no blue dot falls below.

Two cases are left. Either there is a gap between the two numbers, and then nobody can say what the land is worth. Or the two numbers are the same.

![Figure 3. Above, a gap stays between the two crowds, however many posts one takes. Below, the crowds have the same wall. Only then does the land have one price.](figs/03-en.svg)

**The two prices meet if the best price from inside is equal to the best price from outside.** No single row of posts has to bring the two together.

## The bet

But how does one find this out? Nobody can write down all rows of posts and look for the wall. Professor Abel had a way, and it was a bet. "I name a difference," he said, "and you find me posts for which the two prices are closer together than that."

He named one crown. Alice knows the rule $\frac{300}n$, so she took $301$ strips. He named one penny, which is a hundredth of a crown. She took $30{,}001$ strips. Below the penny there are no coins, and Oliver reached for the pen. But the professor went on and named a tenth of a penny.

| Difference named | Equal strips that are enough |
|---:|---:|
| 1 crown | 301 |
| 0.01 crowns | 30,001 |
| 0.001 crowns | 300,001 |

![Figure 4. The doubt for 4, 8 and 16 strips, between the boards and the sheets. Pushed together it is one column, half as wide each time.](figs/04-en.svg)

Why was he not content with the penny? Suppose that he had stopped there. Then there could still be a gap of half a penny between the two best prices, and he would never have noticed. But suppose that Alice wins **for each difference that he can name**. Then there is no gap. For a gap would have some width, half a penny, say. All orange dots lie on its left and all blue ones on its right, so for each row of posts the two prices would differ by at least half a penny. He would only have to name a quarter of a penny, and Alice would lose. So whoever wins every time has shown that the two prices meet.

The order of the two moves matters. First he names the difference, and then she looks for the posts. If she had to put up her posts first, once and for all, she would lose at once: with $301$ strips there stays a difference of almost a crown, and he would name a penny. She does not need one row that serves for all his numbers.

![Figure 5. The bet in the right order and in the wrong order. In the right one Alice answers a number that she knows.](figs/05-en.svg)

## The bet is fair

Is it perhaps too much to ask? Could there be land where the two best prices are the same, and Alice loses all the same? No, and here the third row of posts comes back.

Say that both best prices are $160$ crowns, and that he names one crown. Alice allows half a crown on each side of $160$. The number $159.50$ is less than the best price from inside, so it is not a wall: some orange dot lies to the right of it. This gives a first row of posts. In our meadow $300$ equal strips will do, for their boards cost $159.5006$ crowns. And $160.50$ is more than the best price from outside, so some blue dot lies to the left of it. This gives a second row. Here $300$ strips are not quite enough, because their sheets cost $160.5006$, but $301$ are. The two rows have only the first and the last post in common, and neither of them has to be good on both sides. Now take all the posts together. The boards do not get smaller and the sheets do not get larger, so now both prices lie between $159.50$ and $160.50$. They differ by less than a crown. In the same way she halves each other number that he names, and she wins against it.

![Figure 6. The same for another piece of land, where the two rows differ more. One row is good from inside, another from outside. All posts together are good from both sides.](figs/06-en.svg)

So the bet and the two best prices say the same thing, once with posts that one can show and once with numbers that nobody has to look for. In the tales to come we shall use the bet.

## A sign for the price

From here on we speak only of land with a bounded depth, because otherwise no sheet would be long enough. When its two best values are equal, the land is called **integrable**, and the common value is its **integral**. The integral of our meadow is its area, $5333\frac13$ square metres. The price is only this number times $\frac3{100}$, so the two prices meet exactly when the two measures of the area do. The sign for the integral still shows where it comes from. One adds up strips, and each strip has a depth times a small width. Of the word "sum" only a long S is left, and it is written like this: $\int$.

$$\int_0^{100}\Big(20+\frac{x^2}{100}\Big)\,dx=5333\tfrac13.$$

Read it as: from $0$ to $100$, add up depth times width of strip. At the bottom stands where the road begins, at the top where it ends. In Figure 7 the depth at the place $x$ is written $f(x)$ for short. The $dx$ stands for the width of a strip along $x$. It tells us which letter runs along the road, and this letter may have any name. If one calls the metres from the gate $t$, one gets the same meadow.

![Figure 7. The parts of the sign. The long S says "add up", the depth is the height of a strip, and dx recalls its width.](figs/07-en.svg)

The bet says that there is one number. It does not say which. That it is $5333\frac13$ comes from the cubes of the first tale: there we saw that this number lies between the boards and the sheets for each number of equal strips, and between two crowds that meet there is room for one number only. At $3$ crowns for a hundred square metres it makes $160$ crowns. For a straight strip of land $20$ metres deep it is simpler. Its board and its sheet are the same rectangle, already with two posts, and the price is $60$ crowns without any bet.

Mrs Rood wrote $160$ and took off her hat to the paper. The professor counted the coins and looked at his table once more. Each further digit had cost ten times as many posts. The bet is a good proof, but a slow way to work out a price.

::: {.verse}
**The Bet**

| "A crown," he said. She set her posts
| And left them less than that apart.
| "A penny, then." She sent the cart
| For all the timber on the coasts.
|
| "And less than that?" "Then tell me what.
| I have to know before I go.
| First comes your number, high or low,
| And then the posts, and then the plot."
|
| No row of posts makes both the same.
| But if a gap were left, he'd say
| Half of its width, and win the day.
| He never won in all the game.
:::

## The road so far

![Figure 8. Two crowds give two numbers. Whether these are equal is found out with the bet, and which number it is needs a reason of its own.](figs/08-en.svg)

The next morning a letter came from the Road Office. There are more meadows along the Long River, said the letter, some with hills and some with steps, and for most of them nobody has a formula like $\frac{300}n$. Must Alice begin the bet anew for each of them, or can one see from the shape of a meadow that she will win?

## The mathematical secret

> **The integral.** Let $f$ be bounded on $[a,b]$. The **lower integral** $L(f)$ is the supremum of all lower sums $L(f,P)$, and the **upper integral** $U(f)$ is the infimum of all upper sums $U(f,P)$. For each partition $P$,
>
> $$L(f,P)\le L(f)\le U(f)\le U(f,P).$$
>
> If $L(f)=U(f)$, then $f$ is **integrable** in the sense of Riemann, and the common value is the integral
>
> $$\int_a^bf(x)\,dx.$$
>
> **Riemann's criterion.** A bounded function $f$ on $[a,b]$ is integrable if and only if for each $\varepsilon>0$ there is a partition $P$ with
>
> $$U(f,P)-L(f,P)<\varepsilon.$$
>
> **Limits of sums.** If $P_1,P_2,P_3,\ldots$ are partitions with $U(f,P_n)-L(f,P_n)\to0$, then $f$ is integrable, and both $L(f,P_n)$ and $U(f,P_n)$ have the integral as their limit.

How to read the signs: $\varepsilon$ is the difference that is named, a positive number as small as somebody likes. $P$ may depend on $\varepsilon$. $\int_a^b$ reads "the integral from $a$ to $b$". The supremum is the least number that no element of a set exceeds, the infimum the greatest number that none falls below.

Why the last line is true: the integral lies between $L(f,P_n)$ and $U(f,P_n)$. So each of the two is no farther from it than $U(f,P_n)-L(f,P_n)$, and this goes to $0$.

If $f$ is constant with the value $c$, each lower and each upper sum is $c(b-a)$, and so is the integral. For $f(x)=x^2$ on $[0,1]$ and $n$ equal pieces the difference of the sums is $\frac1n$, and $\int_0^1x^2\,dx=\frac13$. All this is only for bounded functions, because the others have no lower or no upper sums.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Lower and upper integral | The nearest wall in front of a crowd | Turn all rows of posts into two numbers |
| Integrable | Two crowds with one wall | Say when a crooked thing has an area |
| Riemann's criterion | A bet: you name, I find posts | Prove it with one row for each number |
| The order of the moves | First the penny, then the posts | Not to ask one row to serve for all |
| $\int\ldots dx$ | A long S over many thin strips | Write the area, the price, the way |

## Think about it

1. For some land and some row of posts the boards cover $237$ square metres and the sheets $238$. The land is integrable. What do you know about its integral?
2. Alice wins the bet for one crown, for half a crown and for a penny. Is the land integrable?
3. A triangle has the depth $x$ from $x=0$ to $x=1$. With $n$ equal strips the boards make $\frac12-\frac1{2n}$ and the sheets $\frac12+\frac1{2n}$. How many strips win against a hundredth? And what is $\int_0^1x\,dx$?

::: {.answers}
**Answers.** 1. It lies between $237$ and $238$. So $237.5$ is wrong by at most half a square metre. 2. Nobody can tell yet. A gap of half a penny could still be there. She must have an answer for each positive number. 3. The difference is $\frac1n$, so $101$ strips are enough. The same works for each number, so the triangle is integrable. The number $\frac12$ lies between all these boards and sheets, so the integral is $\frac12$, as it must be for half a square.
:::

## History notes

**A long S.** On 29 October 1675 Gottfried Wilhelm Leibniz wrote in a manuscript that he did not publish: "Utile erit scribi $\int$ pro omnia", it will be useful to write $\int$ for *omnia*. Until then he had put "omn.", short for *omnia*, "all", in front of what he wanted to add up. In the same sentence he explained that the new sign stands for the *summa*, the sum. About two weeks later, on 11 November, he wrote $dx$ after it for the first time. Both manuscripts were first published by Gerhardt.

*Source: J. Miller, "Earliest Uses of Symbols of Calculus", MacTutor History of Mathematics Archive.*
