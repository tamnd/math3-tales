# Plan: The City That Never Slept

A1, Chapter 9, sections 9.1 to 9.6 and the workshop. This page is for writers. The place is a city that works by day and by night: three squares, four islands with bridges, Clara's table with two copper vessels, the clock tower, a street with lamps.

The question of the chapter: what happens in a city where the same machine runs again and again? The answer: rest, growth or an endless turn, and the eigenvalues say which.

## The knowledge list

| Section | Idea | Wrong belief | Scene |
| --- | --- | --- | --- |
| 9.1 Markov chains | One cannot know where Arthur is, but one can know the chances. A probability vector has parts that are not negative and add to 1 | Nothing can be known about a man who obeys a coin | Oliver wants to give a hat back to Arthur |
| 9.1 | Column $j$ of the matrix $P$ says where the chance in place $j$ goes. Each column adds to 1, so no chance is lost | One must draw each possible walk | Oliver's tree of walks goes out of the door of the café. Alice moves three heaps of sugar |
| 9.1 | After $k$ steps the chances are $P^k\mathbf x_0$ | A new sum is necessary for each hour | A table of the hours 0 to 5 |
| 9.1 | The next step needs only the present place. This is the Markov property, and some walks do not have it | After four heads, tails is due | Oliver looks at the coin and believes that it has a debt |
| 9.1 | A steady state $\mathbf q$ satisfies $P\mathbf q=\mathbf q$. What goes out is equal to what comes in. Arthur walks, but the chances rest | Rest means that Arthur stops | Equal streams between the squares, and a slow square on Sunday with (1/4, 1/4, 1/2) |
| 9.1 | A coin with two tails never settles. A coin with two heads never forgets the start. If some power of $P$ has only positive numbers, there is one steady state and each start goes to it | Each chain settles | The two coins from the joke shop |
| 9.1 | The start is forgotten at the speed of the next eigenvalue, here by one half each hour | The start matters for ever | Two starts that come together |
| 9.2 PageRank | To count votes is not enough. A vote weighs as much as the person who gives it | The person with the most votes wins | A poll with cousins and buns |
| 9.2 | Each person divides the rank between the persons that they name: $M\mathbf r=\mathbf r$. The circle is not a fault, because it is a steady state | A definition in a circle says nothing | Oliver walks from door to door and asks for a name |
| 9.2 | The share of the visits of a random walker is the rank | A walker without a plan finds nothing | A tally on four doors |
| 9.2 | Three faults: a person who names nobody, a closed group, and a cycle | The walk always gives an answer | The silent clock mender, and two sisters who name only each other |
| 9.2 | The repair: follow a name with chance $\alpha$, and with chance $1-\alpha$ go to a random door. Then all numbers are positive, and 9.1 gives one answer | The jump spoils the answer | A die in Oliver's pocket |
| 9.2 | The sum is a repeated product, and each round makes the error at least $\alpha$ times as small. A larger $\alpha$ hears the votes better but is slower | One must solve a system with millions of unknowns | A table of rounds |
| 9.2 | The rank says who is recommended and not who is good | The first name is the best person | The last page of the newspaper |
| 9.3 Laplacian | A graph has vertices and edges, and $A$ and $D$ store it. $L=D-A$ | The shape of the map matters | The map of Rowan without water |
| 9.3 | $(L\mathbf u)_i$ is the sum of the differences between place $i$ and its neighbours | A matrix of a map cannot say what happens on it | Four tanks of warm water |
| 9.3 | $\mathbf u^{\mathsf T}L\mathbf u$ is the sum of the squares of the differences over the edges, so it is never negative. $L=B^{\mathsf T}B$, and the direction of an edge does not matter | The islands must be examined one by one | The bridges grumble |
| 9.3 | $L\mathbf u=\mathbf 0$ exactly when each connected part has one level. The number of zero eigenvalues is the number of parts | Many bridges mean that all is connected | Six islands and six bridges, in two groups |
| 9.3 | The second eigenvalue says how well the graph hangs together, and the signs of its vector show where it breaks most easily | Connected is only yes or no | The one bridge between two groups |
| 9.3 | Use: heat, groups of friends, pictures | A graph is only for bridges | A table of uses |
| 9.4 Linear ODEs | In a continuous change the matrix gives the speed and not the next state: $\mathbf x'=A\mathbf x$ | The speed stays as it is at the start | Oliver says that the tea is even after 3 minutes and 20 seconds |
| 9.4 | Along an eigenvector the system is one number: $e^{\lambda t}\mathbf v$ | Two vessels make two problems that one must solve together | The middle and the gap |
| 9.4 | Each start is a mixture of eigenvectors. Solve each part and add | A new start needs a new method | (80, 20) = 50 (1, 1) + 30 (1, −1) |
| 9.4 | The gap halves in each equal time and is never exactly 0 in the model | They become equal at some minute | Oliver waits with a thermometer |
| 9.4 | A phase portrait shows all starts at once. Paths do not cross | A graph over time is the only picture | A tea leaf that follows arrows |
| 9.4 | The sign of $\lambda$ and its imaginary part give node, saddle, spiral and centre | All systems go to rest | Four saucers |
| 9.4 | A lamp that swings needs two numbers, place and speed. Then a second order equation is a system | A swing is not of this type | The lamp above the table |
| 9.4 | When it fails: a constant heat from outside moves the point of rest, and a square of $x$ breaks the method | Each change is linear | The cold room |
| 9.5 Matrix exponential | $e^{tA}$ takes each start to the state at time $t$ | One must go through each minute | The old clock with one handle |
| 9.5 | Many small steps $I+\frac tnA$ have a limit, and this limit is the series $I+tA+\frac{t^2}{2}A^2+\dots$ | One large step is good enough | A walk round the clock face with 1, 2, 4 and many steps |
| 9.5 | The series for the turn: arrows that turn by a right angle and become short. The result is a rotation | An infinite sum has no end | The arrows of the hand |
| 9.5 | $e^{tA}$ is not the exponential of each number | One presses the key $e^x$ on each cell | Oliver's clock jumps at time 0 |
| 9.5 | $e^{0}=I$, times add, and time can go back | An exponential machine has no inverse | The handle turns back |
| 9.5 | Eigenvectors make it cheap: $Pe^{tD}P^{-1}$. If there are not enough of them, the series still works | One must always add many terms | The two vessels in one matrix, and a shear |
| 9.5 | $e^{A+B}=e^Ae^B$ is sure only if $AB=BA$ | The rule for numbers holds | Two orders of two handles |
| 9.6 Stability | Stable: each small push dies. Some things return, some turn for ever, some grow | What is quiet is stable | The brass band goes through Lamp Street |
| 9.6 | For $\mathbf x'=A\mathbf x$: stable exactly when all real parts are negative. The real part decides the size, the imaginary part the turn | The size of $\lambda$ decides | Three fates, and the growing rumour |
| 9.6 | For steps: stable exactly when all $\lvert\lambda\rvert<1$. The two rules agree through $e^{h\lambda}$ | One rule serves both | Two maps: a half plane and a disc |
| 9.6 | For a $2\times2$ matrix: trace negative and determinant positive. A door with a damper: bang, close, creep | More damping is always quicker | The door of the bookshop |
| 9.6 | Euler's method can make a quiet system explode. Its step must be short enough | A sum on paper is as calm as the thing | Oliver's paper freezes one vessel and boils the other |
| 9.6 | Stable can first grow. An eigenvalue on the border needs care | Stable means calm at once | The swing that goes up before it goes down |
| 9.6 | Chapter: Arthur, the ranks, the islands and the vessels rest because all other parts die | Four different stories | The last table |

## The scenes and the endings

| Tale | Way in | Odd event | Last question |
| --- | --- | --- | --- |
| 9.1 | Three squares that each believe that they are the middle | A paper tree goes out of the café, and two false coins | If places can share chances, can people share fame? |
| 9.2 | Three winners of one poll | Oliver has nine cups of tea with two sisters | What does a map with no arrows on it know? |
| 9.3 | Four islands (Heron, Goose, Reed, Onion) that each call themselves the mainland | A bridge that grumbles | What happens between two ticks of the clock? |
| 9.4 | Two vessels that cannot keep a secret | Oliver waits for exactly fifty degrees | Is there one machine that jumps to any minute? |
| 9.5 | A clock that is right about everything but the time | The clock that jumps before it is started | What will come back to rest? |
| 9.6 | A brass band | A rumour grows from a puppy to a lion, and a sum freezes the tea | Try it at the kitchen table |
| Workshop | Arthur's table at night | Beans that walk | Can one measure the angle between two pieces of music? |
