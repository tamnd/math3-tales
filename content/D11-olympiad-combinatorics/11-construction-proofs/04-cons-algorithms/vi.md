---
title: Những chiếc hộp đẻ ra xu
form: 2
quote: "Tôi bỏ một xu, được hai xu. Tôi bỏ thêm một xu nữa, chẳng được gì. Lỗi tại cái nút thứ hai."
by: "Trích mẩu giấy ghim cạnh mấy chiếc hộp"
---

Món nào không ai đặt làm thì nằm trên kệ cao của xưởng đúng một năm. Hết năm, bác Nolbren mở ra xem. Tối nay đến lượt một gói dài, và Alice, Oliver cùng giáo sư Abel tới xem cho biết. Trong gói là bốn chiếc hộp sắt bắt vít cạnh nhau trên một tấm ván.

Bốn hộp mang tên $A$, $B$, $C$, $D$, kể từ trái sang phải, và trong mỗi hộp có một đồng xu bằng đồng thau. Trên nắp có nút bấm. Hộp $A$ và hộp $B$ có một nút tròn và một nút vuông, hộp $C$ chỉ có nút tròn, hộp $D$ không có nút nào. Alice bấm nút tròn của $C$. Đồng xu trong $C$ biến mất, và bây giờ $D$ có ba đồng. Vậy là hai đồng đã chui vào $D$, từ đâu ra thì không ai biết.

Sau nửa tiếng, họ đã biết các nút dùng để làm gì.

| Nút | Tác dụng |
|---|---|
| tròn | Hộp này mất hẳn một đồng. Hộp kế bên phải có thêm hai đồng mới |
| vuông | Hộp này mất hẳn một đồng. Hai hộp kế tiếp ở bên phải đổi ruột cho nhau |

Hộp đang rỗng thì bấm nút của nó không có tác dụng gì.

![Hình 1. Bốn chiếc hộp, mỗi hộp một đồng xu. Bên dưới: nút tròn của A làm gì với hàng này, và nút vuông của B làm gì với một hàng khác.](figs/01-vi.svg)

Những đồng xu này chẳng mua được gì, kể cả trên cầu tàu. Nhưng một chiếc hộp biến một đồng thành hai đồng thì ai thấy cũng phải hỏi một câu. Có thể dồn được nhiều nhất bao nhiêu đồng vào hộp cuối, hộp $D$?

Muốn thử ở nhà, bạn chỉ cần bốn cái cốc và ít hạt đậu khô. Bỏ vào mỗi cốc một hạt, rồi ghi lại con số lớn nhất bạn dồn được vào cốc cuối. Oliver cũng ghi con số của cậu.

## Mười lăm

::: {.verse}
**Hai cái nút**

| Nút tròn nuốt một xu thôi,
| Hộp bên đã thấy hai người khách sang.
| Nút vuông cũng nuốt đàng hoàng,
| Rồi xu hai hộp dọn hàng sang nhau.
| Dọn qua dọn lại hồi lâu,
| Đếm ra thiếu một, ai đâu muốn làm?
:::

Vì thế Oliver chỉ dùng nút tròn. Cậu bấm $A$ một lần, được $0,3,1,1$. Bấm $B$ ba lần, được $0,0,7,1$. Bấm $C$ bảy lần, và trong $D$ có $15$ đồng, ba hộp kia rỗng không.

Bấm theo thứ tự khác có được nhiều hơn không? Cậu thử bắt đầu từ $C$, rồi bắt đầu từ $B$. Lần nào cũng ra $15$. "Tớ không tìm được cách nào hơn," cậu vừa mở lời thì bắt gặp ánh mắt của Alice, và cậu im luôn.

Có một lý do, và lý do ấy trông như một bảng giá. Cho mỗi đồng trong $D$ giá trị $1$. Một đồng trong $C$ biến được thành hai đồng trong $D$, nên cho nó giá trị $2$. Một đồng trong $B$ có giá trị $4$, một đồng trong $A$ có giá trị $8$. Mỗi lần bấm nút tròn, ta mất một đồng và được hai đồng, mỗi đồng giá trị bằng một nửa. Vậy tổng giá trị của tất cả các đồng xu không đổi. Lúc đầu tổng ấy là $8+4+2+1=15$, và nó cứ là $15$. Mỗi đồng trong $D$ có giá trị $1$, nên $D$ không bao giờ có quá $15$ đồng.

