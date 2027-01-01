---
title: Bi chia thành đống
form: 2
quote: "Tôi từng nằm trong đống bốn viên, cũng từng nằm một mình. Cảnh vẫn thế, chỉ thiếu người nói chuyện."
by: "Một viên bi xanh"
---

Sáu viên bi trên khay chẳng bao giờ chịu nằm yên, ít ra là trong một căn phòng đứng trên những chân gỗ cắm xuống biển. Cô lau gương đang sắp uống trà nên có sẵn mấy chiếc đĩa nhỏ. Cô bày đĩa ra, mỗi đống bi một chiếc, và thế là bi nằm ngoan.

Sáu viên bi muốn chia thành những đống nào cũng được. Một viên nằm riêng cũng là một đống. Đĩa nào đặt ở đâu không quan trọng, chỉ tính mỗi đống có mấy viên, nên $4+1+1$ và $1+4+1$ là cùng một cách. Tất cả có 11 cách. Nhưng Alice và Oliver mỗi người lại có một luật.

| Luật của ai | Điều không được phép | Một ví dụ phạm luật |
|---|---|---|
| Oliver | đống bi mà ba người chia đều được, không thừa viên nào | $3+3$ |
| Alice | một cỡ đống có mặt từ ba lần trở lên | $2+2+2$ |

Oliver bảo rằng một đống như thế bao giờ cũng kéo đến ba người đòi chia. Cô bé Alice thì thấy hai đống bằng nhau là một đôi, còn ba đống bằng nhau trông như tấm gương bị lỗi.

![Hình 1. Hai cách xếp sáu viên bi lên đĩa. Mỗi cách được luật này cho phép nhưng luật kia thì không.](figs/01-vi.svg)

**Mỗi luật cho phép bao nhiêu cách? Và nếu hai số ấy bằng nhau thì có lý do nào đúng cho cả bảy viên, thậm chí một trăm viên không?**

Bạn hãy lấy sáu hạt đậu khô và một tờ giấy, rồi viết ra cả hai danh sách. Sau đó thử tìm cho mỗi cách của Oliver một bạn trong danh sách của Alice.

## Đầu với đầu, cuối với cuối

Danh sách của Oliver có bảy cách, danh sách của Alice cũng có bảy cách. Alice viết hai danh sách cạnh nhau, cách nào có đống lớn hơn thì đứng trước. Rồi cô kẻ một đường từ cách đầu tiên sang cách đầu tiên, từ cách thứ hai sang cách thứ hai, cứ thế cho đến hết.

![Hình 2. Những đường nối của Alice. Hai danh sách xếp theo thứ tự, và mỗi cách được nối với cách nằm ngang nó.](figs/02-vi.svg)

Bảy đường, không cách nào thiếu bạn, không bạn nào bị nối hai lần. Chẳng ai tìm ra lỗi gì. Thế rồi cô lau gương dốc túi áo và đặt lên khay viên bi thứ bảy.

Bức vẽ bỗng thành vô dụng. Alice phải viết lại cả hai danh sách, lần này mỗi bên có 9 cách, rồi kẻ chín đường mới. Đến tám viên bi, cô lại phải làm từ đầu. Cô thử hỏi chính bức vẽ của mình vì sao $5+1$ lại đi với $6$, và nó chỉ có một câu trả lời: vì cả hai đều đứng trên cùng. Hai danh sách nào dài bằng nhau cũng kẻ được những đường như thế. Vậy chúng không cho biết vì sao hai danh sách dài bằng nhau. Chúng chỉ dùng điều đó mà thôi.

Cô cần một quy tắc chỉ nhìn vào một cách xếp, không cần danh sách nào, rồi từ chính những đống bi mà tìm ra bạn của nó.

## Một chiếc đĩa cho tách trà

