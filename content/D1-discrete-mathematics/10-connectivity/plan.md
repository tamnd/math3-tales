# Plan: The Lowest Tide

This plan is for the writers. It is not in the books.

Alice, Oliver, Professor Abel and Euclid live for one week in the house of the lamp keeper on Lamp Isle, in the Archipelago of Bridges. At the end of the week comes the lowest tide of the year. The guest is Brennisk, the bridge master, who knocks on each plank before she trusts it. The question of the chapter is: the map is finished, so where can one go on it?

## The words

- A **ring** is a cycle, in Vietnamese "vòng". A walk that comes home and may repeat islands is a **closed walk**, "đường đi khép kín".
- The islands at one distance from the start are a **wave**, in Vietnamese "lớp". The word "vòng" is not used for them.
- A **round trip** in 10.6 is a Hamiltonian cycle, in Vietnamese "vòng qua mọi đảo, mỗi đảo một lần".
- A way around a bridge is "lối vòng", and a place with an odd number of bridges is "nơi lẻ".
- In 10.7 a bridge is "vừa" and two colours are "khớp".

## The maps

- The **inner islands** (10.1 and 10.3) are Boat, Net, Fish, Salt, Bell, Shell, Kite, Moss, Goat, Mill and Lamp. The bridges are Boat-Net, Net-Fish, Fish-Salt, Salt-Boat, Fish-Bell, Bell-Kite, Kite-Fish, Bell-Shell, Kite-Moss, Moss-Goat, Goat-Mill, Mill-Lamp and Lamp-Moss: 11 islands and 13 bridges.
- The **ferry stops** (10.2) are A to J with the bridges AB, BC, CD, DA, EF, FG and HI. J has none.
- The **Reeds** (10.4) are ten islands without names. Alice gives them numbers in the order in which she reaches them. The bridges are 1-2, 2-3, 3-4, 4-5, 3-6, 6-7, 7-8, 8-9, 9-10, 4-1, 8-6, 9-7 and 10-8.
- The **old town** (10.5) has the seven bridges of the plan of the volume, and at the lowest tide the stones between the two banks.
- The **twenty islands** (10.6) are the corners of a dodecahedron: 20 islands, 30 bridges, three at each island.
- The **new quarter** (10.7) has nine islands with house signs: Anchor, Barrel, Candle, Drum, Egg, Fork, Goose, Hat and Ink, and eleven bridges.

## The knowledge list

