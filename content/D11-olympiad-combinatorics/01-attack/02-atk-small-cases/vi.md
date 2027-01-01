---
title: Cọc trên vòng tròn
form: 2
quote: "Tôi đi khắp cái vòng này rồi mà vẫn chưa hết việc."
by: "Một sợi dây"
---

Dưới chân chiếc vòng có một đống phấn, viên nào cũng mòn chỉ còn bằng móng tay. Đã có rất nhiều người đứng đếm ở đây. Chiếc vòng bằng gỗ, cao bằng cánh cửa, phía sau áp một tấm bảng tròn màu trắng. Trên vành cắm mười cái cọc. Ông chủ phố vừa kéo căng sợi dây cuối cùng thì đánh rơi mũ ra sau bảng, và đang thò cánh tay dài ngoằng vào mò. Trên tấm thẻ bên cạnh ghi:

*Mười cái cọc cắm trên vành. Từ mỗi cọc có một sợi dây căng thẳng đến từng cọc khác. Bên trong vòng, không có ba dây nào cùng đi qua một điểm. Hỏi các sợi dây chia tấm bảng thành bao nhiêu mảnh?*

Mảnh nào cũng được tính, kể cả những mảnh mỏng nằm giữa dây ngoài cùng và vành gỗ. Ở ngay chân cọc thì nhiều dây chụm lại một chỗ, điều đó không sao.

![Hình 1. Chiếc vòng với mười cái cọc và tất cả các sợi dây.](figs/01-vi.svg)

Muốn thử, bạn hãy úp một cái đĩa lên giấy, vẽ theo mép, chấm mười chấm trên đường tròn rồi lấy thước kẻ nối lại. Sau đó đếm số mảnh hai lần. Hai lần có ra cùng một số không?

## Phấn đỏ và phấn xanh

Dưới tấm thẻ còn ghim những đáp án cũ: 249, 251, 254, 260. Số nào cũng do đếm mà có, và nét chữ nào trông cũng chắc như đinh đóng cột.

Oliver muốn đếm cẩn thận hơn. Cậu đánh số từng mảnh, lần đầu bằng phấn đỏ. Đến mảnh 83, cậu phát hiện mình có hai mảnh số 57. Cậu lau sạch bảng, lấy phấn xanh làm lại, đi hết một vòng sát vành rồi mới tiến dần vào trong. Lần này cậu đếm được đến cùng, và ra 252. Alice đếm lại, ra 255. Giáo sư Abel nhận xét rằng một con số mỗi lần đếm lại ra một khác thì coi như chưa đếm được.

Cách làm ấy không sai, và hỏng vì một lẽ đơn giản: có quá nhiều mảnh, lắm mảnh mỏng như sợi tóc, và nếu kết quả sai cũng chẳng ai biết. Oliver ghim số 252 cạnh những số kia, ghi cả lý do vào đó.

Alice đọc lại tấm thẻ. Đề hỏi mười cái cọc. Nhưng không có chữ nào bảo phải *bắt đầu* từ mười. Cô tháo hết dây và nhổ chín cái cọc ra.

## Bớt cọc đi

Một cọc thì không có dây, tấm bảng còn nguyên một mảnh. Hai cọc thì có một dây và hai mảnh. Ghi những điều như thế ra giấy trông hơi ngớ ngẩn, và cô cứ ghi. Rồi đến ba cọc, bốn cọc, năm cọc. Lần nào cũng vậy, Alice đếm một lượt, Oliver đếm một lượt, xong cả hai mới nói cho nhau biết con số.

![Hình 2. Một, hai, ba, bốn và năm cọc. Bạn có thể tự đếm số mảnh.](figs/02-vi.svg)

| Số cọc | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Số mảnh | 1 | 2 | 4 | 8 | 16 |

Cùng một bài toán, cùng luật lệ, nhưng con số trong đề nhỏ hơn: người ta gọi đó là một **trường hợp nhỏ**. Xếp mấy trường hợp nhỏ cạnh nhau thì được một cái bảng. Ta viết $R(5)=16$ để nói "năm cọc thì có mười sáu mảnh", và $R(10)$ là con số tấm thẻ cần.

Nhìn bảng này chẳng ai phải nghĩ lâu. Số sau gấp đôi số trước, cứ như mỗi cái cọc mới lại chẻ đôi mọi mảnh cũ. Vậy sáu cọc phải được $32$, tiếp theo là $64$, $128$, $256$, và mười cọc là $512$.

Năm trường hợp đều khớp. Trường hợp thứ sáu thì Oliver tin chắc đến nỗi viết luôn số $32$ bằng mực. Alice không có ý kiến gì về con số ấy. Nhưng cô vẫn cắm cái cọc thứ sáu và căng dây, vì muốn thử một điều mình đoán thì phải thử ở trường hợp mình chưa dùng đến khi đoán. Trước khi đọc tiếp, bạn hãy tự vẽ sáu cọc, sao cho không có ba dây nào cùng đi qua một điểm, rồi đếm xem.

