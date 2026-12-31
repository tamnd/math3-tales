# Plan: The Road That Gets Lonelier

T1, Chapter 10, sections 10.1 to 10.8 and the workshop. This page is for writers. The place is a straight road behind the last of the Bell Hills. At each step there is a stone with its number, and at each prime there is a house with a lamp. The guest is Tullakarr, the lamp lighter, a small woman of about seventy with a ladder. She must send an order for oil, one can for each lamp, and she has never seen the end of the road.

The question of the chapter: how many houses are there up to stone $x$, and how far is it to the next one? The answer: about $x/\log x$. Two fences hold the number on each side, a house is always found before the stone number doubles, and "about" gets an exact meaning.

The rule of the road: a house owns each later stone that its number divides. A new house can stand only on a stone that nobody owns. Stone 1 is empty, because its owner would own the whole road.

## The knowledge list

| Section | Idea | Wrong belief | Scene |
| --- | --- | --- | --- |
| 10.1 Counting primes | $\pi(x)$ counts the primes up to $x$. Its graph is a stair with a step at each prime | $\pi$ is the number of the circle | Houses up to stone 10 and up to stone 100 |
| 10.1 | The primes become rare because each earlier prime takes its multiples | 25 houses in 100 stones make 250 in 1000 | Oliver orders 82 cans too many |
| 10.1 | One gap can be small or as long as one likes. $n!+2$ to $n!+n$ are all composite | A long dark part is the end | Oliver puts up a sign after ten dark stones |
| 10.1 | The average distance grows by about 2.3 for each factor of 10, so it follows $\log x$ | The average has no pattern, because the gaps have none | A stair with a new step for each zero |
| 10.1 | $\theta$ gives each prime the weight $\log p$, $\psi$ counts the prime powers too. Both stay near the line $x$ | All houses must count as 1 | A weight at each house |
| 10.2 Legendre | $v_p(n)$ is the exponent of $p$ in $n$, and it adds when numbers are multiplied | A large product must be worked out before one can ask it | The number on the gate, a hundred factors |
| 10.2 | The zeros at the end of $100!$ are the fives. There are more twos than necessary | Only 10, 20, 30 and so on give zeros | Oliver paints 11 zeros |
| 10.2 | $v_p(n!)=\lfloor n/p\rfloor+\lfloor n/p^2\rfloor+\dots$ One counts the same marks by columns and by rows | A multiple of 25 counts once | Marks above the stones |
| 10.2 | $v_p(n!)=(n-s_p(n))/(p-1)$ | The sum and the digits have nothing in common | Coins of 1, 2, 4, 8 and 16 |
| 10.2 | Kummer: the exponent of $p$ in $\binom{m+n}{m}$ is the number of carries | One must work out the binomial coefficient | A sum in base 2, and the triangle of odd numbers |
| 10.3 Central binomial | $\binom{2n}n$ is the largest number of its row and lies between $4^n/(2n)$ and $4^n$ | Nobody can say how large it is | Ten lamps of twenty |
| 10.3 | Each prime between $n$ and $2n$ is in it exactly once | A prime can hide or come twice | A fraction with an upper and a lower floor |
| 10.3 | Each power $p^k$ that divides it is at most $2n$. A prime above $\sqrt{2n}$ comes at most once | A large number has large powers of 2 | Each layer gives 0 or 1 |
| 10.3 | For $n\ge3$ no prime between $2n/3$ and $n$ divides it | Each small prime is in it | The house 7 meets itself on the stair |
| 10.3 | Prime carries the rule. 15 is between 10 and 20 and does not divide $\binom{20}{10}$ | Each number between $n$ and $2n$ divides it | Stone 15 |
| 10.4 Bounds | Upper fence: the primes between $n$ and $2n$ have a product below $4^n$, so there are not many | An upper bound needs a list of primes | A box with a lid |
| 10.4 | The product of all primes up to $n$ is less than $4^n$ | Halving loses too much | Halve the road again and again |
| 10.4 | Lower fence: each prime power gives at most $2n$, so many primes are necessary to build $\binom{2n}n$ | Few primes with large powers could do it | Workers who carry at most $2n$ |
| 10.4 | Both fences have the form constant times $x/\log x$ | Fences prove that a limit exists | Oliver's true and useless answer |
| 10.4 | The share $\pi(x)/x$ goes to 0 | Endlessly many means a fixed share | The fence for the share |
| 10.5 Bertrand | For each $n\ge1$ there is a prime $p$ with $n<p\le2n$ | Dark parts as long as one likes make this impossible | A lantern with oil for $n$ steps at stone $n$ |
| 10.5 | A chain of eleven houses covers all stones below 631 | One must test each $n$ | Eleven fillings |
| 10.5 | Without a prime between $n$ and $2n$, $\binom{2n}n$ has not enough factors to reach its size | An absent thing leaves no trace | The builder who counts the bricks |
| 10.5 | An exponential beats $(2n)^{\sqrt{2n}}$ from some point on | A check up to a large number is a proof | Two curves that cross |
| 10.5 | What follows, and what is open: the next prime is less than twice the last, but primes between two squares are not proved | Bertrand's statement is the best possible | The next question of Oliver |
| 10.6 Reciprocals | Small terms can have a bounded sum or an unbounded sum | Terms that go to 0 have a finite sum | A bowl under the drip of each house |
| 10.6 | $\sum1/m$ up to $x$ is more than $\log x$ | It stops somewhere | Doubling blocks |
| 10.6 | Unique factorization turns the product over the primes into the sum over all numbers | Primes and sums have nothing in common | A cupboard with rows for 2 and columns for 3 |
| 10.6 | $\sum1/p$ up to $x$ is more than $\log\log x-1$, so it has no bound | Slow means bounded | The bowl needs more than $10^{18}$ stones for 4 cups |
| 10.6 | The primes are less rare than the squares | Both are rare in the same way | Two bowls |
| 10.7 Progressions | The odd primes have two classes modulo 4. The proof of Euclid with $4N-1$ serves the class 3 | It serves the class 1 as well | The right side and the left side of the road |
| 10.7 | An odd prime that divides $a^2+1$ leaves 1 when divided by 4, because $a$ has order 4 | 21 leaves 1, so it has a divisor that leaves 1 | Oliver knocks at stone 21 |
| 10.7 | $\Phi_n$ is the new part of $x^n-1$. A prime that divides $\Phi_n(a)$ and not $n$ leaves 1 modulo $n$ | One needs a new trick for each $n$ | The dial with 12 marks |
| 10.7 | Dirichlet: each class $a$ modulo $n$ without a common divisor has endlessly many primes. Not proved here | A class with a common divisor too | Four doors in base 10 |
| 10.7 | Equal shares in the long run, but the right side leads for most of the way | Equal shares mean equal numbers | A race |
| 10.8 Limits | $f\sim g$ says that $f/g$ goes to 1 | "About" means a small difference | Oliver says "about" to everything |
| 10.8 | The difference can grow while the ratio goes to 1 | A growing error means a false rule | Two columns that go different ways |
| 10.8 | $O(g)$ is a fence, $\sim$ is a meeting. Fences do not give a limit | Chebyshev proved the prime number theorem | A stair that swings between two fences |
| 10.8 | The prime number theorem $\pi(x)\sim x/\log x$, and the better guess $\operatorname{li}(x)$ | One formula is as good as the other | The order for a million stones |
| 10.8 | What a limit says about the next house: $p_{k+1}/p_k\to1$ | It gives a bound for each single gap | The lantern with less oil |

