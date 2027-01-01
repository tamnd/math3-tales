---
title: Vết phấn trên sàn
form: 2
quote: "Cửa đóng mới chỉ là một ý kiến, cho đến khi có thứ gì đâm sầm vào."
by: "Dunmirra, quản đốc Xưởng Tối"
---

Bà Dunmirra có đúng một quy định về cửa, treo ở khắp các gian hầm: *Chỉ được đóng cửa nếu trong lúc máy chạy không có gì ở bên trong đâm vào cửa.* Quy định ấy ra đời sau một buổi chiều mà không ai thích nhắc lại.

Ở gian thứ ba có một cỗ máy chuyển thùng hàng. Máy có những cánh tay dài, làm việc trong bóng tối, và cứ mỗi nhịp thì mọi thùng hàng cùng lúc sang chỗ mới. Mỗi chỗ ở đây có ba con số: sang phải, tới trước, và độ cao so với mặt sàn. Ngọn đèn đặt trên sàn, ở $(0;\ 0;\ 0)$. Thùng hàng đang ở $\mathbf v$ thì sau một nhịp sẽ ở $T\mathbf v$, và Oliver đã chép lại tấm biển của $T$:

$$T=\begin{bmatrix}1&-1&1\\1&1&0\\0&0&2\end{bmatrix}$$

Ở gian này, cửa chống cháy có thể dựng quanh bất cứ đường thẳng nào, bất cứ mặt phẳng nào đi qua ngọn đèn. Có cánh cửa nào được phép đóng trong lúc máy chạy không?

Thùng nào trông cũng giống thùng nào. Vì thế Alice cầm lấy một viên phấn.

## Đi theo một vết phấn

Cô đánh dấu thùng hàng ở $(1;\ 0;\ 0)$ rồi cho máy chạy ba nhịp.

| Nhịp | Vết phấn ở | Độ cao |
|---:|---|---:|
| 0 | $(1;\ 0;\ 0)$ | 0 |
| 1 | $(1;\ 1;\ 0)$ | 0 |
| 2 | $(0;\ 2;\ 0)$ | 0 |
| 3 | $(-2;\ 2;\ 0)$ | 0 |

Vết phấn vòng quanh ngọn đèn, mỗi lúc một xa hơn, không lần nào ở lại chỗ cũ. Nhưng hãy nhìn cột cuối. Vết phấn chưa hề rời mặt sàn.

![Hình 1. Vết phấn sau 0, 1, 2 và 3 nhịp, nhìn từ trên xuống. Nhịp nào vết phấn cũng sang chỗ khác, nhưng vẫn ở trên mặt sàn.](figs/01-vi.svg)

Mãi mãi như thế, hay chỉ trong ba nhịp? Hàng cuối của tấm biển trả lời. Hàng ấy là $0\ \ 0\ \ 2$, nên độ cao mới bằng $0\cdot x+0\cdot y+2z$, tức là gấp đôi độ cao cũ. Gấp đôi số 0 vẫn là số 0. Thùng nào đang ở trên sàn thì sẽ ở lại trên sàn, bất kể thùng nào và bất kể máy chạy bao lâu.

Một không gian con như thế gọi là **bất biến** đối với $T$: vector nào thuộc không gian con ấy cũng được đưa tới một vector vẫn thuộc không gian con ấy. Nghe chữ "bất biến", ta dễ tưởng mọi thứ trong đó đứng yên. Không phải thế. Trên mặt sàn này thùng nào cũng di chuyển, chỉ có căn phòng là không đổi.

::: {.verse}
**Căn phòng kín**

| Thùng kia mang vết phấn vàng,
| Cứ sau một nhịp lại sang góc nhà.
| Vòng quanh đèn rộng dần ra,
| Mười vòng, phấn vẫn chưa xa mặt sàn.
| Cửa này cứ khép nhẹ nhàng,
| Bên trong mặc sức dọc ngang tung hoành.
:::

## Oliver đóng một cánh cửa

Oliver muốn có cánh cửa của riêng mình. Cậu chọn tấm phẳng gồm mọi chỗ có số thứ nhất bằng 0, tức là một mặt phẳng dựng đứng giữa phòng. Ở đó cậu đánh dấu thùng hàng tại $(0;\ 1;\ 1)$. Sau một nhịp, thùng ở $(0;\ 1;\ 2)$. Số thứ nhất vẫn là 0. Oliver đóng cửa.

Đến nhịp sau thì có tiếng rầm. Thùng hàng sang $(1;\ 1;\ 4)$, mà cánh cửa lại đứng chắn ở giữa.

