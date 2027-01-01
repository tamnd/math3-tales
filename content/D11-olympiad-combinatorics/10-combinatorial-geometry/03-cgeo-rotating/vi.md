---
title: Sợi dây xoay mãi
form: 2
quote: "Người ta bảo tôi cứ đi lòng vòng. Còn tôi thì gọi đó là đi thăm hỏi."
by: "Một sợi dây dài"
---

Mèo Euclid bám theo đầu sợi dây, vì tin chắc rằng đầu dây ấy sắp bỏ trốn. Đầu dây nằm trong tay Alice, nên cô bé đi đến đâu thì Euclid theo đến đó. Đầu kia do Oliver cầm, và cậu cũng đang đi. Giữa hai người là một tấm ván đặt trên giá đỡ, đinh chĩa lên trên, năm cây đinh treo năm quả chuông. "Ngược chiều kim đồng hồ nhé," bà Hadrisk gọi với theo. Mọi cây đinh và mọi cuộn dây trong gian bắn súng cũ đều do bà trông coi. "Mà đừng có giật. Mấy cây đinh ấy ta còn cần."

Luật là do bà đặt ra. Sợi dây lúc nào cũng thẳng, và lúc nào cũng tựa vào một cây đinh. Dây xoay quanh cây đinh ấy, ngược chiều kim đồng hồ, cho đến khi gặp một cây khác. Lúc đó chuông ở cây đinh mới kêu lên, dây rời cây đinh cũ, rồi xoay quanh cây đinh mới, vẫn ngược chiều kim đồng hồ. Cứ thế dây đi từ chuông này sang chuông khác.

Bắt đầu ra sao thì tùy ý: ta tự chọn cây đinh đầu tiên và chọn hướng đặt dây. Có cách bắt đầu nào để cả năm quả chuông đều kêu, hết lượt này đến lượt khác, hễ còn đi là còn kêu không?

![Hình 1. Tấm ván có năm quả chuông, nhìn từ trên xuống. Alice cầm đầu trước của sợi dây, Oliver cầm đầu sau. Dây đang tựa vào đinh F.](figs/01-vi.svg)

Các cây đinh vẫn ở đúng chỗ như trên tường, chỉ thiếu D và G, vì bà Hadrisk đã lấy hai cây ấy đi đóng kệ. Không có ba đinh nào thẳng hàng, nên dây không bao giờ gặp hai đinh mới cùng một lúc.

| Đinh | A | B | C | E | F |
|---|---:|---:|---:|---:|---:|
| Số ô sang phải | 0 | 3 | 9 | 2 | 4 |
| Số ô lên trên | 1 | 0 | 1 | 5 | 3 |

Bạn hãy chép năm cây đinh lên giấy kẻ ô, rồi áp một cái thước vào một cây. Xoay thước như sợi dây xoay, và ghi lại chuông nào kêu.

## Bắt đầu ở mép ngoài

Oliver bắt đầu như người ta vẫn bắt đầu khi buộc một gói hàng, tức là từ bên ngoài. Cậu áp dây vào A sao cho mọi đinh khác đều nằm về một phía. Hai bạn đi. Chuông B kêu, rồi C, rồi E, rồi A, sau đó lại đến B.

Sau ba vòng, chuông ở A, B, C và E đã kêu mỗi quả ba lần. Chuông F chưa kêu lần nào.

![Hình 2. Bắt đầu ở mép ngoài. Dây đi từ A sang B, sang C, sang E rồi về A, còn F lúc nào cũng ở bên trái dây.](figs/02-vi.svg)

"Cậu nhìn xem bên trái sợi dây có gì," Alice nói. Một sợi dây thì tự nó không có bên trái, nhưng sợi dây này có đầu trước, là đầu Alice cầm. Vậy ta đứng ở đầu sau, nhìn về đầu trước, là nói được trái và phải. Lúc đầu, cả bốn đinh kia đều ở bên trái. Khi dây đã chuyển sang B, cả bốn đinh còn lại vẫn ở bên trái. Thế nghĩa là dây chỉ đi vòng ngoài, y như vòng dây bà Hadrisk kéo căng quanh đám đinh. Dây không bao giờ vào trong, mà F lại ở bên trong. Mẩu giấy trên tường ghi: *Bắt đầu ở mép ngoài. F im lặng.*

