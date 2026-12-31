---
title: Không ai ra về tay không
form: 2
quote: "Chẳng ai viết cho tôi cả, và lần nào tôi cũng trả lời ngay."
by: "Giáo sư Abel"
---

Giáo sư Abel mang theo kính đọc sách, vì nghe nói tối nay sẽ có thư. Xưa nay chẳng ai viết cho ông bao giờ. Ông còn thay cả cổ áo mới.

Trên bàn có bảy lá thư. Trận bão đã cuốn mất địa chỉ, và chẳng ai còn tìm ra được chủ của chúng. Quy định của bưu điện ghi rằng lá thư nào cũng phải được trao cho một người. Trao cho ai thì quy định không nói. Cô hàng xóm tối qua thèm có một lá thư thì lại không đến được, vì trong đám khách có người đã mời cô ăn tối. Thế là bác phân thư ca đêm mời ba người khác cũng chẳng bao giờ có thư: Alice, Oliver và giáo sư.

Bác bày ra ba cái khay, mỗi người một cái, và để cho công bằng, bác lấy một con xúc xắc trong hộp đồ thất lạc. Ra mặt một, hai thì thư về tay Alice, ba, bốn thì về tay Oliver, năm, sáu thì về tay giáo sư. Bác gieo cho từng lá, mỗi lá một lần. Gieo xong, Alice có bốn lá, Oliver có ba. Trong khay thứ ba là Euclid, chú mèo vừa phát hiện ra cái khay này vừa khít với mình.

![Hình 1. Bảy lá thư cho ba cái khay. Khay thứ ba chẳng hề trống, nhưng trong đó không có lá thư nào.](figs/01-vi.svg)

Giáo sư bảo không sao, không sao cả, rồi tháo kính ra, rồi lại đeo vào. Nhìn cảnh ấy, ai mà không nao lòng. "Chuyện này có hay xảy ra không ạ?" Oliver hỏi. Bạn nghĩ sao? Nếu bác phân thư chia bảy lá thư kiểu này trong một trăm buổi tối, thì sẽ có chừng bao nhiêu buổi có người ra về tay không?

## Thế nào là một cách chia

Ta đếm các cách chia thư. Bảy lá thư khác nhau, lá thì màu xanh, lá thì thơm mùi oải hương, và ba người cũng khác nhau. Một **cách chia** cho biết từng lá thư về tay ai. Lá nào được trao trước, lá nào trao sau thì không tính, và thư nằm trong khay ra sao cũng mặc.

Một quy tắc đưa mỗi lá thư đến đúng một người được các nhà toán học gọi là một **hàm** (còn gọi là **ánh xạ**) từ các lá thư đến những người nhận. Nếu ai cũng nhận được ít nhất một lá, hàm ấy gọi là một **toàn ánh**. Ta viết $\operatorname{Sur}(7,3)$ cho số toàn ánh từ bảy lá thư đến ba người. Đó là con số ta đang tìm.

Đếm tất cả các cách chia thì dễ. Lá đầu tiên có $3$ nơi để đến, lá thứ hai cũng $3$, cứ thế mãi, nên có $3^7=2187$ cách. Con xúc xắc không thiên vị khay nào, cũng chẳng nhớ lần trước mình ra mặt gì. Vậy cả $2187$ cách có khả năng như nhau, và tỉ lệ các cách có người tay không sẽ trả lời câu hỏi của Oliver.

## Mỗi người một lá đã, còn lại tính sau

Oliver biết ngay phải làm thế nào để không ai bị bỏ quên. Trước hết mỗi người nhận một lá, rồi những lá còn lại muốn rơi vào đâu thì rơi. Đó là một cách phát thư rất hay. Nhưng đem ra đếm thì có ổn không?

Ta thử với bốn lá thư. Alice nhận một trong $4$ lá, Oliver một trong $3$ lá còn lại, giáo sư một trong $2$ lá. Lá cuối cùng về tay ai trong $3$ người cũng được. Vậy có $4\cdot3\cdot2\cdot3=72$ cách.

