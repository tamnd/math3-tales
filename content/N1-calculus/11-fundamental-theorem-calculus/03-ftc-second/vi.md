---
title: Chỉ cần hai trang
form: 2
quote: "Đã nhận: ba mươi chiếc thuyền, ướt. Tiền nước thì chúng tôi tính rồi."
by: "Trạm âu, thư gửi kèm một bưu kiện"
---

Đúng ngày mồng một tháng Tư, Oliver gấp ba mươi chiếc thuyền giấy, và về sau nghe kể đúng ngày ấy, ai cũng bảo cậu bịa. Giấy nằm thành chồng trong phòng phía tây, trông đã cũ. Thật ra sáng hôm đó ông giữ sổ mới mang chồng giấy từ dưới hầm lên. Dưới hầm có một cái máy đếm nước cũ, chạy bao năm nay mà không ai dùng. Cứ nửa đêm máy lại in ra một tờ, trên tờ có một con số: đến lúc ấy đã có bao nhiêu triệu mét khối trôi qua. Tháng ba có ba mươi hai tờ, từ nửa đêm đầu tiên đến nửa đêm cuối cùng. Oliver đã lấy ba mươi tờ ở giữa.

Lúc ông giữ sổ đến để cộng cả tháng thì đoàn thuyền vừa khuất sau khúc sông. Trên bàn còn tờ đầu tiên ghi số 417 và tờ cuối cùng ghi số 510.

Chỉ có trang đầu và trang cuối thì nói được gì về cả một tháng?

## Những chiếc thuyền tự triệt tiêu

Ông giữ sổ cho là máy đếm hết giúp được rồi. Ông sẽ phải cắt cả tháng trong sổ Nhanh ra thành dải, mà việc ấy tốn ba tuần với một hộp bút chì. Oliver thì không bi quan đến thế. Tờ cuối ghi 510, vậy tháng Ba có 510 triệu trôi qua.

Alice hỏi số 417 ở đâu ra. Ngày mồng một tháng Ba, chẳng ai vặn máy về 0. Máy đã quay từ lâu trước đó. Phần của tháng Ba là hiệu số, $510-417=93$.

Nhưng nhảy qua ba mươi ngày như thế có được không? Ta thử với bốn ngày đầu, những ngày ta đã biết nhờ sổ Nhanh. Lưu lượng là $1+\frac t2$, và sau $x$ ngày lượng nước là $x+\frac{x^2}4$. Vậy mấy tờ giấy giờ đang trôi ra biển lần lượt ghi 417 lúc đầu, rồi 418,25, 420, 422,25 và 425.

| Ngày | Tờ trước | Tờ sau | Hiệu | Lưu lượng lúc giữa trưa |
|---:|---:|---:|---:|---:|
| 1 | 417 | 418,25 | 1,25 | 1,25 |
| 2 | 418,25 | 420 | 1,75 | 1,75 |
| 3 | 420 | 422,25 | 2,25 | 2,25 |
| 4 | 422,25 | 425 | 2,75 | 2,75 |

Ta cộng các hiệu lại, và cộng thật chậm:

$$(418{,}25-417)+(420-418{,}25)+(422{,}25-420)+(425-422{,}25)$$

Số 418,25 có mặt một lần với dấu cộng, một lần với dấu trừ. Số 420 cũng thế, số 422,25 cũng thế. Mỗi tờ ở giữa vừa khép lại một ngày vừa mở ra ngày kế tiếp, nên triệt tiêu. Còn lại $425-417=8$, đúng lượng nước ta đã tìm thấy ở truyện đầu tiên. Với cả tháng thì cũng vậy, chỉ là có ba mươi tờ ở giữa thay vì ba.

![Hình 1. Ba mươi hai tờ của tháng Ba. Ba mươi tờ ở giữa giờ là thuyền. Muốn tính tổng thì cần tờ đầu và tờ cuối.](figs/01-vi.svg)

::: {.verse}
**Ba mươi chiếc thuyền**

