---
title: Câu hỏi khách sạn không trả lời được
form: 2
quote: "Đồ khách để quên: một chiếc găng tay, một chiếc ô, một câu hỏi. Câu hỏi nằm đây lâu nhất."
by: "Tờ kê dán trên cánh tủ phía sau quầy"
---

Buổi tối, bác trực đêm mở khóa chiếc tủ cất đồ khách bỏ quên, và trên ngăn cao nhất, giữa một chiếc găng tay lẻ và một chiếc ô, có một câu hỏi.

Nó được viết trên một tấm thẻ nhỏ. *Có tập hợp nào cỡ lớn hơn cỡ của các căn phòng mà nhỏ hơn cỡ của các điệu trống không?* Một vị khách đã để quên nó từ nhiều năm trước. Bác trực đêm chưa bao giờ vứt đi, vì chẳng ai nỡ vứt một câu hỏi mà biết đâu có người quay lại tìm.

Alice muốn xem nó cho kỹ, mà muốn vậy thì phải xếp các cỡ cho có thứ tự. Mấy ngăn tủ trống thật vừa cho việc này. Cô bé viết nhãn cho từng ngăn.

| Ngăn | Để những cỡ nào | Ví dụ |
|---|---|---|
| dưới cùng | các cỡ hữu hạn 0, 1, 2, 3, ... | mười hai chiếc ô |
| phía trên | cỡ của các căn phòng | mọi số tự nhiên, mọi phân số |
| cao hơn | cỡ của các điệu trống | mọi số trên trục số |
| cao hơn nữa | câu lạc bộ các điệu trống, liên đoàn các câu lạc bộ ấy, ... | xem Truyện 10.6 |

Giữa các cỡ hữu hạn và các căn phòng có gì không? Không. Hãy lấy một tập hợp bất kỳ không hữu hạn. Chọn một phần tử và cho nó phòng 0. Chọn một phần tử khác cho phòng 1, rồi một phần tử khác nữa cho phòng 2, và tiếp tục như vậy. Tập hợp ấy không bao giờ cạn, vì nếu cạn thì nó đã là hữu hạn. Vậy phòng nào cũng nhận được một phần tử, và các căn phòng xếp vừa vào tập hợp ấy. Cỡ của các căn phòng là cỡ vô hạn nhỏ nhất.

![Hình 1. Các ngăn trong tủ. Giữa các cỡ hữu hạn và các căn phòng không có gì. Ở ngăn giữa các căn phòng và các điệu trống chỉ có một dấu hỏi.](figs/01-vi.svg)

Giáo sư Abel nãy giờ vẫn nhắm mắt nghe, và ông chưa chịu. Ta phải chọn một phần tử, rồi một phần tử khác, và cứ thế không dừng. Nhưng quy tắc nào cho biết phải chọn phần tử nào?

## Giày và tất

Giờ này giày của khách đã bày ngoài hành lang chờ đánh xi, mỗi cửa một đôi, và cạnh mỗi đôi giày là một đôi tất chờ giặt. Hãy lấy ở mỗi đôi giày một chiếc! Dễ thôi, Oliver bảo: luôn lấy chiếc trái. Quy tắc dài bốn chữ, và nó áp dụng cho mọi cửa cùng một lúc, kể cả trên một hành lang không có điểm cuối.

Bây giờ hãy lấy ở mỗi đôi tất một chiếc. Hai chiếc tất trong một đôi giống hệt nhau, chẳng chiếc nào là chiếc trái. Ở cửa thứ nhất thì cứ chọn đại một chiếc, ở cửa thứ hai cũng thế. Với một nghìn cửa thì mất cả buổi tối, nhưng rồi cũng xong. Còn với mọi cửa trên một hành lang vô tận thì phải có sự lựa chọn ở mọi cửa *cùng một lúc*, và chẳng ai nói ra được một quy tắc.

![Hình 2. Với giày, một quy tắc dùng được cho mọi cửa. Với tất, ta cần vô hạn quyết định.](figs/02-vi.svg)

