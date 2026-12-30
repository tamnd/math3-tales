---
title: Hai người ở phố Sương Mù
form: 2
quote: "Tôi là Alfred. Còn nếu trong gói có bánh thì tôi là Wilfred."
by: "Một trong hai ông ở phố Sương Mù"
---

Suốt chín năm trời ông Alfred đọc thư của ông Wilfred, và ông đã đâm ra quý mến bà cô của ông Wilfred.

Chẳng phải lỗi của ai cả. Hai ông sống ở phố Sương Mù, nơi sương từ con kênh bốc lên và chẳng bao giờ tan hẳn, nên bác đưa thư không phân biệt nổi hai người. Bác dẫn ông Edmund tới đó, mang theo cuốn danh bạ mới và chiếc kính lúp bằng đồng. Cô bé Alice, cậu bạn Oliver và giáo sư Abel cũng đi theo xem. Hai người đàn ông ngồi trên một băng ghế. Ông Edmund soi kính lúp một hồi lâu rồi bảo một ông có cái mũi hơi to hơn.

"Trong danh bạ không có mũi," giáo sư Abel nói.

Khổ là ở chỗ đó. Ở Topolia, bác đưa thư tìm một người nhờ các khu phố mở. Khu nào là khu mở thì mỗi nơi tự quyết lấy, chỉ cần theo một luật: khu rỗng và cả nơi ấy là khu mở, gộp các khu mở lại hay lấy phần chung của hai khu mở thì lại được khu mở. Mà phố Sương Mù chỉ có đúng hai khu ấy: khu rỗng và cả con phố. Khu nào có ông Alfred thì cũng có luôn ông Wilfred.

![Hình 1. Phố Sương Mù. Khu phố mở duy nhất không rỗng có cả hai ông. Viền nét đứt là viền của khu mở.](figs/01-vi.svg)

::: {.verse}
**Thư bà cô gửi**

| Cô khuyên: ho chớ ra đường,
| Ông kia khỏe mạnh lên giường nằm yên.
| Cô khuyên: ăn trứng cho bền,
| Ông kia chén sạch, đói rên ông này.
|
| Đưa thư lật sách cả ngày:
| Khu nào có bác, có ngay bác kề.
| Thư đành bỏ đại mà về,
| Bà cô chờ mãi chẳng hề biết ai.
:::

Phải sửa ít nhất bao nhiêu thì đủ? Hội đồng thành phố không sửa gì mà không họp, nên họ sửa từng bước một.

## Tấm biển đồng cho ông Alfred

Trước hết hội đồng cấp cho ông Alfred một tấm biển đồng, kèm một khu phố mở mới chỉ có một mình ông. Bây giờ đã có một khu mở có ông Alfred mà không có ông Wilfred. Một không gian có tính chất $T_0$ (đọc là "tê không") nếu với hai điểm khác nhau bất kỳ, luôn có một tập mở chứa điểm này mà không chứa điểm kia.

Điểm nào là "điểm này" thì quy tắc không cho ta chọn. Thư gửi ông Alfred bây giờ cứ đưa đến khu $\{A\}$ là xong. Nhưng bà cô lại viết cho ông Wilfred, mà khu mở duy nhất có ông Wilfred vẫn là cả con phố. Thế là ông Alfred tiếp tục đọc thư của bà, chỉ khác là bây giờ đọc bên cạnh một tấm biển đồng.

Lần họp sau, hội đồng cẩn thận hơn. Một không gian là $T_1$ nếu với hai điểm khác nhau $x$ và $y$ bất kỳ, có một tập mở chứa $x$ mà không chứa $y$. Vì $x$ và $y$ có thể đổi chỗ cho nhau, điều này phải đúng cả hai chiều. Vậy là ông Wilfred cũng có biển.

![Hình 2. Ba danh sách khu phố mở của cùng hai ông. Mỗi hàng là một khu trong danh sách, hình tròn tô đặc là người ở trong khu ấy.](figs/02-vi.svg)

| Phố Sương Mù | Các khu phố mở | $T_0$ | $T_1$ | Ai đọc thư của bà cô |
|---|---|---|---|---|
| Ngày xưa | $\varnothing,\ \{A,W\}$ | không | không | chưa biết là ông nào |
| Sau tấm biển thứ nhất | $\varnothing,\ \{A\},\ \{A,W\}$ | có | không | vẫn chưa biết là ông nào |
| Sau tấm biển thứ hai | $\varnothing,\ \{A\},\ \{W\},\ \{A,W\}$ | có | có | ông Wilfred |

