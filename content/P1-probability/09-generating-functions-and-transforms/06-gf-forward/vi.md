---
title: Lệch xa đến thế thì hiếm đến đâu?
form: 2
quote: "Tôi hỏi cái tủ có đối xử công bằng với tôi không. Họ trả lời: có lẽ có. Tôi đóng khung treo lên rồi."
by: "Bác thợ làm bánh, với bất cứ ai đến mua bánh"
---

Trên bàn có một trăm lá thư xếp thành mười chồng, và với mỗi lá, ông giữ kho tung một đồng xu. Ra mặt ngửa thì ông đóng dấu "có lẽ có", ra mặt sấp thì đóng dấu "có lẽ không". Ông biết trả lời thư kiểu ấy thì chẳng ra làm sao. Nhưng thế thì công bằng, lại nhanh. Nhiều người nhận được là viết lại ngay, nên hôm sau sẽ có một trăm lá thư mới, hôm sau nữa cũng vậy.

Ông chỉ lo một điều. Hộp mực của con dấu "có lẽ có" đủ đóng $74$ lần, và đến sáng mới được châm thêm. Trung bình mỗi tối cần $50$ lần. Nhưng nhỡ tối nào đồng xu cứ thích mặt ngửa, và lá thư thứ bảy mươi lăm đành nằm đó không ai trả lời thì sao?

Chuyện ấy có thường xảy ra không? Tháng nào cũng gặp, năm nào cũng gặp, hay cả đời ông chẳng gặp?

![Hình 1. Một trăm lá thư, một đồng xu, hai con dấu. Hộp mực bên trái đủ đóng 74 lần.](figs/01-vi.svg)

## Oliver đặt mười bốn hộp mực

Gọi $X$ là số lần ra mặt ngửa trong một buổi tối. Các lần tung độc lập, mỗi lần ra mặt ngửa với xác suất $\frac12$. Vậy $X$ là một biến đếm nhị thức (chương 5), có kỳ vọng $50$ và phương sai $100\cdot\frac12\cdot\frac12=25$. Ta cần tìm xác suất để $X$ từ $75$ trở lên.

Bạn hãy tự đoán trước. Bốn lá thư thì ba lá "có lẽ có": phải đợi bao nhiêu năm mới gặp một buổi tối như thế?

Oliver không đoán. Cậu nhớ tới lời hứa của chương 4, chỉ cần kỳ vọng và phương sai là dùng được. Xác suất để lệch khỏi kỳ vọng ít nhất $d$ không vượt quá phương sai chia cho $d^2$. Đó là **bất đẳng thức Chebyshev**. Ở đây $d$ là $25$:

$$\frac{25}{25^2}=\frac1{25}=0{,}04$$

Nghĩa là nhiều nhất cứ $25$ buổi tối có một buổi. Trong một năm, số buổi như thế có thể lên đến $365\cdot0{,}04=14{,}6$. Oliver bèn viết giấy đặt thêm $14$ hộp mực.

Lời hứa ấy đúng. Nhưng lời hứa chỉ nói "nhiều nhất", và chẳng biết $X$ là cái gì. Lời hứa dành cho mọi biến ngẫu nhiên có kỳ vọng và phương sai này, nên phải đủ dè dặt cho cả trường hợp xấu nhất. Ta thì biết nhiều hơn thế. Ta biết cả bảng của $X$, và cả bảng nằm trên một chiếc móc áo.

## Những tấm thẻ ở xa nặng thêm

Có thể cộng xác suất của $75$, $76$, cứ thế cho đến $100$ được không? Cách ấy đúng, và máy tính của ông giữ kho làm được. Tính tay thì phải cộng $26$ số hạng, mà số hạng đầu tiên có tử số dài $24$ chữ số. Ta muốn tìm một thứ viết vừa trong một dòng.

