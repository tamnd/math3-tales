---
title: Không vỡ mà cũng không xanh
form: 2
quote: "Miệng tôi có một vết mẻ nhỏ, và tôi có rất nhiều thời gian rảnh."
by: "Một chiếc tách không được chọn"
---

Quán cà phê bên kia sông viết thư ngắn lắm. Mảnh giấy ghim trên chiếc thùng rỗng chỉ có một dòng: "Xin lấy tách không (vỡ hoặc xanh)."

Trên bàn trong phòng ăn có mười hai cái tách. Alice và Oliver định xếp xong thùng này trước bữa trưa, nên mỗi người bắt đầu từ một đầu bàn. Được một phút thì cả hai dừng tay, tròn mắt nhìn nhau. Alice đang *bỏ* tách *ra*. Oliver đang *cho* tách *vào*.

"Cậu làm ngược rồi!" hai bạn cùng kêu lên.

Hai bạn đọc cùng một mảnh giấy. Đến cuối cùng, trong thùng có đúng những cái tách mà quán muốn không?

## Hai người, một chồng tách

Trên bàn có bốn loại tách. (Ở đây, bị nứt hay mất một miếng đều tính là vỡ.) Một cái vừa vỡ vừa xanh. Hai cái vỡ và trắng. Bốn cái lành và xanh. Năm cái lành và trắng.

![Hình 1. Mười hai cái tách. Bốn cái có viền vàng, nhưng lúc này chưa ai hỏi đến chuyện ấy.](figs/01-vi.svg)

Alice bắt đầu từ trong ngoặc. Trước hết cô tìm mọi cái "vỡ hoặc xanh" rồi đẩy hết vào sát tường. Có $1+2+4=7$ cái như thế. Thứ quán muốn là phần còn lại: $12-7=5$.

Oliver thì không xếp riêng thứ mình không cần. Cậu cầm từng cái tách lên và hỏi hai câu. *Bạn còn lành chứ? Bạn không xanh chứ?* Cái nào đáp "có" cả hai lần mới được vào thùng. Cậu cũng được năm cái.

Hai bạn đem ra so từng cái một. Năm cái này chính là năm cái kia.

![Hình 2. Alice đẩy cả một đống ra. Oliver hỏi mỗi cái tách hai câu. Còn lại vẫn là năm cái tách ấy.](figs/02-vi.svg)

Gọi $A$ là tập hợp các tách vỡ, $B$ là tập hợp các tách xanh, còn mười hai cái tách trên bàn là tập vũ trụ $U$. Alice đã lập phần bù của một hợp. Oliver đã lập giao của hai phần bù:

$$(A\cup B)^c=A^c\cap B^c$$

Hãy nhìn cái dấu nhỏ ở giữa. Bên trái là "hoặc", bên phải là "và". Đó là **luật De Morgan** thứ nhất.

## Tờ nhãn dán thùng

Oliver hài lòng lắm, liền viết một tờ nhãn để cậu bé giao hàng kiểm lại. Dòng chữ của quán có dấu ngoặc, mà Oliver thì không thích dấu ngoặc trên nhãn. Cậu viết: *không vỡ hoặc không xanh*. Cậu nghe hai câu thấy giống nhau.

Cậu bé giao hàng là người cẩn thận. Cậu ta đọc nhãn, nhìn vào thùng, thấy thùng vơi quá. Cậu ta cầm một cái tách trắng bị vỡ lên. Nó không vỡ, hoặc không xanh? Nó không xanh. Cho vào. Cậu ta cầm một cái tách xanh còn lành. Nó không vỡ. Cho vào. Lúc xe chạy, trong thùng có mười một cái tách, trên bàn còn một. Đó là cái duy nhất vừa vỡ *vừa* xanh.

![Hình 3. Những gì tờ nhãn cho vào thùng: mười một cái tách. Chỉ cái vừa vỡ vừa xanh ở lại nhà.](figs/03-vi.svg)

::: {.verse}
**Chiếc tách nứt**

| Tách kia trắng muốt, nứt đôi,
|     Bảo: "Tôi đâu có màu trời mà lo."
| Quán đem pha một ấm to,
|     Trà vừa rót xuống đã mò xuống khăn.
| Khách nhìn tách, khách nhìn chân,
|     Đôi giày biết trước, ướt dần từ lâu.
| Chỉ vì chữ "hoặc" giữa câu,
|     Trà đi, khách ướt, quán rầu một phen.
:::

Tờ nhãn ấy không hề vô nghĩa. Nó là lời đáp đúng cho một mảnh giấy khác: *không (vỡ và xanh)*. Chỉ có một cái vừa vỡ vừa xanh, tất cả những cái khác đều được đi. Đó là luật thứ hai:

$$(A\cap B)^c=A^c\cup B^c$$

| Trên giấy viết | Số tách hợp với lời ấy | Ký hiệu |
|---|---|---|
| không (vỡ hoặc xanh) | 5 | $(A\cup B)^c$ |
| không vỡ và không xanh | 5 | $A^c\cap B^c$ |
| không (vỡ và xanh) | 11 | $(A\cap B)^c$ |
| không vỡ hoặc không xanh | 11 | $A^c\cup B^c$ |

Hai luật có chung một quy tắc. Chữ "không" đi vào trong ngoặc, bám vào từng phần, còn chữ ở giữa thì lật lại: "hoặc" thành "và", "và" thành "hoặc".

## Mười hai cái tách chưa phải là chứng minh

Quán trả thùng về, kèm một lá thư phàn nàn, và lần này hai bạn gửi đúng năm cái. Giáo sư Abel đọc mảnh giấy, tờ nhãn và lá thư, rồi hỏi một câu. Các luật kia đã khớp với mười hai cái tách. Tuần sau, ở một ngôi nhà khác, sẽ có những cái tách khác. Làm sao biết các luật vẫn khớp?

Alice muốn thử thêm nhiều tách nữa. Oliver bảo không cần, và cậu nghĩ ra cách hay hơn. Một cái tách mới có thể có hoa văn mới hay vết nứt mới, nhưng mảnh giấy và tờ nhãn không hỏi đến những thứ ấy. Chúng chỉ hỏi tách có vỡ không và có xanh không. Với hai câu hỏi thì có bốn cặp câu trả lời, trong nhà này cũng như trong mọi nhà khác.

| Cái tách | thuộc $A\cup B$? | thuộc $(A\cup B)^c$? | thuộc $A^c$? | thuộc $B^c$? | thuộc $A^c\cap B^c$? |
|---|---|---|---|---|---|
| vỡ, xanh | có | không | không | không | không |
| vỡ, không xanh | có | không | không | có | không |
| lành, xanh | có | không | có | không | không |
| lành, không xanh | không | có | có | có | có |

Cột thứ ba và cột cuối giống nhau ở cả bốn hàng. Mỗi cái tách trên đời đều thuộc về một trong bốn hàng này, nên luật ấy dùng được cho mọi cái tách. Như thế *mới là* chứng minh. Mười hai cái tách kia chỉ là một lần thử. Còn nếu có loại nào không xuất hiện thì cũng chẳng sao, vì ở hàng ấy không có cái tách nào để gây rắc rối.

![Hình 4. Mỗi luật vẽ theo hai cách, màu xanh là đáp số. Bên trái, sọc là phần trong ngoặc, còn lại là xanh. Bên phải, $A^c$ và $B^c$ mỗi bên một kiểu sọc: với "và" thì chỗ xanh phải có đủ hai kiểu sọc, với "hoặc" thì một kiểu là đủ.](figs/04-vi.svg)

Không cần bảng, ta cũng viết được chứng minh ấy cho một phần tử $x$ của $U$, thành một chuỗi "khi và chỉ khi":

$$
\begin{aligned}
x\in(A\cup B)^c&\iff\text{không }(x\in A\text{ hoặc }x\in B)\\
&\iff x\notin A\text{ và }x\notin B\\
&\iff x\in A^c\cap B^c
\end{aligned}
$$

Bước đầu và bước cuối chỉ nói lại nghĩa của các dấu. Bước giữa là một luật về mệnh đề, bạn đã gặp ở Chương 1. Mọi luật về tập hợp đều như thế: đằng sau $\cup$ là "hoặc", đằng sau $\cap$ là "và", đằng sau phần bù là "không". Cứ mỗi luật về ba chữ này, ta được tặng thêm một luật về tập hợp. Chẳng hạn, "$P$ và $Q$" cũng là "$Q$ và $P$", nên $A\cap B=B\cap A$.

Thang máy cũng biết luật này. Thang không được chạy nếu cửa mở hoặc chở quá nặng. Vậy khi nào nó được chạy? Khi cửa đóng *và* không chở quá nặng. Người thợ nào viết nhầm chữ "hoặc" vào đó sẽ có một chiếc thang để cửa mở mà vẫn chạy, miễn là trong thang ít người.

## Những luật được tặng thêm

Buổi chiều có một bà đến gõ cửa. Bà ghép tranh bằng mảnh sứ, và muốn lấy tách vỡ, nhưng phải là loại xanh hoặc có viền vàng. Gọi $C$ là tập hợp các tách có viền vàng. Có thể gom "xanh hoặc viền vàng" lại trước, rồi tìm cái vỡ trong đó. Cũng có thể lấy những cái vỡ và xanh, lấy những cái vỡ và có viền vàng, rồi dồn vào nhau. Cách nào cũng ra hai cái tách ấy.