Toán học có một quy tắc giúp ta ở chỗ này. Nó nói: nếu có một họ các tập hợp, và không tập hợp nào trong đó rỗng, thì có một cách chọn ở mỗi tập hợp một phần tử. Nó không nói phải tìm cách chọn ấy ra sao. Đó là **tiên đề chọn**. Tiên đề là một quy tắc gốc, không được chứng minh, và từ đó người ta chứng minh những điều còn lại. Ở Truyện 10.4, ta đã cần đến nó để chọn một danh sách khách cho mỗi nhà trong vô hạn ngôi nhà.

Nó cũng trả lời được giáo sư. Ta dùng nó một lần, cho mọi phần khác rỗng của tập hợp đang xét. Thế là mỗi phần như vậy có một phần tử được chọn. Phòng 0 nhận phần tử được chọn cho cả tập hợp. Phòng 1 nhận phần tử được chọn cho phần còn lại, và cứ thế. Bây giờ bước nào cũng có quy tắc.

::: {.verse}
**Giày và tất**

| Giày bày trước cửa từng đôi,
| Chọn riêng chiếc trái, thế thôi, rõ ràng.
| Một câu đủ khắp hành lang,
| Dù cho cửa nối hàng hàng về sau.
|
| Tất thì hai chiếc như nhau,
| Chẳng bên nào trái, biết đâu mà lường.
| Trăm đôi chọn hết là thường,
| Dãy dài vô tận, ai đương nổi nào?
:::

Nhờ quy tắc này, hai cỡ nào cũng so sánh được với nhau, nên mọi cỡ xếp được trên cùng một cái thang. Điều này ta tạm tin. Toán học thông thường chấp nhận quy tắc ấy, và cuốn sách này cũng thế.

## Khoảng trống

Ta trở lại với tấm thẻ. Những đêm vắng khách, bác trực đêm đã tự mình thử hết tập hợp số này đến tập hợp số khác.

| Tập hợp các số | Cỡ của nó | Vì sao |
|---|---|---|
| các số chẵn, mọi phân số | các căn phòng | Truyện 10.1 và 10.3 |
| mọi số có tên trong ngôn ngữ của ta | các căn phòng | Truyện 10.5 |
| mọi số từ 0 đến 1 | các điệu trống | Truyện 10.7 |
| mọi số thập phân giữa 0 và 1 chỉ có chữ số 4 và 5 | các điệu trống | đọc 4 là nghỉ, 5 là gõ |

![Hình 3. Mọi lần thử của bác trực đêm. Tập hợp nào cũng rơi về một trong hai phía, và ở giữa vẫn trống.](figs/03-vi.svg)

Lần nào tập hợp cũng rơi về bên trái hoặc bên phải, không bao giờ vào giữa. Lời khẳng định rằng ở giữa không có gì đã có tên. Đó là **giả thuyết continuum**. "Continuum" là một từ cổ chỉ trục số, còn giả thuyết là điều người ta khẳng định khi chưa có chứng minh.

Oliver đầy tin tưởng. Hoặc ở giữa có một cỡ nào đó, và một ngày kia sẽ có người tìm ra. Hoặc ở giữa không có gì, và sẽ có người chứng minh. Chỉ cần chịu khó thức khuya thôi!

Nghe rất có lý. Nhưng hãy nhìn bước cuối. Một điều là như thế thì có nhất định phải có chứng minh cho nó không? Chứng minh nào cũng xuất phát từ các quy tắc. Biết đâu các quy tắc nói quá ít.

## Hai thế giới cùng một bộ quy tắc

Giáo sư xin thêm ba phút, rồi viết lên mặt sau tờ kê đồ giặt bộ quy tắc của một trò chơi tí hon.

1. Có ít nhất một vị khách.
2. Mỗi vị khách chào ít nhất một vị khách.
3. Ai được một vị khách chào thì chào lại vị ấy.

Các quy tắc này có cho biết rằng có người được chào không? Có. Theo quy tắc 1 thì có một vị khách, và theo quy tắc 2 vị ấy chào một ai đó. Đó là một chứng minh, và nó dùng được cho mọi khách sạn mà ở đó các quy tắc ấy đều đúng.

