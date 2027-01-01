---
title: Hàng nhân cột trên dây cáp
form: 2
quote: "Tôi mới nhích một tay quay chút xíu. Từ lúc đó đến giờ tôi vẫn đang xin lỗi mọi thứ còn lại trong phòng."
by: "Sổ ghi cảm tưởng của gian nhà máy"
---

Chuông trong gian nhà máy cứ đến mười là reo, nhưng nó chưa bao giờ nhìn đồng hồ.

Chuông treo trên mặt số thứ nhất của một cỗ máy, mặt số đo lực căng của dây cáp, và hễ mặt số chỉ từ 10 trở lên là chuông reo. Lúc này mặt số chỉ đúng 10. Bên cạnh là mặt số thứ hai, đo tốc độ của dây. Số ở đây đang là 7 và phải giữ nguyên là 7, vì có hai cabin đang chạy trên đường. Phía trước máy có hai tay quay, phía sau tay quay có hai bánh răng. Bác giữ cáp nhét bông vào tai. Oliver trùm chiếc áo len thứ hai lên chuông, và chuông vẫn reo, chỉ là reo bằng giọng len. Cô bé Alice đặt tay lên một tay quay rồi lại rút về, vì tay quay nào cũng làm quay cả hai bánh răng, và bánh răng nào cũng làm nhích cả hai mặt số.

Phải xoay hai tay quay thế nào để số thứ nhất giảm mà số thứ hai đứng yên?

![Hình 1. Hai tay quay, hai bánh răng, hai mặt số và cái chuông reo từ số 10. Chiếc áo len chẳng giúp được gì.](figs/01-vi.svg)

## Tám đường đi trong một cỗ máy

Mỗi tay quay có một thang số. Tay quay thứ nhất đang ở $x=1$, tay quay thứ hai ở $y=2$. Phía sau, bánh răng 1 chỉ $u=x+y^2$, tức là $1+4=5$. Bánh răng 2 chỉ $v=xy$, tức là $1\cdot2=2$. Mặt số thứ nhất chỉ $p=uv$, tức là $5\cdot2=10$, còn mặt số thứ hai chỉ $q=u+v$, tức là $5+2=7$.

Có hai tay quay, hai bánh răng, hai mặt số. Từ một tay quay đến một mặt số có hai đường, mỗi đường qua một bánh răng, nên cả máy có $2\cdot2\cdot2=8$ đường. Mỗi đoạn đường có một độ dốc, và ta lấy tất cả các độ dốc ở đây, khi hai tay quay ở 1 và 2.

Nếu $x$ tăng một chút thì $u$ tăng đúng chừng ấy, còn $v$ tăng gấp $y=2$ lần. Nếu $y$ tăng một chút thì $u$ tăng gấp $2y=4$ lần, còn $v$ tăng gấp $x=1$ lần, nghĩa là tăng bằng $y$. Phía sau bánh răng cũng tính như vậy. Hai độ dốc của $p=uv$ là $v=2$ theo bánh răng 1 và $u=5$ theo bánh răng 2. Hai độ dốc của $q=u+v$ là 1 và 1.

![Hình 2. Sơ đồ của cỗ máy. Số trên mỗi đoạn cho biết bên phải nhích gấp mấy lần bên trái. Từ tay quay 1 đến mặt số 1 có hai đường.](figs/02-vi.svg)

Trên một đường thì nhân, các đường thì cộng, giống như trong cabin ở 5.1:

| Từ | Đến | Qua bánh răng 1 | Qua bánh răng 2 | Tổng |
|---|---|---:|---:|---:|
| tay quay 1 | mặt số 1 | $1\cdot2=2$ | $2\cdot5=10$ | 12 |
| tay quay 2 | mặt số 1 | $4\cdot2=8$ | $1\cdot5=5$ | 13 |
| tay quay 1 | mặt số 2 | $1\cdot1=1$ | $2\cdot1=2$ | 3 |
| tay quay 2 | mặt số 2 | $4\cdot1=4$ | $1\cdot1=1$ | 5 |

