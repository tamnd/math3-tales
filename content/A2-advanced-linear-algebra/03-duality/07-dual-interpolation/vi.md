---
title: Ba người gác
form: 2
quote: "Xin sơn cho bức tường dài. Tôi đã nhìn thấy nó ở ba chỗ và có cảm giác là mình quen nó rồi."
by: "Phiếu đặt hàng, kho sơn"
---

"Năm," giáo sư Abel gọi to trong bóng tối, "và một con dơi."

Ông đứng dưới ngọn đèn thứ ba. Alice đứng dưới ngọn đèn đầu tiên, Oliver dưới ngọn thứ hai. Mép trên của bức tường dài là một đường cong, và bác thợ lò muốn sơn tường từ ngọn đèn đầu tiên đến ngọn thứ ba. Nhưng đèn trong hầm đã tắt gần hết. Chỉ còn ba ngọn này sáng, mỗi ngọn rọi sáng một dải rộng bằng bàn tay. Thế là từ chỗ đèn của mình, mỗi người gọi to xem tường ở đó cao mấy chiếc thang. Bác ghi số viết *1, 2, 5, dơi*.

Rồi bác điền phiếu đặt sơn. Bác không xin thêm ngọn đèn thứ tư, cũng không đợi đèn sáng lại. Làm sao bác biết phần tường chìm trong bóng tối rộng chừng nào?

## Lời hứa của người thợ xây

Dọc theo tường, ta đếm từng đoạn mười bước. Các ngọn đèn treo ở $x=0$, $x=1$ và $x=2$. Sau ngọn đèn thứ ba, bức tường còn kéo tiếp, nhưng chỗ ấy đã là kho than, mà tường kho than thì chẳng ai sơn. Chiều cao $p(x)$ thì đếm bằng thang. Vậy ta biết $p(0)=1$, $p(1)=2$, $p(2)=5$.

![Hình 1. Ba ngọn đèn, ba dải sáng, ba chiều cao. Còn lại là bóng tối.](figs/01-vi.svg)

Oliver không ưng tờ phiếu. Cậu bảo giữa hai ngọn đèn, bức tường muốn làm gì chẳng được. Ở đó có thể có mấy cái tháp, hoặc một lỗ thủng.

Cậu nói đúng, nếu chưa ai hứa điều gì. Nhưng trong cuốn sổ của bác ghi số có kẹp bản vẽ cũ, và người thợ xây đã ghi trên đó rằng mép tường là một đường cong bậc không quá 2. Nghĩa là $p(x)=ax^2+bx+c$ với ba số cố định. Những đường cong như thế cộng được với nhau và nhân lên được, nên chúng làm thành một không gian vector, có số chiều là 3. Lời hứa ấy làm mọi chuyện khác hẳn. Ta không còn phải hỏi "Bức tường làm gì trong bóng tối?" mà chỉ cần hỏi "Ba số ấy là những số nào?"

![Hình 2. Nhiều đường cong đi qua ba chiều cao. Chỉ một đường có bậc không quá 2, là đường vẽ đậm.](figs/02-vi.svg)

## Mỗi ngọn đèn lấy đi cái gì

Mỗi ngọn đèn là một đồng hồ đo. Nó nhận một đường cong và cho ra một con số, là chiều cao ở chỗ của nó, và nó công bằng với tổng và bội. Ta hãy xem ba ngọn đèn còn để ngỏ những gì. Muốn vậy, ta nhìn các đường cong có chiều cao 0 ngay dưới đèn, tức là những gì đèn không thấy được.

| Các đèn chỉ 0 | Những đường cong còn lại | Số chiều |
|---|---|---:|
| không đèn nào | $ax^2+bx+c$ | 3 |
| $x=0$ | $ax^2+bx$ | 2 |
| $x=0$ và $x=1$ | $a\,x(x-1)$ | 1 |
| cả ba | chỉ có $0$ | 0 |

