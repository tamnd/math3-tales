---
title: Những lớp phoi bào
form: 2
quote: "Tôi chỉ lấy đi phần thừa. Chưa ai cảm ơn tôi câu nào, mà cũng chưa thấy ai quét nhà."
by: "Cái bào, kể về nghề của mình"
---

"Bào dọc theo mũi tên nào?" bác thợ làm thước hỏi, rồi thổi bụi trên cái bào. Bào nào cũng phải biết điều ấy trước khi bắt đầu. Trên bàn đặt hai chiếc hộp của vị khách, $a_1=(1,i,0)$ và $a_2=(0,1,1)$, mỗi hộp ba mặt số. Khách cần một cặp mũi tên vuông góc, mà ở bàn đo này, hai mũi tên được gọi là vuông góc, hay **trực giao**, nếu thước chỉ $0$ khi đo giữa chúng. Lúc này thước chỉ

$$\langle a_1,a_2\rangle=\bar1\cdot0+\bar i\cdot1+\bar0\cdot1=-i.$$

Bác kẹp chặt chiếc hộp thứ nhất vào bàn. Hộp ấy sẽ được giữ nguyên. Còn ở chiếc hộp kia, bác định bào đi tất cả những gì nằm dọc theo mũi tên thứ nhất, bào một đường thành một lớp phoi dài, rồi xem còn lại cái gì. Con mèo đen Euclid đã nằm sẵn dưới gầm bàn từ lúc nào, vì nằm trên phoi bào thì ấm.

## Lớp phoi dày bao nhiêu?

Lớp phoi nằm dọc theo $a_1$ thì phải là một bội của $a_1$, tức là $c\,a_1$ với một số $c$ nào đó. Phần còn lại là $a_2-c\,a_1$, và giữa $a_1$ với phần còn lại này thước phải chỉ $0$. Thước tuyến tính ở bên phải, nên

$$\langle a_1,\,a_2-c\,a_1\rangle=\langle a_1,a_2\rangle-c\,\langle a_1,a_1\rangle=-i-2c.$$

Chỉ có một số làm cho kết quả này bằng $0$: $c=-\frac i2$. Với mọi $u\ne0$ nằm trong kẹp và mọi $v$ đem bào, ta cũng tính như thế. Từ $\langle u,v\rangle-c\,\langle u,u\rangle=0$ suy ra

$$c=\frac{\langle u,v\rangle}{\langle u,u\rangle}.$$

Oliver chưa từng thấy lớp phoi nào dày âm một nửa $i$, nhưng cái bào cứ thế lướt qua, êm ru.

$$\begin{aligned}\text{lớp phoi}&=-\tfrac i2\,(1,i,0)=\left(-\tfrac i2,\ \tfrac12,\ 0\right)\\\text{phần còn lại}&=(0,1,1)-\left(-\tfrac i2,\ \tfrac12,\ 0\right)=\left(\tfrac i2,\ \tfrac12,\ 1\right)\end{aligned}$$

Phần còn lại bằng một nửa của $(i,1,2)$. Alice cầm bút chì tính thử ngay trên nắp hộp: $1\cdot i+(-i)\cdot1+0\cdot2=0$. Vuông góc thật.

![Hình 1. Ở từng mặt số, chiếc hộp thứ hai là tổng của lớp phoi và phần còn lại.](figs/01-vi.svg)

Oliver cũng muốn tự tay bào một chiếc. Cậu lấy một bản sao nữa của $a_2$, nhưng khi đo lại đổi thứ tự hai mũi tên. Thước chỉ $\langle a_2,a_1\rangle=i$, thế là cậu bào đi phần $\frac i2a_1$.