::: {.verse}
**Quả chuông im lặng**

| Bốn chuông reo mãi quanh vòng,
| Một chuông lặng lẽ ở trong đợi chờ.
| Nghe ai cũng réo từng giờ,
| Sợi dây qua đó, làm ngơ lượn ngoài.
:::

"Thế thì bắt đầu ở F," Oliver nói. Nghĩ vậy là có lý. Nhưng sau đó chuông F có kêu lại không? Và những chuông kia có quả nào bị bỏ sót không?

## Chuyện gì xảy ra khi chuông kêu

Hai bạn áp dây vào F, sao cho cứ sang phải một ô thì lên một ô. Lúc này A và E ở bên trái, B và C ở bên phải. Hai trái, hai phải.

Hai bạn xoay dây, và chuông B kêu. Mọi chuyện ở đó chỉ diễn ra trong chớp mắt, nên ta xem thật chậm, qua ba vị trí.

![Hình 3. Dây chuyển từ F sang B. Vị trí 1 là ngay trước khi chuông kêu, vị trí 2 là lúc chuông kêu, vị trí 3 là ngay sau đó. Phần tô màu là phía bên trái.](figs/03-vi.svg)

Ở vị trí 1, dây vẫn xoay quanh F. Nửa sau của dây tiến lại gần B, và B ở bên phải. Bên trái có A và E, bên phải có B và C.

Ở vị trí 2, dây chạm F và B cùng một lúc. Đó là lúc chuông kêu. Trước lúc này dây xoay quanh F, từ lúc này trở đi dây xoay quanh B. Đúng lúc ấy có hai cây đinh nằm ngay trên dây, nên ta không đếm.

Ở vị trí 3, dây xoay quanh B, còn F nằm ở phía trước B. Nửa trước của dây tiếp tục quét sang trái, rời xa F, nên giờ F ở bên phải. Bên trái có A và E, bên phải có F và C.

Bên phải vừa mất B thì lại được F. Các đinh khác vẫn ở phía cũ. Vậy vẫn là hai trái, hai phải.

Lần nào cũng thế chăng? Dây chỉ có hai cách gặp một cây đinh. Dây xoay ngược chiều kim đồng hồ. Vì thế nửa trước của dây tiến về phía bên trái, và gặp cây đinh nào thì cây ấy vốn ở bên trái. Nửa sau tiến về phía bên phải, và gặp cây đinh nào thì cây ấy vốn ở bên phải.

| Phần dây gặp đinh mới | Trước đó đinh mới ở đâu | Sau đó đinh cũ ở đâu | Số đinh mỗi bên |
|---|---|---|---|
| nửa sau, như khi từ F sang B | bên phải | ở phía trước; nửa trước quét qua, đinh cũ thành ở bên phải | giữ nguyên |
| nửa trước, như khi từ B sang E | bên trái | ở phía sau; nửa sau quét qua, đinh cũ thành ở bên trái | giữ nguyên |

![Hình 4. Cách thứ hai để gặp một cây đinh. Dây chuyển từ B sang E. Trước đó E ở bên trái. Sau đó B ở bên trái. Phần tô màu là phía bên trái.](figs/04-vi.svg)

Trong cả hai cách, đinh cũ về đúng bên mà đinh mới vừa rời đi. Vậy mỗi lần chuông kêu, các đinh có đổi chỗ cho nhau, nhưng số đinh bên trái và số đinh bên phải thì không đổi. Cái gì giữ nguyên qua mỗi bước đi như thế thì gọi là một **bất biến**.

Nhưng chỉ có bất biến thì chưa đủ làm mọi chuông kêu. Lần bắt đầu ở mép ngoài, con số "bốn bên trái, không cây nào bên phải" cũng giữ nguyên y như thế, mà F vẫn im lặng. Vậy "hai trái, hai phải" có gì đặc biệt?

## Mỗi hướng có một cây đinh

Bây giờ ta giữ nguyên hướng của dây, không xoay. Chỉ đẩy dây ngang qua tấm ván, từ phía trên bên trái xuống phía dưới bên phải. Dây gặp từng cây đinh một, và cứ qua một cây thì bên trái lại thêm một cây.