Nhưng hãy nhìn các khay khi mọi việc đã xong. Giáo sư có lá $1$ và lá $2$. Có thể lá $1$ đến trước, còn lá $2$ là lá thừa đến sau. Cũng có thể ngược lại. Khi thư đã nằm yên, chẳng ai còn thấy được lá nào đến trước. Đây chỉ là một cách chia, vậy mà Oliver đã đếm hai lần.

![Hình 2. Hai câu chuyện, mà thư trong các khay thì y như nhau. Lá viền đứt là lá đến sau cùng.](figs/02-vi.svg)

Với bốn lá thư, cách chia nào cũng gặp chuyện ấy, vì luôn có đúng một người được hai lá. Vậy Oliver chỉ việc chia đôi, và $36$ là đúng. Cậu mừng lắm, đề nghị từ nay cứ thế mà chia đôi. Với năm lá thư, cậu được $5\cdot4\cdot3\cdot9=540$, một nửa là $270$. Sự thật thì khác:

| Số thư trong các khay | Số cách | Oliver đếm mỗi cách | Số của Oliver |
|---|---:|---:|---:|
| ba, một, một | 60 | 3 lần | 180 |
| hai, hai, một | 90 | $2\cdot2=4$ lần | 360 |
| cộng lại | 150 | | 540 |

Trong khay có ba lá, lá nào cũng có thể là lá đến đầu tiên. Còn hai khay hai lá thì mỗi khay có hai khả năng. Vậy có cách được đếm ba lần, có cách được đếm bốn lần, và không phép chia nào sửa được cả hai cùng lúc. Với bảy lá thư, Oliver được $7\cdot6\cdot5\cdot81=17\,010$. Nhiều thật, trong khi tất cả chỉ có $2187$ cách.

## Khay trống là một lỗi

Đồ nghề thì ta có sẵn rồi. Ở mục 5.2, ta đã đếm những thứ không có lỗi nào bằng cách lần lượt bớt đi rồi trả lại. Lần này, mỗi thứ là một cách chia thư, còn lỗi là một cái khay trống. Có ba lỗi có thể xảy ra, mỗi người một lỗi.

Ta lại bắt đầu với bốn lá thư và $3^4=81$ cách. Nếu khay của Alice bỏ trống, mỗi lá chỉ còn $2$ nơi để đến, nên có $2^4=16$ cách như thế. Trong số đó có những cách mà một khay khác cũng trống, và ta cứ để yên vậy. Với Oliver và với giáo sư cũng thế. Nếu hai khay chọn trước cùng trống, mọi lá thư dồn vào khay thứ ba, chỉ có $1$ cách, và có ba cặp khay. Cả ba khay cùng trống thì không thể, vì thư phải về tay ai đó. Vậy

$$81-3\cdot16+3\cdot1=81-48+3=36$$

Có thể kiểm tra bằng đường khác. Có một người được hai lá, và có $3$ kiểu chọn người ấy. Có $6$ kiểu chọn hai lá cho người ấy, rồi hai người kia chia nhau hai lá còn lại theo $2$ cách. Tất cả là $3\cdot6\cdot2=36$.

![Hình 3. Tất cả 81 cách chia bốn lá thư cho ba người. Bốn dấu trong một ô cho biết ai được các lá 1, 2, 3, 4. Ở 36 ô màu xanh, không ai bị bỏ quên.](figs/03-vi.svg)

Bảy lá thư cũng chẳng khó hơn. Nếu một khay chọn trước bỏ trống thì có $2^7=128$ cách:

$$\operatorname{Sur}(7,3)=3^7-3\cdot2^7+3\cdot1^7=2187-384+3=1806$$

Tổng quát, giả sử có $n$ lá thư và $k$ người, ít nhất là một lá và một người. Ta chọn $j$ người có khay bỏ trống. Số kiểu chọn là $\binom kj$ của Chương 3, ở mục 5.3 ta đã viết là $\frac{k!}{j!\,(k-j)!}$. Thư về tay $k-j$ người còn lại theo $(k-j)^n$ cách. Quy tắc của mục 5.2 cho

