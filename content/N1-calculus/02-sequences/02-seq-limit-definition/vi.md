---
title: Cứ nói gần bao nhiêu
form: 2
quote: "Bốn mươi năm nay tôi chưa phải mua thêm cái đĩa nào. Đĩa chỉ mỗi ngày một sạch hơn."
by: "Bà chủ quán, khi có người hỏi về chi phí"
---

Tấm thẻ trong khung đã treo trên tường bốn mươi năm, và suốt bốn mươi năm ấy chưa người khách nào thắng cược. Cứ nhìn chồng đĩa trong quán là biết. Trên thẻ ghi:

*Cứ nói gần bao nhiêu, tôi sẽ nói từ ngày nào trở đi tôi luôn gần hơn thế. Ai thua thì rửa bát. Người Đi Bộ.*

Cô bé Alice hỏi Người Đi Bộ là ai. Chẳng ai biết rõ. Bốn mươi năm trước, người ấy treo tấm thẻ lên rồi đi bộ rời khỏi quán, hứa sẽ quay lại. Bây giờ hình như ông đang trên đường về: từ mùa đông đến nay, thứ hai tuần nào cũng có một tấm bưu thiếp gửi tới. Tấm đầu tiên gửi từ chỗ cách quán 64 kilômét, tấm sau từ chỗ cách 32 kilômét, tấm sau nữa từ chỗ cách 16 kilômét. Cả tập bưu thiếp nằm trong ngăn kéo, và tấm nào cũng gửi từ nơi chỉ còn cách quán một nửa so với tấm trước.

Nhưng bà Palsev đến đây là vì những ngọn đèn. Trong truyện trước, đèn sau luôn gần mốc 20 hơn đèn trước, nhưng cũng gần quán trọ hơn, thành ra nói "gần hơn" thì chưa biết dãy đi về đâu. Tấm thẻ hỏi một câu hay hơn: gần bao nhiêu? Bà nhận chơi thay cho Người Đi Bộ, còn Oliver thì xắn tay áo lên. Cậu đâu ngờ lát nữa hai tay áo xắn ấy được việc đến thế.

## Mấy ván đầu tiên

Cuộc chơi xoay quanh luồng thuyền mới. Đèn $n$ thắp vào ngày $n$, ở mét thứ $a_n=20+\frac{20}{n}$, và bà Palsev quả quyết rằng dãy đèn đi về 20. Khoảng cách từ đèn $n$ đến mốc 20 là

$$|a_n-20|=\frac{20}{n}.$$

Hai vạch đứng cho biết một hiệu lớn bao nhiêu, không kể dấu, và đó chính là khoảng cách.

"Năm mét," Oliver nói. "Từ ngày 5," bà Palsev đáp. Cậu kiểm tra. Đèn 4 cách mốc đúng 5 mét, như thế chưa phải là gần hơn 5 mét. Đèn 5 cách 4 mét, đèn 6 cách 3,3 mét, và các đèn sau còn gần hơn nữa, vì 20 bị chia cho những số mỗi lúc một lớn. Bà thắng.

![Hình 1. Oliver nói gần bao nhiêu, bà Palsev nói ngày. Chiếc ủng trên bàn là lần thử thứ hai của cậu.](figs/01-vi.svg)

Vẽ ra thì thấy rõ bà đã hứa điều gì. Hãy kẻ một dải quanh mốc 20, mỗi phía rộng năm mét. Mấy ngọn đèn đầu treo ngoài dải. Từ ngày 5 trở đi, ngọn đèn mới nào cũng treo trong dải.

![Hình 2. Dải rộng 5 mét về mỗi phía của mốc 20. Từ ngày 5 trở đi, đèn nào cũng nằm trong dải.](figs/02-vi.svg)

Oliver hiểu ra là mình đã quá rộng rãi. Cậu tháo một chiếc ủng đặt lên bàn: 30 xentimét. Rồi cậu lấy một cái thìa, bề ngang 4 xentimét. Sau cùng cậu nhổ một sợi tóc của mình, đặt xuống cạnh cái thìa.

| Oliver đặt lên bàn | Gần bao nhiêu, tính bằng mét | Ngày của bà Palsev |
|---|---|---|
| năm mét dây thừng | 5 | 5 |
| một chiếc ủng | 0,3 | 67 |
| bề ngang cái thìa | 0,04 | 501 |
| bề dày sợi tóc | 0,0001 | 200 001 |