| Đinh mà dây đang chạm | E | A | F | B | C |
|---|---:|---:|---:|---:|---:|
| Số đinh bên trái | 0 | 1 | 2 | 3 | 4 |
| Số đinh bên phải | 4 | 3 | 2 | 1 | 0 |

Ở hướng này, có đúng một cây đinh cho ta hai trái, hai phải, đó là cây thứ ba mà dây gặp. Ở hướng nào cũng vậy, miễn là theo hướng ấy dây không nằm lên hai đinh cùng lúc. Lúc nào cũng là cây thứ ba. Chỉ có điều cây nào đứng thứ ba thì còn tùy hướng.

![Hình 5. Năm sợi dây cùng một hướng. Con số cho biết có bao nhiêu đinh ở bên trái mỗi sợi. Chỉ sợi dây ở F có số 2.](figs/05-vi.svg)

## Mỗi cây đinh có một hướng

Giờ ta giữ cây đinh chứ không giữ hướng. Lấy C, ở tận cùng bên phải. Áp dây vào C sao cho cả bốn đinh kia ở bên trái, rồi xoay dây quanh C nửa vòng. Dây lại nằm đúng chỗ cũ, nhưng đầu trước và đầu sau đã đổi chỗ, nên cả bốn đinh giờ ở bên phải. Trong lúc xoay, chúng đã sang phải từng cây một: bên trái còn 4, rồi 3, rồi 2, rồi 1, rồi 0. Vậy giữa chừng phải có lúc hai trái, hai phải.

Với đinh nào cũng thế. Trước khi xoay nửa vòng, bên trái có một số đinh nào đó. Sau khi xoay, số đinh ấy lại là số đinh bên phải. Nếu trước đó bên trái có ít hơn 2 thì giờ bên trái có nhiều hơn 2, hoặc ngược lại. Mà mỗi lần con số chỉ đổi một đơn vị, nên không thể nhảy qua số 2.

![Hình 6. Dây xoay quanh C nửa vòng. Mỗi con số ghi ở đầu trước của dây, cho biết có bao nhiêu đinh ở bên trái.](figs/06-vi.svg)

Giờ thì ghép lại được rồi. Khi hai bạn đi, dây lần lượt qua mọi hướng, và giữa hai tiếng chuông lúc nào cũng có hai trái, hai phải. Đến đúng cái hướng mà C có hai trái, hai phải thì dây buộc phải tựa vào C, vì ở hướng ấy chỉ mình C được hai trái, hai phải. Với A, B, E và F cũng thế. Và nửa vòng là đủ. Bởi vì nếu theo một hướng nào đó C có hai trái, hai phải thì theo hướng ngược lại, khi đầu trước và đầu sau đổi chỗ, C vẫn có hai trái, hai phải, mà nửa vòng nào cũng đi qua một trong hai hướng ấy. Vậy cứ mỗi nửa vòng, quả chuông nào cũng đến lượt, và chẳng cần đi cũng biết.

Dù vậy hai bạn vẫn đi.

| Vị trí | Dây tựa vào | Bên trái | Bên phải |
|---:|---|---|---|
| 1 | F | A, E | B, C |
| 2 | B | A, E | C, F |
| 3 | E | A, B | C, F |
| 4 | F | A, B | C, E |
| 5 | C | A, B | E, F |
| 6 | A | B, C | E, F |
| 7 | F | B, C | A, E |

![Hình 7. Các vị trí từ 1 đến 6, mỗi vị trí vẽ cùng cây đinh của mình, phía bên trái được tô màu. Sau nửa vòng, dây lại nằm như ở vị trí 1, nhưng đầu trước và đầu sau đã đổi chỗ.](figs/07-vi.svg)

Vị trí 7 chính là vị trí 1 với đầu trước và đầu sau đổi chỗ. Nửa vòng có sáu tiếng chuông, riêng F được hai tiếng. Đến vòng thứ ba, Euclid rốt cuộc cũng chộp được đầu dây rồi ngồi luôn lên đó. Trường hợp này thì trong luật không có.

