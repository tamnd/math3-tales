---
title: Ba trạm quan sát
form: 2
quote: "Cho sơn cả bức tường. Tôi đã nhìn thấy nó ở ba chỗ và có cảm giác là mình quen nó rồi."
by: "Phiếu đặt hàng, kho sơn"
---

"Năm," giáo sư Abel gọi to trong bóng tối, "và một con dơi."

Ông đứng dưới ngọn đèn thứ ba. Alice đứng dưới ngọn đèn đầu tiên, Oliver dưới ngọn thứ hai. Mép trên của bức tường dài là một đường cong, và bác thợ lò muốn sơn tường từ đầu này đến đầu kia. Nhưng điện đã tắt. Chỉ còn ba ngọn đèn cháy, mỗi ngọn rọi sáng một dải rộng bằng bàn tay. Thế là từ chỗ đèn của mình, mỗi người gọi to xem tường ở đó cao mấy chiếc thang. Bác ghi số viết *1, 2, 5, dơi*.

Rồi bác điền phiếu đặt sơn. Bác không xin thêm ngọn đèn thứ tư, cũng không đợi có điện. Làm sao bác biết trong bóng tối có bao nhiêu tường?

## Lời hứa của người thợ xây

Dọc theo tường, ta đếm từng đoạn mười bước. Các ngọn đèn treo ở $x=0$, $x=1$ và $x=2$, và tường kết thúc ở ngọn đèn thứ ba. Chiều cao $p(x)$ thì đếm bằng thang. Vậy ta biết $p(0)=1$, $p(1)=2$, $p(2)=5$.

![Hình 1. Ba ngọn đèn, ba dải sáng, ba chiều cao. Còn lại là bóng tối.](figs/01-vi.svg)

Oliver không ưng tờ phiếu. Cậu bảo giữa hai ngọn đèn, bức tường muốn làm gì chẳng được. Ở đó có thể có mấy cái tháp, hoặc một lỗ thủng.

Cậu nói đúng, nếu chưa ai hứa điều gì. Nhưng trong cuốn sổ của bác ghi số có kẹp bản vẽ cũ, và người thợ xây đã ghi trên đó rằng mép tường là một đường cong bậc không quá 2. Nghĩa là $p(x)=ax^2+bx+c$ với ba số cố định. Những đường cong như thế cộng được với nhau và kéo giãn được, nên chúng làm thành một không gian vector, có số chiều là 3. Lời hứa ấy làm mọi chuyện khác hẳn. Ta không còn phải hỏi "Bức tường làm gì trong bóng tối?" mà chỉ cần hỏi "Ba số ấy là những số nào?"

![Hình 2. Nhiều đường cong đi qua ba chiều cao. Chỉ một đường có bậc không quá 2, là đường vẽ đậm.](figs/02-vi.svg)

## Mỗi ngọn đèn lấy đi cái gì

Mỗi ngọn đèn là một đồng hồ đo. Nó nhận một đường cong và chỉ một con số, là chiều cao ở chỗ của nó, và nó công bằng với tổng và bội. Ta hãy xem ba ngọn đèn còn để ngỏ những gì. Muốn vậy, ta nhìn các đường cong có chiều cao 0 ngay dưới đèn, tức là những gì đèn không thấy được.

| Các đèn chỉ 0 | Những đường cong còn lại | Số chiều |
|---|---|---:|
| không đèn nào | $ax^2+bx+c$ | 3 |
| $x=0$ | $ax^2+bx$ | 2 |
| $x=0$ và $x=1$ | $a\,x(x-1)$ | 1 |
| cả ba | chỉ có $0$ | 0 |

Mỗi ngọn đèn lấy đi một chiều. Một đồng hồ không bị đóng đinh ở số 0 cũng chẳng lấy được nhiều hơn, vì nó chỉ cho một con số. Ở hàng thứ ba, $x(x-1)$ cao 2 dưới ngọn đèn thứ ba, nên ở đó $a$ phải bằng 0, và không còn gì nữa.

