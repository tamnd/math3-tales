---
title: Hai cánh cửa trên gác mái
form: 2
quote: "Gói hàng của quý khách đã được giao tới hành lang. Rất tiếc là quý khách lại ở sau một cánh cửa."
by: "Bưu điện Xưởng Tối, trả lời thư khiếu nại số 31"
---

Gói hàng chẳng đề gửi riêng cho ai được đặt xuống hành lang, vì còn biết đặt vào đâu nữa? Hành lang chạy dọc phía sau gác mái và có hai cánh cửa. Một cánh treo số $2$ bằng đồng, cánh kia treo số $3$. Người đưa thư là người có nguyên tắc. Gói nào thuộc về phòng sau cửa thì ông mang đến tận cửa. Gói nào không thuộc cửa nào, ông đặt xuống sàn, đánh một dấu chéo vào sổ và coi như đã giao.

Bây giờ thì gần như không còn lối đi. Ông Edmund đã viết ba mươi mốt lá thư khiếu nại gửi bưu điện, mà thư trả lời nào cũng được đóng thành gói, nên cũng nằm luôn ở đó. Làm sao dọn được một hành lang mà hầu như chẳng gói nào thuộc về cửa nào?

![Hình 1. Hành lang. Hai gói đầu đã tìm được cửa của mình, còn những gói kia nằm ngay nơi bưu điện đã giao.](figs/01-vi.svg)

## Sau mỗi cánh cửa có gì

Hai cánh cửa ấy thuộc về một cỗ máy ba mặt số. Tấm biển của máy là

$$P=\begin{pmatrix}1&1&1\\-1&3&1\\0&0&3\end{pmatrix}.$$

Mỗi gói hàng là một cú đẩy vào máy, nên ghi ba con số. Sau cửa $2$ là những gì sẽ mất nếu ta cứ bớt phần gấp đôi đi hết lần này đến lần khác. Sau cửa $3$ cũng thế, nhưng bớt phần gấp ba. Đó là hai không gian riêng suy rộng của truyện 6.1, $G_2$ và $G_3$. Muốn biết chúng rộng bao nhiêu thì phải cân:

$$P-2I=\begin{pmatrix}-1&1&1\\-1&1&1\\0&0&1\end{pmatrix},\qquad(P-2I)^2=\begin{pmatrix}0&0&1\\0&0&1\\0&0&1\end{pmatrix}.$$

Sau lần cân thứ nhất, $(x;\ y;\ z)$ thành $(y-x+z;\ y-x+z;\ z)$. Kết quả là vector 0 khi $z=0$ và $x=y$, tức là trên đường của $(1;\ 1;\ 0)$. Sau lần thứ hai còn lại $(z;\ z;\ z)$, và chỉ cần $z=0$ là mất. Vậy $G_2$ là cả một mặt phẳng, gồm mọi cú đẩy có số thứ ba bằng $0$. Cân thêm lần thứ ba cũng chẳng đổi gì, vì $(z;\ z;\ z)$ vẫn là $(z;\ z;\ z)$.

Sau cửa $3$ thì ít hơn. $P-3I$ biến $(x;\ y;\ z)$ thành $(-2x+y+z;\ -x+z;\ 0)$. Muốn được vector 0 thì phải có $z=x$, rồi $y=x$. Đó là đường của $(1;\ 1;\ 1)$.

![Hình 2. Căn phòng sau cửa 2, nhìn từ trên xuống: mọi cú đẩy có số thứ ba bằng 0. Đường xanh giữ nguyên hướng. Mũi tên (0; 1; 0) cần hai lần cân: lần đầu rơi xuống đường xanh, lần sau thì mất.](figs/02-vi.svg)

| Gói hàng | Số thứ ba bằng 0? | Ba số bằng nhau? | Người đưa thư đặt ở |
|---|---|---|---|
| $(1;\ 1;\ 0)$ | phải | không | cửa 2 |
| $(2;\ 2;\ 2)$ | không | phải | cửa 3 |
| $(1;\ 2;\ 1)$ | không | không | dưới sàn |
| $(4;\ 7;\ 3)$ | không | không | dưới sàn |

Gói hàng mà không nghĩ đến hai cánh cửa thì gần như chắc chắn hàng sẽ nằm dưới sàn.

## Oliver đi tìm cánh cửa thứ ba