$$A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$$

Trông nó giống $2\cdot(3+4)=2\cdot3+2\cdot4$, nên người ta gọi nó là **luật phân phối**. Nhưng tập hợp còn hơn số một bậc. Với tập hợp, đổi chỗ hai dấu cho nhau thì luật vẫn đúng:

$$A\cup(B\cap C)=(A\cup B)\cap(A\cup C)$$

Hãy thử với những cái tách. Vế trái là ba cái tách vỡ, thêm một cái tách xanh có viền vàng: bốn cái. Vế phải có hai danh sách. Bảy cái vỡ hoặc xanh, sáu cái vỡ hoặc có viền vàng. Những cái nào có tên trong cả hai danh sách? Cái vỡ nào cũng có. Còn cái lành thì phải xanh mới vào được danh sách thứ nhất, và phải có viền vàng mới vào được danh sách thứ hai. Vậy vẫn là bốn cái ấy.

Bây giờ thử với số xem: $2+3\cdot4=14$, còn $(2+3)\cdot(2+4)=30$.

![Hình 5. Hai luật phân phối, mỗi luật vẽ theo hai cách. Hai phần của công thức có hai kiểu sọc. Với ∩ thì chỗ xanh phải có đủ hai kiểu sọc, với ∪ thì một kiểu là đủ. Hình màu xanh bên trái và bên phải giống hệt nhau.](figs/05-vi.svg)

Ba câu hỏi cho tám loại, và ba vòng vẽ được đủ tám loại. Vì thế ở đây hình vẽ cũng là một chứng minh, nếu ta xem đủ cả tám chỗ: chỗ nào cũng hoặc xanh ở cả hai bên, hoặc không xanh ở bên nào. Với bốn tập hợp thì có $16$ loại, và bốn vòng *tròn* không vẽ được đủ. Xưởng của chương sẽ quay lại chuyện này. Còn bảng $16$ hàng thì vẫn dùng được, chuỗi "khi và chỉ khi" cũng vậy.

## Một luật không phải là luật

Trên khay có ba cái tách vỡ. Oliver đặt thêm cả năm cái tách xanh lên, rồi lại nhấc tất cả tách xanh xuống. "Tớ thêm $B$ vào, rồi bớt $B$ đi," cậu nói, "thế là lại còn $A$."

Trên khay còn hai cái tách.

![Hình 6. Ba cái tách vỡ, rồi tách xanh đến, rồi tách xanh đi. Có một cái đi theo, tuy nó ở đó từ đầu.](figs/06-vi.svg)

Cái tách vừa vỡ vừa xanh ở trên khay từ đầu, và nó đi cùng những cái tách xanh khác. Vì thế $(A\cup B)\setminus B=A$ *không phải* là luật, và một chiếc khay đủ để cho thấy điều đó. Phản ví dụ nhỏ hơn nữa là $A=B=\{1\}$: vế trái chẳng còn gì, vế phải có số $1$. Đẳng thức đúng là $(A\cup B)\setminus B=A\setminus B$. Luật sai kia chỉ thành đúng trong một trường hợp: khi không có cái tách vỡ nào màu xanh, viết bằng ký hiệu là $A\cap B=\varnothing$.

## Con đường đã đi

![Hình 7. Các luật về tập hợp đứng trên ba chữ nhỏ.](figs/07-vi.svg)

::: {.verse}
**Khi chữ "không" vào ngoặc**

| Chữ "không" xin vào ngoặc,
| Bước vào thì tách đôi.
| Một nửa đi với "vỡ",
| Nửa kia "xanh" giữ rồi.
|
| Chữ "hoặc" đang đứng giữa
| Liền lật thành chữ "và".
| Nếu "và" đang đứng đó,
| Thành "hoặc" lúc bước ra.
|
| Ai quên thay chữ giữa
| Sẽ gửi tách vỡ đi.
| Quán bên sông rót nước,
| Chẳng ai uống được gì.
:::

Bà ghép tranh xin luôn cả tờ nhãn, vì bà thích màu của nó. Việc tiếp theo, bà Quonna bảo, là cái kệ dài ngoài hành lang. Các hộp trên kệ mang số $1$, $2$, $3$ và cứ thế tiếp tục, hộp sau nhỏ hơn hộp trước. Alice đi trước để tìm chiếc hộp cuối cùng, và đến bữa tối vẫn chưa thấy về. Có thứ gì nằm trong *tất cả* những chiếc hộp ấy không?

