---
title: Giờ bạn đã biết một chút
form: 2
quote: "Tôi chỉ gạch tên những ai vắng mặt. Những người còn lại trông đáng ngờ hơn thì cũng không phải tại tôi."
by: "Viên thư ký tòa án, tay lau cây thước"
---

Cái búa của ông quan tòa bọc nỉ, để không ai trong phòng xử phải giật mình. Sáng thứ ba, cái búa ấy không còn. Không có búa thì tòa án việc nhỏ không mở cửa được. Ngoài hành lang đã có hai người hàng xóm và một cây dù, một ông bị chửi là đồ củ cải, và vụ chiếc bánh ngọt không cánh mà bay. Ông quan tòa già, nhỏ người và rất kỹ tính. Ông biết cái búa ở đâu: ông để quên nó trên taxi.

Tối hôm trước ông đi taxi về nhà, sương dày đến nỗi ông cúi chào một cột đèn. Chiếc xe thế nào ông không nhìn ra, nên cũng không biết hỏi ai. Cả thị trấn có 100 chiếc taxi. Chín mươi chiếc màu xanh là của hãng Xanh, mười chiếc màu vàng là của hãng Vàng. Hãng nào giữ đồ khách bỏ quên ở văn phòng hãng ấy, mà hai văn phòng lại nằm ở hai đầu thị trấn. Cô bé Alice và cậu Oliver hôm ấy theo giáo sư Abel đến thăm tòa, bèn nhận chạy đi tìm. Nhưng chạy về đầu nào trước?

## Bảy mươi nét gạch

Trước hết, hai bạn nói rõ những gì có thể xảy ra: đó là một trong 100 chiếc taxi. Ông quan tòa đã lên chiếc đầu tiên chạy tới, và không ai thấy có lý do gì để chiếc này dễ gặp hơn chiếc kia. Vậy mỗi chiếc được đặt một trọng số như nhau, $\frac1{100}$. Đây là một giả thiết. Nếu xe vàng lúc nào cũng đỗ chờ trước cửa tòa thì giả thiết ấy hỏng. Còn nếu chấp nhận nó, xác suất để chiếc xe màu vàng là $\frac{10}{100}$.

"Đèn trên nóc xe hình tròn," ông quan tòa chợt nhớ ra.

Viên thư ký có một cuốn sổ ghi mọi chiếc taxi, cả hình dáng cái đèn.

| Taxi | Đèn tròn | Đèn vuông | Tất cả |
|---|---:|---:|---:|
| Vàng | 6 | 4 | 10 |
| Xanh | 24 | 66 | 90 |
| Tất cả | 30 | 70 | 100 |

Viên thư ký lấy thước, gạch hết những xe đèn vuông. Bảy mươi chiếc bị gạch, còn lại ba mươi.

![Hình 1. 100 chiếc taxi của thị trấn. Mười chiếc màu vàng đứng ở hàng đầu.](figs/01-vi.svg)

![Hình 2. Vẫn những chiếc xe ấy, sau khi ông quan tòa nhớ ra cái đèn tròn. Còn ba mươi chiếc, trong đó sáu chiếc màu vàng.](figs/02-vi.svg)

Trong ba mươi chiếc có sáu chiếc vàng, nên xác suất xe vàng bây giờ là $\frac6{30}=\frac15$. Con số ấy gấp đôi lúc đầu, dù viên thư ký vừa gạch mất bốn xe vàng. Bên xanh mất nhiều hơn: sáu mươi sáu trong chín mươi chiếc.

Còn các trọng số thì sao? Mỗi chiếc trong ba mươi chiếc vẫn nặng $\frac1{100}$, cộng lại chỉ được $\frac{30}{100}$. Nhưng nếu tin vào trí nhớ của ông quan tòa thì chiếc xe cần tìm chắc chắn nằm trong số ấy, mà xác suất của mọi điều có thể xảy ra thì phải cộng lại bằng $1$. Vậy ta chia mỗi trọng số cho tổng các trọng số còn lại. Từ $\frac1{100}$ ta được $\frac1{100}:\frac{30}{100}=\frac1{30}$.

![Hình 3. Trọng số trước và sau. Bỏ phần xe đèn vuông đi, rồi phóng phần còn lại cho dài bằng 1 như cũ.](figs/03-vi.svg)

Con số mới ấy gọi là **xác suất có điều kiện**. Gọi $A$ là biến cố "xe màu vàng", $B$ là biến cố "đèn hình tròn". Chữ $\mathbb P$ là chữ đầu của "probability", nghĩa là xác suất. Ta viết $\mathbb P(A\mid B)$, đọc là "xác suất của $A$, biết rằng $B$ xảy ra". Biến cố $A\cap B$ là "xe vàng và đèn tròn". Khi ấy