| Ai bào | Bên trái thước | Hệ số $c$ | Phần còn lại $a_2-c\,a_1$ | Đo giữa $a_1$ và phần còn lại |
|---|---|---|---|---|
| Bác thợ | $a_1$ | $-\frac i2$ | $\left(\frac i2,\frac12,1\right)$ | $\frac i2-\frac i2=0$ |
| Oliver | $a_2$ | $\frac i2$ | $\left(-\frac i2,\frac32,1\right)$ | $-\frac i2-\frac{3i}2=-2i$ |

Trước khi bào, thước chỉ $-i$. Bây giờ con số ấy lớn gấp đôi.

Định bào bớt một lớp, cậu lại đắp thêm một lớp. Với số thực thì chẳng ai nhận ra, vì hai thứ tự cho cùng một kết quả. Ở đây hai kết quả là ảnh của nhau trong gương, và chỉ một trong hai là độ dày của lớp phoi. Vậy mũi tên nằm trong kẹp đứng bên trái cây thước, còn mũi tên đem bào đứng bên phải.

![Hình 2. Số chỉ của thước giữa mũi tên trong kẹp và mũi tên kia: trước khi bào, sau khi bào đúng và sau khi bào sai.](figs/02-vi.svg)

::: {.verse}
**Phoi và gỗ**

| Mũi này kẹp chặt nằm yên,
| Phần nào nằm dọc, bào liền bỏ đi.
| Ê-ke áp xuống tức thì:
| Góc vuông vừa khít, chẳng ly nào thừa.
|
| Bình phương phoi, gỗ, cộng vừa
| Đúng bình phương của lúc chưa động bào.
| Lỡ khi hỏi ngược thì sao?
| Bào xong lại thấy đắp vào lớp hai.
:::

## Dưới sàn và trên bàn

Bài thơ nói rằng cộng hai bình phương thì trước sau vẫn thế. Điều đó kiểm tra được. Hãy khai triển bình phương độ dài của một tổng:

$$\begin{aligned}\lVert u+v\rVert^2&=\langle u,u\rangle+\langle u,v\rangle+\langle v,u\rangle+\langle v,v\rangle\\&=\lVert u\rVert^2+2\operatorname{Re}\langle u,v\rangle+\lVert v\rVert^2.\end{aligned}$$

Hai số hạng ở giữa là ảnh của nhau trong gương. Cộng chúng lại thì phần có $i$ triệt tiêu, còn lại hai lần phần thực. Ký hiệu $\operatorname{Re}$ chỉ phần thực, tức là số $a$ trong $a+bi$. Nếu $u$ và $v$ vuông góc thì số hạng ở giữa bằng $0$, và đó chính là định lý Pythagoras. Lớp phoi có bình phương độ dài $\frac14+\frac14=\frac12$, phần còn lại có $\frac14+\frac14+1=\frac32$, cộng lại được $2$, đúng bằng bình phương độ dài của $a_2$.

![Hình 3. Độ dài của lớp phoi, của phần còn lại và của cả mũi tên là ba cạnh của một tam giác vuông.](figs/03-vi.svg)

Trong đống phoi ấy còn có hai bất đẳng thức nổi tiếng. Bình phương độ dài của phần còn lại không bao giờ âm, nên lớp phoi không bao giờ dài hơn mũi tên đem bào. Hệ số $c$ làm một mũi tên dài gấp $|c|$ lần, nên lớp phoi $cu$ có độ dài

$$|c|\,\lVert u\rVert=\frac{|\langle u,v\rangle|}{\lVert u\rVert^2}\,\lVert u\rVert=\frac{|\langle u,v\rangle|}{\lVert u\rVert}.$$

Số này không quá $\lVert v\rVert$. Nhân hai vế với $\lVert u\rVert$, ta được bất đẳng thức **Cauchy-Schwarz**:

$$|\langle u,v\rangle|\le\lVert u\rVert\,\lVert v\rVert.$$

