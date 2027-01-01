---
title: Hai lần cũng như một
form: 2
quote: "Sàn gọn gàng là sàn mà đồ đạc đang ở chỗ khác."
by: "Thông báo bên bức tường Xưởng Tối"
---

Cửa chống cháy không đóng được nếu có cái ghế chắn ngang. Vì thế mỗi tối, khoảng sàn trước cửa phải trống, và chẳng tối nào trống sẵn cả. Ai đó đặt tạm cái xô xuống một lát, một lát kéo dài thêm một lát, rồi một năm sau người ta đi vòng qua cái xô như thể nó được xây cùng lúc với căn phòng.

Bởi vậy gian phòng bên cạnh có một chiếc máy dọn. Trên bức tường dài treo một ngọn đèn, và mỗi chỗ trên sàn có hai con số. Số thứ nhất cho biết chỗ ấy cách đèn bao nhiêu bước dọc theo tường, tính sang phải. Số thứ hai cho biết chỗ ấy cách tường bao nhiêu bước. Khắp sàn đặt những đường ray, tất cả đều chạy chéo theo $(2;\ 1)$: cứ ra xa tường một bước thì sang phải hai bước. Khi bà Dunmirra kéo cần gạt, một thanh chắn đẩy mỗi món đồ lùi dọc theo đường ray của món ấy cho đến khi chạm tường. Tới đó thì được đứng yên.

Alice vẫn giữ mẩu giấy gấp đôi từ bữa trưa, mẩu giấy giữ lại một con số và bỏ con số kia. Cô nhìn những đường ray, và bắt đầu ngờ ngợ.

## Cái ghế đi về đâu?

Có cái ghế đứng ở chỗ $(3;\ 2)$, tức là cách tường 2 bước. Cứ lùi về phía tường một bước, đường ray lại đưa ghế sang trái 2 bước. Vậy phần bị đẩy mất là $2\cdot(2;\ 1)=(4;\ 2)$, và ghế về tới $(-1;\ 0)$. Món đồ đứng ở $(x;\ y)$ thì cách tường $y$ bước, nên quy tắc cho mọi chỗ như sau. (Phía sau tường thì $y$ là số âm, và quy tắc vẫn đúng.)

$$(x;\ y)-y\,(2;\ 1)=(x-2y;\ 0)$$

| Món đồ | Đang ở | Phần đẩy mất | Về tới |
|---|---|---|---|
| Cái xô | $(4;\ 1)$ | $(2;\ 1)$ | $(2;\ 0)$ |
| Cái ghế | $(3;\ 2)$ | $(4;\ 2)$ | $(-1;\ 0)$ |
| Cây chổi | $(0;\ 1)$ | $(2;\ 1)$ | $(-2;\ 0)$ |
| Mèo Euclid | $(5;\ 0)$ | $(0;\ 0)$ | $(5;\ 0)$ |

Euclid đã ngồi sát tường từ trước. Máy thấy con mèo chẳng có gì phải sửa.

![Hình 1. Mỗi món đồ trượt theo một đường ray về tới tường. Con mèo thì đã ở đó sẵn.](figs/01-vi.svg)

Bây giờ thì Alice chắc chắn. Coi bức tường là một hành lang, đường ray qua chân đèn là một hành lang khác. Tổng của hai đường này là tổng trực tiếp, nên mỗi chỗ có đúng một mẩu giấy. Mẩu giấy của cái ghế ghi "−1 và 2", vì $(3;\ 2)=-1\cdot(1;\ 0)+2\cdot(2;\ 1)$. Máy giữ con số thứ nhất và bỏ con số thứ hai. Đó chính là mẩu giấy gấp đôi của cô, làm bằng sắt. Các mẩu giấy cộng được và kéo giãn được theo từng con số, nên máy dọn là một ánh xạ tuyến tính. Người ta gọi đó là phép chiếu lên bức tường dọc theo đường ray.

## Kéo thêm lần nữa cho chắc

Oliver được kéo cần gạt. Xô, ghế và chổi trượt vào tường. Tính cậu cẩn thận nên cậu kéo lần nữa, và không có gì nhúc nhích. Cậu kéo thêm mười lần. Vẫn không có gì nhúc nhích. Cậu có thể biết trước điều này không?

