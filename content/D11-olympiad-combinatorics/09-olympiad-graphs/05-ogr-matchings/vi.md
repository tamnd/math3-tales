---
title: Lá bài không ai lật
form: 2
quote: "Nằm êm, lại ấm bụng. Nó tên gì thì nó không nói, tôi cũng chẳng hỏi."
by: "Euclid, nằm trên lá bài thứ ba"
---

Chiếc khăn quàng là để che bộ ria. Magnus kẹp được hai người dưới một cánh tay, nhưng có điều gì bí mật là ria mép anh nhúc nhích ngay, mà giáo sư Abel không cho phép mách nhau bằng đường ấy. Cho nên Magnus ngồi bên mép võ đài, quấn khăn kín đến tận mắt. Trước mặt anh là tám lá bài, từ lá át, tính là 1, đến lá 8.

Tối ấy anh và Alice đã hứa diễn một trò không lời. Trò chơi như sau:

- Một người rút ba trong tám lá bài rồi đưa cho Magnus. Alice đợi ngoài cầu tàu.
- Magnus úp một trong ba lá xuống bàn. Hai lá kia anh đặt ngửa bên cạnh, cạnh nhau. Trong hai lá ngửa, lá nằm sát lá úp ta gọi là lá *bên trái*.
- Alice bước vào, nhìn hai lá ngửa và nói tên lá thứ ba.

Hai người được bàn trước một kế hoạch. Nhưng lúc diễn không ai nói, không lá nào đặt lệch, và lá úp luôn nằm đúng một chỗ. Có kế hoạch nào không bao giờ sai không?

![Hình 1. Ba lá bài đã được rút. Magnus giấu một lá, và Alice thấy lá 5 với lá 2.](figs/01-vi.svg)

Muốn thử, bạn cần tám lá bài và một người nữa. Hai người cứ bàn nhau một cách, thay phiên làm Magnus và Alice, xem được đến đâu.

## Hai thứ tự cho sáu lá bài

Bài chưa xáo xong Oliver đã có câu trả lời. Alice thấy hai lá, vậy còn sáu lá cô không thấy. Với hai lá ngửa, Magnus chỉ nói được một trong hai điều: lá nhỏ nằm bên trái, hoặc lá lớn nằm bên trái. Hai lời nhắn cho sáu lá bài thì không đủ. Cậu cược chậu bát rằng không có kế hoạch nào cả.

Lấy thử kế hoạch mà phần đông nghĩ ra đầu tiên: Magnus luôn giấu lá lớn nhất. Alice thấy lá 1 và lá 2. Lá thứ ba có thể là 3, 4, 5, 6, 7 hoặc 8, và thứ tự của hai lá không phân biệt được sáu trường hợp. Với kế hoạch này thì Oliver nói đúng.

Nhưng cậu đã đếm như thể lá phải giấu được định sẵn từ trước. Có ai bắt Magnus phải giấu lá nào đâu. Nếu nhận được 1, 2 và 7, anh cũng có thể giấu lá 1 hay lá 2, và khi ấy Alice thấy những lá khác. Anh có ba cách chọn lá để giấu, và hai thứ tự cho hai lá còn lại. Như vậy có $3\cdot2=6$ cách bày ra bàn, nghĩa là chính việc chọn lá để giấu cũng là một lời nhắn. Đây chưa phải là một kế hoạch. Nhưng lập luận cho rằng không có kế hoạch nào thì đã hỏng.

## Bộ ba và cặp có thứ tự

Nói cho cùng, kế hoạch là gì? Với mỗi bộ ba lá bài, nó cho biết Magnus phải bày ra cái gì: một *cặp có thứ tự*, tức là hai lá ngửa, một lá bên trái, một lá bên phải. Và hai bộ ba khác nhau không bao giờ được nhận cùng một cặp. Nếu không, hai lần ấy Alice thấy y như nhau, và phải có một lần cô nói sai. Chỉ cần thế là đủ. Khi mọi cặp đều khác nhau, Alice có thể tra trong một danh sách.