Alice thử lại hàng đầu tiên. Cô xoay tay quay 1 từ 1 lên 1,01. Hai bánh răng nhích đến $5{,}01$ và $2{,}02$, nên mặt số thứ nhất chỉ $5{,}01\cdot2{,}02=10{,}1202$. Theo bảng, số ấy phải tăng $12\cdot0{,}01=0{,}12$. Thực tế nó chỉ tăng nhiều hơn thế $0{,}0002$.

## Thứ tự trong các bảng

Bác giữ cáp muốn viết gọn hơn. Bác lập một bảng độ dốc cho bánh răng và một bảng cho mặt số. Mỗi hàng là một thứ nhích theo, mỗi cột là một thứ đẩy nó nhích. Bảng như thế là một ma trận Jacobi (Chương 4).

$$\begin{gathered}J_1=\begin{bmatrix}1&4\\2&1\end{bmatrix}\quad\text{bánh răng theo tay quay}\\[4pt]J_2=\begin{bmatrix}2&5\\1&1\end{bmatrix}\quad\text{mặt số theo bánh răng}\end{gathered}$$

Viết bằng chữ, khi chưa thay số của chỗ nào vào, hai bảng là

$$J_1=\begin{bmatrix}1&2y\\y&x\end{bmatrix},\qquad J_2=\begin{bmatrix}v&u\\1&1\end{bmatrix}.$$

Bảng thứ nhất hỏi số của hai tay quay, bảng thứ hai hỏi số của hai bánh răng.

Bây giờ ta đi tìm số 12. Số ấy là $2\cdot1+5\cdot2$. Hai số 2 và 5 là hàng thứ nhất của $J_2$, hàng của mặt số 1. Hai số 1 và 2 là cột thứ nhất của $J_1$, cột của tay quay 1. Hàng nhân cột: trong A1, ma trận được nhân đúng như vậy. Cả tám đường nằm gọn trong một phép nhân.

$$J_2\,J_1=\begin{bmatrix}2&5\\1&1\end{bmatrix}\begin{bmatrix}1&4\\2&1\end{bmatrix}=\begin{bmatrix}12&13\\3&5\end{bmatrix}$$

![Hình 3. Hàng của mặt số 1 gặp cột của tay quay 1. Mỗi cặp ô là một đường đi qua một bánh răng.](figs/03-vi.svg)

Đó là **quy tắc đạo hàm của hàm hợp viết bằng ma trận**: bảng của cả máy bằng bảng của phần thứ hai nhân với bảng của phần thứ nhất. Phần làm trước đứng bên phải, như ở A1, Chương 3, khi hai cỗ máy nối đuôi nhau. Lý do cũng giống ở đó. Theo 5.1, nếu bỏ qua một sai số nhỏ, cả máy thay đổi như hai máy tuyến tính chạy nối tiếp, và hai máy tuyến tính nối tiếp thì có ma trận là tích. Đổi thứ tự ta được $J_1J_2=\begin{bmatrix}6&9\\5&11\end{bmatrix}$, nhưng tích này đem số của mặt số truyền sang cho tay quay. Trong cỗ máy của ta không có gì đi từ mặt số về tay quay, nên bốn số ấy ở đây không có ý nghĩa.

Oliver tin chắc mình có cách nhanh hơn. Theo cậu, tay quay ở 1 và 2 thì cứ đọc cả hai bảng tại 1 và 2. Nhưng hàng đầu của bảng thứ hai là $v$ và $u$, số của hai bánh răng, thế mà cậu viết $2;\ 1$ thay cho $2;\ 5$. Thế là tay quay 1 được $2\cdot1+1\cdot2=4$, trong khi đúng ra là 12. Mặt số không nhìn thấy tay quay. Mặt số chỉ nhích theo bánh răng, mà bánh răng thì đang ở 5 và 2. Phải đọc bảng thứ hai tại nơi mà phần thứ nhất đã đưa ta đến.

![Hình 4. Mỗi bảng được đọc tại các số đi vào phần của nó: bảng thứ nhất tại (1; 2), bảng thứ hai tại (5; 2).](figs/04-vi.svg)

::: {.verse}
**Gian nhà máy**

