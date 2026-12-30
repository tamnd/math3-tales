---
title: The Carpenter's Workshop
form: 2
quote: "Please return the chalk in whole pieces."
by: "Notice on the inside of the workshop door"
---

The key turned twice, the door opened, and a smell of glue came out. On the workbench lay the string. The two friends had wound it up, and Euclid had unwound it. Beside it lay a pad of square paper, the coins of the village and a list in Hollakarr's writing: "Sweep. Feed cat. Floor for the small room, border as large as the middle???" She was up on the roof of her barn and would not be back before supper. Whoever has the key may try the things out.

## The laboratory

### 1. Eight strings

Hollakarr has drawn a circle of radius $1$ on the bench and has put a nail at its left end, in the point $(-1,0)$. A string goes out from there. Suppose that it rises by one step for two steps to the right, so its slope is $\frac12$. It meets the circle again in $(\frac35,\frac45)$, and there comes the second nail. Multiply its two numbers by $5$, and you have a frame that you know: $3,4,5$. The two legs are the way to the right and the way up, and the long side is the radius.

So each string with a fraction as its slope gives a nail, and each nail gives a frame. Here are eight slopes. Before you pull a string, say how many different frames you expect. A frame that only lies on its other leg is still the same frame, so $4,3,5$ counts as $3,4,5$.

