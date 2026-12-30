---
title: Ba vỏ bao diêm và một cây bút chì
form: 2
quote: "Cần thêm một khu phố mở. Yêu cầu: hòa thuận với các khu đang có."
by: "Thẻ cài trên thành phố ba vỏ bao diêm"
---

Sáng thứ Hai, các thành phố ra về, mỗi nơi một cỗ xe. Chỉ còn số 2 ở lại trên bệ. Nó bé đến nỗi bác đánh xe bỏ sót.

Ông Edmund quét phòng chia thư. Alice nhặt trong sọt giấy ra ba vỏ bao diêm, vẽ lên mỗi vỏ một cánh cửa, rồi viết $a$, $b$, $c$ trên cửa. Oliver lập tức đòi lập một thành phố. Giáo sư Abel ngồi xuống cỗ xe còn trống và hỏi lập ra để làm gì. Hai cô cậu đáp rằng cứ lập xong đã rồi sẽ biết.

Mọi việc trong bài này bạn đều tự làm được. Bạn cần ba vỏ bao diêm, chín hạt đậu khô, một tấm thẻ bằng bìa, cái kéo, giấy kẻ ô vuông, một cây bút chì và một cây bút màu.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: thành phố có ba ngôi nhà

Một thành phố gồm các ngôi nhà và danh sách các khu mở. Khu không có ai và khu có tất cả mọi người thì lúc nào cũng nằm trong danh sách. Còn lại sáu nhóm nhà: $\{a\}$, $\{b\}$, $\{c\}$, $\{a,b\}$, $\{a,c\}$ và $\{b,c\}$. Với mỗi nhóm, bạn được chọn có hoặc không. Nhưng danh sách phải hợp lệ: hễ có hai khu thì phải có cả hợp lẫn phần chung của chúng.

Mục tiêu: **leo thang càng cao càng tốt, dùng càng ít khu mở càng tốt.** Trước khi bắt đầu, hãy đoán ba điều. Muốn có $T_0$ thì phải thêm mấy khu? Muốn có $T_1$ thì phải thêm mấy khu? Và có dựng được thành phố nào dừng đúng ở bậc $T_1$ không? Hãy ghi lại những điều bạn đoán.