Món đồ đã ở sát tường thì có số thứ hai bằng 0, nên phần bị đẩy mất là $0\cdot(2;\ 1)$. Lần kéo thứ hai chẳng còn việc gì để làm. Gọi cái máy là $P$. Cho máy chạy hai lần thì viết là $P^2$, vậy $P^2=P$. Tấm biển cũng nói thế. (Tấm biển là thứ mà sách giáo khoa gọi là ma trận, còn các thanh là các vector của một cơ sở.) Các cột của tấm biển là những chỗ mà $(1;\ 0)$ và $(0;\ 1)$ về tới (A1, Chương 3), ở đây là $(1;\ 0)$ và $(-2;\ 0)$:

$$P=\begin{bmatrix}1&-2\\0&0\end{bmatrix},\qquad \begin{bmatrix}1&-2\\0&0\end{bmatrix}\begin{bmatrix}1&-2\\0&0\end{bmatrix}=\begin{bmatrix}1&-2\\0&0\end{bmatrix}$$

Toán tử thỏa mãn $P^2=P$ được gọi là **phép chiếu**. (Toán tử là ánh xạ tuyến tính từ một không gian vào chính không gian ấy.) Định nghĩa này nghe lạ tai. Trong đó không có bức tường, cũng không có đường ray. Liệu có những cái máy khác hẳn, mà lần thứ hai cũng chẳng làm gì không?

Giả sử có người đưa cho ta một cái máy $P$ như thế, không kèm bản vẽ. Bức tường của máy nằm ở đâu? Phải là tập hợp những chỗ mà đồ đạc về tới, tức là ảnh của $P$. Còn đường ray? Với món đồ $\mathbf v$, phần bị đẩy mất là $\mathbf v-P\mathbf v$. Hãy cho phần này chạy qua máy:

$$P(\mathbf v-P\mathbf v)=P\mathbf v-P^2\mathbf v=\mathbf 0$$

Phần bị đẩy mất về thẳng ngọn đèn. Vậy phần ấy nằm trong hạt nhân, tập hợp mọi vector mà $P$ đưa về $\mathbf 0$. Có thể thử với cái ghế: $(4;\ 2)$ về tới $(4-4;\ 0)$. Như thế mỗi $\mathbf v$ là tổng của $P\mathbf v$ trong ảnh và $\mathbf v-P\mathbf v$ trong hạt nhân. Còn cách tách nào khác không? Hãy nghĩ đến một vector nằm trong cả hai. Vector ấy đã về tới nơi, nên $P$ để yên. Vector ấy lại nằm trong hạt nhân, nên $P$ đưa về $\mathbf 0$. Vậy ngay từ đầu vector ấy đã là $\mathbf 0$, và ta có tổng trực tiếp:

$$V=\operatorname{im}P\oplus\ker P$$

Thế là không có cái máy nào khác hẳn cả. Toán tử nào lần thứ hai không làm gì nữa thì cũng có một bức tường là ảnh, có những đường ray là hạt nhân, và chính là máy dọn của hai thứ ấy.

![Hình 2. Cái ghế tách thành hai phần: phần nằm ở tường được máy giữ lại, phần nằm dọc đường ray bị đẩy mất.](figs/02-vi.svg)

## Phần bị đẩy mất

Bên cần gạt có một cô thợ cầm sổ, ghi lại từng cú đẩy: xô $(2;\ 1)$, ghế $(4;\ 2)$. Có cuốn sổ thì trả được mọi thứ về đúng chỗ cũ. Mà cũng chẳng cần đến sổ, bà Dunmirra bảo. Sáng nào chẳng có người bày lại y như cũ.

Cuốn sổ cũng là một cái máy, biến $\mathbf v$ thành $\mathbf v-P\mathbf v$, tức là máy $I-P$, trong đó $I$ là cái máy để yên mọi thứ. Đây cũng là một phép chiếu, chỉ có hai vai đổi cho nhau: máy này đẩy đồ lên đường ray qua chân đèn, dọc theo hướng của tường. Một dòng là thấy:

$$(I-P)^2=I-2P+P^2=I-P$$

