---
title: Một chiếc taxi vàng, có lẽ thế
form: 2
quote: "Tôi có bảo là tôi đúng đâu. Tôi bảo là tôi chắc."
by: "Bác làm bánh, nhân chứng, thưa với ông quan tòa"
---

Luống hoa trước cửa tòa vốn có bốn mươi mốt bông tulip, sau đêm qua còn ba mươi tám. Một vệt bánh xe chạy ngang luống hoa. Ông quan tòa của tòa án việc nhỏ sáng nào cũng đếm tulip, nên ông lập hồ sơ ngay. Hình phạt thì đã định sẵn, như mọi thứ ở thị trấn này: hãng nào có xe cán hoa thì phải rửa hết bát đĩa sau bữa trưa mùa hè của tòa.

Mà lại có nhân chứng. Lúc ấy bác làm bánh đứng ở góc phố, giữa sương dày, và thấy một chiếc taxi quay đầu trên luống hoa. "Xe vàng," bác nói, "tôi chắc chắn." Ông quan tòa xử lâu năm, biết rằng ai nói chắc chắn thì phải đem đo. Vậy nên mùa thu trước, khi tối nào cũng có sương, ông đã thử bác suốt một tuần, vẫn ở góc phố ấy, rồi so lời bác với cuốn sổ. Cứ năm xe vàng thì bác gọi đúng bốn xe là vàng, cứ năm xe xanh thì bác gọi đúng bốn xe là xanh. Xe màu nào cũng vậy, năm lần bác đúng bốn.

Năm lần đúng bốn, Oliver nghĩ, thế thì xác suất xe vàng là $\frac45$. Cậu đã cầm bút viết giấy phạt gửi hãng Vàng. Có lẽ bạn cũng sẽ làm như cậu. Ông giám đốc hãng Vàng đã xắn tay áo lên rồi.

## Một trăm buổi tối

Alice hỏi: nếu xe màu xanh thì bác làm bánh có hay gọi là vàng không? "Năm lần có một lần," ông quan tòa đáp, "ta vừa nói xong." "Vâng," Alice nói, "nhưng xe xanh thì có bao nhiêu chiếc ạ?"

Có chín mươi chiếc. Cả thị trấn có 100 taxi, 10 vàng và 90 xanh. Như ở truyện trước, ta giả thiết rằng xe nào cũng có khả năng chạy qua như nhau. Bây giờ hãy tưởng tượng buổi tối ấy diễn ra một trăm lần, mỗi lần một chiếc xe khác chạy qua. Bác làm bánh đứng ở góc phố và gọi màu.

| Chiếc xe | Số xe | Bác nói vàng | Bác nói xanh |
|---|---:|---:|---:|
| Vàng | 10 | 8 | 2 |
| Xanh | 90 | 18 | 72 |
| Tất cả | 100 | 26 | 74 |

Trong mười xe vàng, bác nhận ra bốn phần năm, tức là $8$ xe. Trong chín mươi xe xanh, cứ năm xe bác gọi nhầm một xe là vàng, tức là $18$ xe.

![Hình 1. Một trăm buổi tối. Xe đóng khung màu cam là xe mà bác làm bánh gọi là vàng.](figs/01-vi.svg)

Ta biết bác đã nói vàng. Vậy cây thước gạch hết những tối bác nói xanh, còn lại $26$ tối. Trong đó $8$ tối xe vàng thật, $18$ tối xe màu xanh. Biết rằng bác làm bánh nói vàng, xác suất để chiếc xe màu vàng là

$$\frac8{26}=\frac4{13}\approx0{,}31.$$

Nói cách khác, nhiều phần đó vẫn là một chiếc xe xanh.

![Hình 2. 26 tối mà bác nói vàng, và chiếc xe đã chạy qua trong mỗi tối.](figs/02-vi.svg)

## Bốn phần năm đi đâu mất?

Bác làm bánh nhìn kém đi chăng? Không. Trong một trăm tối, bác đúng $8+72=80$ tối, y như ông quan tòa đã đo. Có điều hai câu trả lời của bác không đáng tin như nhau. Khi nói xanh, bác đúng $72$ lần trên $74$. Khi nói vàng, bác đúng $8$ lần trên $26$. Xe vàng ở đây hiếm, nên bác có ít dịp gọi đúng. Xe xanh thì nhiều, nên bác có nhiều dịp gọi nhầm.

