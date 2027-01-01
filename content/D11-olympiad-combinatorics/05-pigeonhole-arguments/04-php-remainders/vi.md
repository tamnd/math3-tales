---
title: Nhặt lấy ba tấm
form: 2
quote: "Tôi vẫn có sẵn ba tấm phiếu đúng ấy chứ. Chỉ tại chúng đứng lẫn với hai tấm khác."
by: "Ông khách, khi cuối cùng cũng được mặc áo"
---

Ở quầy của bà Jorlisk, ai trả đủ ba tấm phiếu thì được lấy áo, không thì cứ thế mà về. Phòng gửi áo là của ba chị em gái. Bà nào cũng đòi tận mắt thấy một tấm phiếu, nên phải có đúng ba tấm. Bà nào cũng đòi phần mình bằng phần hai bà kia, không thiếu một xu. Một tấm phiếu cũ đáng giá bao nhiêu xu thì cứ nhìn số ghi trên đó. Vậy tổng ba số phải chia hết cho $3$. Chỉ cần thừa ra một xu là ba chị em giận nhau cả tuần, và bà Jorlisk lại phải chạy lên chạy xuống cầu thang để chuyển lời.

Một ông khách đứng trước quầy với năm tấm phiếu: $25$, $47$, $64$, $82$ và $104$. Ông thử ba tấm, tổng thừa ra một xu. Ông đổi một trong ba tấm lấy tấm khác, lại thừa hai xu. Ông bảo với mấy tấm phiếu này thì ông chịu. Bà Jorlisk đang chải một chiếc áo, chẳng ngẩng đầu lên, đáp rằng cứ có năm tấm phiếu, bất kể năm tấm nào, là trả được.

![Hình 1. Năm tấm phiếu và quy tắc. Phải lấy đúng ba tấm, và tổng của chúng phải chia hết cho 3.](figs/01-vi.svg)

Có đúng thế không? Bạn hãy tự nghĩ ra năm số nguyên, chẳng hạn tuổi của năm người hay số nhà của năm ngôi nhà. Trùng nhau cũng được. Bạn có tìm được ba số trong đó có tổng chia hết cho $3$ không?

## Oliver cộng

Cậu bé Oliver muốn giúp ông khách nên thử hết mọi cách chọn. Tấm thứ nhất có $5$ khả năng, tấm thứ hai có $4$, tấm thứ ba có $3$. Thế là $60$, nhưng mỗi bộ ba tấm phiếu bị đếm theo $3\cdot2\cdot1=6$ thứ tự. Vậy có $\frac{60}{6}=10$ cách chọn ba tấm.

| Ba tấm phiếu | Tổng | Còn thừa |
|---|---|---|
| 25, 47, 64 | 136 | 1 |
| 25, 47, 82 | 154 | 1 |
| 25, 47, 104 | 176 | 2 |
| 25, 64, 82 | 171 | 0 |
| 25, 64, 104 | 193 | 1 |
| 25, 82, 104 | 211 | 1 |
| 47, 64, 82 | 193 | 1 |
| 47, 64, 104 | 215 | 2 |
| 47, 82, 104 | 233 | 2 |
| 64, 82, 104 | 250 | 1 |

Cách thứ tư vừa khéo: $25+64+82=171=3\cdot57$. Ông khách lấy được áo, nhưng sau lưng ông là cả một hàng người. Mỗi người khách lại có năm tấm phiếu khác. Mười người khách là một trăm phép cộng, và Oliver xin được làm đến hết ngày.

Vừa cộng, cậu vừa đi tìm những cái hộp. Món là mười cách chọn, cậu nghĩ, còn hộp là số xu thừa ra: $0$, $1$ hoặc $2$. Mười món vào ba hộp thì có một hộp chứa ít nhất bốn. Đúng, mà chẳng giúp được gì, vì không có gì cho biết đó là hộp nào. Lần này đó là hộp $1$, trong có sáu cách chọn. Oliver cần một cách chọn nằm trong hộp $0$. Với những cái hộp này, nguyên lý Dirichlet chỉ cho biết có một hộp chứa ít nhất bốn món, chứ không cho biết hộp nào.

