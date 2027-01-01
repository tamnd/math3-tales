---
title: Cưa hay không cưa
form: 2
quote: "Giao tấm ván cho cậu ấy thì tôi yên tâm. Tôi chỉ lo cho cái sàn nhà."
by: "Cô lau gương, khi Oliver hỏi mượn cái cưa"
---

Ở gian thứ bảy của khu trò chơi trên cầu tàu, chuyện gì cũng xảy ra ít nhất hai lần. Một ông khách đi một mình, tay cầm gói cá rán, vừa bước vào đã thấy ba ông khách khác cũng cầm cá rán đi về phía mình, và ông lịch sự chào cả ba. Đó là Phòng gương. Sàn phòng lúc nào cũng ướt, một phần vì biển ở ngay dưới lớp ván, một phần vì cô lau gương không bao giờ chịu xách nửa xô nước.

Cô đang khổ vì bọn trẻ con. Chúng thấp quá, soi gương không thấy mình đâu, và chúng nói điều đó rất to. Vì thế người ta định đặt dọc chân tường một tấm ván dài sáu mét cho trẻ đứng lên. Nhưng tối nào cô cũng phải lau phần sàn bên dưới, mà sáu mét gỗ ướt thì một mình cô không nhấc nổi. Cưa ván thành nhiều khúc đặt nối nhau thì có thể bê đi từng khúc một. Trước khi cầm cưa, cô muốn biết có tất cả bao nhiêu cách cưa. Ở khu trò chơi này, ai có điều muốn biết thì viết lên một tấm thẻ rồi ghim lên tường, và ai cũng được thử sức, không mất tiền:

**Có bao nhiêu cách cưa một tấm ván sáu mét thành các khúc có độ dài là số nguyên mét, nếu có tính đến thứ tự các khúc?**

![Hình 1. Ba trong số các cách. Cách thứ hai và cách thứ ba có những khúc giống nhau nhưng xếp khác thứ tự, nên là hai cách.](figs/01-vi.svg)

| Hỏi về tấm thẻ | Luật |
|---|---|
| Một khúc được dài bao nhiêu? | 1, 2, 3, 4, 5 hoặc 6 mét, không có nửa mét |
| $1+2+3$ và $3+2+1$ có phải hai cách không? | Phải. Trẻ con đi dọc tường từ trái sang phải, và gặp các khúc theo thứ tự khác nhau |
| Để nguyên tấm ván có tính không? | Có. Đó là cách chỉ có một khúc |
| Hai khúc dài bằng nhau được không? | Được, ví dụ $2+2+2$ |

Đến đây bạn nên gấp sách lại chừng mười phút. Hãy lấy một băng giấy có sáu ô, hoặc viết ra những phép cộng có kết quả bằng 6. Tìm vài cách thì vui. Cái khó đến sau, khi không nghĩ ra thêm cách mới và bạn phải quyết định xem như thế đã hết hay chưa.

## Danh sách không biết đâu là hết

Oliver bắt tay vào ngay, mỗi bên tai gài một cây bút chì. Đầu tiên là tấm ván để nguyên. Rồi đến hai khúc, và ở đoạn này cậu rất ngăn nắp: $1+5$, $2+4$, $3+3$, $4+2$, $5+1$. Từ đó trở đi, các cách hiện ra lộn xộn, thích lúc nào thì hiện lúc ấy, và cậu gặp cách nào ghi cách ấy. Được 21 hàng thì cậu không nghĩ thêm được gì, bèn đặt bút xuống.

Cô lau gương đứng trên thang đọc danh sách, chậm rãi như khi cô tìm dấu tay trên mặt kính. Cách $1+2+3$ được ghi hai lần. Thế là còn 20. Alice, cô bé mặc váy vàng, chỉ xem những cách có ba khúc, và thấy thiếu $1+3+2$ với $2+3+1$. Alice định xem tiếp những cách có bốn khúc, nhưng chẳng có gì để xem. Oliver chưa ghi được cách nào như thế.

![Hình 2. Danh sách của Oliver, xếp lại theo số khúc. Có một cách được ghi hai lần, còn hàng bốn khúc thì trống.](figs/02-vi.svg)