Oliver vừa xếp $2+2+2$, nên đang dùng ba chiếc đĩa. Cô lau gương hỏi xin lại một chiếc để đặt tách trà. Cậu dồn cả ba đống vào một đĩa, trả cô hai chiếc kia, rồi nhìn xem còn gì. Còn một đống 6 viên. Luật của cậu không cho phép đống ấy, nhưng luật của Alice thì cho.

Cậu bèn thử làm vậy với những cách khác: **gom ba đống bằng nhau thành một**. (Ta gọi tắt đống có 3 viên là *đống 3*, đống có 1 viên là *đống 1*, cứ thế.) Cách $2+1+1+1+1$ có bốn đống 1. Ba đống trong đó gom lại thành một đống 3, và cậu được $3+2+1$, một cách có trong danh sách của Alice. Cách gồm sáu đống 1 thì thành $3+1+1+1$. Lần này cậu thất vọng, vì cách ấy chẳng có trong danh sách nào. Nó có một đống 3, lại có cả ba đống bằng nhau.

Nhưng có ba đống bằng nhau thì lại gom được lần nữa. Khi ấy ta được $3+3$, và cách này có trong danh sách của Alice.

![Hình 3. Cái máy làm việc với ba cách của Oliver. Vòng tròn khoanh ba đống bằng nhau sắp được gom lại.](figs/03-vi.svg)

Cái máy là như thế: chừng nào còn ba đống bằng nhau thì gom chúng thành một. Máy phải có lúc dừng, vì mỗi lần gom là số đống giảm đi hai. Khi máy dừng thì không cỡ nào có mặt ba lần, nên nó luôn dừng trong danh sách của Alice. Bốn cách còn lại của Oliver không hề có ba đống bằng nhau. Chúng có trong cả hai danh sách, và máy để chúng y nguyên.

::: {.verse}
**Cái máy gom ba**

| Bằng nhau ba đống, gom rồi,
| Ngó xem còn đống nào ngồi thành ba.
| Muốn về, cứ cắt dần ra,
| Chia ba mà hết, ấy là cắt ngay.
| Khi không cắt được, dừng tay,
| Bi nằm đúng kiểu trên khay lúc đầu.
:::

## Cho máy chạy lùi

Nửa sau bài thơ đã nói ra lối về. Hãy lấy một cách của Alice. Chừng nào còn một đống mà ba người chia đều được thì **chia đống ấy thành ba đống bằng nhau**. Từ $3+3$ ta đến $3+1+1+1$, rồi đến sáu đống 1. Việc này cũng phải dừng: mỗi lần chia là thêm hai đống, mà sáu viên bi thì không thể nằm trong nhiều hơn sáu đống. Khi không còn đống nào chia ba được nữa, ta đang ở trong danh sách của Oliver.

| Cách của Oliver | Gom lại | Cách của Alice | Chia ra |
|---|---|---|---|
| $5+1$ | không phải làm gì | $5+1$ | không phải làm gì |
| $4+2$ | không phải làm gì | $4+2$ | không phải làm gì |
| $4+1+1$ | không phải làm gì | $4+1+1$ | không phải làm gì |
| $2+2+2$ | ba đống 2 thành đống 6 | $6$ | đống 6 thành ba đống 2 |
| $2+2+1+1$ | không phải làm gì | $2+2+1+1$ | không phải làm gì |
| $2+1+1+1+1$ | ba đống 1 thành đống 3 | $3+2+1$ | đống 3 thành ba đống 1 |
| $1+1+1+1+1+1$ | hai lần ba đống 1 thành đống 3 | $3+3$ | mỗi đống 3 thành ba đống 1 |

![Hình 4. Cả bảy cặp. Sang phải là gom ba đống bằng nhau thành một, sang trái là chia một đống thành ba. Bốn cách là bạn của chính mình.](figs/04-vi.svg)

Cả bảy cách đều về đến nhà. Với sáu viên bi, thế là chứng minh xong, và lần này các đường nối sinh ra từ chính những đống bi. Với bảy viên, không ai cần viết danh sách trước nữa.

