# Plan: The Door with One Number

T1, Chapter 11, sections 11.1 to 11.7 and the workshop. This page is for writers. The place is a door in a hill of the Bell Hills. The number 2,021,027 stands on it. Behind the hill people make locks, and each lock needs two primes. So the guard of the door has two tasks: he keeps the door, and he tests the numbers that want to work in a lock. The guard is the only guest. The first question comes from Chapter 10: how does one know that a number with a hundred digits is prime, if nobody can try all divisors?

The plate on the door says: "If I am prime, knock. If I am not prime, tell me the smaller one of my two parts. One answer for each evening."

## The knowledge list

| Section | Idea | Wrong belief | Scene |
| --- | --- | --- | --- |
| 11.1 | The cost of a calculation is counted in small steps with single digits. It depends on the length of the number | A large number is expensive because it is large | A price list at the door |
| 11.1 | A sum costs as many steps as there are digits. A product costs the square of this | Twice as long is twice the work | A floor of tiles, 7 by 7 and 14 by 14 |
| 11.1 | A power modulo n needs few products, because each square doubles the exponent, and the remainder never becomes longer than n | The power 3^13 needs 12 products, and a power with a large exponent cannot be calculated | A ladder with doubled steps |
| 11.1 | It is enough to try divisors up to the square root. Each two more digits still make ten times more of them | Half the digits is half the work | Oliver takes a thermos flask with him |
| 11.1 | A power stays cheap when trial division has no hope. The order of growth decides, not the speed of the machine | A faster machine helps in each case | The table for 20 to 600 digits |
| 11.1 | The school product is not the cheapest one: three products of half length do the work of four | Nothing can be better than the school method | Four tiles, one of them for free |
| 11.2 | For a prime p and a unit a, the power a^(p-1) leaves 1. One other answer proves that n is composite | To prove that a number is not prime one must show a divisor | The guard sends 2,021,027 away from the prime window |
| 11.2 | The reason: the multiples of a are the same places in another order | The 1 is an accident | The round table with 7 places |
| 11.2 | The answer 1 is no proof. 341 deceives the question 2 | The test works in both directions | 341 gets a badge |
| 11.2 | Another base can unmask it. Liars for one base are rare | One liar makes the test useless | 22 liars below 10,000 |
| 11.2 | A Carmichael number deceives each base that is coprime to it | More bases always help | 561 with 320 badges |
| 11.2 | The reason: 2, 10 and 16 all divide 560. Korselt's rule | 561 is only lucky | Three small dials that all stop at the top |
| 11.3 | For a prime, the power with half the exponent is 1 or -1, and the Legendre symbol says which | The half question gives no more than the full one | Two clerks who must agree |
| 11.3 | The Jacobi symbol is found by turning over, without a divisor. It is not a fraction | One must know the parts of n | Five turned over with 561 |
| 11.3 | One honest question makes at least as many honest questions as there are liars, because a goes to ab | Perhaps nearly all questions are deceived | Pairs on the table with 15 places |
| 11.3 | There is always an honest question for an odd composite number | 561 could deceive all questions again | The number 11 for 15 |
| 11.3 | Independent random questions multiply the doubt by one half each time | The same question twenty times is twenty questions | Oliver asks 2 twenty times |
| 11.3 | The chance is in the questions and not in the number | The number is prime with 99 per cent | The coin after the fall |
| 11.4 | On a prime dial only 1 and -1 have the square 1 | A root of 1 is 1 | A staircase with squares |
| 11.4 | A third root of 1 proves that n is composite and gives a divisor by the greatest common divisor | A test never gives a divisor | 67 for 561 |
| 11.4 | The test: the odd part, then squares, and a look at the place before the first 1 | It costs more than the Fermat test | 577 comes down the stairs |
| 11.4 | At most a quarter of the questions are deceived. The proof is in books, and the text says so | Three out of four holds in each case with equality | 9 with 1 and 8 |
| 11.4 | There are numbers that deceive one fixed question, so the question must be random | The question 2 is enough | 2047 has learned the answer by heart |
| 11.5 | A certificate is a reason that another person can check with little work | Many tests are a proof | The lock maker sends 577 back with the word "Almost?" |
| 11.5 | If one walk visits all n - 1 places, all of them are units and n is prime | One must test each divisor | A dial with 7 places and one with 9 |
| 11.5 | It is enough to look at the exponents (n-1)/q | One must follow the whole walk | 577 and the question 5 |
| 11.5 | A bad choice of a proves nothing. The search can be long, the check is short | If one a fails, n is composite | 2 and 3 fail for 577 |
| 11.5 | The weak place: one must know the primes in n - 1, and each of them needs its own letter | The letter exists for each prime without work | A family tree of letters |
| 11.5 | For numbers 2^p - 1 the Lucas-Lehmer row decides. For all numbers there is a certain test since 2002 that is slower in practice | Record primes are found with random questions | 127 ends with 0, 2047 does not |
| 11.6 | Fermat: n is a difference of two squares. This is quick if the parts are close | Large parts are always hard to find | Alice needs 85 squares |
| 11.6 | Pollard's p - 1: the small dial is hidden in the large one. It is quick if p - 1 has only small parts | One must know p to use its dial | Seven steps, because 1008 divides 7! and 2002 does not |
| 11.6 | Pollard's rho: a walk that repeats on the hidden dial shows a common divisor. It needs about the square root of p steps | A repeat needs as many steps as there are places | Two walkers, slow and quick |
| 11.6 | Each way has numbers that it cannot open | The best way is the one that won today | The table of the three ways |
| 11.6 | Two squares that agree modulo n give a divisor. The modern methods build such squares | The square in question must be found by luck | 41 and 43 for 1649 |
| 11.7 | To multiply is easy and to go back is hard, so a lock can be open to all and only its owner can open it | Who can close a lock can open it | A slit in the box |
| 11.7 | RSA: n and e are public, d comes from (p-1)(q-1). It works because the walk is back after (p-1)(q-1) steps | The secret is the method | 61 and 53 |
| 11.7 | The primes must be found: about one in 355 odd numbers of 1024 bits is prime | Somebody has a list of such primes | The queue at the guard's window |
| 11.7 | Bad primes open the lock: neighbours, small parts in p - 1, one prime in two locks | Long is safe | Oliver's lock opens in one step |
| 11.7 | Nobody has proved that factoring is hard. A large quantum computer would do it, and nobody has one | It is proved that the lock is safe | 250 digits in 2020 |