Oliver có lời giải thích. Sau mỗi cửa, cậu chỉ đếm những mũi tên giữ nguyên hướng, và được hai đường, đường của $(1;\ 1;\ 0)$ và đường của $(1;\ 1;\ 1)$. Hai đường thì sinh ra nhiều nhất là một mặt phẳng. Không gian có ba chiều, vậy thiếu một đường, vậy phải có cánh cửa thứ ba. Cậu gõ dọc bức tường cho đến khi nghe tiếng rỗng, và quả thật sau lớp giấy dán có một cánh cửa. Cửa ấy mở vào tủ đựng chổi.

Hướng thứ ba vẫn nằm sau cửa $2$ từ đầu đến giờ. Đó là $(0;\ 1;\ 0)$. Mũi tên này không giữ nguyên hướng nên Oliver không đếm. Nhưng chỉ cần thêm một lần cân nữa là cũng mất. Nếu đếm tất cả những gì sớm muộn sẽ mất, hai căn phòng có $2+1=3$ chiều, và chẳng thiếu gì cả.

Hành lang thì vẫn chưa dọn được, vì $(1;\ 2;\ 1)$ vẫn không thuộc về cửa nào. Alice ngồi xuống cạnh gói hàng và ngắm sợi dây buộc. Người đưa thư chỉ được giao gói nguyên vẹn. Nhưng ai bảo gói hàng thì phải nguyên vẹn mãi?

$$(1;\ 2;\ 1)=(0;\ 1;\ 0)+(1;\ 1;\ 1)$$

Phần đầu vào cửa $2$, phần sau vào cửa $3$. Gói nào dưới sàn cũng làm được như vậy. Phần dành cho cửa $3$ phải có ba số bằng nhau, và phải bằng số thứ ba của gói hàng, vì ở chỗ ấy phần kia là số $0$. Vậy không còn cách chọn nào khác:

$$(x;\ y;\ z)=\underbrace{(x-z;\ y-z;\ 0)}_{\text{cửa }2}+\underbrace{(z;\ z;\ z)}_{\text{cửa }3}$$

![Hình 3. Ba gói hàng và hai phần của mỗi gói. Phần cho cửa 2 có số cuối bằng 0, phần cho cửa 3 có ba số bằng nhau.](figs/03-vi.svg)

Khi mỗi vector của không gian $V$ là tổng của một vector lấy ở mỗi phòng, và chỉ có một cách viết như thế, ta nói $V$ là **tổng trực tiếp** của các căn phòng, và viết $V=G_2\oplus G_3$. (Chương 1 của quyển A2 dùng dấu này lần đầu.) Cách làm này gọi là **phân tích thành các không gian riêng suy rộng**: gộp các căn phòng $G_\lambda$ của mọi trị riêng lại thì vừa đầy không gian, không gì bị đếm hai lần.

::: {.verse}
**Khiếu nại số 32**

| Gói nằm chắn lối người ta,
| Cửa Hai thì chật, cửa Ba thì cao.
| Người đưa thư chép: "Đã giao",
| Rồi đi, để lối ra vào chật căng.
|
| Kéo đưa một nhát, dây văng,
| Hai phần hai cửa, phăng phăng bê vào.
| Bốn giờ, sàn sạch làm sao,
| Riêng mèo đen ngủ, ai nào dám khiêng.
:::

## Con dao làm từ chính tấm biển

Có phải chỉ là gặp may? Trong ví dụ này, nhìn các con số là thấy ngay cách cắt. Alice muốn biết chính cỗ máy có tự cắt được không. Cô xem lại lần cân thứ hai. Gói hàng còn lại $(z;\ z;\ z)$, đúng là phần dành cho cửa $3$! Vậy bình phương $(P-2I)^2$ là một con dao. Con dao ấy bỏ đi phần của cửa $2$ và giữ nguyên phần kia.

Phần kia được giữ nguyên vẹn thì đúng là nhờ may. $P$ gấp ba phần ấy, nên $P-2I$ nhân phần ấy với $3-2=1$. Nếu trên cửa là số $7$ thì sẽ là $7-2=5$, và bình phương cho ra $25$ lần phần ấy. Khi đó ta chia cho $25$.

Còn vì sao lúc nào cũng cắt được thì phải nhờ một phép tính nhỏ với các đa thức, những công thức như $t^2-4t+4$. Chương 5 của quyển A2 đã thả cỗ máy vào chỗ chữ $t$ của chúng. Hãy chia $(t-2)^2=t^2-4t+4$ cho $t-3$. Thương là $t-1$, vì $(t-1)(t-3)=t^2-4t+3$, và số dư là $1$:

$$(t-2)^2-(t-1)(t-3)=1.$$

Thay $t$ bằng tấm biển $P$ thì số $1$ thành tấm biển $I$, tấm biển không làm thay đổi gì. Vậy với mỗi cú đẩy $v$ ta có