## Ai được gom trước?

Khi nhiều bi hơn thì có một điều đáng ngờ. Hãy xếp $2+2+2+1+1+1$. Lúc này có ba đống 2, lại có cả ba đống 1. Alice với tay lấy mấy đống 2, Oliver thì với lấy mấy đống 1. Nếu kết quả tùy vào việc ai nhanh tay hơn thì một cách sẽ có hai bạn, và cả việc ghép cặp chẳng còn giá trị gì.

![Hình 5. Chín viên bi. Dù gom các đống 2 trước hay các đống 1 trước, cả hai đường đều đến 6 + 3.](figs/05-vi.svg)

Ở đây cả hai cùng đến một chỗ. Muốn thấy lúc nào cũng vậy, ta hãy xem một đống có thể biến thành những gì. Đống 1 có thể vào một đống 3, đống 3 vào đống 9, rồi đến 27. Đống 2 có thể vào đống 6, rồi đến 18. Những cỡ ấy làm thành một **họ**, và cỡ nhỏ nhất trong họ thì không chia đều cho ba được.

| Đống nhỏ nhất của họ | Các đống khác trong họ |
|---:|---|
| 1 | 3, 9, 27, cứ thế, đống sau gấp ba đống trước |
| 2 | 6, 18, 54, cứ thế |
| 4 | 12, 36, 108, cứ thế |
| 5 | 15, 45, 135, cứ thế |

Ba đống bằng nhau thì cùng một họ, và đống mới cũng thuộc họ ấy. Vì vậy các họ không bao giờ lẫn vào nhau, và số bi của mỗi họ giữ nguyên từ đầu đến cuối.

Giả sử họ của đống 1 có 14 viên bi. Lúc máy dừng, không cỡ nào được có mặt ba lần. Khi ấy có mấy đống 1? Số bi trong các đống khác của họ, tức là đống 3, 9, 27, thì chia hết cho ba, mà đống 1 thì có nhiều nhất hai. Vậy số đống 1 phải là phần dư khi chia 14 cho 3, tức là 2.

![Hình 6. Mười bốn viên bi của họ đống 1. Phải còn lại hai đống 1, vì có nhiều nhất hai đống như thế. Trong bốn nhóm ba viên, một nhóm ở lại làm đống 3, ba nhóm kia thành đống 9.](figs/06-vi.svg)

Còn 12 viên, làm thành bốn nhóm ba viên. Mỗi đống 9 dùng hết ba nhóm, mà đống 3 thì có nhiều nhất hai. Vậy số đống 3 là phần dư khi chia 4 cho 3, tức là 1. Phần còn lại là một đống 9. Vậy kết quả là $9+3+1+1$, không có kết quả nào khác. Với số bi nào cũng làm được từng bước như thế, còn trong họ của đống 2 thì ta đếm theo đôi, cứ hai viên là một. **Ở mỗi bước, không có gì để chọn cả.** Vậy kết quả không phụ thuộc vào việc ai gom trước.

Điều này cũng cho thấy cả hai chuyến đi và về đều về đúng nhà, với mọi số bi. Bắt đầu từ một cách của Oliver, gom lại, rồi chia ra. Mỗi họ vẫn có số bi như cũ, và bi lại nằm trong những đống nhỏ nhất của họ, như lúc đầu. Bắt đầu từ một cách của Alice, chia ra, rồi gom lại. Mỗi họ vẫn có số bi như cũ, mà chỉ có một kết quả không có ba đống bằng nhau. Vậy đó chính là cách ban đầu. Hai danh sách luôn dài bằng nhau.

| Số viên bi | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|
| Số cách của Oliver | 5 | 7 | 9 | 13 | 16 | 22 |
| Số cách của Alice | 5 | 7 | 9 | 13 | 16 | 22 |