Bây giờ giả sử hai đường cong đúng như lời hứa có cùng ba chiều cao. Hiệu của chúng làm cả ba ngọn đèn chỉ 0, vậy hiệu ấy bằng 0. Do đó có nhiều nhất một đường cong như thế. Nhưng có thật là có một đường không? Và làm sao tìm ra nó mà khỏi phải mò?

## Mỗi người gác một đường cong

Trong câu chuyện thứ hai của chương này, mỗi thanh nối có một đồng hồ riêng, chỉ nhìn thấy thanh ấy. Ở đây đồng hồ đã có sẵn, đó là ba ngọn đèn. Ta đi tìm những thanh nối thuộc về chúng, mà trong không gian này mỗi thanh nối là một đường cong. Đường cong của Alice phải cao 1 dưới đèn của cô và cao 0 dưới hai đèn kia. Một tích bằng 0 tại 1 và tại 2 thì viết ra được ngay, $(x-1)(x-2)$. Tại 0 nó bằng 2, nên ta chia đôi. Hai đường còn lại cũng làm như vậy:

$$l_0=\frac{(x-1)(x-2)}{2},\qquad l_1=x(2-x),\qquad l_2=\frac{x(x-1)}{2}$$

![Hình 3. Mỗi người gác có một đường cong riêng. Nó bằng 1 dưới đèn của người ấy và bằng 0 dưới hai đèn kia.](figs/03-vi.svg)

Ba đường này là một cơ sở của các đường cong bậc không quá 2, và ba ngọn đèn là cơ sở đối ngẫu của nó. Người ta gọi đó là **cơ sở Lagrange**. Có nó rồi, ta không cần mò mẫm với bức tường nữa. Mỗi người gác kéo đường cong của mình lên theo chiều cao mình nhìn thấy, rồi cộng ba đường lại:

$$p=1\cdot l_0+2\cdot l_1+5\cdot l_2=x^2+1$$

Dưới đèn của Alice chỉ có đường cong của Alice được tính, vì hai đường kia ở đó bằng 0. Hai đèn còn lại cũng vậy, nên tổng có đúng ba chiều cao. Nhân ra thì các số hạng chứa $x$ triệt tiêu, còn lại $x^2+1$. Tại 0, 1, 2 nó cao 1, 2, 5.

![Hình 4. Ba đường cong đã kéo giãn và tổng của chúng, vẽ đậm: mép của bức tường.](figs/04-vi.svg)

Bao nhiêu ngọn đèn cũng làm được như thế. Qua $n+1$ chiều cao ở những chỗ khác nhau có đúng một đường cong bậc không quá $n$, trên mọi trường.

Giáo sư tìm được ngọn đèn thứ tư ở $x=3$ và muốn đọc luôn cả nó. Chẳng cần. Chiều cao ở đó tính được từ ba chiều cao kia: $p(3)=p(0)-3p(1)+3p(2)=1-6+15=10$. Khi lời hứa được giữ, đồng hồ thứ tư là một tổ hợp của ba đồng hồ đầu. Nó không lấy đi chiều nào, vì không còn chiều nào để lấy.

::: {.verse}
**Những người gác đèn**

| Đèn tôi soi một khoảng tường,
| Cao bao nhiêu thước, tôi thường gọi to.
| Khoảng đen ở giữa, đừng lo,
| Ba người góp lại đủ cho một hình.
|
| Đường cong tôi giữ riêng mình,
| Vươn lên dưới ngọn đèn xinh tôi cầm,
| Sang đèn người khác, lặng thầm
| Cúi đầu sát đất, êm nằm ngủ ngoan.
:::

## Bao nhiêu sơn?

Diện tích bức tường là một con số ứng với mỗi đường cong, và cộng đường cong thì diện tích cũng cộng. Vậy diện tích cũng là một đồng hồ đo. Với không gian các đường cong đã hứa, ba ngọn đèn là một cơ sở của mọi đồng hồ. Thế nên diện tích *phải* là một tổ hợp của ba chiều cao, với những phần cố định dùng được cho mọi bức tường loại này.

Phần của mỗi người là bao nhiêu? "Chia đều," Oliver nói. Tường dài 2 đoạn, có ba người gác, nên mỗi người được $\frac23$. Thành ra $\frac23(1+2+5)=\frac{16}{3}$.

