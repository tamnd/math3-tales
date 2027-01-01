---
title: Dây hai màu
form: 2
quote: "Sáu cái đinh, cái nào tôi cũng đã gặp tận mặt. Gặp xong cái thứ tư thì mặt tôi tím lại."
by: "Ngón tay cái bên trái của Magnus"
---

Ngón tay cái bên trái của Magnus quấn băng, và trên băng có thắt một cái nơ. Sáng nay anh đã đóng sáu cái đinh lên tấm bảng bần. Cả mùa hè Magnus đấu vật ở võ đài của khu trò chơi, nhưng ở đó đối thủ còn ôm lấy anh. Cái đinh thì buông ra.

Bây giờ anh ngồi trước tấm bảng, tay cầm một cuộn dây đỏ và một cuộn dây xanh, nghe giáo sư Abel đọc luật:

- Giữa hai cái đinh bất kỳ có một sợi dây. Magnus chọn cho từng sợi là đỏ hay xanh.
- Sau đó người ta tìm những tam giác có ba đỉnh là ba cái đinh và ba cạnh cùng một màu.
- Cứ mỗi tam giác như thế, Magnus rửa một chiếc nồi súp.

Tất cả có $\frac{6\cdot5}2=15$ sợi dây, vì mỗi cái đinh trong sáu cái có năm sợi, và mỗi sợi buộc vào hai đinh. Magnus không thích rửa nồi. Nếu khéo chọn màu thì anh phải rửa ít nhất mấy chiếc?

![Hình 1. Bên trái là tấm bảng bần với 15 sợi dây. Bên phải là tấm lưới tương ứng: dây đỏ vẽ nét liền, dây xanh vẽ nét đứt. Chỗ hai sợi dây bắt chéo nhau ở giữa thì không tính.](figs/01-vi.svg)

Lần này chuyển sang cọc và dây hầu như chẳng mất gì, vì tấm bảng vốn đã gần là một tấm lưới. Những thứ bỏ đi là độ dài của dây và các chỗ bắt chéo. Thứ giữ lại là một màu cho mỗi cặp đinh.

Bạn hãy lấy hai cây bút màu, chấm sáu điểm và tự chăng dây của mình. Bạn phải rửa mấy chiếc nồi?

## Số đúng, lý do sai

Trong D1, Chương 14, người ta lập luận thế này. Từ một cái đinh có năm sợi dây đi ra, nên ít nhất ba sợi cùng màu, chẳng hạn màu xanh. Chúng dẫn tới ba cái đinh khác. Nếu giữa ba đinh ấy có một sợi cũng xanh thì ta có một tam giác xanh. Nếu không có sợi xanh nào thì cả ba sợi giữa chúng đều đỏ, và ta có một tam giác đỏ. Vậy lúc nào cũng có một tam giác.

Oliver thuộc lòng đoạn này. Cậu bảo, lập luận ấy bắt đầu từ cái đinh nào cũng được, cho nên đinh nào cũng có tam giác của mình. Sáu cái đinh, mỗi cái cần một tam giác, mà một tam giác dùng chung được cho ba đinh. Thế thì $6:3=2$. Oliver nói: "Hai chiếc nồi", rồi cược luôn chậu bát.

Alice không nhìn vào con số. Cô nhìn cái đinh số 6 trên bảng của Magnus. Từ đó có dây đỏ đến 1 và 2, dây xanh đến 3, 4 và 5. Còn giữa 3, 4 và 5 thì toàn dây đỏ. Tam giác mà lập luận bảo phải có thì nằm ở đấy, và đinh số 6 không có phần. Thậm chí đinh số 6 không nằm trong tam giác cùng màu nào cả.

![Hình 2. Đinh số 6 có ba sợi dây xanh. Chúng dẫn tới 3, 4 và 5, nơi có tam giác đỏ, không có đinh số 6.](figs/02-vi.svg)

