---
title: Người lái đò chỉ hỏi bao nhiêu
form: 2
quote: Ai sang sông là chuyện dài. Bao nhiêu người thì ngắn, mà bảng của tôi lại nhỏ.
by: Người lái đò, nói với người đứng ngay bên cạnh
---

Buổi sáng đầu tiên nhận việc ở bến đò, Oliver mang tới một bản danh sách ghi hết những gì có thể xảy ra vào chuyến trưa. Cậu đã thức cả đêm để viết, kín cả hai mặt giấy.

Người lái đò ngồi trên bến, vai rộng, râu nâu, đầu đội chiếc mũ vải dầu màu vàng. Ba mươi năm nay ông quen gọi sang bờ bên kia, nên nói với ai ông cũng nói như người ấy đang đứng bên kia sông. Bản danh sách mở đầu thế này: "Có thể bà thợ giặt đến, còn ông chỉnh đàn thì không, vì ông bị cảm." Người lái đò lật tờ giấy, lật lại, rồi gọi to: "BAO NHIÊU NGƯỜI?"

## Tám câu chuyện

Thật ra bản danh sách của Oliver làm rất cẩn thận. Chuyến trưa có thể có ba người khách: bà thợ giặt với mấy bao quần áo, ông chỉnh đàn với chiếc âm thoa, và một bà dắt hai con ngỗng. Trưa nào cũng vậy, mỗi người đi với xác suất $\tfrac12$. Họ ở ba con phố khác nhau và chẳng hỏi gì nhau, nên người lái đò coi như họ độc lập, theo nghĩa của truyện 2.3: biết một người có đến hay không thì xác suất của hai người kia vẫn thế. Đó là giả thiết, và ông cứ thế mà dùng.

Bà thợ giặt có hai khả năng, ứng với mỗi khả năng ấy ông chỉnh đàn lại có hai, rồi bà dắt ngỗng lại có hai. Vậy là có $2\cdot2\cdot2=8$ câu chuyện, và xác suất của mỗi câu chuyện là $\tfrac12\cdot\tfrac12\cdot\tfrac12=\tfrac18$. Oliver viết mỗi câu chuyện lên một tấm thẻ.

![Hình 1. Tất cả những gì có thể xảy ra vào buổi trưa. Mỗi tấm thẻ có xác suất 1/8. Con số dưới thẻ là số hành khách.](figs/01-vi.svg)

Đò không có mái, buổi sáng ghế nào cũng ướt. Mỗi hành khách được phát một chiếc đệm khô. Ngỗng thì không, vì ngỗng thích chỗ ướt hơn. Cho nên người lái đò không cần biết ông chỉnh đàn cảm nặng hay nhẹ. Ông phải ôm đệm ra đò, và ông muốn biết ôm mấy chiếc.

Vì thế ông có một quy tắc: **nhìn câu chuyện rồi đếm hành khách.** Quy tắc này biến mỗi câu chuyện thành một con số.

![Hình 2. Quy tắc đưa mỗi câu chuyện tới một con số. Có ba câu chuyện đi tới số 1 và ba câu chuyện đi tới số 2.](figs/02-vi.svg)

Làm vậy thì cũng có cái mất. Trên bảng ghi số 2, nhìn vào không ai biết có phải coi chừng ngỗng hay không. Bù lại, mọi việc gọn hơn: thay cho tám câu chuyện, bây giờ chỉ còn bốn con số.

## Một ngày, hai con số

Oliver cứ nghĩ mỗi câu chuyện có một con số, thế là xong. Đúng lúc đó cậu bé cọ ván cầu thò đầu ra khỏi chòi. Cậu này không quan tâm tới đệm mà quan tâm tới bàn chân, vì bàn chân nào cũng để lại một vết bẩn, và con ngỗng thì cũng có hai bàn chân như ông chỉnh đàn.

| Câu chuyện của ngày | Hành khách | Bàn chân trên ván |
|---|---:|---:|
| không ai | 0 | 0 |
| bà thợ giặt | 1 | 2 |
| ông chỉnh đàn | 1 | 2 |
| bà dắt ngỗng | 1 | 6 |
| bà thợ giặt và ông chỉnh đàn | 2 | 4 |
| bà thợ giặt và bà dắt ngỗng | 2 | 8 |
| ông chỉnh đàn và bà dắt ngỗng | 2 | 8 |
| cả ba | 3 | 10 |

Riêng bà dắt ngỗng đã mang tới $2+2\cdot2=6$ bàn chân. Vẫn câu chuyện ấy, vẫn xác suất ấy, mà với người này là số 1, với người kia là số 6. Phải có một quy tắc thì câu chuyện mới có con số, và ở bến đò mỗi người có thể có quy tắc riêng.

