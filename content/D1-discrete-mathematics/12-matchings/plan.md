# Plan: A Job for Everybody

D1, Chapter 12, sections 12.1 to 12.6 and the workshop. This page is for writers. The place is the great hall of the town in the week before a feast. The guest is the clerk of the town hall. He has no name.

The question of the chapter: when can each person get a partner? The answer: when no group of people stands in the way. Such a group is easy to show, and in Chapter 12 the obstacle that one can show is the only obstacle.

The clock of the chapter: Monday (12.1), Tuesday (12.2), Wednesday (12.3), the night to Thursday (12.4), Friday (12.5), Saturday, the day of the feast (12.6), Sunday (workshop).

The object that comes back: the clerk has two stamps. The second one says THIS CANNOT BE DONE, and he may use it only with a reason that fits on one line. Each tale looks for this line.

## Words

| English | Vietnamese | Note |
| --- | --- | --- |
| the clerk | bác thư ký | one title in the whole chapter |
| job, pair, ribbon | việc, cặp, dải ruy băng | a ribbon says "could", a pair says "does" |
| guard | lính gác | sits on a card and watches each ribbon that ends there |
| largest matching | ghép cặp lớn nhất | the other kind is "không thêm được cặp nào" |
| fiddler, miller | anh kéo vĩ cầm, bác thợ xay | "nhạc công" only for the ten musicians of 12.6 |
| round of a search, ring | lượt, vòng | never "vòng" for a round |
| pair that blocks a plan | cặp phá vỡ | 12.5 |
| group of people, the jobs that it knows | nhóm người, những việc mà nhóm biết làm | |
| perfect matching | ghép cặp hoàn hảo | |

## The knowledge list

| Section | Idea | Wrong belief | Scene |
| --- | --- | --- | --- |
| 12.1 Matchings and covers | A graph with two sides: who could do what. A matching is a choice of lines with no common end | Five people and five jobs always fit | Cards on a board, ribbons, one paper hand for each card |
| 12.1 | "Nothing can be added" is not "nothing is better". But it is at least half of the best | If one is stuck, one has the most | Oliver starts at the top and stops at three pairs |
| 12.1 | To try all plans takes too long: $n!$ with two sides, $(2n-1)(2n-3)\cdots1$ with one | One can try everything | 120 plans for five, and 15 for six dancers |
| 12.1 | A vertex cover: each line has a guard at one of its ends | A guard must stand at each person | The cat and the ribbons |
| 12.1 | Pairs are at most guards, because each pair needs a guard of its own. If the numbers are equal, both are best | A good answer proves itself | Four pairs and four guards |
| 12.1 | The numbers need not meet: a ring of five has 2 pairs and 3 guards | There is always a proof of this kind | Five children in a ring |
| 12.2 Hall's theorem | A group of people that knows fewer jobs than it has people cannot be served | One must try all plans to see that it fails | Three people for two jobs |
| 12.2 | All groups must be looked at, not only the single people and the whole party | If each person knows a job, it works | The party of nine and nine |
| 12.2 | Hall's theorem: if no group is short, everybody gets a job. Proof in two cases, by smaller lists | There can be a hidden obstacle | All have one to spare, or one group is exactly full |
| 12.2 | If each person knows $k$ jobs and each job is known by $k$ people, it works | One must check all the groups | The clerk counts ribbons in two ways |
| 12.2 | A Latin rectangle can always be continued | One can get stuck in a rota | The rota of five people and five evenings |
| 12.3 Kőnig's theorem | With two sides, the most pairs and the fewest guards are the same number | The bound of 12.1 is only a bound | Seven people for the washing-up |
| 12.3 | The size of the worst shortage decides. Invented jobs reduce the question to Hall | If Hall fails, one knows nothing more | Two paper jobs |
| 12.3 | The guards come from the worst group: the people outside it and the jobs that it knows | Guards must be found by luck | The two kinds of helmet |
| 12.3 | The same theorem in a table: marks with no common row or column, and lines that cover all marks | It is about people only | The clerk's table with 1 and 0 |
| 12.3 | Without two sides it is false: triangle and ring of five | It holds for each graph | Three aunts |
| 12.4 Augmenting paths | An alternating path between two free ends gives one pair more | A person without a place needs an empty place that fits | Beds in the hall at night |
| 12.4 | Berge: if there is no such path, the plan is the largest. Put two plans on top of each other | One can be stuck and not know it | The bed book of the clerk |
| 12.4 | The method: search from a free person, in rounds. It ends, and each search uses each line at most once | It is as slow as to try all plans | Lanterns that go from bed to bed |
| 12.4 | A search that fails shows a group that is short, and a smallest set of guards | A failure says nothing | The last guest and the clerk's own bed |
| 12.4 | With odd rings the simple search can miss a path. Edmonds repaired this | It works for each graph | One sentence at the end |
| 12.5 Stable matchings | Each person has an order of wishes. A pair that would run away together blocks a plan | A perfect matching is a good matching | Singers and players on the evening before the feast |
| 12.5 | Gale and Shapley: ask the best first, hold the best so far, a no is for ever. It ends after at most $n^2$ questions | The first answer must be final | Knocking on doors |
| 12.5 | Everybody has a partner at the end, and no pair blocks. Reasons for both | It works by luck | The clerk counts the noes |
| 12.5 | The side that asks gets the best that it can have in a stable plan. This is proved in few lines | The method is fair to both | The players ask first |
| 12.5 | With one side only, there can be no stable plan | It works for each group | Four travellers and two rooms |
| 12.6 Tutte's theorem | Pairs without two sides. To count partners as in 12.2 is not enough | Hall's rule works everywhere | Rowing boats for two |
| 12.6 | An odd group must send one person out. More odd groups than people taken away: it fails | An even number of people is enough | Sixteen guests, and the clerk in the middle |
| 12.6 | Tutte: this is the only obstacle. Taken on trust | It has the same short proof as Hall | The clerk's line under the stamp |
| 12.6 | Tutte and Berge: the worst set also gives the number of people left on the shore | If it fails, one knows nothing more | Seven boats |
| 12.6 | Petersen: three acquaintances each and no single line that holds the graph together gives a perfect matching. Proof by counting odd numbers | Three each is enough | One more look at the sixteen |
| Workshop | Card trick: from 13 heaps of 4 cards one can always take one of each value | It needs luck | A pack of cards |
