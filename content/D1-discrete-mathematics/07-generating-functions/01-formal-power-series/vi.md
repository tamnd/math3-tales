---
title: Mỗi chiếc kẹp một con số
form: 2
quote: "Chúng tôi chưa làm mất chiếc tất nào. Chúng tôi chỉ phơi xa hơn chỗ quý khách chịu khó đi bộ tới."
by: "Giấy dán ở cửa sổ nhà giặt"
---

Một dãy số không có số cuối thì không nằm gọn trong lòng bàn tay được. Oliver đã thử rồi. Cậu chép các con số của người lát đường ở Chương 6 lên cổ tay áo: $1$, $1$, $2$, $3$, $5$, $8$, mỗi số là tổng của hai số liền trước. Hết cổ tay áo, cậu chép tiếp lên ống tay, và bây giờ thì chiếc áo phải đem giặt.

Nhà giặt nằm trên hòn đảo ngay sau sân của người lát đường. Từ cửa sổ nhà giặt có mấy sợi dây phơi chăng ra. Dây chạy qua sân, qua con kênh, rồi khuất vào sương mù. Chưa ai thấy đầu bên kia của chúng. Bà thợ giặt không phơi quần áo lên đó bao giờ, vì đã có căn gác phơi. Mấy sợi dây ấy là sổ sách của bà.

Thứ Hai hôm ấy, quán trọ bên kia kênh đặt một gói hàng. Trong gói phải có một bó áo và một bó khăn, tất cả đúng $5$ món, vì ngăn tủ của quán chỉ vừa năm món. Bà thợ giặt có $6$ bó áo và $4$ bó khăn. Bó nào buộc nơ riêng của bó ấy, nên không có hai bó nào giống nhau.

Bà có thể gửi đi bao nhiêu gói khác nhau?

## Chiếc kẹp và tấm thẻ

Alice nhìn hai sợi dây thấp nhất. Kẹp trên dây được đánh số bằng sơn, từ cửa sổ trở ra: $0$, $1$, $2$, $3$ và cứ thế tiếp. Mỗi chiếc kẹp giữ một tấm thẻ, và trên thẻ lại có một con số khác.

Số của kẹp là cỡ của bó. Số trên thẻ cho biết có mấy bó cỡ ấy. Vậy tấm thẻ ghi $2$ ở kẹp số $1$ trên dây áo nghĩa là: có hai bó, mỗi bó một chiếc áo. Tấm thẻ ghi $1$ ở kẹp số $2$ nghĩa là: có một bó hai chiếc. Kẹp số $4$ giữ tấm thẻ ghi $0$, và từ đó trở đi, kẹp nào cũng giữ một số $0$, cho đến tận trong sương.

![Hình 1. Hai sợi dây sáng thứ Hai. Kẹp cho biết cỡ, thẻ cho biết số bó.](figs/01-vi.svg)

| Kẹp: cỡ của bó | 0 | 1 | 2 | 3 | 4 | từ 5 trở đi |
|---|---:|---:|---:|---:|---:|---:|
| Thẻ: số bó áo | 0 | 2 | 1 | 3 | 0 | 0 |
| Thẻ: số bó khăn | 0 | 1 | 2 | 0 | 1 | 0 |

Nói "tấm thẻ ghi số $2$ ở kẹp số $1$" thì dài quá. Bà thợ giặt viết $2x$. Thẻ ghi $1$ ở kẹp số $2$, bà viết $x^2$. Thẻ ghi $3$ ở kẹp số $3$, bà viết $3x^3$. Số nào đứng một mình, không kèm $x$, thì thuộc về kẹp số $0$. Dấu cộng nối các kẹp lại thành một sợi dây, còn các số $0$ thì bỏ không viết:

$$A=2x+x^2+3x^3,\qquad B=x+2x^2+x^4.$$