$$\mathbb P(A\mid B)=\frac{\mathbb P(A\cap B)}{\mathbb P(B)}=\frac{6/100}{30/100}=\frac15.$$

Trên tử là phần còn lại của $A$, dưới mẫu là tất cả những gì còn lại.

## Chiếc bánh và bốn kẻ tình nghi

Khi các trọng số bằng nhau thì đếm cũng được. Nhưng chúng không nhất thiết bằng nhau, và vụ chiếc bánh ngọt trong bếp của tòa cho thấy điều đó. Viên thư ký lập danh sách những ai đã lảng vảng gần chiếc bánh, bên cạnh mỗi tên ghi mức độ ông nghi ngờ.

| Kẻ tình nghi | Trọng số hôm thứ hai | Sau tin về con mèo | Chia cho tổng |
|---|---:|---:|---:|
| Con mèo | 1/2 | gạch | |
| Người gác cửa | 1/4 | 1/4 | 1/2 |
| Chính viên thư ký | 1/8 | 1/8 | 1/4 |
| Oliver | 1/8 | 1/8 | 1/4 |
| Tổng | 1 | 1/2 | 1 |

Rồi có người báo rằng suốt đêm ấy con mèo bị nhốt trong phòng lưu trữ. Viên thư ký gạch tên con mèo và chia cho $\frac12$. Lúc ấy Oliver đứng bên cửa sổ, hai tay đút túi, chẳng làm gì cả, và trong lúc cậu chẳng làm gì, mức độ nghi ngờ cậu tăng gấp đôi, từ $\frac18$ lên $\frac14$. Cậu phản đối. Nhưng có ai buộc cho cậu thêm tội gì đâu. Trước kia người gác cửa đáng ngờ gấp đôi Oliver, bây giờ vẫn gấp đôi. Nếu đếm đầu người thì sẽ sai: còn ba người, nhưng xác suất của mỗi người không phải là $\frac13$.

![Hình 4. Danh sách vụ chiếc bánh, trước và sau khi con mèo được tha. Các thanh còn lại đều dài ra gấp 2.](figs/04-vi.svg)

::: {.verse}
**Hai giọng nói giữa phòng xử**

| Ai không dính líu, gạch đi,
| Người còn trong sổ cân thì nặng lên.
|
| Tôi bên cửa sổ đứng yên,
| Mèo vừa vô tội, tôi liền gấp đôi.
:::

## Tấm áp phích của hãng Vàng

Oliver muốn làm việc gì có ích hơn, bèn chạy đi. Đến góc phố đầu tiên cậu dừng lại trước một tấm áp phích: *Cứ mười xe của hãng Vàng thì sáu xe có đèn tròn!* Sáu trên mười, cậu nghĩ, thế là quá nửa. Đèn tròn thì chắc là xe vàng rồi. Cậu quay ngoắt, chạy về phía hãng Vàng.

Tấm áp phích nói thật. Có điều nó trả lời một câu hỏi khác.

| Câu hỏi | Tính trên những xe nào | Số xe vàng đèn tròn trong đó | Xác suất |
|---|---|---:|---:|
| Biết xe vàng, hỏi đèn có tròn không? | 10 xe vàng | 6 | 6/10 |
| Biết đèn tròn, hỏi xe có vàng không? | 30 xe đèn tròn | 6 | 6/30 |

Cả hai lần vẫn là sáu chiếc xe ấy. Ở câu hỏi đầu, chúng là sáu trên mười, ở câu hỏi sau là sáu trên ba mươi. Vậy $\mathbb P(B\mid A)$ và $\mathbb P(A\mid B)$ là hai số khác nhau, ai lẫn số này với số kia thì chạy nhầm về đầu kia thị trấn. Alice đuổi kịp cậu ở chân cầu.

![Hình 5. Vẫn sáu chiếc xe ấy giữa hai đám đông. Bên trái là đám xe vàng, bên phải là đám xe đèn tròn. Sáu chiếc ấy được đóng khung màu cam.](figs/05-vi.svg)

## Cái chuông

Trong lúc đó ông quan tòa nhớ thêm một điều nữa: xe có chuông. Trong ba mươi xe đèn tròn có mười hai xe có chuông, và ba xe trong số ấy màu vàng. Vậy xác suất bây giờ là $\frac3{12}=\frac14$. Nếu ông nhớ ra cái chuông trước thì có khác đi không? Cả thị trấn có $30$ xe có chuông, trong đó $5$ xe vàng. Ba mươi xe này không phải là ba mươi xe đèn tròn. Chỉ mười hai xe có cả hai thứ.

| Ông nhớ được | Số xe còn lại | Số xe vàng | Xác suất xe vàng |
|---|---:|---:|---:|
| chưa nhớ gì | 100 | 10 | 1/10 |
| cái đèn | 30 | 6 | 1/5 |
| cái đèn, rồi cái chuông | 12 | 3 | 1/4 |
| cái chuông | 30 | 5 | 1/6 |
| cái chuông, rồi cái đèn | 12 | 3 | 1/4 |