Mỗi ngọn đèn lấy đi một chiều. Một đồng hồ không bị đóng đinh ở số 0 cũng chẳng lấy được nhiều hơn, vì mỗi lần đo chỉ ra một con số. Vậy những đường cong mà một đồng hồ như thế chỉ 0 luôn làm thành một không gian con kém cả không gian đúng một chiều. Người ta gọi đó là **siêu phẳng**. Với ngọn đèn ở $x=0$, đó là hàng thứ hai, $ax^2+bx$. Một đồng hồ chỉ gấp đôi thì vẫn có cùng siêu phẳng ấy. Ở hàng thứ ba, $x(x-1)$ cao 2 dưới ngọn đèn thứ ba, nên ở đó $a$ phải bằng 0, và không còn gì nữa.

Bây giờ giả sử hai đường cong đúng như lời hứa có cùng ba chiều cao. Hiệu của chúng làm cả ba ngọn đèn chỉ 0, vậy hiệu ấy bằng 0. Do đó có nhiều nhất một đường cong như thế. Nhưng có thật là có một đường không? Và làm sao tìm ra nó mà khỏi phải mò?

## Mỗi người gác một đường cong

Trong câu chuyện thứ hai của chương này, mỗi thanh nối có một đồng hồ riêng, chỉ nhìn thấy thanh ấy. Ở đây đồng hồ đã có sẵn, đó là ba ngọn đèn. Ta đi tìm những thanh nối thuộc về chúng, mà trong không gian này mỗi thanh nối là một đường cong. Đường cong của Alice phải cao 1 dưới đèn của cô và cao 0 dưới hai đèn kia. Một tích bằng 0 tại 1 và tại 2 thì viết ra được ngay, $(x-1)(x-2)$. Tại 0 nó bằng 2, nên ta chia đôi. Hai đường còn lại cũng làm như vậy:

$$l_0=\frac{(x-1)(x-2)}{2},\qquad l_1=x(2-x),\qquad l_2=\frac{x(x-1)}{2}$$

![Hình 3. Mỗi người gác có một đường cong riêng. Nó bằng 1 dưới đèn của người ấy và bằng 0 dưới hai đèn kia.](figs/03-vi.svg)

Không đường nào trong ba đường là tổ hợp của hai đường kia, vì dưới đèn của mình thì nó bằng 1, mà ở đó hai đường kia đều bằng 0. Vậy đây là ba đường cong độc lập trong một không gian có số chiều 3, tức là một cơ sở. Ba ngọn đèn là cơ sở đối ngẫu của nó. Người ta gọi đó là **cơ sở Lagrange**. Có nó rồi, ta không cần mò mẫm với bức tường nữa. Mỗi người gác nhân đường cong của mình với chiều cao mình nhìn thấy, rồi cộng ba đường lại:

$$p=1\cdot l_0+2\cdot l_1+5\cdot l_2=x^2+1$$

Dưới đèn của Alice chỉ có đường cong của Alice được tính, vì hai đường kia ở đó bằng 0. Hai đèn còn lại cũng vậy, nên tổng có đúng ba chiều cao. Nhân ra thì các số hạng chứa $x$ triệt tiêu, còn lại $x^2+1$. Tại 0, 1, 2 nó cao 1, 2, 5.

![Hình 4. Ba đường cong đã nhân lên và tổng của chúng, vẽ đậm: mép của bức tường.](figs/04-vi.svg)

Bao nhiêu ngọn đèn cũng làm được như thế. Qua $n+1$ chiều cao ở những chỗ khác nhau có đúng một đường cong bậc không quá $n$, trên mọi trường.

Giáo sư tìm được ngọn đèn thứ tư ở $x=3$, trong kho than, và muốn thắp lên để đọc luôn chiều cao ở đó. Chẳng cần, vì bản vẽ kéo đến tận chỗ ấy, và mép tường vẫn là đường cong này. Đến 3 thì ba đường cong của ba người gác cao bao nhiêu? Cứ thay số vào: $l_0(3)=1$, $l_1(3)=-3$, $l_2(3)=3$. Vậy với mọi đường cong đúng như lời hứa,

$$p(3)=1\cdot p(0)-3\cdot p(1)+3\cdot p(2),$$

và với bức tường này thì được $1-6+15=10$. Ngọn đèn thứ tư là một tổ hợp của ba ngọn đầu. Nó không lấy đi chiều nào, vì không còn chiều nào để lấy.

