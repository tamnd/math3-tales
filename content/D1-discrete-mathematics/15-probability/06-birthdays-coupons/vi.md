---
title: Hai mươi ba ngày sinh
form: 2
quote: "Mười gói trà thì tôi ở trong một gói. Tôi có nói là mười gói nào đâu."
by: "Đám mây vảy cá trên tấm thẻ trà"
---

Mồng chín tháng Năm có một chiếc bánh và hai cái tên. Alice nhận ra điều đó sáng thứ Sáu, khi cô bé chép lại danh sách cho bác thợ làm bánh: ông lái phà và ông thợ lên dây đàn cùng sinh một ngày trong năm. Mà bác thợ thì chỉ có một cái khuôn.

Chưa đầy một giờ sau đã có thư trả lời của ngài thị trưởng. "Phi thường! Hai mươi ba khách, ba trăm sáu mươi lăm ngày: một trăm lần mới được sáu. Phải đăng báo ngay." Đến trưa thì báo đăng thật, dưới hàng chữ HAI NGƯỜI MỘT NGÀY. Ông thợ lên dây đàn, ba mươi năm nay hầu như chẳng ai bắt chuyện, trên đường đi ăn trưa được mười chín người chào, có người còn xin sờ vào tay áo.

Chuyện ấy có phi thường đến thế không? Alice không biết. Cô bé chỉ biết rằng muốn nói đến xác suất thì trước hết phải nói rõ có những trường hợp nào.

## Ba người khách và bảy ngày

Cô bé lấy một bàn nhỏ: ba người khách, và chỉ xét xem mỗi người sinh vào ngày nào trong tuần. Cứ cho rằng bảy ngày nặng bằng nhau, và ba người khách độc lập với nhau, theo nghĩa của hôm thứ Tư. Khi đó có $7\cdot7\cdot7=343$ dòng, mỗi dòng ba ngày, nặng như nhau. Trong bao nhiêu dòng không có hai người nào trùng ngày?

Người thứ nhất sinh ngày nào cũng được, cả $7$ ngày. Với người thứ hai còn $6$ ngày trống, với người thứ ba còn $5$. Vậy có $7\cdot6\cdot5=210$ dòng.

$$\frac{210}{343}=\frac77\cdot\frac67\cdot\frac57\approx0{,}612$$

Thế nghĩa là trong $133$ dòng còn lại, khoảng $0{,}388$ của tất cả, có ít nhất hai người trùng ngày. Đếm những dòng *không* trùng rồi lấy $1$ trừ đi thì dễ hơn, vì trùng nhau có quá nhiều kiểu.

![Hình 1. Ba người khách và bảy ngày. Mỗi người đến sau lại mất thêm một ngày trống.](figs/01-vi.svg)

Với các ngày trong năm cũng làm y như vậy. Người thứ hai còn $364$ ngày trống trên $365$, người thứ ba $363$, và người thứ hai mươi ba $343$:

$$\frac{365}{365}\cdot\frac{364}{365}\cdot\frac{363}{365}\cdots\frac{343}{365}\approx0{,}493$$

Không thừa số nào nhỏ hơn $1$ bao nhiêu, nhưng chúng đông, và mỗi thừa số làm tích nhỏ đi một chút. Xác suất để cả hai mươi ba người sinh khác ngày là khoảng $0{,}493$. Vậy xác suất để có một chiếc bánh hai tên là khoảng $0{,}507$, hơn một nửa một chút.

| Số khách | Số cặp khách | Xác suất có ngày sinh trùng |
|---:|---:|---:|
| 10 | 45 | 0,117 |
| 20 | 190 | 0,411 |
| 22 | 231 | 0,476 |
| 23 | 253 | 0,507 |
| 30 | 435 | 0,706 |
| 50 | 1225 | 0,970 |

Các xác suất đã được làm tròn. Hai mươi ba là số khách đầu tiên có xác suất hơn một nửa. Với $366$ khách thì xác suất là $1$, theo nguyên lý Dirichlet ở Chương 4, còn với $365$ thì chưa hẳn.

![Hình 2. Xác suất có ngày sinh trùng khi có từ 1 đến 60 khách, và phép tính của ngài thị trưởng. Ở 23 thì đường cong vừa vượt quá một nửa.](figs/02-vi.svg)

## Câu hỏi của ngài thị trưởng

Thế còn ngài thị trưởng với con số sáu phần trăm? Ngài đã chia $23$ cho $365$, được khoảng $0{,}063$. Đó là một câu trả lời đúng, nhưng cho câu hỏi khác: vào *một ngày đã chọn trước*, có thể trông đợi bao nhiêu khách sinh? Nếu tuần trước có ai viết lên tường "mồng chín tháng Năm" thì hai người khách cùng sinh hôm ấy đáng lên báo thật. Nhưng chẳng ai chọn ngày trước cả. Ngày nào trùng cũng được, và hai người khách nào cũng được.