Ngày 200 001 còn hơn 547 năm nữa mới tới. Oliver hỏi ai sẽ ngồi chờ đến lúc đó. Chẳng ai phải chờ, vì bà Palsev không cần nhìn đèn mới tìm ra ngày. Bà chỉ làm một phép chia.

## Một câu trả lời cho tất cả

Muốn $\frac{20}{n}$ nhỏ hơn 0,04 thì $n$ phải lớn hơn $\frac{20}{0{,}04}=500$. Vì thế bà nói 501. Muốn nhỏ hơn 0,0001 thì $n$ phải lớn hơn 200 000. Lần nào cũng một bước ấy, trên bàn đặt thứ gì cũng vậy.

Chỉ có một thứ không được nêu, đó là số 0. "Gần hơn 0 mét" thì không ngọn đèn nào làm nổi, kể cả ngọn treo đúng ngay mốc, vì khoảng cách của nó là 0, mà 0 không nhỏ hơn 0. Cho nên khoảng cách nêu ra phải là số dương. Còn nhỏ đến đâu thì tùy Oliver.

Các nhà toán học dùng chữ $\varepsilon$ để chỉ khoảng cách được nêu ra. Đó là một chữ cái Hy Lạp, đọc là epsilon. Ngày trong câu trả lời thì họ viết là $N$. Với mọi số dương $\varepsilon$, ta có

$$\frac{20}{n}<\varepsilon\qquad\text{khi}\qquad n>\frac{20}{\varepsilon}.$$

Do đó $N$ có thể là bất kỳ số nguyên nào lớn hơn $\frac{20}{\varepsilon}$. Số như thế luôn tồn tại: ở Chương 1 ta đã thấy không có số thực nào lớn hơn tất cả các số nguyên. Và với mỗi $n$ từ $N$ trở đi, phân số $\frac{20}{n}$ chỉ bằng hoặc nhỏ hơn lúc ở $N$. Nhờ vậy các ngọn đèn ở yên trong dải.

![Hình 3. Khoảng cách nhỏ hơn thì dải hẹp hơn và ngày muộn hơn. Quy tắc tìm ngày vẫn là một.](figs/03-vi.svg)

Một cái bảng bốn dòng, hay bốn nghìn dòng, chỉ cho biết đến giờ Oliver vẫn thua. Quy tắc thì cho biết cậu không bao giờ thắng được, vì khoảng cách nào cũng đã có sẵn câu trả lời, kể cả những khoảng cách cậu chưa kịp nghĩ ra. Một quy tắc như thế, kèm lý do vì sao nó đúng, là một **chứng minh**.

Bây giờ có thể định nghĩa chữ "đi về" được rồi. Đó là chữ của người kể chuyện, còn khi làm toán người ta nói "dần tới". Số 20 là **giới hạn** của dãy, và dãy **hội tụ** về 20, khi với mỗi $\varepsilon$ đều có một ngày $N$ như thế. Người ta viết

$$a_n\to20.$$

Không ngọn đèn nào bắt buộc phải treo ở mét 20, và quả thật chẳng ngọn nào treo ở đó. Đầu chương Alice đã hỏi: làm sao đến gần mãi được mà không có bước cuối cùng? Lời cược trả lời cô bé: ai nêu khoảng cách nào cũng có một ngày ứng với nó, và chẳng cần đến ngọn đèn cuối cùng.

::: {.verse}
**Oliver rửa bát**

| Tôi đưa chiếc ủng lên bàn,
| Bà nêu ngày tháng nhẹ nhàng như chơi.
| Tôi đem sợi tóc ra mời,
| Ngày xa mấy kiếp, một lời có ngay.
|
| Mảnh hơn, tôi kiếm mỏi tay,
| Muộn hơn, bà vẫn nêu ngày chẳng sai.
| Cược này ai thắng được ai?
| Hoa văn trên đĩa đã phai sạch rồi.
:::

## Trả lời kiểu lười vẫn đúng

Lúc nào rảnh tay, bà chủ quán cũng vào chơi. Bà không đủ kiên nhẫn với phân số. Chiếc ủng, cái thìa hay sợi tóc, bà đều đáp như nhau: ngày một triệu. Và lần nào bà cũng thắng.