Thế là Alice lại vẽ cọc. Bên trái, mỗi cọc là một bộ ba. Bên phải, mỗi cọc là một cặp có thứ tự. Một bộ ba có dây nối với một cặp nếu từ bộ ba ấy bày ra được cặp đó. Chiếc khăn, cầu tàu và những hình trái tim trên lá bài đều đã bỏ đi.

![Hình 2. Bên trái là bộ ba 2, 5, 7. Bên phải là một mảnh của tấm lưới: bộ ba này với sáu cặp của nó, và sáu bộ ba có thể bày ra 5 rồi 2.](figs/02-vi.svg)

Câu hỏi bây giờ là: có thể cho mỗi bộ ba một bạn ở đầu kia của một sợi dây, sao cho không hai bộ ba nào chung một bạn không? Trong D1, Chương 12, việc này gọi là **ghép cặp**, và nếu không ai lẻ loi thì gọi là ghép cặp *hoàn hảo*.

Đếm cả hai bên. Rút ba lá lần lượt thì có $8\cdot7\cdot6=336$ cách. Mỗi bộ ba xuất hiện theo sáu thứ tự, vậy có 56 bộ ba. Còn cặp có thứ tự thì có 8 cách chọn lá bên trái, rồi 7 cách chọn lá bên phải, cũng được 56. Với những cỗ bài khác thì sao?

| Số lá bài | Bộ ba | Cặp có thứ tự | Còn thừa |
|:-:|:-:|:-:|---|
| 5 | 10 | 20 | 10 cặp |
| 6 | 20 | 30 | 10 cặp |
| 7 | 35 | 42 | 7 cặp |
| 8 | 56 | 56 | không thừa |
| 9 | 84 | 72 | 12 bộ ba |

Với chín lá bài, số bộ ba nhiều hơn số cặp, thế là hết hy vọng. Ai lập kế hoạch thì cũng có ít nhất mười hai bộ ba bị sai. Với tám lá bài, hai bên bằng nhau, và không được phí một cặp nào.

## Số dây bằng nhau

Hai bên bằng nhau thì chưa nói lên điều gì. Nếu hai đô vật chỉ đeo vừa cùng một chiếc đai thì trong tủ có thêm chiếc đai thứ hai cũng vô ích. Liệu có một nhóm bộ ba nào phải chia nhau quá ít cặp không?

Ta nhìn vào các sợi dây. Mỗi bộ ba có sáu sợi. Mỗi cặp có thứ tự cũng có sáu sợi, vì lá thứ ba có thể là bất kỳ lá nào trong sáu lá còn lại. Bây giờ lấy một nhóm bộ ba tùy ý, chẳng hạn mười bộ. Từ đó có 60 sợi dây đi sang bên phải. Mỗi cặp nhận nhiều nhất sáu sợi, nên chúng phải tới ít nhất mười cặp khác nhau. Cũng như thế, nhóm nào cũng với tới số cặp không ít hơn số bộ ba trong nhóm. Và như vậy là đủ. Định lý Hall trong D1, Chương 12 nói: nếu không nhóm bộ ba nào với tới số cặp ít hơn số bộ ba của nhóm thì mỗi bộ ba có được một bạn riêng.

![Hình 3. Mười bộ ba có 60 sợi dây, mỗi cặp nhận nhiều nhất 6 sợi. Vậy chúng với tới ít nhất mười cặp.](figs/03-vi.svg)

Vậy là có kế hoạch. Magnus vui được chừng một phút. Định lý bảo rằng có một danh sách tốt gồm 56 dòng. Nó không bảo trong danh sách viết gì, mà lại phải có người học thuộc. Mà Magnus cả đời chỉ thuộc một bài hát, lời còn lẫn lung tung.

## Một quy tắc giấu sau khăn quàng

Alice nghĩ xem mình cần biết những gì. Cô xếp sáu lá không nhìn thấy thành một hàng, từ nhỏ đến lớn, và đánh số chỗ từ 1 đến 6. Lá úp nằm ở một trong các chỗ ấy. Nếu cô biết nó ở một trong *hai* chỗ nào đó thì thứ tự của hai lá ngửa sẽ cho biết là chỗ nào.