Dọc theo tường, $P$ kéo giãn với hệ số 1. Dọc theo đường ray, $P$ kéo giãn với hệ số 0. Vì thế nếu đo bằng hai thanh $(1;\ 0)$ và $(2;\ 1)$ thì tấm biển của máy đơn giản hết mức. Mọi cái khó của $P$ nằm cả ở việc chọn hai đường thẳng ấy.

![Hình 3. Cùng một cái máy, đo bằng hai bộ thanh. Ở bên phải, một thanh nằm dọc theo tường, một thanh nằm dọc theo đường ray.](figs/03-vi.svg)

## Một bức tường, bốn hướng

Chỉ biết bức tường thì chưa biết món đồ sẽ về tới đâu, vì đường ray có thể đặt theo hướng khác. Chẳng hạn có một cái rương ở $(2;\ 2)$, ta đẩy rương vào cùng bức tường ấy bốn lần:

| Đường ray theo | Phần đẩy mất | Rương về tới |
|---|---|---:|
| $(0;\ 1)$ | $(0;\ 2)$ | $(2;\ 0)$ |
| $(2;\ 1)$ | $(4;\ 2)$ | $(-2;\ 0)$ |
| $(1;\ 1)$ | $(2;\ 2)$ | $(0;\ 0)$ |
| $(-1;\ 1)$ | $(-2;\ 2)$ | $(4;\ 0)$ |

![Hình 4. Một bức tường, một cái rương, bốn hướng đường ray và bốn chỗ ở chân tường.](figs/04-vi.svg)

Chỉ có đường ray chạy song song với tường là vô dụng, vì món đồ sẽ trượt mãi mà không bao giờ chạm tường. Mọi đường thẳng khác qua chân đèn đều dùng được. Một đường như thế gọi là **không gian con bù** của bức tường: hai đường hợp lại tới được cả mặt sàn, và chỉ có chung ngọn đèn. Nói "phần của cái rương nằm ở tường" thì chưa có nghĩa gì, chừng nào chưa nói rõ dùng không gian con bù nào.

Có phải không gian con $U$ nào cũng có không gian con bù? Trong không gian hữu hạn chiều thì dựng một không gian con bù rất dễ. Chọn các thanh cho $U$, rồi thêm thanh cho tới khi với tới được cả không gian. Những thanh thêm vào sinh ra một không gian con bù. Nếu cả không gian có cỡ $n$ và $U$ có cỡ $m$ thì đã thêm $n-m$ thanh, và theo phép đếm ở truyện 4.1, mọi không gian con bù của $U$ đều có cỡ ấy. Trong không gian không có cơ sở hữu hạn, ta cần đến bổ đề Zorn, công cụ của Chương 1, và nhờ đó vẫn có không gian con bù.

## Cây chổi ra xa hơn trước

Oliver tìm được một lỗi, hay ít ra cậu tưởng thế. Trước khi đẩy, cây chổi cách đèn 1 bước. Đẩy xong, chổi nằm ở $(-2;\ 0)$, cách đèn 2 bước. Dọn rồi thì đáng lẽ phải gần hơn chứ?

::: {.verse}
**Cây chổi gọn gàng**

| Chổi còn cách ngọn đèn vàng
| Vừa tròn một bước. Máy đang đẩy về.
| Bây giờ dựa vách, gọn ghê,
| Xa đèn hai bước, chẳng hề vướng chân.
| Đẩy thêm một lượt, mười lần,
| Chổi nằm nguyên đó, ai cần dọn thêm?
:::

Cái máy đưa đồ đạc về tường, và chẳng ai bảo như thế là lại gần đèn. Nếu đường ray gần như chạy dọc theo tường thì đường về sẽ rất dài. Với đường ray theo $(10;\ 1)$, cây chổi sẽ về tới $(-10;\ 0)$. Bạn đã gặp chuyện này rồi, ở chính cái bóng của mình lúc chiều muộn.

Có một hướng thì khác. Nếu đường ray vuông góc với tường, $(x;\ y)$ sẽ về tới $(x;\ 0)$. Trước đó bình phương khoảng cách tới đèn là $x^2+y^2$, bây giờ là $x^2$. Con số này không bao giờ tăng. Đó là **phép chiếu trực giao**, phép chiếu đã giúp ta tìm điểm gần nhất ở A1, Chương 10.