![Hình 2. Mười cách chọn ba tấm, xếp theo số xu còn thừa. Hộp đầy nhất lại không phải hộp đang cần.](figs/02-vi.svg)

## Phần còn thừa của một số

Cô bé Alice cắt các số ra thành từng đoạn dài $3$. $25$ gồm $8$ đoạn, mỗi đoạn dài $3$, và thừa $1$. $64$ gồm $21$ đoạn như thế và thừa $1$. $82$ gồm $27$ đoạn và thừa $1$. Những đoạn dài $3$ không làm ba chị em phiền lòng: mỗi bà lấy một phần ba. Chỉ phần thừa là phải thu xếp, và ở đây $1+1+1=3$, vừa thêm một đoạn nữa.

![Hình 3. Ba tấm phiếu cắt thành từng đoạn dài 3. Các phần thừa ghép lại thành thêm một đoạn nữa.](figs/03-vi.svg)

Phần còn thừa khi chia cho $3$ gọi là **số dư**. Số dư chỉ có thể là $0$, $1$ hoặc $2$, vì từ $3$ trở lên thì ta còn bớt được một đoạn nữa. Khi cộng các số, chỉ cần cộng các số dư: tổng chia hết cho $3$ khi và chỉ khi tổng các số dư chia hết cho $3$. Thế là Alice không cần biết các số nữa. Tấm phiếu nào cũng chỉ còn là số dư của mình, và tấm $104$ có tự ái cũng đành chịu: ở đây giá của tấm ấy là $2$.

Giờ thì những cái hộp đã hiện ra, và chỉ có ba hộp. Alice lấy trên giá xuống ba cái đĩa, viết $0$, $1$, $2$ lên vành đĩa, rồi đặt mỗi tấm phiếu vào đĩa mang số dư của tấm ấy. Món là các tấm phiếu, không còn là các cách chọn nữa.

![Hình 4. Phiếu của ông khách trong ba cái đĩa. Đĩa 0 trống, đĩa 1 có ba tấm.](figs/04-vi.svg)

Trong đĩa $1$ có ba tấm, và đó chính là ba tấm Oliver đã tìm ra. Đây là kiểu tốt thứ nhất: **ba tấm cùng một đĩa**. Với các số dư $0,0,0$ thì tổng là $0$, với $1,1,1$ là $3$, với $2,2,2$ là $6$. Tổng nào cũng chia hết cho $3$.

Người tiếp theo là một bà khách có $16$, $30$, $47$, $59$ và $82$. Alice xếp vào đĩa. Đĩa $0$ có một tấm, đĩa $1$ có hai, đĩa $2$ có hai. Chẳng đĩa nào có ba. Nhưng còn kiểu tốt thứ hai: **mỗi đĩa một tấm**. Khi ấy các số dư là $0+1+2=3$. Alice nhặt $30$, $16$ và $47$, được $93=3\cdot31$.

![Hình 5. Phiếu của bà khách. Không đĩa nào có ba tấm, nhưng cũng không đĩa nào trống, nên lấy mỗi đĩa một tấm.](figs/05-vi.svg)

## Hai cánh cửa, ai cũng đi qua một cửa

Có phải lúc nào cũng gặp một trong hai kiểu ấy không? Alice chỉ hỏi ba cái đĩa một câu: có đĩa nào trống không?

Nếu có một đĩa trống thì cả năm tấm nằm trong hai đĩa. Nếu mỗi đĩa trong hai đĩa đó có nhiều nhất hai tấm thì tất cả nhiều nhất là bốn tấm. Vậy có một đĩa chứa ít nhất ba tấm, và ta có kiểu thứ nhất. Nếu không đĩa nào trống thì lấy mỗi đĩa một tấm, và ta có kiểu thứ hai.