$$\operatorname{Sur}(n,k)=k^n-\binom k1(k-1)^n+\binom k2(k-2)^n-\cdots$$

và cứ thế cho đến khi cả $k$ khay cùng trống, mà trường hợp ấy thì có $0$ cách.

## Mười bảy buổi tối trong một trăm

Giờ thì đến câu hỏi của Oliver. Trong $2187$ cách, có $2187-1806=381$ cách khiến ai đó không có thư. Tỉ lệ ấy khoảng $0{,}174$. Cứ một trăm buổi tối thì chừng $17$ buổi có người ra về tay không, tức là trung bình cứ sáu buổi lại có hơn một buổi như thế.

Còn hỏi người tay không ấy có phải giáo sư không thì lại là câu hỏi khác. Số cách mà khay của ông bỏ trống chính là $2^7=128$ cách ở trên, và $128/2187\approx0{,}059$. Vậy cứ một trăm buổi thì ông tay không chừng $6$ buổi, Alice và Oliver cũng thế. Ba lần $128$ là $384$ chứ không phải $381$, vì $3$ cách có hai khay trống khi ấy bị đếm hai lần.

![Hình 4. Cả 2187 cách chia. Trong 378 cách có đúng một khay trống, trong 3 cách có hai khay trống.](figs/04-vi.svg)

| Số thư cho ba người | Tất cả các cách | Không ai tay không | Tỉ lệ |
|---:|---:|---:|---:|
| 3 | 27 | 6 | 0,22 |
| 4 | 81 | 36 | 0,44 |
| 5 | 243 | 150 | 0,62 |
| 6 | 729 | 540 | 0,74 |
| 7 | 2187 | 1806 | 0,83 |

![Hình 5. Tỉ lệ những cách mà không ai tay không. Tỉ lệ này tăng chậm và không bao giờ đến được 1, vì lúc nào cũng có những cách để một khay trống.](figs/05-vi.svg)

Khi thư quá ít, công thức vẫn đúng. Với hai lá thư và ba người, kết quả là $9-12+3=0$, và đúng thế, hai lá thư thì không làm vui lòng được ba người. Với ba lá thư, kết quả là $27-24+3=6$, tức là $3!$, vì khi ấy mỗi người được đúng một lá, và chỉ còn chuyện ai được lá nào.

::: {.verse}
**Khay của giáo sư**

| Khay này nằm bốn lá,
| Khay kia xếp ba tờ.
| Khay thứ ba ngó kỹ:
| Một chú mèo đang mơ.
|
| Giáo sư cầm khay lắc,
| Mong có lá rơi ra.
| Mèo rơi ra, ngơ ngác,
| Nhìn ông, rồi bỏ qua.
|
| "Tôi quen rồi," ông nói,
| "Chẳng sao, có gì đâu.
| Thư người ta chưa tới,
| Tôi đáp trước vài câu."
:::

## Ba bưu kiện không tên

Bác phân thư gom thư lại rồi gieo xúc xắc thêm một lượt từ đầu. Lần này ai cũng có phần. Giáo sư được một lá. Thư giục ông trả một cuốn sách thư viện mượn đã mười một năm. Sách ấy không phải ông mượn, nhưng ông đọc lá thư ba lần, và khen văn viết hay tuyệt.

Muốn giữ lại một lá thư như thế thì phải có con dấu của bưu điện trung tâm. Vậy là bảy lá thư lên đường đi đóng dấu rồi lại về, trong ba bưu kiện màu xám, không bưu kiện nào rỗng, và cả ba trông giống hệt nhau. Trên bưu kiện không đề tên. Có bao nhiêu cách gói bảy lá thư như thế?