Những số này đếm từ các danh sách viết ra đầy đủ. Cái máy không cho ta biết số 22. Nó chỉ cho biết số 22 ấy phải có mặt hai lần.

## Một cái máy cần có gì

Bạn hãy nghĩ đến một cái máy như vậy khi hai danh sách có luật khác hẳn nhau mà cứ dài bằng nhau hết lần này đến lần khác. Truyện 7.5 của tập D1, "Chỉ đồng số lẻ, hay không đồng nào lặp", đã có một trường hợp như thế: có bao nhiêu cách trả tiền chỉ dùng các đồng có mệnh giá lẻ thì có bấy nhiêu cách trả dùng các đồng có mệnh giá đôi một khác nhau. Ở đó người ta gom hai đồng bằng nhau, thay vì ba.

Nhưng "hết lần này đến lần khác" mới chỉ là dấu hiệu. Giả sử Oliver lười và chỉ nói: không được có đống 3, không được có đống 6. Cho đến tám viên bi, luật này giống hệt luật thật của cậu, và hai danh sách bằng nhau liền tám lần. Đến chín viên thì đống 9 lọt qua. Khi ấy cậu có 17 cách, còn Alice có 16.

Cũng không phải máy nào cũng có lối về. Ta thử gom **hai** đống bằng nhau thành một, chừng nào còn hai đống bằng nhau, và bắt đầu từ bảy cách của Oliver.

![Hình 7. Cái máy gom hai đống bằng nhau. Sáu trong bảy cách kết thúc ở 4 + 2, và từ đó không ai biết chúng đã đến từ đâu.](figs/07-vi.svg)

Máy này chạy cũng êm, và lần nào cũng dừng. Nhưng bây giờ 1, 2 và 4 thuộc cùng một họ, mà danh sách của Oliver không chỉ dùng những đống nhỏ nhất của họ ấy. Vì thế lối về bị mất. Ta chỉ còn nói được rằng số kết quả **không vượt quá** số cách ban đầu: ở đây là 2 kết quả từ 7 cách.

## Con đường đã đi

![Hình 8. Chuyến đi và về của truyện này, cùng ba điều làm chỗ dựa.](figs/08-vi.svg)

::: {.verse}
**Ai gom trước?**

| Hai trước hay một trước,
| Cuối cùng vẫn thế thôi,
| Vì họ nào họ nấy,
| Chẳng lẫn lộn bao đời.
|
| Còn gom từng hai đống,
| Sáu cách dồn một nơi.
| Hỏi xưa từ đâu đến,
| Bốn cộng hai cạn lời.
:::

Cô lau gương uống xong trà và thu đĩa về. Có hai cặp đôi đứng thành hàng trước tấm gương lớn nhất để ngắm mình. Rồi họ đổi chỗ và ngắm lại, định bụng sẽ thử cho hết mọi thứ tự. Số lần có một cặp đứng sát bên nhau nhiều hơn, hay số lần không có cặp nào nhiều hơn? Lần này chỉ có một bước đi một chiều, không có cái máy nào đưa được tất cả về nhà. Ghép được một nửa thì có ích gì không?

## Bí mật toán học

> **Phân hoạch.** Một **phân hoạch** của số nguyên dương $n$ là một cách viết $n$ thành tổng các số nguyên dương, gọi là các **phần**. Thứ tự các phần không quan trọng.
>
> **Định lý Glaisher.** Cho $k\ge2$. Số phân hoạch của $n$ mà không phần nào chia hết cho $k$ bằng số phân hoạch của $n$ mà không phần nào có mặt từ $k$ lần trở lên.

Cách đọc: một phân hoạch là một cách chia $n$ viên bi thành đống, và các phần là cỡ của các đống. Trong truyện này $n=6$ và $k=3$. Với số $k$ khác, máy gom $k$ đống bằng nhau thành một, và họ của cỡ $p$ gồm $p$, $pk$, $pk^2$, cứ thế, với $p$ không chia hết cho $k$. Nếu một họ có số bi bằng $m$ lần $p$, ta viết $m$ bằng các chữ số trong hệ cơ số $k$:

$$m=d_0+d_1k+d_2k^2+\cdots,\quad 0\le d_j<k$$

Ở đây $d_j$ là số đống cỡ $pk^j$ lúc máy dừng. Với $14$ và $k=3$ thì $14=2+1\cdot3+1\cdot9$. Mỗi số chỉ có một cách viết như thế, và đó là lý do không ai chọn được kết quả.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nối theo thứ tự danh sách | Viên bi thứ bảy | Thấy rằng cách nối ấy dùng sự bằng nhau chứ không giải thích |
| Cái máy | Ba chiếc đĩa dồn thành một | Tìm ra bạn chỉ từ những đống bi |
| Lối về | Đống 6 chia thành ba đống 2 | Chứng tỏ hai danh sách dài bằng nhau |
| Các họ | 1, 3, 9 và 2, 6, 18 | Chứng tỏ gom theo thứ tự nào cũng được |
| Không có lối về | Sáu cách kết thúc ở $4+2$ | Biết rằng chỉ còn lại "nhiều nhất" |

## Thử nghĩ xem

1. Máy đưa $4+4+4+1+1+1+1$ đến đâu?
2. Alice có $9+6+1$. Bạn của cách này trong danh sách của Oliver là cách nào?
3. Một người không cho phép đống nào mà hai người chia đều được, một người khác không cho phép hai đống bằng nhau. Hãy viết cả hai danh sách cho sáu viên bi. Mỗi bên có bao nhiêu cách?

::: {.answers}
**Lời giải.** 1. Ba đống 4 thành đống 12, và ba trong bốn đống 1 thành đống 3. Kết quả là $12+3+1$. 2. Đống 9 thành ba đống 3, rồi thành chín đống 1. Đống 6 thành ba đống 2. Cùng với đống 1 có sẵn, ta được $2+2+2$ và mười đống 1. 3. Mỗi bên bốn cách. Bên thứ nhất có $5+1$, $3+3$, $3+1+1+1$ và sáu đống 1. Bên thứ hai có $6$, $5+1$, $4+2$ và $3+2+1$. Theo thứ tự của bên thứ nhất, các cặp là $5+1$ và $5+1$, $3+3$ và $6$, $3+1+1+1$ và $3+2+1$, sáu đống 1 và $4+2$.
:::

## Ghi chú lịch sử

**Một người sưu tầm.** Định lý trên mang tên James Whitbread Lee Glaisher, người đã viết hơn 400 bài báo về toán học, thiên văn và lịch sử hai ngành ấy. Ông còn sưu tầm đồ gốm cổ, lúc đầu là gốm Delft, về sau là gốm Anh. Forsyth, người viết về cuộc đời ông, kể rằng đồ gốm chất đầy các phòng của ông, kể cả phòng ngủ, rồi đầy thêm mấy căn phòng ở đầu cầu thang, rồi đầy nốt một chỗ giống như nhà kho mà ông thuê.

*Nguồn: J. J. O'Connor và E. F. Robertson, "James Whitbread Lee Glaisher", MacTutor, Đại học St Andrews.*

**Hai cách ghép cho cùng hai danh sách.** Với các phần lẻ và các phần khác nhau, có hai cách ghép cặp nổi tiếng. Một cách là của Glaisher, chính là cái máy của chúng ta với $k=2$. Cách kia là của James Joseph Sylvester, và nó làm việc với hình vẽ các đống. Hai cách ghép ra những cặp khác hẳn nhau. Sylvester nhận xét rằng phép ghép như thế là thứ trí óc tạo ra, hơn là tính chất có sẵn trong những thứ được ghép.

*Nguồn: I. Pak, "Partition Bijections, a Survey", phần ghi chú ở cuối, có trích lời Sylvester.*