| Hai tay, hai bánh, hai kim,
| Hai đường từ một tay tìm đến nơi.
| Mỗi đường là một tích thôi,
| Cộng hai đường lại thành lời đáp chung.
| Hàng ngang với cột đi cùng,
| Bánh nào cặp ấy, xin đừng ghép sai.
| Đến khi đọc bảng thứ hai,
| Nhìn vào số bánh, chớ xài số tay.
:::

## Khi các phần không khớp

Trên tường còn treo một cái bơm dầu. Bơm có một tay quay, ba bánh răng và hai mặt số. Bảng thứ nhất của bơm có 3 hàng, 1 cột, bảng thứ hai có 2 hàng, 3 cột. Còn nhân được không?

$$\begin{bmatrix}1&0&2\\0&1&1\end{bmatrix}\begin{bmatrix}1\\2\\3\end{bmatrix}=\begin{bmatrix}1+0+6\\0+2+3\end{bmatrix}=\begin{bmatrix}7\\5\end{bmatrix}$$

Được, vì hàng có bao nhiêu số thì cột có bấy nhiêu số, mỗi bánh răng một số. Tích có 2 hàng và 1 cột, ứng với hai mặt số và một tay quay. Số bánh răng đã dùng hết trong các phép cộng nên không còn thấy ở kết quả. Nếu đổi thứ tự, hàng có 1 số gặp cột có 2 số, và không nhân được nữa. Vậy chỉ cần nhìn kích thước là đã tránh được một phần lỗi, nhưng không phải tất cả: ở cỗ máy lớn, kích thước nào cũng là 2, nên viết ngược thứ tự thì các bảng vẫn khớp.

Cabin ở 5.1 cũng là một cỗ máy nhỏ thuộc loại này. Một tay quay là thời gian, hai bánh răng là đông và bắc, một mặt số là nhiệt kế. Một hàng hai độ dốc nhân một cột hai tốc độ cho ra một số.

## Một hình vuông nhỏ trở thành gì

Ta cho cả hai tay quay cùng nhích một chút. Khi ấy các chỗ $(x;\ y)$ lấp đầy một hình vuông nhỏ có cạnh $0{,}01$. Sang đến bánh răng, cạnh thứ nhất thành $(0{,}01;\ 0{,}02)$, cạnh thứ hai thành $(0{,}04;\ 0{,}01)$, nên hình vuông trở thành một hình bình hành. A1, Chương 7 có một số đo diện tích của hình ấy, đó là định thức: $1\cdot1-4\cdot2=-7$. Hình bình hành rộng gấp 7 lần, còn dấu trừ cho biết hình đã bị lật úp như lật bánh kếp. Phần thứ hai có định thức $2\cdot1-5\cdot1=-3$. Vậy trên hai mặt số, hình phải rộng gấp $7\cdot3=21$ lần hình vuông, và lật hai lần thì lại ngửa như cũ. Quả thật, định thức của bảng cả máy là $12\cdot5-13\cdot3=60-39=21$.

![Hình 5. Một hình vuông nhỏ các vị trí tay quay, rồi chính các vị trí ấy trên bánh răng và trên mặt số. Diện tích là 1, 7 và 21. Từ cạnh màu cam sang cạnh màu xanh, ta quay sang trái, rồi sang phải, rồi lại sang trái.](figs/05-vi.svg)

Hình thật có các cạnh hơi cong. Nhưng so với diện tích hình vuông, sai số ấy nhỏ dần về 0 khi hình vuông thu nhỏ. Chương 11 sẽ cần đến con số này để đo những thứ cong.

## Cái chuông

Còn phải làm cho chuông im. Gọi $a$ và $b$ là đoạn nhích của hai tay quay. Ta muốn mặt số 1 giảm một chút, còn mặt số 2 đứng yên. Ta lấy $0{,}21$, vì với số này kết quả sẽ gọn:

$$12a+13b=-0{,}21,\qquad 3a+5b=0$$

Trong phương trình thứ hai, $3a$ và $5b$ phải triệt tiêu nhau. Cặp $a=-5$, $b=3$ thỏa mãn, vì $-15+15=0$, và mọi bội của cặp này cũng thỏa mãn. Đặt $a=-5k$, $b=3k$ thì phương trình thứ nhất thành $-60k+39k=-21k=-0{,}21$, nên $k=0{,}01$. Tay quay 1 lùi $0{,}05$, tay quay 2 tiến $0{,}03$.

