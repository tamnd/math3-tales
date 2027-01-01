---
title: Đơn hàng cho phiên chợ lớn
form: 2
quote: "Cứ một trăm khách thì mười người không cần chiếc bánh nào. Tôi muốn gặp mười người ấy để hỏi xem có chuyện gì."
by: "Cậu phụ việc ở lò bánh"
---

Tờ đơn đặt bánh có một ô để ghi số bánh, và ô ấy bé tí. Không thể viết "kha khá" vào đó, cũng không đủ chỗ cho "còn tùy". Trước tối nay, ông quản chợ phải điền hai tờ như thế, một tờ cho cốc của lều trà, một tờ cho bánh mật ong. Sẽ có mười nghìn vị khách đến, mà chưa ai từng thấy mặt họ. Trên bảng giá của ông có ngọn đồi với hai con số, trung bình và độ lệch chuẩn. Với vòng quay và đồng xu thì ông biết hai số ấy. Nhưng ai biết trung bình của một vị khách?

![Hình 1. Ông quản chợ và hai tờ đơn có ô bé tí.](figs/01-vi.svg)

## Nửa chiếc cốc

Ông bắt đầu với trà, vì ở đó ông còn biết đôi điều. Mỗi giờ có khoảng một trăm khách đi ngang lều, và năm nào cũng vậy, cứ hai người thì một người muốn uống trà. Cốc được rửa mỗi giờ một lần. Vậy số cốc cần trong một giờ giống như số mặt ngửa của 100 đồng xu: trung bình 50, độ lệch chuẩn 5, nếu khách quyết định độc lập với nhau. Lều có 59 chiếc cốc. Xác suất để không đủ cốc, tức là có từ 60 khách trở lên muốn uống trà, là bao nhiêu?

Số 60 nằm bên phải trung bình hai độ lệch chuẩn, và phần bên phải số 2 của ngọn đồi có diện tích 0,0228. Cộng đúng từng cột như ở truyện 11.3 thì được 0,0284. Ngọn đồi thấp hơn một phần năm, mà lỗi không phải ở ngọn đồi. Một chiếc cốc là một vật nguyên. Nếu vẽ xác suất của 60 chiếc cốc thành một cột thì cột ấy rộng bằng 1, nên kéo dài từ 59,5 đến 60,5. Ai cắt ngọn đồi ở 60 là đã cắt cột này làm đôi rồi vứt đi một nửa. Phải cắt ở 59,5.

![Hình 2. Các cột của 60 cốc trở lên, và ngọn đồi. Chỗ cắt đúng là 59,5, nơi cột đầu tiên bắt đầu.](figs/02-vi.svg)

| Số khách muốn uống trà | Đồi, cắt ngay ở số ấy | Đồi, cắt sớm nửa chiếc cốc | Đúng |
|---|---:|---:|---:|
| từ 55 trở lên | 0,1587 | 0,1841 | 0,1841 |
| từ 60 trở lên | 0,0228 | 0,0287 | 0,0284 |
| từ 65 trở lên | 0,0013 | 0,0019 | 0,0018 |

Đó là **nửa bước** ở mép, trong sách gọi là hiệu chỉnh liên tục. Nhờ nửa bước ấy, gần hết sai số biến mất. Với 59 chiếc cốc, cứ khoảng 35 giờ thì có một giờ thiếu. Ông quản chợ thấy như thế chấp nhận được và ghi 59 vào ô thứ nhất.

## Một trăm vị khách

Còn về bánh thì ông chẳng biết gì. Thế là Alice và Oliver đi hỏi một trăm vị khách xem đến phiên chợ lớn họ sẽ ăn mấy chiếc bánh. Hai bạn không chọn mặt mà hỏi. Cứ mười người qua cổng thì hai bạn hỏi một người, và ta giả sử một trăm người ấy giống như những lần rút độc lập từ toàn bộ khách của phiên chợ lớn. Đây là một giả sử thật sự: họ là khách của phiên chợ hôm nay, và biết đâu phiên chợ lớn lại có những người khác đến.

| Số bánh | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Số khách | 10 | 20 | 25 | 22 | 14 | 6 | 3 |

