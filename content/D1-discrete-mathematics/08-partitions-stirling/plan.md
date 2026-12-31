# Plan: Who Shares a Boat

D1, Chapter 8, sections 8.1 to 8.5 and the workshop. This page is for writers. The place is the ferry pier. The only guest is the ferrywoman, who has no name ("bà lái đò" in Vietnamese, in the whole chapter). Her boats look alike, have no names, and hold as many people as get in. An empty boat stays at the pier. Passengers wear life jackets with numbers. The first question comes from Chapter 7: in how many ways can one put people with names into groups? The last tale fills the chest with twelve drawers of Chapter 2 (tale 2.6).

## The knowledge list

| Section | Idea | Wrong belief | Scene |
| --- | --- | --- | --- |
| 8.1 | A partition of a set puts each thing into exactly one block, no block is empty, and the blocks have no names and no order | Left boat and right boat are two different ways | A season ticket that ends when there is no new company |
| 8.1 | 16 counts named boats, also empty ones. Take the 2 with an empty boat away, then divide by 2 | One can divide the count of all answers at once | Four passengers want nine coins back |
| 8.1 | The last person sits in one of k boats or takes a new one. So S(n,k) = k S(n-1,k) + S(n-1,k-1), because each crossing comes from exactly one smaller one | The rule is a pattern in a table | A fifth life jacket |
| 8.1 | The edges: one block, n blocks, more blocks than things, nobody and no boat | Nobody on the pier gives 0 ways | The empty pier |
| 8.1 | Shortcuts: 2 blocks give 2^(n-1) - 1, and n - 1 blocks give one pair | One needs the whole table each time | Each one is asked: do you sit with number 1? |
| 8.1 | With names on the boats the number becomes k! times as large, the count of Chapter 5 | It is allowed to divide by k! always | The paint brush |
| 8.1 | A power is a sum of falling factorials, and the S(n,k) stand in front | Powers and groups have nothing to do with each other | Three passengers and four piers |
| 8.2 | A rhyme scheme is a partition of the lines | Rhymes are a matter of taste, so nobody can count them | A song with four lines that must have a new pattern each evening |
| 8.2 | B(n) is the sum of a row of the table, and it is the number of all partitions | One must fix the number of blocks first | Boats without a fixed number |
| 8.2 | "Rhymes with" is a relation that goes back and forth and carries on. Each such relation is a partition, and the other way round | A pair by pair rule has nothing to do with groups | Oliver's list of pairs that cannot be true |
| 8.2 | B(n+1) is the sum of C(n,k) B(k): choose who is not with the last one | The row 1, 1, 2, 5, 15 goes on like powers or like Catalan numbers | The fifth line |
| 8.2 | The triangle that needs only additions, and the reason that it works | It works because it worked five times | The last line may rhyme with only some of the others |
| 8.2 | The numbers grow fast: 52, 203, 877, and 190 899 322 for 14 lines | A few more lines make a few more patterns | How long the choir can sing |
| 8.3 | A permutation falls into cycles, because each hand is taken by exactly one other. The first one that comes back is the first one of all | A walk can end in a loop that it did not start in | Everybody takes a left hand that is still free |
| 8.3 | The cycles do not depend on where one starts. Direction counts, the start does not | (1 4 3) and (3 1 4) are two dances | Three ways to call the same ring |
| 8.3 | After as many beats as the least common multiple everybody stands at home again | One must try all beats | The song of the dance lasts six beats |
| 8.3 | c(n,k) = (n-1) c(n-1,k) + c(n-1,k-1): a new dancer goes in after one of the others, or turns alone | It is the rule of the boats | A late dancer |
| 8.3 | The rows add up to n!, and the first column is (n-1)! | There are as many ring dances as boat parties | One table beside the other |
| 8.3 | x(x+1)(x+2) has the numbers c(3,k) in front of its powers. With signs the two tables undo each other | The two kinds of Stirling numbers have only the name in common | Coloured scarves for each ring |
| 8.4 | A partition of a number: only the sizes of the groups, and no order | 3+1 and 1+3 are two heaps | Crates that look alike |
| 8.4 | The smallest row has one crate, or one can take a crate from each row: p(n,k) = p(n-1,k-1) + p(n-k,k) | The rule of 8.1 works here too | Oliver tries four crates in two rows |
| 8.4 | A heap that is turned on its side (flipped over the slanting line through its corner, not turned by a quarter) is a heap again, and two turns bring it back | Counting rows and counting columns are two problems | Two notes about one heap |
| 8.4 | As many heaps with k rows as heaps whose longest row has k crates | One needs a formula for it | Two lists with the same length |
| 8.4 | Heaps that do not change when they are turned, and heaps with odd, different rows | One must turn all heaps to find them | The corner hooks |
| 8.4 | Coins up to size 3 are the heaps with at most three rows | One must list all ways to pay | The freight of eight crates at the ticket window |
| 8.5 | Three questions make the twelve cases: are the balls alike, are the boxes alike, how many go into a box? | One rule is enough for all of them | The chest that was left on the barge |
| 8.5 | The four empty drawers are partitions of sets and of numbers | The hard cases need new ideas | Alice finds that boats and heaps are boxes too |
| 8.5 | To divide by n! is right only when all n! changes of the boxes are different | Boxes without names: divide by n! | 81 divided by 6 is thirteen and a half ways |
| 8.5 | Without names on the balls the ways are not equally large either, so one cannot divide | 15 divided by 6 | Four buns that look alike |
| 8.5 | With at least as many boxes as balls the limit disappears: Bell numbers and p(k) | More boxes always give more ways | Ten bags for four buns |
| 8.5 | How one finds the right drawer for a question from the street | The words "boxes" and "balls" must be in the question | Books, songs and coins |

## Facts that agree through the chapter

- The regular passengers are the baker (1), the tailor (2), the gardener (3), the postwoman (4), the clockmaker (5) and the piano teacher (6).
- The ferrywoman is paid in coins, before the crossing.
- The chest belongs to the Office of Flags. It is the cabinet of Chapter 2: four rows of three drawers. The row says who has a name (balls and boxes, boxes only, balls only, neither), the column says how many go into a box (any number, at most one, at least one). Eight drawers have a rule before 8.5, one of them since Chapter 5. The four that are empty belong to boxes that look alike.
