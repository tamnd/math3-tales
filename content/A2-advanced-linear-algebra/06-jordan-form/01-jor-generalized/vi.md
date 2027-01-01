---
title: Chưa mất hẳn
form: 2
quote: "Đã nhận: một mũi tên, bị cong. Bưu điện bảo lúc gửi đi nó đã cong. Thứ gì bưu điện cũng bảo thế."
by: "Edmund trên gác mái, trong sổ nhận hàng"
---

Cạnh lò sưởi trên gác mái có một chiếc giỏ, và trên giỏ treo tấm thẻ ghi đúng một chữ: MẤT. Theo tấm thẻ thì những thứ trong giỏ chẳng còn lại gì. Đó là thứ đầu tiên cô bé Alice đọc được khi trèo lên đây. Gác mái nằm ngay dưới mái nhà, phía trên các gian máy của Xưởng Tối, và chất đầy những chiếc cầu thang gỗ nhỏ, đến mức ai muốn đi qua cũng phải lách nghiêng người. Cầu thang là của hãng Edmund & Sons. Xứ nào hãng cũng có một cửa hiệu, và cửa hiệu nào cũng có một ông Edmund. Ông Edmund trên gác mái cân thứ gì cũng cân hai lần, hay gửi bưu thiếp cho các ông Edmund khác, và lúc nào cũng phàn nàn về bưu điện.

Khi vắng khách, ông thử máy. Sáng hôm ấy ông có một cỗ máy hai mặt số, nên mỗi cú đẩy vào máy là một cặp số, mỗi số cho một mặt. Cặp số như thế vẽ ra được thành một mũi tên. Ông Edmund bỏ một mũi tên vào, cho máy chạy một nhịp, rồi đặt thứ đi ra cạnh thứ đã đi vào. Mũi tên nào giữ nguyên hướng thì được lên giá. Mũi tên nào bị xoay thì ông thả vào giỏ. Vậy những mũi tên trong giỏ rồi sẽ ra sao?

## Cái giá và cái giỏ

Trên máy có bắt vít tấm biển

$$A=\begin{pmatrix}2&1\\0&2\end{pmatrix}.$$

Máy biến mũi tên $(x;\ y)$ thành $(2x+y;\ 2y)$. Trước bữa sáng, ông Edmund đã thử ba mũi tên.

| Mũi tên đi vào | Đi ra | Hướng của mũi tên | Ông Edmund xếp |
|---|---|---|---|
| $(1;\ 0)$ | $(2;\ 0)$ | vẫn thế, chỉ dài gấp đôi | lên giá |
| $(0;\ 1)$ | $(1;\ 2)$ | bị xoay | vào giỏ |
| $(1;\ 1)$ | $(3;\ 2)$ | bị xoay | vào giỏ |

![Hình 1. Hai mũi tên trước một nhịp (nét mảnh) và sau nhịp ấy (nét đậm). Mũi tên xanh chỉ dài ra. Mũi tên cam ngả sang phải.](figs/01-vi.svg)

Một mũi tên khác vector 0 mà máy chỉ kéo giãn thì gọi là **vector riêng**, còn con số kéo giãn là **trị riêng**. Chương 8 của quyển A1 kể về chúng. Con số ấy cũng có thể là $-1$, khi đó mũi tên quay ngược lại, hoặc là $0$, khi đó mũi tên thành vector 0. Ở đây con số ấy là $2$. Những mũi tên nào đáng được lên giá? Số thứ hai thì lúc nào cũng gấp đôi. Vậy số thứ nhất cũng phải gấp đôi, $2x+y=2x$, nghĩa là $y=0$. Chỉ những mũi tên nằm dọc theo $(1;\ 0)$ là được. Tất cả những mũi tên còn lại, gần như cả mặt phẳng, đều phải vào giỏ.

Oliver đọc tấm thẻ rồi gật gù. Máy có hai mặt số, cậu nghĩ, đáng lẽ phải có hai hướng của riêng mình, thế mà chỉ có một. Vậy đây là nửa cỗ máy, phần còn lại là đồ bỏ. "Đã bị xoay thì còn gì để nói nữa đâu," cậu bảo.

## Bớt phần gấp đôi đi

Ông Edmund có một thói quen tốt. Lọ mứt nào ông cũng cân hai lần, một lần đầy và một lần rỗng, vì nếu không ông chẳng biết riêng mứt nặng bao nhiêu. Alice cũng làm thế với mũi tên. Cỗ máy gấp đôi mọi thứ, chuyện ấy ai cũng thấy. Vậy cô bớt phần gấp đôi đi, xem còn lại những gì.

