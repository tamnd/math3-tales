---
title: Hàng xóm trên sàn gạch
form: 2
quote: "Tôi không ghét gì bác Mười Lăm. Nhưng sang bác ấy xin tí muối thì ngại lắm."
by: "Phiếu số 2, nói về viên gạch bên cạnh"
---

Cứ mỗi vụ cãi nhau là một chiếc kẹp quần áo. Bà Jorlisk, người giữ áo ở Phố Thách Đố, tin rằng các con số cũng giống khách khứa: hai vị cách nhau xa quá thì đừng xếp ngồi cạnh, kẻo thế nào cũng có chuyện. Vậy nên khi mười sáu tấm phiếu ướt nằm phơi trên mười sáu viên gạch trước lò sưởi, bà quỳ xuống lần theo từng viên, tay cầm hộp kẹp, hễ thấy hai hàng xóm không hợp nhau là đặt vào giữa một chiếc. Bà dùng hết hai mươi ba chiếc.

Các phiếu mang số từ $1$ đến $16$, mỗi viên gạch một phiếu. Hàng xóm là hai viên gạch có chung một cạnh. Hai viên chỉ chạm nhau ở góc thì không tính, vì ở góc, bà Jorlisk bảo, ai cũng có thể quay mặt đi chỗ khác. Hai hàng xóm hợp nhau nếu hai số chênh nhau $1$ hoặc $2$. Chênh từ $3$ trở lên là cãi nhau.

![Hình 1. Các phiếu lúc vừa vớt khỏi xô. Chiếc kẹp màu cam nằm trên những cạnh mà hai hàng xóm chênh nhau từ 3 trở lên. Chỉ có 15 và 16 là hợp nhau.](figs/01-vi.svg)

Bà Jorlisk muốn sàn nhà không còn chiếc kẹp nào. Phiếu thì còn đổi chỗ được, bà nói, chứ khách thì chịu.

Trước khi đọc tiếp, bạn hãy xé một tờ giấy thành mười sáu mẩu, đánh số rồi xếp thành hình vuông. Xếp kiểu gì cũng được. Bạn làm cho độ chênh lớn nhất giữa hai hàng xóm nhỏ đến đâu?

## Oliver dọn nhà cho cả phố

Cậu bé Oliver bắt đầu bằng thứ tự ta vẫn đọc sách. Các số $1$, $2$, $3$, $4$ ở với nhau rất êm, nhưng ngay dưới số $1$ là số $5$, dưới số $2$ là số $6$. Số nào cũng có người hàng xóm bên dưới lớn hơn mình $4$ đơn vị. Kiểu này tốn mười hai chiếc kẹp.

Cậu xếp lại theo đường rắn bò, sang phải, xuống một viên, rồi sang trái. Lần này chỉ chín chỗ cần kẹp, nhưng $1$ với $8$ lại chênh nhau tới $7$. Cuối cùng cậu xếp theo các đường chéo, và khéo nhất cũng vẫn còn độ chênh $4$.

![Hình 2. Ba cách xếp của Oliver: như đọc sách, như rắn bò, và theo đường chéo. Dưới mỗi hình là độ chênh lớn nhất.](figs/02-vi.svg)

| Cách xếp | Độ chênh lớn nhất | Số kẹp |
|---|---|---|
| Như lúc vớt khỏi xô | 13 | 23 |
| Như đọc sách | 4 | 12 |
| Như rắn bò | 7 | 9 |
| Theo đường chéo | 4 | 16 |

Cậu có thể làm thế này lâu lắm. Viên gạch đầu tiên có $16$ phiếu để chọn, viên thứ hai có $15$, cứ vậy mà nhân, và $16\cdot15\cdots2\cdot1$ cho ra $20\,922\,789\,888\,000$ cách xếp, tức là gần hai mươi mốt triệu triệu. Mỗi giây thử một cách thì phải hơn sáu trăm nghìn năm mới xong, mà Phố Thách Đố mười một giờ đêm đã đóng cửa.

Vậy nên cậu đi tìm một lý do khiến cãi nhau là chuyện không tránh được. Sàn bốn nhân bốn viên có $24$ cạnh chung, ta gọi là hàng rào: mỗi hàng ngang có ba hàng rào, mỗi cột cũng có ba. Cậu nghĩ các hàng rào có thể là những cái hộp, còn độ chênh là thứ đem chia vào hộp. Nhưng có bao nhiêu để mà chia? Cậu cộng hết mọi độ chênh lại. Với sàn vừa vớt khỏi xô, tổng là $158$. Với sàn xếp như đọc sách, tổng chỉ là $60$. Chẳng có con số cố định nào. Đã không biết phát ra bao nhiêu thì cũng không nói được ai nhận bao nhiêu, và ý nghĩ của cậu đứt ở chỗ ấy.

