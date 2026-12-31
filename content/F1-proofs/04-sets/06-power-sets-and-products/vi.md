---
title: Mọi cách xếp ba chiếc mũ
form: 2
quote: "Một cái đầu là đủ rồi, miễn là đi qua cửa cho cẩn thận."
by: "Ông khách có ba chiếc mũ"
---

Ông khách lên gác xép, đội cả ba chiếc mũ cùng một lúc: trên đầu là mũ ngủ, trên mũ ngủ là mũ rơm, trên mũ rơm là mũ chóp cao. "Ở nhà tôi không chọn được," ông nói. "Thế nên thứ Sáu ra ga tôi sẽ chọn."

Vì vậy ông mới cần hộp. Hôm thứ Sáu ông có thể chọn cách nào thì phải có sẵn một chiếc hộp cho cách ấy, trên nắp dán danh sách những chiếc mũ. Đến lúc đó ông chỉ cần nói một tiếng với người khuân vác.

Oliver cầm bút chì và bắt tay vào xếp. Ba hộp có một mũ. Ba hộp có hai mũ. Một hộp có cả ba. Thế là bảy, cậu không bỏ sót gì, và cậu thắt một chiếc nơ lên hộp cuối cùng.

Ông khách đi dọc hàng hộp, cúi chào từng chiếc. Rồi ông hỏi hộp thứ tám đâu. Hộp nào cơ?

![Hình 1. Ông khách, ba chiếc mũ và bảy chiếc hộp của Oliver.](figs/01-vi.svg)

## Chiếc hộp dành cho không mũ nào

"Giả sử thứ Sáu tôi không muốn mang chiếc nào," ông khách nói.

"Thế thì bác chẳng cần hộp," Oliver đáp.

"Nhưng người khuân vác sẽ đứng tay không, rồi anh ta tưởng mình bỏ quên thứ gì."

Nói thế cũng phải. "Không mang mũ nào" là một cách chọn như mọi cách khác. Nó cũng cần một danh sách, và trên danh sách ấy không có gì. Bà Quonna xuống bếp, mang lên chiếc hộp dẹt màu xám mà Oliver đã xếp hôm thứ Hai. Lần đầu tiên trong đời, nó là chiếc hộp cần tìm.

Như vậy có tám hộp. Bà Quonna đã khâu vào mỗi chiếc mũ một con số: $1$ cho mũ chóp cao, $2$ cho mũ rơm, $3$ cho mũ ngủ. Tám danh sách trông thế này:

$$
\begin{gathered}
\varnothing\\
\{1\},\quad\{2\},\quad\{3\}\\
\{1,2\},\quad\{1,3\},\quad\{2,3\}\\
\{1,2,3\}
\end{gathered}
$$

Mỗi danh sách là một tập con của $A=\{1,2,3\}$, và không thiếu tập con nào. Tập hợp gồm mọi tập con của $A$ gọi là **tập lũy thừa** của $A$, viết là $\mathcal P(A)$.

![Hình 2. Tám chiếc hộp. Chiếc rỗng là chiếc dễ bị quên.](figs/02-vi.svg)

::: {.verse}
**Bài ca của ông khách**

| Đầu thì có một mà thôi,
|     Mũ thì ba chiếc, chọn rồi lại thay.
| Mũ cao hợp phố ban ngày,
|     Mũ rơm hợp nắng, gió bay xuống đồng.
| Còn kia mũ ngủ, chăn bông,
|     Cả ba đều muốn, mà lòng chẳng yên.
| Thôi thì hộp rỗng đem lên,
|     Xách đi cho nhẹ, khỏi phiền đến ai.
:::

## Thêm một chiếc mũ

Làm sao biết chắc rằng không có hộp thứ chín? Lúc có bảy hộp, trông cũng đủ cả rồi.

Alice hỏi từng chiếc mũ một: cậu có đi không? Mũ chóp cao có hai cách trả lời. Với mỗi cách ấy, mũ rơm có hai cách, rồi với mỗi cách nữa, mũ ngủ lại có hai. Vậy có $2\cdot2\cdot2=8$ dãy câu trả lời. Mỗi dãy cho một hộp, và hai dãy khác nhau cho hai hộp khác nhau, vì chúng trả lời khác nhau về ít nhất một chiếc mũ. Cũng không còn hộp nào nằm ngoài, vì hộp nào cũng tự trả lời được cả ba câu.