Tấm thẻ chỉ cần một ngày mà từ đó trở đi đèn luôn đủ gần, không nhất thiết phải là ngày sớm nhất. Nếu ngày 501 đúng thì ngày một triệu cũng đúng. Điều này đỡ cho ta rất nhiều khi gặp một dãy rắc rối. Trên sông còn một luồng cũ hơn, có công thức dài hơn. Nhìn thì ngại, nhưng chỉ cần một phép trừ và một bước lười là xong. Ở đó đèn $n$ treo tại

$$b_n=\frac{30n+10}{n+2}\ \text{ mét:}\qquad13{,}3;\quad17{,}5;\quad20;\quad21{,}7;\quad\ldots$$

Bà Palsev nói dãy này đi về 30. Đèn $n$ còn cách đó bao xa?

$$30-\frac{30n+10}{n+2}=\frac{30n+60-30n-10}{n+2}=\frac{50}{n+2}.$$

Đến đây ta được phép lười: bỏ số 2 dưới mẫu đi. Khi ấy 50 được chia cho một số nhỏ hơn, mà chia cho số nhỏ hơn thì được kết quả lớn hơn. Vậy khoảng cách nhỏ hơn $\frac{50}{n}$. Muốn $\frac{50}{n}$ nhỏ hơn 1 mét, chỉ cần $n$ lớn hơn 50, vậy ngày 51 là một câu trả lời. Ngày sớm nhất thật ra là 49, nhưng nói sớm được hai ngày thì cũng chẳng ai trả thêm tiền cho bà Palsev.

![Hình 4. Ở luồng cũ, với khoảng cách một mét, mọi ngày từ 49 trở đi đều là câu trả lời đúng. Phép tính kiểu lười cho ngày 51, còn bà chủ quán nói một triệu.](figs/04-vi.svg)

Ba bước ấy dùng được cho rất nhiều dãy: viết khoảng cách ra, thay bằng một biểu thức lớn hơn nhưng đơn giản hơn, rồi đọc ra ngày.

## Dãy đèn chỉ thỉnh thoảng mới đúng

Oliver muốn thấy phe Người Đi Bộ thua một lần. Cậu bèn chọn nhánh bắc trong truyện trước, nơi đèn nhảy qua nhảy lại: 12, 28, 12, 28, .... Dãy này có đi về 28 không? "Đèn 2 ở đúng đó," cậu nói, "đèn 4 cũng thế, đèn 1000 cũng thế." Quả vậy. Hết lần này đến lần khác lại có đèn treo ở mét 28, khoảng cách bằng 0.

Rồi cậu nêu một mét, và bà Palsev không có ngày nào để đáp. Bà chọn ngày nào thì sau đó vẫn còn một ngọn đèn số lẻ treo ở mét 12, cách xa 16 mét. Chữ quan trọng trên tấm thẻ là chữ "luôn". Một dãy chỉ ghé qua, dù ghé vô số lần, thì không đi về nơi ấy.

![Hình 5. Dãy đèn nhảy. Trong hai ngọn liền nhau, dải quanh 28 chỉ giữ được một, còn dải quanh 20 không giữ được ngọn nào.](figs/05-vi.svg)

| Nơi thử | Khoảng cách tới đèn 1, 3, 5, ... | Khoảng cách tới đèn 2, 4, 6, ... | Oliver nêu số này là thắng |
|---|---|---|---|
| 28 | 16 | 0 | 1 |
| 20 | 8 | 8 | 8 |
| 14 | 2 | 14 | 8 |

Ở hàng cuối, các đèn số chẵn cách 14 mét. Như thế không gần hơn 8 mét, nên nêu 8 mét cũng thắng.

Có chỗ nào đứng vững được không? Mốc 12 và mốc 28 cách nhau 16 mét. Đứng ở đâu thì quãng đến 12 và quãng đến 28 cộng lại cũng ít nhất là 16 mét. Vậy một trong hai quãng ít nhất là 8. Nếu Oliver nêu 8 mét thì dù chọn nơi nào, trong hai ngọn đèn liền nhau vẫn có ít nhất một ngọn ở quá xa. Dãy này không có giới hạn, và người ta nói dãy **phân kỳ**.

## Mặt sau tấm thẻ

Thắng được một ván, Oliver đâm ra cao hứng. Cậu gỡ cái khung xuống và lật lại. Sao lúc nào cậu cũng phải nói trước? "Bác nói ngày đi," cậu bảo bà Palsev, "rồi cháu mới nói gần bao nhiêu. Một ngày dùng được cho tất cả!"