![Hình 2. Vết phấn của Oliver, nhìn từ phía trước. Sau một nhịp vẫn còn trong tấm phẳng, sau hai nhịp thì đã ra ngoài.](figs/02-vi.svg)

Một vết phấn đẹp chưa chứng minh được gì. Vậy cần bao nhiêu vết phấn? Một tấm phẳng có vô số chỗ, và chẳng ai có nhiều phấn đến thế. Nhưng cỗ máy là tuyến tính. Nếu $\mathbf v=a\,\mathbf u+b\,\mathbf w$ thì $T\mathbf v=a\,T\mathbf u+b\,T\mathbf w$. Vì thế, nếu hai thanh sinh ra căn phòng và cả hai đều về lại trong phòng, thì mọi thứ khác cũng về lại trong phòng. Với mặt sàn, ta thử hai vector:

$$T(1;\ 0;\ 0)=(1;\ 1;\ 0),\qquad T(0;\ 1;\ 0)=(-1;\ 1;\ 0)$$

Cả hai vẫn ở trên sàn, thế là thử xong. Với tấm phẳng của Oliver, ta thử $(0;\ 1;\ 0)$ và $(0;\ 0;\ 1)$. Vector đầu sang $(-1;\ 1;\ 0)$, vector sau sang $(1;\ 0;\ 2)$, cả hai đều ra ngoài. Thùng hàng ở $(0;\ 1;\ 1)$ là tổng của hai vector này, và ở nhịp đầu, số $-1$ của vector này đã triệt tiêu với số 1 của vector kia.

## Đường thẳng tự giữ mình

Mặt phẳng thì tìm được rồi. Có đường thẳng nào không? Đường thẳng chỉ có một thanh $\mathbf v$, nên chỉ phải thử một điều: $T\mathbf v$ phải nằm lại trên đường thẳng ấy, nghĩa là $T\mathbf v=\lambda\mathbf v$ với một số $\lambda$ nào đó. Đây là người quen cũ, vector riêng ở A1, Chương 8. Đường thẳng bất biến chính là đường thẳng do một vector riêng sinh ra.

Trên mặt sàn không có đường nào. Ở đó $(x;\ y)$ sang $(x-y;\ x+y)$. Giả sử chỗ mới bằng $\lambda(x;\ y)$. Khi ấy $x-y=\lambda x$ và $x+y=\lambda y$. Nhân đẳng thức thứ nhất với $y$, nhân đẳng thức thứ hai với $x$. Bây giờ cả hai vế phải đều là $\lambda xy$, nên hai vế trái bằng nhau:

$$xy-y^2=x^2+xy$$

Bớt $xy$ ở cả hai vế, còn lại $x^2+y^2=0$. Với số thực, điều ấy chỉ xảy ra ở ngọn đèn. Hình vẽ cũng nói vậy: cứ mỗi nhịp vết phấn lại quay một phần tám vòng.

Ra khỏi mặt sàn thì mỗi nhịp độ cao tăng gấp đôi, nên $\lambda$ chỉ có thể là 2. Khi ấy hàng thứ hai đòi $x+y=2y$, tức là $x=y$. Hàng thứ nhất đòi $x-y+z=2x$, tức là $z=2x$. Ta được $(1;\ 1;\ 2)$, và đúng là

$$T(1;\ 1;\ 2)=(2;\ 2;\ 4)=2\cdot(1;\ 1;\ 2)$$

Bà Dunmirra cho dựng một cánh cửa hẹp quanh đường thẳng này, và chưa có gì đâm vào cửa ấy bao giờ.

![Hình 3. Hai căn phòng của cỗ máy: mặt sàn, nơi các vết phấn quay vòng, và đường thẳng theo (1; 1; 2), nơi các vết phấn chạy ra xa.](figs/03-vi.svg)

## Căn phòng nhỏ nhất cho một vết phấn

Alice lật ngược câu hỏi. Cho trước một vết phấn. Căn phòng nhỏ nhất chứa vết phấn ấy mà vẫn đóng cửa được là phòng nào?

Đã chứa $\mathbf v$ mà muốn đóng cửa được thì phòng phải chứa cả $T\mathbf v$, cả $T^2\mathbf v$, và mọi chỗ về sau. Vậy ta lần lượt bỏ các vector này vào túi. Khi nào thì được dừng? Khi vector mới pha được từ những vector đã có trong túi. Với vết phấn $(1;\ 0;\ 0)$, chuyện đó xảy ra ở vector thứ ba:

