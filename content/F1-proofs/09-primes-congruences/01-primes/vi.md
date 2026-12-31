---
title: Những bưu kiện không chịu chia
form: 2
quote: "Tôi đã bày hai mươi ba kiện ấy đủ mọi kiểu. Chúng vẫn nằm một hàng, trông lại còn có vẻ đắc ý."
by: "Oliver, trong sổ giao nhận"
---

Người thợ xây muốn cưa thanh gỗ ở đâu cũng được. Bưu kiện thì không ai dám cưa. Người ta đã buộc dây, đã đề hai chữ "dễ vỡ". Vì thế, ở bưu điện của Vương quốc Vì sao, một đống bưu kiện có chia đều được hay không chỉ còn tùy vào số kiện.

Tuần ấy bưu điện thiếu người, vì nửa vương quốc đã đi hái táo. Giáo sư Abel xin đến giúp, dắt theo Oliver và cô bé Alice. Chú mèo Euclid không ai rủ mà lại đến trước tiên. Bà trưởng bưu điện, người nhỏ nhắn, cổ tay áo lấm mực, chỉ cho họ chiếc bàn dài và đọc lệ của nhà này: bưu kiện phải xếp thành các hàng bằng nhau, ít nhất hai hàng, mỗi hàng ít nhất hai kiện. Xếp một hàng dài thì chắn mất cửa ra vào.

Sáng thứ Hai có 24 kiện, và Oliver tha hồ chọn.

| Số hàng | Số kiện trong một hàng | Tất cả |
|---:|---:|---:|
| 2 | 12 | 24 |
| 3 | 8 | 24 |
| 4 | 6 | 24 |

Ai đi vòng sang đầu bàn bên kia sẽ thấy 12 hàng 2 kiện chứ không phải 2 hàng 12 kiện. Mỗi dòng trong bảng vì thế ứng với hai cách xếp.

![Hình 1. Hai mươi bốn bưu kiện, ba cách xếp.](figs/01-vi.svg)

Rồi một bác nông dân vào quầy, nói rõ lý do (ở vương quốc này người ta trả bằng lý do) và ôm một kiện về nhà. Còn lại 23.

Oliver xếp hai hàng, thừa một kiện. Ba hàng thì thừa 2, bốn hàng thừa 3, năm hàng cũng lại thừa 3. Sau cùng cậu đặt sáu kiện một hàng, được ba hàng đầy, còn hàng thứ tư hở một chỗ ở cuối. Euclid ngắm cái chỗ hở, bước lên bàn, xoay một vòng rồi nằm xuống đó.

![Hình 2. Bốn hàng, mỗi hàng sáu. Chỗ cuối cùng có mèo nằm.](figs/02-vi.svg)

Suốt ngày hôm ấy chưa lần xếp nào ngay ngắn đến thế. Bà trưởng bưu điện đang đeo cặp kính đọc chữ, nhìn hàng hóa thì chịu. Bà nhấc kiện thứ hai mươi tư lên cân, chê nặng, rồi dán một cái nhãn vào lưng kiện ấy.

::: {.verse}
**Bưu kiện thứ hai mươi tư**

| Xếp thành bốn dãy thẳng hàng,
|     Cuối bàn còn hở một khoang vừa mèo.
| Chẳng ai mời, vẫn cứ leo,
|     Cuộn tròn như kiện đã đeo dây rồi.
|
| Đem cân, dán nhãn hẳn hoi,
|     Hai mươi bốn kiện, ai coi cũng mừng.
| Bỗng dây rơi xuống sau lưng,
|     Mèo ta bật dậy, chẳng ngừng chạy theo.
|
| Cả tờ nhãn cũng biến vèo,
|     Hai mươi ba kiện, thiếu mèo chẳng xong.
:::

## Thử nhiều chưa phải là biết

Oliver đã hỏng năm lần. Năm lần hỏng có chứng tỏ là không thể xếp được không? Biết đâu xếp mười một hàng thì được, chỉ là chưa ai nghĩ ra.