Bà nói ngày 1000. Đèn hôm ấy cách mốc 20 đúng 2 xentimét. Oliver nói một xentimét, và thắng. Bà nói ngày một triệu. Đèn hôm ấy cách 0,02 milimét. Cậu nói một nửa của số đó, và lại thắng. Với bất cứ ngày nào trên lịch cậu cũng sẽ thắng. Chỉ cần ngọn đèn còn cách mốc 20 một chút thôi, thì một nửa chút ấy đủ để Oliver thắng.

![Hình 6. Thứ tự ngược. Ngày được nói trước, rồi Oliver nêu một nửa khoảng cách còn lại.](figs/06-vi.svg)

Vậy là cậu đã chứng tỏ được rằng đèn không đi về 20 chăng? Thật ra cậu đã chơi một trò khác. Muốn thắng ở mặt này của tấm thẻ, từ một ngày nào đó trở đi mọi ngọn đèn phải treo đúng ở mét 20. Đó sẽ là một bước cuối cùng, mà con sông thì không có bước ấy.

| Nói trước, nói sau | Đèn phải làm gì | $20+\frac{20}{n}$ |
|---|---|---|
| khoảng cách trước, ngày sau | đến gần như người ta đòi, rồi ở lại | thắng |
| ngày trước, khoảng cách sau | từ ngày ấy treo đúng tại chỗ | thua |

Vẫn hai câu hỏi ấy, đổi thứ tự thì thành một câu hỏi khác. Rất dễ lẫn hai câu ấy với nhau, và Người Đi Bộ đã biết trước. Ở mặt sau tấm thẻ có một dòng chữ nhỏ mà suốt bốn mươi năm chưa vị khách nào đọc: *Nhầm mặt rồi. Bát đĩa ở trong bếp.*

## Con đường đã đi

![Hình 7. Đường đi của lời cược, từ khoảng cách được nêu ra đến chữ "giới hạn".](figs/07-vi.svg)

Giờ thì câu "dãy đi về 20" đã đủ rõ để đem ra cược, và để thua. Ai đó nêu một khoảng cách, nhỏ bao nhiêu cũng được. Nếu dãy đi về 20, sẽ có một ngày mà từ đó trở đi mọi ngọn đèn đều gần hơn khoảng cách ấy. Khoảng cách được nói trước, còn ngày thì được phép tùy theo khoảng cách.

Oliver lau khô tay. Ngoài cửa sổ vọng vào tiếng một ban kèn đồng, rồi một lát sau lại có tiếng ban kèn thứ hai, từ quãng bờ phía dưới. Hai bến đang cùng đợi thuyền thư, và bến nào cũng bảo thuyền đang về bến mình. Một dãy có thể đi về hai nơi được không?

## Bí mật toán học

> Dãy $(a_n)$ **hội tụ** về số $L$ khi với mọi $\varepsilon>0$, tồn tại một chỉ số $N$ sao cho
>
> $$|a_n-L|<\varepsilon\qquad\text{với mọi }n\ge N.$$
>
> Khi đó $L$ là một **giới hạn** của dãy, và ta viết $a_n\to L$.
>
> Dãy không hội tụ về số nào cả thì gọi là dãy **phân kỳ**.

Cách đọc ký hiệu: $|a_n-L|$ là khoảng cách giữa $a_n$ và $L$. Chữ $\varepsilon$ là khoảng cách mà người chơi thứ nhất nêu ra, và phải là số dương, vì không khoảng cách nào nhỏ hơn 0. $N$ là ngày mà người chơi thứ hai đáp lại. "Với mọi $n\ge N$" chính là chữ "luôn" trên tấm thẻ. Mũi tên đọc là "dần tới", hay "tiến tới".

Dải quanh $L$ kéo từ $L-\varepsilon$ đến $L+\varepsilon$. Vậy khung trên nói rằng: dải nào quanh $L$, dù hẹp đến đâu, cũng chứa mọi số hạng kể từ một chỉ số nào đó. Chỉ được phép có hữu hạn số hạng nằm ngoài.

Thứ tự các chữ rất quan trọng: "với mọi $\varepsilon$ tồn tại $N$" cho phép $N$ tùy theo $\varepsilon$. Còn "tồn tại $N$ dùng được cho mọi $\varepsilon$" là mặt sau của tấm thẻ.