Như vậy lập luận kia cho một tam giác ở đâu đó, chứ không cho mỗi cái đinh một tam giác. Phép chia của Oliver cần mỗi đinh trong sáu cái có một tam giác, mà đinh số 6 thì không có. Con số của cậu vẫn có thể đúng. Nhưng lúc này cậu chưa có lý do cho nó.

## Nơi hai màu gặp nhau

Trên bảng của Magnus có ba tam giác cùng màu: 1, 2, 3 và 1, 2, 4 màu xanh, 3, 4, 5 màu đỏ. Muốn chắc chắn, phải xem đủ $\frac{6\cdot5\cdot4}6=20$ tam giác, và sang tấm bảng khác lại xem từ đầu. Ba sợi cùng màu rất khó nhận ra giữa đám dây. Alice bèn lật ngược câu hỏi: những tam giác *không* tốn chiếc nồi nào thì trông ra sao?

Chúng có hai sợi một màu và một sợi màu kia. Hãy nhìn sợi lạc màu. Sợi ấy có hai đầu, và ở đầu nào nó cũng gặp màu kia. Ở góc thứ ba thì hai sợi cùng màu gặp nhau.

![Hình 3. Hai sợi dây ở cùng một đinh làm thành một góc. Tam giác lẫn màu có hai góc lẫn màu, ở hai đầu sợi lạc màu. Tam giác đỏ không có góc nào như thế.](figs/03-vi.svg)

Hai sợi dây cùng đi ra từ một cái đinh gọi là một **góc**. Nếu một sợi đỏ, một sợi xanh thì đó là **góc lẫn màu**. Một tam giác lẫn màu có đúng hai góc lẫn màu. Một tam giác cùng màu không có góc nào. Mà muốn đếm góc lẫn màu thì chẳng cần nhìn đến tam giác. Ta đi từ đinh này sang đinh khác và làm tính nhân: ở mỗi đinh, sợi đỏ nào đi với sợi xanh nào cũng thành một góc lẫn màu.

Đây là tấm bảng của Magnus:

| Đinh | Dây đỏ | Dây xanh | Góc lẫn màu |
|:-:|:-:|:-:|:-:|
| 1 | 1 | 4 | $1\cdot4=4$ |
| 2 | 2 | 3 | $2\cdot3=6$ |
| 3 | 2 | 3 | $2\cdot3=6$ |
| 4 | 2 | 3 | $2\cdot3=6$ |
| 5 | 3 | 2 | $3\cdot2=6$ |
| 6 | 2 | 3 | $2\cdot3=6$ |

![Hình 4. Vẫn tấm bảng ấy, ghi thêm số góc lẫn màu ở từng đinh. Ở đinh 1, một sợi đỏ gặp bốn sợi xanh.](figs/04-vi.svg)

Cộng lại có $4+5\cdot6=34$ góc lẫn màu. Mỗi góc thuộc về đúng một tam giác, vì hai sợi dây của nó đã chỉ ra ba cái đinh, và mỗi tam giác lẫn màu có hai góc như thế. Vậy có 17 tam giác lẫn màu, và

$$20-17=3$$

tam giác cùng màu. Magnus cũng đã tìm ra ba, nhưng lần này không ai phải đi tìm. Mỗi cái đinh chỉ cần cho một con số.

::: {.verse}
**Sợi lạc màu**

| Hai xanh, một đỏ thành hình,
|     Đỏ kia lạc lõng một mình giữa đôi.
| Hai đầu buộc ở hai nơi,
|     Đầu nào cũng gặp một người khác màu.
|
| Góc kia hai sợi giống nhau,
|     Cùng xanh thì chẳng tính đâu, bỏ ngoài.
| Hình nào lẫn, góp đúng hai,
|     Cộng xong chia nửa, khỏi sai hình nào.
:::

## Hai chiếc nồi

Bây giờ dây chăng thế nào cũng được. Từ mỗi đinh có năm sợi đi ra. Nếu cả năm cùng màu thì có $0\cdot5=0$ góc lẫn màu. Nếu chia thành 1 và 4 thì có 4 góc, chia thành 2 và 3 thì có 6 góc. Nhiều hơn nữa thì không được. Vậy sáu cái đinh có nhiều nhất $6\cdot6=36$ góc lẫn màu, nghĩa là nhiều nhất 18 tam giác lẫn màu. Còn lại ít nhất