Tất cả là 240 chiếc bánh, vậy trung bình của những khách được hỏi là 2,4. Để có độ lệch chuẩn, ta lấy bình phương các khoảng cách tới 2,4. Tổng của chúng là 224, chia cho 99 rồi lấy căn thì được khoảng 1,5. (Ta chia cho 99 chứ không cho 100. Số 2,4 do chính các câu trả lời này làm ra, nên chúng nằm gần số ấy hơn một chút so với trung bình thật, và số 99 bù lại chỗ đó. Với một trăm khách thì khó mà thấy khác biệt.)

"Vậy là có đơn hàng rồi," Oliver nói. Mười nghìn khách cần trung bình 24 000 chiếc bánh, và độ lệch chuẩn của tổng là $1{,}5\cdot\sqrt{10\,000}=150$. Dưới ngọn đồi, diện tích bên phải số 1,645 là 5%. Vậy với $24\,000+1{,}645\cdot150=24\,247$ chiếc bánh, lò bánh đủ bánh trong 95% trường hợp. Ông quản chợ đã đặt viên phấn lên ô. Rồi ông hỏi con số 2,4 có đúng không.

Không đúng. Đó là trung bình của một trăm người. Một trăm người khác có thể cho 2,3 hoặc 2,6, và với mười nghìn khách thì một phần mười chiếc bánh là một nghìn chiếc bánh.

## Trung bình sai bao nhiêu?

Ở đây ngọn đồi giúp ta lần thứ hai. Trung bình của $n$ số độc lập có độ lệch chuẩn nhỏ hơn $\sqrt n$ lần so với một số. Với một trăm khách thì được $1{,}5/10=0{,}15$, gọi là **sai số chuẩn**. Theo định lý, trung bình của những khách được hỏi có phân phối gần với ngọn đồi. Ở giữa ngọn đồi, từ $-1{,}96$ đến $1{,}96$, là diện tích 0,95. (Sao không phải 1,645 như trước? Với bánh thì chỉ một phía là dở, phía thiếu bánh, nên cả 5% nằm ở phía ấy. Còn trung bình thì có thể sai về cả hai phía, nên 5% được chia thành 2,5% bên trái và 2,5% bên phải, và muốn vậy phải đi ra tới 1,96.) Vậy trong khoảng 95% trường hợp, trung bình của những khách được hỏi cách trung bình thật, tức là trung bình của toàn bộ khách, không quá $1{,}96\cdot0{,}15=0{,}29$.

Mà nếu tôi đứng cách bạn không quá 0,29 thì bạn cũng đứng cách tôi không quá 0,29. Ta không biết trung bình thật, nhưng ta có thể giăng một tấm lưới quanh trung bình của mình: từ $2{,}4-0{,}29$ đến $2{,}4+0{,}29$, tức là từ 2,11 đến 2,69. Đó là một **khoảng tin cậy** với độ tin cậy 95%.

![Hình 3. Ở trên, ngọn đồi của mọi trung bình mà một trăm khách có thể cho, quanh trung bình thật. Ở dưới, khoảng quanh trung bình mà họ đã cho. Cả hai cánh tay đều dài 0,29.](figs/03-vi.svg)

"Vậy trung bình thật nằm giữa 2,11 và 2,69 với xác suất 0,95," Alice nói. Giáo sư Abel hỏi cô hôm qua trung bình thật nằm ở đâu, và ngày mai sẽ nằm ở đâu. Alice ngẫm nghĩ. Trung bình thật đứng yên một chỗ. Chỉ tấm lưới mới có phần ngẫu nhiên: một trăm khách khác sẽ cho một tấm lưới khác. Vậy 0,95 là xác suất để một tấm lưới, lúc chưa quăng, sẽ bắt được trung bình thật.

Muốn thấy điều này thì cần một trường hợp đã biết sự thật, và cần quăng nhiều lần. Vòng quay của chợ có trung bình 1. Ông quản chợ cử năm mươi người thư ký lần lượt tới đó. Mỗi người xem một trăm lượt quay, tính ra một khoảng rồi đem treo lên hàng rào. (Một chiếc máy đã đóng vai các thư ký giúp chúng ta, từ một điểm xuất phát cố định.)