## Đi bộ qua các viên gạch

Cô bé Alice cởi giày cho phiếu khỏi dính vào đế, rồi đứng lên số $1$. Cô muốn đi tới số $16$, và chỉ được bước từ viên này sang viên hàng xóm.

Có một cách đi lúc nào cũng dùng được. Trước hết đi dọc theo hàng ngang cho tới khi đứng ở cột có số $16$. Sau đó đi lên hoặc đi xuống theo cột ấy. Một hàng có bốn viên nên đi nhiều nhất ba bước, một cột cũng nhiều nhất ba bước. Vậy hai số nằm ở đâu cũng thế, nhiều nhất là sáu bước.

![Hình 3. Đường đi của Alice trên sàn vừa vớt khỏi xô: dọc theo hàng ngang tới cột cuối, rồi đi xuống. Năm bước là từ 1 tới 16.](figs/03-vi.svg)

Trên sàn ướt, cô đi qua $1$, $11$, $6$, $3$, $15$ và $16$. Cô lên $10$, xuống $5$, xuống $3$, lên $12$ rồi lên $1$:

$$10-5-3+12+1=15.$$

Ra đúng $15$ không phải là tình cờ. Ai xuất phát ở độ cao $1$ và tới nơi ở độ cao $16$ thì tính chung đã leo $15$, sau khi trừ đi những đoạn đi xuống. Ở giữa có lên xuống thế nào cũng vậy thôi. Đây chính là con số cố định mà Oliver tìm không ra. Cộng tất cả các hàng rào thì tổng không cố định, còn chỉ cộng những hàng rào trên một đường đi từ $1$ tới $16$ thì cố định.

![Hình 4. Vẫn đường đi ấy, nhìn từ bên cạnh. Độ cao là con số trên viên gạch. Lên và xuống gộp lại luôn là 15.](figs/04-vi.svg)

Bây giờ cứ cho là có người tìm được cái sàn yên ổn, không độ chênh nào quá $2$. Alice đi qua sàn ấy. Cô xuất phát từ $1$. Sau một bước, cô đứng trên số $3$ là cùng. Sau hai bước, số $5$ là cùng, rồi $7$, $9$, $11$, và sau sáu bước, số $13$ là cùng. Vậy mà cô lại đang đứng trên số $16$, vì cô dừng ở đó. Sáu bước, mỗi bước nhiều nhất $2$, chỉ được nhiều nhất $12$, trong khi cô cần $15$. Thế nên không có cái sàn yên ổn nào cả, và ai xếp kiểu gì thì bà Jorlisk cũng cần ít nhất một chiếc kẹp. Ta không thử một cách xếp nào, mà cũng không bỏ sót cách nào.

::: {.verse}
**Chuột đi ăn tiệc**

| Chuột sang Mười Sáu ăn khao,
| Nhiều thì sáu bước, lối nào cũng trôi.
| Mỗi lần leo chỉ hai thôi,
| Tới Mười Ba đã hết rồi, đừng mong.
| Thế mà chuột đã ăn xong,
| Chùi râu thong thả, hát rong đôi lời:
| "Leo thì chẳng mấy, bạn ơi,
| Khổ riêng một dốc rã rời đôi chân."
:::

## Thế nào cũng có bước không dưới trung bình

Alice đem $15$ chia cho sáu bước. Mỗi bước được $\frac{15}6=2{,}5$, đó là số **trung bình**. Không thể bước nào cũng thấp hơn trung bình, vì khi ấy tổng sẽ không đủ $15$. Vậy có ít nhất một bước từ $2{,}5$ trở lên. Hai số nguyên thì chênh nhau một số nguyên, nên bước ấy ít nhất là $3$.

Đây vẫn là nguyên lý Dirichlet, chỉ có điều lần này chẳng ai bày sẵn hộp ra. Hộp là các bước chân, còn thứ bỏ vào hộp là $15$ đơn vị phải leo. Nếu có bước đi xuống thì sao? Khi ấy chỉ những bước đi lên mới là hộp, và chúng phải chứa $15$ đơn vị cộng với tất cả những gì đã mất khi đi xuống. Trên sàn ướt, đó là $10+12+1=23$ đơn vị trong ba hộp. Đường đi chưa đến sáu bước thì số hộp cũng ít hơn. Cả hai chuyện ấy chỉ làm cho bước lớn nhất lớn thêm.

![Hình 5. Đường đi trên sàn xếp chéo: sáu bước vẽ thành sáu cột. Cộng lại là 15, và đường kẻ ngang là mức trung bình 2,5. Ít nhất một cột phải chạm tới, ở đây có ba.](figs/05-vi.svg)