$$(0;\ 2;\ 0)=2\cdot(1;\ 1;\ 0)-2\cdot(1;\ 0;\ 0)$$

Hai vector $(1;\ 0;\ 0)$ và $(1;\ 1;\ 0)$ sinh ra một căn phòng, cả hai đều về lại trong phòng, nên theo cách thử bằng thanh, chẳng có gì khác ra được nữa. Căn phòng có cỡ 2, và đó là mặt sàn.

| Vết phấn | Các chỗ đi qua | Phòng nhỏ nhất | Cỡ |
|---|---|---|---:|
| $(1;\ 1;\ 2)$ | $(1;\ 1;\ 2)$, $(2;\ 2;\ 4)$ | đường thẳng | 1 |
| $(1;\ 0;\ 0)$ | $(1;\ 0;\ 0)$, $(1;\ 1;\ 0)$, $(0;\ 2;\ 0)$ | mặt sàn | 2 |
| $(0;\ 0;\ 1)$ | $(0;\ 0;\ 1)$, $(1;\ 0;\ 2)$, $(3;\ 1;\ 4)$ | cả không gian | 3 |

Vết phấn ở $(0;\ 0;\ 1)$, ngay phía trên ngọn đèn, thì đi lang thang. Ba chỗ đầu tiên của vết phấn ấy độc lập với nhau, nên không đóng được cánh cửa nào quanh vết phấn này, trừ cửa của cả gian hầm.

![Hình 4. Bỏ các chỗ của vết phấn vào túi cho tới khi chỗ mới pha được từ các chỗ cũ. Túi có bao nhiêu vector thì phòng có cỡ bấy nhiêu.](figs/04-vi.svg)

## Vào thì được, ra thì không

Cửa nào trong Xưởng Tối cũng mở vào trong. Thứ gì từ ngoài tới thì đẩy cửa mà vào. Chỉ thứ ở bên trong mới đâm vào cửa. Vậy quy định cấm ra, chứ không cấm vào. Phép lấy đạo hàm là một cỗ máy như thế. Máy nhận các đa thức và làm bậc giảm đi: $x^3$ thành $3x^2$, rồi thành $6x$, rồi thành 6, rồi thành 0. Các đa thức có bậc không quá 2 làm thành một căn phòng. Không có gì ra khỏi phòng ấy, nhưng ngay ở nhịp đầu, $x^3$ từ ngoài đi vào. Các đa thức có bậc không quá 1 là một phòng nhỏ hơn nằm bên trong, còn các hằng số là phòng nhỏ hơn nữa.

![Hình 5. Phép lấy đạo hàm và các phòng lồng vào nhau. Mũi tên nào cũng hướng vào trong.](figs/05-vi.svg)

Có những căn phòng mà cỗ máy nào cũng có sẵn, khỏi phải tìm.

| Phòng | Vì sao không có gì ra được |
|---|---|
| Chỉ gồm $\mathbf 0$, hoặc cả không gian | $\mathbf 0$ về $\mathbf 0$, còn ngoài cả không gian thì chẳng có gì |
| Hạt nhân | Các vector ở đây về $\mathbf 0$, và $\mathbf 0$ thuộc hạt nhân |
| Ảnh | Đưa gì vào máy thì thứ đi ra cũng thuộc ảnh |
| Không gian riêng | $\mathbf v$ thành $\lambda\mathbf v$, một bội của chính $\mathbf v$ |

Có hai phòng $U$ và $W$ thì có thêm hai phòng nữa. Phần chung của hai phòng là một phòng: vector nằm trong cả hai thì về lại trong $U$ và cũng về lại trong $W$, nên vẫn nằm trong phần chung. Tổng của hai phòng cũng là một phòng: $\mathbf u+\mathbf w$ sang $T\mathbf u+T\mathbf w$, lại là một vector của $U$ cộng với một vector của $W$.

Đóng được cửa thì lợi gì? Sau cánh cửa ấy, cỗ máy là một cỗ máy riêng, và nhỏ hơn. Trên mặt sàn số thứ ba luôn bằng 0, nên bỏ số ấy đi cũng được. Phần còn lại gọi là **thu hẹp** của $T$ trên mặt sàn, và tấm biển chỉ còn hai hàng thay vì ba:

$$\begin{bmatrix}1&-1\\1&1\end{bmatrix}$$

Ai chỉ cần biết chuyện xảy ra trên sàn thì có thể quên hẳn phần còn lại của gian hầm.

## Gõ vào mặt số 5