![Hình 4. Hàng rào treo khoảng của năm mươi người thư ký. Đường thẳng là trung bình thật, bằng 1. Lưới của các thư ký số 6, 12 và 42 đã trượt.](figs/04-vi.svg)

Bốn mươi bảy người bắt được số 1, ba người thì không. Cả ba chẳng tính sai chỗ nào, và chẳng ai trong ba người có cách gì nhận ra. 95% là của phương pháp, không phải của tấm lưới nào trong tay một người thư ký. Với vòng quay và một trăm lượt quay, tính cho đúng thì phương pháp chỉ bắt trúng trong 94,3% trường hợp. Con số 95% là giới hạn: $n$ càng lớn thì càng tới gần.

::: {.verse}
**Năm mươi tay lưới**

| Năm mươi tay lưới cùng quăng,
| Ai về cũng nói chắc rằng cá đây.
| Bốn mươi bảy lưới cá đầy,
| Còn ba chiếc nọ cả ngày về không.
| Treo lên giậu, đứng mà trông,
| Chiếc nào cũng giống, khó lòng nhận ra.
| Phần trăm là của nghề ta,
| Chẳng riêng chiếc lưới của nhà ai đâu.
:::

## Đơn hàng

Giờ thì điền được tờ đơn thứ hai. Số bánh mà mười nghìn khách muốn khác với mười nghìn lần con số 2,4 của ta vì hai lẽ. Khách mỗi người một ý: người muốn nhiều hơn trung bình, người muốn ít hơn, và phần lớn bù trừ cho nhau. Vì thế độ lệch chuẩn của họ chỉ lớn theo căn bậc hai, $1{,}5\cdot\sqrt{10\,000}=150$, đúng như Oliver nói. Và trung bình của ta bị sai. Sai số này giống nhau với mọi khách nên chẳng có gì bù trừ: nếu trung bình thật là 2,5 thì ta thiếu mười nghìn lần một phần mười chiếc bánh. Vậy ở đây độ lệch chuẩn được nhân với cả số khách, $0{,}15\cdot10\,000=1500$. Khách đã được hỏi và khách sẽ đến độc lập với nhau, nên các phương sai cộng lại:

$$\sqrt{150^2+1500^2}=1507{,}5$$

Có thể vẽ điều này thành một tam giác vuông, và nhìn vào là biết cạnh nào đáng kể: cạnh đến từ chỗ ta không biết trung bình thật.

![Hình 5. Hai độ lệch chuẩn làm thành một tam giác vuông. Cạnh ngắn do khách, cạnh dài do ta.](figs/05-vi.svg)

Vậy đơn hàng là $24\,000+1{,}645\cdot1507{,}5$, khoảng 26 480 chiếc bánh. Với con số của Oliver, bánh sẽ hết trong 43% trường hợp như thế, chứ không phải 5%. Hơn hai nghìn chiếc bánh là cái giá phải trả vì mới hỏi có một trăm người. Nếu trung bình vẫn giữ ở 2,4 thì ta được (đơn hàng được làm tròn lên hàng chục):

| Số khách được hỏi | Sai số chuẩn | Khoảng cho trung bình | Đơn hàng |
|---:|---:|---:|---:|
| 100 | 0,15 | 2,4 ± 0,29 | 26 480 |
| 400 | 0,075 | 2,4 ± 0,15 | 25 260 |
| 900 | 0,05 | 2,4 ± 0,10 | 24 860 |
| 2500 | 0,03 | 2,4 ± 0,06 | 24 560 |

Muốn sai số còn một nửa thì phải hỏi nhiều gấp bốn. Đó là căn bậc hai của truyện 11.1.

![Hình 6. Đơn hàng cho mười nghìn khách, theo số khách được hỏi. Đường đứt nét là con số 24 247 của Oliver, đơn hàng của người biết trung bình thật.](figs/06-vi.svg)

