---
title: Cuốn sổ quá dày
form: 2
---

Đến thứ Năm, cuốn danh mục phải có ghế riêng. Sang thứ Sáu nó chiếm luôn chiếc ghế dành cho khách.

Ông Edmund đang ghi lại một cánh cổng không có nhãn. Ai muốn đẩy mũi tên nào thì trong sổ phải có sẵn một dòng cho mũi tên ấy: bên trái là cái đi vào, bên phải là cái đi ra. Ông đã ghi đến $(4,2)$, ra thành $(10,10)$, và ghi hai lần cho chắc. Những mũi tên có phân số thì ông để dành đến thứ Bảy.

| Đi vào | Đi ra |
|---|---|
| $(1,0)$ | $(1,2)$ |
| $(0,1)$ | $(3,1)$ |
| $(1,1)$ | $(4,3)$ |
| $(4,2)$ | $(10,10)$ |
| cứ thế | cứ thế |

Oliver khuyên ông bỏ bớt những mũi tên không quan trọng. Nhưng mũi tên nào mới là quan trọng? Phải giữ lại mấy dòng trong cuốn sổ này thì xé hết phần còn lại cũng không mất gì?

## Hai dòng là đủ

Alice mượn cuốn sổ rồi xé hết, chỉ chừa hai dòng đầu. Ông Edmund định ngồi phịch xuống, nhưng chẳng còn chiếc ghế nào.

Cô đã chọn đúng. $(1,0)$ là một bước sang phải, $(0,1)$ là một bước lên trước. Mũi tên nào cũng ghép được từ hai mũi tên này, và hai con số của nó cho biết phải lấy mỗi thứ bao nhiêu. $(4,2)$ là bốn lần cái thứ nhất cộng hai lần cái thứ hai. Cổng này tuyến tính nên giữ nguyên cách ghép:

$$T(4,2)=4\,T(1,0)+2\,T(0,1)=4\,(1,2)+2\,(3,1)=(10,10)$$

Đó chính là dòng mà ông Edmund đã ghi hai lần. Mọi dòng khác cũng vậy, khi nào có người hỏi thì tính.

![Hình 1. Mũi tên (4, 2) gồm bốn cái loại này và hai cái loại kia. Qua cổng rồi vẫn là bốn cái loại này và hai cái loại kia.](figs/01-vi.svg)

::: {.verse}
**Cuốn danh mục**

| Ghi mũi tên hướng đông,
| Ghi mũi tên hướng bắc.
| Ghi đến khi cái bàn
| Khuỵu chân kêu răng rắc.
|
| Vẫn còn nhiều mũi tên
| Như sao đêm mùa hạ.
| "Đẩy hai cái là xong,"
| Cô nói, "đừng vội vã."
|
| Bốn con số ghi ra,
| Cả cánh cổng nằm đó.
| Còn cuốn sổ thật dày
| Đem kê chân bàn nhỏ.
:::

Bốn con số ấy là hai kết quả. Alice viết mỗi kết quả thành một cột từ trên xuống, đặt hai cột cạnh nhau rồi đóng ngoặc lại:

$$A=\begin{pmatrix}1&3\\2&1\end{pmatrix}$$

Đây là **ma trận của cánh cổng**. Cột thứ nhất là chỗ mũi tên thứ nhất rơi xuống, cột thứ hai là chỗ mũi tên thứ hai rơi xuống. Muốn dùng thì mũi tên bảo lấy bao nhiêu, ta lấy mỗi cột bấy nhiêu lần, rồi cộng lại:

$$A\begin{pmatrix}4\\2\end{pmatrix}=4\begin{pmatrix}1\\2\end{pmatrix}+2\begin{pmatrix}3\\1\end{pmatrix}=\begin{pmatrix}10\\10\end{pmatrix}$$

![Hình 2. Cách đọc ma trận. Mỗi cột trả lời một câu hỏi.](figs/02-vi.svg)

Oliver cũng viết hai kết quả vào ngoặc, nhưng viết theo hàng ngang như viết vở. Cậu được $\begin{pmatrix}1&2\\3&1\end{pmatrix}$, và tính ra $(4,2)$ đi ra thành $(8,14)$. Bốn con số thì đúng cả, nhưng cậu đã tả một cánh cổng khác. Khi dùng ma trận, ta nhân cả một cột với cùng một số, nên hai con số của một kết quả phải đứng chung một cột.

## Cổng đặt làm theo ý khách