![Hình 5. Cây chổi trên hai loại đường ray. Đường ray chéo đưa chổi ra cách đèn 2 bước, đường ray vuông góc đưa chổi về đúng chân đèn.](figs/05-vi.svg)

Nhìn tấm biển cũng đọc ra được góc vuông. Với đường ray theo $(0;\ 1)$, tấm biển là $\begin{bmatrix}1&0\\0&0\end{bmatrix}$, và soi gương qua đường chéo chính thì tấm biển không đổi. Tấm biển của $P$ thì đổi, vì một bên là $-2$, bên kia là 0. Cách thử này dùng được cho mọi phép chiếu trên $\mathbb R^n$: phép chiếu đẩy vuông góc với ảnh của mình khi và chỉ khi $P^{\mathsf T}=P$.

Đây là một nửa của lý do. Tích vô hướng $\mathbf u\cdot\mathbf w$ là hàng $\mathbf u^{\mathsf T}$ nhân với cột $\mathbf w$. Mà soi gương một tích thì thứ tự đảo lại, nên $(P\mathbf u)^{\mathsf T}=\mathbf u^{\mathsf T}P^{\mathsf T}$. Vậy $P$ được phép sang phía bên kia dấu nhân, miễn là soi gương trên đường đi:

$$(P\mathbf u)\cdot\mathbf w=\mathbf u^{\mathsf T}P^{\mathsf T}\mathbf w=\mathbf u\cdot(P^{\mathsf T}\mathbf w)$$

Nếu $P^{\mathsf T}=P$ thì đây là $\mathbf u\cdot(P\mathbf w)$. Bây giờ lấy $\mathbf u$ trong ảnh và $\mathbf w$ trong hạt nhân. Thứ nằm trong ảnh thì đã về tới nơi, nên $P\mathbf u=\mathbf u$. Còn $P\mathbf w=\mathbf 0$. Vậy $\mathbf u\cdot\mathbf w=(P\mathbf u)\cdot\mathbf w=\mathbf u\cdot(P\mathbf w)=0$, và đó là góc vuông. Nửa còn lại được chứng minh trong sách giáo khoa.

Khi đường ray vuông góc với tường thì trong $\mathbb R^n$ cũng không mũi tên nào dài thêm. Hai phần $P\mathbf v$ và $\mathbf v-P\mathbf v$ lúc ấy là hai cạnh góc vuông của một tam giác vuông, còn $\mathbf v$ là cạnh huyền.

## Ba cái máy chia nhau công việc

Trong giếng thang có ba đường dốc cũng có ba cái máy như vậy. Máy nào cũng đọc được mẩu giấy ba con số. $P_1$ giữ đoạn đường dọc đường dốc thứ nhất và bỏ hết phần còn lại, $P_2$ giữ đoạn dọc đường thứ hai, $P_3$ giữ đoạn dọc đường thứ ba.

| Chỗ | $P_1$ giữ | $P_2$ giữ | $P_3$ giữ |
|---|---|---|---|
| $(2;\ 3;\ 5)$ | $(-1;\ 0;\ 0)$ | $(-2;\ -2;\ 0)$ | $(5;\ 5;\ 5)$ |
| $(4;\ 2;\ 1)$ | $(2;\ 0;\ 0)$ | $(1;\ 1;\ 0)$ | $(1;\ 1;\ 1)$ |
| $(0;\ 1;\ 0)$ | $(-1;\ 0;\ 0)$ | $(1;\ 1;\ 0)$ | $(0;\ 0;\ 0)$ |

Cộng cả một hàng lại thì được đúng chỗ ban đầu. Vậy $P_1+P_2+P_3=I$. Còn nếu đưa cho $P_2$ thứ mà $P_1$ đã giữ, $P_2$ chẳng tìm thấy gì trên đường dốc của mình, nên $P_2P_1$ đưa mọi thứ về $\mathbf 0$. Hai máy khác nhau nào cũng thế.

