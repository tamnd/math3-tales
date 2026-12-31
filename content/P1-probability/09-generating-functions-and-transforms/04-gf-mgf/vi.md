---
title: Một đường cong chứa mọi trung bình
form: 2
quote: "Xin quý khách bấm chuông một lần thôi. Chúng tôi nghe rồi, và đang đi tìm cái cửa."
by: "Mảnh giấy dán cạnh chuông của kho lưu trữ"
---

Trung bình cứ ba giờ thì chuông của kho lưu trữ reo một lần, và hình như chẳng bao giờ reo đúng lúc có người đợi. Chiều thứ Tư, ba người ngồi đợi. Cuốn gia phả nhà Quince đã gấp lại, nằm sẵn trên bàn với dải ruy băng của Oliver làm dấu trang, chỉ còn chờ người đến lấy.

Ông giữ kho lạ gì kiểu chờ này. Thời gian chờ có cùng phân phối với tuổi thọ của chiếc đèn không biết già ở chương 6: dù đã đợi bao lâu, phần còn lại trung bình vẫn là ba giờ. Thế là ông mở gói bánh mì ra. Oliver thì không ngồi yên được. Cậu muốn treo thời gian chờ lên chiếc móc áo cuối cùng còn trống, để nhìn một lần là thấy cả kỳ vọng lẫn độ phân tán.

Nhưng các mấu trên móc áo mang số $0$, $1$, $2$, cứ thế tiếp. Còn người ta có thể đợi $2{,}5$ giờ, hay $2{,}51$ giờ. Những giá trị ấy treo vào đâu?

![Hình 1. Đợi chuông. Cuốn sách đã sẵn sàng, chiếc bánh mì thì chưa ăn xong.](figs/01-vi.svg)

## Một thanh trượt thay cho các mấu

Oliver thử với một thứ nhỏ hơn trước đã. Sáng nào đồng hồ treo tường cũng chạy sai, và không phải lúc nào cũng sai chẵn phút:

| Đồng hồ sai (phút) | $-1$ | $0{,}5$ | $2$ |
|---|---:|---:|---:|
| Xác suất | 0,3 | 0,5 | 0,2 |

Gọi $X$ là sai số này. Dấu trừ nghĩa là đồng hồ chạy chậm. Alice tháo các mấu ra, lắp vào đó một thanh trơn có kẹp. Kẹp đặt ở điểm nào cũng được, kể cả bên trái số $0$. Thừa số tại điểm $x$ vẫn là $s^x$ như trước, và viết như thế có nghĩa với mọi số dương $s$:

$$0{,}3\,s^{-1}+0{,}5\,s^{0{,}5}+0{,}2\,s^2$$

![Hình 2. Chiếc móc áo có thanh trượt. Kẹp đặt ở điểm nào cũng được.](figs/02-vi.svg)

Vẫn còn một chỗ phiền. Ở truyện 9.1, độ dốc tại $1$ cho ta kỳ vọng, nhưng đạo hàm cấp hai lại cho kỳ vọng của $X(X-1)$ và ta phải sửa lại. Lý do là đạo hàm của $s^x$ bằng $x\,s^{x-1}$. Số mũ đã đổi, nên lần sau rơi xuống một thừa số khác.

Có một hàm số vẫn y nguyên khi ta lấy độ dốc: hàm mũ. Vậy ta viết $s$ thành $e^t$, với một số mới là $t$. Khi ấy $s^x$ thành $e^{tx}$, và đạo hàm theo $t$ là $x\,e^{tx}$. Đúng một thừa số $x$ rơi xuống, phần còn lại giữ nguyên. Chỗ $s=1$ bây giờ là $t=0$, vì $e^0=1$.

$$M(t)=0{,}3\,e^{-t}+0{,}5\,e^{0{,}5t}+0{,}2\,e^{2t}$$

Tại $t=0$, mọi hàm mũ đều bằng $1$. Độ dốc ở đó là $0{,}3\cdot(-1)+0{,}5\cdot0{,}5+0{,}2\cdot2=0{,}35$, đúng bằng kỳ vọng. Trung bình đồng hồ chạy nhanh khoảng một phần ba phút. Lấy đạo hàm lần nữa thì cũng những thừa số ấy rơi xuống thêm một lần: $0{,}3\cdot1+0{,}5\cdot0{,}25+0{,}2\cdot4=1{,}225$. Đây là kỳ vọng của $X^2$, không phải sửa gì. Đạo hàm cấp ba cho kỳ vọng của $X^3$, cứ thế tiếp.