## Ba mươi mốt

![Hình 3. Sáu cọc. Mỗi mảnh có một số.](figs/03-vi.svg)

Được $31$. Oliver đổi màu phấn đếm lại, vẫn $31$. Cậu cúi nhìn dưới chân bảng. Cậu lần trong túi áo. Cậu tháo một chiếc giày ra dốc ngược, rơi ra ba hạt cát, nhưng không có mảnh bảng nào. Cậu dời mấy cái cọc sang chỗ khác rồi đếm thêm lần nữa, và vẫn là $31$.

::: {.verse}
**Tìm mảnh thứ ba mươi hai**

| Đếm xuôi, lại đếm ngược,
| Phấn đỏ, tiếp phấn xanh.
| Mảnh cuối đi đâu mất
| Mà trốn kỹ như ranh?
|
| Cậu lần trong túi áo,
| Dốc cả chiếc giày ra.
| Có ba hạt cát nhỏ,
| Mảnh kia vẫn vắng nhà.
:::

Ở chiếc vòng bên cạnh, một bà khách cắm sáu cọc cách đều nhau cho đẹp mắt. Bà đếm được $30$. Hóa ra số mảnh còn tùy vào chỗ cắm cọc? Abel đặt ngón tay vào giữa tấm bảng của bà. Ở đó có ba sợi dây dài cùng đi qua một điểm. Bà nhích một cái cọc sang bên một chút, ba sợi dây rời nhau ra, và giữa chúng hé ra một tam giác nhỏ. Đó chính là mảnh bà còn thiếu.

![Hình 4. Bên trái, sáu cọc cách đều nhau, ba dây gặp nhau ở chính giữa. Bên phải, một cọc đã dời chỗ và một mảnh nhỏ hé ra.](figs/04-vi.svg)

Thì ra câu lạ tai trên tấm thẻ có mặt là vì thế. Nếu có ba dây cùng đi qua một điểm thì số mảnh sẽ khác. Nếu không có, sáu cọc cho $31$ mảnh, cắm ở đâu cũng vậy.

Số $32$ viết bằng mực ở lại trên tường, kèm dòng chữ: "Năm lần đúng, rồi sai. Vì sao phải gấp đôi thì tôi chưa bao giờ biết." Đừng coi thường mảnh giấy ấy. Bao nhiêu trường hợp khớp với điều ta đoán cũng được, trường hợp tiếp theo vẫn có thể không khớp. Cái còn thiếu là một lý do.

## Thêm hai cột

Bảng chỉ có hai dòng thì kể được quá ít. Alice kẻ lại bảng, và lần này ghi luôn những gì khác đếm được trên mấy chiếc vòng: có bao nhiêu dây, và bên trong vòng có bao nhiêu chỗ hai dây cắt nhau.

| Số cọc | Số dây | Số giao điểm | Số mảnh |
|---:|---:|---:|---:|
| 1 | 0 | 0 | 1 |
| 2 | 1 | 0 | 2 |
| 3 | 3 | 0 | 4 |
| 4 | 6 | 1 | 8 |
| 5 | 10 | 5 | 16 |
| 6 | 15 | 15 | 31 |

Hãy dừng ở hàng cuối, rồi nhìn lên hàng ngay trên nó. $15+15+1=31$, và $10+5+1=16$. Hàng nào cũng thế: số mảnh bằng số dây cộng số giao điểm, cộng thêm một.

Đây là dự đoán thứ hai, và dự đoán thứ nhất lúc đầu trông cũng ổn y như vậy. Lần này hai bạn hỏi ngay: vì sao?

Hãy lấy tấm bảng chưa có dây. Nó là một mảnh. Giờ ta căng từng sợi một. Sợi dây mới chạy từ cọc này sang cọc kia, dọc đường cắt vài sợi cũ, chẳng hạn ba sợi. Ba giao điểm chia sợi dây mới thành bốn đoạn. Mỗi đoạn chạy xuyên qua một mảnh và tách mảnh ấy làm hai. Vậy có thêm bốn mảnh: một mảnh là nhờ bản thân sợi dây, ba mảnh kia nhờ ba giao điểm trên dây.

![Hình 5. Sợi dây mới cắt ba sợi cũ. Dây chạy qua bốn mảnh, và mỗi mảnh bị tách làm hai.](figs/05-vi.svg)

