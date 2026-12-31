---
title: Có người ít nhất cũng bằng mức trung bình
form: 2
quote: "Nhà có một trăm khách, không ai phàn nàn, trừ chín lá đơn gửi đến trước bữa sáng."
by: "Ông Gurrisk, ghi trong sổ trực nhà bồ câu, buổi sáng sau cuộc đua"
---

Một trăm con bồ câu của cuộc đua sẽ về đến nơi vào lúc mặt trời lặn hôm thứ Bảy, vậy mà sáng thứ Sáu ông Gurrisk vẫn còn ngồi trước tờ phiếu đặt mua bát ăn.

Ở nhà bồ câu, ai ở ô nào thì ăn tại ô ấy. Khách cùng một ô đứng quây quanh một cái bát, và mỗi con cần một chỗ ở vành bát. Cửa hàng có loại bát mười chỗ, mười một chỗ, mười hai chỗ và cứ thế to dần, nhưng chỉ bán cả bộ chín cái giống nhau, mà bộ càng to thì càng đắt. *Bát mấy chỗ?*, tờ phiếu hỏi. Ông Gurrisk đã điền "ít nhất hai", vì hôm thứ Năm ông học được đúng như thế. Ông ngắm câu ấy một lúc. Câu ấy đúng, và chẳng giúp được ai.

![Hình 1. Một trăm khách, chín ô và một dòng còn trống trên phiếu. Ô đông nhất sẽ đông đến mức nào?](figs/01-vi.svg)

## Thử với mười vị khách trước

Một trăm con bồ câu thì nhiều quá, chưa ăn sáng khó mà nghĩ nổi. Vì thế cô bé Alice chỉ lấy mười con của nhà, và chỉ lấy ba ô ở hàng trên cùng.

Có thể nào cả ba ô đều có không quá ba con? Nếu thế thì nhiều nhất chỉ có $3+3+3=9$ con, mà ở đây có mười. Vậy có một ô chứa ít nhất bốn con. Vẫn là phép cộng hôm thứ Năm. Chỉ có con số ta giả sử cho mỗi ô là đổi khác: hôm ấy là một, bây giờ là ba.

![Hình 2. Ba ô, mỗi ô ba con, thì đến chín con là đầy. Con thứ mười làm cho một ô có bốn con.](figs/02-vi.svg)

Bây giờ đến một trăm con. Giả sử không ô nào có quá mười một con. Chín ô, mỗi ô mười một con, là

$$9\cdot 11=99,$$

mà khách thì có một trăm. Vậy có một ô chứa ít nhất mười hai con, và bát mười một chỗ không đủ cho ô ấy. Điều này đã chắc từ hôm thứ Sáu, khi khách còn ở nhà rửa chân.

## Một phép chia và một mái nhà nhỏ

Làm sao Alice nghĩ ra con số mười một? Cô đem chia đều. Một trăm chia cho chín được $11{,}11\ldots$, đó là **số trung bình**: số con mà mỗi ô sẽ có nếu ô nào cũng như ô nào. Không ô nào có được $11{,}11\ldots$ con, vì bồ câu đến thì đến cả con. Cho nên con số ta dám hứa là số nguyên kế tiếp, tức là mười hai.

Số tìm được theo cách ấy có một ký hiệu trông như căn phòng không có sàn. $\lceil x\rceil$ là số nguyên nhỏ nhất không bé hơn $x$. Người ta gọi đó là **trần** của $x$, như thể $x$ đứng trong phòng và ngước lên. Đây không phải cách làm tròn ở cửa hàng, nơi $11{,}11$ thành $11$. Trần nhà không bao giờ thấp hơn đầu người. Còn nếu $x$ vốn đã nguyên thì đầu chạm trần, và $\lceil 11\rceil$ là $11$.

![Hình 3. Trần là số nguyên đầu tiên gặp được khi đi lên. Một số nguyên thì là trần của chính mình.](figs/03-vi.svg)

| Vật | Ô | Số vật chia cho số ô | Có một ô chứa ít nhất |
|---|---|---|---|
| 10 con bồ câu | 3 | 3,33 | 4 |
| 10 con bồ câu | 9 | 1,11 | 2 |
| 99 con bồ câu | 9 | 11 | 11 |
| 100 con bồ câu | 9 | 11,11 | 12 |
| 100 người | 12 tháng | 8,33 | 9 |