Chúng có cho biết liệu có vị khách nào tự chào mình không? Giáo sư vẽ hai khách sạn. Khách sạn A chỉ có một vị khách. Buổi sáng, ông ta rất lịch sự chào chính mình trong gương, và ông ta chào lại. Khách sạn B có hai vị khách, người này chào người kia. Ở cả hai khách sạn, ba quy tắc đều đúng.

| Mệnh đề | Khách sạn A | Khách sạn B | Ta biết gì |
|---|---|---|---|
| Có người được chào | đúng | đúng | suy ra được từ quy tắc 1 và 2 |
| Có người tự chào mình | đúng | sai | không chứng minh được, cũng không bác bỏ được |

![Hình 4. Hai khách sạn có cùng ba quy tắc. Mũi tên chỉ ai chào ai. Ở khách sạn A, câu trả lời là có, còn ở khách sạn B là không.](figs/04-vi.svg)

Vì sao không chứng minh được? Điều gì chứng minh được từ ba quy tắc thì đúng ở mọi khách sạn có ba quy tắc ấy, vậy cũng đúng ở khách sạn B. Nhưng ở đó mệnh đề lại sai. Còn nếu chứng minh được điều ngược lại thì điều ngược lại đúng ở khách sạn A, mà ở đó *nó* sai. Vậy không thể chứng minh là có, cũng không thể chứng minh là không. Ta *biết* chắc như thế, và biết nhờ hai bức vẽ. Người ta nói câu hỏi này **độc lập** với bộ quy tắc.

Ở từng khách sạn một, câu hỏi có câu trả lời rõ ràng. Chỉ là bộ quy tắc không cho biết ta đang ở khách sạn nào. Nếu thêm quy tắc thứ tư, "Không ai tự chào mình", thì câu hỏi được giải quyết. Nhưng khi ấy ta chơi một trò chơi khác.

## Điều đã được chứng minh

Còn tấm thẻ? Với các tập hợp cũng có một bộ quy tắc thông thường, chừng mười quy tắc, và gần như toàn bộ toán học chứng minh được từ đó. Tiên đề chọn là một trong số ấy.

Mỗi khách sạn của giáo sư là một thế giới nhỏ: có vài vị khách, và có bản kê cho biết ai chào ai. Ở đó ta kiểm tra được từng quy tắc. Một thế giới các tập hợp thì có những vật gọi là tập hợp, và cho biết vật nào là phần tử của vật nào. Ở đó ta cũng kiểm tra được từng quy tắc. Năm 1938, Kurt Gödel mô tả một thế giới các tập hợp trong đó mọi quy tắc này đều đúng, mà giữa các căn phòng và các điệu trống không có gì. Năm 1963, Paul Cohen tìm ra cách dựng một thế giới trong đó mọi quy tắc này cũng đều đúng, mà ở giữa *có* một cỡ khác.

Một thế giới như vậy không vẽ được lên tờ kê đồ giặt. Ta tạm tin hai kết quả này, và tập F3 sẽ trở lại với chúng. Chúng đi kèm một điều kiện: các quy tắc thông thường không được mâu thuẫn với nhau. Từ những quy tắc mâu thuẫn với nhau thì điều gì cũng chứng minh được, cả có lẫn không. Chưa ai từng gặp một mâu thuẫn như vậy.

| Khẳng định | Các quy tắc bác bỏ được không? | Các quy tắc chứng minh được không? |
|---|---|---|
| Giả thuyết continuum, từ các quy tắc thông thường | không (Gödel) | không (Cohen) |
| Tiên đề chọn, từ các quy tắc thông thường còn lại | không (Gödel) | không (Cohen) |

![Hình 5. Các quy tắc về tập hợp đứng ở giữa. Ở thế giới này giữa hai cỡ không có gì, ở thế giới kia thì có, và ở cả hai thế giới mọi quy tắc đều đúng.](figs/05-vi.svg)

Vậy Oliver cứ việc đi ngủ. Ai đem đến một chứng minh từ các quy tắc thông thường, cho câu trả lời có hay không, thì hoặc đã nhầm ở đâu đó, hoặc đã tìm ra một mâu thuẫn trong bộ quy tắc. Đây là một định lý về chính bộ quy tắc.