Kỳ vọng của $X$, $X^2$, $X^3$ và mọi lũy thừa sau đó gọi là các **mômen** của $X$. Hàm số sinh ra chúng vì vậy có tên là **hàm sinh mômen**:

$$M(t)=\text{kỳ vọng của }e^{tX}$$

## Oliver treo 180 tấm thẻ

Trở lại với cái chuông. Oliver chia ba giờ thành từng phút, mỗi phút viết một tấm thẻ. Trên thẻ, cậu định ghi xác suất để chuông reo đúng vào thời điểm ấy, không sớm hơn hay muộn hơn một ly. Với phút thứ $1$, xác suất này là $0$. Với phút thứ $2$ cũng là $0$. Viết xong $180$ tấm thẻ, cậu cộng lại, và tổng bằng $0$.

Thời gian chờ không đi theo từng nấc, nên mỗi thời điểm chính xác có xác suất $0$. Mỗi thời điểm chỉ có độ dày (mật độ, chương 3), không có xác suất riêng. Khi trung bình là ba giờ, độ dày tại $x$ giờ là $\frac13e^{-x/3}$. Xác suất của một quãng ngắn là độ dày nhân với độ dài, tức là diện tích của một dải mỏng. Vậy trước kia ta làm gì với mỗi tấm thẻ thì giờ làm thế với mỗi dải: nhân với thừa số $e^{tx}$ ở chỗ của dải, rồi cộng lại. Tổng của những dải ngày càng mỏng là một tích phân, và đó là một diện tích:

$$M(t)=\int_0^\infty e^{tx}\cdot\tfrac13e^{-x/3}\,dx=\tfrac13\int_0^\infty e^{-\left(\frac13-t\right)x}\,dx$$

Diện tích dưới đường $e^{-cx}$ tính từ $0$ trở đi là $\frac1c$ với mọi số dương $c$ (chương 6). Ở đây $c=\frac13-t$, và thừa số $\frac13$ vẫn còn đứng ở trước:

$$M(t)=\frac{\frac13}{\frac13-t}=\frac1{1-3t}\qquad\text{với }t<\tfrac13$$

(Bước cuối là nhân cả tử lẫn mẫu với $3$.) Chẳng hạn $M\left(\frac16\right)=2$. Thừa số $e^{x/6}$ làm diện tích lớn gấp đôi.

![Hình 3. Xanh: độ dày của thời gian chờ, diện tích bên dưới là 1. Cam: sau khi nhân với thừa số ứng với t = 1/6. Toàn bộ diện tích dưới đường cam là 2.](figs/03-vi.svg)

Khi $t\ge\frac13$, thừa số tăng ít nhất cũng nhanh bằng độ dày giảm. Các dải không còn thấp dần nữa, và diện tích là vô hạn. Vậy đường cong dừng ở $\frac13$.

## Đọc độ dốc, và một cách không cần độ dốc

Viết $\frac1{1-3t}$ thành $(1-3t)^{-1}$. Mỗi lần lấy đạo hàm, số mũ rơi xuống làm thừa số, và số $-3$ đứng trước $t$ cũng vậy. Lần đầu được $(-1)\cdot(-3)=3$, lần hai $(-2)\cdot(-3)=6$, lần ba $(-3)\cdot(-3)=9$. Vậy các đạo hàm lần lượt là $\frac3{(1-3t)^2}$, rồi $\frac{18}{(1-3t)^3}$, rồi $\frac{162}{(1-3t)^4}$. Tại $t=0$ ta đọc được $3$, $18$ và $162$. Kỳ vọng là $3$ giờ, đúng như phải thế. Phương sai là kỳ vọng của bình phương trừ đi bình phương của kỳ vọng, $18-9=9$, nên độ lệch chuẩn cũng là $3$ giờ.