Oliver đã đọc ngược một con số, như với tấm áp phích ở truyện trước. Số $\frac45$ là xác suất bác nói vàng, biết rằng xe màu vàng. Điều ông quan tòa cần là xác suất xe màu vàng, biết rằng bác nói vàng.

::: {.verse}
**Tiếng gọi ở góc phố**

| Xe vàng qua mười lượt,
| Gọi trúng tám, nhầm hai.
| Chín mươi xe xanh lướt,
| Mười tám xe gọi sai.
|
| Bác có nhầm cũng ít,
| Năm xe mới một xe.
| Nhưng đám xanh đông nghịt,
| "Xe vàng!" vang vỉa hè.
:::

Lời bác cũng không phải vô ích. Trước khi bác nói, xác suất xe vàng là $\frac1{10}$, bây giờ là khoảng $0{,}31$. Một người đứng trong sương đã làm nó tăng lên gấp ba. Chỉ là một số nhỏ đem nhân ba thì vẫn còn nhỏ.

## Đi dọc theo nhánh

Bảng trên đếm từng chiếc xe. Thay số xe bằng xác suất, ta cũng làm được như thế. Hãy vẽ một cái cây, mà sách giáo khoa gọi là sơ đồ hình cây. Đầu tiên chiếc xe chạy tới, sau đó bác làm bánh gọi màu, và trên mỗi nhánh ta ghi xác suất của nhánh ấy. Ở lớp nhánh thứ hai, các con số là xác suất có điều kiện: biết xe vàng, bác nói vàng với xác suất $\frac45$; biết xe xanh, với xác suất $\frac15$.

![Hình 3. Cái cây. Đi dọc theo nhánh thì nhân, gom các đầu nhánh cần tìm thì cộng.](figs/03-vi.svg)

Muốn đến đầu nhánh thì ta nhân. Trong tất cả các buổi tối, $\frac1{10}$ là tối có xe vàng, và $\frac45$ của phần ấy là tối bác gọi vàng. Xác suất để cả hai cùng xảy ra là $\frac1{10}\cdot\frac45=\frac8{100}$.

Đó là **công thức nhân xác suất**, và nó chẳng có gì mới. Gọi $A$ là "xe màu vàng", $B$ là "bác nói vàng". Truyện trước lấy phần còn lại chia cho trọng số của điều kiện, mà ở đây điều kiện là $A$:

$$\mathbb P(B\mid A)=\frac{\mathbb P(A\cap B)}{\mathbb P(A)}.$$

Nhân cả hai vế với $\mathbb P(A)$. Phân số biến mất, còn lại $\mathbb P(A)\,\mathbb P(B\mid A)=\mathbb P(A\cap B)$.

Vậy nói chung bác có hay nói vàng không? Có hai nhánh dẫn tới đó, và hai nhánh này xung khắc, vì không xe nào vừa vàng vừa xanh. Vậy ta cộng:

$$\frac1{10}\cdot\frac45+\frac9{10}\cdot\frac15=\frac8{100}+\frac{18}{100}=\frac{26}{100}.$$

Đó là **công thức xác suất toàn phần**: chia mọi khả năng thành các trường hợp xung khắc, không bỏ sót, tính xác suất trong từng trường hợp rồi cộng lại. Có thể có ba trường hợp, hai mươi trường hợp, hay cả một danh sách không có điểm dừng, như "mặt sáu đầu tiên ra ở lần gieo $1$, ở lần $2$, ở lần $3$" và cứ thế mãi.

![Hình 4. Mọi buổi tối là một hình vuông cạnh 1. Chiều ngang là màu xe, chiều cao là lời bác nói. Ở hai phần tô đậm bác nói vàng, diện tích 0,08 và 0,18. Ở hai phần tô nhạt bác nói xanh.](figs/04-vi.svg)

Bây giờ thì đảo ngược câu hỏi được rồi. Ông quan tòa cần $\mathbb P(A\mid B)$, xác suất xe vàng khi đã biết lời bác. Lần này điều kiện là $B$, nên ta chia cho $\mathbb P(B)$:

$$\mathbb P(A\mid B)=\frac{\mathbb P(A\cap B)}{\mathbb P(B)}=\frac{\mathbb P(A)\,\mathbb P(B\mid A)}{\mathbb P(B)}.$$

Ở tử số ta chỉ dùng công thức nhân xác suất, không thêm gì khác. Đó là **công thức Bayes**. Với bác làm bánh, tử số là $0{,}1\cdot0{,}8=0{,}08$, tức là một đầu nhánh. Mẫu số là $0{,}26$, tổng của hai đầu nhánh. Và $\frac{0{,}08}{0{,}26}=\frac4{13}$, đúng như trong bảng. Muốn dùng công thức, ta chỉ cần những số tìm được từ trước: có bao nhiêu xe vàng, và với mỗi màu bác nói vàng với xác suất bao nhiêu. Mẫu số thì tính ra từ các số ấy. Số $\frac1{10}$ gọi là xác suất tiên nghiệm, tức xác suất trước khi có chứng cứ. Số $\frac4{13}$ là xác suất hậu nghiệm, tức xác suất sau khi có chứng cứ.

## Ở một thị trấn khác, bác làm bánh đúng

Ai trả lời $\frac45$ là đã quên con số $\frac1{10}$. Nhưng có khi nào đáp số đúng là $\frac45$ không? Hãy để vẫn bác làm bánh ấy đứng ở những thị trấn khác.

| Số xe vàng trên 100 | Bác nói vàng, xe vàng thật | Bác nói vàng, thật ra xe xanh | Xác suất xe vàng, biết bác nói vàng |
|---:|---:|---:|---:|
| 1 | 0,8 | 19,8 | khoảng 0,04 |
| 10 | 8 | 18 | khoảng 0,31 |
| 20 | 16 | 16 | 1/2 |
| 50 | 40 | 10 | 4/5 |

Ở thị trấn có xe vàng nhiều bằng xe xanh thì Oliver đúng.

![Hình 5. Một nhân chứng ở bốn thị trấn. Thanh mảnh là xác suất trước khi bác nói, thanh dày là xác suất sau khi bác nói.](figs/05-vi.svg)

## Một nhân chứng khác

Hôm thứ năm, anh thắp đèn cũng đến tòa. Anh chẳng thấy gì hết, vì tối xảy ra vụ tulip anh bị cảm, nằm ở nhà. Nhưng những tối có sương khác thì anh đều đứng trên thang, nên ông quan tòa cũng đã đo cả anh. Cứ mười xe vàng thì anh gọi đúng chín, hơn bác làm bánh. Có điều sương pha ánh đèn làm cái gì cũng hơi vàng, và cứ mười xe xanh thì anh gọi ba xe là vàng. Giả sử một tối nào đó chỉ có mình anh làm chứng, và anh nói vàng. Lời anh đáng tin đến đâu? Bạn hãy cầm bút lên. Với nhân chứng nào cũng làm từng ấy bước.

| Bước | Câu hỏi | Vàng | Xanh |
|---|---|---:|---:|
| 1 | Trước khi có ai nói gì, mỗi màu có bao nhiêu xe? | 10 | 90 |
| 2 | Gặp xe màu này, anh nói vàng với xác suất bao nhiêu? | 9/10 | 3/10 |
| 3 | Nhân | 9 | 27 |
| 4 | Chia cho tổng 9 + 27 = 36 | 9/36 = 1/4 | 27/36 = 3/4 |

Anh nhận ra nhiều xe vàng hơn bác làm bánh, vậy mà lời anh lại kém đáng tin hơn: $\frac14$, trong khi của bác là $0{,}31$. Ở bước 2, số thứ hai cũng quan trọng như số thứ nhất. Người thấy cái gì cũng bảo vàng thì tiếng "vàng" của người ấy chẳng cho ta biết bao nhiêu.

![Hình 6. Tiếng "vàng" của từng nhân chứng đáng giá bao nhiêu. Mỗi con số đếm số tối trong một trăm tối.](figs/06-vi.svg)