Sợi dây viết theo cách ấy gọi là **hàm sinh** của các số ghi trên thẻ. Con số trên một tấm thẻ gọi là **hệ số**. Chữ "hàm" ở đây chỉ là cách gọi quen từ xưa, vì hôm nay chưa ai định thay số vào chỗ của $x$ cả. Ký hiệu $x^n$ chỉ là tên của kẹp số $n$, giống như "phố Cầu số $5$" là tên của một ngôi nhà. Hai sợi dây bằng nhau khi và chỉ khi ở kẹp nào hai tấm thẻ cũng ghi cùng một số.

## Hai mươi tư gói trên sàn nhà

Hai gói được coi là giống nhau khi và chỉ khi cả bó áo lẫn bó khăn của chúng giống nhau. Bó áo nào trong $6$ bó cũng ghép được với bó khăn nào trong $4$ bó. Theo quy tắc nhân của Chương 1 thì có $6\cdot4=24$ gói. Nhưng đâu phải gói nào cũng đủ năm món.

Oliver muốn tìm đường tắt, và thấy ngay một đường. Thẻ cho biết có mấy bó, vậy cứ ở mỗi kẹp thì nhân hai thẻ với nhau: $0\cdot0$, rồi $2\cdot1$, rồi $1\cdot2$, rồi $3\cdot0$. Ra một sợi dây mới, ghi $2$ ở kẹp số $1$ và ghi $2$ ở kẹp số $2$.

"Hai gói, mỗi gói một món," Alice đọc. "Món nào vậy?"

Oliver lấy một bó có một chiếc áo, một bó có một chiếc khăn, buộc chung lại rồi đếm. Hai món. Đúng là có hai gói như thế, nhưng chỗ của chúng là kẹp số $2$, còn cậu lại treo ở kẹp số $1$.

![Hình 2. Oliver nhân dọc theo từng kẹp. Nhưng một áo với một khăn là hai món, nên tích này phải treo ở kẹp số 2.](figs/02-vi.svg)

Thế là họ đành làm theo đường dài: bày cả $24$ gói ra sàn, mỗi bó áo một hàng, mỗi bó khăn một cột. Trong mỗi ô, họ ghi số món của gói.

![Hình 3. Cả 24 gói. Những gói có năm món được tô màu.](figs/03-vi.svg)

Có hai đường để đủ năm món. Bó $1$ áo đi với bó $4$ khăn, được $2\cdot1=2$ gói. Bó $3$ áo đi với bó $2$ khăn, được $3\cdot2=6$ gói. Còn bó $2$ áo thì cần $3$ khăn, mà chẳng ai buộc sẵn bó nào như thế. Tất cả là $2+6=8$ gói.

::: {.verse}
**Tìm cho đủ năm**

| Bó đầu một áo gọi mời:
| "Khăn đâu, bốn chiếc, lại chơi cùng mình!"
| Áo ba chiếc ngó chung quanh:
| "Hai khăn là đủ, nhanh nhanh vào hàng!"
| Bó hai nhìn khắp dọc ngang,
| Ba khăn chẳng có, đành sang ngồi không.
| Hai cùng với sáu là xong,
| Thành ra tám gói ghi trong sổ bà.
:::

## Quay ngược một sợi dây

Quán trọ đã có câu trả lời, nhưng sàn nhà thì chật kín, mà tuần sau sẽ có cả trăm bó. Giáo sư Abel, đến lấy chiếc áo gi lê, hỏi liệu hai sợi dây có tự làm được việc này mà không cần bày gói nào ra không.

Alice lần lại cách tính của mình. Cô đã nhìn một kẹp trên dây áo, rồi nhìn sang kẹp còn thiếu trên dây khăn cho đủ năm: $1$ với $4$, $2$ với $3$, $3$ với $2$. Số thứ nhất tăng một thì số thứ hai giảm một. Nhưng khi hai dây treo cùng chiều, đi ra xa một kẹp thì cả hai số cùng tăng. Cô liền tháo dây khăn xuống, quay ngược lại, rồi treo lên sao cho kẹp số $5$ của nó nằm ngay dưới kẹp số $0$ của dây áo.