Sau đây là một chứng minh trọn vẹn. Khẳng định: $\frac1n\to0$. Cho $\varepsilon>0$. Chọn một số nguyên $N>\frac1\varepsilon$. Với mọi $n\ge N$, ta có $\left|\frac1n-0\right|=\frac1n\le\frac1N<\varepsilon$. Bước cuối là nhờ cách chọn $N$: từ $N>\frac1\varepsilon$ suy ra $\frac1N<\varepsilon$. Thế là xong.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Giới hạn | Lời cược: sợi tóc trước, ngày sau | Nói "đi về đó" mà không cần bước cuối cùng |
| $\varepsilon$ và $N$ | Nửa bề rộng của dải, và ngày dải bắt đầu giữ được đèn | Viết lời cược bằng chữ cái |
| Chứng minh | Quy tắc trả lời xong trước khi món đồ được đặt lên bàn | Thắng mọi khoảng cách cùng một lúc |
| $N$ muộn hơn vẫn đúng | Ngày một triệu của bà chủ quán | Được phép ước lượng dư ra cho gọn |
| Chữ "luôn" | Dải chỉ giữ được một trong hai ngọn liền nhau | Thấy rằng ghé qua thì chưa đủ |
| Thứ tự hai câu hỏi | Mặt sau tấm thẻ | Khỏi lỡ miệng đòi một bước cuối cùng |

## Thử nghĩ xem

1. Có một dãy mà đèn nào cũng treo đúng ở mét 7. Dãy ấy có giới hạn không? Người chơi thứ hai sẽ đáp thế nào?
2. Oliver viết một chương trình xét đèn 1 đến đèn 50 của dãy đèn nhảy và hỏi: "Từ ngày nào trở đi thì đèn cách 28 dưới 1 mét?" Máy trả lời: từ ngày 50. Sai ở đâu?
3. Trong một dãy đi về 20, có phải đèn sau luôn gần 20 hơn đèn trước không?

::: {.answers}
**Lời giải.** 1. Có, giới hạn là 7. Mọi khoảng cách đều bằng 0, nên ngày 1 trả lời được cho mọi $\varepsilon$. 2. Đèn 50 treo ở mét 28 và là đèn cuối cùng mà chương trình nhìn thấy. Câu "từ ngày 50 trở đi" chỉ được thử trên một ngọn đèn. Định nghĩa nói về mọi ngọn đèn phía sau, mà không chương trình nào xem hết được chúng. 3. Không. Hãy treo các đèn lẻ ở $20+\frac1n$ và các đèn chẵn ở $20+\frac2n$. Đèn 3 cách mốc $\frac13$ mét, đèn 4 cách $\frac12$ mét, tức là lùi ra một chút. Dù vậy khoảng cách nào cũng không quá $\frac2n$, và dãy vẫn đi về 20.
:::

## Ghi chú lịch sử

**Những bóng ma.** Suốt một thời gian dài, người ta tính toán với những lượng thay đổi "đang biến mất" mà không có lời cược rõ ràng nào đứng sau chữ ấy. Năm 1734, giám mục George Berkeley viết hẳn một cuốn sách để phản đối. Ông không nói các kết quả là sai. Ông nói chẳng ai biết những lượng đang biến mất ấy là gì: không phải số hữu hạn, không phải số nhỏ vô cùng, mà cũng không phải là không có gì. "Hay ta nên gọi chúng là bóng ma của những lượng đã khuất?" ông hỏi. Định nghĩa trong truyện này không có bóng ma nào. Định nghĩa chỉ cần một khoảng cách, một ngày, và mọi ngày sau đó.

*Nguồn: J. J. O'Connor và E. F. Robertson, "George Berkeley", MacTutor History of Mathematics Archive, University of St Andrews.*

**Nhỏ tùy theo ý muốn.** Năm 1821, Augustin-Louis Cauchy cho in các bài giảng của ông ở trường École Polytechnique tại Paris. Trong đó, giới hạn là một giá trị cố định mà một biến số tiến lại gần, để rốt cuộc chỉ còn khác giá trị ấy "ít đến mức nào tùy theo ý muốn". Có người muốn, và biến số phải chiều theo: như thế đã rất gần với lời cược của chúng ta. Nhưng lời hay đến mấy vẫn có thể vấp. Cũng trong cuốn sách ấy, Cauchy đưa ra một chứng minh sai về tổng vô hạn các hàm số, và về sau Niels Henrik Abel tìm được một ví dụ bác bỏ.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Cauchy's Calculus", MacTutor History of Mathematics Archive, University of St Andrews.*