![Hình 6. Một câu hỏi, hai câu trả lời, và câu trả lời nào cũng dẫn đến ba tấm phiếu tốt.](figs/06-vi.svg)

Không có khả năng thứ ba, vì một là có đĩa trống, hai là không. Vậy cứ có năm tấm phiếu, bất kể năm tấm nào, là trả được, và bà Jorlisk nói đúng. Chỉ sau một cánh cửa ta mới cần nguyên lý Dirichlet. Sau cánh cửa kia thì hộp nào cũng có món, và như thế cũng tốt.

Lần này ta còn biết phải nhặt những tấm nào. Không phải làm mười phép cộng, chỉ cần nhìn ba cái đĩa một lượt. Oliver chưa gọt xong cây bút chì thì cả hàng người đã về hết.

::: {.verse}
**Ba cái đĩa**

| Năm phiếu vào ba đĩa.
| Có đĩa nào trống trơn?
| Có, thì trong hai đĩa
| Một đĩa ba, hoặc hơn.
|
| Không đĩa nào trống cả?
| Mỗi đĩa nhón một thôi.
| Không, một, hai cộng lại
| Là ba, thế xong rồi.
|
| Hai tấm còn dư lại
| Nằm chờ trong túi quần.
| Kiếm thêm ba tấm nữa
| Lại trả thêm một lần.
:::

## Bốn tấm thì chưa đủ

Một cậu nhóc đến với bốn tấm phiếu $30$, $51$, $64$ và $82$. Hai tấm vào đĩa $0$, hai tấm vào đĩa $1$. Đĩa $2$ trống, và chẳng đâu có ba tấm. Bốn tấm phiếu chỉ có bốn cách chọn ba tấm, vì mỗi lần ta bỏ lại đúng một tấm. Các tổng là $145$, $163$, $176$ và $197$, không tổng nào chia hết cho $3$. Bà Jorlisk vẫn đưa áo cho cậu nhóc, và không kể gì với ba chị em.

![Hình 7. Bốn tấm phiếu có số dư 0, 0, 1, 1. Một đĩa trống mà không đĩa nào có ba tấm: ở đây không ai hứa được gì.](figs/07-vi.svg)

Vậy năm là số nhỏ nhất mà lúc nào cũng đủ. Còn với những số chia khác thì sao? Với số chia $2$ thì ta lấy hai tấm và muốn tổng chẵn. Ở đây ba tấm là đủ:

**Trong ba số nguyên bất kỳ luôn có hai số có tổng chẵn.**

Đó là vì trong ba số có hai số cùng chẵn hoặc cùng lẻ. Vậy số $2$ cần ba tấm, số $3$ cần năm tấm. Ta có thể đoán là số $4$ cần bảy tấm.

Có bốn cái đĩa thì hai kiểu trên không đủ nữa, vì $0+1+2+3=6$ không chia hết cho $4$. Nhưng ta có thể dùng đi dùng lại câu nhỏ về ba số. Xếp bảy tấm thành hàng, chẳng hạn $5$, $8$, $11$, $14$, $17$, $26$, $33$. Trong ba tấm đầu có hai tấm tổng chẵn: $5+11=16$. Ta nhấc cặp ấy ra khỏi hàng, còn $8$, $14$, $17$, $26$, $33$. Trong ba tấm đầu của hàng mới lại có một cặp như thế, $8+14=22$. Ta cũng nhấc ra. Còn $17$, $26$, $33$, và ba tấm này cho $17+33=50$. Bây giờ ta có ba cặp, và một nửa của các tổng là $8$, $11$, $25$. Trong ba số ấy có hai số tổng chẵn: $11+25=36$. Vậy hai cặp đó gộp lại được $22+50=2\cdot36=72$, chia hết cho $4$. Lập luận này không dựa vào việc ta đã chọn bảy số nào.

![Hình 8. Bảy tấm phiếu, ba cặp có tổng chẵn, rồi hai trong ba nửa. Cuối cùng bốn tấm phiếu có tổng 72 = 4 · 18.](figs/08-vi.svg)

