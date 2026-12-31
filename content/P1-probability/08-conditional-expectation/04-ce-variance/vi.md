---
title: Giữa các loại đất và trong từng loại
form: 2
quote: "Bác nhìn tôi, nhìn sang cây bên cạnh, rồi nhìn cái cưa. Thế là tôi cố đứng cho thật thẳng."
by: "Cây thứ ba trên đất thịt"
---

Bác làm vườn đứng giữa vườn, tay này cái cào, tay kia cái cưa. Bác muốn mọi cây cho bằng nhau, để khách sạn khỏi có người ghen tị. Với cái cào, bác có thể chuyển đất từ bờ tường sang chỗ đất cát và từ chỗ đất cát sang bờ tường, đến khi ba loại đất thành một. Với cái cưa, bác đi từng cây, cây khỏe thì cưa bớt, cây yếu thì chăm thêm. Từ giờ đến hè chỉ kịp làm một trong hai việc. "Làm cả hai!", Oliver nói, vì cậu có phải làm đâu.

Có cây đất cát chỉ cho $1$ giỏ, có cây đất thịt cho tới $9$. Các loại đất khác nhau đến thế, hay các cây trên cùng một loại đất khác nhau đến thế? Trước khi cất bớt một món đồ nghề, bác muốn biết mỗi món làm được bao nhiêu việc.

![Hình 1. Hai cách làm cho vườn đều hơn. Cái cào lo phần đất, cái cưa lo từng cây.](figs/01-vi.svg)

## Đo độ không đều bằng một con số

Ở Chương 4, phương sai đo xem một số ngẫu nhiên nằm cách trung bình của nó bao xa. Ta lấy các khoảng cách, bình phương lên, rồi lấy trung bình của các bình phương. Với hai mươi cây có trung bình $4$, các bình phương cộng lại được $110$ (bảng bên dưới ghi rõ từng loại đất), và $110/20=5{,}5$. Đó là phương sai của số giỏ ở một cây bốc thăm được.

Hãy nhìn một cây, cây tốt nhất trên đất thịt, $9$ giỏ. Nó cao hơn trung bình chung $5$ giỏ. Quãng ấy có thể đi làm hai bước. Từ $4$ đến trung bình của đất thịt là $7$, rồi từ đó đến cái cây. Thế là $5=3+2$.

![Hình 2. Đường đến cây chín giỏ. Bước đầu là của loại đất, bước sau là của riêng cái cây.](figs/02-vi.svg)

Bước đầu giống nhau cho mọi cây đất thịt. Cái cào sẽ xóa được nó. Bước sau là của riêng từng cây, và chỗ ấy cần cái cưa. Các bước thì cứ việc cộng lại, miễn là bước lên tính dấu cộng, bước xuống tính dấu trừ. Với cây $4$ giỏ trên đất cát, hai bước là $-2$ và $+2$, cộng lại bằng $0$. Oliver muốn làm y như vậy với bình phương, và hỏng ngay: $5^2=25$, mà $3^2+2^2=13$. Hụt mất $12$.

## Phần hụt đi đâu?

Hằng đẳng thức ở trường nói $(3+2)^2=3^2+2^2+2\cdot3\cdot2$. Phần hụt là tích chéo $2\cdot3\cdot2=12$. Alice bèn lấy cả năm cây trên đất thịt một lượt. Bước đầu lần nào cũng là $3$. Bước sau lần lượt là $-2$, $-1$, $0$, $1$ và $2$.

![Hình 3. Trên đất thịt, hai cây nằm dưới trung bình, hai cây nằm trên. Các bước bù trừ cho nhau.](figs/03-vi.svg)

Các tích chéo là $-12$, $-6$, $0$, $6$ và $12$, tổng bằng $0$. Chẳng phải nhờ may. Trung bình là điểm thăng bằng, nên các bước sau của năm cây cộng lại bằng $0$. Bước nào cũng nhân với cùng một số, $2\cdot3$, nên các tích cộng lại cũng bằng $0$. Loại đất nào cũng vậy. Riêng cái cây chín giỏ thì bình phương không cộng được. Cả một loại đất thì cộng được.

| Đất | Bình phương tính từ trung bình chung, 4 | Giữa các nhóm: số cây nhân (bước đầu)² | Trong từng nhóm: bình phương tính từ trung bình riêng |
|---|---:|---:|---:|
| đất cát | 46 | 10 · 4 = 40 | 6 |
| đất sét | 9 | 5 · 1 = 5 | 4 |
| đất thịt | 55 | 5 · 9 = 45 | 10 |
| cả vườn | 110 | 90 | 20 |