$$20-18=2$$

tam giác cùng màu. Chăng dây kiểu gì cũng phải rửa từ hai chiếc nồi trở lên.

Và hai chiếc thì làm được. Muốn thế, ở mỗi đinh phải có hai sợi màu này và ba sợi màu kia. Magnus nhớ đến ba cọc đối ba cọc trong chuyện sợi dây thứ mười. Anh chăng dây xanh từ mỗi đinh 1, 2, 3 đến từng đinh 4, 5, 6, còn lại chăng dây đỏ. Đinh nào cũng có hai sợi đỏ và ba sợi xanh. Phần màu đỏ là hai tam giác, mỗi bên một cái.

![Hình 5. Ba đối ba: hai tam giác đỏ tốn hai chiếc nồi. Cả 18 tam giác kia đều lẫn màu.](figs/05-vi.svg)

Vậy là Oliver nói đúng con số. Giáo sư Abel công nhận con số nhưng không công nhận lý do. Có hai chiếc nồi, ông chia cho Magnus một chiếc, Oliver một chiếc. Rửa xong còn phải phơi cái băng. Trong lúc ấy Euclid vớ được cuộn dây đỏ và kéo nó vòng quanh ba chân bàn. Thế là ba chân bàn thành đinh thứ bảy, thứ tám và thứ chín, còn tam giác này thì chẳng ai rửa nồi cho.

## Năm đinh, và nhiều hơn sáu đinh

Phép đếm này không chỉ dùng cho số sáu. Ở mỗi đinh ta chia dây thành hai phần càng đều càng tốt, cộng lại, sau đó chia đôi.

| Số đinh | Tam giác | Góc lẫn màu ở một đinh, nhiều nhất | Tam giác lẫn màu, nhiều nhất | Cùng màu, ít nhất |
|:-:|:-:|:-:|:-:|:-:|
| 5 | 10 | $2\cdot2=4$ | 10 | 0 |
| 6 | 20 | $2\cdot3=6$ | 18 | 2 |
| 7 | 35 | $3\cdot3=9$ | 31 | 4 |
| 8 | 56 | $3\cdot4=12$ | 48 | 8 |
| 9 | 84 | $4\cdot4=16$ | 72 | 12 |

Với bảy đinh, phép đếm cho $7\cdot9=63$ góc. Một nửa là 31 rưỡi, nên nhiều nhất là 31 tam giác. Và dòng nào cũng có một tấm bảng đạt đúng con số ở cột cuối, nên ở đây phép đếm không để hụt chút nào.

Dòng đầu ghi số 0, tức là ở đó phép đếm chẳng bảo đảm điều gì. Mà cũng phải thôi: với năm đinh, ta chăng vòng ngoài màu đỏ, ngôi sao bên trong màu xanh, và không có lấy một tam giác cùng màu.

![Hình 6. Năm cái đinh. Mỗi đinh có hai sợi đỏ và hai sợi xanh, cả mười tam giác đều lẫn màu.](figs/06-vi.svg)

## Bữa tiệc không cần hỏi tên

Mười người ngồi ăn tối. Người này quen người kia thì người kia cũng quen người này. Mỗi người ghi ra giấy mình quen bao nhiêu trong chín người còn lại, và tờ nào cũng ghi số 4. Không ai ghi mình quen *ai*.

Cọc là người, dây đỏ nghĩa là hai người quen nhau, dây xanh nghĩa là hai người lạ nhau. Mỗi cọc có 4 sợi đỏ và 5 sợi xanh, tức là $4\cdot5=20$ góc lẫn màu. Mười cọc có 200 góc, vậy có 100 nhóm ba người lẫn màu. Tất cả có $\frac{10\cdot9\cdot8}6=120$ nhóm ba người. Vậy có đúng 20 nhóm mà cả ba đều quen nhau hoặc cả ba đều lạ nhau. Mười tờ giấy đủ cho ta biết điều ấy, không ai phải kể một cái tên nào.