Alice xoay tay quay, còn bác giữ cáp ghi lại những gì nhìn thấy. Hàng cuối là thay đổi tính theo các bảng.

| | Tay quay | Bánh răng | Mặt số |
|---|---|---|---|
| trước | $(1;\ 2)$ | $(5;\ 2)$ | $(10;\ 7)$ |
| sau | $(0{,}95;\ 2{,}03)$ | $(5{,}0709;\ 1{,}9285)$ | khoảng $(9{,}779;\ 6{,}999)$ |
| thay đổi dự tính | $(-0{,}05;\ 0{,}03)$ | $(0{,}07;\ -0{,}07)$ | $(-0{,}21;\ 0)$ |

Mặt số 1 giảm khoảng $0{,}221$, so với $0{,}21$ dự tính, còn mặt số 2 giảm chưa đến một phần nghìn. Dưới lớp áo len yên ắng đến nỗi bác giữ cáp phải rút bông khỏi tai trái để nghe cho chắc.

![Hình 6. Bản đồ của hai tay quay. Trên đường màu cam, mặt số 1 chỉ 10, và ở phía trên đường ấy thì chuông reo. Trên đường màu xanh, mặt số 2 chỉ 7. Bước nhích đi dọc theo đường xanh.](figs/06-vi.svg)

Đường ngược lại, từ thay đổi mong muốn của mặt số về tay quay, cũng có một bảng. Đi qua máy rồi đi ngược trở về thì chẳng có gì thay đổi, nên tích của hai bảng là bảng của một cỗ máy để yên mọi thứ, tức là ma trận đơn vị. Vì thế bảng của đường về là ma trận nghịch đảo. Ở đây ma trận ấy tồn tại, vì định thức 21 khác 0.

Cần có hai điều kiện. Phải có đường về, và đường về cũng phải khả vi. Chương 8 cho biết khi nào ta chắc chắn có cả hai ở quanh một điểm. Cũng có những điểm xấu. Khi tay quay ở $x=2$, $y=1$, bảng của bánh răng là $\begin{bmatrix}1&2\\1&2\end{bmatrix}$. Ở đây, xoay tay quay nào thì hai bánh răng cũng nhích như nhau. Định thức là $1\cdot2-2\cdot1=0$, và không bảng nào gỡ ra được nữa.

## Con đường đã đi

![Hình 7. Các bước của câu chuyện.](figs/07-vi.svg)

Oliver lấy lại chiếc áo len, giờ đã thơm mùi dầu máy. Bác giữ cáp bảo bác viết được hết các bảng là vì chính tay bác lắp cỗ máy này, cái gì nối với cái gì bác đều nhớ. Nhưng nếu ai đó đưa cho ta một mớ chữ cái rối như tơ vò, chữ này phụ thuộc hai chữ kia, hai chữ kia lại phụ thuộc hai chữ khác nữa, và ta phải tự đi tìm mọi con đường thì sao?

## Bí mật toán học

> **Ma trận Jacobi của hàm hợp.** Nếu $f$ khả vi tại $\mathbf a$ và $g$ khả vi tại $f(\mathbf a)$ thì
> $$J_{g\circ f}(\mathbf a)=J_g(f(\mathbf a))\,J_f(\mathbf a).$$
>
> **Một ô.** Mặt số $i$, tay quay $j$, cộng theo mọi bánh răng $k$:
> $$\frac{\partial(g_i\circ f)}{\partial x_j}(\mathbf a)=\sum_{k=1}^{m}\frac{\partial g_i}{\partial y_k}(f(\mathbf a))\,\frac{\partial f_k}{\partial x_j}(\mathbf a).$$
>
> **Định thức.** Nếu các ma trận đều vuông thì $\det J_{g\circ f}(\mathbf a)=\det J_g(f(\mathbf a))\cdot\det J_f(\mathbf a)$.
>
> **Đường về.** Nếu $f$ có hàm ngược $f^{-1}$ khả vi tại $f(\mathbf a)$ thì $J_{f^{-1}}(f(\mathbf a))=J_f(\mathbf a)^{-1}$.