Bấy giờ ông khách sực nhớ ở nhà còn chiếc mũ thứ tư, nhỏ, xanh lá, có cắm lông chim. Thêm một mũ thì thêm một hộp, Oliver nghĩ, và cậu đi lấy hộp thứ chín. Nhưng mỗi hộp trong tám hộp cũ có thể giữ nguyên, hoặc nhận thêm chiếc mũ xanh lá. Mỗi hộp thành hai, nên có mười sáu hộp.

![Hình 3. Mỗi chiếc mũ mới làm số hộp tăng gấp đôi: 1, 2, 4, 8.](figs/03-vi.svg)

| Số mũ | Tính thế nào | Số hộp |
|---|---|---|
| $0$ | chỉ có hộp rỗng | $1$ |
| $1$ | $2\cdot1$ | $2$ |
| $2$ | $2\cdot2$ | $4$ |
| $3$ | $2\cdot4$ | $8$ |
| $4$ | $2\cdot8$ | $16$ |
| $10$ | gấp đôi mười lần | $1024$ |

Với $n$ chiếc mũ thì có $2^n$ hộp. Khi $n=0$, ta được $2^0=1$, và thế là phải: người chẳng có mũ nào vẫn có một cách chọn, là chiếc hộp rỗng. Một tiệm bánh pizza có mười loại nhân thì ghi được $1024$ loại bánh khác nhau lên thực đơn, và loại đầu tiên chẳng có nhân gì.

![Hình 4. Tám chiếc hộp ở các đỉnh của một hình lập phương. Đi dọc một cạnh là cho vào hoặc lấy ra một chiếc mũ.](figs/04-vi.svg)

Ông khách không muốn xếp chiếc mũ xanh lá. Ông vẫn giữ con số ba.

## Một thùng đầy hộp

Bà Quonna cho cả tám chiếc hộp vào một cái thùng lớn. "Mũ chóp cao có trong thùng không?" giáo sư Abel hỏi, tay đang giữ nắp thùng.

Có chứ, Oliver định nói, nhưng rồi cậu nhớ đến chiếc cúc trong hộp thiếc. Trong thùng có tám món, và món nào cũng là một chiếc hộp. Mũ chóp cao không phải là một trong số đó. Trong thùng có $\{1\}$, tức là chiếc hộp chỉ đựng mũ chóp cao, mà cái hộp ấy thì không phải là cái mũ. Vì thế $\{1\}\in\mathcal P(A)$, nhưng $1\notin\mathcal P(A)$.

Nhờ cái thùng này, hai quan hệ không bao giờ được lẫn với nhau có một chiếc cầu nối:

$$S\in\mathcal P(A)\iff S\subseteq A$$

Là *một món trong thùng* cũng chính là *một tập con của các chiếc mũ*. Còn thùng của người không có mũ nào thì đựng gì? Một chiếc hộp, và hộp ấy rỗng: $\mathcal P(\varnothing)=\{\varnothing\}$. Bản thân cái thùng thì không rỗng.

![Hình 5. Bên trái là ba chiếc mũ. Bên phải là cái thùng. Trong thùng chỉ có hộp, không có chiếc mũ nào nằm rời.](figs/05-vi.svg)

## Ngày trước, đêm sau

Hộp $\{2,3\}$ gây phiền ngay cả khi chưa đến thứ Sáu. Ông khách đem ra dùng thử. Ông muốn một chiếc đội ban ngày, một chiếc đội ban đêm. Thế là ông xuống uống trà với mũ ngủ trên đầu, còn lúc nằm nghỉ thì đội mũ rơm, và nó đâm vào tai. Danh sách chỉ ghi những chiếc mũ nào, không ghi chiếc nào trước. Mà danh sách như thế là đúng phép, vì $\{2,3\}=\{3,2\}$.