![Hình 7. Một người khách quen bốn người và lạ năm người: 20 góc lẫn màu. Mười người khách có 200 góc, tức là 100 nhóm ba người lẫn màu.](figs/07-vi.svg)

## Khi nào nên đếm góc

Khi mỗi *cặp* vật thuộc một trong hai loại, và người ta hỏi có bao nhiêu bộ ba mà cả ba cặp đều cùng loại, thì hãy nghĩ đến góc lẫn màu. Cách này được việc vì những tam giác lẫn màu, thứ ta không cần, lại để dấu ở đúng hai cái đinh. Ta đếm chúng từ các đinh, phần còn lại là thứ ta cần.

Phép đếm không cho biết những tam giác ấy nằm *ở đâu*. Và phải có đúng hai màu mới dùng được. Thêm một cuộn dây vàng thì có cả tam giác gồm một sợi đỏ, một sợi xanh và một sợi vàng. Tam giác ấy có ba góc lẫn màu chứ không phải hai, và khi đó không thể chỉ chia đôi là xong.

## Con đường đã đi

![Hình 8. Từ một tam giác ở đâu đó đến hai tam giác đếm được.](figs/08-vi.svg)

Tấm bảng vẫn treo ở đấy. Dưới cái đinh số 4 có ai viết bằng bút chì: cái này không phải lỗi của tôi.

::: {.verse}
**Hai chiếc nồi**

| Trái ba đinh, phải ba,
|     Dây đỏ quây mỗi bên.
| Dây xanh chăng ở giữa,
|     Hai nồi đã hiện lên.
|
| Đến từng đinh, ta nhân
|     Số xanh với số đỏ,
| Cộng vào, đem chia nửa,
|     Lấy hai mươi trừ nó.
:::

Quân mã, đô vật, sợi dây thứ mười, thẻ số, lá bài, cái đinh: cả sáu lần đều bắt đầu bằng một câu chuyện, và cả sáu lần cuối cùng đều còn lại cọc với dây. Trong bếp có sẵn dây, đồng xu và một cỗ bài. Ngồi ở bàn ăn, trong lúc đợi súp chín, ta làm lại được bao nhiêu trong số ấy?

## Bí mật toán học

> **Hai màu:** tô mỗi cạnh nối hai trong $n$ đỉnh bằng màu đỏ hoặc xanh. Tại đỉnh $v$, gọi $r_v$ là số cạnh đỏ. Khi đó có $n-1-r_v$ cạnh xanh.
>
> **Phép đếm:** số tam giác cùng màu bằng
>
> $$\frac{n(n-1)(n-2)}6-\frac12\sum_v r_v(n-1-r_v).$$
>
> **Lý do:** mỗi tam giác lẫn màu có đúng hai góc gồm hai màu, tam giác cùng màu không có góc nào. Tại $v$ có $r_v(n-1-r_v)$ góc như thế.
>
> **Sáu đỉnh:** mỗi tích nhiều nhất là $2\cdot3=6$, nên có ít nhất $20-18=2$ tam giác cùng màu. Ba đối ba có đúng hai.

Ký hiệu $\sum_v$ nghĩa là: cộng biểu thức phía sau theo mọi đỉnh $v$. Cách tính một thứ từ hai phía, ở các đỉnh và ở các tam giác, gọi là đếm bằng hai cách. Sáu đỉnh thì luôn có tam giác cùng màu, năm đỉnh thì chưa chắc: điều đó viết gọn là $R(3,3)=6$. Đây là số đầu tiên đáng chú ý trong các **số Ramsey**.

## Sổ tay của Alice