Một danh sách như thế không có gì đáng cười. Danh sách nào ghi theo trí nhớ cũng hỏng đúng ở chỗ này: hàng nào cũng chỉ báo rằng mình có mặt, không hàng nào báo rằng còn thiếu ai. Oliver viết xuống dưới "21 hàng, 20 cách, không có cách nào bốn khúc", rồi ghim tờ giấy lên tường, cạnh rất nhiều tờ giấy khác.

Alice thì chuyển sang những tấm ván ngắn hơn, vì ván ngắn thì liệt kê được đến hết thật.

| Tấm ván dài | Tất cả các cách | Số cách |
|---:|---|---:|
| 1 | $1$ | 1 |
| 2 | $2$; $1+1$ | 2 |
| 3 | $3$; $2+1$; $1+2$; $1+1+1$ | 4 |
| 4 | $4$; $3+1$; $1+3$; $2+2$; $2+1+1$; $1+2+1$; $1+1+2$; $1+1+1+1$ | 8 |

Cứ thêm một mét, số cách lại gấp đôi: 1, 2, 4, 8. Cứ thế thì năm mét có 16 cách, sáu mét có 32 cách. Nhưng bốn tấm ván ngắn chỉ cho ta quyền đoán. Chưa ai nói được vì sao tấm ván dài hơn lại phải tiếp tục như vậy.

## Năm vạch phấn

Cô lau gương trèo xuống thang, tay cầm một mẩu phấn. Cô không hề để ý đến các khúc. Cô vạch một vạch sau mỗi mét, được năm vạch. Rồi cô đến vạch thứ nhất, giơ cưa lên và hỏi: "Cưa hay không cưa?" Sang vạch thứ hai, cô lại hỏi đúng câu ấy.

![Hình 3. Năm vạch phấn và các câu trả lời của tấm ván 2 + 1 + 3. Hai câu "cưa" chia tấm ván thành ba khúc.](figs/03-vi.svg)

::: {.verse}
**Năm vạch phấn**

| Vạch thứ nhất lắc đầu,
| Vạch thứ hai gật: "Cưa!"
| Vạch thứ ba theo sau,
| Hai vạch cuối chẳng ưa.
|
| Hỏi hết năm vạch phấn,
| Ván thành ba khúc rời:
| Hai, một, ba đứng cạnh,
| Thứ tự không đổi dời.
:::

Năm câu hỏi, câu nào cũng có hai cách trả lời, và câu này không phụ thuộc câu kia. Vạch thứ nhất có 2 cách trả lời. Ứng với mỗi cách ấy, vạch thứ hai lại có 2 cách, thành 4. Rồi 8, rồi 16, và cuối cùng có

$$2\cdot2\cdot2\cdot2\cdot2=32$$

hàng gồm năm câu trả lời. Nhưng tấm thẻ hỏi về những tấm ván, còn ta vừa đếm những hàng câu trả lời. Dựa vào đâu mà bảo hai thứ ấy nhiều bằng nhau?

## Lối đi và lối về

Cầm một tấm ván đã cưa, bạn có thể đi dọc theo nó mà đọc ra các câu trả lời: ở mỗi vạch, hoặc có vết cưa, hoặc không. Đó là lối đi. Cầm một hàng câu trả lời, bạn có thể lấy một tấm ván nguyên và làm đúng theo hàng ấy. Đó là lối về. Bây giờ ta thử đi trọn một vòng, lần lượt xuất phát từ hai phía.

| Xuất phát từ | Sang bên kia | Quay về | Có về đúng nhà không? |
|---|---|---|---|
| tấm ván $2+1+3$ | không, cưa, cưa, không, không | $2+1+3$ | có |
| tấm ván $6$ | không, không, không, không, không | $6$ | có |
| cưa, cưa, cưa, cưa, cưa | $1+1+1+1+1+1$ | cưa, cưa, cưa, cưa, cưa | có |
| không, không, cưa, không, không | $3+3$ | không, không, cưa, không, không | có |