$$v=(P-2I)^2v\;-\;(P-I)(P-3I)v.$$

**Đa thức đặc trưng** của $P$ là $\chi=(t-2)^2(t-3)$, và theo định lý Cayley và Hamilton (Chương 5), thả $P$ vào đó thì được tấm biển toàn số 0. ($\chi$ là chữ Hy Lạp, đọc là "khi".) Lấy phần thứ nhất, $(P-2I)^2v$, đem cân một lần theo số $3$. Thế là $v$ đã đi qua đủ mọi nhân tử của $\chi$, nên kết quả là vector 0, và phần thứ nhất ở sau cửa $3$. Lấy phần thứ hai đem cân hai lần theo số $2$. Lần này $v$ cũng đi qua đủ mọi nhân tử của $\chi$, nên phần thứ hai ở sau cửa $2$.

Còn vì sao chỉ có một cách cắt? Giả sử có một cú đẩy khác vector 0 nằm sau cả hai cửa. Hãy cân theo số $2$ cho đến ngay trước khi mất. Thứ còn trong tay lúc ấy bị máy gấp đôi, mà vẫn ở sau cửa $3$, vì máy không bao giờ ra khỏi căn phòng này. Nhưng $P-3I$ chỉ biến một cú đẩy bị gấp đôi thành cú đẩy ngược lại, nên cân theo số $3$ thì cú đẩy ấy không bao giờ mất, trái với việc đang ở sau cửa $3$. Vậy ngoài vector 0 ra, không có cú đẩy nào như thế. Bây giờ giả sử có hai cách cắt cùng một gói, $a+b$ và $a'+b'$, với $a$, $a'$ cho cửa $2$ và $b$, $b'$ cho cửa $3$. Khi đó $a-a'=b'-b$ nằm sau cả hai cửa, nên bằng vector 0. Vậy hai cách cắt là một.

Khi có nhiều cửa hơn, phép tính cho kết quả $1$ sẽ dài hơn. Hễ các đa thức không có nhân tử chung thì phép tính ấy luôn có. Chương 5 đã chứng minh điều đó, ở đây ta tin lời chương ấy.

## Cửa cho biết gì về máy

Alice bèn chọn những mũi tên hợp với các căn phòng: $(1;\ 1;\ 0)$ và $(0;\ 1;\ 0)$ lấy sau cửa $2$, $(1;\ 1;\ 1)$ lấy sau cửa $3$. Máy biến mũi tên thứ nhất thành $2(1;\ 1;\ 0)$, mũi tên thứ hai thành $(1;\ 3;\ 0)=(1;\ 1;\ 0)+2(0;\ 1;\ 0)$, mũi tên thứ ba thành $3(1;\ 1;\ 1)$. Ghi những điều đó vào các cột, tấm biển trông như sau:

![Hình 4. Cỗ máy của tấm biển P, viết theo các mũi tên của từng phòng. Mỗi phòng có khối riêng, và ngoài các khối chỉ có số 0.](figs/04-vi.svg)

Khối thứ nhất chỉ nói về cửa $2$, khối thứ hai chỉ nói về cửa $3$. Từ tấm biển như thế, ta đọc ra ba điều đúng với mọi cỗ máy có đa thức đặc trưng tách được thành những nhân tử như $(t-2)$.

| Câu hỏi | Tìm câu trả lời ở đâu | Ở đây, với 2 và với 3 |
|---|---|---|
| Căn phòng $G_\lambda$ có mấy chiều? | $\lambda$ xuất hiện mấy lần trong $\chi=(t-2)^2(t-3)$ | 2 và 1 |
| Các mũi tên giữ nguyên hướng trong đó họp thành mấy chiều? | hạt nhân thứ nhất, tức không gian riêng $E_\lambda$ | 1 và 1 |
| Sau mấy lần cân thì cả phòng mất hết? | số mũ trong đa thức ngắn nhất $m$ | 2 và 1 |