Những đường thẳng có số điểm hai bên bằng nhau giúp ta tìm kiếm giữa rất nhiều điểm, chẳng hạn các cửa hàng trên bản đồ. Cứ mỗi câu hỏi "trái hay phải?" là bỏ qua được một nửa số còn lại.

Dấu hiệu để nhận ra cách này là một đường thẳng xoay hoặc trượt. Đường ấy đi qua từng điểm một, vì thế hãy đếm xem bên trái có mấy, bên phải có mấy. Nhưng nếu chọn con số không khéo thì chẳng được bao nhiêu: với bốn trái và không cây nào bên phải, mọi thứ cũng giữ nguyên, mà ta chỉ biết về những đinh ở mép ngoài.

## Con đường đã đi

![Hình 8. Sáu bước, từ một quả chuông im lặng đến lý do vì sao chuông nào cũng kêu.](figs/08-vi.svg)

::: {.verse}
**Hai trái, hai phải**

| Trái hai, phải cũng hai cây,
| Tôi xoay suốt tối suốt ngày chẳng thôi.
| Chuông reo, đinh cũ buông rồi,
| Mỗi bên vẫn đủ một đôi chẳng rời.
|
| Hướng nào cũng một cây thôi,
| Hai bên hai cặp, là tôi ghé vào.
| Mỗi cây có hướng đón chào,
| Nửa vòng dây đến, chuông nào cũng vang.
:::

Gian bắn súng cũ đã tối. Bà Hadrisk thắp một ngọn đèn. Đèn soi sáng khắp nơi, trừ gian kho bên cạnh, vì gian kho ấy ngoặt qua lắm góc tường đến nỗi ánh sáng không theo vào được. Bà trải bản vẽ gian kho ra. Gian kho có mười hai góc. Một gian như thế cần mấy ngọn đèn, nếu đèn chỉ được đặt ở góc và không chỗ nào bị tối?

## Bí mật toán học

> Cho $S$ là một tập gồm $n\ge2$ điểm trong mặt phẳng, không có ba điểm nào thẳng hàng. Một đường thẳng có hướng xoay ngược chiều kim đồng hồ quanh một điểm của $S$ cho đến khi gặp một điểm khác của $S$. Khi đó đường thẳng xoay tiếp quanh điểm mới, và cứ như vậy. Một đường thẳng như thế gọi là **cối xay gió**, và điểm mà đường thẳng đang xoay quanh gọi là **tâm quay**.
>
> **Bất biến.** Ngay trước và ngay sau khi đổi tâm quay, số điểm ở bên trái đường thẳng là như nhau.
>
> **Định lý.** Đặt $k=\lfloor\tfrac{n-1}{2}\rfloor$. Nếu lúc đầu bên trái cối xay gió có đúng $k$ điểm, và trên đường thẳng chỉ có một điểm là tâm quay, thì mỗi điểm của $S$ đều trở thành tâm quay vô số lần.

Dấu $\lfloor\ \rfloor$ chỉ **phần nguyên** của một số: bỏ đi phần sau dấu phẩy. Với $n=5$ ta có $k=2$. Với $n=6$ ta có $k=\lfloor2{,}5\rfloor=2$, khi ấy bên trái có hai điểm, bên phải có ba.

Lý do cũng là lý do trong truyện. Ở mỗi hướng không song song với đường thẳng nào nối hai điểm của $S$, có đúng một điểm mà đường thẳng qua điểm đó có $k$ điểm ở bên trái, chính là điểm đứng thứ $k+1$. Điểm nào cũng có một hướng như vậy: nếu bên trái có $j$ điểm thì sau nửa vòng có $n-1-j$ điểm, một trong hai số này không quá $k$, số kia ít nhất là $k$, mà con số mỗi lần chỉ đổi một đơn vị.