Ông Edmund cầm mảnh giấy nhỏ mà ngờ vực. Cả cuốn sổ nằm gọn trong này được sao? Được, nhưng chỉ vì cổng tuyến tính. Ông thử với cổng đỏ, là cái cổng đặt thứ gì cũng lệch sang phải một bước. Ở đó $(1,0)$ ra thành $(2,0)$, còn $(0,1)$ ra thành $(1,1)$. Từ hai dòng ấy ông tính cho mũi tên $(4,2)$ được $4(2,0)+2(1,1)=(10,2)$. Đẩy qua cổng đỏ thì lại ra $(5,2)$. Cổng nào không giữ hai điều thì không có mảnh giấy như thế, và muốn ghi nó thì đành dùng cuốn sổ dày.

Với cổng tuyến tính, ta còn có thể làm ngược lại. Hãy nói trước $(1,0)$ phải rơi vào đâu, $(0,1)$ phải rơi vào đâu. Chọn hai chỗ nào cũng được, kể cả hai lần cùng một chỗ. Khi ấy có một cổng tuyến tính làm đúng như thế, và chỉ một mà thôi, vì mọi mũi tên khác đều ghép từ hai mũi tên này nên phải đi theo.

Ông Edmund thích lắm, và nghĩ ngay ra tấm biển treo cửa: *Nhận làm cổng theo yêu cầu. Chỉ cần mang đến hai mũi tên.* Một bà cụ đặt cổng quay một phần tư vòng. Mũi tên $(1,0)$ phải tới $(0,1)$, còn $(0,1)$ phải tới $(-1,0)$. Bà chưa kịp cụp ô thì hai cột đã nằm trên giấy. Có người đặt cho cả hai mũi tên rơi vào cùng một chỗ thì cũng được như ý, và cả mặt phẳng đi ra thành một đường thẳng, hoặc thành một điểm nếu chỗ ấy chính là số không.

![Hình 3. Hai đơn đặt hàng. Hai mũi tên cơ sở đi tới chỗ khách muốn, còn tổng (1, 1) của chúng thì không được chọn nữa.](figs/03-vi.svg)

Mảnh giấy to chừng nào? Mỗi mũi tên của cơ sở trước cổng cho một cột, và trong mỗi cột, mỗi hướng ở sau cổng cho một con số. Cổng đi từ $n$ hướng sang $m$ hướng thì có $m$ hàng và $n$ cột, gọi là ma trận cỡ $m\times n$.

| Cổng | Từ | Sang | Ma trận |
|---|---|---|---|
| Ép bẹp | $3$ hướng | $2$ hướng | $\begin{pmatrix}1&0&0\\0&1&0\end{pmatrix}$ |
| Cái cân, $x+y$ | $2$ hướng | $1$ hướng | $\begin{pmatrix}1&1\end{pmatrix}$ |
| Trải bức vẽ xuống sàn | $2$ hướng | $3$ hướng | $\begin{pmatrix}1&0\\0&1\\0&0\end{pmatrix}$ |

Bà chủ lò bánh bên cạnh treo sẵn một mảnh giấy như vậy trên tường mà không biết đó là một cánh cổng. Một ổ bánh mì nhỏ cần $50$ gam bột và $10$ gam đường, một chiếc bánh ngọt cần $200$ và $80$. Hai cột chính là hai công thức. Muốn làm $12$ ổ bánh mì và $3$ chiếc bánh ngọt, bà lấy cột đầu mười hai lần, cột sau ba lần, được $1200$ gam bột và $360$ gam đường.

## Độ dốc của đường cong trong sáu con số

Cơ sở không nhất thiết phải gồm các mũi tên. Đường cong $a+bx+cx^2$ nào cũng ghép từ $1$, $x$ và $x^2$, và ba thứ ấy là một cơ sở. Cổng tính độ dốc, tức là phép lấy đạo hàm, đưa $1$ thành $0$, đưa $x$ thành $1$, đưa $x^2$ thành $2x$. Thứ đi ra ghép từ $1$ và $x$. Vậy ta ghi xem trong mỗi kết quả có bao nhiêu $1$ và bao nhiêu $x$, hết cột này sang cột khác:

$$D=\begin{pmatrix}0&1&0\\0&0&2\end{pmatrix}$$

Đường cong $5+3x+4x^2$ là danh sách $(5,3,4)$. Ma trận lấy $5$ lần cột đầu, $3$ lần cột giữa, $4$ lần cột cuối, và được $(3,8)$. Danh sách ấy nghĩa là $3+8x$, đúng là đạo hàm cần tìm.

![Hình 4. Cổng tính độ dốc. Ba viên gạch lần lượt đi vào, kết quả của mỗi viên lấp đầy một cột.](figs/04-vi.svg)