Với hai chiếc hộp của ta, nó nói rằng $1\le\sqrt2\cdot\sqrt2=2$. Hai vế chỉ bằng nhau khi bào xong không còn gì, nghĩa là mũi tên này là một bội của mũi tên kia. Bất đẳng thức còn lại suy ra từ đây. Phần thực của một số không bao giờ vượt quá độ lớn của số ấy, nên $\lVert u+v\rVert^2$ không quá $(\lVert u\rVert+\lVert v\rVert)^2$. Đó là **bất đẳng thức tam giác**, $\lVert u+v\rVert\le\lVert u\rVert+\lVert v\rVert$: với những con số biết quay, đi vòng qua một góc cũng không bao giờ ngắn hơn đi thẳng.

## Đừng đoán góc vuông

Với các mũi tên thực, định lý Pythagoras còn dùng được theo chiều ngược lại: hai bình phương cộng lại vừa khớp thì góc là góc vuông. Oliver đem điều này ra thử với hai chiếc hộp nhỏ nhất trên giá, mỗi hộp chỉ có một mặt số. Một hộp ghi số $1$, hộp kia ghi số $i$. Tổng $1+i$ có độ dài $\sqrt2$, mà $2=1+1$. "Vuông góc rồi," Oliver nói. Cây thước chỉ $\bar1\cdot i=i$.

Cây thước nói đúng, vì $i$ là một bội của $1$. Bình phương độ dài chỉ cho biết phần thực của $\langle u,v\rangle$, mà phần thực của $i$ bằng $0$. Một độ dài là chưa đủ, nên ta đo bốn độ dài. Trước khi cộng với $v$, ta nhân $u$ với $1$, $i$, $-1$ và $-i$, tức là quay $u$ đi $0$, $1$, $2$, $3$ lần một phần tư vòng:

| Nhân $u=1$ với | Cộng với $v=i$ | Bình phương độ dài | Hệ số đứng trước |
|---|---|---|---|
| $1$ | $1+i$ | $2$ | $1$ |
| $i$ | $i+i=2i$ | $4$ | $i$ |
| $-1$ | $-1+i$ | $2$ | $-1$ |
| $-i$ | $-i+i=0$ | $0$ | $-i$ |

Nhân mỗi bình phương với hệ số của hàng ấy, cộng lại rồi chia cho $4$: $\frac14(2+4i-2-0)=i$. Đó chính là $\langle u,v\rangle$, và đây không phải chuyện may rủi. Gọi $p$ là hệ số, tức là một trong bốn số $1$, $i$, $-1$, $-i$. Hệ số ở bên trái cây thước đi ra ngoài thì bị soi gương, nên $\langle pu,v\rangle=\bar p\,\langle u,v\rangle$, còn $pu$ thì dài bằng $u$. Khai triển bình phương rồi nhân với $p$:

$$\begin{aligned}p\,\lVert pu+v\rVert^2&=p\,\bigl(\lVert u\rVert^2+\lVert v\rVert^2\bigr)\\&\quad+p\,\bar p\,\langle u,v\rangle+p\,p\,\langle v,u\rangle.\end{aligned}$$

Bây giờ cộng cả bốn đẳng thức, lần lượt từng số hạng.

| Đứng trước | Bốn hệ số | Tổng |
|---|---|---|
| $\lVert u\rVert^2+\lVert v\rVert^2$ | $p$: $\ 1,\ i,\ -1,\ -i$ | $0$ |
| $\langle u,v\rangle$ | $p\bar p$: $\ 1,\ 1,\ 1,\ 1$ | $4$ |
| $\langle v,u\rangle$ | $pp$: $\ 1,\ -1,\ 1,\ -1$ | $0$ |

Chỉ còn lại $4\langle u,v\rangle$, với mọi cặp mũi tên $u$ và $v$. Đẳng thức này được gọi là **đẳng thức phân cực**, và nó cho biết: ai nắm được mọi độ dài thì cũng nắm được mọi số chỉ của cây thước.