Còn một cách khác để nói $T_1$. Lấy một người $y$ bất kỳ. Mỗi người khác đều có một khu mở không có $y$. Gộp tất cả các khu ấy lại, ta vẫn được một khu mở: đó là mọi người trừ $y$. Một tập là **đóng** khi tất cả những người ở ngoài nó làm thành một tập mở. Vậy một mình $y$ là một tập đóng. Trong không gian $T_1$, mỗi điểm là một tập đóng, và chiều ngược lại cũng đúng.

![Hình 3. Mỗi người khác có một khu mở không chứa y. Gộp các khu ấy lại thì được mọi người trừ y. Vậy một mình y là tập đóng, và ta vẽ tập đóng bằng nét liền.](figs/03-vi.svg)

Với phố Sương Mù thì chuyện đến đây là hết. Nếu thị trấn chỉ có hữu hạn người mà mỗi người là một tập đóng, thì nhóm nào cũng đóng, và do đó nhóm nào cũng mở. Chẳng còn gì để sửa. Một thị trấn hữu hạn hoặc không lên quá $T_0$, hoặc leo thẳng một mạch lên đỉnh. Phần còn lại của câu chuyện dành cho những nơi không bao giờ hết nhà.

## Vùng ngoại ô, nơi nhà nào cũng có thư

Qua khỏi bến tàu điện là một vùng ngoại ô, mỗi số $1,2,3,\ldots$ có một ngôi nhà. Dân ở đây tằn tiện: một khu phố mở chỉ được bỏ ra ngoài hữu hạn ngôi nhà, còn không thì là khu rỗng. Muốn bỏ riêng một nhà nào cũng được, nên vùng ngoại ô này là $T_1$. Oliver đoán bác đưa thư ở đây chắc sung sướng nhất nước.

Thật ra bác ấy còn chẳng nói được mình đang đi đâu. Bác đi từ nhà $1$ sang nhà $2$ sang nhà $3$, không bao giờ quay lại. Lấy một khu phố mở bất kỳ quanh bà Finch. Ngoài khu chỉ có hữu hạn ngôi nhà, nên sẽ có ngày bác đi qua hết những nhà ấy, và từ đó bác ở luôn trong khu của bà. Khi ấy ta nói chuyến đi, tức là một dãy điểm, **hội tụ** về bà Finch. Cũng lý lẽ ấy cho thấy bác hội tụ về ông thợ bánh mì, và về tất cả những người khác. Một chuyến đi duy nhất mà đến được mọi nhà trong vùng.

![Hình 4. Hai khu phố mở của vùng ngoại ô. Mỗi khu bỏ ra ngoài vài nhà, và hai khu không rỗng thì không thể tránh nhau: ở đây nhà 1, 4, 6 và mọi nhà từ 9 trở đi thuộc cả hai khu.](figs/04-vi.svg)

Lý do là khu của hai nhà bất kỳ bao giờ cũng gặp nhau. Vì thế bậc thứ ba đòi hỏi nhiều hơn. Một không gian là **Hausdorff**, hay $T_2$, nếu hai điểm khác nhau $x$ và $y$ bất kỳ có hai tập mở, $U$ chứa $x$ và $V$ chứa $y$, không có điểm chung. Ta viết $U\cap V=\varnothing$. Trong không gian như thế, không chuyến đi nào đến được hai nơi. Nếu đến được, thì từ một ngày nào đó bác đưa thư phải ở mãi trong $U$, và từ một ngày nào đó phải ở mãi trong $V$, mà chẳng ai ở được cả hai nơi.

![Hình 5. Trong không gian Hausdorff, hai điểm có hai khu không gặp nhau. Từ một bước nào đó, chuyến đi ở mãi trong U, nên không thể ở mãi trong V.](figs/05-vi.svg)

## Những khu phố không muốn gặp nhau

Bây giờ không còn là chuyện của từng người nữa. Cả nhóm người này bắt đầu than phiền về nhóm người kia. Hội đồng chỉ nhận đơn của các nhóm đóng (truyện sau sẽ cho thấy vì sao), và viết thêm hai bài kiểm tra.

Một không gian là **chính quy** nếu nó là $T_1$, và với mỗi điểm $x$ cùng mỗi tập đóng $F$ không chứa $x$, có hai tập mở không có điểm chung, một tập chứa $x$, một tập chứa trọn $F$. Không gian là **chuẩn tắc** nếu nó là $T_1$, và hai tập đóng $F$, $G$ bất kỳ không có điểm chung cũng có hai tập mở như vậy. Ở phố Dài, nơi mỗi số thực có một ngôi nhà, nhà $0$ và nhóm đóng $[1;\ 2]$ được hai khu $(-0{,}5;\ 0{,}5)$ và $(0{,}5;\ 2{,}5)$. Thêm một nhóm đóng nữa là $[3;\ 4]$ thì nhóm này được khu $(2{,}5;\ 4{,}5)$, cũng không gặp khu của $[1;\ 2]$.