Để có một trường hợp nhỏ, ta lấy lại những chiếc ô của truyện 9.1, với các thẻ $0{,}2$, $0{,}4$, $0{,}1$ và $0{,}3$ trên các mấu từ $0$ đến $3$. Xác suất có từ ba chiếc ô trở lên là bao nhiêu? Nhìn là thấy: $0{,}3$. Nhưng giả sử ta chỉ biết hàm số, và chỉ được thay một giá trị của $s$. Ta lấy $s=2$. Khi ấy mỗi tấm thẻ được nhân với thừa số của mình:

| Số $k$ | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Xác suất | 0,2 | 0,4 | 0,1 | 0,3 |
| Thừa số $2^k$ | 1 | 2 | 4 | 8 |
| Tích | 0,2 | 0,8 | 0,4 | 2,4 |

Tổng là $G(2)=3{,}8$. Các tích đều dương, nên tích cuối cùng không vượt quá cả tổng: $8$ lần xác suất cần tìm không quá $3{,}8$. Chia cho $8$ thì xác suất ấy không quá $0{,}475$. Điều này đúng, chỉ hơi thô.

Với biến đếm nào, mốc nào cũng làm được như vậy. Nếu $s$ lớn hơn $1$ thì các thừa số tăng dần từ mấu này sang mấu sau. Trên mọi mấu từ $a$ trở đi, thừa số ít nhất là $s^a$. Vậy riêng các tấm thẻ ở xa đã góp ít nhất $s^a$ lần xác suất của chúng, mà phần góp ấy không vượt quá cả tổng $G(s)$. **Xác suất để biến đếm từ $a$ trở lên không vượt quá**

$$\frac{G(s)}{s^a}\qquad\text{với mọi }s>1$$

Chọn $s$ nào là tùy ta. Con số không thể vượt qua như thế gọi là một **chặn trên**, và cách chặn phần ở xa này có tên là **bất đẳng thức Chernoff**.

![Hình 2. Những chiếc ô trước và sau khi nhân với thừa số ứng với s = 2. Thẻ ở xa nặng lên, nhưng không bao giờ nặng hơn cả tổng.](figs/02-vi.svg)

## Chọn s nào thì tốt nhất?

Một lần tung có móc áo $\frac12+\frac12s$. Một trăm lần tung độc lập có tích là $\left(\frac{1+s}2\right)^{100}$ (truyện 9.2). Lấy $s=2$:

$$\frac{1{,}5^{100}}{2^{75}}\approx\frac{4{,}07\cdot10^{17}}{3{,}78\cdot10^{22}}\approx0{,}0000108$$

Tức là khoảng $93\,000$ buổi tối mới có một buổi. Mỗi ngày một buổi tối thì phải hơn $250$ năm. Oliver rút lại giấy đặt hàng.

Rồi cậu muốn làm tốt hơn nữa. Nếu $s=2$ đã hay đến thế thì $s$ lớn hơn hẳn phải đẩy các tấm thẻ ở xa mạnh hơn. Cậu thay $s=10$ và được $0{,}11$, còn tệ hơn cả lời hứa của chương 4. Alice thử các giá trị ở giữa:

| $s$ | 1,5 | 2 | 3 | 4 | 10 |
|---|---:|---:|---:|---:|---:|
| Ít nhất bao nhiêu buổi mới có một | 3280 | 93 000 | 480 000 | 229 000 | 9 |

Cả năm con số đều đúng. Con số tốt nhất cho thấy chuyện này hiếm nhất, ứng với $s=3$.

![Hình 3. Chặn trên ứng với từng s. Mỗi vạch bên trái thấp hơn vạch ngay trên mười lần.](figs/03-vi.svg)

Vì sao lại là $3$? Số $s$ nhỏ thì hầu như không làm các thẻ ở xa nặng thêm. Số $s$ lớn thì lại quá tay. Với $s=10$, phần lớn sức nặng dồn về quanh mấu $91$, vượt xa cái mốc của ta, và vì thế $G(s)$ rất lớn. Số $s$ tốt nhất dồn sức nặng về đúng cái mốc của ta. Hãy nhìn một lần tung: sau khi nhân thừa số, mặt sấp nặng $\frac12$, mặt ngửa nặng $\frac12s$. Với $s=3$, đó là $1$ phần và $3$ phần. Một đồng xu cứ bốn lần tung thì trung bình ba lần ngửa sẽ có dáng vẻ như thế, và một trăm lần tung đồng xu ấy có kỳ vọng $75$. Ở truyện 9.4, thừa số làm ngọn đồi dời chỗ. Ở đây, thừa số dời tâm từ $50$ sang đúng $75$.