Ở đây $f$ là phần từ tay quay đến bánh răng, $g$ là phần từ bánh răng đến mặt số. Điểm $\mathbf a$ là vị trí của hai tay quay, trong câu chuyện là $(1;\ 2)$. $J_f(\mathbf a)$ là bảng độ dốc của $f$ tại vị trí ấy. Dấu $\sum$ nghĩa là: cho $k=1$, rồi $k=2$, cứ thế đến $m$ là số bánh răng, rồi cộng tất cả. Chữ $y_k$ trong khung là số trên bánh răng $k$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Mỗi ô gom mọi đường đi | $12=2\cdot1+5\cdot2$, hai bánh răng | Biết một tay quay làm gì với một mặt số |
| Bảng của cả máy | Phần thứ hai nhân phần thứ nhất | Tính mọi đường cùng một lúc |
| Chỗ đọc bảng thứ hai | Mặt số nhìn bánh răng, không nhìn tay quay | Tránh số 4 của Oliver, đúng ra là 12 |
| Kích thước | Một tay quay, ba bánh răng, hai mặt số | Biết có nhân được hay không |
| Định thức nhân với nhau | Chiếc bánh kếp lật hai lần | Biết diện tích lớn lên mấy lần |
| Ma trận nghịch đảo | Chuông im mà một mặt số đứng yên | Biết phải xoay tay quay nào |

## Thử nghĩ xem

1. Hai tay quay ở $x=0$, $y=1$. Tìm hai bảng và bảng của cả máy.
2. Tại đó, định thức của cả máy bằng bao nhiêu? Tính theo hai cách.
3. Một máy có 3 tay quay, 2 bánh răng và 4 mặt số. Ba bảng có kích thước thế nào?

::: {.answers}
**Lời giải.** 1. Hai bánh răng chỉ $u=0+1=1$ và $v=0$. Vậy $J_1=\begin{bmatrix}1&2\\1&0\end{bmatrix}$, $J_2=\begin{bmatrix}0&1\\1&1\end{bmatrix}$, và tích $J_2J_1$ là $\begin{bmatrix}1&0\\2&2\end{bmatrix}$. 2. Tính thẳng: $1\cdot2-0\cdot2=2$. Tính theo từng phần: $(0\cdot1-1\cdot1)\cdot(1\cdot0-2\cdot1)=(-1)\cdot(-2)=2$. 3. Bảng thứ nhất có 2 hàng, 3 cột, bảng thứ hai có 4 hàng, 2 cột, và tích có 4 hàng, 3 cột.
:::

## Ghi chú lịch sử

**Một cái tên cho gọn.** Ma trận các độ dốc mang tên Carl Gustav Jacob Jacobi, người đã viết một bài dài về định thức của nó vào năm 1841. Ông gọi đó là định thức hàm. Từ ngắn gọn "Jacobian" là của James Joseph Sylvester. Ông dùng từ này năm 1852, và năm 1853 thì giải thích rằng đó là định thức vi phân mà "để ngắn gọn hơn, tôi gọi là Jacobian".

*Nguồn: Jeff Miller và các cộng tác viên, "Earliest Known Uses of Some of the Words of Mathematics (J)", mục "Jacobian", MacTutor History of Mathematics Archive.*

**Phép thử những mối ràng buộc ẩn.** Jacobi không phải người đầu tiên dùng định thức này. Nó đã có trong một bài báo của Cauchy năm 1815. Năm 1841, Jacobi chỉ ra định thức bằng 0 thì có nghĩa gì. Nếu các hàm ràng buộc nhau, tức là tính được hàm này từ những hàm kia, thì định thức bằng 0 ở khắp nơi. Với các đa thức, như $x+y^2$ và $xy$ của ta, chiều ngược lại cũng đúng: nếu chúng độc lập với nhau thì định thức không thể bằng 0 ở khắp nơi. Còn tại một điểm riêng lẻ, như khi tay quay của ta ở 2 và 1, định thức vẫn có thể bằng 0.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Carl Gustav Jacob Jacobi", MacTutor History of Mathematics Archive.*