Vậy việc chọn lá để giấu phải rút sáu chỗ xuống còn hai. Có ba cách chọn. Mà khi chia cho 3 thì có ba số dư. Magnus phải làm thế này:

| Tổng ba lá bài chia cho 3 dư | Anh giấu |
|:-:|---|
| 0 | lá nhỏ nhất |
| 1 | lá ở giữa |
| 2 | lá lớn nhất |

Lấy 2, 5 và 7. Tổng là 14, số dư là 2, nên anh giấu lá 7. Trong hàng sáu lá 1, 3, 4, 6, 7, 8, nó nằm ở chỗ thứ 5. Số chỗ kém số ghi trên lá bài hai đơn vị, vì hai lá nhỏ hơn, lá 2 và lá 5, không có trong hàng. Nếu anh giấu lá ở giữa thì chỉ thiếu một lá nhỏ hơn, còn giấu lá nhỏ nhất thì không thiếu lá nào. Vậy số chỗ luôn bằng số của lá úp trừ đi số dư.

Bây giờ đem số chỗ cộng với hai lá ngửa. Ta được tổng của cả ba lá trừ đi số dư, và số này chia hết cho 3:

$$5+(5+2)=14-2=12.$$

![Hình 4. Ba bộ ba với số dư 0, 1 và 2. Hai lá ngửa bị lấy khỏi hàng, và lá úp dồn về đầu hàng 0, 1 hoặc 2 chỗ.](figs/04-vi.svg)

Đó chính là điều Alice dùng được. Cô thấy 5 và 2, cộng lại là 7. Số chỗ cộng 7 phải chia hết cho 3. Trong các chỗ từ 1 đến 6 chỉ có chỗ 2 và chỗ 5, vì $2+7=9$ và $5+7=12$. Lúc nào cũng có đúng hai chỗ như vậy, cách nhau ba. Phần còn lại do thứ tự quyết định: lá nhỏ nằm bên trái thì lấy chỗ đứng trước, lá lớn nằm bên trái thì lấy chỗ đứng sau.

| Tổng hai lá ngửa chia cho 3 dư | Lá nhỏ bên trái | Lá lớn bên trái |
|:-:|:-:|:-:|
| 0 | chỗ 3 | chỗ 6 |
| 1 | chỗ 2 | chỗ 5 |
| 2 | chỗ 1 | chỗ 4 |

![Hình 5. Alice nghĩ thế nào. Chỉ có thể là chỗ 2 hoặc chỗ 5, lá lớn nằm bên trái, vậy là chỗ 5: lá 7.](figs/05-vi.svg)

::: {.verse}
**Quy tắc sau khăn quàng**

| Cộng ba lá lại, chia ba,
|     Dư không: lá nhỏ, thế là úp ngay.
| Còn dư một: lá giữa này,
|     Dư hai: lá lớn, nhanh tay úp mau.
|
| Còn hai lá ngửa nhìn nhau:
|     Lớn nằm bên trái, chỗ sau đúng rồi.
| Nhỏ nằm bên trái, bạn ơi,
|     Tìm lên chỗ trước là nơi nó nằm.
:::

Buổi tối, Oliver rút ba lá bài. Sau khăn quàng có người đang làm tính cộng. Magnus đặt xuống lá 5 rồi lá 2, và Alice từ cầu tàu bước vào. Cô nói đó là lá 7. Nhưng không ai lật lá bài lên được, vì Euclid đã nằm lên nó. Chẳng ai lại nhấc một chú mèo đang ngủ chỉ vì một phép chứng minh, nên mọi người ngồi đợi. Đến khi mùi súp bay vào, chú mới đứng dậy, và đó là lá 7. Oliver tự tay thử đủ cả 56 bộ ba, và không hai bộ nào bày ra cùng một cặp. Rồi cậu đi ra chậu bát.

## Mười hai buổi tập trong ba giờ