Hãy lấy một cách gói bất kỳ. Đồ bên trong ba bưu kiện khác nhau, nên ba cái tên đề lên đó được $3!=6$ kiểu. Mỗi kiểu cho ta một cách chia thư, như ở Hình 6. Ngược lại, cách chia nào trong $1806$ cách của ta cũng chỉ đến từ một cách gói. Vậy có $1806/6=301$ cách gói. Với bốn lá thư thì có $36/6=6$ cách, và số này thì vẽ ra được. Số cách gói $n$ thứ vào $k$ bưu kiện như vậy gọi là **số Stirling loại hai**, viết là $S(n,k)$. Do đó

$$\operatorname{Sur}(n,k)=k!\cdot S(n,k)$$

![Hình 6. Sáu cách gói bốn lá thư vào ba bưu kiện. Đề tên lên bưu kiện thì mỗi cách gói thành sáu cách chia.](figs/06-vi.svg)

Điều kiện không bưu kiện nào rỗng là quan trọng. Nếu cả bảy lá nằm trong một bưu kiện thì hai bưu kiện kia rỗng, và không ai phân biệt được hai cái ấy. Khi đó ba cái tên chỉ đề được theo $3$ kiểu khác nhau, không phải $6$. Vì thế $2187$, là số tất cả các cách chia, không chia hết cho $6$.

Giáo sư không đợi gói xong. Ông về nhà viết ngay thư trả lời, dài bốn trang, bàn về các thư viện. Ông không biết phải gửi cho ai, nên để trống phong bì rồi bỏ vào thùng thư gần nhất. Tối hôm sau, trên giá có lá thư thứ tám không địa chỉ.

## Con đường đã đi

![Hình 7. Từ ba cái khay đến ba bưu kiện.](figs/07-vi.svg)

Tối hôm ấy con xúc xắc bị gieo mười bốn lần, và đây là điều xúc xắc muốn nói:

::: {.verse}
**Lời con xúc xắc**

| Thư nào cũng có ba nơi,
| Hơn hai nghìn cách thư rơi vào khay.
| Chọn khay, để trống khay này,
| Cách nào khay ấy trắng tay, gạch dần.
| Ba khay ba lượt xoay vần,
| Thư dồn một chỗ, hai lần gạch đi.
| Trả về ba cách, nhớ ghi:
| Khay nào cũng có thư thì giữ nguyên.
:::

Bác phân thư đã ngán những lá thư vô chủ lắm rồi. Bác quyết định từ nay lá nào cũng phải dán một nhãn ghi số, chẳng hạn "lá thứ 90 trong số 360 lá". Oliver nhận viết nhãn, mà mực thì chẳng còn bao nhiêu. Cậu nghĩ, lá thứ $90$ trong $360$ thì cũng như $1$ trong $4$ mà thôi. Những nhãn nào viết gọn lại được như thế, và bao nhiêu nhãn thì không?

## Bí mật toán học

> **Hàm** (còn gọi là ánh xạ) từ các lá thư đến những người nhận đưa mỗi lá thư đến đúng một người. **Toàn ánh** là hàm không bỏ quên ai. Số toàn ánh từ $n$ thứ đến $k$ thứ được viết là $\operatorname{Sur}(n,k)$.
>
> **Công thức:** với $n\ge1$ và $k\ge1$, $\operatorname{Sur}(n,k)=\displaystyle\sum_{j=0}^{k}(-1)^j\binom kj(k-j)^n$.
>
> **Thiếu thư, vừa đủ thư:** $\operatorname{Sur}(n,k)=0$ nếu $n<k$, và $\operatorname{Sur}(n,n)=n!$.
>
> **Khi không có tên:** gọi $S(n,k)$ là số cách gói $n$ thứ khác nhau vào $k$ bưu kiện trông giống hệt nhau, không bưu kiện nào rỗng. Khi đó $\operatorname{Sur}(n,k)=k!\cdot S(n,k)$.