![Hình 4. Xanh: một trăm lần tung đồng xu cân đối. Cam: vẫn bảng ấy sau khi nhân thừa số ứng với s = 3 rồi chia cho tổng. Tâm nằm ở 75.](figs/04-vi.svg)

Đạo hàm cũng nói như vậy. (Bạn chưa biết ký hiệu $\ln$ thì cứ bỏ qua đoạn này.) Lôgarit $\ln$ là phép ngược của hàm mũ, biến tích thành tổng, và độ dốc của $\ln s$ là $\frac1s$. Một thương nhỏ nhất ở nơi lôgarit của thương nhỏ nhất. Ở đây lôgarit ấy là $100\ln(1+s)-75\ln s$ cộng một hằng số. Độ dốc bằng $0$ khi $\frac{100}{1+s}=\frac{75}s$. Từ đó $100s=75+75s$, nên $s=3$. Khi ấy chặn trên là $\frac{2^{100}}{3^{75}}\approx0{,}0000021$.

::: {.verse}
**Một trăm con dấu**

| Đồng xu rơi, ngó một hồi:
| Ngửa thì "có lẽ", sấp thôi lắc đầu.
| Trăm thư xếp lại cùng nhau,
| Mực vơi quá nửa, đêm thâu mất rồi.
| Trăm người còn đợi, than ôi,
| Sáng mai mới biết xu rơi mặt nào.
:::

## Hiếm đi nhanh đến mức nào

Sau đó ông giữ kho vẫn cho máy tính cộng các số hạng ở xa. Đây là ba câu trả lời cho ba mốc, cột cuối là của máy tính:

| Mốc | Lời hứa của chương 4 | Chặn trên tốt nhất | Đúng ra |
|---:|---:|---:|---:|
| 60 | 4 buổi một lần | 7,5 buổi một lần | 35 buổi một lần |
| 75 | 25 buổi một lần | 480 000 buổi một lần | 3 500 000 buổi một lần |
| 90 | 64 buổi một lần | $9{,}7\cdot10^{15}$ buổi một lần | $6{,}5\cdot10^{16}$ buổi một lần |

Lời hứa tính cả hai phía, quá ít mặt ngửa và quá nhiều mặt ngửa. Ở đây hai phía có khả năng như nhau, nên ta được chia đôi, và cột thứ hai thành $8$, $50$ và $128$ buổi. Vậy ở gần tâm, chặn trên mới chẳng hơn gì lời hứa cũ. Ra xa thì tốt hơn hẳn. Với mốc $75$, chặn trên mới lớn gấp chừng $7$ lần xác suất đúng. Lời hứa ghi trong bảng lớn gấp khoảng $142\,000$ lần, chia đôi rồi vẫn còn gấp khoảng $71\,000$ lần.

![Hình 5. Xác suất có từ a mặt ngửa trở lên, và hai chặn trên. Mỗi vạch bên trái thấp hơn vạch ngay trên một trăm lần.](figs/05-vi.svg)

Muốn hiểu vì sao, ta lấy nhiều thư hơn, và vẫn hỏi về ba phần tư số thư trở lên được "có lẽ có". Lời hứa cho $n$ lá thư là phương sai $\frac n4$ chia cho $\left(\frac n4\right)^2$, tức là $\frac4n$. Thư nhiều lên mười lần thì lời hứa chỉ nhỏ đi mười lần. Trong chặn trên mới, $n$ lá thư cho $\left(\frac{1+s}2\right)^n$ chia cho $s$ mũ $\frac34n$. Vậy mỗi lá góp một thừa số riêng, là $\frac{1+s}2$ chia cho $s^{3/4}$. Với $s=3$, thừa số này khoảng $0{,}877$. Thêm một lá thư là thêm một lần nhân với $0{,}877$. Với $100$ lá ta được $0{,}0000021$, còn với $1000$ lá ta được lũy thừa bậc mười của số ấy: phải chờ một số buổi dài $57$ chữ số mới mong gặp một lần.

