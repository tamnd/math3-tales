---
title: Cái đồng hồ bên cạnh
form: 2
quote: "Hàng xóm thay đồ đạc thì xin đừng sang nhà tôi mà phàn nàn."
by: "Tấm biển nhỏ dưới một chiếc đồng hồ"
---

"Hai," bác ghi số đọc. "Trừ một."

Bác vừa nhìn hai chiếc đồng hồ nhỏ treo bên phải đồng hồ 19, và đã cắm cúi ghi. Alice nhìn sang cỗ máy. Đêm qua có ai đó đã bắt thêm hai thanh nối dài phía trên hai tay gạt, để người đứng trên hành lang cũng điều khiển được cả hai tay gạt cùng lúc. Kéo thanh 1 một lần thì tay trái tiến hai nấc và tay phải tiến một nấc. Kéo thanh 2 một lần thì mỗi tay gạt tiến một nấc. Người ấy kéo thử mấy cái rồi về, nên bây giờ tay trái đứng ở nấc 3, tay phải ở nấc 1.

"Ba và một chứ," Oliver bảo. "Đâu phải hai với trừ một. Bác ấy đọc nhầm đồng hồ rồi."

"Thanh thứ nhất kéo hai lần," bác ghi số nói mà không quay lại. "Rồi thanh thứ hai đẩy ngược một lần."

Hai bạn đưa tay gạt về vị trí nghỉ và làm thử. Hai tay gạt chạy đúng đến nấc 3 và nấc 1. Vậy là hai chiếc đồng hồ đã thấy điều không ai trông thấy: thanh nào bị kéo, và kéo mấy lần. Chúng chỉ nhìn được hai tay gạt, sao lại đếm được số lần kéo của riêng một thanh?

## Hai thanh nối thay cho hai tay gạt

Ta gọi cú đẩy của hai thanh nối là $b_1=(2;\ 1)$ và $b_2=(1;\ 1)$. Không cú nào là bội của cú kia, nên mọi cú đẩy của cỗ máy đều ghép được từ hai thanh, và chỉ ghép được theo đúng một cách. Cả hai họp lại thành một **cơ sở**, còn số lần kéo mỗi thanh là tọa độ của cú đẩy trong cơ sở ấy. Với cú đẩy đêm qua, hai tọa độ là 2 và $-1$:

$$2\,(2;\ 1)-1\,(1;\ 1)=(4-1;\ 2-1)=(3;\ 1)$$

![Hình 1. Hai thanh nối phía trên hai tay gạt. Các con số cho biết mỗi lần kéo làm mỗi tay gạt đi mấy nấc.](figs/01-vi.svg)

![Hình 2. Hai tay gạt đứng ở (3; 1). Đường đi tới đó là hai lần thanh 1, rồi một lần thanh 2 theo chiều ngược.](figs/02-vi.svg)

Oliver cũng tìm được hai số ấy. Cậu gọi chúng là $a$ và $b$, rồi giải $2a+b=3$ và $a+b=1$. Lấy phương trình đầu trừ phương trình sau được $a=2$, từ đó $b=-1$. "Nhưng mỗi cú đẩy mới tớ lại phải giải từ đầu," cậu nói. "Còn bác ấy chỉ việc ngước mắt lên."

Đã đến lúc xem dưới hai chiếc đồng hồ ghi gì. Chiếc thứ nhất chỉ $x-y$. Chiếc thứ hai chỉ $-x+2y$.

| Đồng hồ | Kéo thanh 1 một lần, $(2;\ 1)$ | Kéo thanh 2 một lần, $(1;\ 1)$ | Tay gạt ở $(3;\ 1)$ |
|---|---:|---:|---:|
| $x$ | 2 | 1 | 3 |
| $y$ | 1 | 1 | 1 |
| $x-y$ | **1** | **0** | 2 |
| $-x+2y$ | **0** | **1** | $-1$ |