Ta có thể thử hết các số hàng, từ 2 đến 22. Đó là một chứng minh thật sự, vì không trường hợp nào bị bỏ sót. Nhưng Alice đứng xem từ đầu, và cô bảo chỉ cần thử đến bốn hàng là đủ. Cô có lý do. Giả sử 23 kiện xếp được đúng lệ. Hãy đi vòng quanh bàn cho đến khi số hàng là số nhỏ hơn trong hai số, hoặc hai số bằng nhau. Nếu khi ấy có 5 hàng, mỗi hàng phải có ít nhất 5 kiện, vị chi 25 kiện. Ta không có nhiều đến thế. Vậy số nhỏ hơn chỉ có thể là 2, 3 hoặc 4.

![Hình 3. Năm hàng, mỗi hàng ít nhất năm kiện, là 25 kiện. Với 23 kiện, số hàng phải dưới năm.](figs/03-vi.svg)

Số 4 cũng khỏi cần thử. Bốn hàng là hai cặp hàng, nên xếp hai hàng đã thừa thì xếp bốn hàng không thể vừa khít. Chỉ còn hai phép thử: $23=2\cdot11+1$ và $23=3\cdot7+2$. Cả hai đều thừa. Thế là xong, số hàng nào cũng vậy, không còn gì phải ngờ.

Lấy một đống có từ hai kiện trở lên mà chỉ xếp được thành một hàng duy nhất. Số kiện của đống ấy chỉ có hai ước, là 1 và chính nó. (6 là ước của 24 vì 24 chia hết cho 6, như ở Chương 8.) Số như vậy gọi là **số nguyên tố**. Số nào xếp được đúng lệ, từ hai hàng trở lên và mỗi hàng từ hai kiện trở lên, gọi là **hợp số**.

Những số nào là số nguyên tố? Oliver đoán là các số lẻ, vì số chẵn thì xếp được thành hai hàng. Nhưng 9 kiện xếp được ba hàng ba, 15 kiện xếp được ba hàng năm. Còn 2 là số chẵn mà vẫn là số nguyên tố: hai kiện thì không đủ cho hai hàng, mỗi hàng ít nhất hai kiện. Ngoài 2 ra, không số chẵn nào là số nguyên tố.

![Hình 4. Các đống từ 1 đến 12 kiện, mỗi đống được xếp gần vuông nhất có thể. Các đống màu cam là số nguyên tố.](figs/04-vi.svg)

Thế còn 1? Một kiện thì cũng chẳng xếp được đúng lệ. Nhưng hai ước "1 và chính nó" ở đây chỉ là một ước. Người ta không gọi 1 là số nguyên tố, cũng không gọi là hợp số. Người ta đã chọn như thế, và đến truyện 9.3, một lá thư dán sáu mươi con tem sẽ cho biết vì sao.

Với số lớn hơn, phép thử vẫn thế. Lấy số 91. Vì $10\cdot10=100$ đã quá 91, cạnh nhỏ không quá 9. Và chỉ cần thử các số nguyên tố 2, 3, 5, 7: nếu có cách xếp thành 4, 6, 8 hay 9 hàng thì ta gộp các hàng thành những nhóm bằng nhau, và được ngay cách xếp 2 hoặc 3 hàng dày. Thử đến 7 thì vừa khít: $91=7\cdot13$. Còn với 97 thì cả bốn phép thử đều thừa, nên 97 là số nguyên tố.

Muốn có mọi số nguyên tố đến 100 thì còn có cách khỏi phải chia. Trên tường bưu điện có một trăm ngăn thư. Alice chừa ngăn 1 ra. Cô bỏ một hạt đậu vào các ngăn 4, 6, 8, ..., cứ hai ngăn một hạt kể từ sau ngăn 2, rồi cứ ba ngăn một hạt kể từ sau ngăn 3, và làm như thế với 5 và 7. Từ 2 trở đi, ngăn nào vẫn chưa có đậu thì mang số nguyên tố. Vì sao? Hãy lấy một hợp số không quá 100. Cạnh nhỏ của nó không quá 10, vì $11\cdot11$ đã là 121. Giống như với 91, khi ấy cũng xếp được thành 2, 3, 5 hoặc 7 hàng dày. Vậy ngăn mang số ấy đã có đậu. Đến 100 có 25 số nguyên tố.