Đây mới là bốn ví dụ, nhưng lý do thì đúng cho mọi tấm ván và mọi hàng câu trả lời. Vết cưa của tấm ván nằm ở đúng những vạch có chữ "cưa" trong hàng của nó. Bởi vậy, ai làm theo hàng ấy sẽ cưa lại đúng những vết cũ, và ai đọc tấm ván mới sẽ đọc lại đúng những câu trả lời cũ.

Từ hai vòng đi về ấy, ta suy ra tất cả. Liệu hai tấm ván khác nhau có thể có chung một hàng không? Không thể, vì khi ấy lối về từ hàng đó phải dẫn tới cả hai tấm, mà lối về chỉ dẫn tới một. Liệu có hàng nào bị thừa ra, không có tấm ván nào không? Cũng không, vì chính hàng ấy chỉ cho ta cách cưa ra tấm ván của nó. Như vậy mỗi tấm ván có một hàng của riêng mình, và mỗi hàng có một tấm ván của riêng mình. Hai bên giống như ông khách cầm gói cá rán và bóng của ông trong gương: bên này có mặt thì bên kia cũng có mặt.

Cách ghép đôi hai danh sách như thế, có lối đi và lối về, mà đi rồi về thì luôn đúng chỗ cũ, gọi là **song ánh**. Hai danh sách có một song ánh nối với nhau thì dài bằng nhau, và để biết điều đó ta chẳng cần đếm danh sách nào cả. Với tấm ván sáu mét, danh sách dễ đếm là danh sách các hàng câu trả lời. Danh sách ấy có 32 hàng, vậy có 32 cách cưa tấm ván.

![Hình 4. Tám cách cưa một tấm ván bốn mét và tám hàng câu trả lời ở ba vạch. Bạn có thể lần theo từng đường nối, theo cả hai chiều.](figs/04-vi.svg)

Điều Alice đoán giờ cũng có lý do. Thêm một mét là thêm một vạch, thêm một vạch là thêm một câu hỏi có hai cách trả lời. Tấm ván mười mét có chín vạch, nên có $2^9=512$ cách cưa. Chắc chẳng ai muốn đọc danh sách ấy.

## Một cách ghép trả lời nhiều câu hỏi

Giả sử cô lau gương muốn có đúng ba khúc. Muốn được ba khúc thì phải cưa hai lần. Vậy ta tìm những hàng có đúng hai câu "cưa", nghĩa là chọn hai trong năm vạch. Vạch này có 5 cách chọn, vạch kia còn 4 cách. Nhưng làm thế thì mỗi cặp vạch bị đếm hai lần, mỗi thứ tự một lần, nên số cách là $5\cdot4\div2=10$.

![Hình 5. Cả mười cách có ba khúc. Mỗi cách là một lần chọn hai vạch trong năm vạch. Hai cách có khung đậm là hai cách còn thiếu trong danh sách của Oliver.](figs/05-vi.svg)

Với số khúc khác, ta cũng làm như vậy. Chọn những vạch để cưa hay chọn những vạch để không cưa thì cũng là một việc, nên dãy số đọc xuôi hay đọc ngược đều giống nhau.

| Số khúc | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Số vết cưa | 0 | 1 | 2 | 3 | 4 | 5 |
| Số cách | 1 | 5 | 10 | 10 | 5 | 1 |
| Trong danh sách của Oliver | 1 | 5 | 8 | 0 | 5 | 1 |

Các số ở hàng "Số cách" cộng lại được 32, đúng như phải thế. Hàng cuối cho thấy 12 cách còn thiếu nằm ở đâu.

Nhận ra loại bài này bằng dấu hiệu gì? Bằng những trường hợp nhỏ cứ tăng gấp đôi: 1, 2, 4, 8. Thấy vậy thì hãy tìm những câu hỏi chỉ có hai cách trả lời và không vướng víu nhau. Ai viết một câu nhạc gồm sáu phách đều nhau, mỗi nốt ngân một hoặc nhiều phách trọn, cũng đang đứng trước đúng năm vạch ấy. Sau mỗi phách, hoặc có nốt mới, hoặc nốt cũ còn ngân.

## Bỏ tất cả vào thùng

