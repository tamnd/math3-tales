---
title: Sáng hôm sau bữa tiệc
form: 2
quote: "Cái chổi chẳng có ai bắt cặp, mà nó lại là đứa duy nhất đang nhảy."
by: "Bác thư ký, sáng hôm sau"
---

Chủ nhật đại sảnh yên ắng, dưới sàn còn vụn bánh. Ba bà cô đã đi chuyến xe đầu tiên, còn ông anh họ ngủ quên mất chuyến ấy. Tấm bảng với những dải ruy băng vẫn dựng cạnh tường, bên cạnh có một bộ bài, mấy mảnh giấy và một cái khay từ nhà bếp. Bác thư ký dán một tờ thông báo: *Ai quét sảnh thì được chơi.*

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: cặp đấu với lính gác

Đây là ba hình vẽ. Trong hai hình đầu, chữ cái là người và con số là việc. Hình thứ ba chỉ có người, năm người thành một vòng. Mỗi đường nối cho biết ai có thể đi với ai. Bạn muốn có càng nhiều cặp càng tốt, và không chấm nào được ở trong hai cặp. Bạn cũng muốn dùng càng ít lính gác càng tốt, nhưng đường nào cũng phải có lính gác ở ít nhất một đầu.

::: {.play #pairs-guards}
![Hình 1. Ba hình vẽ.](figs/01-vi.svg)

**Trong những hình nào bạn tìm được số cặp bằng số lính gác?** Hãy đoán trước. Sau đó chọn một hình, buộc các cặp, rồi đặt lính gác.

Trên giấy thì làm thế này. Chép lại một hình, đặt một que diêm lên mỗi đường là một cặp. Đặt một hạt đậu lên mỗi chấm có lính gác. Làm đến khi không bớt được hạt đậu nào và không thêm được que diêm nào, rồi tự hỏi liệu có còn cách nào tốt hơn không.
:::

Nếu số cặp bằng số lính gác thì bạn đã xong, và không ai cần kiểm tra lại nữa. Nếu hai số khác nhau thì có thể vì hai lý do. Có khi bạn tìm chưa đủ lâu. Cũng có khi hai số ấy không bao giờ gặp nhau. Lời giải ở cuối phần câu đố.

### Thí nghiệm thứ hai: mười ba chồng bài

Lấy một bộ bài $52$ lá, xáo lên rồi chia thành mười ba chồng bốn lá. Bây giờ hãy rút từ mỗi chồng *một* lá, sao cho trên tay có một con át, một con hai, một con ba, cứ thế đến con K, mỗi giá trị đúng một lần. Chất của lá bài không quan trọng. Trước khi làm, hãy nói xem bạn nghĩ việc này thành công có thường không: hiếm khi, hai lần được một, hay lần nào cũng được?

![Hình 2. Ba trong mười ba chồng bài. Chồng ở giữa có hai con bảy.](figs/02-vi.svg)

Lần nào cũng được, và không cần may mắn. Các chồng bài là người, các giá trị là việc. Lấy một nhóm chồng bất kỳ, chẳng hạn năm chồng. Trong đó có $5\cdot4=20$ lá. Cả bộ bài chỉ có bốn lá cùng một giá trị, nên trong hai mươi lá có ít nhất năm giá trị. Cũng như vậy, $h$ chồng bao giờ cũng có ít nhất $h$ giá trị. Không nhóm chồng nào thiếu, và phần còn lại là việc của định lý Hall.

Nếu bị kẹt thì không cần làm lại từ đầu. Hãy tìm một chuỗi như trong đêm ông chủ cối xay đến: chồng A trả lại con bảy và lấy con K, chồng B trả lại con K của mình, cứ thế cho đến khi có chồng nhận được một giá trị còn trống.

Khi đã có mười ba lá, hãy xếp riêng ra. Bây giờ còn mười ba chồng ba lá, và mỗi giá trị còn ba lá. Lập luận ấy lại dùng được, rồi dùng được lần nữa. Cuối cùng cả bộ bài nằm thành bốn hàng, và hàng nào cũng có đủ mười ba giá trị.

### Thí nghiệm thứ ba: thìa và cốc

Bạn cần bốn cái thìa, bốn cái cốc và tám mảnh giấy. Thìa mang tên A, B, C, D, cốc mang số từ $1$ đến $4$. Ghi ý thích của từng cái lên giấy, thích nhất ghi trước.

| Thìa | Ý thích | Cốc | Ý thích |
| --- | --- | --- | --- |
| A | 4, 2, 1, 3 | 1 | B, D, C, A |
| B | 2, 1, 3, 4 | 2 | A, D, B, C |
| C | 2, 1, 3, 4 | 3 | B, A, D, C |
| D | 1, 4, 2, 3 | 4 | C, D, A, B |

Đầu tiên thìa gõ cửa. Mỗi cái thìa còn nằm trên bàn thì vào cái cốc nó thích nhất trong số những cốc chưa đuổi nó ra. Nếu trong cốc có hai cái thìa thì cốc giữ cái nó thích hơn, cái kia trở lại bàn. Ghi lại xem cuối cùng thìa nào ở cốc nào. Sau đó dọn bàn và làm lại, nhưng lần này cốc đi hỏi, và bạn đặt cái cốc cạnh cái thìa mà nó thích nhất.

Cuối cùng hãy cộng thứ bậc. Được điều thích nhất thì tính $1$, điều thứ hai tính $2$, cứ thế tiếp. Cộng bốn số của thìa, rồi cộng bốn số của cốc. Nếu thìa gõ cửa thì tổng nào nhỏ hơn?

![Hình 3. Ai gõ cửa? Tổng thứ bậc trong hai cách.](figs/03-vi.svg)

Nếu thìa gõ cửa, ta được A4, B2, C3 và D1. Tổng của thìa là $1+1+3+1=6$, của cốc là $3+3+4+2=12$. Nếu cốc gõ cửa, ta được A2, B1, C4 và D3, và bây giờ thìa có $12$ còn cốc có $6$. Lần nào cũng chỉ cần sáu câu hỏi. Bây giờ hãy viết những ý thích khác rồi chơi lại. Bên gõ cửa không bao giờ bị thiệt vì việc ấy, dù trên giấy ghi gì.

## Câu đố

Mấy câu đầu dễ. Đến hai câu cuối thì hãy ngồi xuống ghế băng.

1. Một bàn cờ có $64$ ô. Có người cưa mất hai góc đối nhau. Có thể phủ kín $62$ ô còn lại bằng $31$ quân đô-mi-nô không, nếu mỗi quân che hai ô cạnh nhau? Lính gác nào cho ta thấy câu trả lời?
2. Trong một bảng bốn hàng bốn cột, các số một nằm như sau: hàng 1 ở cột 2, hàng 2 ở mọi cột, hàng 3 ở cột 2 và cột 4, hàng 4 ở cột 4. Chọn được nhiều nhất bao nhiêu số một, nếu không hai số nào được cùng hàng hay cùng cột? Hãy chứng minh rằng không thể có nhiều hơn.
3. Mười hai người muốn giúp chín việc. Mỗi người biết đúng ba việc, và mỗi việc có đúng bốn người biết. Hãy chứng minh rằng cả chín việc có thể làm cùng một lúc.
4. Oliver thấy cặp nào trống là lấy, cho đến khi không thêm được cặp nào nữa, và cậu có mười cặp. Cách tốt nhất có nhiều nhất bao nhiêu cặp? Ít nhất bao nhiêu cặp?
5. Mọi ca sĩ đều có cùng một thứ tự ý thích. Những người đệm thì thích sao cũng được. Có bao nhiêu kế hoạch ổn định? Nếu có năm ca sĩ và ca sĩ gõ cửa thì có bao nhiêu câu hỏi?
6. Trong một nhóm bạn không có vòng nào cả, kể cả vòng ba người. Hãy chứng minh rằng có không quá một cách xếp tất cả vào những chiếc thuyền hai người.
7. Mười nhạc công ở Hình 5 của truyện trước đã ra hồ, mỗi người ngồi với người đối diện. Bây giờ họ muốn đi lần nữa, và không ai muốn ngồi với người cũ. Có phải ai cũng có thuyền không?

::: {.answers}
**Lời giải.**

1. Không. Hai góc đối nhau cùng màu, chẳng hạn màu đen. Vậy còn $32$ ô trắng và $30$ ô đen. Quân đô-mi-nô nào cũng che một ô đen, nên đặt lính gác lên mỗi ô đen là canh được mọi quân có thể có. Có $30$ lính gác thì có nhiều nhất $30$ quân.
2. Ba số, chẳng hạn hàng 1 với cột 2, hàng 2 với cột 1, hàng 4 với cột 4. Hàng 2, cột 2 và cột 4 chứa mọi số một. Đó là ba lính gác cho ba cặp, nên không thể có nhiều hơn.
3. Lần này việc đi tìm người. Ở một nhóm $j$ việc có $4j$ đầu đường. Mỗi người chiếm nhiều nhất ba đầu, nên những việc ấy có ít nhất $4j/3$ người biết, tức là ít nhất $j$ người. Không nhóm việc nào thiếu, và theo định lý Hall thì mỗi việc có một người riêng.
4. Nhiều nhất hai mươi, vì mỗi cặp của cách tốt nhất dùng ít nhất một trong hai mươi bàn tay mà Oliver đã lấy. Ít nhất mười, vì cách của chính cậu cũng là một cách.
5. Một. Người đệm mà mọi ca sĩ thích nhất sẽ được ca sĩ mà mình quý nhất, nếu không thì hai người ấy sẽ bỏ đi với nhau. Gạch cả hai ra rồi xét người đệm kế tiếp cũng như vậy. Năm ca sĩ hỏi $5+4+3+2+1=15$ câu, vì sau mỗi vòng có thêm đúng một người đệm có đôi.
6. Nếu có người không có bạn nào thì không có cách nào cả. Nếu không thì có người chỉ có đúng một bạn: hãy đi từ người này sang bạn của người ấy mà không quay lại, và vì không có vòng nên đường đi phải dừng ở đâu đó. Người ở cuối đường không được chọn, phải lên thuyền với người bạn duy nhất. Hai người chèo đi, và trong nhóm còn lại cũng không có vòng nào. Vậy không lúc nào ta được chọn cả.
7. Không. Bỏ năm đường của chuyến đầu đi thì còn hai vòng năm người, một vòng ngoài và một vòng trong. Năm là số lẻ, nên mỗi vòng có một người ở lại trên bờ. Nhiều nhất là bốn thuyền ra hồ.

**Thí nghiệm thứ nhất.** Ở hình thứ nhất có thể được bốn cặp và bốn lính gác, chẳng hạn các cặp A2, B1, C4, D3 và lính gác ở B, D, 2, 4. Ba người A, C, E chỉ biết việc 2 và việc 4, nên một người trong họ phải dư ra. Ở hình thứ hai có thể được năm cặp và năm lính gác: A2, B1, C4, D5 và E3, lính gác đứng ở mỗi chữ cái. Ở vòng năm người thì được hai cặp, nhưng cần ba lính gác. Hai số ấy không bao giờ gặp nhau, vì vòng có năm người, mà năm là số lẻ.
:::

## Sổ tay của cả chương

| Truyện | Câu hỏi | Ta ghi gì ra giấy | Nhờ đó chứng minh được gì | Cẩn thận |
| --- | --- | --- | --- | --- |
| 1 | Có thể có bao nhiêu cặp? | Các cặp, và lính gác cho mọi đường | Hai số bằng nhau thì cả hai đều tốt nhất | "Không thêm được nữa" chưa phải là nhiều nhất |
| 2 | Có phải ai cũng có việc? | Một nhóm có quá ít việc | Một dòng cho bác thư ký, và theo Hall thì không có vật cản nào khác | Phải đúng với *mọi* nhóm |
| 3 | Bao nhiêu người dư ra? | Nhóm thiếu nhiều nhất và số việc còn thiếu | Số lính gác bằng số cặp | Cần có hai phía |
| 4 | Làm sao thêm được một cặp? | Một chuỗi nối hai đầu còn trống | Theo Berge, hết chuỗi thì không có ghép cặp lớn hơn | Đèn lồng có thể bỏ sót chuỗi nếu có vòng lẻ |
| 5 | Kế hoạch có bền không? | Danh sách ý thích | Bên gõ cửa đi xuống, bên kia đi lên | Hai bên không được như nhau |
| 6 | Nếu không có hai phía thì sao? | Người đi dạo và các nhóm lẻ | Lại một dòng, và theo Tutte đó là vật cản duy nhất | Một nửa điều này ta tạm tin |

::: {.verse}
**Điều bác thư ký đã ghi**

| Đủ đôi thì cứ ghi vào,
| Còn như không thể, vì sao phải bày.
| Ba người hai việc là đây,
| Một dòng là đủ, khỏi xoay cả tuần.
|
| Bác đi, ba nhóm tần ngần,
| Nhóm nào cũng lẻ, ai cần cứ coi.
| Nhún vai đâu phải là lời,
| Viết xong lý lẽ, bác ngồi đợi khô.
:::

## Cánh cửa tiếp theo

Buổi chiều bác thư ký gỡ ruy băng khỏi tấm bảng và cuộn lại theo thứ tự dài ngắn. Mười một năm bác chưa hề dùng con dấu thứ hai, vậy mà trong một tuần bác đã lấy ra ba lần, lần nào cũng có một lý do viết vừa một dòng. Bác đang nghĩ đến chuyện xin thêm con dấu thứ ba, khắc chữ HÃY HỎI ALICE.

Đúng lúc ấy có người đẩy một cái thang qua cửa. Sau cái thang là các bác thợ sơn với mười một thùng sơn. Phải sơn đại sảnh, sơn cầu thang và sơn phòng đọc sách, nhưng chỗ đang sơn thì không quét được, mà chỗ đang quét thì không đánh véc-ni được. Bác thư ký lấy một tờ giấy mới, chấm mỗi việc một chấm, và nối hai chấm nếu hai việc không được làm cùng lúc. Trông giống hệt tấm bảng hôm thứ Hai.

![Hình 4. Một tờ giấy mới. Mỗi đường nối hai việc cản trở nhau.](figs/04-vi.svg)

"Vẫn là hình ấy," Oliver nói, "nhưng lần này mỗi đường là một cuộc cãi nhau."

Cả tuần một đường nối đưa hai bên lại với nhau. Bây giờ nó nói điều ngược lại. Hai đỉnh có cạnh nối thì phải tách nhau ra. Vậy cần bao nhiêu màu?