| Lấy ra | Bao nhiêu tấm là đủ | Những tấm không đủ, theo số dư |
|---|---|---|
| 2 tấm, chia hết cho 2 | 3 | 0, 1 |
| 3 tấm, chia hết cho 3 | 5 | 0, 0, 1, 1 |
| 4 tấm, chia hết cho 4 | 7 | 0, 0, 0, 1, 1, 1 |
| 5 tấm, chia hết cho 5 | 9 | 0, 0, 0, 0, 1, 1, 1, 1 |

Cột cuối dùng được cho mọi $n$. Lấy $n-1$ tấm có số dư $0$ và $n-1$ tấm có số dư $1$. Ai nhặt $n$ tấm trong số đó cũng nhặt phải ít nhất một số $1$, vì không đủ số $0$, và nhiều nhất $n-1$ số $1$. Vậy tổng các số dư nằm trong khoảng từ $1$ đến $n-1$ và không chia hết cho $n$. Cột giữa là $2n-1$, và cột này cũng đúng với mọi $n$. Ta đã thấy lý do cho $2$, $3$ và $4$. Với các số khác thì ở đây bạn phải tạm tin; bài báo trong phần ghi chú lịch sử có chứng minh.

Thấy **một tổng và một số chia** thì nghĩ đến loại hộp này. Nếu chỉ hỏi cái gì chia hết thì ta được thay các số bằng số dư, và số loại không bao giờ nhiều hơn số chia.

## Con đường đã đi

![Hình 9. Từ mười phép cộng đến một câu hỏi.](figs/09-vi.svg)

Khi chiếc áo cuối cùng đã ra khỏi phòng, Oliver cất mấy cái đĩa lên giá. Alice vẫn nghĩ về bảy tấm phiếu. Ở đó cùng một câu nhỏ được dùng ba lần, rồi lại dùng thêm một lần nữa cho những gì chính câu ấy để lại. Bà Jorlisk bảo dưới hầm có ba cái thùng cũng kiểu như vậy. Ta đi từ thùng thứ nhất sang thùng thứ hai, từ thùng thứ hai sang thùng thứ ba, rồi cuối cùng lại thấy mình đứng trước thùng thứ nhất. Những cái hộp đã dùng rồi, có được dùng lại không?

## Bí mật toán học

> **Số dư.** Mỗi số nguyên là một bội của $n$ cộng với một số dư từ $0$ đến $n-1$. Hai số có cùng số dư gọi là **đồng dư theo môđun** $n$. Trong một tổng, ta được thay các số bằng số dư của chúng nếu chỉ quan tâm đến việc chia hết cho $n$.
>
> **Năm tấm phiếu.** Trong năm số nguyên bất kỳ luôn có ba số có tổng chia hết cho $3$.
>
> **Vì sao.** Nếu thiếu một số dư thì ba trong năm số có cùng số dư $r$, và $r+r+r=3r$. Nếu không thiếu số dư nào thì lấy mỗi loại một số, và $0+1+2=3$.
>
> **Định lý tổng quát** (ở đây mới chứng minh cho $n=2$, $3$ và $4$). Trong $2n-1$ số nguyên bất kỳ luôn có $n$ số có tổng chia hết cho $n$. Với $2n-2$ số thì có khi không được.

Cách đọc các ký hiệu: $n$ là số chia, đồng thời cũng là số tấm phiếu lấy ra. Chữ $r$ là một trong các số dư. Với $n=3$ ta được $2n-1=5$ và $2n-2=4$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số dư làm hộp | Ba cái đĩa ghi 0, 1, 2 | Biến vô số số thành vài loại |
| Hai kiểu tốt | Ba tấm một đĩa, hoặc mỗi đĩa một tấm | Không bỏ cuộc sau kiểu thứ nhất |
| Trống hay không trống | Một câu hỏi cho ba cái đĩa | Chia hai trường hợp mà không sót |
| Một câu nhỏ, dùng lại | Ba cặp từ bảy tấm phiếu | Đi từ 2 lên 4 |
| Những cái hộp không hợp | Hộp đầy nhất chứa các tổng thừa 1 | Riêng nguyên lý không cho biết hộp nào đầy |