Nhưng ta đã biết cách tìm các phần trong một tổ hợp. Cứ đem đồng hồ ấy đọc từng thanh nối. Ở đây, điều đó có nghĩa là phần của mỗi người gác bằng diện tích dưới đường cong của chính người ấy. Đường của Oliver như một quả đồi trùm suốt bức tường. Hai đường kia có nửa quãng đường chìm dưới mặt sàn, và phần chìm ấy mang dấu trừ. Các diện tích là $\frac13$, $\frac43$ và $\frac13$:

$$\int_0^2p(x)\,dx=\frac{p(0)+4\,p(1)+p(2)}{3}$$

| Người gác | Chiều cao | Chia đều | Diện tích dưới đường cong riêng |
|---|---:|---:|---:|
| Alice, $x=0$ | 1 | $\frac23$ | $\frac13$ |
| Oliver, $x=1$ | 2 | $\frac23$ | $\frac43$ |
| giáo sư, $x=2$ | 5 | $\frac23$ | $\frac13$ |
| cả bức tường | | $\frac{16}{3}$ | $\frac{14}{3}$ |

Diện tích dưới $x^2+1$ từ 0 đến 2 là $\frac83+2=\frac{14}{3}$. Vậy nếu chia đều thì đã mua thừa sơn. Người gác ở giữa được tính gấp bốn lần mỗi người ở hai đầu. Công thức này gọi là **quy tắc Simpson**.

## Một món quà, và chỗ nó hết

Với đường cong bậc 2, ba con số biết hết mọi chuyện. Với bậc 3, chúng biết chưa đủ. Đường cong $c(x)=x(x-1)(x-2)$ bằng 0 dưới cả ba ngọn đèn, nên người gác không bao giờ thấy nó. Nhưng hãy nhìn diện tích. Từ 0 đến 1 nó thành một gò $\frac14$, từ 1 đến 2 thành một hố $\frac14$. Cộng lại là 0, và quy tắc cũng nói đúng như vậy. Quy tắc đúng với bậc 2, đúng với $c$, nên nhờ tổng và bội, nó đúng với mọi đường cong bậc không quá 3. Người gác không còn biết đường cong, nhưng vẫn biết diện tích của nó.

![Hình 5. Đường cong x(x − 1)(x − 2) bằng 0 dưới mỗi ngọn đèn. Gò và hố của nó lớn bằng nhau.](figs/05-vi.svg)

Đến bậc 4 thì hết. Với $x^4$, quy tắc cho $\frac{0+4+16}{3}=\frac{20}{3}$, còn diện tích thật là $\frac{32}{5}$.

## Thêm đèn nhé?

Vậy thì treo thêm đèn, và dùng những phần chia dành cho đường cong bậc cao hơn. Từ 4 đến 8 đèn cách đều, mọi chuyện êm đẹp. Với 9 đèn thì có chuyện lạ: một vài phần mang dấu âm. Người gác ở đèn thứ ba thấy nhiều tường hơn thì sơn lại được đặt ít đi.

![Hình 6. Chín ngọn đèn cách đều và phần của từng ngọn. Ba phần trong số đó mang dấu trừ.](figs/06-vi.svg)

Công thức vẫn đúng tuyệt đối với đường cong bậc không quá 8. Nhưng với 21 đèn, có người gác được tính khoảng 166 lần, người khác $-180$ lần. Một người như thế chỉ cần đọc sai một đốt ngón tay là tờ phiếu sai cả một bức tường nhà. Vì vậy với tường dài, người ta lấy quy tắc nhỏ rồi dùng cho từng đoạn. Với $x^4$, hai đoạn dài bằng nửa cho $\frac{77}{12}$, và sai số chỉ còn một phần mười sáu.

Diện tích thân tàu ở ngang mực nước từ lâu đã được tính theo cách này. Người ta đo bề rộng thân tàu ở những chỗ cách đều nhau, rồi dùng quy tắc Simpson hết đoạn này sang đoạn khác.

## Con đường đã đi

![Hình 7. Từ ba chiều cao trong bóng tối đến tờ phiếu đặt sơn.](figs/07-vi.svg)