Mũi tên $(0;\ 1)$ đi ra thành $(1;\ 2)$. Nếu chỉ gấp đôi thì phải thành $(0;\ 2)$. Phần chênh là $(1;\ 0)$.

![Hình 2. Mũi tên (1; 2) gồm hai phần: mũi tên đã gấp đôi (0; 2), và mũi tên nhỏ (1; 0) mà máy thêm vào.](figs/02-vi.svg)

Lấy phần chênh cũng là việc của một tấm biển. Cỗ máy chỉ biết gấp đôi có tấm biển $2I$, với số $2$ ở mọi ô trên đường chéo chính và số $0$ ở các ô khác. Trừ từng ô một, ta được

$$S=A-2I=\begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad S\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}y\\0\end{pmatrix}.$$

Mỗi lần dùng $S$, ta gọi là một **lần cân**. Mũi tên trên giá cân lên chẳng được gì, vì máy chỉ gấp đôi chứ không làm gì thêm: $S(1;\ 0)=(0;\ 0)$. Mũi tên trong giỏ thì có, phần còn lại là $(1;\ 0)$. Mà đó chính là một mũi tên trên giá! Alice bèn cân thêm lần nữa, và lần này không còn gì. Đến bây giờ mũi tên mới thật sự mất. Trong cả chương, chữ "mất" chỉ có một nghĩa ấy: đã thành vector 0.

$$(0;\ 1)\ \xrightarrow{\ S\ }\ (1;\ 0)\ \xrightarrow{\ S\ }\ (0;\ 0)$$

![Hình 3. Mỗi lần cân, mũi tên (0; 1) rơi xuống một bậc. Sau lần thứ nhất, đó là một mũi tên trên giá. Sau lần thứ hai thì mất.](figs/03-vi.svg)

Mũi tên trong giỏ không phải là vector riêng, nhưng chỉ đứng cao hơn một vector riêng đúng một bậc.

Cả chương này xoay quanh ý ấy, và sách gọi tên như sau. Cho cỗ máy $T$ và con số $\lambda$. ($\lambda$ là chữ Hy Lạp, đọc là lam-đa, người ta quen dùng để gọi con số kéo giãn.) Vector $v\neq0$ là một **vector riêng suy rộng** của $T$ ứng với $\lambda$ nếu bớt phần kéo giãn $\lambda$ đi đủ số lần thì $v$ mất hẳn:

$$(T-\lambda I)^k v=0\quad\text{với một số nguyên }k\geq1.$$

Nếu $k=1$ đã đủ thì đó là vector riêng theo nghĩa cũ. Với $(0;\ 1)$ phải cần $k=2$. Bây giờ hãy nhìn mũi tên cuối cùng, ngay trước khi thành vector 0. Cân thêm một lần nữa là mất, vậy đó là vector riêng. Bởi thế cách này không sinh ra con số $\lambda$ nào mới. Máy có vector riêng suy rộng ứng với $\lambda$ thì $\lambda$ vốn đã là trị riêng từ trước.

::: {.verse}
**Chiếc giỏ cạnh lò**

| Mũi tên trong giỏ xoay nghiêng,
| Gấp đôi bớt sạch, còn riêng chút này.
| Đặt lên trên giá, vừa ngay,
| Cân thêm lần nữa, trong tay chẳng còn.
| Thẻ treo chữ MẤT con con,
| Phải cân hai lượt mới tròn chữ KHÔNG.
:::

## Phải cân bao nhiêu lần?

Buổi chiều, người ta khiêng lên một cỗ máy ba mặt số.

$$\begin{pmatrix}2&1&0\\0&2&1\\0&0&2\end{pmatrix}\qquad\text{bớt phần gấp đôi:}\quad(x;\ y;\ z)\mapsto(y;\ z;\ 0)$$

Bây giờ mỗi lần cân đẩy các số sang trái một chỗ. Số đứng đầu rơi ra ngoài, bên phải có số $0$ thế vào. Vậy $(5;\ 7;\ 4)$ thành $(7;\ 4;\ 0)$, rồi $(4;\ 0;\ 0)$, rồi $(0;\ 0;\ 0)$. Ông Edmund không thả tất cả vào chung một giỏ nữa. Ông ghi lên từng mũi tên phải cân mấy lần thì mất.