![Hình 2. Chỉ dùng nút tròn: cuối cùng được 15 đồng. Mỗi đồng có giá trị 8, 4, 2 hoặc 1, và tổng giá trị luôn là 15.](figs/02-vi.svg)

Lý do ấy đúng cho mọi thứ tự bấm, còn ví dụ có $15$ đồng thì đang ở trên bàn. Hai nửa đã đủ. Nhưng đó là hai nửa của bài toán chỉ có nút tròn.

## Đổi ruột thì mất gì, được gì

Nút vuông nuốt một đồng mà không đẻ ra đồng nào. Ai lại đi bấm nó?

Alice đem nút ấy soi vào bảng giá. Bấm nút vuông của $B$ thì mất một đồng trong $B$, tức là mất $4$. Nhưng sau đó xu của $D$ nằm trong $C$, và ở đó mỗi đồng có giá trị $2$ chứ không còn là $1$. Xu của $C$ thì sang $D$ và mất một nửa giá trị. Vậy chỉ nên đổi ruột khi có nhiều xu được lên giá và ít xu bị xuống giá: $D$ phải hơn $C$ nhiều hơn bốn đồng thì mới có lời.

| Nút | Giá phải trả | Giá trị thay đổi ra sao |
|---|---:|---|
| tròn, của $A$, $B$ hay $C$ | một đồng | cộng lại không đổi: hai đồng mới, mỗi đồng bằng nửa |
| vuông, của $B$ | $4$ | mỗi đồng từ $D$ tăng $1$, mỗi đồng từ $C$ giảm $1$ |
| vuông, của $A$ | $8$ | mỗi đồng từ $C$ tăng $2$, mỗi đồng từ $B$ giảm $2$ |

Hãy thử nhỏ thôi, với ba hộp có $1,3,0$ đồng. Các đồng xu ở đó có giá trị $4$, $2$ và $1$, nên tổng là $4+6=10$. Chỉ dùng nút tròn thì hộp cuối được $10$ đồng. Bây giờ hãy bấm cho hộp giữa rỗng trước đã. Ta có $1,0,6$. Rồi bấm nút vuông của hộp đầu. Mất $4$, nhưng sáu đồng xu dời sang trái một hộp và mỗi đồng tăng $1$. Bây giờ là $0,6,0$, và cuối cùng được $12$ đồng.

![Hình 3. Ba hộp có 1, 3, 0 đồng. Chỉ dùng nút tròn thì được 10 đồng. Đổi ruột một lần đúng lúc thì được 12.](figs/03-vi.svg)

Vậy đổi ruột là chịu mất để được lời, nếu ở tít bên phải có nhiều xu mà ngay cạnh thì có ít. Trước hết cứ để xu đẻ, rồi dời cả đống sang trái một hộp, và để chúng đẻ tiếp.

## Hai mươi tám

Giờ họ bắt tay vào bốn chiếc hộp, lần này có chủ ý. Các hộp bên phải $A$ chỉ có mỗi hộp một đồng, bấm nút vuông của $A$ thì chẳng được gì. Vậy họ bấm nút tròn của $A$, và $B$ có ba đồng. Ba đồng này là ba người thợ. Một người lo làm ra xu, hai người lo dời xu sang trái.

| Bấm nút nào | $A$ | $B$ | $C$ | $D$ | Giá trị |
|---|---:|---:|---:|---:|---:|
| lúc đầu | 1 | 1 | 1 | 1 | 15 |
| $A$ tròn | 0 | 3 | 1 | 1 | 15 |
| $B$ tròn | 0 | 2 | 3 | 1 | 15 |
| $C$ tròn, 3 lần | 0 | 2 | 0 | 7 | 15 |
| $B$ vuông | 0 | 1 | 7 | 0 | 18 |
| $C$ tròn, 7 lần | 0 | 1 | 0 | 14 | 18 |
| $B$ vuông | 0 | 0 | 14 | 0 | 28 |
| $C$ tròn, 14 lần | 0 | 0 | 0 | 28 | 28 |

![Hình 4. Đường tới 28. Tổng giá trị chỉ tăng ở hai lần đổi ruột.](figs/04-vi.svg)