Bốn bước ấy được làm hằng ngày ở những nơi mà chuyện hệ trọng hơn mấy bông tulip. Một xét nghiệm tìm một căn bệnh hiếm. Trong 1000 người có 20 người mắc bệnh, và cứ một trăm người bệnh thì xét nghiệm báo được $95$. Cứ một trăm người khỏe thì nó báo nhầm $5$. Như vậy $19$ người bệnh nhận được giấy báo, và $49$ người khỏe cũng nhận được. Ai nhận giấy báo thì mắc bệnh với xác suất $\frac{19}{68}\approx0{,}28$. Vì thế người ta không dừng ở đó mà xét nghiệm thêm lần nữa. Bản thân xét nghiệm thì tốt: trong $932$ người không nhận giấy báo, chỉ một người mắc bệnh.

![Hình 7. Vẫn phép tính ấy, với 1000 người và một xét nghiệm.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ một nhân chứng đến một xác suất.](figs/08-vi.svg)

Ông quan tòa cho chép bốn bước vào mặt trong nắp bàn, để lần nào mở bàn tìm búa ông cũng thấy:

::: {.verse}
**Dành cho mọi nhân chứng**

| Nghe nhân chứng, chớ vội tin,
| Mỗi màu, trước lúc người nhìn, mấy xe?
| Mỗi màu, mười chiếc ngang hè,
| Mấy lần ta sẽ được nghe tiếng "vàng"?
| Nhân rồi cộng cả đôi đàng,
| Xem trong tổng ấy phần vàng là bao.
:::

Bản án được đọc hôm thứ sáu. Sau bữa trưa có $26$ cái đĩa, mỗi cái ứng với một tối mà bác làm bánh sẽ nói vàng. Hãng Xanh rửa $18$ cái, hãng Vàng rửa $8$ cái. Hai bên đều kêu ca, và ông quan tòa lấy đó làm bằng chứng rằng mình đã xử công bằng. Ai thật sự đã cán qua luống tulip thì không bao giờ có người biết.

Trong lúc mọi người rửa đĩa, bác làm bánh nhìn ra cửa sổ. Ngọn đèn của khách sạn đang sáng, và trên bức tường bên dưới có con mèo ngồi. "Hễ con mèo ngồi đó là đèn sáng," bác nói, "tôi chắc chắn." Hai việc ấy có liên quan gì đến nhau không, và làm sao mà biết được?

## Bí mật toán học

> **Công thức nhân xác suất:** nếu $\mathbb P(A)>0$ thì $\mathbb P(A\cap B)=\mathbb P(A)\,\mathbb P(B\mid A)$.
>
> **Công thức xác suất toàn phần:** cho $A_1,A_2,\dots$ là hữu hạn hoặc đếm được các biến cố đôi một xung khắc, gộp lại gồm mọi trường hợp, mỗi biến cố có xác suất lớn hơn $0$. Khi ấy $\mathbb P(B)=\mathbb P(A_1)\,\mathbb P(B\mid A_1)+\mathbb P(A_2)\,\mathbb P(B\mid A_2)+\cdots$ với mọi biến cố $B$.
>
> **Công thức Bayes:** nếu thêm $\mathbb P(B)>0$ thì $\mathbb P(A_i\mid B)=\dfrac{\mathbb P(A_i)\,\mathbb P(B\mid A_i)}{\mathbb P(B)}$ với mỗi trường hợp $A_i$.

Hãy đọc công thức cuối từ phải sang trái. $\mathbb P(A_i)$ cho biết trước đó ta tin trường hợp ấy đến đâu, $\mathbb P(B\mid A_i)$ cho biết trường hợp ấy giải thích điều ta thấy tốt đến đâu, còn $\mathbb P(B)$ là tổng qua mọi trường hợp, lấy từ công thức đứng trước. "Đếm được" nghĩa là có thể đánh số $1,2,3$ và cứ tiếp như vậy, kể cả khi không có số cuối. Mỗi trường hợp phải có xác suất lớn hơn $0$ vì không ai chia được cho $0$. Trường hợp có xác suất $0$ chẳng thêm gì vào tổng, nên cứ bỏ ra.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Công thức nhân xác suất | Đi dọc theo một nhánh cây | Xác suất để hai việc cùng xảy ra |
| Xác suất toàn phần | Hai nhánh cùng dẫn đến tiếng "Xe vàng!" | Tính xác suất của việc có thể xảy ra theo nhiều đường |
| Công thức Bayes | 8 cái đĩa cho xe vàng, 18 cái cho xe xanh | Đảo ngược câu hỏi |
| Xác suất trước chứng cứ | Một bác làm bánh ở bốn thị trấn | Không quên rằng có những thứ rất hiếm |
| Bốn bước | Mặt trong nắp bàn của ông quan tòa | Mọi nhân chứng, mọi xét nghiệm |