Ở mỗi dòng, số thứ nhất là tổng của hai số kia. Chia dòng cuối cho hai mươi cây, ta được

$$5{,}5=4{,}5+1$$

![Hình 4. Tổng các bình phương cắt làm hai phần. Phần giữa các nhóm, tức là giữa các loại đất, lớn hơn nhiều.](figs/04-vi.svg)

Cả hai phần đều là người quen. Số $4{,}5$ là của một khu vườn mà mỗi cây mang con số trên tấm thẻ của bà đan giỏ, $2$, $5$ hay $7$. Đó là phương sai của phỏng đoán tốt nhất, $\operatorname{Var}(E[Y\mid X])$. Số $1$ là phần phân tán còn lại khi đã biết loại đất. Mỗi loại đất có một phương sai riêng, tính quanh trung bình riêng của nó, gọi là **phương sai có điều kiện**. Với đất cát là $6/10=0{,}6$, đất sét $4/5=0{,}8$, đất thịt $10/5=2$. Lấy trung bình theo xác suất của các loại đất, ta được $\tfrac12\cdot0{,}6+\tfrac14\cdot0{,}8+\tfrac14\cdot2=1$.

$$\operatorname{Var}(Y)=\operatorname{Var}(E[Y\mid X])+E[\operatorname{Var}(Y\mid X)]$$

Số hạng đầu là **phần giữa các nhóm**: phương sai của các trung bình nhóm. Số hạng sau là **phần trong từng nhóm**: trung bình của các phương sai riêng.

## Cái cào thắng

Đến đây thì so được hai món đồ nghề. Nếu cả ba loại đất cùng có trung bình $4$ và mỗi cây chỉ giữ bước riêng của mình, phương sai tụt từ $5{,}5$ xuống $1$. Nếu cái cưa làm cho các cây cùng đất bằng nhau còn đất vẫn như cũ, phương sai chỉ tụt xuống $4{,}5$. Bác làm vườn dựng cái cưa vào vách nhà kho.

![Hình 5. Khu vườn bây giờ, sau cái cào, và sau cái cưa. Mỗi chấm là một cây, màu vàng trên đất cát, màu đỏ trên đất sét, màu nâu trên đất thịt. Số ghi bên mỗi dòng là phương sai.](figs/05-vi.svg)

Phép tính nghe mát ruột, nhưng nó chỉ đúng chừng nào cái cào làm được điều ta giả định. Trong phương sai, $4{,}5/5{,}5$, tức khoảng $82$ phần trăm, là phần giữa các loại đất. Câu ấy nói về các nhóm. Nó không nói rằng nguyên nhân là đất. Dải đất thịt chạy dọc bờ tường, mà bờ tường thì chắn gió. Nếu cây ở đó trĩu quả nhờ bức tường, bác làm vườn có đẩy xe đất cả tháng cũng công cốc.

Oliver muốn đọc kết quả bằng giỏ chứ không bằng giỏ bình phương, nên cậu lấy căn. Độ lệch chuẩn của cả vườn là $\sqrt{5{,}5}\approx2{,}35$. Phần giữa các nhóm cho $\sqrt{4{,}5}\approx2{,}12$, phần trong từng nhóm cho $\sqrt1=1$. Nhưng $2{,}12+1$ lại là $3{,}12$. Tích chéo triệt tiêu là chuyện của các bình phương, lấy căn rồi thì chẳng còn gì bù trừ. Cho nên hãy cộng phương sai, đến cuối cùng mới lấy căn.

## Một lời mách đáng giá bao nhiêu?

Dòng công thức ấy còn đọc được theo cách khác. Khi bác làm vườn chưa nói gì, phỏng đoán tốt nhất là $4$, và trung bình của bình phương sai số là $5{,}5$. Nghe lời mách rồi, ta đoán theo tấm thẻ, và trung bình ấy còn $1$. Vậy xét trung bình, lời mách về đất đáng giá $4{,}5$ đối với Oliver.