Hàng thứ hai chính là nguyên lý hôm thứ Năm, vậy quy tắc mới đã gồm cả quy tắc cũ. Và lý do thì hàng nào cũng một, kể cả những hàng chưa ai viết ra. Gọi $c$ là trần của thương. Đó là số nguyên *nhỏ nhất* không bé hơn thương, nên $c-1$ phải bé hơn thương, như $11$ bé hơn $11{,}11$. Nếu ô nào cũng chỉ có nhiều nhất $c-1$ vật thì cộng tất cả các ô lại sẽ ít hơn số vật đang có. Vậy có một ô chứa ít nhất $c$ vật.

## Mười hai đã là lời hứa tốt nhất chưa?

Ông Gurrisk cầm bút chờ trên tờ phiếu. Mười hai chỗ thì chắc chắn phải có rồi. Nhưng đã đủ chưa, hay một người giỏi hơn Alice có thể hứa rằng lúc nào cũng có một ô mười ba con?

Một lời hứa cho mọi cách xếp thì chỉ cần một cách xếp là đủ phá. Thế là Oliver đi tìm một cách xếp không ô nào có quá mười hai con. Cậu lấy một trăm hạt đậu khô chia như chia bài, một hạt cho ô 1, một hạt cho ô 2, đến hết ô 9 thì quay lại từ đầu. Sau mười một vòng, cậu đã chia hết $99$ hạt. Hạt cuối cùng vào ô 1.

![Hình 4. Một trăm hạt đậu, chia lần lượt từng hạt. Một ô có mười hai, tám ô có mười một. Đường nét đứt là số trung bình.](figs/04-vi.svg)

Ở đây ô đông nhất có mười hai. Vậy không ai hứa được mười ba, và mười hai là con số lớn nhất đúng cho mọi cách xếp. Đây là hai việc riêng. Phép cộng cho thấy không cách xếp nào dừng được ở dưới mười hai, còn mấy hạt đậu cho thấy có một cách xếp dừng đúng ở đó.

"Thế thì mười hai là đủ," ông Gurrisk nói, "miễn là khách chịu ngồi như hạt đậu." Và ông điền vào phiếu: *12*.

## Chín lá đơn

Khách không chịu ngồi như hạt đậu. Mỗi ô được giao cho bồ câu của một hòn đảo, và sáng Chủ nhật, trước giờ ăn, trên tấm thảm chùi chân đã có chín lá đơn, mỗi ô gửi một lá.

::: {.verse}
**Chín lá đơn trên thảm**

| Sáng ra, chín lá thư,
| Lá nào cũng than thở:
| "Ô này đông hơn hẳn
| Mức trung bình, khó ở!"
|
| "Nếu ô nào cũng hơn
| Thì trăm con chẳng đủ.
| Phiền quý khách đếm lại
| Rồi về ô mà ngủ."
:::

Lúc ấy ông chưa ngó vào ô nào cả. Sao ông biết có người than sai? Số trung bình là số mà đem lấy chín lần thì được đúng một trăm. Nếu cả chín ô đều đông hơn mức trung bình thì cộng lại phải hơn một trăm. Vậy có một ô không vượt quá mức trung bình, và ô ấy chẳng có cớ gì để viết đơn.

Phép cộng này đi theo chiều kia cũng được. Nếu ô nào cũng dưới mức trung bình thì cộng lại chưa đến một trăm. Vậy có một ô ít nhất cũng bằng mức trung bình.

Cả hai phép cộng đều không đòi hỏi vật phải nguyên con. Ba gói hàng nặng $2{,}5$ kg, $4$ kg và $3{,}1$ kg. Cộng lại được $9{,}6$ kg, trung bình là $3{,}2$ kg. Có một gói ít nhất cũng nặng bằng ấy, và có một gói nhiều nhất cũng chỉ bằng ấy. Danh sách số nào cũng vậy: có một số ít nhất bằng số trung bình, và có một số nhiều nhất bằng số trung bình. Nếu mọi số bằng nhau thì số nào cũng được cả hai vai.

Rồi ông Gurrisk leo lên thang mà đếm.

| Ô | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Số bồ câu | 14 | 12 | 9 | 13 | 12 | 12 | 13 | 8 | 7 |

![Hình 5. Đêm thứ Bảy. Sáu ô ở trên mức trung bình 11,11 và ba ô ở dưới.](figs/05-vi.svg)

Ô 3, ô 8 và ô 9 đã than oan, còn sáu ô kia than đúng. Vậy đừng tưởng danh sách nào cũng có một nửa ở trên mức trung bình và một nửa ở dưới. Với những hạt đậu thì một ô ở trên, tám ô ở dưới. Nếu tám ô có mười hai con mỗi ô, và ô thứ chín chỉ có bốn con còn lại, thì tám ô ở trên. Còn cả chín ô cùng ở trên thì không bao giờ.