| Ý | Hình để nhớ | Dùng để làm gì |
|---|---|---|
| Mỗi cặp đinh một màu | Tấm bảng bần và tấm lưới | Viết "quen hoặc lạ" thành dây |
| Lập luận cho một tam giác, không phải mỗi đinh một cái | Đinh 6 và tam giác đỏ 3, 4, 5 | Không tin một con số đúng có lý do sai |
| Sợi lạc màu có hai đầu | Tam giác lẫn màu có hai dấu | Nhận ra tam giác lẫn màu từ các đinh |
| Đỏ nhân xanh | Bảng có 4, 6, 6, 6, 6, 6 | Đếm góc lẫn màu |
| Bỏ đi thứ mình không cần | 20 trừ 18 | Ra ít nhất là hai |
| Mỗi đinh chia càng đều càng tốt | Ba đối ba | Đạt tới con số hai |

## Thử nghĩ xem

1. Trên tấm bảng sáu đinh, cả năm sợi dây ở đinh 1 đều đỏ, các sợi còn lại đều xanh. Có bao nhiêu tam giác cùng màu? Hãy đếm bằng góc trước, sau đó mới nhìn.
2. Có thể chăng dây trên sáu đinh sao cho có đúng một tam giác lẫn màu không?
3. Mười bảy người viết thư cho nhau, cứ hai người thì chỉ viết về một trong ba đề tài. Hãy chứng tỏ rằng có ba người viết cho nhau về cùng một đề tài.

::: {.answers}
**Lời giải.** 1. Ở đinh 1 có $5\cdot0=0$ góc lẫn màu, ở mỗi đinh khác có $1\cdot4=4$. Cộng lại là 20, nên có 10 tam giác lẫn màu và 10 tam giác cùng màu. Nhìn vào bảng cũng thấy thế: đó là các tam giác xanh giữa năm đinh còn lại, và có đúng 10 tam giác như vậy. 2. Không. Nếu được thì cả tấm bảng chỉ có hai góc lẫn màu. Nhưng mỗi đinh có 0, 4 hoặc 6 góc, và từ các số ấy không cộng ra 2 được. 3. Chọn một người. Người ấy viết cho 16 người, mà $16=3\cdot5+1$, nên có ít nhất sáu người cùng một đề tài, chẳng hạn là dây. Nếu hai trong sáu người này cũng viết cho nhau về dây thì ta đã có ba người. Nếu không, sáu người ấy chỉ còn hai đề tài để viết cho nhau. Đó chính là sáu đinh và hai màu, nên có một tam giác cùng màu. Với mười sáu người thì không chắc còn đúng, nhưng điều này ta tạm tin mà chưa chứng minh.
:::

## Ghi chú lịch sử

**Một định lý ông không cần.** Frank Plumpton Ramsey sinh năm 1903 ở Cambridge. Tháng 12 năm 1928 ông đọc một bài trước Hội Toán học London. Bài ấy nói về logic: làm sao biết một công thức có tự mâu thuẫn hay không? Để đi tiếp, ông chứng minh vài định lý ở dọc đường, và từ đó đã lớn lên cả một ngành toán mới, gọi là lý thuyết Ramsey. Ông mất tháng 1 năm 1930, khi mới 26 tuổi, và bài viết được in trong năm ấy. Về sau nhà triết học Mellor viết rằng danh tiếng toán học của Ramsey dựa trên một định lý mà ông không cần đến. Ông chứng minh nó trên đường đi tới một đích khác, và nay ta biết cái đích ấy không ai tới được.

*Nguồn: MacTutor History of Mathematics, "Frank Plumpton Ramsey".*

**Từ một tam giác đến mọi tam giác.** Công thức dùng các góc là của A. W. Goodman. Năm 1959 ông viết về người quen và người lạ ở một bữa tiệc bất kỳ, với số khách tùy ý, và chỉ ra ít nhất có bao nhiêu nhóm ba người cùng một kiểu. Năm 1972 Schwenk gộp ba trường hợp của công thức ấy thành một. Câu hỏi 3 là bài thứ tư trong đề thi Olympic Toán học Quốc tế năm 1964. Đề bài không cho biết ba đề tài là gì, và cũng không nhắc đến dây.

*Nguồn: MathWorld, "Goodman's Formula"; đề thi Olympic Toán học Quốc tế 1964.*