Nhìn vậy cũng thấy hai đầu mút. Nếu tấm thẻ ghi cho nhóm nào cũng một số, như tấm thẻ của hai dãy lê, thì phần giữa các nhóm bằng $0$ và lời mách không giúp gì cho phỏng đoán. Nếu lời mách nói thẳng ra số giỏ thì phần trong từng nhóm chẳng còn gì, toàn bộ phương sai là phần giữa các nhóm.

Nghe thế dễ tưởng rằng lời mách nào cũng làm ta chắc hơn. Ở vườn hàng xóm có mười tám cây non, mỗi cây $5$ giỏ, và hai cây già, một cây $0$ giỏ, một cây $10$ giỏ. Trung bình là $5$, phương sai là $(25+25)/20=2{,}5$. Bây giờ có người mách: "Cây già đấy."

![Hình 6. Mười tám cây trông cậy được, và hai cây thì không.](figs/06-vi.svg)

| Điều đã biết | Phỏng đoán tốt nhất | Phương sai sau lời mách |
|---|---:|---:|
| chưa có gì | 5 | 2,5 |
| "cây non" | 5 | 0 |
| "cây già" | 5 | 25 |

Hai chữ "cây già" làm phương sai lớn gấp mười lần. Người nghe biết nhiều hơn mà lại kém chắc hơn về con số. Công thức vẫn đúng. Trung bình của hai dòng cuối, với các xác suất $18/20$ và $2/20$, là $0+2{,}5=2{,}5$, còn phần giữa các nhóm bằng $0$. Vì phương sai không khi nào âm, công thức bảo đảm rằng nghe lời mách rồi, độ phân tán xét trung bình không tăng. Về riêng một lời mách, nó không bảo đảm gì.

Người ta cũng chia như thế khi so sánh các trường học. Giả sử điểm thi của học sinh cả nước có phương sai $100$, trong đó phần giữa các trường là $10$ và phần trong từng trường là $90$. (Số liệu bịa ra để tính.) Khi chưa biết gì, độ lệch chuẩn của điểm một em là $10$. Nếu trường nào cũng phân tán xấp xỉ như nhau thì trong mỗi trường nó vẫn vào khoảng $9{,}5$, tức căn của $90$. Hai em cùng trường có thể chênh nhau gần bằng hai em ở hai nơi bất kỳ. Các trường có thể khác nhau thật, nhưng tên trường nói được rất ít về riêng một em.

## Con đường đã đi

![Hình 7. Từ những cây không đều đến giá của một lời mách.](figs/07-vi.svg)

::: {.verse}
**Cào hay cưa**

| Từ trung bình đến cây kia,
| Quãng năm giỏ ấy đem chia hai phần.
| Đất đưa ba bước lại gần,
| Riêng cây hai bước, đặt chân đến rồi.
|
| Bình phương thì hụt, than ôi,
| Mười hai đâu mất, cậu ngồi ngẩn ngơ.
| Năm cây đất thịt, nào ngờ,
| Bước lên bước xuống đang chờ bù nhau.
|
| Cào thì xóa bước ban đầu,
| Cưa thì xóa bước phía sau, từng cành.
| Phương sai cộng hết cho rành,
| Căn xin để cuối, đừng tranh làm liền.
:::

Bác làm vườn còn đang tìm xe đẩy thì một người đội mũ dừng lại ở cổng. Ông ta mua trái cây khắp thung lũng, và muốn biết ngay từ bây giờ mùa thu này mỗi cây cho bao nhiêu. Ông trả tiền cho dự báo, nhưng đoán sai thì ông trừ, sai ít trừ ít, sai nhiều thì trừ nặng hơn hẳn. Tấm thẻ của bà đan giỏ ông đã xem qua. "Vì sao tôi phải tin là không có tấm thẻ nào tốt hơn?"

## Bí mật toán học

> **Phương sai có điều kiện.** Giả sử $E[Y^2]<\infty$ và $g(X)=E[Y\mid X]$. Khi đó
> $$\operatorname{Var}(Y\mid X)=E\bigl[(Y-g(X))^2\mid X\bigr]$$
>
> **Công thức phương sai toàn phần.**
> $$\operatorname{Var}(Y)=\operatorname{Var}(E[Y\mid X])+E[\operatorname{Var}(Y\mid X)]$$
> Do đó $E[\operatorname{Var}(Y\mid X)]\le\operatorname{Var}(Y)$. Với riêng một giá trị $x$, số $\operatorname{Var}(Y\mid X=x)$ có thể lớn hơn $\operatorname{Var}(Y)$.