![Hình 4. Mũi tên 1 được quay từng phần tư vòng rồi cộng với i. Màu xanh là u đã quay, màu cam là v, màu đen là tổng. Bình phương của bốn độ dài là 2, 4, 2 và 0.](figs/04-vi.svg)

## Những thanh đo

Bác thợ cắt cả hai mũi tên cho dài đúng $1$. Mũi tên đầu dài $\sqrt2$, còn $(i,1,2)$ dài $\sqrt{1+1+4}=\sqrt6$. Vậy là khách nhận được $\frac1{\sqrt2}(1,i,0)$ và $\frac1{\sqrt6}(i,1,2)$. Những mũi tên dài $1$ và đôi một vuông góc như thế, ở bàn này gọi là các thanh đo. Sách vở gọi đó là một hệ **trực chuẩn**. Nếu có mũi tên thứ ba, ta bào đi phần dọc theo thanh thứ nhất, bào tiếp phần dọc theo thanh thứ hai, rồi cắt phần còn lại cho dài $1$. Cứ thế, mỗi hệ mũi tên độc lập tuyến tính đều trở thành một hệ thanh đo. Đó là quá trình **Gram-Schmidt**, mà Chương 10 của A1, tập đầu tiên, đã dùng với số thực. Nếu ghi lại độ dày của từng lớp phoi và độ dài trước mỗi lần cắt, ta còn ghép lại được những mũi tên ban đầu.

Có thanh đo rồi thì được lợi gì? Trên giá có chiếc hộp hai mặt số $v=(3,1)$, nắp hộp ghi sẵn $\sqrt{10}$ từ hôm qua. Bác thợ đặt bên cạnh hai thanh đo, $e_1=\frac1{\sqrt2}(1,i)$ và $e_2=\frac1{\sqrt2}(1,-i)$. Trong hộp có bao nhiêu phần của mỗi thanh? Ta cần tìm hai số sao cho $v=c_1e_1+c_2e_2$, nghe thì giống như phải giải hệ hai phương trình hai ẩn. Nhưng cứ đặt $e_1$ vào bên trái cây thước. Với $c_1e_1$ thước chỉ $c_1$, với $c_2e_2$ thước chỉ $0$. Mỗi lần đo cho luôn một tọa độ:

$$\begin{aligned}c_1&=\langle e_1,v\rangle=\tfrac1{\sqrt2}\bigl(1\cdot3+(-i)\cdot1\bigr)=\tfrac{3-i}{\sqrt2}\\c_2&=\langle e_2,v\rangle=\tfrac1{\sqrt2}\bigl(1\cdot3+i\cdot1\bigr)=\tfrac{3+i}{\sqrt2}\end{aligned}$$

Ghép lại thì mặt số thứ nhất là $\frac{(3-i)+(3+i)}2=3$, mặt số thứ hai là $\frac{i(3-i)-i(3+i)}2=1$. Hai thanh vuông góc với nhau, nên theo định lý Pythagoras, bình phương các độ dài cộng lại được. Ở đây bình phương độ lớn của mỗi tọa độ là $\frac{9+1}2=5$, và $5+5=10$, đúng con số dưới dấu căn trên nắp hộp. Đó là đẳng thức **Parseval**: nếu các thanh đo đủ để dựng nên mọi mũi tên, thì tổng bình phương độ lớn của các tọa độ luôn bằng bình phương độ dài.

![Hình 5. Bình phương độ dài của (3, 1), tính trên hai mặt số của hộp và tính bằng hai thanh đo.](figs/05-vi.svg)

## Khi thiếu một thanh

Với những chiếc hộp ba mặt số thì hai thanh đo không đủ dựng nên mọi mũi tên. Dù vậy ta vẫn đo được bằng hai thanh ấy rồi cộng các phần lại. Kết quả là **hình chiếu** $p$ của mũi tên, và phần còn lại $v-p$ vuông góc với cả hai thanh. Lấy $v=(0,0,1)$ và hai thanh đo của vị khách. Thanh thứ nhất cho $0$, thanh thứ hai cho $\frac2{\sqrt6}$, vậy $p=\frac26(i,1,2)$, và bình phương độ dài của $p$ là $\frac46$. Phần còn lại chỉ có $1-\frac46=\frac13$.