Muốn đọc được một mảnh giấy như thế, phải biết trước hai điều: cơ sở gồm những mũi tên hay đường cong nào, và chúng xếp theo thứ tự nào. Nếu xếp $x^2$ lên đầu và $1$ xuống cuối thì vẫn cổng ấy, mà các cột đổi thứ tự. Ma trận không phải là cánh cổng. Nó chỉ là một lời tả, và lời tả thay đổi theo cơ sở mà ta chọn ở trước cổng và sau cổng.

## Hai cổng nối nhau

Cạnh cổng $T$ là cổng kéo giãn $S$, cổng này nhân đôi số thứ nhất. Hai cổng đứng sát nhau đến nỗi mũi tên vừa ra khỏi cổng trước đã chui luôn vào cổng sau. Ma trận của cả hai cổng gộp lại là gì?

Chỉ cần hỏi hai mũi tên cơ sở rơi xuống đâu. $(1,0)$ qua $T$ thành $(1,2)$, tức là cột đầu của $A$, rồi qua $S$ thành $(2,2)$. $(0,1)$ thành $(3,1)$, rồi thành $(6,1)$. Đó là hai cột mới. Vậy cổng sau cứ lần lượt biến đổi từng cột của cổng trước. Quy tắc **nhân ma trận** là như thế, và nó sinh ra từ đây. "Qua $T$ trước, rồi qua $S$" được viết là $SA$, trong đó ta cũng dùng chữ $S$ cho ma trận của cổng kéo giãn:

$$SA=\begin{pmatrix}2&6\\2&1\end{pmatrix},\qquad AS=\begin{pmatrix}2&3\\4&1\end{pmatrix}$$

Cổng nào làm trước thì đứng bên phải, sát với mũi tên. $AS$ là thứ tự ngược lại: kéo giãn trước, qua $T$ sau. Hai kết quả khác nhau. Ông Edmund phát hiện ra điều này sau khi xê một cánh cổng đi để kê cái tủ, rồi đặt nó trở lại nhầm bên.

![Hình 5. Vẫn hai cổng ấy, theo hai thứ tự. Mũi tên (1, 0) tới (2, 2) hoặc tới (2, 4).](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ cuốn sổ dày đến mảnh giấy nhỏ, rồi trở lại.](figs/06-vi.svg)

Vậy những mũi tên quan trọng là các mũi tên của một cơ sở, và cổng nhận vào hai hướng thì chỉ cần giữ hai dòng. Cổng biến danh sách $100$ số thành danh sách $100$ số cần đến $10\,000$ số. Thế cũng nhiều giấy, nhưng còn viết hết được, và máy tính cất giữ các cánh cổng của mình đúng theo cách ấy. Trên trang trống cuối cùng của cuốn danh mục, Alice viết:

::: {.verse}
**Những cái cột**

| Mũi tên thứ nhất tới đâu,
| Chép thành cột một, đứng đầu trang ghi.
| Mũi tên thứ hai ra gì,
| Chép sang cột kế, có chi khó đâu.
| Mũi tên khác gửi vào sau,
| Lấy hai cột ấy trộn nhau là ra.
| Hai cổng nối, nhớ giùm ta:
| Đổi sau lên trước, dễ mà khác nhau.
:::

Thứ Hai, bưu điện đưa đến bản vẽ một cánh cổng ông Edmund đã đặt mua. Thứ Ba lại có một bản vẽ nữa, con số khác hẳn, mà hóa đơn thì chỉ ghi một cổng. Hai ma trận khác nhau có thể cùng tả một cánh cổng không?

## Bí mật toán học

> **Ma trận của ánh xạ tuyến tính.** Cho $T:V\to W$ tuyến tính, $\mathbf b_1,\ldots,\mathbf b_n$ là một cơ sở của $V$ và $\mathbf c_1,\ldots,\mathbf c_m$ là một cơ sở của $W$. Cột thứ $j$ của ma trận $A$ của $T$ gồm các tọa độ của $T(\mathbf b_j)$ trong cơ sở $\mathbf c_1,\ldots,\mathbf c_m$. Vậy $A$ có $m$ hàng và $n$ cột.
>
> **Cách dùng.** Nếu $\mathbf x$ là cột tọa độ của $\mathbf v$ thì $A\mathbf x$ là cột tọa độ của $T(\mathbf v)$.
>
> **Tự do chọn.** Với các vector $\mathbf w_1,\ldots,\mathbf w_n$ bất kỳ trong $W$, có đúng một ánh xạ tuyến tính $T$ sao cho $T(\mathbf b_j)=\mathbf w_j$ với mọi $j$.
>
> **Hai cổng nối nhau.** Nếu $T$ có ma trận $A$ và $S$ có ma trận $B$ thì "qua $T$ trước, qua $S$ sau" có ma trận $BA$. Ở quãng giữa, hai cổng phải dùng chung một cơ sở.