Thay số ba bằng số nào thì lý lẽ cũng như vậy. Câu lạ tai trên tấm thẻ lại cần đến ở đây: nếu sợi dây mới đi qua một giao điểm cũ thì sẽ gặp hai dây cùng một lúc, và ở đó chỉ tách thêm được một mảnh. Khi căng xong tất cả, mỗi sợi dây và mỗi giao điểm đã góp đúng một mảnh. Lý do là thế, và lý do này không cần biết có bao nhiêu cái cọc.

::: {.verse}
**Đếm mà không cần đếm**

| Bảng còn chưa mắc sợi nào
| Là nguyên một mảnh, ghi vào đầu tiên.
| Mỗi dây nối cọc hai bên
| Tách thêm một mảnh, viết lên thẳng hàng.
| Chỗ nào hai sợi cắt ngang
| Lại thêm một mảnh, ghi sang bên này.
| Đếm dây, đếm chỗ cắt dây,
| Cộng thêm số 1, được ngay số cần.
:::

## Bây giờ mới đến mười cọc

Mười cái cọc được cắm trở lại. Không ai cầm đến phấn.

*Số dây.* Mười cọc, cọc nào cũng có chín dây. Đếm như vậy thì mỗi dây bị đếm ở cả hai đầu, nên có $10\cdot9:2=45$ dây.

*Số giao điểm.* Đếm trên bảng thì lại khổ như lúc đầu. Nhưng một giao điểm do những gì làm nên? Do hai sợi dây, mà hai dây thì có bốn đầu, nằm ở bốn cọc khác nhau. Bây giờ hỏi ngược lại: chọn bốn cọc bất kỳ thì sao? Có ba cách nối bốn cọc ấy thành hai dây. Ở hai cách, hai dây nằm cạnh nhau. Ở cách thứ ba, mỗi dây nối hai cọc đối diện, và hai dây cắt nhau. Vậy cứ chọn bốn cọc thì được một giao điểm, không hơn.

![Hình 6. Vẫn bốn cọc ấy, nối thành hai dây theo ba cách. Chỉ một cách có giao điểm.](figs/06-vi.svg)

Thế thì có bao nhiêu cách chọn bốn cọc trong mười cọc? Cọc thứ nhất có $10$ cách chọn, cọc thứ hai $9$, rồi $8$, rồi $7$. Nhưng thứ tự không quan trọng, mà vẫn bốn cọc ấy có thể lấy theo $4\cdot3\cdot2\cdot1=24$ thứ tự. Vậy số cách chọn là

$$\frac{10\cdot9\cdot8\cdot7}{24}=210 .$$

Với sáu cọc, phép tính này cho $6\cdot5\cdot4\cdot3:24=15$, đúng như trong bảng. Tấm thẻ đã có lời giải:

$$R(10)=1+45+210=256 .$$

Trong những đáp án cũ trên tường không có số nào đúng, dù $251$, $252$, $254$ và $255$ cũng suýt soát. Ông Talbrisk đã lấy lại được mũ, trên mũ vướng hai sợi mạng nhện. Ông cầm phấn đánh một dấu thật to cạnh chiếc vòng.

## Khi nào nên lập bảng

Loại thẻ này nhận ra được nhờ con số trong đề. Trong đó có số mười, hay số một trăm, mà thay bằng số hai thì câu hỏi vẫn có nghĩa. Khi ấy ta làm cho con số nhỏ lại, đếm thật cẩn thận, và ghi nhiều hơn những gì đề hỏi. Mảnh thứ ba mươi mốt và hai cột ghi thêm đã kể về câu đố này nhiều hơn mọi lần đếm với mười cọc.

Cái bảng không làm được gì thì ta cũng đã thấy. Từ bảng ta chỉ có được một điều để đoán. Năm con số gấp đôi nhau chẳng hứa gì về số thứ sáu, và mười nghìn con số cũng chẳng hứa gì về số tiếp theo. Ai tìm lý do mà chưa ra thì trong tay mới có một điều dự đoán, và nên gọi đúng tên như thế.

## Con đường đã đi

![Hình 7. Từ một con số quá lớn đến một lý do.](figs/07-vi.svg)

Bên kia phố có tiếng chuông. Mười đứa trẻ đang chạy quanh một vòng ghế đẩu. Một cậu bé cầm que kem kể với bất cứ ai chịu nghe rằng cuối cùng chỉ một đứa được ngồi lại, và có thể biết trước là đứa nào. Cậu có một cái bảng, và quy luật trong bảng chưa sai lần nào. Nhưng nếu một quy luật cứ đúng mãi, thì làm sao biết được rằng nó luôn luôn đúng?

## Bí mật toán học