![Hình 5. Bức tường một trăm ngăn thư. Các ngăn sẫm không có đậu: đó là 25 số nguyên tố đến 100.](figs/05-vi.svg)

Cách lọc này tên là **sàng Eratosthenes**.

## Tờ phiếu có vết mực xanh

Buổi chiều trời mưa, mái nhà dột, nước nhỏ xuống tập phiếu giao hàng. Có tờ ghi: "4 phố, phố nào cũng có số nhà như nhau, là", rồi đến một vết mực xanh nhòe nhoẹt. Mỗi nhà nhận một kiện. Cuối tờ phiếu còn đọc được: "Bao nào cũng đầy." Làng ấy dùng bao đỏ, mỗi bao đựng 6 kiện. Mấy cái bao nằm tận đáy xe, bên trên chất đầy táo. Muốn đếm thì phải dỡ cả xe xuống giữa trời mưa. Oliver bảo ngồi nghĩ thì khô ráo hơn.

Oliver suy luận. Số kiện bằng 4 nhân với con số dưới vết mực, và số ấy chia hết cho 6. Mà 4 không chia hết cho 6. Vậy con số bị nhòe phải chia hết cho 6, tức là mỗi phố có 6 nhà, hoặc 12, hoặc 18. Cậu bảo người đánh xe là 12.

Một giờ sau người đánh xe quay về. Đến làng, bác thấy dưới đống táo có 36 kiện. Bác phát cho mỗi phố 12 kiện, và đến phố thứ tư thì hết sạch. Một bà không có phần đã ném chiếc dép vào bác. Bà thong thả nhắm rồi mới ném. Thật ra mỗi phố có 9 nhà.

| | Số bốn | nhân chín | được 36 |
|---|---|---|---|
| Có chia hết cho 6 không? | không | không | có, 6 bao |
| Có chia hết cho 2 không? | có | không | có |
| Có chia hết cho 3 không? | không | có | có |

Chỗ sai trong suy luận của Oliver nằm ở chữ "vậy". Số 6 đã tách ra. Thừa số 2 nằm trong số bốn, thừa số 3 nằm trong số chín, và chẳng ai để ý, vì bao nào cũng đầy.

![Hình 6. Tích của bốn và chín chia hết cho sáu, nhưng bốn không chia hết, chín cũng không. Hai thừa số của số sáu nằm ở hai nơi.](figs/06-vi.svg)

Tờ phiếu tiếp theo cũng nhòe đúng chỗ ấy. Cũng 4 phố, cũng mỗi nhà một kiện, bao nào cũng đầy, và cũng nằm dưới đống táo. Nhưng lần này là bao xám, mỗi bao đựng 7 kiện.

Số 7 là số nguyên tố, không tách ra như thế được. Có phải vì vậy mà con số bị nhòe chia hết cho 7? Alice đi tìm lý do, và cô tìm ra nhờ hai chiếc xe.

Chất bưu kiện của cả làng lên một xe. Bao nào cũng đầy. Chất thêm một xe nữa y như thế, hai xe cộng lại là 8 phố, và các bao vẫn đầy. Bây giờ bớt đi 7 phố trong 8 phố ấy. Bưu kiện của 7 phố bằng nhau cũng xếp vừa đầy các bao: 7 căn nhà số 1 ở 7 phố vào một bao, 7 căn nhà số 2 vào một bao, cho đến căn nhà cuối phố. Từ những bao đầy mà bớt đi những bao đầy thì còn lại toàn bao đầy. Mà phần còn lại chính là một phố.

![Hình 7. Hai làng là 8 phố. Bớt 7 phố thì còn một phố, vẫn đầy các bao 7 kiện.](figs/07-vi.svg)

Vậy mỗi phố có 7 nhà, hoặc 14, hoặc 21. Làng ấy không phố nào quá một tá nhà, nên người đánh xe lên đường với 7 kiện cho mỗi phố. Lần này bác về mà không ăn dép, lại còn được cho một quả táo.