Hãy nhìn các cặp. Người thứ hai có thể trùng với một người, người thứ ba với hai, người thứ hai mươi ba với hai mươi hai người:

$$1+2+3+\dots+22=253$$

Mỗi cặp trùng ngày với xác suất $\frac1{365}$, vì dù người thứ nhất sinh ngày nào, người thứ hai cũng chỉ có một phần $365$ để rơi đúng vào đó. Theo quy tắc cộng của tối thứ Tư, có thể trông đợi $\frac{253}{365}\approx0{,}693$ cặp. Sao số này lại lớn hơn xác suất $0{,}507$? Vì có những bàn mà hai, ba cặp cùng trùng. Kỳ vọng đếm hết các cặp ấy, còn xác suất chỉ đếm mỗi bàn như thế một lần.

![Hình 3. Bên trái: một người khách và 22 người kia. Bên phải: tất cả 253 cặp của 23 người.](figs/03-vi.svg)

::: {.verse}
**Một khuôn, hai tên**

| Tháng Năm mồng chín, hai tên,
| Một khuôn bánh nhỏ, biết nên nhường người?
| Thư ngài thị trưởng: "Lạ đời!
| Trăm lần chỉ sáu, chuyện trời bày ra!"
| Cô bày từng cặp, đếm qua:
| Hai trăm năm chục, rồi ba cặp liền.
| Cặp nào, ngày mấy, tùy duyên,
| Có đôi trùng bữa, tự nhiên quá mà.
:::

Phép tính này phải giả định vài điều gọn gàng hơn đời thật. Ngày sinh ngoài đời không rải đều trên cả năm. Người ta chứng minh được rằng các ngày không đều thì càng dễ trùng, chứ không khó hơn, và ở đây ta tin điều ấy mà không chứng minh. Ngày hai mươi chín tháng Hai thì ta đã bỏ qua. Còn nếu ở bàn có một cặp sinh đôi thì các khách không độc lập nữa, và bảng số không còn đúng.

## Đám mây thứ mười

Bác giữ trạm nâng chén chúc sức khỏe hai ông, chén trà thôi. Trong mỗi gói trà của bác có một tấm thẻ in hình mây, cả thảy mười loại. Từ nhiều năm nay bác có chín loại, lồng trong một cái khung còn một ô trống. Thiếu tấm thẻ mây vảy cá.

Cứ cho rằng loại thẻ nào cũng nằm trong một gói với xác suất $\frac1{10}$, và các gói độc lập với nhau. Trong tủ có mười gói. "Mười gói được một, mà có mười gói," Oliver nói. "Vậy là nó ở trong đó."

"Gói nào mở ra thì phải uống," bác giữ trạm nói. "Mỗi gói một chén, lệ của nhà này là thế."

Cậu có thể chắc đến đâu? Cả mười gói cùng thiếu thẻ vảy cá với xác suất $0{,}9^{10}\approx0{,}349$. Muốn có đúng hai tấm thì chọn ra hai gói, có $45$ cách như ở Chương 2. Mỗi cách nặng $0{,}1^2\cdot0{,}9^8$, vì hai gói có thẻ và tám gói không.

| Số thẻ vảy cá trong mười gói | Số cách | Trọng lượng một cách | Xác suất, làm tròn |
|---:|---:|---:|---:|
| 0 | 1 | $0{,}9^{10}$ | 0,349 |
| 1 | 10 | $0{,}1\cdot0{,}9^9$ | 0,387 |
| 2 | 45 | $0{,}1^2\cdot0{,}9^8$ | 0,194 |
| 3 | 120 | $0{,}1^3\cdot0{,}9^7$ | 0,057 |
| 4 trở lên | | | 0,013 |

Danh sách ấy, mỗi số lần trúng một trọng lượng, gọi là **phân bố nhị thức**. Có thể trông đợi $10\cdot0{,}1=1$ thẻ vảy cá, vậy mà hơn một phần ba số tủ như thế chẳng có thẻ nào.

![Hình 4. Số thẻ vảy cá trong mười gói. Không thẻ nào và một thẻ là hai kết quả dễ gặp nhất, còn trung bình là 1.](figs/04-vi.svg)

Tủ này quả nhiên không có. Oliver đã uống mười chén, còn ông hàng tạp hóa thì sắp đóng cửa.