::: {.verse}
**Những người gác đèn**

| Đèn tôi soi một khoảng tường,
| Cao lên đến mấy, tôi thường gọi to.
| Khoảng đen ở giữa, đừng lo,
| Ba người góp lại đủ cho một hình.
|
| Mỗi người một nét phân minh,
| Dưới đèn tôi gác, nét mình vươn cao,
| Sang đèn người khác thế nào?
| Cúi đầu chạm đất, xin chào rồi đi.
:::

## Bao nhiêu sơn?

Diện tích bức tường là một con số ứng với mỗi đường cong, và cộng đường cong thì diện tích cũng cộng. Vậy diện tích cũng là một đồng hồ đo. Với không gian các đường cong đã hứa, ba ngọn đèn là một cơ sở của mọi đồng hồ. Thế nên diện tích *phải* là một tổ hợp của ba chiều cao, với những phần cố định dùng được cho mọi bức tường loại này. Các phần ấy còn gọi là **trọng số**.

Phần của mỗi người là bao nhiêu? "Chia đều," Oliver nói. Tường dài 2 đoạn, có ba người gác, nên mỗi người được $\frac23$. Thành ra $\frac23(1+2+5)=\frac{16}{3}$.

Nhưng ta đã biết cách tìm các phần trong một tổ hợp. Cứ đem đồng hồ ấy đọc từng thanh nối. Ở đây, điều đó có nghĩa là phần của mỗi người gác bằng diện tích dưới đường cong của chính người ấy. Đường của Oliver như một quả đồi trùm suốt hai đoạn. Hai đường kia có nửa quãng đường chìm dưới mặt sàn, và phần chìm ấy mang dấu trừ. Các diện tích là $\frac13$, $\frac43$ và $\frac13$:

$$\int_0^2p(x)\,dx=\frac{p(0)+4\,p(1)+p(2)}{3}$$

| Người gác | Chiều cao | Chia đều | Diện tích dưới đường cong riêng |
|---|---:|---:|---:|
| Alice, $x=0$ | 1 | $\frac23$ | $\frac13$ |
| Oliver, $x=1$ | 2 | $\frac23$ | $\frac43$ |
| giáo sư, $x=2$ | 5 | $\frac23$ | $\frac13$ |
| cả bức tường | | $\frac{16}{3}$ | $\frac{14}{3}$ |

Diện tích dưới $x^2+1$ từ 0 đến 2 là $\frac83+2=\frac{14}{3}$. Vậy nếu chia đều thì đã mua thừa sơn. Người gác ở giữa được tính gấp bốn lần mỗi người ở hai đầu. Công thức này gọi là **quy tắc Simpson**.

## Một món quà có giới hạn

Ba chiều cao ở ba chỗ khác nhau xác định một đường cong bậc 2. Với bậc 3 thì ba là chưa đủ. Đường cong $c(x)=x(x-1)(x-2)$ bằng 0 dưới cả ba ngọn đèn, nên người gác không bao giờ thấy nó. Nhưng hãy nhìn diện tích. Từ 0 đến 1 nó thành một gò $\frac14$, từ 1 đến 2 thành một hố $\frac14$. Cộng lại là 0, và quy tắc cũng nói đúng như vậy. Mỗi đường cong bậc 3 là một bội của $c$ cộng với một đường cong bậc không quá 2. Quy tắc đúng với cả hai phần, nên đúng với tổng. Ba chiều cao không còn xác định được đường cong, nhưng vẫn cho đúng diện tích.

![Hình 5. Đường cong x(x − 1)(x − 2) bằng 0 dưới mỗi ngọn đèn. Gò và hố của nó lớn bằng nhau.](figs/05-vi.svg)

Đến bậc 4 thì hết. Với $x^4$, quy tắc cho $\frac{0+4+16}{3}=\frac{20}{3}$, còn diện tích thật là $\frac{32}{5}$.

## Thêm đèn nhé?