![Hình 6. Bên trái là bài kiểm tra của không gian chính quy: một điểm và một tập đóng. Bên phải là của không gian chuẩn tắc: hai tập đóng. Nét liền là đóng, nét đứt là mở.](figs/06-vi.svg)

Sao lại phải nhắc $T_1$ ở đó? Oliver bảo như thế là phí mực. Vậy hãy thử hai bài kiểm tra với phố Sương Mù ngày xưa. Ở đó chỉ có hai tập đóng: không ai cả, và tất cả mọi người. Ngoài "tất cả mọi người" thì chẳng còn điểm nào, cũng chẳng còn nhóm thứ hai nào để tách ra. Không có gì phải tách, nên phố Sương Mù ngồi yên mà vẫn đỗ cả hai bài. Suýt nữa thì nó được huy chương chuẩn tắc. Vì thế ở đây, cũng như trong cuốn Handbook mà các truyện này đi theo, $T_1$ là một phần của chính quy và một phần của chuẩn tắc. Có những sách dùng hai chữ ấy cho riêng bài kiểm tra.

Có $T_1$ rồi thì bậc trên bao gồm mọi bậc dưới. Mỗi điểm là tập đóng, nên bài kiểm tra cho hai tập đóng đã gồm bài kiểm tra cho một điểm với một tập đóng, và bài này lại gồm bài kiểm tra cho hai điểm.

## Cây kèn trombone ở nhà số 0

Thế từ dưới có tự lên được bậc trên không? Ở phố Dài, hai người nào cũng tách được khỏi nhau. Nhà số $0$ có một ông chơi kèn trombone. Phường hội những người thính ngủ, chỉ một tiếng động là dậy, sống ở các nhà $1,\frac12,\frac13,\frac14$ và cứ thế, mỗi lúc một gần cây kèn hơn. Họ xin hội đồng một đặc ân và được chấp thuận. Các khu mở cũ vẫn là khu mở. Ngoài ra, lấy một khoảng cũ, bỏ hết nhà của phường hội ra, phần còn lại cũng được coi là khu mở. Chẳng hạn khoảng $(-0{,}3;\ 0{,}3)$ bỏ đi các nhà $\frac14,\frac15,\frac16,\ldots$ bây giờ là khu mở. Gộp các khu cũ và mới lại thì cũng được khu mở.

Các khu cũ vẫn còn nguyên, nên con phố vẫn là Hausdorff. Còn phường hội đã trở thành một tập đóng, vì tất cả những người còn lại bây giờ làm thành một tập mở. Ông thổi kèn không thuộc phường hội. Liệu có tách được ông ra không?

Khu $U$ của ông thổi kèn phải chứa một khoảng quanh $0$, có thể đã bỏ những người thính ngủ. Cứ cho đó là $(-0{,}3;\ 0{,}3)$ bỏ đi những người ấy. Khu $V$ của phường hội phải có người ở nhà $\frac14$. Khoảng mới nào cũng đã bỏ hết phường hội thì đâu còn chứa ai trong phường hội, nên $V$ phải chứa trọn một khoảng cũ quanh $\frac14$, có khi chỉ là $(0{,}24;\ 0{,}26)$. Nhưng nhà $0{,}255$ không phải nhà của người thính ngủ nào, nên nó nằm trong $U$, và cũng nằm trong $V$.

![Hình 7. Ông thổi kèn ở nhà 0 và mười hai người thính ngủ đầu tiên. Khu U được phép bỏ từng người thính ngủ ra, nhưng khu V phải có một khoảng quanh mỗi người ấy, và ở đó hai khu gặp nhau.](figs/07-vi.svg)

Ông thổi kèn chọn khu nhỏ đến đâu thì giữa hai đầu khu vẫn có một người ở nhà $\frac1n$, và ở đó chuyện cũ lại xảy ra. Con phố này là Hausdorff mà không chính quy. Từng người thính ngủ một thì che được khỏi tiếng kèn, còn che cả phường hội một lúc thì không.

## Con đường đã đi

Bậc nào của chiếc thang bây giờ cũng có một nơi dừng lại ở đó. Riêng nơi chính quy mà không chuẩn tắc thì phải đặt hàng từ phòng Thư Thất Lạc, và sẽ được giao trong truyện 6.4.