Trung bình phải mở bao nhiêu gói thì mới gặp thẻ vảy cá? Hãy cho mỗi gói một dấu, như với những chiếc mũ: $1$ nếu phải mở, $0$ nếu không. Tổng các dấu là số gói đã mở, và trung bình của một dấu chính là xác suất của nó. Gói thứ nhất thì đằng nào cũng phải mở: $1$. Gói thứ hai chỉ khi gói đầu trượt: $0{,}9$. Gói thứ ba chỉ khi cả hai cùng trượt: $0{,}9\cdot0{,}9=0{,}81$. Theo quy tắc cộng kỳ vọng

$$1+0{,}9+0{,}81+0{,}729+\dots=10$$

Sao lại là mười? Gọi tổng là $S$. Nhân nó với $0{,}9$ thì mỗi số biến thành số đứng sau, và chỉ mất đi số $1$ ở đầu. Vậy $0{,}9\cdot S=S-1$, tức là $S=10$. (Tổng này không có số cuối cùng. Có được tính với nó như thế không, và quy tắc cộng có còn đúng không? Hãy tạm tin là có, đến Quyển P1 ta sẽ chứng minh.) Với xác suất $\frac1{10}$, thời gian chờ trung bình là mười gói. Với xác suất $\frac16$, như chờ mặt sáu của con xúc xắc, là sáu lần gieo.

![Hình 5. Xác suất phải mở gói thứ nhất, thứ hai, thứ ba. Tất cả các cột cộng lại được 10. Hình vẽ dừng ở gói 30.](figs/05-vi.svg)

"Thế thì bây giờ đến lượt nó rồi," Oliver nói bên chén thứ mười một. Chưa đâu. Các gói trà không biết nhiều hơn đồng xu. Ai đã mở mười gói mà trượt cả thì trung bình vẫn còn mười gói nữa ở phía trước.

Đến gói thứ mười bốn thì có, và lúc ấy là ba giờ sáng. Phải mở quá mười ba gói là chuyện có xác suất $0{,}9^{13}\approx0{,}254$, cứ bốn lần thì gặp khoảng một lần.

## Cả cái khung

Thế còn lấp đầy cả cái khung từ đầu thì tốn bao nhiêu gói? Gói đầu tiên bao giờ cũng cho thẻ mới. Khi có một thẻ trong tay, gói tiếp theo cho thẻ mới với xác suất $\frac9{10}$. Đó lại là một thời gian chờ như trên, chỉ thay $\frac1{10}$ bằng $\frac9{10}$, nên trung bình là $\frac{10}9$ gói. Rồi $\frac{10}8$, cứ thế cho đến ô trống cuối cùng, riêng nó đã tốn $10$ gói:

$$\frac{10}{10}+\frac{10}9+\frac{10}8+\dots+\frac{10}2+\frac{10}1\approx29{,}29$$

Năm thẻ đầu tốn khoảng $6{,}5$ gói, năm thẻ sau tốn gần $23$. Hãy so với lần trùng đầu tiên. Trong $5$ gói thì khả năng có hai thẻ trùng nhau đã hơn một nửa, còn trọn bộ tốn khoảng $29$ gói. Với các ngày trong năm, hai con số ấy là $23$ khách để có ngày trùng, và khoảng $2365$ khách nếu muốn ngày nào cũng có bánh.

## Con đường đã đi

![Hình 6. Từ chiếc bánh hai tên đến cái khung không còn ô trống.](figs/06-vi.svg)

Bác thợ làm bánh thì đã xong việc của mình từ lâu. Bác viết cả hai tên lên một chiếc bánh, một tên chạy vòng quanh mép. Tấm thẻ đã nằm trong khung, còn mặt sau vỏ gói trà thì có mấy dòng:

::: {.verse}
**Cái trùng và cái thiếu**

| Hai mươi ba người khách
| Dễ trùng ngày lắm thay,
| Vì mỗi người vừa đến
| So với cả bàn này.
|
| Muốn ngày nào cũng có
| Thì ngày chót lê thê:
| Chỉ một ô còn trống,
| Khách toàn trùng, chán ghê.
|
| Chín đám mây đã tới,
| Đám thứ mười còn xa.
| Mười phần, mỗi gói một,
| Dù uống mấy ấm trà.
:::

Sau mười bốn chén trà, Oliver nằm trên giường, mắt mở thao láo, nghe trái tim mình đang vội đi đâu đó. Còn một lá thư chưa trả lời. Tám giờ sáng, ngài thị trưởng cần một sơ đồ cho bàn đầu: một danh sách ghi rõ từng cặp khách nói với nhau chuyện gì, sao cho không ai phải buồn chán. Oliver đã thử mười một sơ đồ trong đầu, và chẳng ưng sơ đồ nào. Liệu có một sơ đồ tốt thật không?