Thế còn bộ bát? Quy tắc đã hứa mười hai con *hoặc hơn*, và quả là có hơn. Ô 1, ô 4 và ô 7 có mười bốn, mười ba và mười ba con. Bốn con không chen được vào vành bát, và ông Gurrisk cho chúng ăn từ túi áo mình. Bốn con ấy không viết đơn.

## Mười bao thóc xếp thành vòng

Thóc cho bữa sáng đựng trong mười bao. Các bao nặng 1, 2, 3 và cứ thế đến 10 kg, mỗi cỡ một bao, và ai đó đã xếp chúng thành vòng tròn trên sàn, không theo trật tự nào. Oliver muốn vác một lượt ba bao đứng liền nhau. "Xếp kiểu gì thì cũng có ba bao liền nhau nặng từ 17 kg trở lên," Alice bảo. Cô không cần nhìn cái vòng.

Câu hỏi này không có bức tường, cũng không có con bồ câu nào. Nhưng có mười nhóm ba bao liền nhau, vì bao nào cũng có thể đứng đầu một nhóm. Hãy ghi cân nặng của mười nhóm ấy rồi cộng lại. Mỗi bao được cân ba lần, vì nó đứng đầu một nhóm, đứng giữa một nhóm khác và đứng cuối một nhóm nữa. Cả mười bao nặng $1+2+\dots+10=55$ kg. Vậy mười số vừa ghi có tổng là $3\cdot 55=165$, và trung bình là $16{,}5$. Có một nhóm nặng ít nhất bằng ấy, mà tính theo kg nguyên thì tức là ít nhất $17$.

![Hình 6. Một cách xếp mười bao. Ba bao được nối với nhau nặng 18 kg.](figs/06-vi.svg)

Với cái vòng trong hình, mười nhóm nặng 15, 14, 18, 17, 15, 18, 17, 16, 18 và 17. Nhóm nặng nhất không phải 17 mà là 18. Có cách xếp nào để không nhóm nào quá 17 không? Một cái máy đã thử hết mọi cách xếp và không tìm thấy. Vậy lời hứa 17 thì đúng, nhưng chưa phải lời hứa tốt nhất. Với bộ bát, số trung bình cho ta lời hứa tốt nhất. Ở đây, số trung bình cho một lời hứa hơi khiêm tốn, và phải xem xét riêng mới biết mình đang ở trường hợp nào. (Câu hỏi thứ ba bên dưới chỉ cách làm mà không cần máy.)

## Con đường đã đi

![Hình 7. Con đường của truyện này. Lời hứa và cách xếp đạt được lời hứa là hai bước khác nhau.](figs/07-vi.svg)

Đến tối thì khách bay về. Ông Gurrisk rửa chín cái bát, còn Alice viết lên mặt sau tờ phiếu.

::: {.verse}
**Đông đến mức nào?**

| Mỗi ô mười một, đều nhau,
| Chín mươi chín chú trước sau có nhà.
| Một con còn đứng trông ra,
| Vào ô nào đó, thế là mười hai.
| Ô nào? Chưa ngó, chưa hay,
| Chỉ tin chắc chắn tường này có thôi.
| Dẫu chia khéo đến mấy rồi,
| Ô đông nhất vẫn đủ mười hai con.
:::

Ở nhà bồ câu, lúc nào ta cũng biết cái gì là ô, vì thò tay vào được. Với vòng bao thóc thì đã khó hơn. Đến thứ Hai, bưu điện mở cửa: một căn phòng có quầy, có một con tem, một cái kéo, và chẳng có cái ô nào. Không có tường thì cái gì là ô?

## Bí mật toán học

> **Nguyên lý Dirichlet dạng tổng quát.** Nếu xếp $m$ vật vào $n$ ô thì có ô chứa ít nhất $\lceil m/n\rceil$ vật.
>
> **Lý do.** Đặt $c=\lceil m/n\rceil$. Khi đó $c-1<m/n$. Nếu ô nào cũng chứa nhiều nhất $c-1$ vật thì tất cả có nhiều nhất
>
> $$n(c-1)<n\cdot\frac{m}{n}=m$$
>
> vật, tức là ít hơn $m$.
>
> **Đó là lời hứa tốt nhất.** Nếu chia lần lượt từng vật, hết ô này đến ô khác, thì không ô nào nhận quá $\lceil m/n\rceil$ vật.
>
> **Số trung bình.** Cho các số $a_1,\dots,a_n$ có trung bình $A=(a_1+\dots+a_n)/n$. Khi đó có $a_i\ge A$ và có $a_j\le A$.