![Hình 4. Đường cong của cái chuông. Độ dốc tại 0 là kỳ vọng, còn gần 1/3 thì đường cong leo lên mãi.](figs/04-vi.svg)

Còn một cách nhanh hơn. Hàm mũ là một chuỗi, $e^{tX}=1+tX+\frac{t^2X^2}2+\frac{t^3X^3}6+\dots$ Lấy kỳ vọng của từng số hạng:

$$M(t)=1+t\cdot\mathbb E[X]+\frac{t^2}2\cdot\mathbb E[X^2]+\frac{t^3}6\cdot\mathbb E[X^3]+\dots$$

Ở đây $\mathbb E$ nghĩa là "kỳ vọng của". Chuỗi có vô số số hạng, nên không phải lúc nào cũng lấy kỳ vọng từng số hạng như thế được. Ta được phép làm vậy nếu $M(t)$ hữu hạn trên một đoạn nhỏ quanh $0$, cả bên trái lẫn bên phải. Điều này ta tạm tin. Chứng minh có trong sách tra cứu Math 3.0, cuốn sách làm gốc cho bộ truyện này, mục 9.4.

Mặt khác, $\frac1{1-3t}$ là một chuỗi cấp số nhân, $1+3t+9t^2+27t^3+81t^4+\dots$ Giờ ta so từng lũy thừa một:

| Lũy thừa của $t$ | Trong $\frac1{1-3t}$ | Trong chuỗi kỳ vọng | Vậy kỳ vọng là |
|---|---:|---:|---:|
| $t$ | 3 | $\mathbb E[X]$ | 3 |
| $t^2$ | 9 | $\frac12\mathbb E[X^2]$ | 18 |
| $t^3$ | 27 | $\frac16\mathbb E[X^3]$ | 162 |
| $t^4$ | 81 | $\frac1{24}\mathbb E[X^4]$ | 1944 |

Một phân số ngắn chứa hết những kỳ vọng này.

::: {.verse}
**Chiếc bánh mì**

| Ông vừa mở gói bánh mì,
| Chắc rằng chuông sẽ tức thì reo vang.
| Ăn xong nửa ổ, kim sang
| Từ hai đến bốn, chuông càng lặng im.
| Ông ăn nốt, ngó con chim
| Đậu ngoài cửa sổ lim dim ngủ gà.
| Giũ khăn, quét vụn bánh ra,
| Tay còn cầm chổi, thế mà chuông reo.
:::

## Ngọn đồi xê dịch một chút

Với ngọn đồi, đường cong của những sai số nhỏ ở chương 6, cách này có dùng được không? Lấy ngọn đồi có kỳ vọng $0$ và độ lệch chuẩn $1$. Độ dày của phân phối này là một hằng số nhân với $e^{-x^2/2}$. Ta nhân thêm $e^{tx}$ và nhìn vào số mũ:

$$tx-\tfrac12x^2=\tfrac12t^2-\tfrac12(x-t)^2$$

Bạn khai triển bình phương ở vế phải là kiểm tra được. Phần $-\frac12(x-t)^2$ chính là ngọn đồi cũ dời sang phải một đoạn $t$. Dời chỗ không làm diện tích thay đổi, nên phần này cho diện tích $1$. Phần $\frac12t^2$ không chứa $x$. Phần này làm mọi dải cùng cao lên $e^{t^2/2}$ lần. Vậy diện tích thành ra

$$M(t)=e^{t^2/2}=1+\frac{t^2}2+\frac{t^4}8+\dots$$

![Hình 5. Ngọn đồi trước và sau khi nhân với thừa số ứng với t = 1. Đỉnh dời đi 1, toàn bộ diện tích dưới đường cam giờ khoảng 1,65.](figs/05-vi.svg)

Ở đây không có $t$, cũng không có $t^3$, nên kỳ vọng của $X$ và của $X^3$ bằng $0$. Kỳ vọng của $X^2$ là $2\cdot\frac12=1$. Còn kỳ vọng của $X^4$ là $24\cdot\frac18=3$. Mômen bậc ba cho biết phân phối có lệch về một phía không, còn mômen bậc bốn cho biết các đuôi nặng đến đâu.

## Lại chuyện tổng, và một phân phối bướng bỉnh