## Buổi tối chỉ có một lần tung

Cái tích kia có được là nhờ tính độc lập. Một buổi tối, ông giữ kho mệt đến nỗi chỉ tung một lần cho cả trăm lá thư. Xét riêng từng lá thì xác suất được "có lẽ có" vẫn là $\frac12$. Nhưng giờ $X$ bằng $100$ hoặc $0$, và xác suất hết mực là $\frac12$. Vẫn được đi theo lối $\frac{G(s)}{s^a}$, có điều $G$ đã là hàm khác, $\frac12+\frac12s^{100}$. Với $a=75$, chẳng có $s$ nào cho chặn trên nhỏ hơn $\frac12$, vì chặn trên không thể nhỏ hơn xác suất đúng.

Hàm số cũng phải hữu hạn. Với những giá trị không đi theo nấc, người ta viết $s=e^t$ và chặn bằng $e^{-ta}M(t)$, theo cùng một suy nghĩ. Hội đồng thị trấn ở truyện 9.4 không có $M(t)$ hữu hạn khi $t>0$, nên cách này không cho chặn trên nào. Điều đó cũng phải: xác suất để hội đồng trả lời chậm hơn $1000$ ngày là một phần nghìn, chưa hiếm chút nào so với những số ở trên.

## Con đường đã đi

![Hình 6. Từ một lời hứa đến một chặn trên biết cả bảng.](figs/06-vi.svg)

Tối hôm ấy đồng xu ra $52$ mặt ngửa. Ông giữ kho treo móc áo của một trăm con dấu lên thanh treo rèm, cạnh những chiếc ô và cái chuông. Từ một hàm số, giờ ông đọc được xác suất, kỳ vọng và độ phân tán, nhân lên để có tổng, và ước lượng được những gì ở xa. Sang chương 10, chính chặn trên này sẽ cho biết bao nhiêu chuyến phà là đủ. Sang chương 11, những hàm sinh của chương này sẽ cho thấy vì sao hễ cộng nhiều phần nhỏ lại là gặp ngọn đồi. Còn với hội đồng thị trấn, tập P3 có một hàm họ hàng với $M(t)$, hữu hạn với mọi phân phối.

Alice đã dọn bàn xong, nhưng cô giữ lại tám tấm bìa ghi thừa số của hai con xúc xắc. Đặt chúng trước mặt một người chưa biết câu trả lời, liệu người ấy có tự tìm ra cặp thứ hai không?

## Bí mật toán học

> **Chặn trên cho biến đếm:** cho $X$ nhận các giá trị $0,1,2,\dots$ và có hàm sinh xác suất $G$. Với mọi $s>1$ và mọi $a$,
>
> $$\mathbb P(X\ge a)\le\frac{G(s)}{s^a}.$$
>
> **Chặn trên tổng quát (Chernoff):** với mọi biến ngẫu nhiên $X$ và mọi $t>0$,
>
> $$\mathbb P(X\ge a)\le e^{-ta}\,M_X(t).$$
>
> Số $t>0$ nào cũng cho một chặn trên đúng, và ta chọn $t$ để chặn trên nhỏ nhất. Nếu $M_X(t)$ vô hạn thì dòng này không nói được gì.
>
> **Nhiều lần tung:** cho $X$ là số mặt ngửa trong $n$ lần tung độc lập một đồng xu cân đối, và cho $a$ lớn hơn $\frac n2$, nhỏ hơn $n$. Cách chọn tốt nhất là $s=\dfrac a{n-a}$.