Bạn hãy nhìn các con số in đậm. Đồng hồ $x-y$ chỉ 1 với thanh của mình và chỉ 0 với thanh kia. Mà đồng hồ thì bao giờ cũng công bằng với phép cộng. Thanh 1 kéo $a$ lần, thanh 2 kéo $b$ lần thì số chỉ phải là $a\cdot1+b\cdot0$, tức là đúng $a$. Đồng hồ này đếm số lần kéo thanh 1 và làm ngơ thanh 2. Chiếc bên cạnh làm y như vậy, chỉ đổi vai hai thanh.

Hai chiếc đồng hồ như thế gọi là **cơ sở đối ngẫu** của $b_1,b_2$. Người ta ký hiệu chúng là $\varphi_1$ và $\varphi_2$, và mọi nết tốt của chúng gói trong một dòng:

$$\varphi_i(b_j)=\begin{cases}1&\text{nếu }i=j\\0&\text{nếu }i\neq j\end{cases}$$

Vế phải có một cái tên ngắn là $\delta_{ij}$, ký hiệu Kronecker. Như vậy $\varphi_1(v)$ và $\varphi_2(v)$ chính là các tọa độ của $v$. Chúng ta đã dùng tọa độ từ những mũi tên đầu tiên, và suốt thời gian đó mỗi tọa độ đều là một chiếc đồng hồ.

## Chế tạo đồng hồ

Đồng hồ cho thanh 1 có dạng $px+qy$. Nó phải chỉ 1 với $(2;\ 1)$ và chỉ 0 với $(1;\ 1)$. Đó là hai điều kiện, $2p+q=1$ và $p+q=0$, và chúng cho $p=1$, $q=-1$. Với thanh 2, hai điều kiện là $2p+q=0$ và $p+q=1$, cho $p=-1$, $q=2$. Việc giải này chỉ phải làm một lần. Sau đó cú đẩy nào cũng có đồng hồ trả lời.

Nhìn hình vẽ của hai đồng hồ, ta thấy cùng điều ấy mà không cần tính.

![Hình 3. Bên trái: các đường của đồng hồ 1 chạy dọc theo thanh 2, còn thanh 1 dừng ở đường số 1. Bên phải: các đường của đồng hồ 2 chạy dọc theo thanh 1, còn thanh 2 dừng ở đường số 1.](figs/03-vi.svg)

Đồng hồ 1 không được thấy thanh 2, nên đường số 0 của nó phải chạy dọc theo thanh 2. Thế là biết hướng của mọi đường. Nó phải chỉ 1 với thanh 1, nên đường số 1 đi qua đầu mút của thanh 1. Thế là biết khoảng cách.

Nếu đặt các thanh nối làm cột của một ma trận và các đồng hồ làm hàng của một ma trận khác, thì cả bốn điều kiện gộp thành một phép nhân:

$$\begin{pmatrix}1&-1\\-1&2\end{pmatrix}\begin{pmatrix}2&1\\1&1\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}$$

![Hình 4. Mỗi hàng là một đồng hồ, mỗi cột là một thanh nối, và mỗi con số bên phải là một số chỉ.](figs/04-vi.svg)

Bạn đã biết những cặp ma trận như thế: ma trận này là nghịch đảo của ma trận kia. Vậy ma trận nghịch đảo không chỉ là dụng cụ để giải phương trình. Các hàng của nó là những đồng hồ của cơ sở đối ngẫu. Và khi không có nghịch đảo thì cũng không có những đồng hồ ấy. Giả sử thanh thứ hai có cú đẩy $(4;\ 2)$, thì nó chỉ là một thanh 1 khỏe hơn. Kéo nó một lần hay kéo thanh 1 hai lần, chẳng ai phân biệt được.

## Có người mượn thanh 2

Sau giờ uống trà thì thanh 2 biến mất. Bác thợ lò đã lấy nó đi khuấy nồi súp. Vào chỗ trống, bác bắt tạm một thanh ngắn hơn lấy trong kho, thanh này chỉ dời tay phải, mỗi lần một nấc: $(0;\ 1)$. Thanh 1 vẫn ở nguyên chỗ cũ, và không ai động vào đồng hồ 1.