Vậy chuyện tấm thẻ đã hết chưa? Có người bảo rằng chẳng còn gì để hỏi nữa. Có người đi tìm một quy tắc mới, thuyết phục đến mức ai cũng chịu nhận, và giải quyết được câu hỏi. Đến nay họ vẫn chưa thống nhất được quy tắc nào.

## Con đường đã đi

![Hình 6. Cái gì dựa trên cái gì. Hai thế giới cùng bộ quy tắc cho thấy bộ quy tắc không giải quyết được một câu hỏi. Với phép chọn và với khoảng trống đều có những thế giới như vậy.](figs/06-vi.svg)

Bác trực đêm lấy con dấu, ấn thật cẩn thận lên tấm thẻ: *Nếu các quy tắc của khách sạn không mâu thuẫn với nhau thì từ chúng không trả lời được câu này. Đã chứng minh.* Rồi bác đặt nó về chỗ cũ, giữa chiếc găng tay và chiếc ô.

::: {.verse}
**Tấm thẻ trong tủ**

| Giữa phòng và điệu trống
| Thế giới này bỏ không.
| Sang thế giới bên cạnh,
| Có một cỡ ở trong.
|
| Quy tắc ở hai nơi
| Điều nào cũng đúng cả,
| Nên hỏi chúng bao lời,
| Chúng cũng không đáp trả.
|
| Đâu phải ta kém cỏi,
| Đâu phải thiếu đèn soi.
| Điều này đã chứng minh,
| Đóng dấu rồi, thế thôi.
:::

Ngày mai ba người khách phải lên đường, và Alice muốn mang theo một thứ: lý do vì sao không danh sách nào chứa hết mọi điệu trống. Bác trực đêm gãi tai. Ở nhà ga, bác nói, có một ô cửa nhỏ, sau đó là một người thư ký chuyên kiểm tra những gì khách mang theo. Tờ khai chỉ có nửa trang giấy. Làm sao viết được một danh sách vô tận lên nửa trang giấy?

## Bí mật toán học

> **Cỡ vô hạn đầu tiên.** Với mỗi tập hợp $A$ không hữu hạn, ta có $\mathbb N\preceq A$. Lực lượng của $\mathbb N$ được viết là $\aleph_0$, đọc là "aleph không".
>
> **Tiên đề chọn.** Với mỗi họ các tập hợp khác rỗng, có một hàm chọn ở mỗi tập hợp một phần tử.
>
> **Giả thuyết continuum.** Không có tập hợp $S$ nào thỏa mãn
> $$\mathbb N\prec S\prec\mathbb R.$$
>
> **Điều đã biết.** Giả sử các tiên đề thông thường không mâu thuẫn với nhau. Khi đó từ chúng không thể bác bỏ giả thuyết continuum (Gödel, 1938), cũng không thể chứng minh nó (Cohen, 1963). Điều tương tự cũng đúng với tiên đề chọn và các tiên đề còn lại.

Các tiên đề thông thường được gọi là ZFC, theo tên Ernst Zermelo và Abraham Fraenkel, còn chữ C chỉ phép chọn, tiếng Anh là "choice". Ký hiệu $\aleph$ là chữ cái đầu tiên trong bảng chữ cái Hebrew. Công thức $\mathbb N\prec S\prec\mathbb R$ nói rằng lực lượng của $S$ lớn hơn lực lượng của tập hợp các số tự nhiên và nhỏ hơn lực lượng của tập hợp mọi số trên trục số.

Một khẳng định **độc lập** với một số tiên đề nếu từ chúng không thể chứng minh cũng không thể bác bỏ nó. Để chỉ ra điều này, người ta đưa ra hai thế giới. Ở cả hai, các tiên đề ấy đều đúng, nhưng khẳng định kia đúng ở thế giới này mà sai ở thế giới khác.