Trong những điểm mà hai thanh đo dựng được, không điểm nào gần $v$ hơn $p$. Muốn đi từ $v$ tới một điểm $x$ như thế, ta có thể đi hai chặng: từ $v$ tới $p$, rồi từ $p$ tới $x$. Hai chặng vuông góc với nhau, nên bình phương của cả quãng đường bằng bình phương của chặng đầu cộng thêm một số không âm. Và khi thiếu thanh đo, tổng bình phương độ lớn của các tọa độ không vượt quá bình phương độ dài: $\frac46\le1$. Đó là **bất đẳng thức Bessel**.

![Hình 6. Hình vẽ phác mặt phẳng của hai thanh đo trong không gian. Từ v đi tới một điểm x khác trong mặt phẳng thì xa hơn đi tới p.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ một lớp phoi bào tới điểm gần nhất.](figs/07-vi.svg)

Gần như cả buổi chỉ dùng một ý: bào đi phần nằm dọc theo mũi tên trong kẹp, thì phần còn lại vuông góc với mũi tên ấy. Riêng chuyện bốn độ dài phải nhờ thêm một phần tư vòng quay. Con mèo đứng dậy, trên lưng dính một cuộn phoi $-\frac i2a_1$, rồi thong thả mang nó ra khỏi vùng sáng của ngọn đèn.

::: {.verse}
**Hai thanh đo**

| Thanh thứ nhất đo trước,
| Một con số là vừa.
| Thanh thứ hai vuông góc,
| Nên chẳng tranh, chẳng thừa.
|
| Bình phương hai độ lớn:
| Năm với năm là mười.
| Căn mười, trên nắp hộp,
| Hôm qua đã ghi rồi.
:::

Oliver còn cầm một thanh đo trên tay. Đặt nó vào bên trái cây thước, thì mỗi mũi tên ở bên phải cho ra một con số. Ở Xưởng Tối có cả một bức tường treo những thứ làm việc như thế, mỗi mũi tên một con số, và người ta gọi chúng là đồng hồ đo. Trong một chiếc đồng hồ đo có gì?

## Bí mật toán học

> **Bào đi một phần.** Cho $u\ne0$ và $c=\frac{\langle u,v\rangle}{\langle u,u\rangle}$. Khi đó $v-cu$ trực giao với $u$.
>
> **Bất đẳng thức Cauchy-Schwarz.** $|\langle u,v\rangle|\le\lVert u\rVert\,\lVert v\rVert$, dấu bằng xảy ra khi và chỉ khi một trong hai vector $u,v$ là bội của vector kia. Từ đó suy ra $\lVert u+v\rVert\le\lVert u\rVert+\lVert v\rVert$.
>
> **Đẳng thức phân cực.** $\langle u,v\rangle=\frac14\bigl(\lVert u+v\rVert^2+i\lVert iu+v\rVert^2-\lVert-u+v\rVert^2-i\lVert-iu+v\rVert^2\bigr)$.
>
> **Tọa độ.** Nếu $e_1,\dots,e_n$ là một cơ sở trực chuẩn thì
>
> $$v=\langle e_1,v\rangle e_1+\dots+\langle e_n,v\rangle e_n,\qquad\lVert v\rVert^2=|\langle e_1,v\rangle|^2+\dots+|\langle e_n,v\rangle|^2.$$
>
> **Hình chiếu.** Nếu $e_1,\dots,e_m$ chỉ là một hệ trực chuẩn thì tổng thứ nhất là điểm gần $v$ nhất trong không gian sinh bởi hệ ấy, còn tổng thứ hai không vượt quá $\lVert v\rVert^2$.