| Mỗi tờ giữa tính hai lần:
| Cộng cho ngày trước, trừ phần ngày sau,
| Thành ra chẳng sót gì đâu.
| Ba mươi tờ ấy rủ nhau đi thuyền.
| Tờ đầu, tờ cuối còn nguyên,
| Lấy sau trừ trước, ra liền tháng Ba.
:::

## Vì sao đó chính là tích phân

Từ đầu đến giờ mới chỉ là chuyện cái máy đếm. Hãy nhìn cột cuối của bảng. Ngày nào hiệu số cũng bằng lưu lượng của một lúc trong ngày, ở đây là lúc giữa trưa, nhân với một ngày. Có nhất thiết phải có một lúc như thế không?

Nhớ lại chiếc xe trượt tuyết của Oliver ở truyện 8.3. Xe đi chín kilômét trong nửa giờ, trung bình 18 kilômét một giờ, nên có một lúc xe chạy đúng 18. Đó là **định lý giá trị trung bình**: một đường cong có tiếp tuyến ở mọi chỗ thì độ dốc trung bình của một đoạn cũng là độ dốc tại một chỗ nào đó bên trong đoạn ấy. Đường cong của ta là đường của máy đếm. Trong ngày thứ nhất, độ dốc trung bình là $1{,}25$, còn độ dốc tại mỗi lúc chính là lưu lượng, như truyện trước cho thấy. Vậy trong ngày thứ nhất phải có một lúc lưu lượng bằng 1,25. Lúc ấy rơi đúng giữa trưa là chuyện riêng của một lưu lượng tăng đều. Với con sông khác thì đó là một lúc khác, nhưng lúc nào như thế cũng có.

![Hình 2. Đường cong của máy đếm trong bốn ngày đầu. Các bậc 1,25, 1,75, 2,25 và 2,75 đứng chồng lên nhau, cộng lại được 8.](figs/02-vi.svg)

Mỗi hiệu số là một độ cao của đường cong trong sổ Nhanh nhân với một chiều rộng. Gộp lại, đó là một hàng hình chữ nhật, mỗi ngày một hình. Ở Chương 10, ta đo đất bằng **ván** đặt bên trong, lấy độ cao thấp nhất của mỗi dải, và bằng **vải** phủ bên ngoài, lấy độ cao cao nhất. Với bốn ngày, ván cho $1+1{,}5+2+2{,}5=7$ còn vải cho $1{,}5+2+2{,}5+3=9$. Hàng của ta nằm giữa hai số ấy, vì các độ cao của hàng này không phải thấp nhất, cũng không phải cao nhất. Hàng này cho 8.

![Hình 3. Sổ Nhanh trong bốn ngày. Ván cho 7, vải cho 9. Hàng màu sẫm ở giữa có các độ cao mà định lý giá trị trung bình tìm ra, và cho 8.](figs/03-vi.svg)

Bây giờ hãy cắt bốn ngày thành từng giờ. Ván dâng lên, vải hạ xuống. Còn hàng ở giữa thì vẫn cho $425-417=8$, vì các tờ ở giữa vẫn triệt tiêu. Vậy là *cắt kiểu gì* thì 8 cũng nằm giữa ván và vải. Theo Chương 10, chỉ có một số như thế, và số ấy tên là tích phân.

Lập luận này không cần đến con sông nào cả. Chỉ cần một hàm số $G$ có độ dốc bằng $f$ tại mọi điểm. Một hàm số như thế gọi là một **nguyên hàm** của $f$. Quy tắc này chính là phần thứ hai của **định lý cơ bản của giải tích**. Trong ví dụ của ta, quy tắc ấy nói rằng

$$\int_0^4\Bigl(1+\frac t2\Bigr)dt=G(4)-G(0)=8$$

và với một hàm số $f$ bất kỳ có tích phân, có nguyên hàm $G$ từ $a$ đến $b$:

$$\int_a^b f(x)\,dx=G(b)-G(a)$$

## Chọn nguyên hàm nào?