Hàng thứ nhất suy ra từ các khối. Căn phòng hai chiều có khối hai hàng và chỉ một con số $\lambda$, nên góp vào hai nhân tử $(t-\lambda)$. Phòng nào cũng thế, có bao nhiêu chiều thì góp bấy nhiêu nhân tử, và $\chi$ là tích của tất cả. Hai hàng đầu gộp lại cho biết khi nào thì Oliver đúng. Nếu trong phòng nào mọi hướng cũng được giữ nguyên, tức là $G_\lambda=E_\lambda$ với mọi $\lambda$, thì riêng các vector riêng đã đủ sinh ra không gian, và máy **chéo hóa được**. Ở đây thì không, vì cửa $2$. Đa thức ngắn nhất cho ra tấm biển toàn số 0 gọi là đa thức tối tiểu (Chương 5). Đa thức ấy phải đưa mọi thứ trong từng phòng về vector 0. Trong phòng $2$ thì nhân tử $t-3$ không giúp được gì, vì như đã thấy, ngoài vector 0 ra, $P-3I$ không đưa cú đẩy nào ở đó về vector 0. Vậy nhân tử $t-2$ phải làm một mình, và phòng cần mấy lần cân thì nhân tử ấy phải có mặt bấy nhiêu lần trong $m$. Đó là hàng thứ ba. Ở đây $m=(t-2)^2(t-3)$, dài đúng bằng $\chi$.

![Hình 5. Sau mỗi lần cân, mỗi phòng đã mất mấy chiều. Đường dừng ở độ cao nào thì phòng có bấy nhiêu chiều, và dừng từ lần cân thứ mấy thì đó là số mũ trong m.](figs/05-vi.svg)

Có một ngôi nhà không cửa. Phép quay một phần tư vòng $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ có đa thức đặc trưng $t^2+1$, và không số thực nào làm đa thức ấy bằng $0$. Ai chỉ biết các số thực thì đứng giữa một hành lang toàn giấy dán tường. Có số phức thì hiện ra hai cánh cửa, $i$ và $-i$, sau mỗi cửa là một đường thẳng. Trên các số phức, đa thức nào cũng tách được, nên ở đó các căn phòng luôn lấp đầy không gian.

## Mười nhịp, xếp riêng từng phòng

Sau mỗi cửa, mọi việc đều đơn giản. Mười nhịp cho gói $(1;\ 2;\ 1)$:

- Sau cửa $3$: $(1;\ 1;\ 1)$ chỉ gấp ba, mười lần. Mỗi chỗ được $3^{10}=59\,049$.
- Sau cửa $2$: mỗi nhịp $(0;\ 1;\ 0)$ gấp đôi và thả thêm ra một $(1;\ 1;\ 0)$. Đó là quy tắc của truyện 6.1, nên có $2^{10}=1024$ mũi tên loại đầu và $10\cdot2^9=5120$ mũi tên loại sau. Cộng lại được $(5120;\ 6144;\ 0)$.

Tất cả là $(64\,169;\ 65\,193;\ 59\,049)$.

![Hình 6. Hai phần của gói (1; 2; 1) qua mười nhịp, chỉ vẽ số thứ nhất. Mỗi vạch trên trục đứng gấp mười lần vạch dưới. Ở nhịp 0, con số màu xanh bằng 0, mà trên trục như thế không có chỗ cho số 0.](figs/06-vi.svg)

Bốn giờ chiều, gói hàng cuối cùng đã nằm sau hai cánh cửa. Người đưa thư đi lên, thấy sàn nhà sạch bóng thì không biết đặt thư vào đâu. Chỉ còn chú mèo Euclid nằm giữa hai cánh cửa, đen, tròn và ngủ say. Không ai nói được chú thuộc về phòng nào, và cũng không ai dám cắt dây.

## Con đường đã đi

![Hình 7. Con đường đã đi.](figs/07-vi.svg)

Sau cửa $2$, nếu bớt phần gấp đôi đi, có một cỗ máy chỉ làm mỗi một việc là thả mọi thứ rơi dần cho đến khi mất hẳn. Những cỗ máy như thế có thể khác nhau nhiều, dù lớn bằng nhau. Ông Edmund có hẳn một cuốn danh mục về chúng. Với bốn bậc thang thì có bao nhiêu kiểu, và làm sao phân biệt khi kiểu nào đặt lên cân cũng nặng như nhau?

## Bí mật toán học

> **Tổng trực tiếp.** $V=U\oplus W$ nghĩa là: mỗi $v\in V$ viết được thành $v=u+w$ với $u\in U$ và $w\in W$, và chỉ có một cách viết.
>
> **Phân tích thành các không gian riêng suy rộng.** Cho $V$ hữu hạn chiều và $\chi_T=(t-\lambda_1)^{a_1}\cdots(t-\lambda_k)^{a_k}$ với $\lambda_1,\ldots,\lambda_k$ khác nhau trong trường $F$. Khi đó $V=G_{\lambda_1}\oplus\cdots\oplus G_{\lambda_k}$. $T$ đưa mỗi $G_{\lambda_i}$ vào chính nó, và $\dim G_{\lambda_i}=a_i$.
>
> **Hai hệ quả.** $T$ chéo hóa được khi và chỉ khi $G_{\lambda_i}=E_{\lambda_i}$ với mọi $i$. Số mũ của $t-\lambda_i$ trong $m_T$ là số lần cân mà sau đó hạt nhân của $T-\lambda_iI$ thôi lớn lên.
>
> **Điều kiện.** $\chi_T$ phải tách được thành các nhân tử $t-\lambda$ trên $F$. Trên các số phức thì lúc nào cũng tách được.

