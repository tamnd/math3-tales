# Plan: The Roads to Infinity

G1, Chapter 8, sections 8.1 to 8.5 and the workshop. This page is for writers. It says which ideas each section teaches, and in which scene.

## The place

All five tales are in one house: the Club of Those Who Have Not Yet Arrived. Explorers spend the winter there. The first rule of the club says that a member who arrives must give back the key. So the members must know exactly what "to arrive" means. The kitchen of the club is warm, and ants live there all winter. The club has a kitchen, a corridor, a box with white cards, a room with two shelves, and a glass case.

| Object | Meaning |
| --- | --- |
| Rings of thread round a lump of sugar | Neighbourhoods of a point |
| A list 1, 2, 3 of places | Sequence |
| A box with one card for each real number | The real line with the cocountable topology |
| The long road with a gate at its end | The ordinals up to and with the first uncountable ordinal |
| Moore's journal with two clocks | Net |
| A sieve with three rules | Filter |
| Two shelves | The translation between nets and filters |
| A sieve that decides each question | Ultrafilter |
| Bernard's suitcase and the rugs | Compactness and open covers (Chapter 5) |

Guests: Moore the explorer in 8.1, 8.2 and 8.4, Victor the painter in 8.3, Cartan the sieve maker in 8.5. The guests are invented. The history notes of 8.2 and 8.5 say who the real E. H. Moore and the real Henri Cartan were.

## The knowledge list

| Section | Idea | Wrong belief | Scene |
| --- | --- | --- | --- |
| 8.1 | A sequence converges to a point if it is in each neighbourhood from some number on | A visit is enough | One ant halves its distance and stays in each ring, a second ant comes back to 1 again and again |
| 8.1 | A point is in the closure of a set if each neighbourhood of the point meets the set | It is the same as "a sequence goes there" | The bell over the red card: no permitted neighbourhood keeps the white cards out |
| 8.1 | If a point has a list of neighbourhoods that is enough (first countable), sequences find the closure | Distance does the work | Oliver takes one crumb from each ring |
| 8.1 | In the box with cards no sequence of white cards reaches the red card | A longer list would do | Oliver writes a list, and the neighbourhood that omits exactly his list keeps him out |
| 8.1 | The gate at the end of the long road is near the road, and no list of steps goes there | Such things happen only in made up boxes | Moore's road: before each stone there is a list, and the whole road is no list |
| 8.1 | A map can keep the limit of each sequence and still not be continuous | A test with sequences finds each tear | The machine that paints the red card red and all others white |
| 8.1 | Sequential spaces are those in which sequences are enough for closed sets. First countable spaces are such spaces | Only first countable spaces are good | The three circles of spaces |
| 8.2 | A directed set: reflexive, transitive, and two pages have a common later page | "Later" compares each two pages | The pages (2,5) and (5,2), and the committee with at most two members |
| 8.2 | A net, "from some page on", and its limit | All but finitely many pages | Moore's error 1/m + 1/n, page (21,21), and the row (1,n) in which Oliver gets lost |
| 8.2 | Neighbourhoods can be the page numbers, so a net reaches each point of the closure. This uses a choice for each page | It is a trick for one box | A journal for the red card and a journal for the gate |
| 8.2 | Continuity by nets. A space is Hausdorff exactly when no net has two limits | Sequences test this too | Two cards whose neighbourhoods always share a card |
| 8.2 | Frequently, cluster point, subnet, and a point is a cluster point exactly when a subnet goes to it | A subnet is made by crossing out pages | A new journal whose pages point into the old one |
| 8.2 | Sums without an order, and the integral, are limits of nets | The order of a sum never matters | Bills in a bag |
| 8.3 | A filter: three rules, with the reason for each | "Nowhere" is a harmless answer | Victor asks only where. Oliver adds the empty set and becomes sure of everything |
| 8.3 | A filter base, tails, the Fréchet filter, a filter on a finite set | A filter decides each question | Three stones, and the ant at 1/n |
| 8.3 | The neighbourhood filter. Convergence means that the filter has each neighbourhood | One limit only | The house with three rooms, and a table of limits |
| 8.3 | Cluster point, finer filter, and the theorem that joins them | More certainty cannot create a limit | The ant that jumps between two saucers |
| 8.3 | The image of a filter. Continuity, closure and Hausdorff by filters, with no choice | Each kind of limit needs its own definition | Victor's stencil, and a table of eight limits with one rule |
| 8.4 | From a net to the filter of its tails | The sieve keeps the page numbers | Three journals between two huts give the same sieve |
| 8.4 | From a filter to a net on pairs (point, set) | One point from each set is enough | Five pages for a filter on three stones |
| 8.4 | Filter to net to filter gives the same filter. Net to filter to net gives a new net | The two ways are perfect inverses | Ten years of Moore become two pages |
| 8.4 | Same limits, same cluster points. Subnets belong to finer filters | Half the pages give half the sieve | The even pages |
| 8.4 | When to use which | One of the two is better | The dictionary on the door |
| 8.5 | An ultrafilter keeps exactly one side of each split, and one part of each finite partition | Infinite partitions too | Cartan's sieve and five stones |
| 8.5 | On a finite set each ultrafilter is built on one stone. Others exist by the axiom of choice, and nobody can show one | One can finish the list of decisions | The empty glass case with a label |
| 8.5 | An ultrafilter converges to each of its cluster points | | Two saucers again |
| 8.5 | Compact exactly when each ultrafilter converges, with both directions | | Rugs and the suitcase, then the square that is cut in four |
| 8.5 | Compactness by nets, universal nets, and why sequences are not enough | A subsequence for each list means compact | The long road without its gate |

## The doors

| From | To | The question |
| --- | --- | --- |
| 7 | 8.1 | Does an ant that comes nearer and nearer always need a list with numbers 1, 2, 3? |
| 8.1 | 8.2 | Which page numbers are long enough for a place that no list reaches? |
| 8.2 | 8.3 | What is left of a trip if one forgets when, and keeps only where? |
| 8.3 | 8.4 | Two ways to write down one trip: do they say the same thing? |
| 8.4 | 8.5 | What does a sieve look like to which nothing can be added? |
| 8.5 | Workshop | What can one try with two clocks, a sheet of paper and three stones? |
| Workshop | 9 | Does a palace with infinitely many rooms still fit into the suitcase? |

## The workshop

| Experiment | What the reader does | Surprise |
| --- | --- | --- |
| Play `later-pages` | Finds, for three journals and three rings, a page after which all pages stay in the ring, or says that there is none | In the second journal the first page has error 0, and it does not help |
| Kitchen: the friend who always answers | A friend says in which quarter of a sheet "it" is, five times | The friend needs no point in mind |
| Play `seven-sieves` | Puts sets of three stones into a sieve and finds all seven filters, and the three that decide | "Two stones or more" looks good and breaks rule 3 |

## What is not proved in the tales

- That the long road exists (Cantor), and that the union of countably many countable sets is countable (a form of the axiom of choice).
- That a sequential space need not be first countable. The handbook has an example.
- That each filter lies in an ultrafilter (Zorn's lemma). The tale tells the idea and says that nobody can show the result.