Bác ghi số viết $\frac{14}{3}$ vào phiếu. Một thùng sơn đủ cho một chiếc thang nhân mười bước. Kho gửi đến năm thùng, kèm một lá thư. Thư viết rằng sơn thì lúc nào cũng có, nhưng con dơi thì xin vui lòng đợi.

::: {.verse}
**Người đứng giữa**

| Hai đầu, mỗi bạn một phần,
| Riêng người đứng giữa bốn lần góp công.
| Chia ba, cộng lại là xong:
| Bức tường trong tối đủ thùng sơn xanh.
:::

Vậy là chương này đã có đủ đồng hồ, và có một xưởng thực hành để bạn tự tay vặn chúng. Bạn có chỉnh được một đồng hồ sao cho nó chỉ 1 với thanh nối này và chỉ 0 với thanh kia không?

## Bí mật toán học

> **Siêu phẳng.** Không gian con $H$ của $V$ có đối chiều 1 khi và chỉ khi nó là hạt nhân của một phiếm hàm $\varphi\ne0$. Hai phiếm hàm khác 0 có cùng hạt nhân khi và chỉ khi phiếm hàm này là bội của phiếm hàm kia.
>
> **Các điều kiện.** Nếu $\dim V=n$ và trong $\varphi_1,\dots,\varphi_m$ có $r$ phiếm hàm độc lập nhưng không bao giờ có nhiều hơn $r$, thì các $v$ thỏa mãn $\varphi_1(v)=\dots=\varphi_m(v)=0$ làm thành một không gian con có số chiều $n-r$.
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
3. Trên đồng hồ năm giờ, người ta biết đa thức $p(x)=a+bx$ có $p(1)=4$ và $p(2)=2$. Hãy tìm $p(0)$.

::: {.answers}
**Lời giải.** 1. Hai đường là $1-x$ và $x$. Vậy $p=3(1-x)+8x=3+5x$. 2. Diện tích dưới $1-x$ là $\frac12$, dưới $x$ cũng thế. Vậy diện tích là $\frac12p(0)+\frac12p(1)$. Ở đây chia đều lại đúng. 3. Với bậc 1, $p(0)=2p(1)-p(2)=8-2=6$, tức là 1 trên đồng hồ. Quả thật $p(x)=1+3x$ cho $p(1)=4$ và $p(2)=7$, mà 7 là 2.
:::

## Ghi chú lịch sử

**Nghe giảng với giá một xu.** Thomas Simpson là con một người thợ dệt, lúc đầu cũng làm thợ dệt và tự học toán, không có thầy. Năm 1733 ông phải vội vàng rời thị trấn Nuneaton, vì ông hoặc người phụ việc đã hóa trang thành quỷ trong một buổi chiêm tinh và làm một cô gái hoảng sợ. Về sau ông dạy học trong các quán cà phê ở London. Khách trả một xu ở cửa, uống cà phê và nghe giảng, nên có người gọi các quán ấy là Đại học Một xu. Quy tắc mang tên ông là ông học từ Newton, chính ông đã nói vậy. Ngược lại, phương pháp giải phương trình từng bước mà ngày nay mang tên Newton có được dạng hiện nay là nhờ Simpson.

*Nguồn: MacTutor History of Mathematics, "Thomas Simpson".*

**Đám cưới có thùng rượu.** Năm 1613 Johannes Kepler cưới vợ lần thứ hai. Trong tiệc cưới, ông để ý cách người bán rượu tính xem thùng chứa bao nhiêu: người ấy thọc một cây thước qua lỗ thùng, chếch tới mép xa nhất, rồi đọc đúng một con số. Kepler thắc mắc vì sao làm thế lại được, khi thùng có nhiều dáng khác nhau. Hai năm sau, cuốn sách của ông về thể tích thùng rượu được in ở Linz. Ông hình dung thùng rượu bị cắt thành những lát rất mỏng. Cách tính ấy được nhiều người khác phát triển thêm, và là một trong những nguồn gốc của phép tính diện tích và thể tích.

*Nguồn: MacTutor History of Mathematics, "Johannes Kepler".*