Cách đọc các ký hiệu: $\binom kj$ là số cách chọn $j$ người trong $k$ người, còn $(k-j)^n$ là số cách chia $n$ lá thư cho những người còn lại. Dấu $\sum$ với $j=0$ ở dưới và $k$ ở trên bảo ta thay $j$ bằng $0$, $1$, cứ thế cho đến $k$, rồi cộng tất cả. Thừa số $(-1)^j$ làm cho dấu đổi luân phiên, bắt đầu bằng dấu cộng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Toàn ánh | Khay nào cũng có thư | Nói chính xác thế nào là "không ai bị bỏ quên" |
| Khay trống là một lỗi | Còn hai nơi để đến thay vì ba | Dùng được quy tắc của mục 5.2 |
| Mỗi người một lá đã | Hai câu chuyện, các khay y như nhau | Nhận ra chỗ đếm lặp |
| $\operatorname{Sur}(7,3)=1806$ | 17 buổi tối trong một trăm | Biết mấy khi có người ra về tay không |
| Chia cho $k!$ | Bưu kiện xám không đề tên | Đi từ người nhận sang bưu kiện |

## Thử nghĩ xem

1. Năm lá thư chia cho hai người, không ai phải về tay không. Có bao nhiêu cách? Và có bao nhiêu cách gói năm lá thư ấy vào hai bưu kiện không đề tên, không bưu kiện nào rỗng?
2. Bốn lá thư và bốn người. Hãy viết tổng với $4^4$, $3^4$, $2^4$ và $1^4$. Kết quả phải là số nào, vì sao?
3. Oliver đề nghị: "Cứ gieo đi, có ai tay không thì gieo lại từ đầu." Khi ấy $1806$ cách chia không bỏ quên ai có còn khả năng như nhau không?

::: {.answers}
**Lời giải.** 1. Có tất cả $2^5=32$ cách, trong đó có hai cách mà một người ôm hết. Vậy có $32-2=30$ cách chia, và nếu không đề tên thì có $30/2=15$ cách gói. 2. $256-4\cdot81+6\cdot16-4\cdot1=256-324+96-4=24$. Kết quả phải là $4!=24$, vì bốn lá thư cho bốn người thì mỗi người được đúng một lá. 3. Còn. Trong mỗi lượt gieo, các cách ấy có khả năng như nhau, còn lượt nào hỏng thì quên hẳn đi. Vậy không cách nào trong $1806$ cách được ưu ái hơn. Có điều, có thể phải gieo lại mấy lượt mới xong.
:::

## Ghi chú lịch sử

**Hơn ba cân kim cương.** Tháng 12 năm 1877, tàu hơi nước European chìm ngoài khơi đảo Ushant. Người ta vớt được thư từ, nhưng tất cả đã ngấm nước biển. Trong một túi thư từ Cape Town, những người phân thư ở London thấy các gói kim cương đã trôi mất địa chỉ, và dưới đáy, lẫn trong bột giấy nát, là chừng bảy pound kim cương rời, tức hơn ba ki-lô-gam. Các gói còn nguyên thì tìm được chủ. Những viên rời thì không phân biệt được nữa, nên người ta bán chung với giá 19 000 bảng rồi chia tiền cho những người có phần. James Wilson Hyde kể rằng không một ai trong số họ phàn nàn.

*Nguồn: J. W. Hyde, "The Royal Mail: Its Curiosities and Romance", Chương VI, Project Gutenberg.*

**Từ mới, liệu có ai dùng?** Tên tiếng Pháp và tiếng Anh của toàn ánh là "surjection". Từ này xuất hiện cùng với "injection" (đơn ánh) và "bijection" (song ánh) trong bộ sách của Nicolas Bourbaki, ở một tập in năm 1954. Năm 1959, một người điểm sách là R. O. Gandy viết rằng toán học rất cần những từ tốt cho các khái niệm này, và hỏi rồi đây người ta có chịu dùng ba từ ấy không. Người ta đã dùng, kể cả trong tiếng Anh, tuy tiếng Anh vẫn giữ cả từ ngắn "onto". Trong tiếng Việt, "toàn" nghĩa là trọn vẹn: toàn bộ người nhận đều có phần.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (I)", MacTutor.*