![Hình 8. Chiếc thang. Mỗi bậc bao gồm mọi bậc bên dưới, và cạnh mỗi bậc là một không gian không leo cao hơn được.](figs/08-vi.svg)

| Bậc | Tách được những gì | Ai dừng ở đây |
|---|---|---|
| Dưới chân thang | có hai điểm mà không tách riêng nổi điểm nào | Phố Sương Mù ngày xưa |
| $T_0$ | một trong hai điểm, không được chọn điểm nào | Phố Sương Mù với một tấm biển |
| $T_1$ | từng điểm trong hai điểm, nhưng hai khu có thể gặp nhau | Vùng ngoại ô |
| Hausdorff, $T_2$ | hai điểm bất kỳ | Con phố có cây kèn |
| Chính quy | một điểm và một tập đóng | Hai chiếc đồng hồ của truyện 6.4 |
| Chuẩn tắc | hai tập đóng | Đây là đỉnh thang: phố Dài, như truyện 6.3 sẽ chỉ ra |

::: {.verse}
**Chiếc thang**

| Tê không, trong hai bác
| Tách riêng được một người.
| Tê một, hai bác tách,
| Bác nào cũng cười tươi.
|
| Hausdorff, hai hàng giậu
| Chẳng chạm nhau bao giờ.
| Chính quy, cả đám đóng
| Ngáy, một người vẫn mơ.
|
| Chuẩn tắc, hai đám đóng
| Mỗi đám ngủ một nơi.
| Dưới chân thang, sương phủ,
| Hai bác còn ngồi chơi.
:::

Còn bà cô thì thấy thiêu thiếu. Từ nay thư trả lời chỉ còn một nét chữ, mà trước giờ bà vẫn tưởng chữ của cháu Wilfred thay đổi theo thời tiết.

Khi mọi người về đến bưu điện, trên quầy có một viên gạch, còn cửa sổ thì thủng một lỗ. Viên gạch bọc trong tờ giấy: *Gửi các ông thợ rèn. Chúng tôi muốn ngủ. Các nhà thiên văn.* Lần này là hai tập đóng, đông hẳn hoi, không có người nào chung. Ở những nơi nào ta chắc chắn dựng được hàng rào giữa họ?

## Bí mật toán học

> Một không gian tô pô $X$ là
>
> **$T_0$** nếu với hai điểm khác nhau bất kỳ, có một tập mở chứa điểm này mà không chứa điểm kia,
>
> **$T_1$** nếu với hai điểm khác nhau $x,y$ bất kỳ, có một tập mở chứa $x$ mà không chứa $y$,
>
> **Hausdorff** ($T_2$) nếu với hai điểm khác nhau $x,y$ bất kỳ, có hai tập mở $U\ni x$ và $V\ni y$ với $U\cap V=\varnothing$,
>
> **chính quy** nếu $X$ là $T_1$, và với mỗi tập đóng $F$ cùng mỗi $x\notin F$, có hai tập mở $U\ni x$ và $V\supseteq F$ với $U\cap V=\varnothing$,
>
> **chuẩn tắc** nếu $X$ là $T_1$, và với hai tập đóng $F,G$ bất kỳ mà $F\cap G=\varnothing$, có hai tập mở $U\supseteq F$ và $V\supseteq G$ với $U\cap V=\varnothing$.
>
> **Định lý.** Chuẩn tắc thì chính quy, chính quy thì Hausdorff, Hausdorff thì $T_1$, và $T_1$ thì $T_0$. Không chiều nào đảo lại được. Một không gian là $T_1$ khi và chỉ khi mỗi tập $\{x\}$ là tập đóng.

Cách đọc các ký hiệu: $U\ni x$ là $x\in U$ đọc từ phía bên kia, "tập $U$ chứa $x$". $x\notin F$ nghĩa là $x$ không thuộc $F$. $V\supseteq F$ nghĩa là $V$ chứa trọn $F$. $U\cap V$ là phần chung của $U$ và $V$, còn $\varnothing$ là tập rỗng.