## The way in and the end of each tale

| Tale | Way in | Comic event | The question at the end |
| --- | --- | --- | --- |
| 11.1 | The plate on the door and the rule of one answer for each evening | Oliver starts to divide a number with 30 digits and takes a thermos flask with him | What can one power tell about the door? |
| 11.2 | The guard sits at a window with a stamp and asks each number one question | 561 collects 320 badges, bows, and falls into three parts | How large can the share of such liars be if one asks better? |
| 11.3 | Two clerks who have not spoken to each other for years | Oliver asks the same question twenty times | Is there a question that is better than one half? |
| 11.4 | A staircase on which each step is the square of the one above it | 2047 shouts the answer before anybody asks | Who will sign for a prime that is almost sure? |
| 11.5 | A parcel comes back with one word on it | Oliver gives his word of honour as a proof | Who will tell the door its smaller part? |
| 11.6 | Three people have one evening, and each has another way | Oliver finds 2003 first, shouts it, and the door coughs | Why does the next number not open? |
| 11.7 | A box with a number of 600 digits behind the open door | Oliver makes a lock from 1009 and 1013 | Alice puts a letter in and remembers that she did not sign it |

## The numbers that must agree

| What | Numbers |
| --- | --- |
| The door | 2,021,027 = 1009 × 2003. The square root is about 1421.6. There are 710 odd numbers from 3 to 1421. 2 to the power n - 1 leaves 414,493. n - 1 = 2 × 1,010,513, and the half power leaves 504,366 |
| 561 | 3 × 11 × 17, 560 = 16 × 35, 320 units. Deceived: 320 of the first question, 80 of the second, 10 of the third. The stairs for 2: 263, 166, 67, 1, 1. gcd(66, 561) = 33 and gcd(68, 561) = 17 |
| 341 | 11 × 31. 2 to the power 340 leaves 1, 3 to the power 340 leaves 56. 100 of 300 units are deceived |
| 577 | Prime. 576 = 64 × 9. The stairs for 2: 512, 186, 553, 576, 1, 1, 1. For 5 the powers 288 and 192 leave 576 and 363 |
| 2047 | 23 × 89. The stairs for 2: 1, 1. The stairs for 3: 1565, 1013. The Lucas-Lehmer row ends with 1736 |
| 11.6 | Fermat: 85 squares, 1506² - 497². p - 1: seven steps, 6055, gcd(6054, n) = 1009. Rho with x² + 1 from 2: 45 rounds, 2003 |
| 11.7 | 61 × 53 = 3233, e = 17, d = 2753, 65 goes to 2790 and back. 1009 × 1013 = 1,022,117 = 1011² - 2² |

## Sources that were opened on 31 December 2026

Karatsuba 1995 (Steklov Institute), Alford, Granville and Pomerance (page 1), the abstract of Solovay and Strassen 1977, the citation of the Kanellakis award at MacTutor, Agrawal, Kayal and Saxena (introduction), MacTutor on Lucas and on Cole, the notice of GIMPS of 21 October 2024, Rivest, Shamir and Adleman (the paper), the notice on RSA-250 of 28 February 2020, the page of NIST on FIPS 203.
