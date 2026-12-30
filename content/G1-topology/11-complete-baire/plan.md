# Plan: The World with No Lost Points

G1, Chapter 11, sections 11.1 to 11.5 and the workshop. This page is for writers. The place is the Kingdom of Fractions, where each house has a fraction as its address, and the land around it. The only guest is Baire, a traveller who has walked all his life and has seldom arrived. The first question comes from Chapter 10: what if the steps come nearer and nearer to each other, and there is no place where they arrive?

The answer of the chapter: whether each such walk arrives depends on the ruler. Some lands have a good ruler and some have none, and a land with a good ruler is never made of a list of thin parts.

One question goes through the chapter. In 11.1 Baire asks if a cleverer ruler can save the Kingdom of Fractions. In 11.2 Oliver tries to build a castle that only fractions can enter. In 11.4 a game of hide and seek answers both: there is no such ruler and no such castle. In 11.5 we give the rulers away and keep only the strips.

## The knowledge list

| Section | Idea | Wrong belief | Scene |
| --- | --- | --- | --- |
| 11.1 | A walk is Cauchy if, from some stop on, all later stops are as near to each other as we like. One can test this without knowing the end | Each step is shorter than the one before, so the walk settles down | Oliver's walk 1 + 1/2 + 1/3 + ... goes past each post |
| 11.1 | A land is complete if each Cauchy walk arrives in the land. The fractions are not complete, the real numbers are | A gap must be wide enough to see | The house at the diagonal of the square |
| 11.1 | To complete a land, make a house for each Cauchy walk, and one house for walks that come together | One adds the missing houses one at a time | The post office gives the letter an address without end |
| 11.1 | The same land with the same open sets can be complete with one ruler and not with another | Completeness is a property of the shape | The road between two hedges, measured along the ground and with lamp poles |
| 11.1 | A bad ruler can also spoil a complete land | The real numbers are complete, whatever one measures with | The ruler of angles, on which the endless road is shorter than half a turn |
| 11.1 | A land is completely metrizable if it has at least one complete ruler that fits its open sets. This belongs to the shape | Completeness has nothing to say to topology | The question about the Kingdom of Fractions stays open until 11.4 |
| 11.2 | A gate with a toll 1/(distance to the outside) makes an open part of a complete land complete | An open set can never be complete, because its edge is missing | The meadow with a ditch |
| 11.2 | A set of type G-delta is what is left behind a list of open doors. It need not be open | Many open doors together make an open door | The doors (-1/n, 1/n) let only one guest through |
| 11.2 | Each closed set is a G-delta in a metric space. The irrational numbers are one, with a door for each fraction | Only strange sets are of this type | The porter of the fraction q sends away one guest |
| 11.2 | One can add the tolls of a list of doors, if each is cut at 1 and the later ones have a small weight | A sum of infinitely many tolls is infinite | The bill of a walk that wants to go to 1/2 |
| 11.2 | The other way: a part with a complete ruler of its own is always a G-delta | Doors and rulers are two different stories | The good ruler builds the doors |
| 11.2 | Small doors around all fractions still let other guests in | The doors have total length 2/n, so in the end only the fractions are left | Oliver's castle for fractions |
| 11.3 | Separable: a list of places that comes near each point. With a complete ruler this is a Polish space | A land with uncountably many points needs an uncountable catalogue | The catalogue of the library |
| 11.3 | The tree of tickets: a point is a list of numbers without end, and two tickets are near if they agree for a long time | Near is a matter of size, so 9 is far from 1 | Tickets 3, 1, 4, ... and 3, 1, 5, ... |
| 11.3 | The tree is complete and has a countable dense set, but it is not compact | Complete and compact are the same | Infinitely many doors on one landing |
| 11.3 | The irrational numbers between 0 and 1 are the tree, by continued fractions. The fractions are the tickets that stop | An irrational number has no order | The ticket of the lost house is 2, 2, 2, ... Oliver's stairs end in the air |
| 11.3 | Each Polish space that is not empty is a continuous image of the tree | Each land needs its own kind of address | The guidebook with countably many regions on each floor |
| 11.4 | Nowhere dense: in each disc there is a smaller disc without the set. Meagre: a union of a list of such sets | Thin means short, and a union of thin sets is thin | The geographers and their threads |
| 11.4 | In a complete space the complement of a list of thin sets is dense. The proof is a game with discs | With infinitely many threads one can cover each map | Hide and seek with a pencil, with numbers |
| 11.4 | Each condition does one job: the thin set gives room, the small closed discs give the walk, completeness gives the place | The proof only needs smaller and smaller discs | The same game in the Kingdom of Fractions finds nobody |
| 11.4 | So no ruler saves the fractions, and no list of doors lets in only fractions | One has not looked long enough for the ruler | Baire closes his notebook at a page |
| 11.4 | In a locally compact Hausdorff space compactness does the work of completeness. The two kinds of land are different | The theorem is about rulers | Each room has a lid and fits in the suitcase |
| 11.4 | A countable compact Hausdorff space has an isolated point. Without isolated points a complete land is uncountable | Counting and nearness have nothing to do with each other | The posts 1, 1/2, 1/3, ... and 0 |
| 11.5 | A topology can say what is near one point. It cannot compare two places | Open sets know what "equally near" means | Two rulers with the same open sets and different strips |
| 11.5 | An entourage is a set of pairs. Three rules: it has the diagonal, one can turn it over, and there is a half of it | A strip must look like a strip | The tailor's square of cloth, a table of four houses, a pattern for 5 |
| 11.5 | Ruler, then strips, then open sets: each step forgets something | One can go back from the open sets to the ruler | Three shelves in the workshop |
| 11.5 | Uniformly continuous, Cauchy and complete need only strips | These words need a distance | A square on the diagonal that fits in the strip |
| 11.5 | A topological group has strips without a ruler. For the fractions the strips decide what the completion is | The fractions have only one completion | Usual strips give the real numbers, strips for 5 give the 5-adic numbers |
| 11.5 | A Hausdorff topology comes from strips exactly when it is completely regular | Strips are only another word for a metric | The product of many copies of {0, 1} |

## Notes

- The open sets of the pictures have a dashed edge and the closed sets a solid edge. Each tale says this at its first picture with an edge.
- The finite space of the chapter is the set of four houses in 11.5. `sums.py` finds all its uniform structures.
- "Baire space" has two meanings in the books: a space in which the theorem holds, and the tree of 11.3. Tale 11.4 says so.
- The handbook counts the floors of the tree from 0. The story of 11.3 counts them from 1, and the formula in its secret uses the count from 0. Two tickets that go together on n floors have the distance 1 divided by 2 to the power n in both counts.