![Hình 4. Dây khăn đã quay ngược. Ở cột nào hai số của kẹp cũng cộng lại thành 5. Nhân hai thẻ trong mỗi cột rồi cộng các tích.](figs/04-vi.svg)

Bây giờ hai kẹp nào nằm trên dưới nhau cũng cộng lại thành $5$. Với mỗi cặp kẹp, cô nhân hai thẻ, vì bó nào đếm trong thẻ trên cũng ghép được với bó nào đếm trong thẻ dưới. Rồi cô cộng các tích, vì trong một gói thì bó áo chỉ có một cỡ, nên gói nào cũng chỉ được đếm ở đúng một cột:

$$0\cdot0+2\cdot1+1\cdot0+3\cdot2+0\cdot1+0\cdot0=8.$$

Muốn tìm các gói $6$ món, cô kéo dây dưới sang thêm một kẹp để mỗi cặp cộng lại thành $6$, và được $2\cdot0+1\cdot1+3\cdot0=1$. Cứ thế, cô ghi được thẻ cho từng kẹp của một sợi dây thứ ba.

| Số món trong gói | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|
| Các cặp kẹp có đóng góp | 1+1 | 1+2, 2+1 | 2+2, 3+1 | 1+4, 3+2 | 2+4 | 3+4 |
| Các tích | $2\cdot1$ | $2\cdot2+1\cdot1$ | $1\cdot2+3\cdot1$ | $2\cdot1+3\cdot2$ | $1\cdot1$ | $3\cdot1$ |
| Thẻ trên dây thứ ba | 2 | 5 | 5 | 8 | 1 | 3 |

Cộng các thẻ lại: $2+5+5+8+1+3=24$. Vậy gói nào cũng có mặt trên dây đúng một lần.

Dây thứ ba gọi là **tích** của hai dây kia. Nếu các thẻ của dây thứ nhất là $a_0,a_1,a_2,\dots$ và của dây thứ hai là $b_0,b_1,b_2,\dots$ thì thẻ ở kẹp số $n$ của tích là

$$c_n=a_0b_n+a_1b_{n-1}+a_2b_{n-2}+\cdots+a_nb_0.$$

Trong mỗi số hạng, hai chỉ số nhỏ bên dưới cộng lại thành $n$. Công thức chỉ nói có vậy.

## Tên của kẹp biết sẵn quy tắc

Giáo sư chỉ hỏi một câu. Sao bà thợ giặt lại đặt tên cho kẹp số $5$ là $x^5$ mà không chọn một cái tên nào cho tử tế?

Alice đem nhân hai sợi dây ngắn như nhân hai ngoặc ở trường, mỗi số hạng của dây này với mỗi số hạng của dây kia:

$$\begin{gathered}(2x+x^2+3x^3)(x+2x^2+x^4)\\=2x^2+4x^3+2x^5+x^3+2x^4+x^6+3x^4+6x^5+3x^7\\=2x^2+5x^3+5x^4+8x^5+x^6+3x^7.\end{gathered}$$

Các thẻ lại là $2,5,5,8,1,3$. Ở trường ta học quy tắc nhân lũy thừa $x^i\cdot x^j=x^{i+j}$. Ở đây quy tắc ấy nói rằng: một bó ở kẹp $i$ và một bó ở kẹp $j$ làm thành một gói ở kẹp $i+j$. Số của kẹp thì cộng, số trên thẻ thì nhân. Alice phải quay dây, còn ký hiệu thì tự làm được việc ấy. Trong gói, bó nào bỏ vào trước cũng vậy, nên $AB=BA$. Cũng vì thế, nếu có bó thứ ba thì buộc nó vào hai bó đầu, hay buộc bó đầu vào hai bó sau, vẫn ra đúng gói ấy.