> **Trường hợp nhỏ:** nếu trong đề có một con số lớn, hãy giải trước với $1$, $2$, $3$ và tiếp nữa, giữ nguyên luật. Mỗi trường hợp đếm hai lần, rồi ghi đáp án vào bảng. Quy luật nhìn thấy trong bảng mới là **điều dự đoán**. Hãy thử dự đoán ấy ở một trường hợp chưa dùng đến, và đi tìm lý do.
>
> **Chiếc vòng:** trên vòng có $n$ cọc, hai cọc nào cũng được nối bằng một dây thẳng, và bên trong không có ba dây nào cùng đi qua một điểm. Khi đó
>
> $$\text{số mảnh}=1+\text{số dây}+\text{số giao điểm}.$$
>
> **Tính ra số:** có $\dfrac{n(n-1)}{2}$ dây và $\dfrac{n(n-1)(n-2)(n-3)}{24}$ giao điểm. Với $n=1,\dots,7$ ta được $1, 2, 4, 8, 16, 31, 57$ mảnh, và với $n=10$ ta được $256$.

Trong phân số thứ hai, hãy đọc $n$ là số cách chọn cọc thứ nhất, $n-1$ là số cách chọn cọc thứ hai, và cứ thế. Số $24$ là số thứ tự của bốn cọc. Khi có ít hơn bốn cọc thì một trong các thừa số bằng $0$, nên không có giao điểm nào, đúng như phải thế.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Trường hợp nhỏ | Chín cái cọc bị nhổ ra | Nhìn được cả câu đố bằng mắt mình |
| Lập bảng | 1, 2, 4, 8, 16 | Tìm ra điều để dự đoán |
| Thử ở trường hợp mới | Số 32 bằng mực, số 31 trên bảng | Sớm biết mình đoán sai |
| Ghi thêm cột | Số dây và số giao điểm | Thấy con số được ghép từ những gì |
| Lý do | Sợi dây mới chạy qua bốn mảnh | Chắc chắn cho mọi trường hợp, kể cả số lớn |
| Điều kiện trong đề | Ba dây qua chính giữa, 30 mảnh | Hỏi xem câu lạ tai ấy để làm gì |

## Thử nghĩ xem

1. Bảy cọc thì có bao nhiêu mảnh? Hãy tính mà không vẽ, rồi vẽ trên một tờ giấy lớn và đếm xem quy tắc của Alice có đúng không.
2. Cọc thứ sáu mang đến năm sợi dây mới. Trên cả năm dây ấy có bao nhiêu giao điểm? Dùng các con số này kiểm tra xem vì sao số mảnh tăng từ $16$ lên $31$.
3. Nếu kéo dài các sợi dây ra ngoài vòng thì bên ngoài có thêm những chỗ cắt nhau. Số mảnh bên trong có đổi không?

::: {.answers}
**Lời giải.** 1. Có $7\cdot6:2=21$ dây và $7\cdot6\cdot5\cdot4:24=35$ giao điểm, nên có $1+21+35=57$ mảnh. 2. Trước đó có $5$ giao điểm, bây giờ có $15$, vậy mười giao điểm nằm trên các dây mới. Năm dây và mười giao điểm thêm vào $15$ mảnh, và $16+15=31$. 3. Không. Chỉ những giao điểm bên trong mới chia sợi dây thành các đoạn chạy qua những mảnh của tấm bảng.
:::

## Ghi chú lịch sử

**Đúng bốn mươi lần.** Ở thế kỷ 18, Leonhard Euler để ý đến quy tắc "một số nhân với chính nó, cộng số ấy, cộng $41$". Số $0$ cho $41$, số $1$ cho $43$, số $2$ cho $47$, toàn là số nguyên tố, tức là những số chỉ chia hết cho $1$ và cho chính mình. Cứ thế đến số $39$, được bốn mươi số nguyên tố khác nhau liền một mạch. Nhưng với số $40$ thì $40\cdot40+40+41=41\cdot41$, và đây không phải số nguyên tố. Các trường hợp nhỏ đúng bốn mươi lần rồi mới hỏng lần đầu.

*Nguồn: [MathWorld, Prime-Generating Polynomial](https://mathworld.wolfram.com/Prime-GeneratingPolynomial.html); trường hợp số 40 do chúng tôi tự tính.*

**Một danh sách kèm lời dặn.** Có một bộ sưu tập rất lớn gồm các dãy số, tên là On-Line Encyclopedia of Integer Sequences. Số mảnh trên chiếc vòng của chúng ta nằm trong đó, mang mã A000127. Một lời ghi ở trang ấy nhắc rằng đoạn đầu của dãy dễ làm người ta hiểu lầm: với sáu điểm, số mảnh kém $2^5$ đúng một, còn với mười điểm lại đúng bằng $2^8$. Vậy là dãy số gấp đôi còn trở lại một lần nữa, cứ như chưa có chuyện gì xảy ra.

*Nguồn: [OEIS, A000127](https://oeis.org/A000127).*