Với lưu lượng $1+\frac t2$, bây giờ ta có hai nguyên hàm: $t+\frac{t^2}4$ của kho lưu trữ, và $417+t+\frac{t^2}4$ của máy đếm dưới hầm. Hai đường cong có cùng độ dốc ở mọi chỗ. Truyện 8.4 đã cho thấy: hai hàm số có cùng độ dốc trên một khoảng thì chỉ chênh nhau một số cố định. Số ấy có trong $G(b)$, cũng có trong $G(a)$, và phép trừ xóa nó đi. Vậy ta lấy nguyên hàm nào cũng được, và ta lấy cái có công thức ngắn nhất.

![Hình 4. Hai nguyên hàm của cùng một lưu lượng. Một đường bắt đầu từ 0, một đường bắt đầu từ 5. (Nếu bắt đầu từ 417 thì tờ giấy không đủ chỗ.) Từ ngày 0 đến ngày 4, đường nào cũng lên thêm 8.](figs/04-vi.svg)

Giờ thì nên sưu tầm nguyên hàm. Đạo hàm của $\frac{x^3}3$ là $x^2$. Vậy $\frac{x^3}3$ là một nguyên hàm của $x^2$, và phần đất dưới $x^2$ từ 0 đến 1 là $\frac13-0=\frac13$. Ở Chương 10, để có một phần ba này ta đã tốn ván, tốn vải và một phép cộng rất dài.

| Hàm số | Một nguyên hàm | Từ, đến | Phép trừ | Tích phân |
|---|---|---|---|---:|
| $1$ | $x$ | 0, 3 | $3-0$ | $3$ |
| $x$ | $\frac{x^2}2$ | 0, 2 | $2-0$ | $2$ |
| $x^2$ | $\frac{x^3}3$ | 0, 1 | $\frac13-0$ | $\frac13$ |
| $\sqrt x$ | $\frac23x\sqrt x$ | 1, 4 | $\frac{16}3-\frac23$ | $\frac{14}3$ |
| $\frac1{x^2}$ | $-\frac1x$ | 1, 2 | $-\frac12+1$ | $\frac12$ |

Muốn kiểm tra dòng nào thì lấy đạo hàm cột thứ hai của dòng ấy. Thử dòng thứ tư. Hàm số $\frac23x\sqrt x$ là $\frac23x^{3/2}$, và theo quy tắc cho lũy thừa, độ dốc của nó là $\frac23\cdot\frac32x^{1/2}$, tức là $\sqrt x$. Tại 4 giá trị là $\frac23\cdot4\cdot2=\frac{16}3$, tại 1 giá trị là $\frac23$. Định lý có ích ở chỗ đó: câu hỏi về diện tích trở thành câu hỏi "đây là độ dốc của hàm số nào?".

## Khi hai trang không đủ

Oliver thích nhất dòng cuối, nên cậu thử với đoạn từ $-1$ đến $1$. Phép trừ cho $-1-1=-2$. Nhưng $\frac1{x^2}$ ở đâu có giá trị thì cũng lớn hơn 0, mà phần đất nằm trên trục thì không thể là khoản nợ.

Con đường bị đứt. Tại $x=0$, cả $\frac1{x^2}$ lẫn $-\frac1x$ đều không xác định, và gần 0 thì đường cong vọt cao hơn mọi tấm vải. Hàm số này không có tích phân từ $-1$ đến $1$, còn $-\frac1x$ thì không có độ dốc tại 0. Vậy định lý không nói gì về trường hợp này, và số $-2$ kia chẳng có nghĩa gì.

![Hình 5. Bên trái là hàm số một phần x bình phương, lên cao không có mức chặn ở gần 0. Bên phải là trừ một phần x. Hai bên đều leo lên, nhưng ở giữa đường bị đứt.](figs/05-vi.svg)

Dưới hầm cũng có thể xảy ra chuyện như vậy. Giả sử giữa tháng Ba có người lắp máy đếm mới, bắt đầu từ 0. Khi đó lấy tờ cuối trừ tờ đầu thì tính luôn cả việc đổi máy. Hai trang chỉ đủ nếu giữa chừng không có chỗ đứt.