Có hai sợi dây ngắn rất đáng nhớ. Dây $1$ chỉ có số $1$ ở kẹp số $0$, ngoài ra không có gì, và nhân với nó thì dây nào vẫn nguyên dây ấy. Dây $x^2$ thì đẩy mỗi tấm thẻ đi xa thêm hai kẹp. Thế cũng phải, vì bỏ thêm hai bánh xà phòng vào mỗi gói thì gói nào cũng to thêm hai món.

![Hình 5. Dây áo, rồi vẫn dây áo ấy nhân với x². Mỗi tấm thẻ dời đi hai kẹp, và hai kẹp đầu nhận số 0.](figs/05-vi.svg)

## Sợi dây không dừng lại

Mấy sợi dây vừa rồi từ một kẹp nào đó trở đi chỉ toàn số $0$. Có những dây mà các số khác $0$ cứ kéo dài mãi, và Oliver lo rằng phép cộng cho những dây ấy cũng kéo dài mãi.

Lấy áo trắng và áo xanh, và giả sử hai bó chỉ khác nhau ở số áo mỗi màu. Bó $n$ chiếc có thể có $0,1,2,\dots,n$ áo trắng, vậy có $n+1$ loại. Dây áo là $1+2x+3x^2+4x^3+\cdots$. Số $1$ ở kẹp số $0$ là bó không có áo nào. Bó ấy chỉ là một chiếc nơ, nhưng bà thợ giặt vẫn tính. Khăn thì chiếc nào cũng như chiếc nào, nên mỗi cỡ có một loại, và dây khăn là $1+x+x^2+x^3+\cdots$.

Gói $3$ món chỉ cần đến các kẹp từ $0$ đến $3$ của hai dây, vì gói ba món thì không chứa nổi bốn chiếc áo. Vậy tổng có bốn số hạng, $1\cdot1+2\cdot1+3\cdot1+4\cdot1=10$, mặc cho ngoài sương kia treo những gì.

![Hình 6. Dây áo nhân với dây khăn, cả hai đều dài vô tận. Ở các ô tô màu, hai số của kẹp cộng lại thành 3, và các tích cộng lại thành 10.](figs/06-vi.svg)

Kẹp số $n$ nào cũng vậy: chỉ các kẹp từ $0$ đến $n$ góp phần, và tổng có $n+1$ số hạng. Vì thế không ai phải đi đến tận cùng sợi dây. Các số trên thẻ có tăng nhanh như $1,1,2,6,24,120$ cũng chẳng sao. Bởi $x$ chỉ là cái tên chứ không phải một số, không ai đem cộng cả sợi dây, và hôm nay cũng chưa ai hỏi cái tổng dài vô tận ấy "bằng bao nhiêu".

Sợi dây như thế, dù có hạn hay dài vô tận, gọi là **chuỗi lũy thừa hình thức**. "Hình thức" nghĩa là ta làm việc với các ký hiệu đã viết ra, không thay số nào vào.

## Hai con xúc xắc trên bàn để là quần áo

Phép nhân dùng cho khăn được thì dùng cho thứ khác cũng được. Hãy gieo hai con xúc xắc. Trên một con, mỗi số từ $1$ đến $6$ có mặt một lần, nên con xúc xắc là sợi dây

$$D=x+x^2+x^3+x^4+x^5+x^6.$$

Mỗi lần gieo cho một cặp mặt, và ta muốn biết tổng. Đếm cặp theo tổng chính là việc của phép nhân. Các thẻ của $D\cdot D$ ở kẹp số $2$ đến kẹp số $12$ là

$$1,\ 2,\ 3,\ 4,\ 5,\ 6,\ 5,\ 4,\ 3,\ 2,\ 1.$$

![Hình 7. Dây D nhân D. Thẻ ở kẹp số 7 lớn nhất: 6 trong 36 cách gieo cho tổng 7.](figs/07-vi.svg)

Nếu cả $36$ cách gieo có khả năng như nhau thì xác suất của một tổng là số cách gieo ra nó chia cho $36$. Với tổng $7$ là $\tfrac{6}{36}$, còn với tổng $12$ chỉ là $\tfrac1{36}$.