Từ hai quy tắc này cũng trở lại được tổng trực tiếp. Giả sử có ba cái máy tuân theo chúng. Theo quy tắc thứ nhất, mỗi chỗ là tổng của ba phần, mỗi máy cho một phần. Liệu có cách tách thứ hai $\mathbf v=\mathbf v_1+\mathbf v_2+\mathbf v_3$ cùng kiểu ấy không? Hãy cho tổng này chạy qua $P_1$. Theo quy tắc thứ hai, $\mathbf v_2$ và $\mathbf v_3$ về $\mathbf 0$. Còn $\mathbf v_1$ ở yên, vì $\mathbf v_1=P_1\mathbf v_1+P_2\mathbf v_1+P_3\mathbf v_1$ mà hai số hạng sau bằng $\mathbf 0$. Vậy $P_1\mathbf v=\mathbf v_1$. Phần thứ nhất là bắt buộc, và hai phần kia cũng thế.

![Hình 6. Ba phép chiếu tách chỗ (2; 3; 5) ra. Cộng ba phần lại thì được đúng chỗ ấy.](figs/06-vi.svg)

Việc này có ích gì? Ai chỉ cần một phần của vector thì cho một máy chạy là đủ, không phải tìm cả mẩu giấy trước.

## Con đường đã đi

![Hình 7. Từ quy tắc P² = P đến bức tường, đường ray và cả một họ máy.](figs/07-vi.svg)

Tối hôm ấy cửa chống cháy đóng được ngay lần đầu, và ai cũng thấy thiếu cái xô. Alice nhìn dọc bức tường, nơi đồ đạc đứng thành hàng, không nhúc nhích. Hiếm có cái máy nào để đồ đạc yên như thế. Phần lớn máy móc cứ mỗi nhịp lại xê dịch mọi thứ. Nhưng có thể có một căn phòng, trong đó đồ đạc bị xê dịch hết nhịp này đến nhịp khác mà vẫn không bao giờ lọt ra ngoài không? Nếu có, ta đóng được cửa phòng ấy ngay trong lúc máy chạy.

## Bí mật toán học

> Cho $V$ là một không gian vector.
>
> Ánh xạ tuyến tính $P\colon V\to V$ là một **phép chiếu** (còn gọi là toán tử **lũy đẳng**) nếu $P^2=P$.
>
> Nếu $V=U\oplus W$, ánh xạ đưa $\mathbf u+\mathbf w$ tới $\mathbf u$, với $\mathbf u\in U$ và $\mathbf w\in W$, là phép chiếu lên $U$ dọc theo $W$. Ảnh của phép chiếu này là $U$, hạt nhân là $W$. Ngược lại, phép chiếu nào cũng có dạng ấy: $V=\operatorname{im}P\oplus\ker P$, và mỗi vector tách thành $\mathbf v=P\mathbf v+(\mathbf v-P\mathbf v)$.
>
> $I-P$ là phép chiếu lên $\ker P$ dọc theo $\operatorname{im}P$.
>
> Không gian con $W$ thỏa mãn $V=U\oplus W$ gọi là **không gian con bù** của $U$. Mọi không gian con đều có không gian con bù. Nếu $V$ hữu hạn chiều thì mỗi không gian con bù có số chiều $\dim V-\dim U$.
>
> **Trường hợp vuông góc:** phép chiếu $P$ trên $\mathbb R^n$ là phép chiếu trực giao lên ảnh của nó khi và chỉ khi $P^{\mathsf T}=P$. Khi ấy không vector nào dài thêm.
>
> **Một họ phép chiếu:** nếu $V=V_1\oplus\dots\oplus V_k$ và $P_j$ lấy ra phần nằm trong $V_j$, thì $P_1+\dots+P_k=I$, và $P_iP_j=0$ khi $i\ne j$. Ngược lại, nếu các ánh xạ tuyến tính $P_1,\dots,P_k$ từ $V$ vào $V$ tuân theo hai quy tắc ấy thì mỗi ánh xạ là một phép chiếu, và $V=\operatorname{im}P_1\oplus\dots\oplus\operatorname{im}P_k$.