Những lúc như vậy ta cần một **cặp có thứ tự**. Cặp có chỗ thứ nhất và chỗ thứ hai, viết trong ngoặc tròn. $(2;3)$ nghĩa là: ban ngày mũ rơm, ban đêm mũ ngủ. $(3;2)$ là một cặp khác. Hai cặp chỉ bằng nhau khi giống nhau ở chỗ thứ nhất *và* giống nhau ở chỗ thứ hai. Cũng có cặp $(1;1)$: mũ chóp cao, cả ngày lẫn đêm.

Cặp có phải là một loại đồ mới, khiến bà Quonna phải mua thêm loại hộp mới không? Alice chẳng muốn mua gì cả. Cô đặt hai chiếc hộp vào trong một chiếc hộp. Hộp thứ nhất chỉ đựng chiếc mũ ban ngày, hộp thứ hai đựng cả hai chiếc:

$$(2;3)\quad\text{trở thành}\quad\{\{2\},\{2,3\}\}$$

Bây giờ đọc được thứ tự rồi, tuy chẳng chiếc hộp nào biết thứ tự là gì. Chiếc mũ nằm trong *mọi* hộp nhỏ là chiếc thứ nhất. Chiếc còn lại là chiếc thứ hai. Nếu không có chiếc còn lại, như ở $\{\{1\}\}$, thì chiếc thứ nhất giữ cả hai chỗ. Vì thế không ai nhầm được hai cặp khác nhau.

![Hình 6. Một chiếc hộp có hai mũ không cho biết chiếc nào trước. Hai chiếc hộp trong một chiếc hộp thì cho biết.](figs/06-vi.svg)

## Mũ và áo khoác

Ông khách còn có hai chiếc áo khoác, một xám, một đỏ. Có bao nhiêu cách ra phố với một chiếc mũ và một chiếc áo? Ba với hai là năm, Oliver bảo. Rồi cậu kẻ bảng.

| | mũ chóp cao | mũ rơm | mũ ngủ |
|---|---|---|---|
| **áo xám** | (chóp cao; xám) | (rơm; xám) | (ngủ; xám) |
| **áo đỏ** | (chóp cao; đỏ) | (rơm; đỏ) | (ngủ; đỏ) |

Mỗi chiếc áo có một hàng ba cặp, và có hai hàng: $2\cdot3=6$. Tập hợp gồm tất cả các cặp ấy là **tích Descartes** $A\times B$, với $A$ là tập hợp các mũ, $B$ là tập hợp các áo. $B\times A$ cũng có sáu cặp, nhưng là những cặp khác, vì ở đó áo đứng trước. Còn khi cả hai chiếc áo đều nằm ở tiệm giặt thì chẳng có cặp nào, dù ông có bao nhiêu mũ đi nữa: $A\times\varnothing=\varnothing$.

![Hình 7. Bảng mũ và áo khoác. Mỗi ô trong bảng là một cặp.](figs/07-vi.svg)

Mỗi lần tìm ghế trong nhà hát là bạn dùng một cặp như thế: hàng trước, số ghế sau. Mỗi điểm trên giấy kẻ ô cũng là một cặp hai số. Cả mặt phẳng là $\mathbb R\times\mathbb R$.

## Con đường đã đi

![Hình 8. Từ một câu hỏi cho mỗi chiếc mũ đến cái thùng và cái bảng.](figs/08-vi.svg)

::: {.verse}
**Gấp đôi**

| Chưa có chiếc mũ nào,
| Vẫn có một hộp rồi.
| Trong hộp không có mũ,
| Một hộp, thế mà thôi.
|
| Mũ đến, hộp nào cũng
| Được hỏi: "Có hay không?"
| Một giữ nguyên, một nhận,
| Thế là hộp thêm đông.
|
| Hai hộp thành bốn hộp,
| Bốn hộp thành tám ngay.
| Ba mũ là chừng ấy,
| Đếm chưa hết hai tay.
|
| Hộp quên ai đến trước,
| Cặp thì nhớ từng người:
| Mũ rơm rồi mũ ngủ,
| Đúng thứ tự, xin mời!
:::

Đến tối thì mọi thứ đã vào hộp, trừ các bản danh sách. Có cả một tập hồ sơ đầy danh sách, và bà Quonna cần một bản danh sách cho tập hồ sơ. Có mấy bản hơi lạ: một bản ghi cả tên của chính nó. Bà lật đi lật lại bản ấy. Danh sách có được phép làm thế không, và nếu gom mọi bản *không* làm thế lại thì chuyện gì xảy ra?