## Thử nghĩ xem

1. Vì sao khi cộng ta được thay $104$ bằng $2$? Nếu câu hỏi là tổng có lớn hơn $200$ không thì có được thay như thế không?
2. Nếu ba chị em có trước mặt $6$ tấm phiếu thì sao? Có bao nhiêu cách chọn ba tấm, và có cần thử hết không?
3. Nếu có bảy số, ta muốn lấy ra ba số có tổng chia hết cho $3$, rồi lại lấy ra ba số khác cũng như thế, thì có phải lúc nào cũng được không? Còn với tám số?

::: {.answers}
**Lời giải.** 1. $104$ gồm $34$ đoạn dài $3$ và $2$. Các đoạn ấy không ảnh hưởng đến việc tổng có chia hết cho $3$ hay không. Còn khi hỏi tổng có lớn hơn $200$ không thì chúng rất quan trọng, nên không được bỏ. 2. Có $\frac{6\cdot5\cdot4}{6}=20$ cách chọn. Không cần thử cách nào: cứ để riêng một tấm bất kỳ, năm tấm còn lại là đủ. 3. Với tám số thì lúc nào cũng được: năm số cho ba số đầu tiên, rồi còn lại năm số, lại cho ba số nữa. Với bảy số thì có khi không. Lấy các số dư $0,0,0,0,0,1,1$. Bộ ba tốt ở đây chỉ có thể là $0,0,0$. Khi ấy còn lại $0,0,1,1$, và trong đó không có bộ ba nào tốt.
:::

## Ghi chú lịch sử

**Chín số và nhiều hơn nữa.** Năm 1961, Paul Erdős, Abraham Ginzburg và Abraham Ziv ở Technion, thành phố Haifa, công bố một bài báo ngắn với định lý này: từ $2n-1$ số nguyên bất kỳ luôn chọn được $n$ số có tổng là bội của $n$. Trước hết họ chứng minh cho các số nguyên tố. Sau đó họ chỉ ra rằng định lý đúng cho hai thừa số thì cũng đúng cho tích, như hai bước với số $2$ của Alice cho ra số $4$. Họ ghi thêm rằng N. G. de Bruijn cũng đã báo cho họ một chứng minh tương tự. Với số $3$ thì hai kiểu tốt của chúng ta là đủ. Từ số nguyên tố $5$ trở đi, một cách chọn tốt còn có thể pha trộn theo kiểu khác, nên chứng minh phải làm nhiều hơn là tìm một cái đĩa đầy hay xem có đĩa nào trống.

*Nguồn: P. Erdős, A. Ginzburg, A. Ziv, [Theorem in the additive number theory](https://users.renyi.hu/~p_erdos/1961-25.pdf), Bulletin of the Research Council of Israel 10F, 1961.*

**Bốn số trong năm 1985.** Kỳ Olympic Toán quốc tế năm 1985 hỏi về $1985$ số nguyên dương khác nhau, không số nào có ước nguyên tố lớn hơn $26$. Phải chứng minh rằng có bốn số trong đó có tích là lũy thừa bậc bốn của một số nguyên. Ở đây người ta cũng không nhìn vào chính các số. Với mỗi số trong chín số nguyên tố không quá $26$, chỉ cần ghi lại số ấy xuất hiện một số lần chẵn hay lẻ. Như thế có $2^9=512$ cái hộp. Hai số trong cùng một hộp có tích là một số chính phương. Rồi cũng như với bảy tấm phiếu, ta để riêng từng cặp một, và dùng lại chính những cái hộp ấy lần thứ hai.

*Nguồn: [Olympic Toán quốc tế lần thứ 26, 1985](https://www.imo-official.org/assets/documents/problems/1985/1985_eng.pdf), bài 4.*