| Mất sau | Những mũi tên | Mấy số tự do |
|---:|---|---:|
| 1 lần cân | $(x;\ 0;\ 0)$ | 1 |
| 2 lần cân | $(x;\ y;\ 0)$ | 2 |
| 3 lần cân | $(x;\ y;\ z)$ | 3 |

Ở Hình 3, mỗi bậc đỡ nguyên một mũi tên. Bức tranh sau dùng cầu thang theo cách khác: một mũi tên trải ra cả cầu thang, số thứ nhất ở bậc thấp nhất, số thứ hai ở bậc giữa, số thứ ba ở bậc trên cùng.

![Hình 4. Một mũi tên, (5; 7; 4), mỗi bậc một con số. Mỗi lần cân, mọi số xuống một bậc, còn số ở bậc thấp nhất rơi ra ngoài. Sau ba lần cân, mũi tên đã mất.](figs/04-vi.svg)

Mỗi hàng của bảng chứa cả hàng phía trên, vì thứ đã mất sau một lần cân thì sau hai lần dĩ nhiên cũng mất. Các vector bị máy đưa về vector 0 họp thành hạt nhân của máy (A1, Chương 6). Vậy bảng này cho ta hạt nhân của $S$, $S^2$ và $S^3$, và chúng lớn dần.

Có phải cân mãi không, lỡ có mũi tên đến lần thứ một trăm mới chịu mất? Oliver đã xắn tay áo. Alice thì tìm được lý do để về nhà. Giả sử có một lần cân không thêm được gì: mọi mũi tên mất sau ba lần vốn đã mất sau hai lần. Lấy một mũi tên mất sau bốn lần. Cân một lần. Phần còn lại sẽ mất sau ba lần nữa, nên theo giả sử, chỉ cần hai lần nữa. Vậy chính mũi tên ấy đã mất sau ba lần. Lần thứ năm cũng không thêm được gì, theo cùng lý lẽ, và các lần sau cũng vậy. Vậy hạt nhân lớn dần một lúc rồi dừng hẳn.

Mỗi lần lớn lên phải thêm ít nhất một số tự do, mà không gian $n$ chiều chỉ có $n$ số. Vậy muộn nhất là sau $n$ lần cân, mọi chuyện đã rõ.

## Mũi tên không chịu mất

Có khi việc cân dừng sớm hơn nhiều. Tấm biển thứ ba trong ngày là

$$B=\begin{pmatrix}3&1&0\\0&3&0\\1&1&2\end{pmatrix},\qquad B-3I=\begin{pmatrix}0&1&0\\0&0&0\\1&1&-1\end{pmatrix}.$$

Lần này hai bạn bớt đi phần kéo giãn gấp ba. Từ $(x;\ y;\ z)$ còn lại $(y;\ 0;\ x+y-z)$. Kết quả là vector 0 khi $y=0$ và $z=x$. Đó là một đường thẳng, đường của $(1;\ 0;\ 1)$. Cho kết quả vào cân lần nữa thì được $(0;\ 0;\ z-x)$. Muốn mất thì chỉ cần $z=x$, và đó là cả một mặt phẳng. Lần cân thứ ba chỉ đổi dấu, thành $(0;\ 0;\ x-z)$. Điều kiện vẫn là $z=x$, không có mũi tên nào mất thêm.

![Hình 5. Số chiều đã mất sau mỗi lần cân. Với tấm biển có ba số 2, con số lớn dần đến 3. Với tấm biển B và số 3, dãy số dừng ở 2.](figs/05-vi.svg)

Vậy có những mũi tên không bao giờ mất. $(0;\ 0;\ 1)$ thành $(0;\ 0;\ -1)$, rồi lại thành $(0;\ 0;\ 1)$, cứ thế đổi dấu qua lại. Cũng chẳng lạ: máy $B$ không gấp ba mà chỉ gấp đôi mũi tên này. Mũi tên thuộc về một con số khác.

Cứ cân theo số $\lambda$ thì những gì sớm muộn sẽ mất họp thành **không gian riêng suy rộng** của $\lambda$, ký hiệu $G_\lambda$. Với tấm biển $B$, không gian $G_3$ là mặt phẳng $z=x$. Các vector riêng ứng với $3$ chỉ chiếm một đường thẳng trong đó.