## Thử nghĩ xem

1. Một tối tháng sáu có sương, ai đó lái xe cán lên khóm hoa hồng, và lần này chỉ có chị đưa thư làm chứng. Cứ mười xe vàng thì chị gọi bảy xe là vàng, cứ mười xe xanh thì chị gọi một xe là vàng. Chị nói xe màu vàng. Xác suất để đó là xe vàng bằng bao nhiêu? Lời chị có đáng tin hơn lời anh thắp đèn không?
2. Khi bác làm bánh nói xanh, bác gần như luôn đúng. Vì sao đó chưa phải là lời khen cho đôi mắt của bác?
3. Ở một thị trấn không có xe vàng nào, lời "xe vàng" của bác làm bánh đáng giá bao nhiêu? Công thức nói gì, còn bạn nói gì?

::: {.answers}
**Lời giải.** 1. Có 10 xe vàng và 90 xe xanh. Bảy xe vàng và chín xe xanh làm chị nói vàng, nên xác suất là $\frac7{16}\approx0{,}44$. Lời chị đáng tin hơn, dù chị bỏ sót nhiều xe vàng hơn anh, vì chị ít khi gọi xe xanh là vàng. 2. Trong một trăm xe có chín mươi xe xanh. Ai nhắm mắt mà lúc nào cũng nói xanh thì mười lần cũng đúng chín. Lời bác làm bánh nâng con số ấy lên $\frac{72}{74}\approx0{,}97$. 3. Bước 1 cho số $0$, mà $0$ nhân với số nào cũng bằng $0$. Bác có nói gì thì xác suất vẫn là $0$. Nếu ở đó nhiều nhân chứng giỏi đều nói vàng, ta nên ngờ rằng số $0$ ban đầu đã sai. Riêng công thức thì không bao giờ ngờ số ấy.
:::

## Ghi chú lịch sử

**Tập giấy để lại.** Thomas Bayes là mục sư ở Tunbridge Wells, nước Anh, mất năm 1761. Công thức mang tên ông chưa được in khi ông còn sống. Một người bạn là Richard Price tìm thấy một bài luận "trong giấy tờ của ông Bayes, người bạn đã khuất của chúng ta" và gửi đến Hội Hoàng gia, vì theo ông bài ấy "rất có giá trị". Bài luận hỏi: biết một biến cố đã xảy ra bao nhiêu lần và không xảy ra bao nhiêu lần, làm sao đánh giá được xác suất của nó? Bài được in năm 1764.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Thomas Bayes", MacTutor.*

**Chiếc taxi trong phòng thí nghiệm.** Các nhà tâm lý học đã đưa một câu hỏi về taxi cho hàng trăm người. Trong câu hỏi ấy, cứ một trăm taxi thì $85$ chiếc màu xanh lá và $15$ chiếc màu xanh lam, và một nhân chứng cứ một trăm lần thì đúng $80$ nói rằng xe màu xanh lam. Đáp số là $\frac{12}{12+17}\approx0{,}41$. Trong một nghiên cứu năm 1981, sinh viên được yêu cầu vừa nghĩ vừa nói ra thành lời. Một người thấy hai con số ấy là hai thứ "không thể nào ghép lại với nhau". Một người khác bắt đầu từ con số $80$ phần trăm rồi đi đến "chừng ba phần tư".

*Nguồn: A. D. Well và các cộng sự, "Probability Estimation and the Use and Neglect of Base-Rate Information", báo cáo kỹ thuật, 1981, ERIC ED286759.*