Ván cưa xong, Oliver tiện tay ném các khúc vào một cái thùng, rồi hỏi có thể có bao nhiêu kiểu thùng khác nhau. Cậu có sẵn câu trả lời: 32, cũng nhờ năm vạch phấn ấy. Nhưng trong thùng thì không khúc nào đứng trước khúc nào. Các tấm ván $1+2+3$, $3+2+1$ và bốn tấm nữa đều trở thành cùng một cái thùng có một khúc 1, một khúc 2, một khúc 3. Nhìn vào thùng, không ai biết trước đó là tấm nào trong sáu tấm. Có lối đi mà không có lối về.

![Hình 6. Những tấm ván bốn mét được bỏ vào thùng. Có ba tấm vào chung một thùng, và cái thùng không cho biết trước đó là tấm nào.](figs/06-vi.svg)

Đến đây phương pháp này không dùng được nữa. Đem chia cũng không xong, vì các thùng không nhận số tấm ván như nhau. Thùng có 1, 2 và 3 nhận sáu tấm, còn thùng có 2, 2 và 2 chỉ nhận một tấm. Alice ghi ra tất cả các thùng, mỗi thùng kể từ khúc dài nhất đến khúc ngắn nhất, và đếm được 11.

Thế thì lối đi một chiều có vô ích không? Nó vẫn cho ta biết một điều. Thùng nào cũng nhận ít nhất một tấm ván, nên số thùng không thể nhiều hơn số tấm ván. Chưa cần đếm thùng, ta đã biết có nhiều nhất 32 thùng. Vậy một cách ghép thiếu lối về vẫn có thể cho ta một giới hạn.

## Con đường đã đi

![Hình 7. Đường đi của tấm ván 2 + 1 + 3. Nhờ mũi tên quay về, đếm hàng câu trả lời cũng là đếm tấm ván.](figs/07-vi.svg)

::: {.verse}
**Đi rồi về**

| Hỏi từng tấm ván đã cưa,
| Năm câu đáp cũ vẫn chưa phai mờ.
| Hỏi từng hàng đáp trên tờ,
| Ra ngay một tấm, chẳng chờ tấm hai.
| Hai bên đủ cặp sánh vai,
| Đếm xong hàng đáp, khỏi mài lưỡi cưa.
:::

Mấy vạch phấn hôm nay thật dễ tính. Vạch thứ nhất nói gì thì nói, vạch thứ hai vẫn được tự do trả lời theo ý mình. Nhưng trên tấm gương bên cạnh, ai đó đã vẽ một người tí hon leo thang, lúc lên lúc xuống, và không bao giờ được chạm đất. Ở đó, câu trả lời này cấm câu trả lời kia. Khi các câu trả lời vướng vào nhau như thế, liệu ta còn đếm được không?

## Bí mật toán học

> **Song ánh.** Cho $A$ và $B$ là hai danh sách không có phần tử nào lặp lại. Quy tắc $f$ dẫn từ mỗi phần tử của $A$ tới một phần tử của $B$, quy tắc $g$ dẫn từ mỗi phần tử của $B$ tới một phần tử của $A$. Nếu $g(f(a))=a$ với mọi $a$ thuộc $A$ và $f(g(b))=b$ với mọi $b$ thuộc $B$ thì $f$ là một **song ánh**, và $A$ với $B$ có số phần tử bằng nhau.
>
> **Cách cưa có kể thứ tự.** Một tấm ván $n$ mét có $2^{n-1}$ cách cưa thành các khúc có độ dài là số nguyên mét, nếu kể cả thứ tự các khúc. Trong số đó, có $\binom{n-1}{k-1}$ cách cho đúng $k$ khúc.

Cách đọc các ký hiệu: $f(a)$ là nơi ta tới khi theo lối đi từ $a$, còn $g(b)$ là nơi ta tới khi theo lối về từ $b$. Trong truyện này, $f(2+1+3)$ là hàng "không, cưa, cưa, không, không". Tấm ván $n$ mét có $n-1$ vạch, vì ở hai đầu ván không có vạch. Còn $\binom{n-1}{k-1}$ là số cách chọn $k-1$ vật trong $n-1$ vật. Với $n=6$ và $k=3$, đó là $\binom52=10$.