Quy tắc của truyện 9.2 vẫn đúng: nếu $X$ và $Y$ độc lập thì hàm sinh mômen của $X+Y$ là tích hai hàm sinh mômen. Lý do cũng vẫn thế, $e^{t(X+Y)}=e^{tX}\cdot e^{tY}$. Thời gian cho đến tiếng chuông thứ hai là tổng của hai lần chờ độc lập, nên có hàm $\frac1{(1-3t)^2}$. Độ dốc của hàm này tại $0$ là $2\cdot3=6$, tức là trung bình sáu giờ.

Nhưng không phải phân phối nào cũng có một đường cong như vậy. Hội đồng thị trấn trả lời thư chậm nhất nước. Sớm nhất cũng phải một ngày, và từ đó trở đi, độ dày tại $x$ ngày là $\frac1{x^2}$. Đây là một phân phối hẳn hoi: diện tích từ $1$ trở đi bằng $1$. Giờ ta lấy một số $t$ bé xíu, chẳng hạn $0{,}01$, rồi nhân với $e^{0{,}01x}$:

| Số ngày $x$ | 10 | 100 | 1000 | 2000 | 3000 |
|---|---:|---:|---:|---:|---:|
| $e^{0{,}01x}\cdot\frac1{x^2}$ | 0,011 | 0,0003 | 0,022 | 121 | 1 200 000 |

Lúc đầu cái đuôi thấp dần, nhưng rồi hàm mũ thắng. Diện tích là vô hạn, và với số dương $t$ nào cũng vậy, vì về lâu dài hàm mũ tăng nhanh hơn mọi lũy thừa. Bên phải số $0$ chẳng có đường cong nào, nên không có độ dốc tại $0$ để đọc. Mà phân phối này cũng chẳng có kỳ vọng hữu hạn để đọc. Cái chuông và ngọn đồi có đuôi mỏng, nên với chúng cách này mới dùng được.

![Hình 6. Phân phối của hội đồng sau khi nhân với thừa số ứng với t = 0,01. Đường cong nằm sát số 0 khá lâu, rồi vọt ra khỏi trang giấy.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ các mấu đến thanh trượt, từ một đường cong đến kỳ vọng của mọi lũy thừa.](figs/07-vi.svg)

Sáu giờ kém mười lăm, chuông reo. Người đến là Clement Quince. Ông kẹp cuốn sách vào nách, cảm ơn mọi người, rồi lấy chân đẩy cánh tủ cho khép lại. Có cái gì rơi xuống sàn và lăn vào gầm bàn. Alice nhặt lên. Đó là một chiếc đinh ốc.

Cô xoay chiếc đinh ốc giữa mấy ngón tay và nghĩ về những đường cong. Từ móc áo của những chiếc ô, ta lấy lại được từng tấm thẻ. Còn từ đường cong của cái chuông, ta mới chỉ đọc ra các kỳ vọng. Nếu hai thứ có cùng một đường cong thì chúng có cùng phân phối không? Và nếu cùng phân phối thì chúng có phải là một không?

## Bí mật toán học

> **Hàm sinh mômen:** $M_X(t)=\mathbb E\big[e^{tX}\big]$, với mọi $t$ mà kỳ vọng này hữu hạn. Luôn có $M_X(0)=1$. Với một biến đếm thì $M_X(t)=G_X(e^t)$.
>
> **Các mômen:** nếu $M_X$ hữu hạn trên một khoảng quanh $0$ thì mọi mômen đều tồn tại, và trên khoảng ấy
>
> $$M_X(t)=\sum_{j\ge0}\frac{\mathbb E[X^j]}{j!}\,t^j.$$
>
> Vậy $M_X'(0)=\mathbb E[X]$, $M_X''(0)=\mathbb E[X^2]$, và đạo hàm cấp $j$ tại $0$ bằng $\mathbb E[X^j]$.
>
> **Tổng:** nếu $X$ và $Y$ độc lập thì $M_{X+Y}(t)=M_X(t)\,M_Y(t)$ tại những $t$ mà cả hai hữu hạn.
>
> **Hai ví dụ:** phân phối mũ có kỳ vọng $a$ cho $\dfrac1{1-at}$ với $t<\dfrac1a$. Phân phối chuẩn có kỳ vọng $0$ và phương sai $1$ cho $e^{t^2/2}$ với mọi $t$.