## The scenes and the endings

| Tale | Way in | Odd event | Last question |
| --- | --- | --- | --- |
| 10.1 | A question that a road can answer | Oliver puts up a sign "The end", and a window opens | How often is a prime in a number that nobody worked out? |
| 10.2 | A gate with a number that has 158 digits | Oliver paints 11 zeros, and the painter's bill does not agree | Which number has all houses between stone 10 and stone 20 in it, and why? |
| 10.3 | Twenty lamps and oil for ten | The house 7 comes with two tickets in and two tickets out | Can a number that has the houses in it also count them? |
| 10.4 | A form with two empty lines | Oliver fills in an answer that is always true | Does the next lamp always come before the lantern is empty? |
| 10.5 | The rule of the lantern | Oliver carries oil for a night that does not come | How many cups are in the bowl at the end? |
| 10.6 | A bowl on a cart | Oliver waits for the fourth cup | Do the houses on one side of the road run out? |
| 10.7 | A quarrel about the two sides of the road | Oliver looks for a neighbour at stone 21 | What does "about half" mean? |
| 10.8 | A dinner at "about seven" | A guest who comes at "about" the right time | Chapter: the order goes to the post |
| Workshop | Three evenings with paper, water and a lantern | The poem of the road | How does one know that a number with a hundred digits is prime? |