Một người thư ký siêng năng chỉ mười phút đã đem về thêm 400 câu trả lời. Các câu ấy có trung bình 4,1 và độ lệch chuẩn 1,2, nên tấm lưới rất hẹp: từ 3,98 đến 4,22. Cứ theo đó thì đơn hàng phải khoảng 42 000 chiếc. Alice hỏi anh tìm đâu ra nhiều khách nhanh như thế. Ở chỗ xếp hàng trước lò bánh, người thư ký đáp. Đứng đó ấm lắm.

![Hình 7. Tấm lưới hẹp từ chỗ xếp hàng và tấm lưới rộng từ cổng chợ. Lưới hẹp mà quăng sai chỗ thì chẳng bắt được gì.](figs/07-vi.svg)

Công thức chẳng biết gì về chuyện xếp hàng. Công thức chỉ đo những sai số do ngẫu nhiên gây ra, và hỏi thêm một nghìn người ở chỗ xếp hàng ấy thì tấm lưới chỉ hẹp thêm quanh một chỗ sai.

## Con đường đã đi

![Hình 8. Đường đi từ nửa chiếc cốc đến đơn hàng.](figs/08-vi.svg)

::: {.verse}
**Trước khi viết con số**

| Hỏi khách ngay ngoài cổng,
| Đừng hỏi chỗ xếp hàng.
| Hỏi cho nhiều, cho rộng,
| Cả khách nghèo, khách sang.
|
| Được trung bình chớ vội,
| Ghi sai số vào ngay.
| Nghìn ý thích trái ngược
| Bù trừ nhau, may thay.
|
| Phần sai nằm ở chỗ
| Mới hỏi có trăm người.
| Muốn phần sai nhỏ lại,
| Hỏi thêm nghìn, bạn ơi.
:::

Ông quản chợ ghi 26 480 vào cái ô bé tí rồi tự tay mang hai tờ đơn ra bưu điện. Trên đường về, ông nhìn lại bảng giá, và ở đó, giữa ngọn đồi và con số, có một chữ mà mấy hôm nay ông đã viết chín lần nhưng chưa lần nào xem xét. Đó là chữ "khoảng". Với một trăm khách thì phân phối *gần như* ngọn đồi, và 94,3 là *khoảng* 95. Ngày mai đã là áp phiên. "Khoảng" là bao nhiêu?

## Bí mật toán học

> **Nửa bước.** Nếu $S$ nhận giá trị nguyên và có phân phối gần với phân phối chuẩn có trung bình $\mu$ và độ lệch chuẩn $\sigma$, thì với các số nguyên $a\le b$ hãy dùng
>
> $$\mathbb P(a\le S\le b)\approx\Phi\left(\frac{b+\frac12-\mu}{\sigma}\right)-\Phi\left(\frac{a-\frac12-\mu}{\sigma}\right).$$
>
> **Khoảng tin cậy.** Cho $X_1,\dots,X_n$ độc lập, cùng phân phối, có trung bình $\mu$ và phương sai hữu hạn $\sigma^2>0$. Đặt $\overline X_n=S_n/n$ và $s_n^2=\frac1{n-1}\sum_{k=1}^n(X_k-\overline X_n)^2$. Khi đó
>
> $$\mathbb P\left(|\overline X_n-\mu|\le1{,}96\,\frac{s_n}{\sqrt n}\right)\to0{,}95.$$
>
> (Việc được viết $s_n$ thay cho $\sigma$ chưa biết được chứng minh ở quyển P3.)
>
> **Đơn hàng cho $N$ khách tiếp theo.** Nếu họ độc lập với những người đã được hỏi và có cùng phân phối, thì tổng của họ trừ đi $N\overline X_n$ có trung bình 0 và phương sai $N\sigma^2+\dfrac{N^2\sigma^2}n$.