::: {.play #three-houses}
![Hình 1. Một thành phố có ba ngôi nhà. Mỗi hàng là một khu mở, vòng tròn tô kín là nhà nằm trong khu. Thành phố này là T0, và để được như thế nó đã dùng thừa một khu.](figs/01-vi.svg)

Trên giấy: với mỗi khu, vẽ ba vòng tròn rồi tô kín những nhà thuộc khu đó. Lấy hai khu bất kỳ, kiểm tra hợp và phần chung của chúng. Sau đó leo thang: với mỗi cặp nhà, hãy hỏi xem có khu nào chứa nhà này mà không chứa nhà kia không.
:::

Hãy dừng ở đây và tự dựng thử vài thành phố đã. Phần dưới nói ra hết các câu trả lời.

Trả lời có hoặc không sáu lần thì có $2^6=64$ cách. Chỉ $29$ cách trong số ấy hợp lệ. Nếu bạn không để tâm vỏ bao diêm nào tên là $a$ thì còn lại chín kiểu thành phố.

| Khu mở, ngoài khu rỗng và cả thành phố | Số cách đặt tên | Bậc cao nhất | Tách được mỗi nhà khỏi mỗi tập đóng không có nhà ấy? |
|---|---:|---|---|
| không có | 1 | chưa lên bậc nào | có, vì không có gì để tách |
| $\{a\}$ | 3 | chưa lên bậc nào | không |
| $\{a,b\}$ | 3 | chưa lên bậc nào | không |
| $\{a\}$, $\{b,c\}$ | 3 | chưa lên bậc nào | **có** |
| $\{a\}$, $\{a,b\}$ | 6 | $T_0$ | không |
| $\{a\}$, $\{b\}$, $\{a,b\}$ | 3 | $T_0$ | không |
| $\{a\}$, $\{a,b\}$, $\{a,c\}$ | 3 | $T_0$ | không |
| $\{a\}$, $\{b\}$, $\{a,b\}$, $\{a,c\}$ | 6 | $T_0$ | không |
| cả sáu khu | 1 | chuẩn tắc | có |

Vậy $T_0$ cần thêm hai khu, khu này nằm trong khu kia. Còn $T_1$ cần đủ cả sáu, vì trong một thành phố $T_1$, mỗi nhà đứng riêng là một tập đóng. Khi đó hai nhà bất kỳ gộp lại cũng đóng, nên nhóm nào cũng mở. Mấy vỏ bao diêm nhảy một mạch từ $T_0$ lên chuẩn tắc, không chạm vào bậc nào ở giữa. Không thể dùng vỏ bao diêm để dựng một thành phố dừng lại ở $T_1$, dù có cả nghìn vỏ. Vì thế vùng ngoại ô phải có vô hạn ngôi nhà.

Hãy nhìn lại hàng thứ tư. Thành phố này qua được bài kiểm tra về một nhà và một tập đóng, thế mà $T_0$ cũng không phải, vì không ai phân biệt được $b$ với $c$. Nếu tính chính quy không bao gồm $T_1$ thì ta đành phải gọi nơi này là chính quy.

### Thí nghiệm thứ hai: tấm thẻ trên chín hạt đậu

Thí nghiệm này làm trên bàn bếp. Lấy giấy kẻ ô vuông, đặt chín hạt đậu lên các giao điểm, hạt số $k$ nằm sang phải đúng $k$ ô và xuống dưới đúng $k$ ô. Đó là đường dốc xuống của hai chiếc đồng hồ. Cắt một tấm thẻ rộng $3$ ô, cao $3$ ô. Tô màu cạnh trái và cạnh dưới. Hai cạnh có màu thuộc về tấm thẻ, hai cạnh kia thì không: con dấu bắt đầu ngay tại góc của nó và dừng ngay trước hai cạnh bên kia.

Đặt góc có hai cạnh tô màu vào hạt số 5, phần còn lại của thẻ nằm về phía trên bên phải. Tấm thẻ phủ mấy hạt? Sau đó xếp lại các hạt theo đường dốc lên, sang phải $k$ ô và lên trên $k$ ô, rồi cũng đặt thẻ vào hạt số 5 như thế.

| Đường xếp đậu | Hạt số 5 nằm ở góc nào của thẻ | Những hạt nằm trên thẻ |
|---|---|---|
| dốc xuống | góc dưới bên trái | 5 |
| dốc lên | góc dưới bên trái | 5, 6, 7 |
| dốc xuống | góc dưới bên phải, sau khi xoay thẻ một phần tư vòng để hai cạnh tô màu gặp nhau ở đó | 3, 4, 5 |

![Hình 2. Tấm thẻ trên đường dốc xuống, trên đường dốc lên, và khi đặt góc khác vào hạt đậu. Cạnh nét liền thuộc về thẻ, cạnh nét đứt thì không. Những hạt tô kín nằm trên thẻ.](figs/02-vi.svg)

Trên đường dốc xuống, hạt nào cũng có một cách đặt thẻ để trên thẻ chỉ có mình nó. Hãy thử cả với hạt 1 và hạt 9. Bây giờ cứ để ai đó tô đen vài hạt, tô thế nào tùy ý. Hạt đen nào cũng có được một tấm thẻ không chạm vào hạt trắng nào.

Vậy vụ cãi nhau không rào nổi ở truyện 6.4 đâu rồi? Không ở đây. Với chín hạt đậu, bạn cứ cắt chín tấm thẻ nhỏ rộng nửa ô, mỗi hạt một tấm. Không hai tấm nào chạm nhau, và tô kiểu gì cũng có hàng rào. Chuyện rắc rối ấy cần số hạt đậu nhiều như số các số thực, mà bếp nhà ai cũng không có ngần ấy. Cái bàn của bạn cho thấy được vì sao mỗi hạt đứng một mình. Còn việc có một cách tô không rào nổi thì phải nhờ đến phép đếm các tờ khai, như ông Edmund đã làm.

### Thí nghiệm thứ ba: lại hàng rào của Oliver

Con đường là $y=0$, con kênh là $y=\frac1x$, tính từ dặm $1$ trở đi. Ở dặm $x$, khoảng trống giữa hai bên rộng $\frac1x$ dặm. Khoảng trống và các dải đều đo thẳng đứng, từ con đường lên con kênh. Oliver vẫn muốn có hai dải đất cùng một bề rộng.

Mục tiêu: **chọn một bề rộng sao cho hai dải không gặp nhau ở bất cứ dặm nào từ 1 đến 1000.** Trên màn hình, trò chơi cho biết hai dải gặp nhau ở đâu. Trên giấy thì có cái bảng ở dưới.

::: {.play #two-fences}
![Hình 3. Khoảng trống ở dặm 20, nhìn qua một chiếc kính lúp luôn phóng cho khoảng trống cao bằng nhau. Hai dải rộng 0,04 thì không đủ chỗ.](figs/03-vi.svg)

Trên giấy: hai dải rộng $w$ cần $2w$ dặm, còn khoảng trống ở dặm $x$ là $\frac1x$. Chúng gặp nhau khi $\frac1x<2w$, tức là ở sau dặm $\frac1{2w}$.
:::

| Bề rộng mỗi dải | 0,2 | 0,04 | 0,01 | 0,0005 |
|---|---:|---:|---:|---:|
| Hai dải gặp nhau ở sau dặm | 2,5 | 12,5 | 50 | 1000 |

Với $0{,}0005$ bạn đã đạt mục tiêu, thế mà đến dặm $1001$ hai dải vẫn gặp nhau. (Thanh trượt trên màn hình dừng ở đó. Con đường thì đi tiếp.) Bây giờ, ở đâu cũng vậy, cho mỗi bên lấy một phần ba khoảng trống. Trên màn hình có một nút để làm việc này. Khi đó ở giữa luôn còn lại một phần ba, ở dặm $20$ cũng thế mà ở dặm $20$ triệu cũng thế. Bề rộng của hàng rào này không còn là một con số. Nó là một quy tắc, cho mỗi dặm một con số riêng.

## Câu đố

Ba câu cuối khó hơn, và câu nào cũng có gợi ý.

1. Ở phố Sương Mù với một tấm biển, ông Alfred có một khu mở của riêng mình, còn ông Wilfred thì không. Bác đưa thư đứng trước cửa nhà ông Alfred và không đi đâu cả. Dãy $A,A,A,\ldots$ của bác hội tụ về ai?
2. Một lá thư gửi đến nhà $\sqrt3=1{,}73205\ldots$ trên phố Dài, trong khu $V=(1{,}73;\ 1{,}74)$. Hãy tìm một trang có hai đầu là phân số, chứa ngôi nhà và nằm gọn trong $V$. Trong danh sách riêng của ngôi nhà, khu đầu tiên có dạng $\left(\sqrt3-\frac1n;\ \sqrt3+\frac1n\right)$ dùng được là khu nào?
3. Một lá thư không đề tên người gửi viết: *Ai trong chúng tôi cũng có danh sách riêng, một danh sách đèn là đủ cho chúng tôi, và chúng tôi không compact.* Nơi nào trong mười hai thành phố có thể đã viết thư này? Hỏi thêm hai câu nào trên tấm thẻ thì biết chắc?
4. Ông thổi kèn không tách được khỏi cả phường hội những người thính ngủ ở $1,\frac12,\frac13,\ldots$ Ông có tách được khỏi một trăm người đầu tiên của phường hội không?
5. Một thành phố có năm ngôi nhà và là $T_1$. Nó có bao nhiêu khu mở?
6. Thành phố của hai chiếc đồng hồ không chuẩn tắc. Còn đường dốc xuống $L$, nếu coi là một thành phố riêng, có chuẩn tắc không? Điều đó có trái với những gì chương này nói về các phần không? (Gợi ý: trên $L$, những nhóm cặp nào là mở?)
7. Ông cuối của hàng người dài mong có khách. Chứng minh rằng ông nằm trong bao đóng của tất cả những người khác, vậy mà ai đi thăm những người khác, theo lối nào, cũng không hội tụ về ông. (Gợi ý: một dãy chỉ ghé thăm được một danh sách người. Ai đứng sau tất cả họ?)
8. Cho thành phố $X$, và trong tích $X\times X$ lấy tập $D$ gồm mọi cặp $(x,x)$. Chứng minh rằng $X$ là Hausdorff khi và chỉ khi $D$ đóng. (Gợi ý: con dấu $U\times V$ không chứa cặp nào của $D$ thì nghĩa là gì?)

::: {.answers}

1. Về cả hai. Khu mở nào quanh ông Alfred cũng chứa ông Alfred, còn khu mở duy nhất quanh ông Wilfred là cả con phố, mà trong đó cũng có ông Alfred. Bác đưa thư đứng yên một chỗ mà đến được cả hai nhà. Trong một thành phố Hausdorff thì không thể có chuyện ấy.
2. Chẳng hạn $(1{,}731;\ 1{,}733)$. Với danh sách riêng, $\frac1n$ không được lớn hơn $\sqrt3-1{,}73=0{,}00205\ldots$, và số đầu tiên như thế là $n=488$. Phía bên phải còn rộng hơn, $0{,}00794\ldots$, nên phía bên trái quyết định.
3. Các số 5, 7 và 8: con phố có ông thổi kèn, các khung giờ và phố Dài. Hãy hỏi cả thành phố có chung một cuốn danh bạ không. Nếu không thì đó là số 7. Nếu có, hãy hỏi bậc cao nhất: Hausdorff là số 5, chuẩn tắc là số 8.
4. Được. Trong một trăm người ấy, người ở gần nhất có nhà tại $\frac1{100}$. Hãy cho ông thổi kèn mọi ngôi nhà nằm giữa $-\frac1{200}$ và $\frac1{200}$, và cho mỗi người trong một trăm người kia một khoảng quanh nhà mình, nằm hẳn về bên phải $\frac1{200}$. Hợp của các khoảng này là khu mở và không gặp khu của ông thổi kèn. Chính vì phường hội kéo dài vô tận mà ông không còn chỗ.
5. $2^5=32$, tức là mọi nhóm nhà. Trong thành phố $T_1$, mỗi ngôi nhà đứng riêng là tập đóng. Hợp của hữu hạn tập đóng cũng đóng, nên với năm ngôi nhà, nhóm nào cũng đóng. Khi đó phần còn lại của mỗi nhóm là mở, mà những phần còn lại ấy cũng chính là mọi nhóm.
6. Có. Trên $L$, mỗi cặp đứng riêng là một khu mở, nên nhóm nào cũng mở, và hai nhóm không có điểm chung thì tự chúng đã là hàng rào. Không có gì trái nhau ở đây. Phần đóng của một thành phố chuẩn tắc thì chuẩn tắc, còn một phần chuẩn tắc thì không làm cho cả thành phố chuẩn tắc.
7. Khu mở nào quanh ông cũng chứa một đoạn ngay trước mặt ông, bắt đầu từ sau lưng một người nào đó. Người ấy có một người đứng sát ngay sau lưng, không phải ông cuối, nên trong đoạn này có người khác. Bây giờ hãy lấy một dãy gồm những người khác. Dãy ấy ghé thăm một danh sách người, và trong hàng này có một người $p$, không phải ông cuối, đứng sau tất cả họ. Khu gồm mọi người đứng sau $p$ có ông cuối hàng, mà dãy không lần nào đi vào.
8. Giả sử $X$ là Hausdorff và $x\neq y$. Lấy $U$ quanh $x$ và $V$ quanh $y$ không gặp nhau. Con dấu $U\times V$ chứa $(x,y)$ và không chứa cặp nào có dạng $(z,z)$. Vậy mỗi cặp ở ngoài $D$ đều có một con dấu nằm trọn ngoài $D$, và $D$ đóng. Bây giờ giả sử $D$ đóng và $x\neq y$. Khi đó $(x,y)$ có một con dấu $U\times V$ không chứa cặp nào của $D$. Nếu có $z$ nằm trong cả $U$ lẫn $V$ thì $(z,z)$ nằm trong con dấu. Vậy $U$ và $V$ không gặp nhau.
:::

## Sổ tay của cả chương

Alice đã mang theo hai tờ giấy để ghi chép, một tờ cho "có bao nhiêu khu", một tờ cho "tách nhau đến đâu". Cuối cùng cô dán hai tờ lại làm một.

| Truyện | Câu hỏi | Ghi lại điều gì | Ai cản đường | Cẩn thận |
|---|---|---|---|---|
| Mười một cỗ xe | Ít nhất phải có mấy trang? | Đếm được thứ nhất và thứ hai, khả ly, Lindelöf | Các khung giờ, Topolia Thượng | Mỗi nhà một danh sách chưa phải là cả thành phố một cuốn |
| Phố Sương Mù | Phân biệt được những ai? | $T_0$, $T_1$, Hausdorff, chính quy, chuẩn tắc | Mỗi bậc một thành phố | Chính quy và chuẩn tắc bao gồm cả $T_1$ |
| Viên gạch | Khi nào có hàng rào? | Cây thước, hai lượt gập, hai ông đốc công, hàng người sắp thứ tự tốt | Những nhóm không đóng | Khoảng cách $0$ chưa có nghĩa là có điểm chung |
| Lá thư đến sớm | Cái gì truyền được sang tích và sang từng phần? | Con dấu $U\times V$, bổ đề Jones | Hai chiếc đồng hồ, ông cuối hàng | Chuẩn tắc truyền cho phần đóng, không truyền cho tích |
| Triển lãm | Một ví dụ chứng tỏ được gì? | Một bậc và năm câu trả lời | Thành phố từ điển | Một ví dụ bác bỏ được, bao nhiêu ví dụ cũng không chứng minh được |

::: {.verse}
**Bưu điện đóng cửa**

| Bưu điện treo chìa khóa,
| Bác đưa thư tháo giày.
| Hàng người còn dài lắm,
| Thôi, hết giờ hôm nay.
|
| Có thư cho ông cuối,
| Nhờ người trước đưa vào.
| Tìm người đứng ngay trước,
| Tìm mãi, có ai nào.
|
| Có điều gì vừa nghĩ,
| Gửi Alfred xem qua.
| Phố nhỏ hai nhà ấy
| Cắn đau nhất đấy mà.
|
| Chiếc thang đem cất kỹ,
| Dựa vào góc sau phòng.
| Mèo trèo lên tận đỉnh
| Nằm ngủ, thế là xong.
:::

## Cánh cửa tiếp theo

Trên bưu điện còn một tầng nữa. Trước nay chưa ai hỏi trên đó có ai ở, dù thỉnh thoảng trần nhà lại nhỏ giọt xuống, và không lần nào trùng màu với lần trước. Tối thứ Hai, trần nhỏ giọt màu xám.

Mấy người leo lên cầu thang. Căn phòng trên cùng là một xưởng vẽ, trong đó có một người tên là Victor, tay cầm cây cọ. Trước mặt ông dựng tấm bản đồ Topolia, kéo gần hết từ tường này sang tường kia. Phần của các ông thợ rèn đã tô đen, phần của các nhà thiên văn đã tô trắng. Cả hai phần đều đóng và không có điểm chung. Mọi chỗ ở giữa vẫn là giấy chưa vẽ.

Ông kể rằng hội đồng thành phố đã đặt hàng. Màu đen phải chuyển dần sang màu trắng, qua đủ mọi sắc xám. Đứng ở nhà nào, bước nhẹ ra khỏi cửa, cũng không được thấy màu nhảy vọt. Ông có hỏi mượn một cây thước để pha màu xám theo khoảng cách. Họ nhìn ông bằng ánh mắt mà người Topolia vẫn dành cho những ai hỏi mượn thước.

![Hình 4. Tấm bản đồ của Victor. Một tập đóng màu đen, tập đóng kia màu trắng, còn giấy ở giữa thì chưa vẽ.](figs/04-vi.svg)

Ông Edmund kể cho Victor nghe về hàng rào. Victor lịch sự đáp rằng một hàng rào là bước mở đầu: nó tách nửa sẫm ra khỏi nửa nhạt. Nhưng rồi ông sẽ cần thêm một hàng rào giữa phần đen và hàng rào đầu tiên, và thêm một cái nữa giữa hàng rào ấy và phần trắng. Ông nhìn tờ giấy, trên đó còn chỗ cho rất nhiều hàng rào. Liệu có thể tô từ đen sang trắng mà không có bước nhảy nào, khi không ai đo được khoảng cách?