Vế phải của công thức đầu nghĩa là: trong mỗi nhóm, lấy trung bình của các bình phương tính quanh trung bình riêng của nhóm. Giống như phỏng đoán tốt nhất, phương sai có điều kiện là một biến ngẫu nhiên, trong vườn táo nó nhận các giá trị $0{,}6$, $0{,}8$ và $2$. Lý do của công thức chính là lý do đã kể. Gọi $\mu=E[Y]$. Ta viết $Y-\mu=(g(X)-\mu)+(Y-g(X))$ rồi bình phương. Trong mỗi nhóm, $g(X)-\mu$ là số đã biết nên được đưa ra ngoài, còn trung bình của $Y-g(X)$ ở đó bằng $0$. Vì thế tích chéo có trung bình $0$. Chỉ cần $Y^2$ có trung bình hữu hạn, và với mật độ thì công thức vẫn đúng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đi hai bước | Từ 4 đến 7, từ 7 đến 9 | Đến nhóm trước, rồi đến từng trường hợp |
| Tích chéo | Năm cây bù trừ nhau quanh số 7 | Hiểu vì sao cả nhóm thì cộng được bình phương |
| Phần giữa các nhóm | Phương sai của các số trên tấm thẻ | Các nhóm khác nhau bao nhiêu |
| Phần trong từng nhóm | Trung bình của 0,6, 0,8 và 2 theo xác suất | Còn lại bao nhiêu khi đã biết nhóm |
| Lấy căn | 2,12 và 1 cộng lại không ra 2,35 | Cộng phương sai trước, lấy căn sau cùng |
| "Cây già đấy" | Mười tám số 5, một số 0, một số 10 | Xét trung bình thì lời mách có ích, nhưng không phải lần nào cũng vậy |

## Thử nghĩ xem

1. Hai con chó nặng $10$ và $12$ kg, hai con mèo nặng $2$ và $4$ kg. Bốc thăm một trong bốn con. Hãy tính phương sai của cân nặng, phần giữa hai loài và phần trong từng loài.
2. Trong một lớp, em nào cũng có $3$ hoặc $5$ cây bút chì, và trung bình của các bạn trai bằng trung bình của các bạn gái. Phần giữa hai nhóm là bao nhiêu?
3. Một nông dân bảo: "$82$ phần trăm phương sai là phần giữa các loại đất, vậy $82$ phần trăm số táo là nhờ đất." Câu ấy sai ở đâu?

::: {.answers}
**Lời giải.** 1. Trung bình chung là $7$, các bình phương $9$, $25$, $25$ và $9$ cộng lại được $68$, nên phương sai là $17$. Hai loài có trung bình $11$ và $3$, đều cách $7$ là $4$, nên phần giữa hai loài là $16$. Trong mỗi loài, con nào cũng cách trung bình của loài mình $1$, nên phần trong từng loài là $1$. 2. Bằng $0$. Toàn bộ phương sai là phần trong từng nhóm. 3. $82$ phần trăm là tỉ lệ của phương sai, tức là của trung bình các bình phương khoảng cách. Con số ấy không đếm táo. Ngay cả với sự khác nhau, nó cũng không chỉ ra nguyên nhân, vì các loại đất còn có thể khác nhau về gió, về nước và về công chăm sóc.
:::

## Ghi chú lịch sử

**Giữa các nhóm và trong từng nhóm, một nghề mới.** Năm 1919, Ronald Fisher được mời vào hai chỗ làm cùng một lúc. Một chỗ ở phòng thí nghiệm Galton tại London, chỗ kia ở trạm nông nghiệp Rothamsted. Ông chọn những cánh đồng. Ở đó ông nghiên cứu cách bố trí thí nghiệm trồng trọt và xây dựng phép phân tích phương sai. Phép ấy cắt độ phân tán của vụ thu hoạch thành nhiều phần, một phần cho phân bón, một phần cho vị trí trên cánh đồng, và một phần còn lại trong từng mảnh ruộng. Các mảnh được bón như nhau vẫn cho kết quả khác nhau, nhờ thế ta so sánh được các phần và xét xem phân bón có tác dụng hay không. Cuốn sách năm 1925 của ông, Statistical Methods for Research Workers, đưa phương pháp này vào đủ loại phòng thí nghiệm.

*Nguồn: MacTutor History of Mathematics Archive, "Ronald Aylmer Fisher".*