Sao phải chọn đường ngắn? Trên sàn rắn bò, ta cũng có thể đi từ $1$ tới $16$ qua tất cả các viên, lần lượt từng số một. Đó cũng là một đường đi, cũng leo $15$. Nhưng đường này có $15$ bước, trung bình là $1$, mà hai số nguyên khác nhau thì đương nhiên chênh nhau ít nhất $1$, cần gì ai bảo. Càng nhiều bước thì mỗi bước càng nhẹ gánh.

![Hình 6. Đường dài trên sàn rắn bò: mười lăm bước, mỗi bước 1 đơn vị. Số trung bình của đường này chẳng nói gì về chuyện cãi nhau.](figs/06-vi.svg)

Đường đi ấy dùng được cả cho những sàn vuông khác. Nếu mỗi hàng có $n$ viên thì các số chạy đến $n\cdot n$. Đường đi phải leo $n\cdot n-1$ và có nhiều nhất $n-1$ bước theo hàng, $n-1$ bước theo cột.

| Số viên gạch | Phải leo | Nhiều nhất bao nhiêu bước | Trung bình | Vậy có bước ít nhất là | Cách xếp tốt nhất đạt được |
|---|---|---|---|---|---|
| 2 nhân 2 | 3 | 2 | 1,5 | 2 | 2 |
| 3 nhân 3 | 8 | 4 | 2 | 2 | 3 |
| 4 nhân 4 | 15 | 6 | 2,5 | 3 | 4 |
| 8 nhân 8 | 63 | 14 | 4,5 | 5 | 8 |

## Điều số trung bình không nhìn thấy

Cột cuối của bảng không phải do số trung bình mà ra. Với cách xếp như đọc sách, độ chênh lớn nhất bằng số viên gạch trong một hàng, ở sàn của chúng ta là $4$, và chưa ai xuống thấp hơn được. Thật ra là không ai có thể. Lúc nào cũng có một độ chênh từ $4$ trở lên, và lý do nằm ở câu đố 9 của phòng thí nghiệm cuối chương, ở đó mới đủ chỗ để kể. Từ giờ đến lúc ấy, bạn cứ tạm tin.

Với sàn ba nhân ba thì bạn tự nhìn ra được chỗ hụt. Trung bình là $\frac84=2$, tức là chỉ hứa có một bước từ $2$ trở lên. Vậy mà lấy chín mẩu giấy ra xếp, lần nào bạn cũng gặp một độ chênh từ $3$ trở lên. Chỉ xếp thử thì chưa chứng minh được rằng lúc nào cũng thế. Điều này cũng do câu đố 9 mà ra.

![Hình 7. Cách xếp tốt nhất cho sàn hai nhân hai và sàn ba nhân ba. Cả hai lần số trung bình đều hứa 2. Sàn thứ nhất đúng như lời hứa, sàn thứ hai có độ chênh 3.](figs/07-vi.svg)

Như vậy số trung bình cho một chặn dưới đúng, nhưng chưa chắc đã là tốt nhất. Cách này chỉ nhìn một đường đi, không biết bên cạnh đường có chuyện gì. Cách này cũng không chỉ ra vụ cãi nhau nằm ở hàng rào nào. Chỉ biết "ít nhất một trong sáu bước này", còn lại thì Alice phải tự đi mà xem.

Loại câu đố này có hai dấu hiệu. Câu đố hứa rằng ở đâu đó có một thứ lớn. Và có một tổng không đổi, ta làm gì cũng vậy, mà chỉ phải chia cho ít phần. Nếu chưa thấy tổng nào như thế thì phải đi tìm như Alice, rồi chọn cách chia càng ít phần càng tốt. Muốn tìm một thứ nhỏ thì cũng làm được: ít nhất một phần không lớn hơn trung bình.

## Con đường đã đi

![Hình 8. Từ vô số cách xếp đến một đường đi ngắn.](figs/08-vi.svg)

Bà Jorlisk nhặt kẹp lên khỏi sàn, cứ mỗi chiếc lại ngâm nga một câu.

::: {.verse}
**Mười lăm cái bánh**

| Sáu đĩa, mười lăm bánh,
| Mỗi đĩa hai cho đều.
| Mười hai bánh yên chỗ,
| Ba bánh vẫn còn kêu.
|
| Bánh chẳng chịu đứng mãi,
| Trèo lên đĩa mà nằm.
| Ắt có đĩa chở ba,
| Mới đủ số mười lăm.
:::

Bà để lại một chiếc kẹp trong túi tạp dề, vì thế nào cũng cần đến một chiếc. Oliver đi gom những tấm phiếu đã khô. Dưới phiếu số $9$ hiện ra một vết màu xanh. Vết ấy loang sang chỗ các số $4$, $1$ và $11$, chạy qua các mạch gạch như thể chưa từng nghe nói đến gạch. Có ai đó đã làm đổ sơn ở đây, và vết sơn trông lớn hơn hẳn một viên gạch. Vết sơn thì không mang số, cũng chẳng ai đếm được các điểm của vết sơn. Vậy lấy gì mà bỏ vào hộp đây?

