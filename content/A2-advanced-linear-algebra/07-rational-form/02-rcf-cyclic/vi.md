---
title: Một cú gõ đánh thức cả cỗ máy
form: 2
quote: "Cứ gõ cửa thì cửa sẽ mở. Gõ lần thứ hai thì tôi tháo luôn cái vòng gõ cửa."
by: "Bác gác cổng một ngôi nhà vách mỏng"
---

MỖI KHÁCH GÕ MỘT LẦN. Tấm bảng ấy treo phía trên bàn thợ trong kho khuôn, từ hôm một lớp học trò kéo tới tham quan. Gõ là đặt các mặt số của máy thành một mũi tên tùy ý. Gõ xong phải rút tay về, máy cứ chạy từng nhịp, khách chỉ được chép lại những gì mặt số hiện ra. Trên bàn đang đặt cỗ máy mỗi nhịp nhân đôi mặt số thứ nhất và nhân ba mặt số thứ hai. Oliver chọn chỗ gõ như người ta chọn dưa hấu, áp tai vào lớp đồng nghe ngóng hồi lâu. Rồi cậu gõ vào mặt số 1.

Mặt số hiện $(1,0)$, rồi $(2,0)$, rồi $(4,0)$. Mặt số 2 vẫn ngủ. Thế là cậu hết lượt.

Đến lượt Alice. Liệu một cú gõ có đánh thức nổi cả cỗ máy không?

## Bằng cả hai tay

Cô bé ấn hai mặt số cùng một lúc. Bà thợ khuôn ngước nhìn tấm bảng. Bà đành nhận là bảng ghi một lần, chứ không ghi một tay.

Mặt số hiện $(1,1)$, rồi $(2,3)$, rồi $(4,9)$. Hai mũi tên đầu không nằm trên cùng một đường thẳng, và chừng ấy là đủ cho cả mặt phẳng. Mũi tên $(a,b)$ nào cũng là tổ hợp của chúng:

$$(a,b)=(3a-2b)\,(1,1)+(b-a)\,(2,3)$$

Chẳng hạn $(1,0)=3\,(1,1)-(2,3)$. Trên những tờ phiếu của mục 7.1, mỗi chữ $x$ là một nhịp, nên đây là công thức $3-x$ nhân với cú gõ của Alice. Vậy từ một cú gõ của cô, các tờ phiếu tới được mọi mũi tên. Từ cú gõ của Oliver, chúng chỉ tới được các mũi tên $(a,0)$.

![Hình 1. Cú gõ của Oliver ở mãi trên trục của mặt số 1. Cú gõ của Alice rời khỏi đường thẳng của mình ngay nhịp đầu.](figs/01-vi.svg)

| | Oliver: $(1,0)$ | Alice: $(1,1)$ |
|---|---|---|
| Lúc gõ | $(1,0)$ | $(1,1)$ |
| Sau một nhịp | $(2,0)$ | $(2,3)$ |
| Sau hai nhịp | $(4,0)$ | $(4,9)$ |
| Các tổ hợp tới được | một đường thẳng | cả mặt phẳng |

Tất cả những gì các công thức làm ra được từ cú gõ $v$ hợp thành **không gian con xiclic** của $v$. Ta gọi cho gọn là căn phòng của cú gõ, vì nó đúng là căn phòng theo nghĩa cũ: máy không bao giờ đưa ta ra ngoài. Nếu căn phòng ấy là cả không gian thì bản thân cỗ máy được gọi là **xiclic**. "Xiclic" nghe như chạy vòng tròn, nhưng đừng hiểu thế. Cỗ máy này cứ nhân đôi, nhân ba mãi, có quay về bao giờ đâu.

## Căn phòng ngừng lớn lúc nào?

Mũi tên thứ ba không đem lại gì mới. Mặt phẳng không còn chỗ cho hướng thứ ba, nên $(4,9)$ phải là tổ hợp của hai mũi tên trước. Theo công thức ở trên, hai hệ số là $3\cdot4-2\cdot9=-6$ và $9-4=5$:

$$(4,9)=-6\,(1,1)+5\,(2,3)$$

Oliver đang rảnh, nên cậu trông mong vào các nhịp sau. Biết đâu căn phòng chỉ nghỉ một lát rồi lại lớn tiếp? Không đâu. Giả sử nhịp thứ hai là tổ hợp của cú gõ và nhịp thứ nhất. Cho máy chạy thêm một nhịp ở cả hai vế, ta thấy nhịp thứ ba là tổ hợp của nhịp thứ nhất và nhịp thứ hai, mà nhịp thứ hai thì đã cũ rồi. Các nhịp sau cũng thế. Vậy căn phòng của một cú gõ thêm một chiều sau mỗi nhịp, cho tới khi lần đầu tiên có một nhịp là tổ hợp của những mũi tên trước. Từ đó trở đi nó không lớn thêm nữa.

![Hình 2. Mũi tên (4, 9) ghép từ hai mũi tên trước: năm bản của (2, 3) và sáu bản ngược chiều của (1, 1).](figs/02-vi.svg)

Viết theo kiểu phiếu, tổ hợp này nói $x^2=-6+5x$. Thế nên $x^2-5x+6$ đưa cú gõ của Alice về $\mathbf 0$, còn công thức bậc thấp hơn thì chịu. Ở mục 7.1, cũng chính công thức này đã làm rỗng mọi gói hàng của cỗ máy.

## Tấm biển đọc được ngay

Bây giờ Alice lấy hai mũi tên của mình làm mặt số mới. Mặt số mới thứ nhất cho biết có bao nhiêu bản của cú gõ $v$, mặt số mới thứ hai cho biết có bao nhiêu bản của mũi tên sau một nhịp. Tấm biển trên hai mặt số ấy trông ra sao? Mỗi cột của tấm biển cho biết một mặt số biến thành gì. Sau một nhịp, mũi tên thứ nhất thành mũi tên thứ hai, nên cột đầu là $0,1$. Mũi tên thứ hai thành $(4,9)$, tức $-6$ lần mũi tên thứ nhất và $5$ lần mũi tên thứ hai.

$$\begin{pmatrix}2&0\\0&3\end{pmatrix}\quad\text{nay thành}\quad\begin{pmatrix}0&-6\\1&5\end{pmatrix}$$

Ở đây chẳng phải tính gì cả. Công thức là $x^2-5x+6$, và các hệ số của nó đứng trong cột cuối, kể từ hằng số trở xuống, đều đổi dấu: $-6$ và $5$. Số $1$ ngay dưới đường chéo có nghĩa là "sang mũi tên kế tiếp". Còn lại là $0$.

![Hình 3. Cách đọc tấm biển. Số 1 chuyển mũi tên đi, còn cột cuối là công thức đã đổi dấu.](figs/03-vi.svg)

Tấm biển như vậy gọi là **ma trận đồng hành** của công thức. Đồng hành là cùng đi một đường: có tấm biển thì đọc ra công thức, có công thức thì viết ra tấm biển. Hơn thế, công thức ấy vừa là đa thức tối tiểu vừa là đa thức đặc trưng của tấm biển. Với tấm biển của ta, thử ngay được đa thức đặc trưng: $\det(xI-C)=x\,(x-5)+6=x^2-5x+6$.

Vì sao công thức $p$ nào cũng được cả hai? Công thức $p$ đưa cú gõ vào mặt số mới thứ nhất về $\mathbf 0$. Vậy nhịp nào sau đó cũng bị $p$ đưa về $\mathbf 0$, vì áp $p$ trước rồi cho máy chạy sau thì cũng như nhau. Mà các nhịp ấy chính là toàn bộ mặt số mới, nên $p$ đưa mọi thứ về $\mathbf 0$. Công thức bậc thấp hơn thì ngay cú gõ cũng chưa đưa về $\mathbf 0$ được, vì tới lúc ấy vẫn chỉ gặp toàn mũi tên mới. Vậy $p$ là đa thức tối tiểu. Theo Chương 5, đa thức tối tiểu là ước của đa thức đặc trưng. Cả hai có bậc bằng số mặt số, hệ số cao nhất đều là $1$, nên chúng trùng nhau.