![Hình 3. Cũng tám tấm thẻ ấy, một lần xếp theo số hành khách, một lần xếp theo số bàn chân.](figs/03-vi.svg)

## Ai là người gieo xúc xắc?

Một quy tắc như thế có tên, và cái tên này gây ra lắm rắc rối: **biến ngẫu nhiên**. Trong lời nói hằng ngày, "ngẫu nhiên" là muốn ra sao thì ra. Cuối tuần đầu tiên, Oliver chép được từ tấm bảng bảy con số: 2, 1, 1, 3, 0, 2, 1. Cậu tin chắc quy tắc này tính khí thất thường, và quyết bắt quả tang. Cậu kể cho người lái đò câu chuyện có bà thợ giặt và ông chỉnh đàn. "HAI!" người lái đò đáp. Oliver đợi đến sau bữa trưa, đội một chiếc mũ khác, rồi kể lại y nguyên câu chuyện ấy.

Hôm đó cậu kể chín lần. Lần nào cũng là hai.

Quy tắc không hề có tính khí. Đã biết câu chuyện thì biết con số. Sáng ra chỉ có một điều chưa ai biết: hôm ấy ngày rút trúng tấm thẻ nào trong tám tấm. May rủi nằm cả ở đó, trước khi quy tắc bắt đầu làm việc.

![Hình 4. Trước hết ngày rút một tấm thẻ, và may rủi nằm ở bước này. Sau đó quy tắc đọc thẻ, và ở bước này không còn may rủi gì. Khung nét đứt là chỗ của tấm thẻ đã rút.](figs/04-vi.svg)

Người ta viết quy tắc bằng chữ hoa, chẳng hạn $X$ là "số hành khách". Chữ thường $x$ là một con số bình thường dùng để so sánh, chẳng hạn số 2. Khi lẫn hai chữ ấy với nhau, Oliver đi hỏi xác suất của số 2, và câu hỏi đó không có nghĩa, vì một con số đứng một mình thì chẳng có gì để xảy ra hay không xảy ra. Điều hỏi được là xác suất để quy tắc *cho ra* số 2.

## Mỗi câu hỏi là một túi thẻ

Vậy trả lời câu hỏi như thế bằng cách nào? Alice trả lời bằng tay. Cô hỏi "đúng hai hành khách phải không?", đi dọc tám tấm thẻ và bỏ vào túi mọi tấm có số 2. Được ba tấm. Mỗi tấm có xác suất $\tfrac18$, không hai tấm nào cùng xảy ra trong một ngày, nên được phép cộng: $\tfrac38$.

| Câu hỏi về chuyến trưa | Những thẻ trong túi | Xác suất |
|---|---|---:|
| đúng hai hành khách | 3 thẻ có hai người | 3/8 |
| không quá một hành khách | thẻ không ai và 3 thẻ có một người | 4/8 |
| ít nhất một hành khách | mọi thẻ trừ thẻ không ai | 7/8 |
| không quá bốn bàn chân | không ai, bà thợ giặt, ông chỉnh đàn, cả hai người này | 4/8 |

Hỏi về con số tức là chọn ra một tập hợp các câu chuyện. Chiếc túi "không quá một hành khách" được viết là $\{X\le1\}$. Hãy đọc đó là cái tên dán trên túi: tất cả những câu chuyện mà quy tắc $X$ cho ra số không quá 1. Và một tập hợp các câu chuyện thì có thể có xác suất.

![Hình 5. Chiếc túi mang tên "không quá một hành khách" chứa bốn trong tám tấm thẻ. Xác suất của túi là 4/8.](figs/05-vi.svg)

::: {.verse}
**Tấm bảng của người lái đò**

| Chuyện ai sổ mũi, ai ho,
| Xin đừng đem kể, người đò bận tay.
| Bảng đen chỉ rộng gang này,
| Ghi vừa một số cho ngày hôm nay.
|
| Hai người lên, tháo sợi dây,
| Đệm khô hai chiếc đặt ngay chỗ ngồi.
| Là ai, bảng chẳng nói lời,
| Chỉ hay hai khách sang rồi, thế thôi.
:::

## Lá cờ

Nhưng có lúc cách trên không dùng được. Có hôm người lái đò chờ ở bờ bên kia, và từ đó ông chẳng thấy gì trên bến ngoài một lá cờ đỏ. Mỗi ghế ngồi được hai người. Nếu số hành khách là số lẻ thì có một người không ai ngồi cùng, trên bến sẽ kéo cờ lên để người lái đò lấy sẵn chiếc ghế đẩu.

Cờ lên hoặc cờ xuống. Ông biết có chừng ấy. Ông trả lời được những câu hỏi nào?

![Hình 6. Nhìn từ bờ bên kia. Lá cờ tách các thẻ lẻ khỏi các thẻ chẵn, ngoài ra không tách được gì nữa.](figs/06-vi.svg)