Alice muốn biết chuyện ấy có hề gì không. Cô hỏi: bây giờ, muốn đưa hai tay gạt từ vị trí nghỉ đến $(3;\ 1)$ thì phải kéo thanh 1 mấy lần?

"Hai lần," Oliver đáp. "Ở $(3;\ 1)$ đồng hồ 1 chỉ 2, mà đồng hồ 1 lo phần thanh 1."

Cậu kéo thanh 1 hai lần. Hai tay gạt chạy đến $(4;\ 2)$, và thanh 2 mới chỉ sửa được tay phải. Tay trái nằm lì ở nấc 4, quá mất một nấc. Thanh nối của bác thợ lò đã làm cho một chiếc đồng hồ thật thà hóa ra nói sai. Với cặp thanh mới, số lần kéo đúng là

$$(3;\ 1)=\tfrac32\,(2;\ 1)-\tfrac12\,(0;\ 1)$$

Người ta chỉ thay hàng xóm, sao đồng hồ 1 lại sai? Hãy xem lại hai nhiệm vụ của nó. Nó phải chỉ 1 với thanh 1, và việc này nó vẫn làm được. Nhưng nó còn phải chỉ 0 với thanh 2, mà với thanh mới $(0;\ 1)$ thì nó chỉ $-1$. Đồng hồ của thanh 1 thuộc về cả cơ sở. Một nửa công việc của nó là làm ngơ mọi thanh *khác*. Hai đồng hồ đúng cho cặp thanh mới là $\frac12x$ và $y-\frac12x$.

| Đồng hồ | thanh 1, $(2;\ 1)$ | thanh 2 cũ, $(1;\ 1)$ | thanh 2 mới, $(0;\ 1)$ | ở $(3;\ 1)$ |
|---|---:|---:|---:|---:|
| đồng hồ 1 cũ, $x-y$ | 1 | 0 | $-1$ | 2 |
| đồng hồ 1 mới, $\frac12x$ | 1 | $\frac12$ | 0 | $\frac32$ |
| đồng hồ 2 mới, $y-\frac12x$ | 0 | $\frac12$ | 1 | $-\frac12$ |

![Hình 5. Thanh 1 trong hai hình là một. Đồng hồ của nó thì khác, vì các đường phải chạy dọc theo thanh còn lại.](figs/05-vi.svg)

Bởi vậy mới có tấm biển nhỏ dưới đồng hồ. Biết một thanh thôi thì chưa biết đồng hồ của thanh ấy. Phải biết mọi thanh trong cơ sở.

::: {.verse}
**Hàng xóm**

| Thanh tôi kéo mấy, tôi hay,
| Còn thanh bên cạnh, xưa nay chẳng màng.
| Nhà ai đồ đạc sửa sang,
| Xin đừng đổ tội cho hàng xóm ngay.
|
| Mặt tôi vẫn sáng tối ngày,
| Kim tôi chẳng lệch mảy may chút nào.
| Bên kia đổi chiếc tủ cao,
| Tôi đem số cũ ra rao, sai liền.
:::

## Từ hai chiếc ra mọi chiếc

Bác ghi số có bốn mươi đồng hồ cho hai tay gạt này. Hai chiếc nhỏ có đủ để làm ra ba mươi tám chiếc kia không? Ta lấy đồng hồ 19 và hai thanh nối cũ. Nó chỉ 4 với $(2;\ 1)$ và chỉ 3 với $(1;\ 1)$. Vậy nó phải bằng bốn lần chiếc thứ nhất cộng ba lần chiếc thứ hai:

$$4(x-y)+3(-x+2y)=x+2y$$