Cách đọc các ký hiệu: với $s=e^t$, chặn trên thứ nhất chính là chặn trên thứ hai cho một biến đếm. Lý do ở cả hai chỗ là một: từ $a$ trở đi, thừa số $e^{tX}$ ít nhất là $e^{ta}$, còn trước $a$ thì thừa số vẫn dương. Hàm họ hàng hữu hạn với mọi phân phối là $\mathbb E[e^{itX}]$ với đơn vị ảo $i$, gọi là hàm đặc trưng (P3, chương 6).

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Làm thẻ ở xa nặng thêm | Những chiếc ô với $s=2$ | Ước lượng phần ở xa mà khỏi cộng |
| Tự chọn $s$ | Cái bát có đáy ở số $3$ | Có chặn trên tốt nhất |
| Dời tâm | Ngọn đồi đi từ $50$ sang $75$ | Hiểu vì sao $s$ ấy tốt nhất |
| Mỗi lá thư một thừa số | Thêm một lần nhân $0{,}877$ | Thấy giá trị ở xa hiếm đi nhanh thế nào |
| Lời hứa của chương 4 | Mười bốn hộp mực của Oliver | Dùng khi chỉ biết kỳ vọng và phương sai |
| Hai điều kiện | Một lần tung cho tất cả, và hội đồng | Biết khi nào chặn trên không giúp được |

## Thử nghĩ xem

1. Một biến đếm có móc áo $e^{s-1}$, vậy đó là biến đếm Poisson có kỳ vọng $1$. Hãy lấy $s=4$ và tìm một chặn trên cho xác suất biến đếm này từ bốn trở lên.
2. Ông giữ kho có thể mua loại hộp rẻ hơn, đủ đóng $68$ lần. Ông chấp nhận một nghìn buổi tối thì một buổi thiếu mực. Hộp này có đủ tốt không? (Buổi tối thiếu mực là buổi có từ $69$ mặt ngửa trở lên. Số $s$ tốt nhất là $\frac{69}{31}$, và ở đó chặn trên khoảng $0{,}0006$.)
3. Thời gian chờ chuông có $M(t)=\frac1{1-3t}$ với $t<\frac13$. Hãy lấy $t=\frac4{15}$ và tìm một chặn trên cho xác suất phải chờ từ $15$ giờ trở lên. Xác suất đúng là $e^{-5}\approx0{,}007$. Hai kết quả có hợp nhau không?

::: {.answers}
**Lời giải.** 1. $G(4)=e^3\approx20{,}1$, và $4^4=256$. Xác suất không quá $\frac{20{,}1}{256}\approx0{,}078$. Giá trị đúng khoảng $0{,}019$. 2. Đủ. Xác suất không quá $0{,}0006$, dưới một phần nghìn, và giá trị đúng còn nhỏ hơn nữa. 3. $M\left(\frac4{15}\right)=\frac1{1-\frac45}=5$, và $e^{-15\cdot\frac4{15}}=e^{-4}\approx0{,}0183$. Chặn trên là $5\cdot0{,}0183\approx0{,}092$. Xác suất đúng nằm dưới số ấy, đúng như phải thế.
:::

## Ghi chú lịch sử

**Một bất đẳng thức mang tên người khác.** Bất đẳng thức này mang tên Herman Chernoff, người đã dùng trong một bài báo năm 1952. Chính ông lại ghi công cho một đồng nghiệp là Herman Rubin. Trong một cuộc trò chuyện in năm 1996, ông kể rằng sau khi ông vất vả với một chứng minh dài thì Rubin chỉ cho ông một chứng minh ngắn. Theo lời ông, chặn trên ấy "chắc chắn là của Rubin". Bản báo cáo đầu tiên có nhắc đến sự giúp đỡ của Rubin. Đến bài báo thì ông bỏ đi, vì thấy bước ấy quá hiển nhiên, và ông không ngờ chính nó làm ông nổi tiếng trong giới kỹ sư.

*Nguồn: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics", trang C, mục "Chernoff bound", MacTutor History of Mathematics, Đại học St Andrews.*