Có một cách nói khác về tính chính quy, rất tiện khi chứng minh. Một không gian $T_1$ là chính quy khi và chỉ khi với mỗi điểm $x$ và mỗi tập mở $U$ chứa $x$, có một tập mở nhỏ hơn $V$ sao cho $x\in V\subseteq\overline V\subseteq U$: một hàng giậu bên trong hàng giậu, tính cả bao đóng vẫn lọt. (Hãy lấy $F$ trong bài kiểm tra là tất cả những ai ở ngoài $U$.) Với không gian chuẩn tắc cũng vậy, chỉ cần thay $x$ bằng một tập đóng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $T_0$ | Một tấm biển đồng | Ít nhất cũng phân biệt được hai điểm |
| $T_1$ | Ai cũng có thể bị bỏ ra ngoài | Biến mỗi điểm thành một tập đóng |
| Hausdorff | Hai hàng giậu quanh hai người | Một chuyến đi chỉ đến nhiều nhất một nơi |
| Chính quy | Một người thính ngủ và một đám ồn ào | Đặt được một bao đóng nhỏ hơn trong mỗi tập mở |
| Chuẩn tắc | Hai đám đông, hai hàng rào | Tách hai tập đóng bất kỳ không có điểm chung |
| $T_1$ nằm trong chính quy và chuẩn tắc | Phố Sương Mù không được huy chương | Để chiếc thang đúng là chiếc thang |

## Thử nghĩ xem

1. Một thị trấn ba người có các khu mở $\varnothing$, $\{a\}$, $\{b,c\}$ và $\{a,b,c\}$. Có tách được mỗi điểm khỏi mỗi tập đóng không chứa nó không? Thị trấn có chính quy không?
2. Nếu bác đưa thư ở vùng ngoại ô chỉ đi đi lại lại giữa nhà 1 và nhà 2, vì sao bác không còn hội tụ về mọi người nữa?
3. Hội đồng rút lại đặc ân, và trên phố của cây kèn chỉ còn các khu mở cũ. Phường hội những người thính ngủ có còn là tập đóng không?

::: {.answers}
**Lời giải.** 1. Tách được, mà vẫn không chính quy. Các tập đóng cũng chính là bốn tập ấy, và $\{a\}$, $\{b,c\}$ là hai tập mở không gặp nhau, nên bài kiểm tra nào với tập đóng cũng đỗ. Nhưng khu nào có $b$ thì cũng có $c$, nên thị trấn còn chưa phải $T_0$. Đây là phố Sương Mù thêm một người dân. 2. Khu gồm mọi người trừ nhà 1 là khu mở. Bà Finch ở nhà 5 sống trong khu ấy, còn bác đưa thư cứ hai ngày lại ra khỏi khu một lần. Bác hội tụ về bà khi và chỉ khi bác chỉ ghé mỗi nhà khác hữu hạn lần. 3. Không. Khi không có đặc ân, khu mở nào quanh $0$ cũng có người thính ngủ, nên $0$ thuộc bao đóng của phường hội. Lúc ấy ông thổi kèn và phường hội chẳng còn bài kiểm tra nào để trượt.
:::

## Ghi chú lịch sử

**Một chữ cái hai nghĩa.** Những cái tên từ $T_0$ đến $T_4$ trông như một hệ thống xếp hồ sơ ngăn nắp, $T_3$ cho chính quy và $T_4$ cho chuẩn tắc, nhưng chưa hẳn thế. Rắc rối bắt đầu từ $T_3$. Với một số tác giả, "chính quy" và "$T_3$" là một. Với những người khác, $T_3$ nghĩa là chính quy cộng thêm $T_1$. Còn nhóm thứ ba thì bảo chính quy mới là $T_3$ cộng thêm $T_1$. Bộ *Encyclopedia of Mathematics* nhắc người đọc rằng không có một quy ước chung, và nêu cho mỗi cách dùng một cuốn giáo trình. Bậc $T_0$ mang tên Andrey Kolmogorov, bậc $T_2$ mang tên Felix Hausdorff. Vậy là hội đồng có thể sửa phố Sương Mù, chứ không sửa được mấy cái tên đặt cho từng lần sửa.

*Nguồn: Encyclopedia of Mathematics, "Separation axiom" và "Kolmogorov space".*

**Hai hàng giậu ngay từ đầu.** Khi Felix Hausdorff đặt ra các quy tắc cho một không gian vào năm 1914, một trong số đó là hai điểm khác nhau phải có hai lân cận không có điểm chung. Vậy với ông, phố Sương Mù chưa phải là không gian, và vùng ngoại ô cũng chưa. Những bậc yếu hơn và mạnh hơn đến trong những năm sau, khi người ta bắt đầu nghiên cứu những nơi không có thước đo. Hausdorff là giáo sư ở Bonn. Năm 1935, một đạo luật của chế độ quốc xã buộc ông rời chức vụ vì ông là người Do Thái. Ông vẫn làm việc, nhưng kết quả không còn được in ở Đức. Tháng 1 năm 1942, khi sắp bị đưa đi giam giữ, ông cùng vợ và một người chị em gái của vợ đã tự kết liễu đời mình.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Felix Hausdorff", MacTutor History of Mathematics; Math 3.0 Handbook, G1, ghi chú của chương 6.*