![Hình 6. Hai con đường dẫn đến cùng mười hai chiếc xe. Dọc đường các xác suất khác nhau, đến cuối thì bằng nhau.](figs/06-vi.svg)

Cuối cùng vẫn là mười hai chiếc xe ấy. Biết $B$ rồi biết thêm $C$ cũng như biết ngay $B\cap C$. Ta cứ làm tiếp được như vậy vì sau mỗi lần gạch, ta lại có một bảng xác suất hợp lệ: không số nào nhỏ hơn $0$, tổng bằng $1$, và xác suất của các biến cố xung khắc thì được cộng. Mọi quy tắc của Chương 1 vẫn dùng được. Chẳng hạn khi đã biết đèn tròn và có chuông, xác suất xe màu xanh là $1-\frac14=\frac34$.

## Vật trong nắm tay

"Biết rằng $B$ xảy ra" có nghĩa là $B$ phải xảy ra trước hay không? Ở tòa, khi hai người cùng muốn nói trước, họ rút thẻ trong một cái túi có ba thẻ đỏ và hai thẻ xanh. Alice rút một thẻ, nắm chặt trong tay. Chưa ai thấy nó, xác suất thẻ ấy đỏ là $\frac35$. Rồi Oliver rút một trong bốn thẻ còn lại và giơ lên. Thẻ đỏ.

Có $5\cdot4=20$ cách rút lần lượt hai thẻ, cách nào cũng nặng như nhau. Bao nhiêu cách có thẻ thứ hai đỏ? Nó có thể là một trong ba thẻ đỏ, và trước nó, thẻ nào trong bốn thẻ kia cũng có thể được rút. Vậy có $3\cdot4=12$ cách. Trước mỗi thẻ đỏ ấy có thể là một trong hai thẻ đỏ kia, nên trong số đó có $3\cdot2=6$ cách mà thẻ đầu cũng đỏ. Vậy xác suất thẻ của Alice màu đỏ bây giờ là $\frac6{12}=\frac12$. Trong nắm tay cô không có gì thay đổi. Cái thay đổi là điều mọi người biết, và họ biết được nhờ một việc xảy ra sau.

![Hình 7. Cả 20 cách rút hai thẻ. Điều kiện giữ lại mười hai cách có thẻ thứ hai màu đỏ. Chữ đ là thẻ đỏ, chữ x là thẻ xanh.](figs/07-vi.svg)

Viên thư ký có một ước muốn không thành. Để hồ sơ được đầy đủ, ông muốn biết xác suất xe vàng, biết rằng đèn hình tam giác. Không xe nào có đèn như thế. Cây thước gạch hết cả trăm chiếc, tổng còn lại là $0$, mà không ai chia cho $0$ được. Muốn viết $\mathbb P(A\mid B)$ thì phải có $\mathbb P(B)>0$. Có những điều kiện xác suất $0$ mà ta vẫn gán được nghĩa, nhưng phải dùng công cụ khác, ở Chương 8.

## Con đường đã đi

![Hình 8. Từ một bảng các trường hợp đến một xác suất biết nhiều hơn một chút.](figs/08-vi.svg)

Viên thư ký treo một bản sao tấm áp phích trong phòng xử để nhắc mọi người. Bên dưới ông viết mấy dòng chữ nhỏ:

::: {.verse}
**Sáu trên bao nhiêu?**

| Xe vàng mười chiếc qua đây,
| Sáu đèn tròn, bốn chiếc này thì vuông.
| Đèn tròn ba chục qua đường,
| Vẫn xe vàng ấy, khiêm nhường sáu xe.
| Ai đem sáu chiếc ra khoe,
| Hỏi xem trong mấy chục xe hẵng mừng.
:::

Ba phần tư nghiêng về phía xe xanh, nên hai bạn chạy đến hãng Xanh trước. Cái búa không có ở đó. Nó nằm bên hãng Vàng, trong một ngăn kéo đầy găng tay. Dù vậy, chạy đến hãng Xanh trước vẫn là quyết định đúng. Hai văn phòng xa như nhau, và với những gì biết được lúc sáng thì nên bắt đầu ở hãng Xanh. Một phần tư đâu phải là không, và lần này đúng vào phần tư ấy.

Buổi trưa tòa mở cửa, và vụ đầu tiên lại là chuyện taxi. Trong sương có người thấy một chiếc xe cán qua luống hoa. Người ấy cứ năm lần thì nhìn đúng bốn, và bảo rằng xe màu vàng. Một cái đèn tròn đã làm xác suất xe vàng tăng gấp đôi, vậy một nhân chứng như thế làm được đến đâu?