"Số ấy có lẻ không?" thì ông trả lời được. "Có phải không quá một hành khách không?" thì chịu. Cờ xuống nghĩa là 0 hoặc 2. Cờ lên nghĩa là 1 hoặc 3. Cờ lên hay xuống thì trong hai con số cũng có một số hợp với câu hỏi, còn số kia thì không. Chiếc túi $\{X\le1\}$ cắt ngang cả hai chồng thẻ của ông, nên với người chỉ có lá cờ, đó không phải là điều có thể hỏi.

Ở truyện 1.1, viên hải quan đòi hai bản danh sách: một bản ghi mọi điều có thể xảy ra, một bản ghi những tập hợp được phép hỏi đến, tức là các biến cố. Ở đây bản thứ hai quyết định. **Một quy tắc chỉ là biến ngẫu nhiên nếu với mỗi số $x$, tập hợp các câu chuyện cho ra số "không quá $x$" là một biến cố.** Oliver nhìn thấy từng tấm thẻ, nên với cậu mọi tập hợp thẻ đều là biến cố, và quy tắc nào cũng dùng được. Với người chỉ thấy lá cờ, "đếm hành khách" không phải là biến ngẫu nhiên. Quy tắc nghèo hơn, "cờ lên ghi 1, cờ xuống ghi 0", thì phải. Túi "không quá $x$" của quy tắc này rỗng với mọi $x$ dưới 0. Từ 0 trở đi, đó là chồng thẻ ứng với cờ xuống, và từ 1 trở đi là cả tập thẻ. Cả ba túi ông đều phân biệt được.

Sao chỉ đòi mỗi câu hỏi "không quá"? Vì từ đó dựng được các câu hỏi khác. Ở chương 1, danh sách các biến cố có một quy tắc: có hai biến cố thì phần chung của chúng cũng là biến cố, và phần còn lại của biến cố này khi bỏ biến cố kia ra cũng vậy. "Đúng hai" là một phần còn lại như thế: lấy túi không quá hai, bỏ đi những thẻ không quá một. Với số nguyên thì làm một bước là xong. Với con số có thể bằng 1,9 hay 1,99 thì phải làm vô số bước như vậy, xếp thành danh sách, và quy tắc của biến cố cũng cho phép.

![Hình 7. "Đúng hai" là phần còn lại của "không quá hai" sau khi bỏ "không quá một".](figs/07-vi.svg)

## Từ hai quy tắc sinh ra quy tắc thứ ba

Buổi tối còn một chuyến đò nữa, với số hành khách riêng là $Y$. Giữa hai chuyến, đệm kịp khô và dùng lại được. Vậy cả ngày người lái đò cần số đệm bằng số lớn hơn trong hai số ấy. Ông có phải viết lại thẻ từ đầu không?

Không cần. Số lớn hơn không quá 1 khi và chỉ khi *cả hai* số đều không quá 1. Vậy chiếc túi mới là phần chung của hai túi cũ, mà phần chung của hai biến cố thì cũng là biến cố. Với số nhỏ hơn, ngày ấy chỉ cần nằm trong ít nhất một túi. Còn hai lần số khách không quá 3 đúng khi số khách không quá $1\tfrac12$, và đó lại là một chiếc túi cũ.

Tổng của hai quy tắc cũng là biến ngẫu nhiên. Khi đếm hành khách, ta xét được từng cặp: tổng bằng 1 khi hai số là 0 và 1, hoặc 1 và 0. Với hai số bất kỳ thì ở đây ta tạm tin, còn chứng minh nằm trong sách toán, đúng ở mục này.

## Con đường đã đi

![Hình 8. Từ câu chuyện đến xác suất. Quy tắc đứng ở giữa, bản thân quy tắc không có may rủi.](figs/08-vi.svg)

Trưa hôm sau, bà thợ giặt đến, bà dắt ngỗng cũng đến. Oliver hít một hơi, định kể hai bà mặc gì. Rồi cậu thở ra, ghi số 2 lên bảng và ôm hai chiếc đệm xuống đò. Hai con ngỗng chọn chỗ ướt nhất mà ngồi, trông rất mãn nguyện.

Buổi tối trên bảng lại là số 2, tuy người đi là những người khác. Một bảng xác suất có biết mình được lập ra từ câu chuyện nào không?

## Bí mật toán học