Cách đọc các ký hiệu: $\Phi(x)$ là diện tích dưới ngọn đồi ở bên trái $x$. $\overline X_n$ là trung bình của những người được hỏi, một số phụ thuộc vào ngẫu nhiên, còn $\mu$ là trung bình thật và đứng yên. $s_n$ là độ lệch chuẩn ước lượng từ chính các câu trả lời ấy, và $s_n/\sqrt n$ là sai số chuẩn. Dấu mũi tên cho biết 0,95 là giới hạn khi có nhiều câu trả lời.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cắt ngọn đồi sớm nửa bước | Nửa chiếc cốc | Số đúng hơn cho những thứ đếm được |
| Trung bình cũng có độ lệch chuẩn | 2,4 hoặc 2,3 hoặc 2,6 | Biết một mẫu có thể sai bao nhiêu |
| Độ tin cậy thuộc về phương pháp | Năm mươi tấm lưới trên hàng rào | Đọc đúng chữ "95%" trên báo |
| Sai số của trung bình giống nhau với mọi khách | Cạnh dài của tam giác | Đơn hàng, kế hoạch, dự báo |
| Sai số còn một nửa thì tốn gấp bốn câu hỏi, còn một phần ba thì gấp chín | 100, 400, 900, 2500 | Tính trước phải hỏi bao nhiêu |
| Mẫu hỏng thì vẫn hỏng | Chỗ xếp hàng ở lò bánh | Hỏi trước xem dữ liệu từ đâu ra |

## Thử nghĩ xem

1. Một tờ báo muốn biết bao nhiêu phần cử tri thích cây cầu mới, với sai số không quá 3 điểm phần trăm và độ tin cậy 95%. Một câu trả lời có hoặc không có độ lệch chuẩn không quá 1/2. Báo phải hỏi bao nhiêu cử tri?
2. Lều trà chờ 400 khách trong giờ đầu tiên, mỗi người muốn uống trà với xác suất 1/2. Cần bao nhiêu cốc để xác suất thiếu cốc vào khoảng 0,05?
3. Một người thư ký nói: "Tôi sẽ lấy độ tin cậy 100%, thế là không bao giờ sai." Tấm lưới của anh trông ra sao?

::: {.answers}
**Lời giải.** 1. Ta cần $1{,}96\cdot\frac{1}{2\sqrt n}\le0{,}03$, nên $\sqrt n\ge32{,}7$ và $n\ge1067{,}1$. Vậy là 1068 cử tri, và thành phố lớn không cần hỏi nhiều hơn thành phố nhỏ, nếu cử tri được rút ngẫu nhiên. 2. Trung bình là 200 và độ lệch chuẩn là $\sqrt{400}/2=10$. Tính cả nửa bước thì được $200+1{,}645\cdot10-0{,}5=215{,}95$, vậy cần 216 cốc. 3. Dưới ngọn đồi, muốn có toàn bộ diện tích thì phải đi từ $-\infty$ đến $\infty$. Từ tấm lưới như thế, ta chẳng biết thêm điều gì về trung bình.
:::

## Ghi chú lịch sử

**Chữ "tin cậy".** Những câu có dạng "số chưa biết nằm giữa hai số này" đã có từ lâu: Laplace nêu ra vào năm 1774, Lagrange vào năm 1776. Lý thuyết ngày nay bắt đầu với Jerzy Neyman. Trong một bài báo năm 1934 trên tạp chí của Hội Thống kê Hoàng gia Anh, ông mô tả cách xác định những khoảng nhất định, "mà tôi đề nghị gọi là các khoảng tin cậy" (confidence intervals). Xác suất bị sai được chọn từ trước, khi chưa nhìn vào dữ liệu. Bài báo dài 68 trang và có nhan đề "On the Two Different Aspects of the Representative Method" (Về hai mặt khác nhau của phương pháp đại diện).

**Cái tên trong nhà máy bia.** William Gosset là nhà hóa học, và từ năm 1899 ông làm việc cho nhà máy bia Guinness ở Dublin. Ở đó phải phán đoán dựa trên những mẫu nhỏ. Ông tìm ra phân phối thích hợp cho mẫu nhỏ, một phần nhờ tính toán, một phần nhờ thử nghiệm với các số ngẫu nhiên. Ông công bố dưới bút danh "Student", vì thế tên thật của ông ít được biết đến hơn các kết quả của ông.

*Nguồn: J. Miller và những người khác, Earliest Known Uses of Some of the Words of Mathematics, mục "Confidence interval"; J. J. O'Connor và E. F. Robertson, William Sealy Gosset, MacTutor, Đại học St Andrews.*