## Bí mật toán học

> **Xác suất có điều kiện:** cho biến cố $B$ có $\mathbb P(B)>0$. Xác suất có điều kiện của biến cố $A$, biết $B$ xảy ra, là $\mathbb P(A\mid B)=\dfrac{\mathbb P(A\cap B)}{\mathbb P(B)}$.
>
> **Với một bảng trọng số:** gạch mọi trường hợp nằm ngoài $B$, rồi chia mỗi trọng số còn lại cho tổng các trọng số còn lại.
>
> **Kết quả vẫn là một xác suất:** khi giữ $B$ cố định, các số $\mathbb P(A\mid B)$ tuân theo cả ba quy tắc của xác suất: không số nào nhỏ hơn $0$, tổng bằng $1$, và với các biến cố xung khắc thì được cộng. Vì thế $\mathbb P(\text{không }A\mid B)=1-\mathbb P(A\mid B)$.
>
> **Hai điều kiện:** biết $B$ rồi biết thêm $C$ thì được $\mathbb P(A\mid B\cap C)$, theo thứ tự nào cũng vậy, miễn là $\mathbb P(B\cap C)>0$.
>
> **Chú ý:** nói chung $\mathbb P(A\mid B)$ và $\mathbb P(B\mid A)$ khác nhau.

Vạch đứng đọc là "biết rằng". Nó không phải là phép chia: bên trái là điều ta hỏi, bên phải là điều ta biết. Dấu $\cap$ có nghĩa là cả hai biến cố cùng xảy ra.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\mathbb P(A\mid B)$ | Cây thước gạch qua bảy mươi chiếc taxi | Nói mình chắc đến đâu sau khi biết thêm một điều |
| Chia cho tổng còn lại | Oliver bên cửa sổ, đáng ngờ gấp đôi | Tính khi các trọng số không bằng nhau |
| $\mathbb P(A\mid B)\ne\mathbb P(B\mid A)$ | Tấm áp phích: sáu trên mười, sáu trên ba mươi | Nhận ra một con số trả lời câu hỏi nào |
| Biết $B$ rồi biết $C$ | Cái đèn và cái chuông | Lần lượt dùng từng thông tin |
| Điều kiện là điều ta biết | Tấm thẻ trong nắm tay | Từ việc xảy ra sau, suy ra điều về việc xảy ra trước |

## Thử nghĩ xem

1. Giả sử ông quan tòa nhớ rằng đèn hình vuông. Khi ấy xác suất xe vàng là bao nhiêu, và vì sao nó nhỏ hơn $\frac1{10}$?
2. Có người bảo: "Biết thêm một điều thì cái ta đang ngờ chỉ có thể dễ xảy ra hơn, ít ra là không kém đi." Trường hợp nào trong truyện cho thấy câu ấy sai?
3. Nếu mọi thứ trong $B$ đều nằm trong $A$ thì $\mathbb P(A\mid B)$ bằng bao nhiêu? Còn nếu $A$ và $B$ không có gì chung?

::: {.answers}
**Lời giải.** 1. Có 70 xe đèn vuông, trong đó 4 xe vàng. Vậy xác suất là $\frac4{70}=\frac2{35}\approx0{,}057$. Đèn tròn hay gặp ở xe vàng và ít gặp hơn ở xe xanh, nên đèn vuông là lý do để nghĩ đến xe xanh. 2. Tấm thẻ trong tay Alice: sau khi Oliver rút được thẻ đỏ, xác suất thẻ ấy đỏ giảm từ $\frac35$ xuống $\frac12$. Tin về con mèo cũng làm con mèo hết đáng ngờ, xuống đến $0$. 3. Trường hợp đầu, mọi thứ còn lại đều nằm trong $A$, xác suất bằng $1$. Trường hợp sau, không còn lại gì của $A$, xác suất bằng $0$.
:::

## Ghi chú lịch sử

**Vạch đứng.** Ý tưởng có trước, ký hiệu có sau. Năm 1931 Harold Jeffreys viết $P(p\mid q)$ để chỉ xác suất của mệnh đề $p$ khi có dữ liệu $q$. Trước đó ông dùng dấu hai chấm, còn những người đi trước ông ở Cambridge dùng dấu gạch chéo. Năm 1933 Andrei Kolmogorov, người đặt ra ba quy tắc của xác suất, viết điều kiện nhỏ lại và đặt thấp xuống, ở chân chữ $P$: $P_B(A)$. Năm 1937 Harald Cramér cũng viết như thế và gọi đó là "xác suất tương đối". Vạch đứng trở nên quen thuộc nhờ cuốn giáo trình năm 1950 của William Feller.

*Nguồn: Jeff Miller, "Earliest Uses of Symbols in Probability and Statistics", MacTutor.*