Hai mươi tám. Đó đã là số lớn nhất chưa? Họ thử đến hết buổi tối mà không tìm được cách nào hơn, và đến lúc này thì ai trong xưởng cũng biết một câu như thế đáng giá bao nhiêu.

Ở đây có một cách khác để biết chắc. Một chương trình đã đi qua mọi thế có thể sinh ra từ $1,1,1,1$, bấm nút nào cũng được, thứ tự nào cũng được. Có tất cả $275$ thế, và không thế nào có quá $28$ đồng trong $D$. Với bốn chiếc hộp này và bốn đồng xu này, câu trả lời như vậy là trọn vẹn, miễn là chương trình không sai. Nhưng danh sách ấy không cho biết vì sao đến $28$ thì hết, và cũng không nói gì về năm chiếc hộp, hay về trường hợp hộp đầu có hai đồng. Giáo sư Abel viết số $28$ lên tường xưởng, và bên dưới, chữ nhỏ hơn: biết nhờ danh sách.

## Chiếc tay quay bên hông

Bác Nolbren thôi đếm đã lâu. Bác để ý một chuyện khác. "Các cháu cứ làm đi làm lại một việc," bác nói. "Bấm cho hộp giữa rỗng, đổi ruột, lại bấm cho hộp giữa rỗng, lại đổi ruột. Việc ấy phải lắp cho nó cái tay quay."

Ta tách riêng việc ấy ra xem. Lấy ba hộp liền nhau, hộp đầu có $3$ đồng, hai hộp kia rỗng.

| Việc làm | Đầu | Giữa | Cuối |
|---|---:|---:|---:|
| lúc đầu | 3 | 0 | 0 |
| hộp đầu, nút tròn | 2 | 2 | 0 |
| hộp giữa, nút tròn cho đến khi rỗng | 2 | 0 | 4 |
| hộp đầu, nút vuông | 1 | 4 | 0 |
| hộp giữa, nút tròn cho đến khi rỗng | 1 | 0 | 8 |
| hộp đầu, nút vuông | 0 | 8 | 0 |

Đồng đầu tiên dùng để mở máy: nó đẻ ra $2$ đồng trong hộp giữa. Từ đó, cứ mất thêm một đồng ở hộp đầu là quay được một vòng, và mỗi vòng làm số xu ở hộp giữa tăng gấp đôi. Vậy dùng một đồng thì có $2$, hai đồng thì có $4$, ba đồng thì có $2\cdot2\cdot2=2^3=8$. Có thêm xu thì cứ thế mà làm tiếp, và dùng hết $a$ đồng thì hộp giữa có $2^a$.

Bác Nolbren bèn vẽ một cái vỏ bọc quanh các nước đi ấy, bên hông có tay quay. Bác đặt tên là **tay quay nhỏ**. Nó biến $a,0,0$ thành $0,2^a,0$. Ta đã nhìn vào bên trong một lần và biết nó chạy đúng. Từ giờ nó là một nước đi, không ai phải nghĩ xem bên trong có gì.

![Hình 5. Tay quay nhỏ. Bên trái: chuyện xảy ra bên trong khi có 3 đồng. Bên phải: những gì người ngoài nhìn thấy.](figs/05-vi.svg)

## Tay quay trong tay quay

Ai bấm được nút thì cũng dùng được tay quay như một cái nút. Lấy bốn hộp có $4,0,0,0$ đồng, và đặt tay quay nhỏ lên ba hộp cuối.

| Việc làm | $A$ | $B$ | $C$ | $D$ |
|---|---:|---:|---:|---:|
| lúc đầu | 4 | 0 | 0 | 0 |
| $A$ tròn | 3 | 2 | 0 | 0 |
| tay quay nhỏ ở $B,C,D$ | 3 | 0 | 4 | 0 |
| $A$ vuông | 2 | 4 | 0 | 0 |
| tay quay nhỏ ở $B,C,D$ | 2 | 0 | 16 | 0 |
| $A$ vuông | 1 | 16 | 0 | 0 |
| tay quay nhỏ ở $B,C,D$ | 1 | 0 | $65\,536$ | 0 |
| $A$ vuông | 0 | $65\,536$ | 0 | 0 |

