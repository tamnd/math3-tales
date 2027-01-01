---
title: Two Nights Ahead
form: 2
quote: "I am not late. I am early for a train, and they are still working out how late it will be."
by: "The carter, on the platform"
---

Nineteen children need four benches, and four benches need a cart. The carter had brought a list. It said: benches four, jam sandwiches fifty-seven, place, and behind the word "place" there was nothing.

It was still Monday. On Wednesday morning the smallest class of the school wanted to eat its breakfast beside a fresh print of the tiger. The benches had to be on their way tomorrow at dawn, before anybody could look through the telescope. So the carter needed one word now, and between now and Wednesday's print lay two nights.

He knew what could happen in one night, for the new table hung on the wall of the tower. After a night in the garden the tiger stays there with $\frac12$ and goes to each of the four other places with $\frac18$. From the tea house, the kite loft, the orchard or the ferry it goes to the garden with $\frac13$, and to each of its two neighbours on the ring with $\frac13$. This morning the print had been in the garden.

![Figure 1. Monday is known. All the lines are possible steps, and the question stands on the right.](figs/01-en.svg)

"The garden tonight is one half," said Oliver, "and the garden again tomorrow is one half of that. So for Wednesday it is one quarter. Then three quarters say that it is somewhere else, and I wouldn't send four benches after one quarter."

## The tiger may go out and come home

Alice looked at the lines in the picture. Oliver had followed one of them, straight along the top. But the tiger can also leave the garden tonight and return tomorrow. It can spend the night between at the tea house, or at any other place, and on Wednesday nobody will see from the print where it has been on Tuesday.

She wrote down each way to the garden, with the place in between:

| Tuesday at | Monday to Tuesday | Tuesday to Wednesday | both |
|---|:---:|:---:|:---:|
| the garden | 1/2 | 1/2 | 1/4 |
| the tea house | 1/8 | 1/3 | 1/24 |
| the kite loft | 1/8 | 1/3 | 1/24 |
| the orchard | 1/8 | 1/3 | 1/24 |
| the ferry | 1/8 | 1/3 | 1/24 |

In each row she multiplied, since both steps have to happen. The five rows exclude each other, because on Tuesday the tiger is in only one place. So she could add them:

$$\tfrac14+4\cdot\tfrac1{24}=\tfrac5{12}$$

Oliver had found the first row and had lost the other four. In the same way they worked out the orchard. From the garden straight to the orchard and by way of the garden it is $\frac12\cdot\frac18=\frac1{16}$. By the kite loft it is $\frac18\cdot\frac13=\frac1{24}$, and by the ferry the same. By the tea house there is no way, and from the orchard to the orchard there is none either. The sum is $\frac7{48}$. The three other places on the ring get the same number, because the map looks the same from each of them. And $\frac5{12}+4\cdot\frac7{48}=1$, so nothing is missing.

![Figure 2. Left: five ways lead back to the garden. Right: only three ways lead to the orchard.](figs/02-en.svg)

"Garden," said Alice to the carter. He wrote the word behind "place", licked the pencil, and asked if five twelfths was a lot. It was more than twice as much as any of the others had. It was also less than a half, and she told him that too.

## One row, one column

Then Alice noticed what her pencil had been doing. For the garden it had walked along the first row of the table, which says where tonight can lead. At the same time it had walked down the first column. There stand the chances to reach the garden from each place in between. It had multiplied the numbers that belonged together, and added up. For the orchard it was the same row, with the column of the orchard.

Readers of the book on linear algebra have seen this movement. It is called the product of two tables, and here the table is multiplied by itself. The table for one night is $P$, so the table for two nights is $P\cdot P$, or $P^2$.

![Figure 3. A row of the first table and a column of the second one make one cell of the product.](figs/03-en.svg)

Murloda wanted to have the whole table for the wall. To keep it tidy they wrote all numbers in parts of 144:

| Two nights, in 144ths | garden | tea house | kite loft | orchard | ferry |
|---|---:|---:|---:|---:|---:|
| **from the garden** | 60 | 21 | 21 | 21 | 21 |
| **from the tea house** | 56 | 38 | 6 | 38 | 6 |
| **from the kite loft** | 56 | 6 | 38 | 6 | 38 |
| **from the orchard** | 56 | 38 | 6 | 38 | 6 |
| **from the ferry** | 56 | 6 | 38 | 6 | 38 |

Oliver had offered to do this alone, and quickly. "Squared," he had said, "is squared." He had taken the old table and squared each number in it. Then Murloda, who trusts no row before she has added it, put her pen under the first one. One quarter and four times $\frac1{64}$ make $\frac5{16}$. She looked at him over her glasses and asked where the tiger was with the other eleven sixteenths. Oliver went to the window. In the whole town he could see no place for it.