Cách đọc các ký hiệu: $j!$ là $1\cdot2\cdots j$, và $0!=1$. Số $\mathbb E[X^j]$ là mômen bậc $j$. Sách tra cứu gọi tên phân phối mũ theo tốc độ, tức là $\frac1a$. Một sai số $X$ có kỳ vọng $b$ và độ lệch chuẩn $c$ là $b+cZ$, trong đó $Z$ là sai số theo ngọn đồi cơ bản ở trên. Hàm sinh mômen của $X$ là $e^{bt}\cdot e^{c^2t^2/2}$, vì $e^{tX}=e^{bt}\cdot e^{(ct)Z}$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $e^{tx}$ thay cho $s^k$ | Thanh trượt có kẹp | Treo được mọi giá trị, cả $-1$ và $2{,}5$ |
| Độ dốc tại $0$ | Mỗi lần rơi xuống một thừa số $x$ | Đọc các mômen |
| Tích phân với độ dày | Những dải mỏng, mỗi dải một thừa số | Làm như thế với phân phối không có nấc |
| So hai chuỗi | Bảng có $3$, $9$, $27$, $81$ | Có mọi mômen mà không cần tích phân |
| Ngọn đồi dời chỗ | Một bước sang phải, và cao hơn | Nhớ $e^{t^2/2}$ |
| Hàm vô hạn | Thư trả lời của hội đồng | Biết khi nào chẳng có gì để đọc |

## Thử nghĩ xem

1. Một đồng xu cân đối cho $+1$ khi ra mặt ngửa và $-1$ khi ra mặt sấp. Hàm sinh mômen là $\frac12e^t+\frac12e^{-t}$. Hãy tìm bốn mômen đầu tiên. (Nhìn thẳng vào các giá trị thì không cần đạo hàm.)
2. Oliver có một phân phối với $M(t)=\frac1{(1-2t)^3}$ khi $t<\frac12$. Kỳ vọng là bao nhiêu? Tổng của ba lần chờ độc lập nào có hàm sinh mômen này?
3. Đã đợi chuông hai giờ rồi. Một người nói: "Vậy trung bình chỉ còn một giờ nữa." Vì sao ông giữ kho lại mở thêm gói bánh mì thứ hai?

::: {.answers}
**Lời giải.** 1. $X$ và $X^3$ bằng $1$ hoặc $-1$ với xác suất như nhau, nên kỳ vọng là $0$. $X^2$ và $X^4$ luôn bằng $1$, nên kỳ vọng là $1$. Chuỗi $1+\frac{t^2}2+\frac{t^4}{24}+\dots$ cũng nói đúng như vậy. 2. Độ dốc là $\frac{6}{(1-2t)^4}$, tại $0$ bằng $6$. Ba lần chờ giống như chờ chuông, nhưng có kỳ vọng $2$, cho tích $\frac1{1-2t}\cdot\frac1{1-2t}\cdot\frac1{1-2t}$. 3. Phân phối này không nhớ gì cả. Sau hai giờ, phần còn lại có cùng phân phối với một lần chờ mới, nên trung bình vẫn là ba giờ.
:::

## Ghi chú lịch sử

**Một cái tên từng đổi chủ.** Tên gọi "hàm sinh mômen" ra đời muộn. Trong bộ sưu tập từ ngữ toán học của Jeff Miller, chỗ dùng tiếng Anh sớm nhất là của R. A. Fisher năm 1929. Có lẽ ông lấy từ V. Romanovsky, người đã viết *la fonction génératrice des moments* năm 1925. Vài bài báo những năm 1930 lại dùng tên này cho một hàm láng giềng, có đơn vị ảo $i$ trên số mũ và tồn tại với mọi phân phối. Hàm ấy ngày nay gọi là hàm đặc trưng. Còn Henri Poincaré thì năm 1912 đã dùng cụm từ *fonction caractéristique* cho chính hàm trong truyện này.

*Nguồn: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics", trang C và M, MacTutor History of Mathematics, Đại học St Andrews.*