## Con đường đã đi

![Hình 6. Hai điều về G gặp nhau trong một định lý. Bên dưới là hai điều cần nhớ: chọn G nào cũng được, nhưng đường bị đứt thì không được.](figs/06-vi.svg)

::: {.verse}
**Trước khi làm phép trừ**

| Hai trang là đủ tính ra,
| Nếu như chiếc máy vẫn là máy xưa.
| Lưng chừng có kẻ đổi bừa
| Thì hai con số cũng thừa mà thôi.
| Đường cong vọt tít ngang trời,
| Cứ đem trừ vội, tức thời ra âm.
:::

Hai hôm sau có một bưu kiện từ trạm âu. Trong đó là ba mươi chiếc thuyền ướt, đã vuốt phẳng và xếp đúng thứ tự, kèm theo hóa đơn tháng Ba. Trạm âu có máy đếm riêng. Máy ấy ghi 1207 lúc đầu và 1300 lúc cuối, nên hóa đơn đề 93 triệu. Ông giữ sổ so với con số của mình, rồi treo thuyền lên dây phơi.

Ông đã để dành hẳn ba tuần tháng Tư để cộng tháng Ba, giờ thì thừa ra cả ba tuần. Ông nhìn lên tấm bản đồ trên tường hành lang. Tấm bản đồ ấy một nửa thuộc phòng này, một nửa thuộc phòng kia, và hai vị trưởng phòng đã cãi nhau về nó mấy năm rồi.

## Bí mật toán học

> **Nguyên hàm.** Hàm số $G$ là một nguyên hàm của $f$ trên một khoảng nếu $G$ khả vi trên khoảng ấy và $G'(x)=f(x)$ tại mọi điểm của khoảng. Hai nguyên hàm của $f$ trên cùng một khoảng chênh nhau một hằng số.
>
> **Phần thứ hai của định lý cơ bản của giải tích.** Cho $G$ khả vi trên đoạn $[a,b]$ và đạo hàm $G'$ khả tích trên $[a,b]$. Khi đó $\displaystyle\int_a^b G'(x)\,dx=G(b)-G(a)$.
>
> **Lũy thừa.** Với mọi số nguyên $n\ge0$ và mọi số thực $a$, $b$, ta có $\displaystyle\int_a^b x^n\,dx=\frac{b^{n+1}-a^{n+1}}{n+1}$.

Cách đọc các ký hiệu: hiệu $G(b)-G(a)$ thường được viết là $\bigl[G(x)\bigr]_a^b$. **Khả tích** nghĩa là chỉ có đúng một số nằm giữa mọi tổng dưới (ván) và mọi tổng trên (vải).

Vì sao điều này đúng: cắt $[a,b]$ tại các điểm $x_0=a<x_1<\dots<x_n=b$. Con số nhỏ chỉ để đánh số các điểm, $x_k$ là điểm mang số $k$. Theo định lý giá trị trung bình, bên trong mỗi mảnh có một điểm $c_k$ với $G(x_k)-G(x_{k-1})=G'(c_k)(x_k-x_{k-1})$. Giá trị $G'(c_k)$ nằm giữa độ cao dưới và độ cao trên của mảnh. Cộng mọi mảnh lại: vế trái triệt tiêu còn $G(b)-G(a)$, vế phải nằm giữa tổng dưới và tổng trên. Cắt kiểu gì điều này cũng đúng. Vì $G'$ khả tích nên chỉ có một số có tính chất ấy.

Nếu $f$ liên tục thì luôn có nguyên hàm, vì hàm tích phân ở truyện 11.2 là một nguyên hàm. Nguyên hàm ấy không nhất thiết có công thức.