Ký hiệu $v\in V$ nghĩa là $v$ nằm trong $V$. $\dim$ là số chiều, $\chi_T$ là đa thức đặc trưng và $m_T$ là đa thức tối tiểu của $T$. $E_\lambda$ gồm các vector riêng ứng với $\lambda$ và vector 0. Số $a_i$ gọi là bội đại số của $\lambda_i$, còn $\dim E_{\lambda_i}$ là bội hình học.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổng trực tiếp của các căn phòng | Cắt dây ra, phần nào cũng có cửa | Xem xét một cỗ máy lớn theo từng phòng |
| Các đa thức có tổng bằng 1 | Con dao làm từ chính tấm biển | Lúc nào cũng cắt được, không cần gặp số đẹp |
| Số chiều của $G_\lambda$ là bội trong $\chi$ | Nhân tử xuất hiện mấy lần, phòng có bấy nhiêu chỗ | Biết phòng rộng bao nhiêu trước khi cân |
| $G_\lambda=E_\lambda$ với mọi $\lambda$ | Không còn mũi tên nào trong giỏ | Nhận ra cỗ máy chéo hóa được |

## Thử nghĩ xem

1. Tấm biển có các hàng $1\ 1\ 0$, $0\ 1\ 0$ và $0\ 0\ 4$. Máy có những căn phòng nào, và cắt cú đẩy $(1;\ 1;\ 1)$ thế nào?
2. Tấm biển có các hàng $2\ 0\ 1$, $0\ 2\ 1$ và $0\ 0\ 3$. Đa thức đặc trưng là $(t-2)^2(t-3)$, y như trong truyện. Máy này có chéo hóa được không?
3. Một cỗ máy năm mặt số có các không gian riêng suy rộng với số chiều $2$ và $1$, ngoài ra không còn trị riêng nào trong trường đang dùng. Bạn rút ra điều gì?

::: {.answers}
**Lời giải.**

1. Với số $1$: từ $(x;\ y;\ z)$ còn lại $(y;\ 0;\ 3z)$, rồi $(0;\ 0;\ 9z)$. Vậy $G_1$ là mặt phẳng $z=0$. Với số $4$: $G_4$ là đường của $(0;\ 0;\ 1)$. Cách cắt là $(1;\ 1;\ 1)=(1;\ 1;\ 0)+(0;\ 0;\ 1)$.
2. Được. Bớt phần gấp đôi đi, từ $(x;\ y;\ z)$ còn $(z;\ z;\ z)$, và kết quả là vector 0 khi $z=0$. Vậy ngay lần cân đầu đã có cả một mặt phẳng gồm những mũi tên giữ nguyên hướng, và $G_2=E_2$. Sau cửa $3$ là đường của $(1;\ 1;\ 1)$. Cộng lại là đủ cả không gian.
3. $2+1=3$, ít hơn $5$. Vậy đa thức đặc trưng không tách hết được trên trường này. Còn thừa một nhân tử bậc $2$ không có nghiệm, như ở phép quay một phần tư vòng.
:::

## Ghi chú lịch sử

**Biết đề gì lên cửa.** Con số trên cửa gọi là trị riêng, tiếng Anh là "eigenvalue", nhưng trước đây con số này từng mang rất nhiều tên khác. Năm 1958, Paul Halmos viết trong một cuốn giáo trình rằng gần như mọi cách ghép các tính từ "proper", "latent", "characteristic", "eigen", "secular" với các danh từ "root", "number", "value" đều đã có người dùng, còn ông thì viết "proper value". Lạ nhất là chữ "secular", nghĩa là kéo dài qua nhiều thời đại. Chữ ấy đến từ thiên văn: Laplace và Lagrange gặp loại phương trình này khi hỏi xem về lâu về dài hệ Mặt Trời sẽ ra sao. Bưu điện Xưởng Tối hẳn phải làm mười lăm tấm bảng tên cho mỗi cánh cửa.

*Nguồn: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (E)", MacTutor, Đại học St Andrews, có trích P. R. Halmos, "Finite Dimensional Vector Spaces" (1958), trang 102.*
