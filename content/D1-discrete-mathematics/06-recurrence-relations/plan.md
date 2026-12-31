# Plan: The Paving Branch

D1, Chapter 6, sections 6.1 to 6.6 and the workshop. This page is for writers. The place is the yard of the paver in the City of Bridges: two heaps of stones, three posts with a tower of discs, a gate, a wall for chalk.

The question of the chapter: if each number comes from the numbers before it, can one jump straight to a number far away? The answer: for a rule that only adds fixed multiples of earlier numbers, yes. One tries a power, mixes the powers that fit, and hits the first numbers. A rule that adds something extra needs one more row. A rule that squares has a formula only in a few cases.

## The knowledge list

| Section | Idea | Wrong belief | Scene |
| --- | --- | --- | --- |
| 6.1 First examples | Say what is counted: paths from the gate to the end, made of stones of 1 and 2 metres, and the order of the stones counts | Two paths of the same stones are the same path | A letter from City Hall wants all different paths of 10 metres |
| 6.1 | A list that continues well is no reason: 1, 2, 3 and then 5 | The next number is 4 | Oliver writes 10 in the box, in ink |
| 6.1 | Take the last piece away. What remains is the same thing, only smaller. Sum rule: no path in both groups, none missing | One must draw all paths | The paver remembers only the last stone |
| 6.1 | A recurrence relation needs initial values, as many as it looks places back | The rule alone gives the numbers | The same rule from 1, 2 and from 1, 3 |
| 6.1 | The tower: $T_n=2T_{n-1}+1$ is a way, and also no way is shorter | A good way is the best way | The largest disc must go at least once |
| 6.1 | Lines across the yard: the new line is cut into $n$ parts, so it adds $n$ pieces. It fails if lines are parallel or meet in one point | 1, 2, 4, so 8 | Chalk lines on the ground |
| 6.2 Distinct roots | A power $r^n$ fits the rule at one place exactly when it fits at all places, because the rule asks the same question everywhere. The question is a quadratic equation | One must test each place | Long stones in two colours, $a_n=a_{n-1}+2a_{n-2}$ |
| 6.2 | Two powers fit, $2^n$ and $(-1)^n$. A negative number of paths is no path, but it is a row that fits | $-1$ is nonsense, so throw it away | Oliver crosses it out, and then they need it |
| 6.2 | A multiple of a row that fits also fits, and so does the sum of two | Mixing spoils the rule | Two rows on the wall, added place by place |
| 6.2 | Two amounts are enough to hit the first two numbers. Two rows that agree at two places and obey one rule agree everywhere | One must hit all places | $\frac23$ and $\frac13$ |
| 6.2 | The root of the largest size decides the row in the end, the other one only makes it wobble | Both parts matter equally | Nearly double, one too many, one too few |
| 6.2 | The words: linear, homogeneous, order, characteristic polynomial. The method needs fixed factors. A square or a factor $n$ breaks it | The trick works for each rule | A short table of rules |
| 6.3 Repeated roots | All paths with stones of any length: $2^{n-1}$. The number of all their stones follows $a_n=4a_{n-1}-4a_{n-2}$ | One must lay out the paths to count the stones | All paths side by side on a meadow. Each path of $n-1$ metres has two children |
| 6.3 | The equation $x^2=4x-4$ has only one root, 2. One amount cannot hit two numbers | Written twice, it is two answers | Oliver's two keys are the same key |
| 6.3 | Divide by $2^n$: now the row climbs by the same amount each time. So the second answer is $n2^n$ | The second answer is a lucky find | Stones shared out among the powers of 2 |
| 6.3 | Where it was hidden: two roots close together, the difference of their powers | $n$ falls from the sky | 2 and 2.1 |
| 6.3 | $n r^n$ fits only if $r$ is a double root. Three times the same root: also $n^2r^n$ | The factor $n$ always helps | A test with the rule of 6.2 |
| 6.3 | Meaning: a path of $n$ metres has on average $\frac{n+1}2$ stones | A formula has no meaning | At each metre mark there is a joint or none |
| 6.4 Inhomogeneous | An extra is added at each step. The guess of a pure power fails | Put the extra into the equation | A pile that is doubled each day, and one stone more |
| 6.4 | One row that fits is enough at the start: the row that does not move, $c=2c+1$, $c=-1$ | Minus one stone is nonsense | The yard that owes one stone |
| 6.4 | The difference of two rows with the same extra has no extra. So each row is one fitting row plus a row of the plain rule | Each start needs a new search | Two yards of one foreman, with 1 and with 4 stones on the first day |
| 6.4 | The guess has the shape of the extra: number, line, power. If the shape already belongs to the plain rule, multiply by $n$ | The guess is luck | Extras of three kinds; the lines of 6.1 and the stones of 6.3 come back |
| 6.4 | Hit the initial value last | First hit, then add the extra | Oliver's formula gives 0 on the first day |
| 6.5 Binet | $x^2=x+1$ has the roots $\varphi$ and $\psi$. Neither is a whole number | A counting problem has whole roots | The paths of 6.1 come back |
| 6.5 | Exchange each square for $\varphi+1$: each power is a whole number of $\varphi$ plus a whole number | Powers of a crooked number become more and more crooked | The table $\varphi^n=F_n\varphi+F_{n-1}$ |
| 6.5 | The same table for $\psi$. Subtract: the whole parts go, $F_n\sqrt5$ remains. This is why the formula gives whole numbers | A miracle, or an error of the rounding | A box of crumbs that comes out empty |
| 6.5 | $\psi^n$ is so small that the nearest whole number of $\varphi^n/\sqrt5$ is right | One always needs both parts | The table of the first eight, and Oliver's rounded 1.618 |
| 6.5 | The quotient of neighbours goes to $\varphi$, once above and once below | The quotient is $\varphi$ | A question at the end of the tale |
| 6.5 | A path cut in the middle: jumps with whole numbers only | The formula is the best way for a large $n$ | $p_{100}$ from $p_{49}$ and $p_{50}$, in the table of the jumps |
| 6.6 Nonlinear | Squaring: 2, 4, 16, 256. The guess of a power and the mixture both fail | The trick of 6.2 works again | A book of paths of square stones in two colours. Each page has paths twice as long |
| 6.6 | A new name: write the numbers as powers of 2, and the exponents only double | One must climb | The number of page 10 has 309 digits and runs along the wall to the house of the painter |
| 6.6 | Upside down: $x_{n+1}=\frac{x_n}{1+x_n}$ becomes adding 1 | Fractions are harder | A bucket of paint that is thinned with water each evening |
| 6.6 | A new name for the place: $M(n)=2M(n/2)+n$ with $n=2^k$ | A rule must look one place back | Sixteen sample stones that are put in order |
| 6.6 | $b^2+1$: a small extra, and no trick of the chapter helps. One can still climb, and say how fast it grows | Each rule has a formula if one is clever enough | The slab that is cut in the middle or left whole |
| Workshop | Five numbers do not fix a rule: 1, 2, 4, 8, 16, 31. In the tower each disc moves twice as often as the one below it. Two first numbers and the rule fix the whole row | The row must go on with 32 | A wedding plate with dots on the rim, four coins, four painted boards |