Mẹo ấy chỉ cần một điều: hai lần 4 hơn 7 một đơn vị. Nếu có 5 phố, ta chất ba xe, vì $3\cdot5=15$ hơn $2\cdot7$ một đơn vị, rồi bớt đi 14 phố. Nếu có 6 phố, ta chất sáu xe, vì $6\cdot6=36$ hơn $5\cdot7$ một đơn vị, rồi bớt đi 35 phố. Có phải lúc nào cũng tìm được hai số như thế không? Chương 8 đã cho biết khi nào thì được. Hai số không có ước chung nào ngoài 1 thì có một bội của số này hơn một bội của số kia đúng 1 đơn vị. Số 7 chỉ có hai ước là 1 và 7. Nếu số phố không chia hết cho 7 thì ước chung chỉ còn là 1, và mẹo dùng được. Thay 7 bằng số nguyên tố nào khác, lý lẽ vẫn y nguyên.

Với bao đỏ thì mẹo không dùng được ngay từ đầu. Các bội của 4 là 4, 8, 12, ..., các bội của 6 là 6, 12, 18, ..., tất cả đều là số chẵn. Hai số chẵn không bao giờ hơn kém nhau 1.

Quy tắc là thế này. Nếu một tích chia hết cho một số nguyên tố thì ít nhất một trong hai thừa số chia hết cho số nguyên tố ấy. Cả hai cùng chia hết cũng được, như $7\cdot14$ với số 7. Quy tắc này tên là **bổ đề Euclid**. Chú mèo đang bận liếm cho bong cái nhãn, nghe gọi tên mình thì ngẩng lên.

## Con đường đã đi

![Hình 8. Điều gì dựa vào điều gì. Tính chất mới của số nguyên tố cần đến định nghĩa của nó và mẹo hơn kém 1.](figs/08-vi.svg)

::: {.verse}
**Vết mực**

| Bốn nhân với chín, lạ chưa,
|     Bao mang sáu kiện vẫn vừa đầy bao.
| Sáu âm thầm tách lúc nào,
|     Hai nằm trong bốn, ba vào chín đây.
|
| Bảy không tách được thế này,
|     Bốn không có bảy, đoán ngay số nhà.
| Mưa rơi, mực ố nhòe ra,
|     Dưới màu xanh, bảy hẳn là nằm trong.
:::

Tối đến, bà trưởng bưu điện đóng dấu nốt mấy lá thư. Bà có con tem in số 2, con tem in số 3, con tem in số 5, và mỗi trang trong cuốn album của bà là một số nguyên tố khác. Bà bảo bà có đủ cả. Một trăm ngăn thư trên tường dừng ở 100, nhưng các số nguyên tố có dừng lại ở đâu không?

## Bí mật toán học

> **Số nguyên tố.** Số tự nhiên $p\ge2$ là số nguyên tố nếu $p$ chỉ có hai ước dương là $1$ và $p$. Số $n\ge2$ không phải số nguyên tố gọi là hợp số. Khi đó $n=ab$ với $1<a<n$ và $1<b<n$. Số $1$ không là số nguyên tố, cũng không là hợp số.
>
> **Thử đến đâu thì đủ.** Nếu $n$ là hợp số thì $n$ có một ước nguyên tố $p$ với $p^2\le n$.
>
> **Bổ đề Euclid.** Cho $p$ là số nguyên tố. Nếu $p\mid ab$ thì $p\mid a$ hoặc $p\mid b$.

Ký hiệu $p\mid a$ đọc là "$p$ chia hết $a$", hay "$a$ chia hết cho $p$", nghĩa là chia $a$ cho $p$ thì không còn dư.

Câu thứ hai là chuyến đi vòng quanh bàn của Alice. Trong $n=ab$, gọi $a$ là cạnh nhỏ hơn, hoặc bằng cạnh kia. Khi đó $a\cdot a\le a\cdot b=n$. Số tự nhiên nào từ 2 trở lên cũng có ước nguyên tố (Chương 7), nên $a$ có một ước nguyên tố $p$. Số $p$ ấy cũng là ước của $n$, và $p\cdot p\le a\cdot a\le n$.