| Section | Idea | Wrong belief | Scene |
| --- | --- | --- | --- |
| 10.1 | A walk is a list of islands. Its length counts the bridges, one less than the names | The bill for 15 names is 15 herrings | The strip of stamps on the collar of the cat |
| 10.1 | A trail repeats no bridge, and a path repeats no island. A path is a trail | "Path" and "walk" are the same word | The table of the four words |
| 10.1 | Each walk from u to v contains a path from u to v | One needs the map to find a way without detours | Alice cuts the strip between two equal names |
| 10.1 | The cutting ends, because each cut makes the strip shorter. Different cuts can give different paths | There is one right answer, and it is the shortest | Oliver cuts in another order |
| 10.1 | A cycle, also called a ring, is a closed walk of at least three bridges that repeats only its first island | There and back is a ring | The pieces on the floor |
| 10.1 | A closed walk of odd length contains a cycle of odd length | An odd number is an accident | Seven bridges fall into 2, 3 and 2 |
| 10.2 | Reachable: one goes to oneself, back again, and on by way of a third | One can only visit neighbours | The visits in the fog |
| 10.2 | The components: each island is in exactly one group | A graph is always in one piece | The ferry stops without a ferry |
| 10.2 | A new bridge lowers the number of groups by one or by zero. So there are at least n - m groups, and one piece needs n - 1 bridges | Many bridges always join everything | Brennisk builds the bridges again on paper |
| 10.2 | Enough bridges are not sufficient | 9 bridges join 10 islands | A ring wastes a bridge |
| 10.2 | If each of n islands has at least (n - 1)/2 bridges, all are in one piece, and the bound is sharp | One must see the whole map | The keepers shout their numbers through the fog |
| 10.3 | The distance is the smallest number of bridges | The way that one knows is the shortest | The fish in the rumour grows by one foot on each bridge |
| 10.3 | Breadth-first search: a queue, and an island is marked when it hears the news | The order does not matter | The table of the waiting list |
| 10.3 | Why it is right: the waves are finished in order, and no bridge jumps over a wave | It is right because it worked here | The picture with the waves |
| 10.3 | The way back along "who told me" is a shortest path | One must try all ways | Oliver asks his way back from Mill to Fish |
| 10.3 | With a pile in place of a queue one still finds everybody, but not the distances | Newest first is just as good | The messenger who always runs on |
| 10.3 | The triangle inequality, the diameter, and infinity for an island out of reach | Each island hears the news | The ferry stops hear nothing |
| 10.4 | Depth-first search: go on while there is a new island, else go back along the thread | Without a map one gets lost | The wool of Oliver's jersey in the Reeds |
| 10.4 | The thread is a tree, and each other bridge goes back to an island on the thread behind you | A side bridge can lead to a finished corner | No bridge joins two finished corners |
| 10.4 | A bridge of the graph is an edge that no cycle contains. Its loss makes exactly one more group | Each wooden bridge is one | One bridge is closed, and there is a way around or not |
| 10.4 | The second number: go only forward along the thread, to islands with larger numbers, then use at most one side bridge, and take the lowest number that you can reach. A thread bridge is a graph bridge exactly when it is larger than the number of the upper end | One must close each bridge in turn | The two chalk numbers on each post |
| 10.4 | One walk finds them all | 13 bridges need 13 trials | The ducks are disturbed once |
| 10.5 | An Eulerian trail uses each edge exactly once | It is a matter of patience | The yearly knock on each plank |
| 10.5 | In and out: at most two places can have an odd number | Somebody clever would find a way | Four odd parts in the old town |
| 10.5 | Two odd places: start at one and end at the other | One can start anywhere | Oliver starts at the Upper Bank |
| 10.5 | If the numbers are even and all edges lie in one component, it works: walk until you are stuck, then splice | The condition says only when it fails | The second walk is sewn into the first |
| 10.5 | Both conditions are needed | Even numbers are enough | Two triangles |
| 10.6 | A Hamiltonian cycle visits each vertex once and comes home | It is the same question as in 10.5 | The supper of twenty courses |
| 10.6 | To say yes, show the round trip. To say no, give a reason: k islands removed, more than k pieces left | No answer means no way | The two landing islands and the three huts |
| 10.6 | The search is long, and nobody knows a fast method or a proof that there is none | A computer tries everything quickly | The table of the search |
| 10.6 | Dirac: with n at least 3 and at least n/2 bridges at each island there is always a round trip | A condition must be needed as well as enough | Six islands, turned round on a rope |
| 10.7 | Bipartite: two colours so that each edge joins different colours | One can always repaint | The bridge with a red and a white end |
| 10.7 | On each walk the colours change by turns, so an odd cycle forbids the two colours | It is the fault of the painter | Five bridges in a ring |
| 10.7 | Without an odd cycle the parity of the distance is a right colouring | One must try all colourings | The painters go out in waves |
| 10.7 | A bad bridge joins two islands of the same distance and shows an odd cycle | A failure proves nothing | Two threads back to the meeting point |
| 10.7 | In one piece there are exactly two colourings | The painter has a free choice at each island | Only the first pot is free |

## The scenes and the endings

| Tale | Way in | Odd event | Last question |
| --- | --- | --- | --- |
| A Walk with Detours | The cat comes home with a bill | The scissors do not need the map | What if there is no way? |
| What Hangs Together | A man pours tea for himself | Nine keepers shout numbers, and that is enough | Who hears first? |
| Rings around the Stone | The professor caught nothing | The length of the fish is the distance | Which bridge must stay open? |
| The Bridge That Must Not Break | The planks sound hollow | The jersey gets shorter | Can one cross each bridge once? |
| All of Them, Once | An inspection has failed for thirty-one years | The sea builds the missing way | Can one visit each island once? |
| Twenty Islands, None Twice | Twenty invitations | The rule of yesterday says nothing | What makes a ring go wrong? |
| Two Kinds of Landings | A bridge with two different ends | The last bridge fits nowhere | How few lines hold everything? |