Máy không bao giờ đưa ta ra khỏi không gian này. Lấy trong $G_3$ một mũi tên $v$ sẽ mất sau hai lần cân. Khi đó $Bv$ là tổng của $3v$ và phần còn lại $(B-3I)v$. Ta cân cả hai phần hai lần. Hai lần cân đưa $v$ về vector 0, nên đưa $3v$ về ba lần vector 0, tức cũng là vector 0. Phần còn lại thì đã được cân một lần rồi. Cân thêm một lần là thành vector 0, và lần thứ hai vẫn là vector 0. Vậy $Bv$ cũng mất sau hai lần cân, nên vẫn nằm trong $G_3$. Ở Xưởng Tối, một phần không gian mà máy không bao giờ rời khỏi được gọi là một căn phòng. Sách gọi là **không gian con bất biến**.

## Mười nhịp mà không cần máy

Ông Edmund cần biết sau mười nhịp của cỗ máy đầu tiên, mũi tên $(0;\ 1)$ ở đâu. Ông định cho máy chạy. Alice đặt lên bàn hai mũi tên, $v=(0;\ 1)$ lấy trong giỏ và $u=(1;\ 0)$ lấy trên giá. Sau một nhịp, $v$ thành $2v+u$, còn $u$ thành $2u$. Tức là mỗi nhịp mọi thứ gấp đôi, và mỗi $v$ còn thả thêm ra một $u$.

| Số nhịp | Bao nhiêu $v$ | Bao nhiêu $u$ | Mũi tên |
|---:|---:|---:|---|
| 1 | 2 | 1 | $(1;\ 2)$ |
| 2 | 4 | $2\cdot1+2=4$ | $(4;\ 4)$ |
| 3 | 8 | $2\cdot4+4=12$ | $(12;\ 8)$ |
| 4 | 16 | $2\cdot12+8=32$ | $(32;\ 16)$ |
| $m$ | $2^m$ | $m\cdot2^{m-1}$ | $(m\cdot2^{m-1};\ 2^m)$ |

Hàng cuối tự nối dài mãi. Nếu $m\cdot2^{m-1}$ đúng ở một nhịp thì nhịp sau cho $2\cdot m\cdot2^{m-1}+2^m=(m+1)\cdot2^m$, đúng là quy tắc ấy viết cho $m+1$. Với mười nhịp, ta được $(5120;\ 1024)$ mà chỉ tốn một dòng bút.

Chia cả hai số cho $2^m$, ta thấy hướng của mũi tên là hướng của $(\frac m2;\ 1)$: sau mười nhịp là $(5;\ 1)$, sau một trăm nhịp là $(50;\ 1)$. Mũi tên không bao giờ lên được giá, vì số thứ hai không bao giờ bằng $0$. Dù vậy, hướng ấy vẫn ngả dần về phía giá, mỗi nhịp thêm một chút, chút sau ít hơn chút trước.

![Hình 6. Hướng của mũi tên sau 0; 1; 2; 4 và 10 nhịp. Năm mũi tên được vẽ dài bằng nhau. Chúng ngày càng sát đường xanh của (1; 0).](figs/06-vi.svg)

Alice gỡ tấm thẻ khỏi chiếc giỏ. Đến tối, tấm thẻ lại treo ở chỗ cũ, nhưng đã có thêm hai chữ: CHƯA MẤT HẲN.

## Con đường đã đi

![Hình 7. Con đường đã đi.](figs/07-vi.svg)

Cỗ máy đầu tiên chỉ có một con số. Nhưng tấm biển $B$ có tới hai con số, $3$ và $2$, mỗi số một căn phòng. Ông Edmund đã kẹp sẵn tấm biển tiếp theo dưới nách, còn sau lưng ông là người đưa thư với một gói hàng chẳng đề gửi riêng cho ai. Nếu máy có hai căn phòng, biết đặt ở đâu một mũi tên không nằm trong phòng nào?

## Bí mật toán học

> **Vector riêng suy rộng.** Cho $T:V\to V$ tuyến tính và $\dim V=n$. Vector $v\neq0$ là vector riêng suy rộng của $T$ ứng với $\lambda$ nếu $(T-\lambda I)^kv=0$ với một số $k\geq1$. Khi $k=1$, đó là vector riêng.
>
> **Hạt nhân lớn dần rồi dừng.** $\ker(T-\lambda I)\subseteq\ker(T-\lambda I)^2\subseteq\cdots$. Nếu hai hạt nhân liên tiếp bằng nhau thì mọi hạt nhân phía sau cũng bằng chúng. Muộn nhất là ở lũy thừa $n$.
>
> **Không gian riêng suy rộng.** $G_\lambda=\ker(T-\lambda I)^n$, gồm mọi vector riêng suy rộng ứng với $\lambda$ và vector 0. $T$ đưa $G_\lambda$ vào chính nó.
>
> **Không có con số mới.** $G_\lambda$ chứa nhiều hơn vector 0 khi và chỉ khi $\lambda$ là trị riêng của $T$.