Chính vì câu hỏi này mà họ xuống đây. Số Tám là cỗ máy tám mặt số trong Xưởng Tối, và cứ mỗi nhịp, tám con số trên các mặt số được đổi thành tám con số mới theo một quy tắc tuyến tính. Không ai biết máy dùng để làm gì. Trong máy có bộ phận nào không bao giờ phải hỏi đến những bộ phận khác không?

Họ đưa mọi mặt số về 0, đặt số 1 lên đúng một mặt số, rồi xem những kim nào nhúc nhích.

| Nhịp | Sau khi gõ vào mặt số 5 | Sau khi gõ vào mặt số 3 |
|---:|---|---|
| 0 | mặt số 5 chỉ 1 | mặt số 3 chỉ 1 |
| 1 | mặt số 6 chỉ 1 | mặt số 2 chỉ 1 |
| 2 | mặt số 5 chỉ −1 | mặt số 1 chỉ 1 |
| 3 | mặt số 6 chỉ −1 | mọi mặt số chỉ 0,00 |
| 4 | mặt số 5 chỉ 1 | mọi mặt số chỉ 0,00 |

Sau cú gõ vào mặt số 5, chỉ có mặt số 5 và mặt số 6 nhúc nhích, và sau bốn nhịp thì mọi thứ trở lại như đầu. "Vậy đây là một căn phòng," Oliver nói. Lần này cậu đã thử đủ các thanh: mặt số 5 chuyển sang mặt số 6, còn mặt số 6 chuyển về mặt số 5 kèm một dấu trừ.

![Hình 6. Các mặt số của Số Tám sau cú gõ vào mặt số 5. Những mặt số tô màu có tham gia, những mặt số khác chỉ 0,00.](figs/06-vi.svg)

Nhưng bà Dunmirra chưa đóng cửa. Mặt số chỉ hiện đến hàng phần trăm, nên "0,00" có thể giấu một phần nghìn. Bà muốn thấy quy tắc được viết ra giấy.

## Con đường đã đi

![Hình 7. Từ một vết phấn đến một cánh cửa được phép đóng.](figs/07-vi.svg)

Trên đường về, họ lại đi ngang tấm biển của máy chuyển thùng. Alice dừng lại. Cả buổi họ bò khắp mặt sàn với viên phấn, vậy mà câu trả lời đã nằm sẵn ở hàng cuối: hai số 0, rồi đến số 2. Có phải lúc nào cũng đọc được các phòng từ tấm biển không? Còn tấm biển không có số 0 nào thì sao?

## Bí mật toán học

> Cho $T\colon V\to V$ là một toán tử. Không gian con $U$ của $V$ là **không gian con bất biến** đối với $T$ nếu $T\mathbf u\in U$ với mọi $\mathbf u\in U$.
>
> **Cách thử.** Nếu $\mathbf u_1,\dots,\mathbf u_m$ sinh ra $U$ thì $U$ bất biến khi và chỉ khi mọi $T\mathbf u_i$ đều thuộc $U$.
>
> **Đường thẳng.** Với $\mathbf v\ne\mathbf 0$, đường thẳng theo $\mathbf v$ bất biến khi và chỉ khi $\mathbf v$ là vector riêng của $T$.
>
> **Không gian con bất biến nhỏ nhất chứa $\mathbf v$.** Cho $V$ hữu hạn chiều và $\mathbf v\ne\mathbf 0$. Gọi $d$ là số nguyên dương nhỏ nhất sao cho $T^d\mathbf v$ là tổ hợp tuyến tính của $\mathbf v,T\mathbf v,\dots,T^{d-1}\mathbf v$. Khi ấy $d$ vector này là cơ sở của một không gian con bất biến, và mọi không gian con bất biến chứa $\mathbf v$ đều chứa không gian con này.
>
> **Luôn bất biến:** $\{\mathbf 0\}$, $V$, $\ker T$, $\operatorname{im}T$, mỗi không gian riêng. Nếu $U$ và $W$ bất biến thì $U+W$ và $U\cap W$ cũng bất biến.
>
> Nếu $U$ bất biến, toán tử $T|_U\colon U\to U$ với $T|_U(\mathbf u)=T\mathbf u$ gọi là **thu hẹp** của $T$ trên $U$.