## Bí mật toán học

> Cho các tập hợp $A$, $B$, $C$.
>
> **Luật De Morgan**, với $A,B\subseteq U$: $(A\cup B)^c=A^c\cap B^c$ và $(A\cap B)^c=A^c\cup B^c$.
>
> **Luật phân phối:** $A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$ và $A\cup(B\cap C)=(A\cup B)\cap(A\cup C)$.
>
> **Các luật đầu tiên:** $A\cup B=B\cup A$, $(A\cup B)\cup C=A\cup(B\cup C)$, $A\cup A=A$, và cũng như thế với $\cap$. Ngoài ra $A\cup\varnothing=A$, $A\cap\varnothing=\varnothing$ và $A\cap B\subseteq A\subseteq A\cup B$.
>
> **Viết quan hệ tập con thành đẳng thức:** $A\subseteq B$ khi và chỉ khi $A\cap B=A$.

Các luật đầu tiên nói rằng thứ tự và dấu ngoặc không quan trọng, chừng nào mọi dấu còn giống nhau. $A\cup A=A$ nghĩa là không có gì được tính hai lần: các tách vỡ gộp với các tách vỡ thì vẫn là ba cái ấy. Khi $\cup$ và $\cap$ đứng chung một dòng thì phải có ngoặc.

Luật cuối cùng, nói bằng tách: xem lần lượt các tách vỡ, chỉ giữ lại cái xanh. Ta được $A\cap B$. Nếu tách vỡ nào cũng xanh thì ta giữ lại tất cả, và $A\cap B=A$. Nếu có một cái tách vỡ màu trắng thì cái ấy bị bỏ ra, và $A\cap B$ không phải là $A$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $(A\cup B)^c=A^c\cap B^c$ | Hai người, năm cái tách | Đưa chữ "không" vào trong ngoặc |
| $(A\cap B)^c=A^c\cup B^c$ | Mười một cái tách, một cái ở nhà | Hiểu tờ nhãn ngắn thật ra nói gì |
| Bảng các loại | Bốn hàng cho mọi cái tách trên đời | Chứng minh bằng một số hữu hạn trường hợp |
| Chuỗi "khi và chỉ khi" | Chữ ở giữa lật lại | Chứng minh cho tập hợp lớn nhỏ tùy ý |
| $(A\cup B)\setminus B=A\setminus B$ | Trên khay có ba cái, rồi còn hai | Coi chừng những quy tắc mượn của phép cộng |

## Thử nghĩ xem

1. Trên cửa có tấm biển "Không nhận (chó hoặc xe đạp)". Hãy nói lại mà không dùng dấu ngoặc. Ai được vào?
2. Thử cả hai luật De Morgan với $U=\{1,\ldots,8\}$, $A=\{1,2,3\}$ và $B=\{3,4\}$.
3. Có phải $A\setminus(B\setminus C)=(A\setminus B)\setminus C$ với mọi tập hợp không? Hãy thử $A=B=C=\{1\}$.

::: {.answers}
**Lời giải.** 1. "Không nhận chó và không nhận xe đạp". Theo luật thứ nhất, ai không phải là chó mà cũng không phải là xe đạp thì được vào. 2. $A\cup B=\{1,2,3,4\}$, phần bù là $\{5,6,7,8\}$. $A^c=\{4,5,6,7,8\}$ và $B^c=\{1,2,5,6,7,8\}$ có chung đúng các số $5,6,7,8$. $A\cap B=\{3\}$, phần bù là $\{1,2,4,5,6,7,8\}$, và đó cũng là $A^c\cup B^c$. 3. Không. Ở vế trái, $B\setminus C=\varnothing$ và $A\setminus\varnothing=\{1\}$. Ở vế phải, $A\setminus B=\varnothing$, bớt nữa thì vẫn rỗng.
:::

## Ghi chú lịch sử

**Luật cũ, tên trẻ.** Hai luật về chữ "không" có trước Augustus De Morgan (1806 đến 1871), người mà chúng mang tên. Các nhà logic thời Trung Cổ đã biết chúng, và chúng được viết ra trong cuốn *Summa Totius Logicae* của William xứ Ockham, sống khoảng từ năm 1287 đến năm 1347. De Morgan tìm lại được chúng. Năm 1850, ông viết đại ý rằng phủ định của một phép "gộp" là phép "ghép" các phủ định của từng phần. "Gộp" của ông là chữ "hoặc", "ghép" là chữ "và". Đến năm 1918, C. I. Lewis đã gọi đó là "định lí De Morgan".

*Nguồn: Earliest Known Uses of Some of the Words of Mathematics (D), MacTutor, Đại học St Andrews.*