Dấu $\subseteq$ nghĩa là mọi thứ nằm trong không gian bên trái đều nằm trong không gian bên phải. Lũy thừa $(T-\lambda I)^k$ nghĩa là dùng cỗ máy "$T$ bớt phần kéo giãn" $k$ lần liên tiếp. Tất cả những điều này đúng trên mọi trường, chẳng hạn trường các phân số, hay khi ta tính với các số dư trong phép chia cho $5$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bớt phần kéo giãn, $T-\lambda I$ | Cân lọ mứt khi đầy và khi rỗng | Thấy được máy còn làm gì ngoài việc kéo giãn |
| Vector riêng suy rộng | Mũi tên đứng cao hơn cái giá vài bậc | Mô tả cỗ máy có quá ít vector riêng |
| Hạt nhân lớn dần rồi dừng | Mỗi lần cân thêm mũi tên mới, đến khi không thêm được nữa | Biết lúc nào được dừng tay, muộn nhất là sau $n$ lần |
| Không gian riêng suy rộng $G_\lambda$ | Căn phòng mà máy không rời khỏi | Làm việc trong đó như thể máy chỉ có một con số |

## Thử nghĩ xem

1. Tấm biển là $\begin{pmatrix}2&0\\0&2\end{pmatrix}$. Số $2$ đứng ở đó hai lần, y như tấm biển đầu tiên của truyện. Bây giờ trong giỏ có gì?
2. Tấm biển có các hàng $5\ 1\ 0$, $0\ 5\ 0$ và $0\ 0\ 1$. Với số $5$, không gian riêng và không gian riêng suy rộng có số chiều là bao nhiêu?
3. Cỗ máy có tấm biển $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ kéo giãn $1$ lần, tức là chẳng kéo giãn gì. Sau mười nhịp, mũi tên $(0;\ 1)$ ở đâu?

::: {.answers}
**Lời giải.**

1. Không có gì. Mũi tên nào máy cũng chỉ gấp đôi, nên tất cả đều nằm trên giá. Một con số đứng hai lần chưa buộc mũi tên nào phải vào giỏ.
2. Bớt số $5$ đi. Từ $(x;\ y;\ z)$ còn lại $(y;\ 0;\ -4z)$. Kết quả là vector 0 khi $y=z=0$, tức một đường thẳng. Lần cân thứ hai cho $(0;\ 0;\ 16z)$. Muốn mất thì $z=0$, tức một mặt phẳng. Lần thứ ba không thêm gì. Vậy không gian riêng có số chiều $1$, không gian riêng suy rộng có số chiều $2$.
3. Mỗi nhịp, $v=(0;\ 1)$ vẫn y nguyên và thả ra thêm một $u=(1;\ 0)$. Sau mười nhịp, mũi tên ở $(10;\ 1)$.
:::

## Ghi chú lịch sử

**Thời gian bước ra khỏi hàm sin.** Năm 1766, Joseph-Louis Lagrange có một phương pháp chung cho các dao động nhỏ. Tốc độ của các dao động được tính từ các nghiệm của một phương trình. Đi cùng phương pháp ấy là một niềm tin: dao động chỉ giữ được nhỏ khi các nghiệm này đều khác nhau, vì nếu có nghiệm kép thì chính thời gian $t$ sẽ bước ra đứng trước hàm sin. Năm 1870, Antoine Yvon-Villarceau phản đối và đưa ra ví dụ. Một vật tròn xoay treo tại một điểm trên trục của mình có hai nghiệm bằng nhau, vậy mà vẫn đung đưa rất hiền. Năm 1871, Camille Jordan dùng phương pháp của riêng mình để chỉ ra hệ nào tách được thành từng phương trình riêng, hệ nào không. Trong quy tắc tính cho ông Edmund, số nhịp $m$ cũng bước ra đứng trước lũy thừa. Điều đó xảy ra với tấm biển đầu tiên, còn với tấm biển chỉ biết gấp đôi thì không.

*Nguồn: Frédéric Brechenmacher, "Algebraic generality vs arithmetic generality in the controversy between C. Jordan and L. Kronecker (1874)", arXiv 0712.2566.*