Đúng thật, và với đồng hồ $\psi$ nào cũng đúng. Tổ hợp $\psi(b_1)\varphi_1+\psi(b_2)\varphi_2$ cho đúng số chỉ của $\psi$ trên cả hai thanh, mà mọi cú đẩy khác đều ghép từ hai thanh ấy. Vậy cơ sở đối ngẫu sinh ra cả không gian đối ngẫu. Trong đó cũng không có chiếc nào thừa. Giả sử tổ hợp $c\varphi_1+d\varphi_2$ là chiếc đồng hồ bị đóng đinh ở số 0. Với thanh 1 nó phải chỉ 0, mà thật ra nó chỉ $c$. Với thanh 2 nó chỉ $d$. Vậy cả hai số đều bằng 0. Thế nghĩa là cơ sở đối ngẫu đúng là một cơ sở của $V^{*}$.

Có $n$ thanh nối thì có $n$ đồng hồ như thế, và chẳng cần giải phương trình nào cũng thấy được. Hãy nhìn chính số lần kéo. Cú đẩy $(3;\ 1)$ cần 2 lần thanh 1 và $-1$ lần thanh 2. Cú đẩy $(3;\ 2)$ cần mỗi thanh 1 lần. Cộng lại được cú đẩy $(6;\ 3)$, với $2+1=3$ lần thanh 1 và $-1+1=0$ lần thanh 2. Không thể khác, vì mỗi cú đẩy chỉ ghép được từ các thanh theo đúng một cách: cộng hai cú đẩy thì số lần kéo của từng thanh cũng cộng lại. Vậy "số lần kéo thanh 1" công bằng với phép cộng, với phép nhân lên cũng thế, nên đó là một đồng hồ. Thanh nào của cơ sở cũng vậy, dù cơ sở có bao nhiêu thanh. Do đó một không gian hữu hạn chiều và không gian đối ngẫu của nó có cùng số chiều.

Có phải lúc nào cũng thế không? Ta hãy nhớ lại chiếc kệ vô tận ở Chương 1, nơi các công thức $1,t,t^2,\dots$ là một cơ sở của mọi đa thức. Mỗi lũy thừa có một đồng hồ chỉ hệ số của nó, và các đồng hồ ấy độc lập tuyến tính. Bây giờ hãy nhìn đồng hồ $\sigma$ (đọc là "xích-ma"), chiếc chỉ giá trị tại $t=1$. Giá trị ấy là tổng của *mọi* hệ số. Một tổ hợp chỉ được dùng hữu hạn đồng hồ hệ số. Nếu chiếc cuối cùng là của $t^{100}$ thì tổ hợp chỉ 0 với $t^{101}$, còn $\sigma$ vẫn chỉ 1. Vậy $\sigma$ không phải là tổ hợp của các đồng hồ hệ số. Trên chiếc kệ vô tận, các tọa độ vẫn là đồng hồ, nhưng chúng không làm ra được mọi đồng hồ. Với cơ sở vô hạn nào cũng lập luận được như vậy: hãy lấy chiếc đồng hồ cho số 1 với mọi phần tử của cơ sở.

![Hình 6. Một tổ hợp chỉ nhìn hữu hạn hệ số và bỏ sót mọi lũy thừa về sau. Giá trị tại 1 thì nhìn tất cả.](figs/06-vi.svg)

## Hai phẩm màu trong một cốc

Có một câu hỏi mà phòng thí nghiệm nào cũng gặp hằng ngày. Trong cốc có hai phẩm màu, không ai nhặt riêng chúng ra được. Người ta chiếu ánh sáng qua cốc và đo xem bao nhiêu ánh sáng bị giữ lại. Giả sử trong dung dịch loãng, mỗi gam phẩm thứ nhất giữ lại 2 đơn vị ánh sáng xanh và 1 đơn vị ánh sáng đỏ, còn mỗi gam phẩm thứ hai giữ lại mỗi thứ 1 đơn vị. Cả cốc giữ lại 8 đơn vị xanh và 5 đơn vị đỏ. Mỗi phẩm có bao nhiêu gam?

