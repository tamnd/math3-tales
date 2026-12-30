---
title: Rửa cổng xong, tìm lại con số
form: 2
quote: "Cổng sạch bong rồi. Chỉ phiền một nỗi, cổng nào làm gì thì cũng trôi theo xà phòng mất."
by: "Bác đo đất, sau buổi tổng vệ sinh"
---

Bác đo đất chỉ có ý tốt. Buổi tối, khi bọn trẻ đã ngủ, bác đem rửa hết các cánh cổng trong sảnh, và bác dùng loại xà phòng mạnh. Bây giờ cổng nào cũng bóng loáng, nhưng chẳng cổng nào còn con số. Chìa khóa của giáo sư vẫn nằm trên bàn, cạnh cỗ bài, bốn cái ống hút và đồng xu.

Thế là phải tìm lại các con số. Con số trên mỗi cánh cổng là một định thức. Độ lớn cho biết qua cổng thì mảnh đất rộng gấp mấy lần, còn dấu cho biết trái và phải có bị đổi chỗ hay không. Trang này có ba thí nghiệm, mười câu đố và một bảng để tra lại cả chương. Sau đó vẫn còn một cánh cổng.

## Phòng thí nghiệm

### Đặt làm một thửa ruộng

Người ta viết thư cho bác đo đất và đặt ruộng theo con số. Mỗi thửa ruộng có hai cạnh cho trước, là hai mũi tên $(a,c)$ và $(b,d)$, và con số của thửa ruộng là $ad-bc$. Việc của bạn là dựng một thửa ruộng cho từng đơn trong năm đơn đặt hàng. Với mỗi thửa, hãy đoán con số trước, rồi mới tính.