Vậy thì treo thêm đèn, vẫn trên đoạn từ 0 đến 2. Các phần được tính như trước: mỗi ngọn đèn có một đường cong riêng, nay bậc cao hơn, và diện tích dưới đường ấy là phần của ngọn đèn. Từ 4 đến 8 đèn cách đều, mọi chuyện êm đẹp. Với 9 đèn thì một vài phần mang dấu âm. Giữa các ngọn đèn, những đường cong này lượn lên lượn xuống, và với ngọn thứ ba thì phần chìm dưới sàn lớn hơn phần nhô lên. Người gác ở đó thấy tường càng cao thì sơn đặt lại càng ít.

![Hình 6. Chín ngọn đèn cách đều từ 0 đến 2 và phần của từng ngọn. Ba phần trong số đó mang dấu trừ.](figs/06-vi.svg)

Công thức vẫn đúng tuyệt đối với đường cong bậc không quá 8. Nhưng với 21 đèn, chiều cao của một người gác đã bị nhân với khoảng 166, của một người khác với khoảng $-180$, trong khi chia đều thì mỗi người chưa được 0,1. Một người như thế chỉ cần đọc sai một đốt ngón tay là tờ phiếu sai cả một bức tường nhà. Vì vậy với tường dài, người ta lấy quy tắc nhỏ rồi dùng cho từng đoạn. Với $x^4$, chia đôi bức tường rồi tính từng nửa thì được $\frac{77}{12}$, và sai số chỉ còn một phần mười sáu.


## Con đường đã đi

![Hình 7. Từ ba chiều cao trong bóng tối đến tờ phiếu đặt sơn.](figs/07-vi.svg)

Bác ghi số viết $\frac{14}{3}$ vào phiếu. Một thùng sơn đủ cho một chiếc thang nhân mười bước. Kho gửi đến năm thùng, kèm một lá thư. Thư viết rằng sơn thì lúc nào cũng có, nhưng con dơi thì xin vui lòng đợi.

::: {.verse}
**Người đứng giữa**

| Hai đầu, mỗi bạn một phần,
| Riêng người đứng giữa bốn lần góp công.
| Chia ba tất cả là xong,
| Sơn mua vừa đủ, khỏi mong, khỏi thừa.
:::

Vậy là chương này đã có đủ đồng hồ, và có một xưởng thực hành để bạn tự tay vặn chúng. Bạn có chỉnh được một đồng hồ sao cho nó chỉ 1 với thanh nối này và chỉ 0 với thanh kia không?

## Bí mật toán học

> **Siêu phẳng.** Không gian con $H$ của $V$ có đối chiều 1 khi và chỉ khi nó là hạt nhân của một phiếm hàm $\varphi\ne0$. Hai phiếm hàm khác 0 có cùng hạt nhân khi và chỉ khi phiếm hàm này là bội của phiếm hàm kia.
>
> **Các điều kiện.** Cho $\dim V=n$, và $r$ là số phiếm hàm độc lập nhiều nhất có thể chọn được trong $\varphi_1,\dots,\varphi_m$. Khi đó các $v$ thỏa mãn $\varphi_1(v)=\dots=\varphi_m(v)=0$ làm thành một không gian con có số chiều $n-r$.
>
> **Nội suy.** Cho $t_0,\dots,t_n$ là các phần tử khác nhau của trường $F$. Trong không gian các đa thức bậc không quá $n$, $l_i(x)=\prod_{k\ne i}\frac{x-t_k}{t_i-t_k}$ làm thành một cơ sở, và các giá trị tại $t_0,\dots,t_n$ là cơ sở đối ngẫu của nó. Vậy $p=\sum_i p(t_i)\,l_i$ với mọi $p$ như thế.
>
> **Mọi phiếm hàm.** Mỗi phiếm hàm $\Lambda$ trên không gian này là $\Lambda(p)=\sum_i\Lambda(l_i)\,p(t_i)$. Với diện tích và ba chỗ cách đều, đó là quy tắc Simpson, và quy tắc này đúng cả với bậc 3.