Hai chiếc đồng hồ của ta đáp được ngay: $8-5=3$ gam phẩm thứ nhất và $-8+2\cdot5=2$ gam phẩm thứ hai. Thử lại: $3\cdot2+2\cdot1=8$ và $3\cdot1+2\cdot1=5$. Máy đo thật cũng làm việc với những hàng số như thế. Nhưng đừng quên nồi súp. Nếu thay một phẩm màu thì hàng của phẩm màu kia cũng có thể sai theo, nên phải xem lại *mọi* hàng.

## Con đường đã đi

![Hình 7. Từ hai thanh nối đến một cơ sở của không gian đối ngẫu.](figs/07-vi.svg)

Đến tối, bác thợ lò đem trả thanh nối cũ. Nó thơm mùi hành, nhưng cú đẩy của nó lại là $(1;\ 1)$, và đồng hồ 1 lại nói đúng, dù suốt ngày chẳng nhúc nhích gì.

::: {.verse}
**Kiểm kê**

| Thanh mình thì đếm từng lần,
| Thanh người dẫu kéo mỏi gân cũng không.
| Treo đồng hồ đủ, là xong:
| Súp bao nhiêu vị bên trong, cũng tường.
:::

Còn lại một điều chưa rõ. Đồng hồ $x-y$ và cú đẩy $(3;\ 1)$ cùng nhau làm ra số 2. Alice bảo rằng đồng hồ đọc cú đẩy. Nhưng nói rằng cú đẩy đọc đồng hồ thì có gì sai không?

## Bí mật toán học

> **Cơ sở đối ngẫu.** Cho $b_1,\dots,b_n$ là một cơ sở của không gian vector $V$ trên $F$. Với mỗi $i$ có đúng một phiếm hàm tuyến tính $\varphi_i$ trên $V$ thỏa mãn $\varphi_i(b_j)=\delta_{ij}$, tức là bằng 1 khi $j=i$ và bằng 0 khi $j\neq i$. Bộ $\varphi_1,\dots,\varphi_n$ là một cơ sở của $V^{*}$, gọi là cơ sở đối ngẫu của $b_1,\dots,b_n$.
>
> **Hai công thức.** Với mọi $v$ thuộc $V$ và mọi $\psi$ thuộc $V^{*}$
> $$v=\sum_{i=1}^{n}\varphi_i(v)\,b_i,\qquad \psi=\sum_{i=1}^{n}\psi(b_i)\,\varphi_i$$
>
> **Số chiều.** Nếu $V$ hữu hạn chiều thì $\dim V^{*}=\dim V$.
>
> **Ma trận.** Nếu $V=F^n$ và các $b_j$ là các cột của $B$ thì các $\varphi_i$ là các hàng của $B^{-1}$.
>
> **Vô hạn chiều.** Với một cơ sở vô hạn, các phiếm hàm $\varphi_i$ vẫn tồn tại và độc lập tuyến tính, nhưng chúng không sinh ra $V^{*}$.

Ký hiệu $\sum_{i=1}^{n}$ đọc là "tổng của các số hạng ấy khi $i$ chạy từ 1 đến $n$". Công thức thứ nhất ghép một vector từ các thanh nối, với các hệ số là số chỉ. Công thức thứ hai ghép một đồng hồ từ cơ sở đối ngẫu, các hệ số cũng là số chỉ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cơ sở đối ngẫu | Thanh mình thì 1, thanh hàng xóm thì 0 | Đọc ngay các tọa độ |
| Các đường | Đường của đồng hồ 1 chạy dọc theo thanh 2 | Vẽ cơ sở đối ngẫu |
| Ma trận nghịch đảo | Đồng hồ là hàng, thanh nối là cột | Tính mọi đồng hồ trong một lượt |
| Thuộc về cả cơ sở | Thanh nối trong nồi súp | Không tin đồng hồ cũ sau khi thay một thanh |
| Cùng số chiều | Bốn mươi chiếc làm từ hai chiếc | Đếm đồng hồ mà không cần nhìn |
| Kệ vô tận | Chiếc đồng hồ nhìn mọi lũy thừa | Biết phép đếm dừng ở đâu |