Câu thứ ba là chuyện hai chiếc xe. Nếu $a$ không chia hết cho $p$ thì ước chung duy nhất của hai số là $1$. Vậy có các số nguyên $x$ và $y$ để $xa=yp+1$ (đẳng thức Bézout, Chương 8). Nhân cả hai vế với $b$:

$$x\cdot ab-y\cdot p\cdot b=b.$$

Ở đây $x\cdot ab$ là các xe đầy, $y\cdot p\cdot b$ là các phố bớt đi, còn $b$ là một phố còn lại. Với 4 phố, đẳng thức là $2\cdot4b-1\cdot7b=b$. Cả $ab$ và $p\cdot b$ đều chia hết cho $p$. Vậy hiệu của chúng cũng chia hết cho $p$, mà hiệu ấy là $b$. Với tích của ba thừa số trở lên, ta dùng bổ đề nhiều lần liên tiếp: tích chia hết cho một số nguyên tố thì ít nhất một thừa số chia hết cho số ấy.

Hợp số nào cũng phá quy tắc ấy. Nếu $n=a\cdot b$ xếp được đúng lệ thì $a\cdot b$ chia hết cho $n$, nhưng $a$ và $b$ đều nhỏ hơn $n$ và khác 0 nên không số nào chia hết cho $n$. Thành ra số nguyên tố chính là những số từ 2 trở lên giữ được quy tắc.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số nguyên tố | Đống bưu kiện chỉ nằm được một hàng | Những số dựng nên các số khác |
| Hợp số | Đống bưu kiện xếp được đúng lệ | Tách một số ra |
| Chỉ thử đến căn bậc hai | 25 kiện là quá nhiều so với 23 | Dừng sớm mà vẫn chắc chắn |
| Cái sàng | Những ngăn không có đậu | Tìm mọi số nguyên tố đến một mức |
| Bổ đề Euclid | Hai chiếc xe, còn lại một phố | Tích chia hết cho số nguyên tố thì một thừa số cũng vậy |

## Thử nghĩ xem

1. Trong các số 51, 53, 57 và 59, số nào là số nguyên tố?
2. Số 199 là số nguyên tố. Phải thử những số nguyên tố nào mới dám chắc?
3. Bao đựng 10 kiện, 4 phố, các bao đều đầy. Oliver nói số nhà trong một phố chia hết cho 10. Hãy tìm số nhà nhỏ nhất chứng tỏ cậu sai.

::: {.answers}
**Lời giải.** 1. $51=3\cdot17$ và $57=3\cdot19$ là hợp số. Với 53 và 59, ta thử 2, 3, 5, 7 đều thấy còn dư, mà $11\cdot11=121$ đã lớn hơn. Vậy 53 và 59 là số nguyên tố. 2. Các số 2, 3, 5, 7, 11 và 13. Số nguyên tố tiếp theo là 17, mà $17\cdot17=289$ đã lớn hơn 199. 3. Năm nhà. Khi đó có $4\cdot5=20$ kiện, vừa hai bao đầy. Số 10 đã tách ra: phần 2 nằm trong số bốn, phần 5 là chính số năm.
:::

## Ghi chú lịch sử

**Những con số trên một đường thẳng.** Từ rất lâu trước khi có tên gọi như ngày nay, đã có người hình dung số nguyên tố là một hàng duy nhất. Tác giả Hy Lạp Iamblichus kể rằng Thymaridas gọi số nguyên tố là số "thẳng", vì chỉ có thể bày số ấy theo một chiều: thành một hàng, không bao giờ thành hình chữ nhật. Trong tiếng Anh, tên "prime number" có mặt năm 1570, trong bản dịch sách Euclid của Henry Billingsley. Còn số nguyên tố đầu tiên là số nào thì sách vở lâu nay không thống nhất. Một cuốn đại số cho học sinh của Joseph Ray, in năm 1866, mở đầu danh sách số nguyên tố bằng 1, 2, 3, 5.

*Nguồn: Jeff Miller và các cộng sự, "Earliest Known Uses of Some of the Words of Mathematics (P)", MacTutor History of Mathematics Archive.*