Ghép cặp đâu chỉ để làm ảo thuật. Phía trên chậu bát treo bảng ghi tên cho tuần sau, có bốn người dạy và bốn người học: Magnus, bác thợ bánh, bác làm vườn và ông thợ may, mỗi người dạy ba buổi cho ba học trò khác nhau, và học trò nào cũng học với ba người khác nhau. Tất cả là mười hai buổi, mỗi buổi một giờ, và không ai có mặt ở hai buổi cùng một lúc. Oliver nhẩm xem mình còn phải đứng đây bao nhiêu tối. Nếu đủ chỗ cho mọi người thì ba giờ có xong không?

Người dạy là cọc bên trái, người học là cọc bên phải, mỗi buổi tập là một sợi dây. Cọc nào cũng có ba sợi. Vậy, cũng như với các lá bài, mỗi người dạy đều có được một học trò riêng. Bốn buổi ấy là giờ thứ nhất. Bỏ bốn sợi dây đó đi, mỗi cọc còn hai sợi. Vẫn lý do ấy cho ta giờ thứ hai, và phần còn lại là giờ thứ ba.

![Hình 6. Bên trái là mười hai buổi tập vẽ thành dây. Bên phải vẫn các sợi dây ấy, chia vào ba giờ, và mỗi giờ ai cũng có đúng một bạn tập.](figs/06-vi.svg)

Lần nào cũng làm được như vậy khi mọi cọc có số dây bằng nhau: cứ lấy ra hết cách ghép cặp này đến cách ghép cặp khác, cho tới khi không còn sợi nào.

## Khi nào nên đi tìm bạn ghép

Ta nghĩ đến ghép cặp khi mỗi người ở một bên cần một người riêng ở bên kia, mà chỉ một số cặp là hợp nhau. Trước hết hãy đếm hai bên. Nếu thiếu bạn ghép thì không cách nào cứu được, như với chín lá bài. Sau đó đếm dây. Nếu cọc nào cũng có số dây bằng nhau thì làm được.

Nếu số dây khác nhau thì phép đếm này không cho biết gì. Có thể đủ ba học trò và ba người dạy, thế mà hai học trò lại chỉ chịu học với ông thợ may. Khi ấy phải xem từng nhóm một. Còn một việc định lý không làm: nó hứa là có kế hoạch, nhưng không đi tìm giúp ta một quy tắc dễ nhớ.

## Con đường đã đi

![Hình 7. Từ hai thứ tự đến quy tắc dùng số dư.](figs/07-vi.svg)

Lá 7 vẫn nằm trên bàn, dính đầy lông đen, bên cạnh có một tờ giấy:

::: {.verse}
**Lá bài thứ ba**

| Chú mèo nằm lên đó,
|     Cả gian đành ngồi chờ.
| Ai nỡ lay chú dậy
|     Khi chú còn đang mơ?
|
| Alice chẳng cần ngó,
|     Hai lá đã thưa lời.
| Có chọn, có thứ tự,
|     Cứ để chú nằm chơi.
:::

Lúc cất bài vào ngăn kéo, Magnus thấy trong đó có hai cuộn dây, một đỏ và một xanh. Trên tường treo một tấm bảng bần có sáu cái đinh. Trong D1, Chương 14, cứ hai trong sáu người khách thì quen nhau hoặc lạ nhau, và lúc nào cũng có ba người cùng một kiểu. Với đinh và dây, đó là một tam giác cùng màu. Oliver sẵn sàng cược vào tam giác ấy. Alice thì hỏi có phải chỉ có một không. Ít nhất là bao nhiêu?

## Bí mật toán học

> **Số cạnh bằng nhau:** cho một đồ thị có các đỉnh chia thành hai bên, và cạnh chỉ nối bên này với bên kia. Nếu mọi đỉnh có cùng bậc $d\ge1$ thì có một cách ghép cặp hoàn hảo.
>
> **Lý do:** $k$ đỉnh bất kỳ bên trái có $dk$ cạnh. Mỗi đỉnh bên phải nhận nhiều nhất $d$ cạnh trong số đó, nên có ít nhất $k$ đỉnh được với tới. Phần còn lại là định lý Hall.
>
> **Hết lần này đến lần khác:** có thể chia mọi cạnh của đồ thị ấy thành $d$ cách ghép cặp hoàn hảo.
>
> **Trò bài:** nếu hai lá ngửa là $x$ và $y$, còn lá úp nằm ở chỗ $p$ trong sáu lá kia, thì $p+x+y$ chia hết cho 3. Thứ tự của $x$ và $y$ cho biết đó là chỗ nào trong hai chỗ có thể.