Các vòng trông vẫn như trước, chỉ khác là ở giữa mỗi vòng không còn là một lần gấp đôi mà là cả một tay quay nhỏ. Nó biến $2$ thành $2^2=4$, rồi $4$ thành $2^4=16$, rồi $16$ thành $2^{16}=65\,536$. Bọc thêm một cái vỏ quanh tất cả, ta có **tay quay lớn**. Bảng của nó chỉ có vài hàng, vì mỗi hàng "tay quay nhỏ" đã thay cho rất nhiều lần bấm.

![Hình 6. Tay quay lớn. Trong mỗi vòng, nó để tay quay nhỏ làm trọn một việc.](figs/06-vi.svg)

| Số xu trong hộp đầu | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Tay quay nhỏ | 2 | 4 | 8 | 16 |
| Tay quay lớn | 2 | 4 | 16 | $65\,536$ |

Nếu muốn tự tay làm ra con số cuối, mỗi giây bấm một lần, bạn phải bấm $65\,576$ lần, tức là bận hơn $18$ tiếng một chút. Với năm đồng, tay quay lớn cho $2^{65\,536}$ đồng. Số ấy có $19\,729$ chữ số, và trên đời không có đủ từng ấy hạt đậu.

Vậy có thể bấm mãi không? Không. Chẳng nút nào bỏ thêm xu vào $A$, mà mỗi lần bấm nút của $A$ thì $A$ mất một đồng. Vậy $A$ có bao nhiêu đồng thì chỉ bấm được bấy nhiêu lần. Giữa hai lần bấm nút của $A$, không nút nào khác bỏ thêm xu vào $B$, nên nút của $B$ cũng chỉ bấm được một số lần nhất định. Giữa hai lần bấm nút của $A$ hay $B$, với $C$ cũng thế. Vậy bấm kiểu gì thì cũng đến lúc hết bấm được.

![Hình 7. Mấy dòng đầu của bảng, một cái vỏ bọc quanh cả bảng, rồi cái vỏ ấy nằm trong cái vỏ kế tiếp. Điều đã chứng minh một lần thì dùng như một nước đi.](figs/07-vi.svg)

Bác Nolbren đậy nắp hộp. Bác có $28$ đồng xu chẳng mua được gì và hai bản vẽ tay quay, và bác treo hai bản vẽ lên phía trên bàn thợ.

## Con đường đã đi

![Hình 8. Từ những nút bấm lẻ đến một cỗ máy ghép từ những cỗ máy.](figs/08-vi.svg)

::: {.verse}
**Chiếc vỏ có tay quay**

| Việc dài khó nhớ trong đầu,
| Soi cho thật kỹ từng khâu một lần.
| Đóng vào chiếc vỏ cân phân,
| Từ nay một nước, chẳng cần nghĩ suy.
| Máy to lắp có khó gì,
| Trong lòng máy nhỏ chạy đi, chạy về.
:::

Tối nay còn một chuyện nằm lại trên bàn thợ. Ta biết $28$ là số lớn nhất chỉ vì một chương trình đã xem hết mọi thế. Nếu không xem hết thì làm sao biết cái gì là tốt nhất, nhất là khi giới hạn nằm ở chỗ khó thấy?

## Bí mật toán học

> **Chỉ dùng nút tròn.** Mỗi đồng trong $A,B,C,D$ tính là $8,4,2,1$. Tổng ấy không bao giờ đổi, nên từ $(1,1,1,1)$ có nhiều nhất $15$ đồng vào $D$, và đạt được $15$.
>
> **Có cả nút vuông.** Từ $(1,1,1,1)$ có thể tới $(0,0,0,28)$. Khẳng định rằng không thế nào có quá $28$ đồng trong $D$ thì được tìm ra bằng cách đi qua cả $275$ thế.
>
> **Tay quay nhỏ.** Với $a\ge1$: $(a,0,0)\to(0,2^a,0)$. Chứng minh: đồng đầu tiên cho $(a-1,2,0)$. Khi đã có $(a-j,2^j,0)$ với $j<a$, bấm cho hộp giữa rỗng để được $(a-j,0,2^{j+1})$, rồi đổi ruột để được $(a-j-1,2^{j+1},0)$.
>
> **Tay quay lớn.** Với $a\ge1$: $(a,0,0,0)\to(0,P_a,0,0)$, trong đó $P_1=2$ và $P_{j+1}=2^{P_j}$. Chứng minh giống như trên, chỉ thay việc gấp đôi trong mỗi vòng bằng một tay quay nhỏ.