::: {.verse}
**Kẻ đứng cuối hàng**

| Mặt này chuyển mặt kế bên
| Trao tay từng nhịp, mũi tên xuôi hàng
| Đến người đứng cuối ngó sang
| Phía sau hết chỗ, bẽ bàng quá thôi
|
| Ngoái nhìn các mặt qua rồi
| Trả từng mặt trước, chép xuôi cột này
:::

## Hai quy tắc gõ máy

Bà thợ khuôn đặt lên bàn một cỗ máy ba mặt số. Hai mặt số đầu là một cầu thang hai nấc như ở Chương 6: mỗi nhịp, mặt số thứ nhất thành hai lần chính nó cộng với mặt số thứ hai. Mặt số thứ ba thì nhân ba.

$$A=\begin{pmatrix}2&1&0\\0&2&0\\0&0&3\end{pmatrix}$$

Oliver gõ vào mặt số 1 và 2, được $(1,1,0)$, $(3,2,0)$, $(8,4,0)$. Mặt số 3 đang là $0$ và cứ nằm yên ở $0$. Căn phòng chỉ là một mặt phẳng, vì $(8,4,0)=4\,(3,2,0)-4\,(1,1,0)$. Alice thì gõ cả ba mặt số.

| Nhịp | Cú gõ của Oliver | Cú gõ của Alice |
|---|---|---|
| 0 | $(1,1,0)$ | $(1,1,1)$ |
| 1 | $(3,2,0)$ | $(3,2,3)$ |
| 2 | $(8,4,0)$, đã là tổ hợp | $(8,4,9)$, vẫn còn mới |
| 3 | $(20,8,0)$ | $(20,8,27)$, đã là tổ hợp |

Ba mũi tên đầu của Alice có định thức $-1$, nên chúng độc lập và tới được cả không gian. Mũi tên tiếp theo là một tổ hợp:

$$(20,8,27)=7\,(8,4,9)-16\,(3,2,3)+12\,(1,1,1)$$

Công thức của cô là $x^3-7x^2+16x-12=(x-2)^2(x-3)$, còn ma trận đồng hành có cột cuối $12,-16,7$. Trên đường chéo của $A$, số $2$ xuất hiện hai lần, vậy mà một cú gõ vẫn đủ.

![Hình 4. Căn phòng của cú gõ lớn dần theo từng nhịp. Phòng của Oliver dừng ở hai chiều, phòng của Alice lên tới ba.](figs/04-vi.svg)

Oliver rút ra hai quy tắc. Một là đừng bỏ sót mặt số nào. Hai là nếu chưa được thì gõ lại chỗ khác. Quy tắc thứ hai cậu nói khẽ thôi, vì tấm bảng vẫn treo kia. Quy tắc thứ nhất thì chặt quá mức cần thiết. Ở máy này, mỗi nhịp mặt số 1 đều được mặt số 2 chuyền cho một phần, nên gõ $(0,1,1)$ cũng đủ: nhịp sau đã là $(1,2,3)$. Nhưng mặt số 2 và mặt số 3 thì không được ai cho gì. Bỏ sót một trong hai mặt ấy là máy không dậy hết.

## Cỗ máy không ai gọi dậy nổi

Cỗ máy tiếp theo cứ như quà tặng: hai mặt số, mỗi nhịp mặt nào cũng nhân đôi. Oliver gõ $(1,1)$, được $(2,2)$ rồi $(4,4)$. Cậu xin gõ thêm lần nữa, bà cho, cậu gõ $(1,3)$. Mặt số hiện $(2,6)$. Cậu thử $(5,-2)$. Lúc này bà thợ khuôn đã gỡ hẳn tấm bảng xuống. Bà tò mò xem cậu còn gõ đến bao giờ.

Tấm biển này biến mũi tên nào cũng thành hai lần mũi tên ấy. Như vậy ngay nhịp đầu đã là tổ hợp của cú gõ. Gõ ở đâu thì căn phòng cũng chỉ là một đường thẳng, mà đường thẳng thì không phải mặt phẳng.