## Bí mật toán học

> **Tập lũy thừa:** $\mathcal P(A)$ là tập hợp gồm mọi tập con của $A$. Vậy $S\in\mathcal P(A)$ khi và chỉ khi $S\subseteq A$. Nếu $A$ có $n$ phần tử thì $\mathcal P(A)$ có $2^n$ phần tử.
>
> **Cặp có thứ tự:** $(a;b)=(c;d)$ khi và chỉ khi $a=c$ và $b=d$.
>
> **Tích Descartes:** $A\times B$ là tập hợp gồm mọi cặp $(a;b)$ với $a\in A$ và $b\in B$. Nếu $A$ có $m$ phần tử, $B$ có $n$ phần tử thì $A\times B$ có $m\cdot n$ phần tử.

Kí hiệu $\mathcal P(A)$ đọc là "tập lũy thừa của $A$", và cái tên ấy hợp với các lũy thừa của hai. $A\times B$ đọc là "A nhân B", và số phần tử cũng được nhân với nhau. Ngoặc nhọn quên thứ tự, ngoặc tròn thì nhớ. Có một kí hiệu phải cẩn thận: $(0;1)$ có thể là một cặp, cũng có thể là một khoảng như ở 4.1, và chỉ câu văn chung quanh mới cho biết là cái nào.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\mathcal P(A)$ | Cái thùng đựng tám chiếc hộp | Mọi tập con cùng một lúc |
| $\varnothing\in\mathcal P(A)$ | Chiếc hộp dẹt màu xám, rốt cuộc cũng có việc | Đừng quên trường hợp "chẳng có gì" |
| $2^n$ | Mỗi chiếc mũ đáp có hoặc không | Đếm tập con |
| $(a;b)$ | Một mũ ban ngày, một mũ ban đêm | Khi thứ tự quan trọng |
| $A\times B$ | Bảng mũ và áo khoác | Đếm cặp, gọi tên điểm của mặt phẳng |

## Thử nghĩ xem

1. Một bà có năm chiếc mũ thì cần bao nhiêu hộp? Trong đó có bao nhiêu hộp đựng đủ cả bộ?
2. $\mathcal P(\mathcal P(\{1\}))$ có bao nhiêu phần tử?
3. Hãy viết ra mọi cặp của $\{0,1\}\times\{0,1\}$. Có bao nhiêu bộ ba $(x;y;z)$ với $x,y,z\in\{0,1\}$, và chúng có liên quan gì đến ba chiếc mũ?

::: {.answers}
**Lời giải.** 1. $2^5=32$ hộp, và đúng một hộp đựng cả năm chiếc. 2. $\mathcal P(\{1\})=\{\varnothing,\{1\}\}$ có hai phần tử, nên tập lũy thừa của nó có $2^2=4$ phần tử. 3. $(0;0),(0;1),(1;0),(1;1)$. Có $2\cdot2\cdot2=8$ bộ ba. Nếu đọc $1$ là "đi" và $0$ là "ở nhà" thì mỗi bộ ba là một trong tám chiếc hộp.
:::

## Ghi chú lịch sử

**Hai chiếc hộp trong một chiếc hộp.** Có thể ghép một cặp có thứ tự chỉ bằng tập hợp, thành $\{\{a\},\{a,b\}\}$: Kazimierz Kuratowski viết điều ấy năm 1921. Hồi trẻ ông muốn làm kĩ sư, và tháng 10 năm 1913 ông bắt đầu học ở Glasgow. Trong sổ của trường, ông được ghi tên là Casimir Kuratov. Cuối năm thứ nhất, ông đoạt giải toán của lớp. Ông về Ba Lan nghỉ hè, tháng 8 năm 1914 chiến tranh nổ ra, và ông không quay lại được nữa.

*Nguồn: Zermelo's Axiomatization of Set Theory, Stanford Encyclopedia of Philosophy; tiểu sử Kazimierz Kuratowski, MacTutor, Đại học St Andrews.*