## Bí mật toán học

> **Số trung bình.** Nếu $k$ số có tổng là $S$ thì ít nhất một số không nhỏ hơn $\dfrac Sk$, và ít nhất một số không lớn hơn $\dfrac Sk$.
>
> **Sàn gạch.** Các số từ $1$ đến $16$ nằm trên bốn nhân bốn viên gạch theo thứ tự bất kỳ. Khi ấy có hai viên chung cạnh mang hai số chênh nhau ít nhất $3$.
>
> **Vì sao.** Có một đường đi nhiều nhất $6$ bước từ $1$ tới $16$. Lấy các đoạn lên trừ các đoạn xuống thì được $15$. Vậy có một bước ít nhất là $\frac{15}6=2{,}5$, mà là số nguyên nên ít nhất là $3$.
>
> **Điều cách này không nói:** hai viên gạch ấy ở đâu. Và $3$ chưa phải là số tốt nhất có thể chứng minh: số ấy là $4$, ở đây ta tạm tin.

Cách đọc các ký hiệu: $S$ là tổng cố định, $k$ là số phần, còn $\frac Sk$ là phần mỗi bên được nhận khi chia đều. Nếu phần nào cũng nhỏ hơn $\frac Sk$ thì tổng nhỏ hơn $k\cdot\frac Sk=S$. Nếu phần nào cũng lớn hơn thì tổng lớn hơn $S$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số trung bình làm chặn dưới | Mười lăm cái bánh trên sáu cái đĩa | Biết có một thứ lớn mà không cần tìm |
| Tổng cố định | Từ 1 tới 16 phải leo 15 | Biết có bao nhiêu để chia |
| Ít phần | Sáu bước chứ không phải mười lăm | Có được chặn dưới mạnh |
| Chặn dưới chưa chắc là số tốt nhất | Sàn 3 nhân 3: hứa 2, gặp 3 | Phân biệt điều đã chứng minh với sự thật đầy đủ |

## Thử nghĩ xem

1. Tại sao có bước đi xuống cũng chẳng giúp gì được cho bà Jorlisk?
2. Nếu sàn là một dãy dài gồm mười sáu viên gạch thì sao? Số trung bình khi ấy hứa gì, và có cách xếp nào không ai cãi nhau không?
3. Nếu hai viên chạm góc cũng là hàng xóm thì sao? Từ $1$ tới $16$ cần nhiều nhất bao nhiêu bước, và số trung bình hứa gì?

::: {.answers}
**Lời giải.** 1. Bước đi xuống làm ta thấp hơn, và các bước khác phải leo bù cả đoạn ấy. Lên trừ xuống vẫn là $15$, nên ít bước hơn phải leo nhiều hơn. 2. Từ $1$ tới $16$ có thể phải đi $15$ bước, nên số trung bình chỉ hứa $1$. Mà đúng là xếp theo thứ tự $1$, $2$, $3$ cho đến $16$ thì chẳng ai cãi nhau. 3. Bây giờ được đi chéo, nên ba bước là đủ: mỗi bước vừa gần thêm một hàng, vừa gần thêm một cột. Trung bình là $\frac{15}3=5$, vậy có hai hàng xóm chênh nhau ít nhất $5$.
:::

## Ghi chú lịch sử

**Hai mươi mốt bạn gái và hai mươi mốt bạn trai.** Tháng 7 năm 2001, các thí sinh Olympic Toán quốc tế ở Washington nhận một bài toán nói về một kỳ thi giống hệt kỳ thi của họ. Có hai mươi mốt bạn gái và hai mươi mốt bạn trai dự thi, mỗi người giải được nhiều nhất sáu bài, và với mỗi bạn gái, mỗi bạn trai đều có một bài cả hai cùng giải được. Hãy chứng minh rằng có một bài được ít nhất ba bạn gái và ít nhất ba bạn trai giải. Bước đầu chính là số trung bình: một bạn gái có bài chung với cả $21$ bạn trai mà chỉ có sáu bài để chia, trung bình $3{,}5$ bạn trai một bài. Vậy bạn gái nào cũng có một bài mà ít nhất bốn bạn trai giải được. Phần còn lại cần thêm một lần tính trung bình nữa, lần này theo các bạn trai, và một cái bảng $21\cdot21$ ô.

*Nguồn: [42nd International Mathematical Olympiad, Washington, 2001](https://www.imo-official.org/assets/documents/problems/2001/2001_eng.pdf), bài 3.*