::: {.play #field-maker}
![Mảnh vườn của truyện 7.1, hai cạnh là (3, 1) và (1, 2)](figs/01-vi.svg)

**Đặt làm một thửa ruộng.** Ba đơn đầu là các con số $5$, $7$ và $-6$. Đơn thứ tư là một thửa ruộng không có ngọn cỏ nào dù có hai cạnh hẳn hoi. Đơn cuối là một thửa ruộng rộng đúng $1$ ô mà cạnh nào cũng dài hơn $3$. Chơi trên giấy thì cần hai người, giấy kẻ ô và hai cây bút chì, và hai người thay nhau nhận đơn. Người đến lượt đặt hai cây bút chì từ một mắt lưới đến hai mắt lưới khác để làm hai cạnh. Người kia tính $ad-bc$. Thửa ruộng đúng đơn thì người dựng được một điểm. Nếu chưa đúng, người dựng được dời một cây bút chì một lần, rồi tính lại. Vẫn chưa đúng thì không có điểm. Xong đơn thứ năm, chơi lại cả năm đơn, lần này người kia đi trước. Ai nhiều điểm hơn thì thắng, bằng điểm thì hòa.
:::

Đơn cuối cùng nghe như không thể làm được, vì ô vuông nhỏ có diện tích $1$ thì cạnh cũng chỉ dài $1$. Nhưng ruộng được phép nghiêng. Diện tích phụ thuộc vào chiều cao tính từ cạnh thứ nhất, và hai cạnh dài có thể nằm sát nhau đến mức gần như không còn chiều cao.

### Cỗ bài và ống hút

Thí nghiệm này chỉ cần những thứ có sẵn trong bếp. Bạn lấy một cỗ bài, bốn cái ống hút và một sợi dây. Hai ống dài $10$ xăng-ti-mét, hai ống dài $6$ xăng-ti-mét. Xỏ dây qua cả bốn ống rồi buộc lại, để chúng làm thành một hình chữ nhật trên bàn. Dựng cỗ bài bên cạnh, quay mép mỏng về phía mình.

Bây giờ hãy đẩy cả hai. Đẩy cỗ bài cho mỗi lá trượt một chút trên lá nằm dưới. Rồi đẩy khung ống hút cho nghiêng đi, và đẩy tiếp đến khi khung nằm bẹp. Ở cỗ bài, cái gì vẫn như cũ? Ở cái khung, cái gì vẫn như cũ?

![Hình 2. Ở trên, cỗ bài trước và sau khi đẩy. Ở dưới, khung ống hút khi cao 6, cao 3 và cao 0.](figs/02-vi.svg)

| Thứ bị đẩy | Cái gì vẫn như cũ | Cái gì khác đi |
|---|---|---|
| Cỗ bài | Bề ngang và chiều cao của mặt bên, nên cả diện tích | Mép nghiêng dài ra |
| Cái khung | Bốn độ dài $10$, $6$, $10$, $6$ | Diện tích đi từ $60$ xuống $30$ rồi xuống $0$ |

Cỗ bài cho thấy điều luật thứ nhất và điều luật thứ hai của truyện 7.2 cùng làm việc: cộng thêm vài lần cạnh này vào cạnh kia thì định thức giữ nguyên. Cái khung cho thấy vì sao chỉ biết độ dài các cạnh thì không ai tính được thửa ruộng rộng bao nhiêu.

### Cái ao sau cánh cổng

Một cái ao rộng $80$ gang vuông nằm trên tấm ván $20$ nhân $20$ gang. Tấm ván đi qua cổng, và cái ao đi theo. Ở bên kia, mặt nước rộng bao nhiêu? Bạn hãy đoán trước khi mở cổng. Sau đó đặt lưới ô vuông nhỏ lên ao, rồi cho các ô nhỏ dần.

::: {.play #pond-gate}
![Cái ao tròn trên tấm ván, và cũng cái ao ấy sau cánh cổng số 5](figs/03-vi.svg)

**Cái ao sau cánh cổng.** Có năm cánh cổng đang chờ bạn. Chúng đưa cạnh nằm ngang và cạnh thẳng đứng của ô vuông đơn vị đến các mũi tên sau: $(3,1)$ và $(1,2)$, rồi $(2,0)$ và $(0,2)$, rồi $(1,0)$ và $(2,1)$, rồi $(1,2)$ và $(3,1)$, cuối cùng là $(2,1)$ và $(2,1)$. Chơi trên giấy thì chọn một cổng, úp một cái cốc lên giấy kẻ ô và vẽ quanh miệng cốc. Đếm những ô nằm trọn trong vòng, rồi đếm tất cả những ô có chạm vào vòng. Diện tích hình tròn nằm giữa hai con số ấy. Sau đó vẽ từng ô nhỏ như khi đã qua cổng, rồi đếm lại.
:::

Cả hai số đếm đều được nhân với độ lớn của con số trên cổng, nên cái ao bị kẹp giữa chúng cũng được nhân như vậy. Hãy để ý cổng thứ hai, cổng làm mọi thứ dài gấp đôi và rộng gấp đôi, và cổng thứ ba, cổng chỉ đẩy nghiêng tấm ván.

## Câu đố

1. Ma trận đơn vị cỡ $100$ không làm mũi tên nào xê dịch. Định thức là bao nhiêu?
2. Một cánh cổng có con số $-5$. Thửa ruộng rộng $3$ ô đi qua thì thành thế nào?
3. Một ma trận ba hàng ba cột có định thức $7$. Nhân đôi cả chín số thì định thức là bao nhiêu? Còn nếu chỉ nhân đôi một hàng?
4. Bốn người khách ngồi theo thứ tự $4\ 3\ 2\ 1$. Khi họ ngồi theo thứ tự $1\ 2\ 3\ 4$, đồng xu của truyện 7.4 hiện dấu cộng. Bây giờ đồng xu hiện dấu gì?
5. Một ma trận có ba hàng $(2,1,0)$, $(4,5,0)$ và $(7,9,3)$. Cột nào giúp tính định thức dễ dàng, và định thức bằng bao nhiêu?
6. Hai cánh cổng trong mặt phẳng có con số $3$ và $-4$. Đi qua cả hai, cổng này rồi cổng kia, thì con số là bao nhiêu? Còn tổng của hai ma trận có định thức bằng bao nhiêu?
7. Một cánh cổng có con số $5$. Đường về có con số nào? Nếu cổng có con số $0$ thì sao?
8. Oliver nói rằng cổng có con số $1$ thì chẳng làm gì cả. Hãy tìm một cánh cổng cho thấy cậu nhầm.
9. Một ma trận có một nghìn hàng. Trên đường chéo chính toàn số $2$, các chỗ khác đều là $0$. Bạn viết định thức thế nào? Nếu chỉ một số $2$ bị thay bằng $0$ thì sao?
10. Một mảnh giấy ghi $2x+4y=6$ và $3x+6y=10$. Quy tắc Cramer nói gì về mảnh giấy này, và thật ra có chuyện gì?

::: {.answers}
**Lời giải.** 1. Bằng $1$, vì cái hộp đơn vị vẫn là cái hộp đơn vị. 2. Thửa ruộng rộng ra thành $15$ ô, và trái phải đổi chỗ cho nhau. 3. Mỗi hàng góp một thừa số $2$, nên cả ba hàng cho $7\times2^3=56$. Chỉ một hàng thì cho $14$. 4. Dấu cộng. Cả sáu cặp đều ngồi ngược, và sáu là số chẵn. 5. Khai triển theo cột cuối. Cột ấy chỉ có một số khác $0$, nên định thức là $3\times(2\times5-1\times4)=18$. 6. Qua cả hai cổng, con số là $-12$. Với tổng thì chưa đủ dữ kiện: với các ma trận kiểu truyện 7.8, $\operatorname{diag}(3,1)+\operatorname{diag}(-4,1)$ có định thức $-2$, còn $\operatorname{diag}(1,3)+\operatorname{diag}(-1,4)$ có định thức $0$. 7. Đường về có con số $\tfrac15$. Nếu là số $0$ thì không có đường về. 8. Chẳng hạn cổng có hai hàng $(1,5)$ và $(0,1)$. Cổng này đưa mũi tên đứng $(0,1)$ đến $(5,1)$, dài khoảng $5{,}1$. Chỉ có diện tích là giữ nguyên. 9. Ta viết $2^{1000}$, và nếu viết hết ra thì số này có $302$ chữ số. Chỉ cần một số $0$ trên đường chéo chính là cả tích bằng $0$: một chiều đã bị ép bẹp, và cái hộp không có chiều cao thì chẳng chứa được gì. 10. Định thức đầu tiên là $2\times6-4\times3=0$, nên quy tắc đành chịu. Hàng thứ nhất nói $x+2y=3$, hàng thứ hai nói $x+2y=\tfrac{10}{3}$. Hai điều ấy không thể cùng đúng, vậy hệ vô nghiệm.

**Năm thửa ruộng.** Mỗi đơn có nhiều thửa đúng. Cạnh thứ nhất viết trước: số $5$ với $(3,1)$ và $(1,2)$, số $7$ với $(3,1)$ và $(2,3)$, số $-6$ với $(0,2)$ và $(3,0)$. Ruộng không có cỏ: $(2,1)$ và $(4,2)$. Ruộng rộng $1$ ô: $(4,1)$ và $(3,1)$, hai cạnh dài khoảng $4{,}12$ và $3{,}16$.

**Năm cái ao.** Hai mũi tên cho biết hai cạnh của tấm ván đi đến đâu. Với $(3,1)$ và $(1,2)$, con số là $5$ và ao rộng $400$. Với $(2,0)$ và $(0,2)$ là $4$ và $320$. Với $(1,0)$ và $(2,1)$ là $1$ và $80$. Với $(1,2)$ và $(3,1)$ là $-5$ và $400$, như trong gương. Với $(2,1)$ và $(2,1)$ là $0$, và cái ao thành một vạch.
:::

## Sổ tay của cả chương

| Truyện | Ý tưởng | Một ví dụ | Coi chừng |
|---|---|---|---|
| 7.1 | Định thức là diện tích ô vuông đơn vị, hay thể tích hộp đơn vị, sau khi qua cổng, có kèm dấu | $(3,1)$ và $(1,2)$ cho $5$ | Biết độ dài các cạnh là chưa đủ |
| 7.2 | Ba điều luật xác định con số ấy: tuyến tính theo từng cạnh, hai cạnh trùng nhau thì bằng $0$, ô vuông đơn vị thì bằng $1$ | Đẩy nghiêng mà con số vẫn thế | $\det(2A)$ khác $2\det A$ khi có từ hai hàng trở lên và $\det A\ne0$ |
| 7.3 | Phép khử đưa về ma trận tam giác, rồi ta nhân các số trên đường chéo chính | Kho thóc có con số $4$ | Đổi chỗ hai hàng thì đổi dấu |
| 7.4 | Định thức là tổng theo mọi hoán vị, mỗi tích mang dấu cộng hoặc dấu trừ | Ba hàng cho sáu tích | $n$ hàng thì có đến $n!$ tích |
| 7.5 | Khai triển được theo bất kỳ hàng nào, cột nào | Tòa tháp lần nào cũng cho $42$ | Rất chậm khi ma trận lớn mà ít số $0$ |
| 7.6 | Qua nhiều cổng nối nhau thì nhân các con số | $6\times2=12$ | Với phép cộng thì không có quy tắc như vậy |
| 7.7 | Mỗi ẩn là thương của hai định thức | Viên đá đỏ dài $10/5=2$ gang | Định thức đầu tiên bằng $0$ thì quy tắc đành chịu |
| 7.8 | $\lvert\det A\rvert$ là hệ số cho mọi mảnh đất có diện tích | Cái ao tròn rộng gấp $2{,}5$ lần | Cổng cong thì mỗi chỗ một con số |

![Hình 4. Bốn cách tìm con số, và khi nào nên dùng cách nào.](figs/04-vi.svg)

Bác đo đất sơn lại các con số lên cổng, lần này bằng loại sơn không sợ xà phòng. Cột cổng cuối cùng còn chỗ trống, nên bác viết thêm mấy dòng.

::: {.verse}
**Lời con số trên cổng**

| Tôi là con số gác đây,
| Vẽ tranh chẳng biết, múa may cũng tồi.
| Hỏi hình, hỏi dáng, chịu thôi,
| Hỏi to gấp mấy, trả lời được ngay.
| Dấu trừ: trái phải đổi tay,
| Số 0: hết cỏ, trâu quay đầu về.
| Cổng liền cổng, đứng sát kề:
| Nhân hai con số, chớ hề cộng chung.
| Cổng cong, đừng hỏi cả vùng:
| Mỗi nơi một số, tôi khùng mất thôi.
:::

## Cánh cửa tiếp theo

Còn một cánh cổng chưa được sơn, vì cổng ấy đứng ở góc tối nhất. Ma trận của cổng là

$$\begin{pmatrix}2&1\\1&2\end{pmatrix}$$

và con số là $2\times2-1\times1=3$. Bác đo đất thấy thế là xong, bèn đi về. Oliver thì đã biết có những điều con số chẳng nói được, nên cậu đưa thử vài mũi tên vào cổng.

| Mũi tên | Cái hiện ra | Hướng |
|---|---|---|
| $(1,0)$, nằm ngang | $(2,1)$ | khác trước |
| $(0,1)$, thẳng đứng | $(1,2)$ | khác trước |
| $(2,1)$ | $(5,4)$ | khác trước |
| $(1,1)$ | $(3,3)$ | vẫn hướng cũ |

![Hình 5. Bốn mũi tên đi qua cánh cổng cuối cùng. Ba mũi tên bị xoay, một mũi tên chỉ dài ra.](figs/05-vi.svg)

Cậu thử lại mũi tên cuối cùng, và lần nào mũi tên cũng hiện ra dài gấp ba mà vẫn chỉ đúng hướng cũ. Con số trên cổng đâu có cho cậu biết điều ấy. Có phải chỉ một mũi tên này giữ được hướng, và làm sao tìm ra những mũi tên như thế mà không phải thử hết?