What had he done wrong? For the garden his square, $\frac14$, is the first of the five ways, and the other four are missing. For the orchard his square, $\frac1{64}$, is no way at all, because it takes the step from the garden to the orchard twice. A mistake like this shows at once if one adds up the row.

::: {.verse}
**Eleven Sixteenths**

| He squared each number, cell by cell,
|     And pinned them in a row.
| Five parts hung there. As she could tell,
|     Eleven did not show.
|
| They searched the gong, they searched the stair,
|     They searched the coffee pot.
| The tiger had gone here and there
|     By roads the boy forgot.
|
| So take each road, the straight, the bent,
|     And add them as you go.
| Then all the chance that you have sent
|     Comes home in every row.
:::

## Four nights are twice two

Now the headmaster's wish came up the stairs. If Wednesday went well, the other classes would like to come as well, on Friday. That is four nights after this Monday.

Must one draw all paths with three places in between? There are $5\cdot5\cdot5=125$ of them for each goal. But four nights are two nights and then two nights more. In the middle, on Wednesday, the tiger is in one of the five places. The table for the first half is on the wall, and the table for the second half is the same one, because the rule does not ask what day it is or what came before. So one row and one column are enough again. The row of the garden has $60$ and four times $21$. The first column has $60$ and four times $56$. And $\frac{56}{144}$ is $\frac7{18}$:

$$\tfrac5{12}\cdot\tfrac5{12}+4\cdot\tfrac7{48}\cdot\tfrac7{18}=\tfrac{173}{432}\approx0.400$$

In general, to go $m+n$ nights one stops in the middle, after $m$ nights, and adds over all places where one may be standing. In formulas this is $P^{m+n}=P^m\cdot P^n$. It is named after Chapman and Kolmogorov.

Alice was curious and made a list. This is the chance to find the tiger in the garden, first for a Monday print in the garden, and then for a Monday print at the tea house:

| After | 1 night | 2 nights | 3 nights | 4 nights |
|---|---:|---:|---:|---:|
| Start in the garden | 0.5000 | 0.4167 | 0.4028 | 0.4005 |
| Start at the tea house | 0.3333 | 0.3889 | 0.3981 | 0.3997 |

![Figure 4. The chance of the garden after one to four nights, for two starts. The scale begins at 0.30.](figs/04-en.svg)

The two rows run towards each other. For Friday it hardly matters any more what the word was on Monday. We shall come back to this in tale 12.7.

## If one does not know where it starts

"And what if you have not seen the print yourself?" asked Murloda. She turned back to a day in March. That morning the telescope had been wet, and all she could write was "kite loft or orchard, one as likely as the other".

Then the start is itself a row of five chances, $(0,\ 0,\ \frac12,\ \frac12,\ 0)$. The chance of each place on the next morning is again a sum over all places from which one can come. The garden gets $\frac12\cdot\frac13$ from the kite loft and $\frac12\cdot\frac13$ from the orchard, together $\frac13$. The tea house is a neighbour of the kite loft only, so it gets $\frac12\cdot\frac13=\frac16$. This is the product of the row with the table, and the row stands on the left:

$$\bigl(0,\ 0,\ \tfrac12,\ \tfrac12,\ 0\bigr)\cdot P=\bigl(\tfrac13,\ \tfrac16,\ \tfrac16,\ \tfrac16,\ \tfrac16\bigr)$$

For $n$ nights one multiplies by the table $n$ times.

## Not for the ferry

Oliver still had his book of the ferry from the morning, and he wanted to give the ferryman a table for half an hour. In a quarter of an hour the boat gets from the town bank to the middle for sure, and from the middle to one of the two banks, each about half of the time. He multiplied, properly now, and found that a boat that lies at the town bank is there again half an hour later with $\frac12$, and at the far bank with $\frac12$.

The ferryman read this and asked what he was doing wrong, since he had been at the far bank every single time.

He was doing nothing wrong. In the second step Oliver had used the row "middle", as if it did not matter how the boat had come there. For the tiger this is allowed, because it has the Markov property. The boat in the middle remembers its direction. Two tables can always be multiplied, but only for a Markov chain can you rely on the product.

![Figure 5. Half an hour after the town bank. The product says one half and one half. The boat is always at the far bank.](figs/05-en.svg)

## The road so far

![Figure 6. From one night to many.](figs/06-en.svg)