Cách đọc các ký hiệu: $\lceil x\rceil$ là trần của $x$, tức số nguyên nhỏ nhất không bé hơn $x$. $a_1,\dots,a_n$ là một danh sách gồm $n$ số, và số nhỏ viết ở dưới cho biết số ấy đứng thứ mấy trong danh sách.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ô đông nhất | 9 lần 11 mới được 99 | Biết ô ấy đông ít nhất là bao nhiêu |
| Trần | Số nguyên đầu tiên khi đi lên | Biến một phép chia thành một lời hứa |
| Lời hứa tốt nhất | Hạt đậu chia lần lượt từng hạt | Thấy rằng không thể hứa hơn |
| Số trung bình | Chín lá đơn trên thảm | Có số ít nhất bằng, có số nhiều nhất bằng mức ấy |
| Đếm một vật nhiều lần | Mỗi bao nằm trong ba nhóm | Tìm ra số trung bình không ai cho sẵn |
| Lời hứa khiêm tốn | Hứa 17, thật ra là 18 | Nhớ rằng một chặn đúng chưa chắc đã tốt nhất |

## Thử nghĩ xem

1. Một lớp có 30 bạn. Năm nay có ít nhất bao nhiêu bạn sinh nhật rơi vào cùng một thứ trong tuần? Lớp phải có bao nhiêu bạn thì mới hứa chắc được năm bạn?
2. Năm số có trung bình là 20. Có thể bốn số trong đó lớn hơn 20 không? Cả năm số thì sao?
3. Trong vòng mười bao thóc, hai nhóm bắt đầu từ hai bao đứng cạnh nhau có chung hai bao. Vì sao hai nhóm ấy không bao giờ nặng bằng nhau? Từ đó hãy chỉ ra rằng có một nhóm nặng ít nhất 18 kg.

::: {.answers}
**Lời giải.** 1. Năm bạn, vì $30/7$ là $4{,}28\ldots$ và trần của số ấy là 5. Muốn chắc có năm bạn thì 29 bạn là đủ, vì 7 thứ, mỗi thứ bốn bạn, mới được 28. 2. Bốn số thì được, chẳng hạn 21, 21, 21, 21 và 16. Cả năm số thì không, vì khi đó tổng sẽ lớn hơn 100. 3. Hai nhóm chỉ khác nhau một bao, mà không có hai bao nào nặng bằng nhau. Bây giờ giả sử không nhóm nào nặng quá 17. Hai nhóm kề nhau không thể cùng nặng 17, nên trong mười nhóm có nhiều nhất năm nhóm nặng 17, các nhóm còn lại nặng nhiều nhất 16. Cộng lại được nhiều nhất $5\cdot17+5\cdot16=165$, mà 165 đúng là tổng thật. Vậy đi quanh vòng, các nhóm phải nặng 17, 16, 17, 16 và cứ thế xen kẽ. Từ một nhóm sang nhóm kế tiếp, một bao rời đi và bao đứng cách nó ba chỗ đi vào. Vậy bao cách ba chỗ nhẹ hơn một kg, rồi bao cách thêm ba chỗ nữa lại nặng hơn một kg. Thế thì có hai bao khác nhau nặng bằng nhau, và điều đó không thể xảy ra.
:::

## Ghi chú lịch sử

**Ai cũng giỏi hơn người khác.** Năm 1981, Ola Svenson công bố một thí nghiệm nhỏ. Ông hỏi sinh viên ở Mỹ và ở Thụy Điển rằng họ lái xe an toàn đến đâu so với những người khác trong cùng nhóm. Ở nhóm Mỹ, 88 phần trăm tin rằng mình an toàn hơn người lái xe đứng giữa, còn ở nhóm Thụy Điển là 77 phần trăm. Người đứng giữa là người có số người an toàn hơn mình bằng số người kém an toàn hơn mình. Vậy nhiều nhất một nửa nhóm có thể an toàn hơn người ấy. Với số trung bình thì khác: có thể tất cả trừ một đều ở trên, như tám trong chín ô chuồng.

*Nguồn: Ola Svenson, "Are we all less risky and more skillful than our fellow drivers?", Acta Psychologica 47 (1981), trang 143 đến 148.*