Cách đọc các ký hiệu: $(1,1,1,1)$ là danh sách số đồng xu trong các hộp, từ trái sang phải. Mũi tên nghĩa là "có thể biến thành". $2^a$ là tích của $a$ số $2$. $P_a$ là tên gọi kết quả của tay quay lớn khi có $a$ đồng: $P_1=2$, $P_2=2^2=4$, $P_3=2^4=16$, $P_4=2^{16}=65\,536$. Chữ $j$ đếm số đồng đã dùng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Giá trị của đồng xu | Bảng giá $8,4,2,1$ | Chứng minh nút tròn chỉ đưa tới $15$ |
| Chịu mất để được lời | Mất một đồng, dời cả đống | Xem một nước đi dở cùng với những gì theo sau |
| Cỗ máy có tên | Chiếc vỏ có tay quay | Dùng nhiều nước đi như một |
| Máy trong máy | Tay quay lớn chứa tay quay nhỏ | Dựng những thứ quá dài để viết ra |
| Danh sách mọi thế | Chương trình với $275$ thế | Biết cái gì tốt nhất, nhưng chưa có lý do |

## Thử nghĩ xem

1. Ba hộp có $1,1,1$ đồng. Chỉ dùng nút tròn thì hộp cuối được nhiều nhất bao nhiêu đồng?
2. Hãy viết mọi thế khi dùng tay quay nhỏ với $2,0,0$, từng lần bấm một.
3. Bốn hộp có $0,1,2,9$ đồng. Bấm nút vuông của $B$ thì tổng giá trị có tăng không? Còn với $0,1,9,2$ thì sao?

::: {.answers}
**Lời giải.** 1. $7$, vì các đồng xu có tổng giá trị $4+2+1$, và nút tròn không làm tổng này thay đổi. Dùng thêm nút vuông thì ở đây cũng không được nhiều hơn, chỉ cần đi qua vài thế là thấy. 2. $(2,0,0)$, $(1,2,0)$, $(1,1,2)$, $(1,0,4)$, $(0,4,0)$. 3. Có: mất $4$, chín đồng tăng $1$, hai đồng giảm $1$, tức là $-4+9-2=3$. Với $0,1,9,2$ thì đó là nước đi dở: $-4+2-9=-11$.
:::

## Ghi chú lịch sử

**Sáu chiếc hộp và một con số khổng lồ.** Ở kỳ thi Olympic Toán học Quốc tế năm 2010 có sáu chiếc hộp xếp thành hàng, mỗi hộp một đồng xu, và đúng hai loại nước đi như trong truyện. Đề bài hỏi có thể làm rỗng năm hộp đầu và để hộp cuối có đúng $2010^{2010^{2010}}$ đồng hay không. Câu trả lời là có. Bấm năm lần, từ $(1,1,1,1,1,1)$ ta tới $(0,3,0,0,0,0)$. Sau đó dùng tay quay lớn hai lần thì được nhiều xu hơn hẳn số cần có, còn những đồng thừa thì bỏ bớt bằng nút vuông: nếu hai hộp kế tiếp đều rỗng, đổi ruột chẳng làm gì chúng, và ta mất đúng một đồng.

*Nguồn: International Mathematical Olympiad 2010, [Problem 5](https://www.imo-official.org/assets/documents/problems/2010/2010_eng.pdf).*

**Tháp số có ký hiệu riêng.** Những số như $2^{2^{2^2}}=65\,536$ gọi là tháp lũy thừa. Chúng lớn nhanh đến nỗi viết theo cách thường thì chẳng mấy chốc hết giấy. Năm 1976, nhà khoa học máy tính Donald Knuth đăng trên tạp chí Science một bài về những con số hữu hạn mà khổng lồ như thế. Trong bài ông dùng các mũi tên. Một mũi tên là lũy thừa, hai mũi tên là một tháp lũy thừa, ba mũi tên là dùng tháp để xây tháp. Mỗi mũi tên là một cỗ máy dùng lại cỗ máy đứng trước nó, như hai tay quay của chúng ta.

*Nguồn: E. W. Weisstein, MathWorld, [Knuth Up-Arrow Notation](https://mathworld.wolfram.com/KnuthUp-ArrowNotation.html).*