Cả hai điều kiện đều cần. Riêng điều kiện thứ nhất nói rằng không có hai phần tử nào của $A$ tới cùng một chỗ, nên $A$ không dài hơn $B$. Riêng điều kiện thứ hai nói rằng phần tử nào của $B$ cũng có lối dẫn tới, nên $B$ không dài hơn $A$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Liệt kê bằng tay | 21 hàng, một hàng ghi hai lần, không có bốn khúc | Hiểu vì sao phải tìm cách ghép đôi |
| Danh sách dễ đếm | Năm vạch phấn, cưa hay không cưa | Biến một phép đếm khó thành phép nhân |
| Song ánh | Đi một vòng rồi về đúng nhà, từ cả hai phía | Biết hai danh sách dài bằng nhau |
| Một phần của danh sách | Hai vết cưa cho ba khúc | Dùng lại cách ghép cũ để đếm tiếp |
| Không có lối về | Cái thùng làm mất thứ tự | Biết khi nào chỉ còn lại "nhiều nhất" |

## Thử nghĩ xem

1. Một tấm ván năm mét cần được cưa thành đúng ba khúc. Có bao nhiêu cách?
2. Có bao nhiêu cách cưa tấm ván sáu mét nếu khúc đầu tiên phải dài một mét?
3. Có người ghép mỗi tấm ván sáu mét với số khúc của tấm ván ấy. Đó có phải là một song ánh với các số từ 1 đến 6 không?

::: {.answers}
**Lời giải.** 1. Sáu cách. Năm mét có bốn vạch, và ta chọn hai vạch trong số đó: $4\cdot3\div2=6$. 2. Mười sáu cách. Vạch thứ nhất phải trả lời "cưa", bốn vạch còn lại tự do, nên có $2^4=16$ cách. 3. Không. Có lối đi, nhưng số 2 không cho biết đó là tấm nào trong năm tấm ván có hai khúc. Có 32 tấm ván mà chỉ có 6 con số.
:::

## Ghi chú lịch sử

**Ba từ trong một cuốn sách.** Ba từ injection, surjection và bijection (nay tiếng Việt gọi là đơn ánh, toàn ánh và song ánh) cùng bước vào toán học năm 1954, ở trang 80 một cuốn sách tiếng Pháp về lý thuyết tập hợp của Nicolas Bourbaki. Năm 1959, R. O. Gandy viết bài điểm sách. Ông viết rằng người ta đang rất cần những từ chuẩn cho ba khái niệm này, và hỏi liệu ba từ mới có được chấp nhận hay không. Chúng đã được chấp nhận, ngay cả với những người viết bằng tiếng Anh. Trong truyện này, quy tắc là đơn ánh nếu không có hai tấm ván nào chung một hàng, và là toàn ánh nếu không có hàng nào bị thừa.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (I)", MacTutor, Đại học St Andrews.*

**Những ngọn đèn ở Madrid.** Năm 2008, một bài của kỳ thi Olympic Toán học Quốc tế hỏi về hai loại kế hoạch bấm $2n$ ngọn đèn. Lúc đầu mọi ngọn đèn đều tắt. Kế hoạch nào cũng có số lần bấm như nhau, và cuối cùng thì $n$ ngọn đầu sáng, các ngọn còn lại tắt. Loại thứ nhất được bấm mọi ngọn đèn, loại thứ hai chỉ được bấm $n$ ngọn đầu. Đề bài hỏi số kế hoạch loại thứ nhất gấp mấy lần loại thứ hai. Có thể trả lời bằng một cách ghép chỉ có lối đi: mỗi khi kế hoạch bấm một trong $n$ ngọn sau, ta bấm ngọn tương ứng trong $n$ ngọn đầu. Ở đây nhiều kế hoạch loại thứ nhất dẫn tới cùng một kế hoạch loại thứ hai, và lần nào cũng nhiều như nhau. Câu đố 7 trong xưởng của chương này cho thấy vì sao, với bốn lá bài. Vậy chỉ cần chia. Truyện sau cũng làm như thế, với một chiếc bánh xe.

*Nguồn: Olympic Toán học Quốc tế lần thứ 49, Madrid 2008, Bài 5, đề thi chính thức bằng tiếng Anh.*