$\operatorname{im}P$ là ảnh, gồm mọi vector về tới được. $\ker P$ là hạt nhân, gồm mọi vector bị đưa về $\mathbf 0$. $I$ là toán tử không làm thay đổi gì. $P^{\mathsf T}$ là tấm biển soi gương qua đường chéo chính. Trong đẳng thức $P_iP_j=0$, số 0 là toán tử đưa mọi thứ về $\mathbf 0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phép chiếu | Kéo cần gạt lần thứ hai, không gì nhúc nhích | Lấy ra một phần của vector |
| Ảnh và hạt nhân | Bức tường và đường ray | Biết hết về một phép chiếu |
| $I-P$ | Cuốn sổ ghi các cú đẩy | Lấy ra phần còn lại |
| Không gian con bù | Mọi hướng đường ray, trừ hướng của tường | Bổ sung một phần cho đủ cả không gian |
| Góc vuông | Đường ray vuông góc thì không món đồ nào ra xa đèn hơn | Tìm chỗ gần nhất |
| Họ phép chiếu | Ba cái máy, mỗi đường dốc một cái | Cắt không gian thành các phần rồi ghép lại |

## Thử nghĩ xem

1. Đường ray chạy theo $(-1;\ 1)$ vào cùng bức tường ấy. Cây chổi ở $(0;\ 1)$ về tới đâu? Hãy viết tấm biển. Máy này có đẩy vuông góc không?
2. Trên một đường thẳng, máy chỉ có thể kéo giãn theo một số $p$. Những máy nào là phép chiếu?
3. Một tấm biển có hai hàng $\frac13\ \frac13$ và $\frac23\ \frac23$. Hãy kiểm tra rằng đó là một phép chiếu. Bức tường và đường ray của máy nằm ở đâu? Máy có làm $(1;\ 1)$ dài thêm không?

::: {.answers}
**Lời giải.** 1. Chổi cách tường 1 bước, nên $(0;\ 1)-(-1;\ 1)=(1;\ 0)$. Tổng quát, $(x;\ y)$ về tới $(x+y;\ 0)$, và tấm biển có hai hàng $1\ 1$ và $0\ 0$. Tấm biển này khác với hình soi gương của mình, nên cú đẩy không vuông góc. 2. Quy tắc là $p\cdot p=p$, nên $p=0$ hoặc $p=1$: máy đưa mọi thứ về đèn, và máy không làm gì cả. 3. Tính bình phương thì được lại từng con số cũ, chẳng hạn $\frac13\cdot\frac13+\frac13\cdot\frac23=\frac13$. Vector $(x;\ y)$ về tới $\frac{x+y}{3}\,(1;\ 2)$. Vậy bức tường là đường thẳng theo $(1;\ 2)$. Hạt nhân gồm các vector có $x+y=0$, nên đường ray chạy theo $(1;\ -1)$. Còn $(1;\ 1)$ về tới $\left(\frac23;\ \frac43\right)$. Bình phương độ dài trước là 2, bây giờ là $\frac49+\frac{16}9=\frac{20}9$. Vector đã dài thêm.
:::

## Ghi chú lịch sử

**Một từ cho việc làm hai lần cũng như một.** Từ "idempotent" (lũy đẳng) là của Benjamin Peirce. Năm 1870 ông đọc công trình về đại số kết hợp tuyến tính trước Viện Hàn lâm Khoa học Quốc gia ở Washington rồi cho in thạch bản. Trong đó ông viết rằng thứ gì mà bình phương hay lũy thừa cao hơn vẫn cho lại chính nó thì có thể gọi là lũy đẳng. Sau khi ông mất, con trai ông là C. S. Peirce cho in lại công trình ấy vào năm 1881.

*Nguồn: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (I)", MacTutor, Đại học St Andrews.*

**Một từ tiếng Đức không chịu dịch.** Năm 1932 M. H. Stone viết một cuốn sách về các phép biến đổi tuyến tính trong không gian Hilbert, loại không gian đo được góc và có thể vô hạn chiều. Trường phái Hilbert gọi toán tử như trong truyện này là "Einzeltransformation". Stone thấy từ ấy không có cách dịch sang tiếng Anh nào vừa hay vừa sát, nên ông dùng chữ "projection" cho cả ảnh lẫn toán tử.

*Nguồn: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (P)", MacTutor, Đại học St Andrews.*