Dấu $\prod$ đối với phép nhân cũng như $\sum$ đối với phép cộng. Ở đây ta nhân mỗi chỗ một thừa số, trừ chỗ thứ $i$. Tại $t_i$ mọi thừa số đều bằng 1, còn ở mỗi chỗ khác có một thừa số bằng 0. $\Lambda$ là chữ Hy Lạp viết hoa, đọc là "lam-đa".

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Một đồng hồ, một chiều | Các đèn để lại 3, 2, 1, 0 | Đếm xem cần bao nhiêu điều kiện |
| Cơ sở Lagrange | Mỗi người gác có đường cong riêng | Tìm đường cong từ vài giá trị |
| Ngọn đèn thứ tư | Giáo sư đi một chuyến công cốc | Biết khi nào phép đo không thêm được gì |
| Quy tắc Simpson | Một, bốn, một, rồi chia ba | Tìm diện tích từ ba chiều cao |
| Đúng đến bậc 3 | Gò và hố lớn bằng nhau | Biết tin quy tắc đến đâu |
| Nhiều đoạn ngắn | Không có người gác mang dấu âm | Tính diện tích dài cho yên tâm |

## Thử nghĩ xem

1. Một bức tường có mép thẳng, nên $p(x)=ax+b$. Tại $x=0$ nó cao 3 và tại $x=1$ nó cao 8. Hãy viết hai đường của hai người gác rồi tìm $p$.
2. Quy tắc tính sơn cho mép thẳng trông thế nào, nếu có hai đèn ở hai đầu một bức tường từ 0 đến 1?
3. Trên mặt đồng hồ chỉ có năm giờ, người ta biết đa thức $p(x)=a+bx$ có $p(1)=4$ và $p(2)=2$. Hãy tìm $p(0)$.

::: {.answers}
**Lời giải.** 1. Hai đường là $1-x$ và $x$. Vậy $p=3(1-x)+8x=3+5x$. 2. Diện tích dưới $1-x$ là $\frac12$, dưới $x$ cũng thế. Vậy diện tích là $\frac12p(0)+\frac12p(1)$. Ở đây chia đều lại đúng. 3. Với bậc 1, $p(0)=2p(1)-p(2)=8-2=6$, tức là 1 trên mặt đồng hồ ấy. Quả thật $p(x)=1+3x$ cho $p(1)=4$ và $p(2)=7$, mà 7 thì cũng là 2.
:::

## Ghi chú lịch sử

**Nghe giảng với giá một xu.** Thomas Simpson là con một người thợ dệt, lúc đầu cũng làm thợ dệt và tự học toán, không có thầy. Năm 1733 ông phải vội vàng rời thị trấn Nuneaton, vì ông hoặc người phụ việc đã hóa trang thành quỷ trong một buổi chiêm tinh và làm một cô gái hoảng sợ. Về sau ông dạy học trong các quán cà phê ở London. Khách trả một xu ở cửa, uống cà phê và nghe giảng, nên có người gọi các quán ấy là Đại học Một xu. Quy tắc mang tên ông là ông học từ Newton, chính ông đã nói vậy. Ngược lại, phương pháp giải phương trình từng bước mà ngày nay mang tên Newton có được dạng hiện nay là nhờ Simpson.

*Nguồn: MacTutor History of Mathematics, "Thomas Simpson".*

**Đám cưới có thùng rượu.** Năm 1613 Johannes Kepler cưới vợ lần thứ hai. Trong tiệc cưới, ông để ý cách người bán rượu tính xem thùng chứa bao nhiêu: người ấy thọc một cây thước qua lỗ thùng, chếch tới mép xa nhất, rồi đọc đúng một con số. Kepler thắc mắc vì sao làm thế lại được, khi thùng có nhiều dáng khác nhau. Hai năm sau, cuốn sách của ông về thể tích thùng rượu được in ở Linz. Ông hình dung thùng rượu bị cắt thành những lát rất mỏng. Cách tính ấy được nhiều người khác phát triển thêm, và là một trong những nguồn gốc của phép tính diện tích và thể tích. Quy tắc trong câu chuyện này chỉ cần ba lát cắt, ở hai đầu và ở chính giữa. Trong xưởng thực hành, ta sẽ đo một hạt cườm theo cách ấy.

*Nguồn: MacTutor History of Mathematics, "Johannes Kepler".*