Chương 3 cũng nằm trên dây. Một món mà ta có thể lấy hoặc bỏ là sợi dây $1+x$: một cách để không lấy gì, một cách để lấy một món. Với hai món thì tích là $(1+x)(1+x)=1+2x+x^2$, còn với bốn món

$$(1+2x+x^2)(1+2x+x^2)=1+4x+6x^2+4x^3+x^4.$$

Tấm thẻ $6$ là $1\cdot1+2\cdot2+1\cdot1$, và đó chính là $\binom42$, số cách chọn $2$ trong $4$ món. Với $n$ món cũng vậy. Muốn có $x^k$ từ $n$ ngoặc của $(1+x)^n$, ta chọn $k$ ngoặc để lấy $x$, còn các ngoặc khác thì lấy $1$. Vậy thẻ ở kẹp số $k$ là $\binom nk$.

## Con đường đã đi

![Hình 8. Từ hai trang sổ đến một phép nhân.](figs/08-vi.svg)

Bà thợ giặt thắt nơ cho gói hàng của quán trọ, rồi treo sợi dây thứ ba lên trên hai sợi kia. Alice viết vào mặt sau một tấm thẻ:

::: {.verse}
**Kẹp và thẻ**

| Kẹp cho biết cỡ bao nhiêu,
| Thẻ cho biết cỡ ấy nhiều hay thưa.
| Muốn nhân, quay ngược, kéo đưa
| Cho hai số kẹp cộng vừa đủ năm.
| Nhân rồi cộng lại, chẳng lầm,
| Được ngay số tám ta cầm trong tay.
| Dây dài khuất giữa sương dày,
| Gói năm chỉ hỏi đến đây: sáu đôi.
:::

Nhưng những sợi dây dài vô tận vẫn làm Oliver áy náy. Trên giấy, cậu viết $1+x+x^2+x^3$ rồi chấm ba chấm, và cậu không tin ba cái chấm ấy. Bên cạnh kẹp số $0$ của dây khăn có treo một mảnh nhãn chỉ bằng con tem. Bà thợ giặt bảo rằng cả sợi dây đã ghi trên đó, không thiếu kẹp nào. Làm sao một sợi dây dài vô tận lại nằm vừa trên một con tem?

## Bí mật toán học

> **Chuỗi lũy thừa hình thức:** $A(x)=a_0+a_1x+a_2x^2+\cdots$ là một cách viết khác của dãy số $a_0,a_1,a_2,\dots$ Ký hiệu $x^n$ đánh dấu vị trí thứ $n$. Ở đây $x$ không phải là một số.
>
> **Hệ số:** $[x^n]A(x)=a_n$. Đọc là "thẻ ở kẹp số $n$ của dây $A$ ghi $a_n$". Hai chuỗi bằng nhau khi và chỉ khi mọi hệ số tương ứng bằng nhau. $A(x)$ còn gọi là **hàm sinh thường** của dãy số $a_n$.
>
> **Tổng:** $[x^n](A+B)=a_n+b_n$.
>
> **Tích:** $[x^n](AB)=a_0b_n+a_1b_{n-1}+\cdots+a_nb_0$, một tổng có $n+1$ số hạng.
>
> **Ý nghĩa khi đếm:** nếu có $a_n$ đối tượng loại một cỡ $n$ và $b_n$ đối tượng loại hai cỡ $n$ thì $[x^n](AB)$ là số cặp gồm một đối tượng mỗi loại mà hai cỡ cộng lại bằng $n$.