::: {.play #string-and-frame}
![](figs/01-en.svg)

**Eight strings: how many different frames?** Say your guess aloud and choose it. Then pull the strings one after the other.

On paper it goes like this. Take the slopes $\frac12,\frac13,\frac23,\frac15,\frac14,\frac35,\frac34,\frac17$. Write a slope as $\frac nm$, and work out $m^2-n^2$, $2mn$ and $m^2+n^2$. If the three numbers have a common divisor, take it out. Write down the frame, and tick it if you had it before.
:::

This is what comes out. Read it after your guess.

| Slope | Nail | Its partner | Nail of the partner | Frame of both |
|---:|---|---:|---|---|
| $\frac12$ | $(\frac35,\frac45)$ | $\frac13$ | $(\frac45,\frac35)$ | $3,4,5$ |
| $\frac23$ | $(\frac5{13},\frac{12}{13})$ | $\frac15$ | $(\frac{12}{13},\frac5{13})$ | $5,12,13$ |
| $\frac14$ | $(\frac{15}{17},\frac8{17})$ | $\frac35$ | $(\frac8{17},\frac{15}{17})$ | $8,15,17$ |
| $\frac34$ | $(\frac7{25},\frac{24}{25})$ | $\frac17$ | $(\frac{24}{25},\frac7{25})$ | $7,24,25$ |

Eight strings and only four frames. All eight nails are different, as they must be. But each frame can stand on its shorter leg or on its longer leg, and so it gets two nails. Can you see from a slope which one its partner is? Put $m+n$ and $m-n$ in the places of $m$ and $n$, and multiply out:

$$\begin{gathered}(m+n)^2-(m-n)^2=2\cdot 2mn\\ 2(m+n)(m-n)=2\cdot(m^2-n^2)\end{gathered}$$

These are the two old legs, doubled, and they have changed places. So the partner of $\frac nm$ is $\frac{m-n}{m+n}$. For $\frac12$ this gives $\frac{2-1}{2+1}=\frac13$. When you made frames without a string, you were told to take one even and one odd number, and now you see what would happen otherwise. With two odd numbers you get a frame that you already have, twice as large.

Could a slope be its own partner? Then both legs would be equal, and two such frames would make a square door with a whole brace. There is none, and the next experiment lets you feel it with your fingers.

### 2. The corner that finds the mistake

You need a square sheet with sides of $12$ centimetres, and a ruler. Fold it once from corner to corner. Now you have a triangle with a right angle and two legs of $12$ centimetres. Measure the long side. The ruler says $17$, and it looks exact. Is it? Do not measure again. Fold, and calculate along.

Fold one leg onto the long side. In the corner a small triangle stays uncovered, of the same shape as the large one. From the cellar we know a rule for its lengths. If the legs are $q$ and the long side is $p$, the small one has the legs $p-q$ and the long side $2q-p$. Do the same with the small one, as long as your fingers can. For each fold, write down what the rule says if you start with $12$ and $17$.

![Figure 1. The four corners as the paper gives them, in their true size to each other. Below each stand the legs and the long side by the rule. The last one is drawn again, larger, with the numbers of the rule.](figs/02-en.svg)

| Corner | Legs by the rule | Long side by the rule | Legs of the paper | Long side of the paper |
|---|---:|---:|---:|---:|
| the sheet | 12 | 17 | 12 | 16.97 |
| first fold | 5 | 7 | 4.97 | 7.03 |
| second fold | 2 | 3 | 2.06 | 2.91 |
| third fold | 1 | 1 | 0.85 | 1.21 |

The paper does everything right. Each corner is half of a square, down to the last one. It is the numbers that go wrong. At the start the $17$ is too long by a third of a millimetre, and no eye finds it. After three folds the rule claims a corner with two legs of $1$ and a long side of $1$. That is nonsense, as you can see from the other side of the room. The rule has made no mistake either. It only passed on the one that was in the $17$. The mistake grew, while the corner became smaller.

This is the stair into the cellar once more, used as a magnifying glass. Any other pair of whole numbers comes to a bad end too, for whole numbers cannot become smaller for ever, and the corners of a true square can.

### 3. As much border as middle

Now the last line on Hollakarr's list. A floor is laid with square tiles. The tiles along the walls are dark, those in the middle are light. She wants as many dark ones as light ones. Take squared paper, draw a rectangle, colour the squares at the edge, and count. With $5$ by $7$ you get $20$ dark and $15$ light. With $7$ by $7$ it is $24$ and $25$, so near! How many floors do you think there are with as many dark tiles as light ones?

![Figure 2. Three floors. The first has too many dark tiles, the second misses by one, the third is one of those that fit.](figs/03-en.svg)

Let the floor be $a$ by $b$ tiles. The border has $2a+2b-4$ tiles, because each corner may be counted only once. It should be half of all the tiles, so $ab=2(2a+2b-4)$. Bring all to one side, and you get $ab-4a-4b+8=0$. This looks like nothing much. But it is almost a product, only $8$ is missing. Add $8$ on both sides:

$$(a-4)(b-4)=8$$

Now it is a question about the divisors of $8$. The pairs are $1\cdot8$ and $2\cdot4$, and they give the floors $5$ by $12$ and $6$ by $8$. Two negative factors would make one side of the floor $3$ and the other $-4$, or $2$ and $0$, and nobody wants to stand on that. So there are two floors, out of endlessly many rectangles, and no third one will ever be found. Hollakarr took $6$ by $8$.

## Puzzles

The first ones are easy. Paper is enough for all of them.

1. The shop has brought in a third coin. Now there are coins of $6$, $10$ and $15$, and nothing comes back over the counter. Which is the largest price that nobody can pay?
2. An old riddle about Diophantus says: he was a boy for a sixth of his life. After one twelfth more he grew a beard, and after one seventh more he married. Five years later he had a son. The son lived half as long as his father, and the father died four years after the son. How old did he become? Try to find it without an equation.
3. Find all frames with a leg of $12$, the ones that are not primitive as well.
4. Pull a string with the slope $\frac25$ from $(-1,0)$. Which frame do you get, and which is the partner slope?
5. Can you add three cubes and get $40$? Negative numbers may be cubed too. Look at the remainders by $9$.
6. Which powers of $2$ are one below a square?
7. Show that $x^3+2y^3=4z^3$ has no solution in whole numbers except $0,0,0$. Ask which of the three numbers are even.
8. Oliver has typed $3987^{12}+4365^{12}$ into a calculator, and then $4472^{12}$. Both times it shows $6.397665635\cdot10^{43}$. "Fermat was wrong," he says. Show without a calculator that the two numbers are not equal.

::: {.answers}
**Answers.**

1. It is $29$. All prices from $30$ to $35$ can be paid: $15+15$, $15+10+6$, $10+10+6+6$, $15+6+6+6$, $10+6+6+6+6$ and $15+10+10$. One more coin of $6$ each time gives all higher ones. But $29$ is odd, so it needs an odd number of coins of $15$, that is, one. Then $14$ is left for $6$ and $10$, and that cannot be done without change.
2. He became $84$. A life that can be divided by $12$ and by $7$ is a multiple of $84$, if all parts are whole years, and $168$ is too much for anybody. Check it: $14+7+12+5+42+4=84$. With an equation, all the parts of his life leave $\frac{9}{84}$ for the $5+4=9$ years.
3. If $12$ is a leg, then $c^2-b^2=(c-b)(c+b)=144$. Both factors must be even: $2\cdot72$, $4\cdot36$, $6\cdot24$, $8\cdot18$. The frames are $12,35,37$, then $12,16,20$, then $9,12,15$ and $5,12,13$.
4. With $m=5$ and $n=2$ it is $21,20,29$. The partner is $\frac{5-2}{5+2}=\frac37$.
5. No. A cube leaves $0$, $1$ or $8$, and $8$ is as good as $-1$, for $8=9-1$. Three of them give something between $-3$ and $3$. But $40=36+4$ leaves $4$, and that is the same as $-5$.
6. Only $8=9-1$. From $x^2-1=2^k$ comes $(x-1)(x+1)=2^k$. So both factors are powers of $2$, and they differ by $2$. Only $2$ and $4$ do that. (The power $2^0=1$ is no use, for $2$ is no square.)
7. $x^3=4z^3-2y^3$ is even, so $x=2u$. Put it in and divide by $2$: $4u^3+y^3=2z^3$. So $y$ is even, $y=2v$, and after dividing again, $2u^3+4v^3=z^3$. So $z$ is even as well, $z=2w$. Divide by $2$ once more, and $u^3+2v^3=4w^3$ stands there. The halves are again a solution. Then their halves are too, and so on for ever. Only $0$ can bear that.
8. The digits of $3987$ add up to $27$ and those of $4365$ to $18$, so $9$ divides both numbers, and also the sum of their powers. The digits of $4472$ add up to $17$, so not even $3$ divides it, nor its power. The calculator shows ten digits, and the numbers have $44$.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| Can I pay $c$ with coins of $a$ and $b$? | If and only if $\gcd(a,b)$ divides $c$ | Only if coins may come back |
| How do I prove "never"? | Remainders, size, factors, or a stair that goes down | A long search in vain proves nothing |
| Which frames are there? | $m^2-n^2$, $2mn$, $m^2+n^2$, and multiples | Two odd numbers give an old frame, doubled |
| Is there a right triangle with a square area? | No. We took this from the handbook | Sides that are fractions do not help either |
| How do I get from one point to all? | A string with each rational slope | The equation must have degree $2$, and the first point must exist |
| When is there a first point? | Ask the signs and the prime divisors | With cubes all tests can be passed in vain |
| When does a square and a two make a cube? | $25+2=27$, and never again | The new numbers must split in one way only |
| Can two $n$-th powers make an $n$-th power? | Not from $n=3$ on | The whole proof is far longer than this chapter |

::: {.verse}
**Before Supper**

| I pulled a string, I pulled one more,
| I got the frame I had before.
| I folded paper, small, then less,
| Till one and one made one. A mess!
|
| I laid a floor of six by eight,
| Then it was done, and it was late.
| The cat has gone to sleep on three
| Good proofs that were not signed by me.
|
| So count the chalk and lock the door,
| And leave one sum upon the floor.
| The next to come will find it there
| And sit down on it, or a chair.
:::

## The next door

Before he locked up, Oliver read through all the answers once more, and he noticed who had been in the way each time. The number $2$ had refused the hinge. The number $3$ had kept each nail out of the second window. With $23$ the plan of Lamé had gone wrong, and of all the exponents beyond $4$ only the primes had needed a proof of their own. "It is always the same people," he said.

So he wrote them on the workbench with chalk, one after the other: $2,3,5,7,11,13$. In the beginning they stand close together. Behind $113$ he had to wait for a long time. Thirteen numbers went by, and each of them could be divided, until $127$ came at last.

![Figure 3. The numbers up to 130. The primes are dark. Between 113 and 127 thirteen numbers go by without one.](figs/04-en.svg)

Hollakarr looked in at the door, saw her bench full of numbers, and said that she would plane it off tomorrow. Professor Abel asked her to wait one more day. He put his finger on the empty stretch behind $113$. The primes stand behind many of these answers. How far is it from one to the next?