## Thử nghĩ xem

1. Hai thanh nối là $(1;\ 2)$ và $(1;\ 3)$. Hãy tìm hai đồng hồ của cơ sở đối ngẫu. Phải kéo mỗi thanh mấy lần để đưa hai tay gạt đến $(4;\ 9)$?
2. Một đồng hồ của cơ sở đối ngẫu bị mất. Nếu chỉ còn các thanh nối thì có làm lại được nó không? Còn nếu chỉ có những đồng hồ kia thì sao?
3. Một đồng hồ $f$ trên các tấm biển có hai hàng và hai cột chỉ cùng một số với $XY$ và với $YX$, với mọi tấm biển $X$ và $Y$. Gọi $E_{ij}$ là tấm biển có số 1 ở hàng $i$, cột $j$ và số 0 ở mọi chỗ khác. Với $E_{12}$ thì $f$ chỉ bao nhiêu, và số chỉ của $E_{11}$ so với của $E_{22}$ thì thế nào?

::: {.answers}
**Lời giải.** 1. Hai đồng hồ là $3x-y$ và $-2x+y$. Chúng chỉ 1 và 0 với thanh thứ nhất, 0 và 1 với thanh thứ hai. Với $(4;\ 9)$ chúng chỉ 3 và 1, và đúng là $3(1;\ 2)+(1;\ 3)=(4;\ 9)$. 2. Từ các thanh nối thì được, vì giá trị của nó trên mọi thanh đều đã định sẵn. Chỉ từ những đồng hồ kia thì không. Trong ví dụ của ta, đồng hồ thứ hai $-x+2y$ hợp với cặp thanh $(2;\ 1),(1;\ 1)$ và cũng hợp với cặp $(2;\ 1),(3;\ 2)$. Nhưng đồng hồ thứ nhất là $x-y$ với cặp này và $2x-3y$ với cặp kia. 3. $E_{11}E_{12}=E_{12}$ và $E_{12}E_{11}=0$, nên $f$ chỉ 0 với $E_{12}$. $E_{12}E_{21}=E_{11}$ và $E_{21}E_{12}=E_{22}$, nên hai số chỉ kia bằng nhau. Tương tự, $f$ chỉ 0 với $E_{21}$. Vậy $f$ là một bội của vết.
:::

## Ghi chú lịch sử

**Những mũi tên nghịch đảo của Gibbs.** Năm 1881, Josiah Willard Gibbs cho in ở New Haven một cuốn sách nhỏ về vector dành cho sinh viên của ông. Trong đó ông lấy ba mũi tên trong không gian rồi dựng từ chúng ba mũi tên khác, gọi là các mũi tên nghịch đảo. Ông viết đại ý rằng muốn biểu diễn một vector qua ba vector cho trước, cứ nhân vô hướng nó với ba vector nghịch đảo là được các hệ số. Đó chính là cơ sở đối ngẫu của chúng ta trong không gian, với mũi tên đứng thay chỗ đồng hồ. Ông cũng ghi lại trường hợp không ai phải tính gì: ba mũi tên độ dài 1 vuông góc với nhau thì là nghịch đảo của chính chúng, và chỉ những bộ ba như thế mới vậy.

*Nguồn: J. W. Gibbs, Elements of Vector Analysis, New Haven 1881, mục 38, bản quét của Internet Archive.*

**Ông chủ ngân hàng và chữ delta.** Ký hiệu $\delta_{ij}$ mang tên Leopold Kronecker. Tiểu sử của ông ở MacTutor kể rằng khi còn trẻ, ông rời Berlin về quê trông nom việc ngân hàng của người cậu, sau đó quản lý một điền trang của gia đình. Ông làm toán vào giờ rảnh, vì thích. Năm 1855 ông trở lại Berlin. Ông đủ tiền để sống nên không cần một chức vụ ở trường đại học.

*Nguồn: MacTutor History of Mathematics Archive, "Leopold Kronecker".*