$T^2\mathbf v$ nghĩa là $T(T\mathbf v)$, chỗ tới được sau hai nhịp, còn $T^d\mathbf v$ là chỗ tới được sau $d$ nhịp. $T|_U$ đọc là "$T$ thu hẹp trên $U$".

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Không gian con bất biến | Cánh cửa không bị gì đâm vào | Tìm những bộ phận của máy không cần đến ai |
| Thử với một hệ sinh | Vết phấn trên các thanh của căn phòng | Thay vô số lần thử bằng vài lần |
| Đường thẳng bất biến | Thùng hàng chạy ra xa trên đúng đường của mình | Một cách nhìn khác về vector riêng |
| Phòng nhỏ nhất của một vết phấn | Túi đựng các chỗ, cho tới khi chỗ mới pha được từ chỗ cũ | Dựng căn phòng quanh một vector bất kỳ |
| Vào được, ra không được | $x^3$ đi vào, không ai đi ra | Biết quy định không hứa điều gì |
| Thu hẹp | Cỗ máy sau cánh cửa đóng | Làm việc với một cỗ máy nhỏ hơn |

## Thử nghĩ xem

1. Đường thẳng theo $(1;\ 1)$ có bất biến đối với tấm biển có hai hàng $2\ 1$ và $1\ 2$ không? Còn với tấm biển có hai hàng $1\ 2$ và $0\ 1$?
2. Một cỗ máy tráo hai số đầu cho nhau và nhân ba số thứ ba. Tìm phòng nhỏ nhất của vết phấn $(1;\ 0;\ 0)$ và của vết phấn $(1;\ 0;\ 1)$.
3. Một cỗ máy quay cả không gian một phần tư vòng quanh trục thẳng đứng đi qua đèn. Đường thẳng nào, mặt phẳng nào đóng cửa được? Trong đó có gì đứng yên không?

::: {.answers}
**Lời giải.** 1. Với tấm biển thứ nhất thì có: $(1;\ 1)$ sang $(3;\ 3)$. Với tấm biển thứ hai thì không: $(1;\ 1)$ sang $(3;\ 1)$, không phải bội của $(1;\ 1)$. 2. Vết phấn $(1;\ 0;\ 0)$ sang $(0;\ 1;\ 0)$ rồi về lại $(1;\ 0;\ 0)$, nên phòng của vết phấn này là mặt sàn, cỡ 2. Vết phấn $(1;\ 0;\ 1)$ sang $(0;\ 1;\ 3)$ rồi sang $(1;\ 0;\ 9)$. Nếu chỗ thứ ba bằng $a(1;\ 0;\ 1)+b(0;\ 1;\ 3)$ thì $a=1$ và $b=0$, nhưng khi ấy số cuối là 1 chứ không phải 9. Vậy ba chỗ này độc lập, và căn phòng là cả không gian. 3. Trục quay đóng cửa được, và mọi thứ trên trục đều đứng yên. Mặt phẳng qua đèn vuông góc với trục cũng đóng cửa được, và trong đó mọi thứ đều di chuyển, trừ ngọn đèn.
:::

## Ghi chú lịch sử

**Một từ ra đời năm 1851.** James Joseph Sylvester đưa từ "invariant" (bất biến) vào toán học, trong một bài báo trên tạp chí Philosophical Magazine năm 1851. Khi ấy ông đang viết về các dạng chính tắc, tức là hình dạng đơn giản nhất mà ta có thể đưa một công thức về.

*Nguồn: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (I)", MacTutor, Đại học St Andrews.*

**Có phải cỗ máy nào cũng có phòng?** Trong không gian vô hạn chiều, người ta hỏi về những phòng *đóng*. Chữ này không dính gì đến cánh cửa: phòng đóng là phòng chứa mọi giới hạn của các dãy nằm trong phòng. Per Enflo đã dựng một toán tử bị chặn, tức là liên tục, trên một không gian Banach, và toán tử ấy không có phòng đóng nào ngoài $\{\mathbf 0\}$ và cả không gian. Công trình của ông được truyền tay từ giữa những năm 1970 và được in năm 1987. Với không gian Hilbert, nơi đo được góc, câu hỏi còn bỏ ngỏ lâu hơn. Tháng 12 năm 2026, Terence Tao đưa lên arXiv một bài viết về một câu trả lời phủ định mới có gần đây. Theo phần tóm tắt, đó là một toán tử bị chặn trên một không gian Hilbert không có phòng nào như vậy, và bài viết giải thích những ý tưởng đằng sau. Bài viết còn mới, mà arXiv thì đăng bài không qua phản biện của tạp chí. Ghi chú này viết vào tháng 1 năm 2027.

*Nguồn: T. Tao, "A motivated explanation of the negative solution to the invariant subspace problem", arXiv 2612.21477, tháng 12 năm 2026.*