> Cho $\Omega$ là tập hợp mọi kết quả, kèm danh sách $\mathcal F$ các biến cố và xác suất $\mathbb P$.
>
> **Biến ngẫu nhiên** là một hàm số $X:\Omega\to\mathbb R$ sao cho với mỗi số thực $x$
>
> $$\{X\le x\}=\{\omega\in\Omega: X(\omega)\le x\}\in\mathcal F.$$
>
> Khi đó $\mathbb P(X\le x)$ có nghĩa, và $\mathbb P(X=x)$, $\mathbb P(a<X\le b)$ cũng có nghĩa.
>
> Nếu mọi tập con của $\Omega$ đều là biến cố thì mọi hàm số $X:\Omega\to\mathbb R$ đều là biến ngẫu nhiên.
>
> Nếu $X$ và $Y$ là biến ngẫu nhiên trên cùng một $\Omega$ thì $cX$, $X+Y$, $\max(X,Y)$ và $\min(X,Y)$ cũng vậy.

Cách đọc các ký hiệu: $\omega$ là một kết quả, ở đây là một tấm thẻ, còn $\Omega$ là cả tập thẻ, gọi là không gian mẫu. $X:\Omega\to\mathbb R$ nói rằng quy tắc $X$ cho mỗi tấm thẻ một số thực, và $X(\omega)$ là con số của tấm thẻ $\omega$. Dấu $\in$ đọc là "thuộc". Dấu ngoặc nhọn có dấu hai chấm nghĩa là "tập hợp mọi $\omega$ sao cho điều này đúng". Điều kiện ở trên có tên là **đo được**. Chiếc túi $a<X\le b$ là $\{X\le b\}$ bỏ đi $\{X\le a\}$.

Quy tắc cho ra 1 trên biến cố $A$ và 0 ở ngoài $A$ gọi là **hàm chỉ thị** của $A$. Lá cờ chính là hàm chỉ thị của "số lẻ".

## Sổ tay của Alice

| Ý tưởng | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Biến ngẫu nhiên | Quy tắc đọc một tấm thẻ rồi cho ra một số | Biến câu chuyện thành con số |
| Chỗ của may rủi | Ngày rút thẻ, quy tắc đọc thẻ | Không đi tìm tính khí của quy tắc |
| $\{X\le x\}$ | Một túi thẻ có dán tên | Hỏi xác suất của một con số |
| Hai quy tắc trên cùng một tập thẻ | Đệm và bàn chân | Nhìn một ngày theo hai cách |
| Đo được | Lá cờ chỉ báo lẻ hay chẵn | Biết câu hỏi nào có nghĩa |
| Số lớn hơn trong hai số | Phần chung của hai túi | Dựng con số mới từ những con số cũ |

## Thử nghĩ xem

1. Ở bến đò có một người thứ ba, ai đến thì mặc, ngày nào ông cũng ghi số 7. Đó có phải là biến ngẫu nhiên không? Xác suất để số ấy không quá 6 là bao nhiêu?
2. Người lái đò chỉ có lá cờ. Ông có dùng được quy tắc "số lẻ thì ghi 10, số chẵn thì ghi 3" không?
3. Quy tắc $D$ cho ra 1 nếu trong hai người, bà thợ giặt và ông chỉnh đàn, có đúng một người đến, và cho ra 0 trong các trường hợp khác. Những thẻ nào nằm trong túi $\{D=0\}$, và xác suất của túi là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Phải. Quy tắc này tẻ nhạt, nhưng mỗi câu chuyện đều có đúng một con số. Túi "không quá 6" là túi rỗng nên có xác suất bằng 0, còn túi "không quá 7" là cả tập thẻ nên có xác suất bằng 1. Cả hai đều là biến cố. 2. Được. Túi "không quá $x$" rỗng khi $x<3$, là chồng thẻ chẵn khi $x$ từ 3 đến dưới 10, và là cả tập thẻ khi $x$ từ 10 trở lên. Lá cờ phân biệt được tất cả những túi này. 3. Cả hai cùng đến hoặc cùng không đến: thẻ không ai, thẻ bà dắt ngỗng, thẻ bà thợ giặt và ông chỉnh đàn, thẻ cả ba. Đó là bốn tấm thẻ, nên xác suất là $\tfrac48=\tfrac12$.
:::

## Ghi chú lịch sử

**Cái tên được quyết định bằng đồng xu.** Trong tiếng Anh, tên gọi "random variable" (biến ngẫu nhiên) ít ra từ năm 1914 đã thấy in trên sách báo, nhưng suốt một thời gian dài người ta còn dùng nhiều tên khác. Năm 1933, Andrey Kolmogorov viết bằng tiếng Đức là "zufällige Größe", tức là đại lượng ngẫu nhiên. Joseph Doob thì viết "chance variable". Về sau, Doob và William Feller mỗi người viết một cuốn sách lớn về xác suất, và họ muốn dùng chung một tên. Feller bảo ai cũng nói "random variable", Doob bảo ai cũng nói "chance variable". Họ tung đồng xu, và Feller thắng.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (R)", MacTutor, Đại học St Andrews, trích lời J. L. Doob trong "A Conversation with Joe Doob", Statistical Science, 1997.*