## The scenes and the endings

| Tale | Way in | Odd event | Last question |
| --- | --- | --- | --- |
| 6.1 | A paver who remembers only the last stone | A 10 written in ink | The next order is for paths of 100 metres. Must one climb each number? |
| 6.2 | A painted heap: the long stones come in two colours | A path of minus one | What if both guesses come out the same? |
| 6.3 | A customer who wants to see all paths before she chooses | Oliver's two keys for one lock | What if something new is added every day? |
| 6.4 | A foreman who adds a stone to be on the safe side | A yard that owes one stone | What do the first paths, without any extra, say to the trick? |
| 6.5 | A stone cutter who gets an order with a root in it | The box for crumbs stays empty | What if the rule multiplies the number by itself? |
| 6.6 | A paver who wants to print all paths in a book | A number that walks out of the yard | The row 1, 2, 4, 8, 16: are five numbers enough to know a rule? |
| Workshop | A plate that the owner does not lend | The painter has 32 on his cart, and it is 31 | A washing line with numbers: can one hold a whole endless row in one hand? |

## Facts of the chapter

- The guest is the paver. He has no name, and he remembers only the last stone. The three visitors are Alice, Oliver and Professor Abel.
- A short stone is 1 metre long, a long stone 2 metres. A path is 1 metre wide. It starts at the gate. The number of paths of $n$ metres is $p_n$, with 1, 2, 3, 5, 8, 13, 21, 34, 55, 89. So $p_n=F_{n+1}$.
- City Hall allows no two equal paths.
- Letters: $p_n$ paths, $T_n$ tower, $L_n$ pieces of the yard, $a_n$ the row of the tale, $F_n$ Fibonacci numbers.
- Metre is a length. "Step" is not used for a length.

## Vietnamese words of the chapter

ông thợ lát đường (then: ông thợ), sân, lối đi (not "đường"), viên ngắn, viên dài, cổng, mạch (joint), cọc (post), đĩa (disc), vạch phấn (chalk line), mảnh sân (piece of the yard), dãy (row of numbers), số hạng (term), hệ thức truy hồi, giá trị ban đầu, đa thức đặc trưng, nghiệm, nghiệm bội, nghiệm riêng, thuần nhất, tỉ số vàng, số Fibonacci. In 6.5 the crooked number is "con số dài đuôi", a number with an endless tail behind the comma, and its proper name "số vô tỉ" stands once in the secret. "Hệ số" is the amount of a row in a mixture. "Lẻ" is only used for odd, next to "chẵn".