Có một điều truyện chưa nói. Biết đâu sau mỗi tiếng chuông dây lại xoay ít hơn, ít hơn nữa, và không bao giờ đi hết một vòng? Chuyện ấy không xảy ra. Khi $n=2$, từ tiếng chuông này đến tiếng chuông sau dây xoay đúng nửa vòng. Xét $n\ge3$. Khi chuông kêu, dây nằm trên hai cây đinh. Muốn nằm lại trên đúng hai cây ấy, dây phải xoay nửa vòng quanh một trong hai cây, mà trên đường xoay như thế dây quét qua mọi đinh còn lại. Vậy một trong các đinh còn lại sẽ kêu trước. Cho nên hai tiếng chuông liền nhau ứng với hai cặp đinh khác nhau, và hướng của hai cặp cũng khác nhau, vì không có ba đinh nào thẳng hàng. Số cặp đinh là hữu hạn. Vậy giữa hai tiếng chuông, dây xoay ít nhất một góc bằng góc nhỏ nhất giữa hai hướng như thế.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bên trái và bên phải sợi dây | Đứng ở đầu sau, nhìn về đầu trước | Đếm mà không cần đo |
| Bất biến | Đinh cũ về đúng bên mà đinh mới vừa rời đi | Biết được đôi điều về một cuộc đi không có hồi kết |
| Mỗi hướng một cây đinh | Đẩy dây ngang qua ván, đến cây thứ ba | Biết dây đang tựa vào đinh nào |
| Mỗi cây đinh một hướng | Xoay nửa vòng thì 4 và 0 thành 0 và 4, từng cây một | Chứng tỏ không đinh nào bị bỏ sót |
| Bắt đầu không khéo | Bốn bên trái, không cây nào bên phải | Thấy rằng chỉ có bất biến thì chưa đủ |

## Thử nghĩ xem

1. Ở vị trí 2 trong bảng các vị trí, dây tựa vào B, bên trái có A và E. Dây gặp E. Sau đó bên trái có những đinh nào, và vì sao?
2. Trên tấm ván có bảy cây đinh, không có ba đinh nào thẳng hàng. Nên bắt đầu với mấy đinh ở bên trái? Còn nếu có sáu cây đinh thì sao?
3. Oliver bắt đầu ở F với một đinh bên trái và ba đinh bên phải. Dựa vào truyện, cậu có biết chắc rằng mọi chuông sẽ kêu không?

::: {.answers}
**Lời giải.** 1. A và B. E đang ở bên trái thì lên nằm trên dây. B đang trên dây thì sau đó nằm ở phía sau E, nên nửa sau của dây để B lại bên trái. 2. Với bảy đinh thì ba trái, ba phải. Với sáu đinh, ngoài đinh dây đang tựa còn năm đinh, nên bắt đầu với hai trái, ba phải. Ba trái, hai phải cũng tốt như vậy, vì đó vẫn là cách bắt đầu ấy với đầu trước và đầu sau đổi chỗ. 3. Không. Truyện chỉ chứng tỏ điều đó cho hai trái, hai phải. Với một trái, ba phải thì còn phải xem: đinh nào cũng có một hướng mà bên trái có đúng một đinh không? Trên tấm ván này thì có, kể cả F, nên cả năm chuông đều kêu. Trên tấm ván nhiều đinh hơn, một cây đinh ở sâu bên trong có thể không có hướng nào như thế, và khi đó chuông của cây ấy im lặng.
:::

## Ghi chú lịch sử

**Cối xay gió ở Amsterdam.** Tháng 7 năm 2011, kỳ thi Olympic Toán quốc tế diễn ra ở Amsterdam. Bài thứ hai của đề thi có một đường thẳng xoay quanh các điểm, và đề gọi đường ấy là cối xay gió. Trong đề, đường thẳng xoay theo chiều kim đồng hồ, và câu hỏi là phải bắt đầu thế nào để điểm nào cũng được dùng vô số lần. Lời giải không cần công thức nào. Bảng kết quả có 563 thí sinh. Chỉ 22 người được trọn bảy điểm ở bài này, còn 390 người không được điểm nào. Bước giúp được nhiều nhất chính là bước với những quả chuông: đừng đuổi theo đường thẳng, hãy đếm xem hai bên có gì.

*Nguồn: Olympic Toán quốc tế 2011, [đề thi ngày thứ nhất](https://www.imo-official.org/assets/documents/problems/2011/2011_eng.pdf), bài 2, và [bảng kết quả](https://www.imo-official.org/results/individual/year/2011/).*