![Hình 5. Cả hai mặt số cùng nhân đôi. Mỗi cú gõ có đường thẳng riêng, và không nhịp nào rời khỏi đó.](figs/05-vi.svg)

Ở đây công thức $x-2$ đưa mọi mũi tên về $\mathbf 0$. Bậc của nó là $1$, còn không gian có $2$ chiều. Nói chung, đa thức tối tiểu đưa mọi cú gõ về $\mathbf 0$, nên căn phòng của một cú gõ không thể có số chiều lớn hơn bậc của đa thức tối tiểu. Nếu một cú gõ đánh thức được cả cỗ máy thì bậc của đa thức tối tiểu phải bằng số chiều. Chiều ngược lại cũng đúng, nhưng tạm thời bạn hãy tin đã. Đến mục 7.5, lý do sẽ tự rơi vào tay ta.

## Đặt làm một tấm biển

Có người khách mang tới một công thức mà không có máy: mỗi số bằng tổng hai số đứng trước, $1,1,2,3,5,8$ và cứ thế. Viết theo kiểu phiếu, hai nhịp bằng một nhịp cộng với đứng yên, $x^2=x+1$, vậy công thức là $x^2-x-1$. Tấm biển viết ra được ngay: số $1$ dưới đường chéo, cột cuối là $1,1$. Trên máy này, $(a,b)$ thành $(b,a+b)$.

![Hình 6. Tấm biển của công thức x² - x - 1. Gõ vào mặt số 1 thì mặt số 2 lần lượt hiện 1, 1, 2, 3, 5, 8.](figs/06-vi.svg)

Gõ vào mặt số 1, ta thấy $(1,0)$, $(0,1)$, $(1,1)$, $(1,2)$, $(2,3)$, $(3,5)$, $(5,8)$. Nói chung, cứ có một đa thức với hệ số cao nhất bằng $1$ là có một cỗ máy cho nó, và chẳng cần tìm nghiệm nào.

Kèm theo là một lời dặn. Trên cỗ máy đầu tiên của Alice, sau mười nhịp mặt số hiện $1024$ và $59049$. Các nhịp muộn đều gần như chỉ về hướng của mặt số 2. Tính bằng số chính xác thì hai mũi tên kề nhau vẫn là một cơ sở. Máy tính thì làm tròn, nên khó phân biệt hai mũi tên như vậy. Khi ấy, cứ có một nhịp mới, người ta bớt đi phần nằm dọc theo các nhịp trước rồi mới tính tiếp.

![Hình 7. Hướng của cú gõ và năm nhịp đầu, vẽ với cùng một độ dài. Chúng chen nhau về một phía.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ một cú gõ tới tấm biển đọc được ngay.](figs/08-vi.svg)

::: {.verse}
**Mỗi khách gõ một lần**

| Gõ riêng mặt số đầu tiên
| Mặt kia vẫn cứ ngủ yên như thường
| Gõ chung, ra khỏi con đường
| Nhịp sau mở rộng căn buồng thêm ra
|
| Nhịp nào ghép tự nhịp qua
| Thì phòng ngừng lớn, thế là xong xuôi
| Còn như máy chỉ nhân đôi
| Gõ đâu thì cũng mỗi nơi một đường
:::

Với $2$ và $3$ thì một cú gõ là đủ, với $2$ và $2$ thì cần hai. Trước một tấm biển chín con số, Oliver muốn biết điều đó trước giờ đi ngủ. Phải gõ thử suốt đêm, hay cứ nhìn tấm biển là đọc ra số cú gõ cần thiết?

## Bí mật toán học