## Bí mật toán học

> **Ngày sinh:** nếu $n$ người khách độc lập, mỗi người có một trong $N$ ngày với xác suất như nhau, thì
>
> $$P(\text{khác nhau cả})=\frac{N(N-1)\cdots(N-n+1)}{N^n}$$
>
> và kỳ vọng của số cặp trùng ngày là $\binom n2\cdot\frac1N$.
>
> **Phân bố nhị thức:** trong $n$ phép thử độc lập, mỗi lần thành công với xác suất $q$, số lần thành công $X$ có
>
> $$P(X=k)=\binom nk q^k(1-q)^{n-k},\qquad E(X)=nq$$
>
> **Thời gian chờ:** với $0<q\le1$, số phép thử trung bình cho đến khi thành công lần đầu, kể cả lần ấy, là $\frac1q$.
>
> **Trọn bộ:** muốn gom đủ $n$ loại hay gặp như nhau thì trung bình cần $n\left(1+\frac12+\frac13+\dots+\frac1n\right)$ phép thử.

Cách đọc các ký hiệu: $\binom n2$ là số cặp trong $n$ thứ, $\binom nk$ là số cách chọn $k$ thứ trong số đó. $P$ và $E$ vẫn là xác suất và kỳ vọng. Với trọn bộ, thời gian chờ từ loại mới này đến loại mới kế tiếp có trung bình $\frac nn,\frac n{n-1},\dots,\frac n1$, rồi quy tắc cộng gộp chúng lại. Với $N=365$, số $n=23$ là số nhỏ nhất có $P(\text{khác nhau cả})<\frac12$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đếm phía bên kia | Những ngày trống cho khách kế tiếp | Xác suất của "ít nhất một lần trùng" |
| Đếm cặp chứ không đếm người | 253 đoạn nối giữa 23 điểm | Vì sao hay gặp trùng hợp |
| Ngày chọn trước | Một ngày viết lên tường | Để nghe ra người ta đang hỏi câu nào |
| Phân bố nhị thức | Mười gói trà trong tủ | Một việc xảy ra mấy lần trong n phép thử |
| Thời gian chờ trung bình | $1+0{,}9+0{,}81+\dots=10$ | Xác suất một phần mười thì trung bình chờ mười lần |
| Trọn bộ | Ô trống cuối cùng của khung | Những mảnh cuối tốn nhất |

## Thử nghĩ xem

1. Bốn người khách, và bảy ngày trong tuần nặng bằng nhau. Xác suất để ít nhất hai người sinh trùng ngày trong tuần là bao nhiêu?
2. Oliver hỏi: "Khả năng một trong hai mươi hai người *kia* có cùng ngày sinh với tớ là bao nhiêu?" Có phải cũng $0{,}507$ không?
3. Trung bình phải gieo con xúc xắc bao nhiêu lần thì cả sáu mặt mới ra đủ? Trong đó phần chờ mặt cuối cùng là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Khác nhau cả: $\frac77\cdot\frac67\cdot\frac57\cdot\frac47=\frac{120}{343}\approx0{,}350$. Vậy ít nhất hai người trùng ngày với xác suất khoảng $0{,}650$. 2. Không. Bây giờ một người trong cặp đã cố định, và chỉ còn $22$ cặp được tính. Xác suất là $1-\left(\frac{364}{365}\right)^{22}\approx0{,}059$. 3. $6\left(1+\frac12+\frac13+\frac14+\frac15+\frac16\right)=14{,}7$ lần. Riêng mặt cuối cùng tốn $6$ lần.
:::

## Ghi chú lịch sử

**Cuốn album có 980 ô trống.** Cuốn album dán hình của World Cup 2026 có chỗ cho $980$ hình khác nhau. Nếu mọi loại đều hay gặp như nhau, và bạn mua từng hình một mà không bao giờ trao đổi, thì công thức của câu chuyện này cho $980\left(1+\frac12+\dots+\frac1{980}\right)$, khoảng $7316$ hình. Tháng Sáu năm 2026, ba nhà nghiên cứu dùng máy tính để xem việc trao đổi có tác dụng gì, cùng với những quan sát ở các buổi đổi hình tại thành phố Natal, Brazil. Khi luật đổi khắt khe với các hình hiếm, người chơi cần nhiều gói hơn. Khi những người sắp đủ bộ đem hình thừa cho người khác thì những người kém may cần ít gói hơn hẳn.

*Nguồn: Alvarenga, Costa và Rennó-Costa, arXiv 2606.10330, 2026, về cuốn album và việc trao đổi. Con số 7316 là do chúng tôi tự tính.*