On Wednesday at seven the fog drew its breath. The benches stood in the garden, and nineteen children stood on the benches, because the grass was wet. They looked for the print under each bush. Then a hand waved from the tower, and it pointed to the south. The tiger had been in the orchard.

Nobody had made a mistake. If you have to choose one place two nights ahead, the garden is the best one, and all the same it will be the wrong one seven times out of twelve. A small girl read aloud what the sign on the garden gate had been saying the whole time: "The tiger is probably not here." Then they ate the sandwiches, and the headmaster was sent a crust.

::: {.verse}
**Breakfast in the Garden**

| Two nights, one word, a cart to load:
| We added up each single road.
| The straight one, and the four that bend,
| And found the garden in the end.
| The best of five was what we chose.
| The tiger slept in apple rows.
| But jam is jam, and grass is wet,
| And we have not been eaten yet.
:::

The small girl went on looking at the sign. Her brother, she said, knew all about the tiger. He knew for certain that it goes to the orchard only on Wednesdays, and that it can never be there on a Thursday.

Alice wanted to say that this was nonsense. Then she thought of a clock, and she was not so sure. Can there be a walk that gets to some places only on certain days, or never at all?

## The mathematical secret

> Let $P$ be the transition matrix of a Markov chain. The table for $n$ nights is $P^n$, the product of $n$ factors $P$:
>
> $$\mathbb P(X_n=j\mid X_0=i)=P^n(i,j).$$
>
> **Two steps:** $P^2(i,j)=\sum_kP(i,k)\,P(k,j)$, where $k$ runs over all places in between.
>
> **Chapman and Kolmogorov:** $P^{m+n}(i,j)=\sum_kP^m(i,k)\,P^n(k,j)$ for all $m,n\ge0$. Here $P^0$ is the table with $1$ on the diagonal and $0$ elsewhere.
>
> **A start with chances:** if the row $\mu$ holds the chances $\mu(i)=\mathbb P(X_0=i)$, then the row for $X_n$ is $\mu P^n$.

How to read the signs: $P^n(i,j)$ is the number in row $i$ and column $j$ of the table $P^n$. It is not the $n$-th power of the number $P(i,j)$. The sign $\sum_k$ says "add this up for each place $k$". The Greek letter $\mu$, read "mew", is a row of chances with the sum $1$.

The reason for the second line is the law of total probability from Chapter 2. One splits by the place $k$ after $m$ steps. From $k$ on the walk starts afresh, by the Markov property, and that is where the factor $P^n(k,j)$ comes from.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Sum over the place in between | Five ways back to the garden | Look two nights ahead |
| Product of tables | One row, one column | Do this for all places at once |
| Sum of a row | Eleven sixteenths of a tiger | Find a mistake at once |
| Chapman and Kolmogorov | Four nights are twice two | Take big steps |
| A row for the start | "Kite loft or orchard" | Go on without knowing the start |

## Think about it

1. This morning the print is at the tea house. Why is the orchard in two nights so much more likely than the kite loft, which is nearer? Look at the ways.
2. In the table for two nights, the row of the tea house and the row of the orchard are the same. Why?
3. How many multiplications of tables do you need for sixteen nights?

::: {.answers}
**Answers.** 1. To the orchard there are three ways: by the garden with $\frac13\cdot\frac18=\frac1{24}$, by the kite loft with $\frac19$ and by the ferry with $\frac19$. Together this is $\frac{19}{72}$. To the kite loft there is only the way by the garden, with $\frac1{24}=\frac3{72}$. If the tiger goes straight to the kite loft on the first night, it cannot stay there for the second. And if it goes to the ferry, the kite loft lies opposite, too far for one night. 2. From both of them the first night leads to the garden, the kite loft or the ferry, each with $\frac13$. After one night the chances are the same, so they are the same from then on. 3. Four. From $P$ one gets $P^2$, from this $P^4$, then $P^8$ and $P^{16}$. For a thousand nights fewer than twenty are enough.
:::

## History notes

**On the way to a lake.** In the summer of 1929 Andrei Kolmogorov and Pavel Aleksandrov went down the Volga by boat and then crossed the Caucasus to Lake Sevan in Armenia. There Aleksandrov worked on a book about topology, and Kolmogorov worked on Markov processes whose states and times have no gaps. His results were published in 1931.

*Source: MacTutor, "Andrey Nikolaevich Kolmogorov".*

**The man on the bicycle.** Sydney Chapman studied the gases, the northern lights and the magnetic field of the Earth. He was a keen cyclist. In 1939 he had to go from Montreal to a scientific meeting in Washington, and he went there by bicycle.

*Source: MacTutor, "Sydney Chapman".*