> Cho $T\colon V\to V$ là ánh xạ tuyến tính và $v\neq\mathbf 0$. **Không gian con xiclic** của $v$ là $Z(v)=\{\,p(T)v : p\in F[x]\,\}$, tức không gian sinh bởi $v,Tv,T^2v,\dots$
>
> Gọi $d$ là số đầu tiên mà $T^dv$ là tổ hợp của $v,Tv,\dots,T^{d-1}v$. Khi đó $p(T)v=\mathbf 0$ với một đa thức $p=x^d+a_{d-1}x^{d-1}+\dots+a_1x+a_0$, và:
>
> 1. Các vector $v,Tv,\dots,T^{d-1}v$ là một cơ sở của $Z(v)$.
> 2. Trong cơ sở này, ma trận của $T$ trên $Z(v)$ là **ma trận đồng hành**
>
> $$C(p)=\begin{pmatrix}0&0&\cdots&0&-a_0\\1&0&\cdots&0&-a_1\\0&1&\cdots&0&-a_2\\\vdots&&\ddots&&\vdots\\0&0&\cdots&1&-a_{d-1}\end{pmatrix}.$$
>
> 3. Đa thức tối tiểu và đa thức đặc trưng của $C(p)$ đều bằng $p$.

Cách đọc các ký hiệu: $v$ là cú gõ, $T^2v$ là mũi tên sau hai nhịp. Tập hợp $Z(v)$ là căn phòng của cú gõ, và $d$ là số chiều của nó. Các dấu chấm thay cho những hàng và cột cùng kiểu: ngay dưới đường chéo là các số $1$, cột cuối là các hệ số của $p$ kể từ hằng số trở xuống, số nào cũng đổi dấu. Khi $d=1$ và $p=x-2$, ma trận chỉ là con số $2$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Không gian con xiclic | Căn phòng của một cú gõ | Biết một điểm xuất phát tới được đâu |
| Tổ hợp đầu tiên | Nhịp không đem lại gì mới | Biết lúc nào thì dừng |
| Ma trận đồng hành | Chuyển tiếp, người cuối hàng trả đủ | Viết tấm biển cho mọi công thức, không cần nghiệm |
| Máy xiclic | Hai tay của Alice | Một mũi tên kể hết về cỗ máy |
| Không cú gõ nào đủ | Hai mặt số cùng nhân đôi | Đa thức tối tiểu có bậc quá nhỏ |

## Thử nghĩ xem

1. Trên cỗ máy với $2$ và $3$, hãy gõ $(1,2)$. Hai nhịp đầu cho gì? Viết nhịp thứ hai thành tổ hợp của cú gõ và nhịp thứ nhất.
2. Viết ma trận đồng hành của $x^3-2x+5$. Để ý hệ số đang vắng mặt.
3. Một cỗ máy nhân đôi mặt số 1 và 2, nhân ba mặt số 3. Một cú gõ có đánh thức nổi nó không?

::: {.answers}
**Lời giải.** 1. $(2,6)$ và $(4,18)$. Vẫn có $(4,18)=-6\,(1,2)+5\,(2,6)$. 2. Các hệ số kể từ hằng số là $5,-2,0$, nên cột cuối là $-5,2,0$. Hai số $1$ đứng ngay dưới đường chéo, còn lại là $0$. 3. Không. Công thức $(x-2)(x-3)$ đưa mọi mũi tên về $\mathbf 0$. Bậc của nó là $2$, nên không căn phòng nào của một cú gõ có quá hai chiều.
:::

## Ghi chú lịch sử

**Chống lối mòn.** Aleksei Krylov là sĩ quan hải quân và nhà đóng tàu người Nga. Có lần đọc diễn văn, ông kêu gọi các sĩ quan trong phòng ủng hộ mình "chống lối mòn trong ngành đóng tàu", rồi bị khiển trách chính thức. Năm 1931 ông công bố một phương pháp cho phương trình dùng để tìm các tần số dao động. Với hai hay ba ẩn thì lập phương trình ấy dễ thôi, ông viết, nhưng khi nhiều hơn năm thì lập trực tiếp là "hoàn toàn không thể làm được". Vì thế ông tìm những cách không phải khai triển định thức. Sách giáo khoa lấy tên ông đặt cho dãy $v,Tv,T^2v,\dots$, đúng cái dãy Alice đã chép sau cú gõ của mình.

*Nguồn: MacTutor History of Mathematics, "Aleksei Krylov".*