Định lý Cantor và định lý về cánh cổng hai lỗ khóa không cần tiên đề chọn. Trong cả hai chứng minh, ở mỗi bước đều có quy tắc cho biết phải lấy gì.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cỡ vô hạn nhỏ nhất | Chọn cho mỗi phòng một phần tử | Biết các ngăn vô hạn bắt đầu từ đâu |
| Tiên đề chọn | Những đôi tất trước vô hạn cánh cửa | Chọn khi không nói ra được quy tắc |
| Giả thuyết continuum | Ngăn trống giữa các căn phòng và các điệu trống | Gọi tên lời khẳng định rằng ở đó không có gì |
| Độc lập | Hai khách sạn cùng một bộ quy tắc | Chứng minh rằng không có chứng minh |
| Điều kiện | Quy tắc mâu thuẫn thì điều gì cũng chứng minh được | Phát biểu định lý cho chính xác |

## Thử nghĩ xem

1. Trong trò chơi với ba quy tắc, có đúng một vị khách. Bây giờ có chứng minh được rằng có người tự chào mình không?
2. Hãy bỏ quy tắc 2. Còn chứng minh được rằng có người được chào không?
3. Một chiếc tủ vô tận có một ngăn kéo cho mỗi phòng. Ngăn nào cũng có ít nhất một chiếc chìa khóa, và các chìa trong cùng một ngăn mang những số khác nhau lấy từ 0, 1, 2, ... Có cần tiên đề chọn để lấy ở mỗi ngăn một chiếc chìa không?
4. Có người nói: "Giả thuyết continuum không đúng cũng không sai, nên ai muốn tin sao thì tin." Thật ra người ta đã chứng minh điều gì?
5. Muốn chỉ ra rằng một khẳng định *không* suy ra được từ một số quy tắc thì phải làm gì?

::: {.answers}
**Lời giải.** 1. Có. Theo quy tắc 2, vị khách ấy chào một ai đó, mà ngoài vị ấy ra chẳng có ai. Biết thêm một điều là câu hỏi có lời đáp. 2. Không. Ở một khách sạn có một vị khách không chào ai, quy tắc 1 và 3 vẫn đúng. 3. Không. Có một quy tắc: ở mỗi ngăn, lấy chiếc chìa mang số nhỏ nhất. 4. Rằng các quy tắc thông thường không thể chứng minh cũng không thể bác bỏ nó, nếu chúng không mâu thuẫn với nhau. Đó là một điều nói về các quy tắc, và nó không bảo ai phải tin gì. 5. Mô tả một thế giới trong đó mọi quy tắc ấy đều đúng mà khẳng định thì sai.
:::

## Ghi chú lịch sử

**Đứng đầu danh sách.** Georg Cantor tin rằng giữa hai cỡ ấy không có gì, và đã cố chứng minh mà không được. Năm 1900, David Hilbert đặt câu hỏi này ở vị trí đầu tiên trong danh sách các bài toán mở của ông. Kurt Gödel công bố nửa đầu của câu trả lời năm 1938, nửa sau là của Paul Cohen, năm 1963. Chẳng bao lâu người ta chỉ ra rằng nhiều câu hỏi khác cũng độc lập, và đến nay vẫn còn tranh luận xem điều đó có ý nghĩa gì với tấm thẻ trong tủ.

*Nguồn: Stanford Encyclopedia of Philosophy, "The Continuum Hypothesis".*

**Một quy tắc gây sóng gió.** Năm 1904, Ernst Zermelo phát biểu tiên đề chọn để chứng minh rằng mọi tập hợp đều có thể xếp thứ tự sao cho mỗi phần khác rỗng có một phần tử đầu tiên. Nhiều nhà toán học phản đối, vì quy tắc này hứa hẹn một cách chọn mà không nói chọn ra sao. Năm 1924, Stefan Banach và Alfred Tarski dùng nó để chứng minh rằng có thể chia một quả cầu đặc thành hữu hạn mảnh, rồi từ những mảnh ấy ghép lại thành hai quả cầu, mỗi quả to bằng quả ban đầu. Khi ấy người ta đã thấy rõ rằng nhiều chứng minh quen thuộc từng dùng quy tắc này, như ta đã làm với ngăn vô hạn thấp nhất.

*Nguồn: Stanford Encyclopedia of Philosophy, "The Axiom of Choice".*