Trực chuẩn nghĩa là $\langle e_j,e_k\rangle$ bằng $1$ khi $j=k$ và bằng $0$ trong các trường hợp còn lại. Trong mỗi hệ thức, mũi tên cố định đứng bên trái cây thước, mũi tên được đo đứng bên phải. Không gian sinh bởi một hệ gồm mọi tổng của các bội của những vector trong hệ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bào đi một phần | Lớp phoi dọc theo mũi tên trong kẹp | Tạo ra góc vuông |
| Thứ tự trên thước | Oliver bào mà gỗ lại dày thêm | Mũi tên trong kẹp đứng bên trái |
| Bất đẳng thức Cauchy-Schwarz | Lớp phoi không dài hơn mũi tên | Chặn trên cho số chỉ của thước |
| Đẳng thức phân cực | Một mũi tên quay, bốn độ dài | Từ độ dài tìm lại tích vô hướng |
| Cơ sở trực chuẩn | Các thanh đo | Mỗi lần đo cho một tọa độ |
| Hình chiếu | Chân đường vuông góc xuống mặt phẳng | Điểm gần nhất |

## Thử nghĩ xem

1. Hãy bào mũi tên $(1,1)$ dọc theo $(1,i)$. Còn lại gì? Kiểm tra góc vuông.
2. Tìm tọa độ của $(1,0)$ theo hai thanh đo $e_1=\frac1{\sqrt2}(1,i)$ và $e_2=\frac1{\sqrt2}(1,-i)$. Tổng các bình phương có khớp không?
3. Với hai mũi tên $1$ và $i$ chỉ có một mặt số, hai vế của bất đẳng thức Cauchy-Schwarz bằng bao nhiêu? Điều đó nói gì về "góc vuông" mà Oliver đã thấy?

::: {.answers}
**Lời giải.** 1. Thước chỉ $\langle(1,i),(1,1)\rangle=1-i$, vậy $c=\frac{1-i}2$. Phần còn lại là $(1,1)-\frac{1-i}2(1,i)=\frac12(1+i,\ 1-i)$. Kiểm tra: $\frac12\bigl((1+i)-i(1-i)\bigr)=\frac12(1+i-i-1)=0$. 2. Cả hai tọa độ đều bằng $\frac1{\sqrt2}$. Tổng bình phương là $\frac12+\frac12=1$, bằng bình phương độ dài của $(1,0)$. 3. $|i|=1$ và $1\cdot1=1$. Hai vế bằng nhau, nên mũi tên này là bội của mũi tên kia. Chúng nằm trên cùng một đường thẳng, và chẳng có góc vuông nào cả.
:::

## Ghi chú lịch sử

**Một quá trình, bốn cái tên.** Erhard Schmidt mô tả cách tạo ra các hàm trực chuẩn trong một bài báo về phương trình tích phân năm 1907, và năm sau ông dùng lại cách ấy cho những bộ số phức dài vô hạn. Tên của Jørgen Pedersen Gram đứng trước tên ông, nhưng về thực chất Cauchy đã dùng quá trình này từ năm 1836, và có lẽ nó là kết quả của Laplace. Trong bốn người, chỉ có hai người được ghi vào tên gọi.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Erhard Schmidt" và "Jørgen Pedersen Gram", MacTutor History of Mathematics Archive.*

**Độ dài có chiếc gương bên trong.** Năm 1908, Schmidt nghiên cứu những bộ số phức có vô hạn số. Tích vô hướng của ông chỉ nhân từng cặp số rồi cộng lại, không có gương soi nào. Vì thế ông đặt chiếc gương vào độ dài: bình phương độ dài là tích của bộ số với liên hợp của nó. Kết quả giống hệt quy tắc trên tấm thẻ đồng ở bàn đo, dành cho một chiếc hộp có vô hạn mặt số.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Erhard Schmidt", MacTutor History of Mathematics Archive.*