Đồ thị có hai bên như thế gọi là đồ thị hai phía. Định lý Hall nói: mỗi đỉnh bên trái có được một bạn riêng khi và chỉ khi nhóm nào ở bên trái cũng với tới số đỉnh bên phải không ít hơn số đỉnh của nhóm.

## Sổ tay của Alice

| Ý | Hình để nhớ | Dùng để làm gì |
|---|---|---|
| Chọn lá nào để giấu cũng là lời nhắn | Ba lá bài, một lá úp xuống | Ba nhân hai là sáu |
| Bộ ba bên trái, cặp bên phải | Mỗi bên 56 cọc | Thấy được một kế hoạch là gì |
| Số dây bằng nhau | 60 sợi, mỗi cặp nhận nhiều nhất 6 | Biết có cách ghép mà không phải tìm |
| Lời hứa chưa phải quy tắc | Danh sách 56 dòng | Biết là còn việc phải làm |
| Chia cho 3 | Lá úp dồn về đầu hàng | Mang cả kế hoạch trong đầu |
| Lấy ra hết lần này đến lần khác | Ba giờ tập | Xếp lịch không có chỗ trống |

## Thử nghĩ xem

1. Bạn là Alice. Trên bàn, lá 4 nằm bên trái, lá 8 nằm bên phải. Lá úp là lá nào?
2. Lá 7 và lá 8 bị mất. Với các lá từ 1 đến 6, trò này còn diễn được không?
3. Giáo sư Abel cho thêm một dấu hiệu: lá úp được nằm bên trái, ở giữa hoặc bên phải hai lá ngửa, nhìn từ phía Alice. Bây giờ nhiều nhất bao nhiêu lá bài thì còn có kế hoạch?

::: {.answers}
**Lời giải.** 1. Tổng là 12, số dư bằng 0. Lá nhỏ nằm bên trái, vậy là chỗ thứ 3 trong hàng 1, 2, 3, 5, 6, 7. Lá úp là lá 3. Thử lại: $3+4+8=15$ dư 0, và 3 là lá nhỏ nhất. 2. Được. Mỗi bộ ba lấy từ sáu lá này cũng là một bộ ba lấy từ tám lá, mà với tám lá thì quy tắc lúc nào cũng đúng. 3. Mỗi cặp bây giờ bày được theo ba cách, nên có $3\cdot n(n-1)$ cách bày cho $\frac{n(n-1)(n-2)}6$ bộ ba. Như thế là đủ khi $n-2\le18$, tức là nhiều nhất 20 lá. Và với 20 lá thì có kế hoạch, vì mỗi bộ ba có 18 sợi dây, mỗi cách bày cũng có 18 sợi.
:::

## Ghi chú lịch sử

**Fitch và năm lá bài.** Trò này có một người họ hàng nổi tiếng, dùng cả cỗ bài 52 lá. Người ta rút năm lá, cho xem bốn lá theo một thứ tự nào đó, và người phụ nói tên lá thứ năm. Wallace Lee in trò ấy năm 1950 trong cuốn *Math Miracles* và ghi người nghĩ ra là William Fitch Cheney. Cheney sinh năm 1894 ở San Francisco và từng làm việc cho ngân hàng suốt tám năm. Năm 1927 ông nhận bằng tiến sĩ toán đầu tiên mà trường MIT từng cấp. Trên sân khấu ông lấy tên là nhà ảo thuật Fitch. Con trai ông kể rằng ông viết được một phương trình bằng cả hai tay cùng lúc, từ hai đầu viết vào giữa, và hai tay gặp nhau ở dấu bằng.

*Nguồn: M. Kleber, "The Best Card Trick", The Mathematical Intelligencer 24, số 1, 2002.*