Không bỏ được chữ "khả tích". Chẳng hạn $G(x)=x^2\sin\frac1{x^2}$ với $G(0)=0$ có đạo hàm tại mọi điểm. Sin là một làn sóng lên xuống giữa $-1$ và $1$, và càng gần 0 thì sóng này càng dồn khít lại. Vì thế đạo hàm không bị chặn ở gần 0, nên không có tích phân theo nghĩa của Chương 10. Thậm chí có những đạo hàm bị chặn mà vẫn không khả tích. Điều cuối cùng này ta tạm tin.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ở giữa triệt tiêu hết | Ba mươi tờ giấy cứ việc trôi đi | Cộng nhiều thay đổi bằng một phép trừ |
| Mỗi thay đổi là độ dốc nhân chiều rộng | Chiếc xe có một lúc chạy đúng bằng mức trung bình | Hiểu vì sao phép trừ cho ra diện tích |
| Nguyên hàm | Máy đếm của một lưu lượng cho trước | Đổi "bao nhiêu đất?" thành "độ dốc của hàm số nào?" |
| Hằng số không quan trọng | 417 dưới hầm, 1207 ở trạm âu | Chọn nguyên hàm ngắn nhất |
| Không được đứt quãng | $\frac1{x^2}$ từ $-1$ đến $1$ | Đừng tin có đất âm nằm trên trục |

## Thử nghĩ xem

1. Tính $\int_{-1}^2(x^2+1)\,dx$ bằng một nguyên hàm. Sau đó lấy nguyên hàm ấy cộng thêm 417 rồi tính lại.
2. Ông giữ sổ nhớ ra là giữa tháng Ba có người đổi máy đếm. Máy cũ dừng ở 477, máy mới bắt đầu từ 450. Tháng ba có bao nhiêu nước trôi qua, nếu hai tờ ở hai đầu ghi 417 và 510?
3. Hàm số $f$ là độ dốc của hàm số $G$ trên đoạn từ $a$ đến $b$. Trên đoạn ấy $f$ có tích phân, và $G(a)=G(b)$. Tích phân của $f$ bằng bao nhiêu? Có bắt buộc $f$ phải bằng 0 không?

::: {.answers}
**Lời giải.** 1. Một nguyên hàm là $\frac{x^3}3+x$. Tại 2 giá trị là $\frac{14}3$, tại $-1$ là $-\frac43$, và hiệu là $\frac{18}3=6$. Số 417 có trong cả hai giá trị nên triệt tiêu. 2. Trước khi đổi máy là $477-417=60$, sau khi đổi là $510-450=60$, cộng lại là 120 triệu. Phép trừ một bước cho 93, sai đúng bằng bước nhảy $450-477=-27$. 3. Tích phân bằng 0. Nhưng $f$ không bắt buộc phải bằng 0. Nó có thể nằm trên trục một lúc rồi nằm dưới trục một lúc, như $f(x)=x$ từ $-1$ đến $1$ với $G(x)=\frac{x^2}2$.
:::

## Ghi chú lịch sử

**Một vạch cho phép trừ.** Người ta hay viết hai cận bên cạnh một vạch đứng hoặc một dấu ngoặc, như trong $\bigl[G(x)\bigr]_a^b$. Người đầu tiên dùng cách viết có vạch là Pierre Frédéric Sarrus, năm 1823, trong một tập của tờ tạp chí quen gọi là *Annales* của Gergonne. Về sau Moigno và Augustin-Louis Cauchy cũng dùng cách viết này.

*Nguồn: "Earliest Uses of Symbols of Calculus", MacTutor History of Mathematics, Đại học St Andrews.*

**Một lời giải phải chờ.** Isaac Newton tính diện tích bằng nguyên hàm, y như trong cái bảng của truyện này. Ông viết tác phẩm về giải tích bằng chuỗi vô hạn năm 1669, và bản thảo được chuyền tay nhau đọc. Đến năm 1711 sách mới được in, bốn mươi hai năm sau. MacTutor nêu một lý do của những chậm trễ như vậy: nhà xuất bản in sách của Isaac Barrow đã phá sản, và từ đó các nhà xuất bản dè chừng với sách toán.

*Nguồn: J. J. O'Connor và E. F. Robertson, "A history of the calculus", MacTutor History of Mathematics, Đại học St Andrews.*