Phép nhân này tuân theo các quy tắc quen thuộc ở trường: $AB=BA$, $(AB)C=A(BC)$, $A(B+C)=AB+AC$ và $1\cdot A=A$. Tổng của hai dây đếm một thứ khác với tích: nó đếm từng đối tượng riêng lẻ, thuộc loại một hoặc loại hai.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàm sinh | Mỗi chiếc kẹp trên dây một tấm thẻ | Giữ cả một dãy số như giữ một vật |
| $x^n$ | Tên sơn trên kẹp số $n$ | Nhớ chỗ của mỗi con số |
| Hệ số $[x^n]$ | Đọc thẻ ở kẹp số $n$ | Lấy một đáp số ra khỏi dây |
| Tích | Một dây quay ngược rồi kéo trượt đi | Đếm các cặp theo tổng hai cỡ |
| Tổng hữu hạn | Gói ba món không chứa nổi bốn chiếc áo | Làm việc với dây dài vô tận mà không sợ |
| $(1+x)^n$ | $n$ món để lấy hoặc bỏ | Tìm $\binom nk$ ngay trên dây |

## Thử nghĩ xem

1. Bà thợ giặt buộc thêm một bó có một chiếc áo. Dây áo thay đổi thế nào, và bây giờ có bao nhiêu gói năm món?
2. Oliver nói hai dây $1+x$ và $x+x^2$ là một, vì dây nào cũng có hai số $1$. Bạn trả lời cậu thế nào, và phải nhân dây thứ nhất với gì để được dây thứ hai?
3. Làm sao từ dây $D$ biết được có bao nhiêu cách gieo ba con xúc xắc cho tổng $4$?

::: {.answers}
**Lời giải.** 1. Thẻ ở kẹp số $1$ thành $3$, nên $A=3x+x^2+3x^3$. Bây giờ có $3\cdot1+3\cdot2=9$ gói năm món. 2. Các số $1$ treo ở những kẹp khác nhau: dây thứ nhất ở kẹp $0$ và $1$, dây thứ hai ở kẹp $1$ và $2$. Ở kẹp số $0$, hai thẻ ghi $1$ và $0$, nên hai dây không bằng nhau. Dây thứ hai là $x\cdot(1+x)$. 3. Đọc thẻ ở kẹp số $4$ của $D\cdot D\cdot D$. Dây $D\cdot D$ có $1$ ở kẹp số $2$ và $2$ ở kẹp số $3$. Thêm con xúc xắc thứ ba thì được $1\cdot1$ cho $2+2$ và $2\cdot1$ cho $3+1$, vậy có $3$ cách gieo: $1,1,2$ và $1,2,1$ và $2,1,1$.
:::

## Ghi chú lịch sử

**Câu đầu tiên của một cuốn sách.** Herbert Wilf viết một cuốn sách về hàm sinh và đặt tên là *generatingfunctionology*, chữ đầu viết thường. Câu đầu tiên của sách nói rằng hàm sinh là một sợi dây phơi, trên đó ta treo một dãy số lên cho mọi người xem. Sợi dây phơi của chương này lấy từ câu ấy. Sau đó Wilf hỏi thế nào là "biết" một dãy số. Tốt nhất là có công thức cho từng số. Nếu không có, hoặc công thức quá rối, thì vẫn có thể có một công thức ngắn cho cả sợi dây. Ông lấy ví dụ dãy các số nguyên tố, với dãy này mà đòi một công thức đơn giản thì thật vô lý.

*Nguồn: Herbert S. Wilf, "generatingfunctionology", Academic Press, 1990, Chương 1.*

**Laplace trở lại với hàm sinh.** Năm 1812, Pierre-Simon Laplace cho in cuốn sách lớn của ông về xác suất, *Théorie analytique des probabilités*. Phần thứ nhất của sách bàn về hàm sinh và các phép tính gần đúng. Hai năm sau có bản in lần thứ hai. Suốt hơn mười năm, cuốn sách cứ dày thêm bằng những phần phụ lục. Phụ lục thứ tư ra cùng bản in năm 1825, và trong đó Laplace lại quay về với hàm sinh. Khi ấy ông $76$ tuổi, và ông trình bày phụ lục này cùng với con trai.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Pierre-Simon Laplace", MacTutor History of Mathematics.*