Tọa độ của một vector là những con số cho biết phải lấy mỗi vector cơ sở bao nhiêu lần để ghép ra nó. Chữ $j$ nhỏ là số thứ tự: $\mathbf b_1$ là vector thứ nhất của cơ sở, $\mathbf b_2$ là vector thứ hai, cứ thế đến $\mathbf b_n$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cơ sở quyết định hết | Cuốn sổ dày chỉ còn hai dòng | Biết cả cánh cổng sau vài lần đẩy |
| Cột thứ $j$ | Chỗ mũi tên thứ $j$ rơi xuống | Ghi lại một cánh cổng |
| Ma trận nhân vector | Cột này lấy ngần này, cột kia lấy ngần kia | Tính xem cái gì đi ra |
| Tự do chọn | *Chỉ cần mang đến hai mũi tên* | Làm cổng theo yêu cầu |
| Tích hai ma trận | Cổng sau biến đổi từng cột của cổng trước | Gộp hai cổng thành một |
| Thứ tự | Cánh cổng đặt lại nhầm bên | Nhớ rằng $SA$ và $AS$ có thể khác nhau |

## Thử nghĩ xem

1. Ông Edmund quên mất cổng đưa $(1,0)$ và $(0,1)$ tới đâu, nhưng còn nhớ $(1,1)$ ra thành $(4,3)$ và $(1,-1)$ ra thành $(-2,1)$. Có tìm lại được cánh cổng không?
2. Một người khách đặt cổng sao cho $(1,0)$ và $(0,1)$ đều rơi vào $(3,0)$. Ông Edmund có làm được không, và cái gì sẽ biến mất trong cổng ấy?
3. Khi nào ma trận của một cánh cổng toàn số $0$, trừ những số $1$ nằm trên đường chéo từ góc trên bên trái xuống góc dưới bên phải?

::: {.answers}
**Lời giải.** 1. Tìm lại được. $(1,1)$ và $(1,-1)$ cũng là một cơ sở. Nửa tổng của chúng là $(1,0)$, nên $(1,0)$ ra thành một nửa của $(2,4)$, tức là $(1,2)$. Nửa hiệu của chúng là $(0,1)$, nên $(0,1)$ ra thành một nửa của $(6,2)$, tức là $(3,1)$. 2. Làm được, vì chọn hai chỗ nào cũng được. Ma trận có hai cột $(3,0)$ và $(3,0)$. Mũi tên $(1,-1)$ ra thành $(3,0)-(3,0)$, nên hạt nhân là đường thẳng chứa $(1,-1)$. 3. Nếu cổng đi từ một không gian về chính nó và hai bên dùng chung một cơ sở, thì cột thứ $j$ nói rằng mũi tên thứ $j$ đứng yên. Vậy mọi thứ đều đứng yên. Nếu hai bên dùng hai cơ sở khác nhau thì cổng vẫn có thể làm mọi thứ xê dịch.
:::

## Ghi chú lịch sử

**Cái nào làm trước?** Năm 1854, Arthur Cayley viết rằng ký hiệu $xy$ chỉ việc làm liền hai phép, phép $y$ trước, phép $x$ sau, và nói chung $xy$ khác $yx$. Đó đúng là thứ tự của chúng ta, cái làm trước đứng bên phải. Bốn năm sau, ông công bố một công trình trong đó ma trận được cộng và nhân như những đối tượng riêng. Bản thân cái tên thì có trước: bạn ông là James Joseph Sylvester đã dùng từ "ma trận" từ năm 1850.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Arthur Cayley", kho tư liệu lịch sử toán học MacTutor.*

**Một tuần suy nghĩ.** Mùa hè năm 1925, Werner Heisenberg đưa cho Max Born một bài báo có một quy tắc lạ để nhân các bảng số của nguyên tử. Đổi thứ tự thì kết quả cũng đổi. Born không sao dứt ra khỏi quy tắc ấy. Trong bài diễn từ Nobel, ông kể rằng sau một tuần suy nghĩ, ông chợt nhớ đến một lý thuyết đại số đã học ở thầy Rosanes tại Breslau. Quy tắc lạ kia là phép nhân ma trận, cũng chính là phép gộp hai cánh cổng của ông Edmund thành một.

*Nguồn: M. Born, "Cách giải thích thống kê của cơ học lượng tử", diễn từ Nobel, 11 tháng 12 năm 1954, NobelPrize.org.*
