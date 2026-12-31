---
title: Có thể trông đợi bao nhiêu
form: 2
quote: "Trung bình mỗi tối, trong chúng tôi có một chiếc về đúng đầu. Tối nay không phải tôi."
by: "Một trong mười chiếc mũ đen"
---

Cái giá mũ của trạm thời tiết đứng ngay cạnh cửa sổ, và đó là một sai lầm đã kéo dài sáu mươi năm. Tối thứ Tư, sai lầm ấy được nhân lên mười. Một cơn gió thổi tắt đèn và hất mười chiếc mũ đen xuống sàn, còn bao diêm thì nằm trong vũng nước trà.

Thế là mười ông ủy viên, mỗi ông nhặt một chiếc mũ trong bóng tối, đội lên, rồi đi xuống đồi, cố giữ vẻ trang nghiêm được chừng nào hay chừng ấy. Mười chiếc cùng một kiểu, tên chủ ghi ở mặt trong. Đến ngọn đèn đường đầu cầu, các ông mới giở ra xem. Trước đó, chín ông đã nhận thấy cái đầu mình đổi cỡ. Ông cao nhất đội mũ như đậy vung, còn một ông khác phải có người dắt tay, vì mũ sụp xuống tận cằm.

Oliver, người đi theo để dắt ông, trở về với kết quả: mười chiếc thì một chiếc đúng đầu. Thế là may hay rủi? Alice muốn biết một buổi tối như vậy thì có thể trông đợi bao nhiêu chiếc mũ đúng.

"Còn tùy ai lấy mũ của ai chứ," Oliver nói. "Nếu ông Ash cầm mũ ông Birch thì ông Birch không thể có mũ mình. Thế là ông ấy lại lấy mũ người khác, rồi cứ thế." Cậu đã bắt đầu vẽ mũi tên giữa mười cái tên, và sau tên thứ tư thì không còn trông thấy tờ giấy đâu nữa.

## Ba chiếc mũ

Alice bèn làm cho nhỏ lại. Ba ông ủy viên Ash, Birch, Cole, và ba chiếc mũ. Có sáu cách chia mũ. Trong bóng tối, sờ chiếc nào cũng như chiếc nào, nên không có lý do gì để cách này nặng hơn cách kia. Mỗi cách nhận $\frac16$. Ông nào được mũ của mình thì cô bé ghi cho một dấu, là số $1$.

| Mũ mà Ash, Birch, Cole lấy | Ash | Birch | Cole | Số mũ đúng |
|---|---:|---:|---:|---:|
| A, B, C | 1 | 1 | 1 | **3** |
| A, C, B | 1 | 0 | 0 | **1** |
| B, A, C | 0 | 0 | 1 | **1** |
| B, C, A | 0 | 0 | 0 | **0** |
| C, A, B | 0 | 0 | 0 | **0** |
| C, B, A | 0 | 1 | 0 | **1** |

Cột cuối cho mỗi kết quả một con số. Một quy tắc như thế gọi là **biến ngẫu nhiên**. Cái tên nghe có vẻ hay đổi thay, nhưng các con số vẫn đứng yên trong cột, ngẫu nhiên chỉ quyết định bạn rơi vào dòng nào. Bây giờ hãy nhân mỗi giá trị với trọng lượng của nó rồi cộng lại:

$$3\cdot\frac16+1\cdot\frac36+0\cdot\frac26=1$$

Đó là **kỳ vọng** của biến ngẫu nhiên, cũng gọi là giá trị trung bình: giá trị nhân trọng lượng, rồi lấy tổng. Nếu các ông ủy viên đánh rơi mũ trong rất nhiều buổi tối thì tính ra mỗi tối khoảng một chiếc về đúng đầu. (Vì sao tin được điều này, và tin đến mức nào, là chuyện của 15.5.)

![Hình 1. Các giá trị 0, 1 và 3 đặt trên một thanh đòn cùng với trọng lượng của chúng. Đỡ thanh ở kỳ vọng 1 thì nó nằm ngang.](figs/01-vi.svg)

Đừng ngồi chờ kỳ vọng xảy ra. Với ba chiếc mũ, không bao giờ có đúng $2$ chiếc đúng, vì hai ông đã có mũ của mình thì chiếc thứ ba cũng đúng chủ. Còn con xúc xắc có kỳ vọng $(1+2+3+4+5+6)/6=3{,}5$, dù chưa ai gieo được ba rưỡi. Kỳ vọng chỉ là điểm cân bằng của thanh đòn, thế thôi.

## Cộng dọc thay cho cộng ngang

Với mười chiếc mũ, ông đầu tiên có thể lấy chiếc nào cũng được trong mười chiếc, ông thứ hai một trong chín chiếc còn lại, rồi cứ thế. Vậy bảng phải có $10\cdot9\cdot8\cdots2\cdot1=3\,628\,800$ dòng, mà tờ giấy của Oliver thì đã kín rồi. Nhưng hãy nhìn lại các dấu trong bảng nhỏ. Có sáu dấu. Alice đã cộng ngang, hết dòng này đến dòng khác. Nếu cộng dọc thì sao?

![Hình 2. Vẫn sáu dấu ấy, cộng ngang rồi cộng dọc. Không dấu nào mất đi, cũng không có thêm dấu nào.](figs/02-vi.svg)

Trong cột của Ash có hai dấu. Hai dòng trên sáu: đó là xác suất $\frac13$ để Ash được mũ của mình. Birch cũng $\frac13$, Cole cũng vậy. Cộng lại:

$$\frac13+\frac13+\frac13=1$$

Vẫn là số $1$ ấy, vì vẫn là sáu dấu ấy.

Giờ hãy để ý những điều bạn *không* cần đến. Trong cột của Ash, bạn chưa lần nào hỏi Birch đội gì. Ai lấy mũ của ai, điều đó quyết định các dấu nằm ở những dòng nào. Còn cột của Ash chỉ đếm xem Ash đúng bao nhiêu lần. Vậy nên với phép cộng, các ông có dính dáng gì đến nhau hay không thì kết quả vẫn thế.

Nếu các dòng nặng khác nhau thì điều ấy có còn đúng không? Cứ cho rằng có chút ánh trăng lọt qua cửa sổ, nên cách chia đúng hết có trọng lượng $\frac12$, còn năm cách kia mỗi cách $\frac1{10}$. Khi đó mỗi dấu được tính theo trọng lượng của dòng chứa nó.

| Mũ được lấy | Trọng lượng | Số mũ đúng nhân trọng lượng | Ash | Birch | Cole |
|---|---:|---:|---:|---:|---:|
| A, B, C | 0,5 | 1,5 | 0,5 | 0,5 | 0,5 |
| A, C, B | 0,1 | 0,1 | 0,1 | 0 | 0 |
| B, A, C | 0,1 | 0,1 | 0 | 0 | 0,1 |
| B, C, A | 0,1 | 0 | 0 | 0 | 0 |
| C, A, B | 0,1 | 0 | 0 | 0 | 0 |
| C, B, A | 0,1 | 0,1 | 0 | 0,1 | 0 |
| **Tổng** | **1** | **1,8** | **0,6** | **0,6** | **0,6** |

Cộng ngang được $1{,}8$, còn cộng dọc được $0{,}6+0{,}6+0{,}6=1{,}8$. Vậy với hai biến ngẫu nhiên bất kỳ trên cùng những kết quả ấy, dù là người dưng hay anh em ruột,

$$E(X+Y)=E(X)+E(Y)$$

Ở đây $E$ là kỳ vọng. Nói bằng lời: **kỳ vọng của một tổng bằng tổng các kỳ vọng**, và không kèm điều kiện nào. Nếu mọi giá trị cùng được nhân với một số, chẳng hạn $40$, thì kỳ vọng cũng nhân lên $40$ lần, vì thừa số ấy có mặt trong từng tích của tổng.

::: {.verse}
**Mười chiếc mũ đen**

| Mười ông, mười mũ, một cơn
| Gió lùa, đèn tắt, chập chờn bóng đêm.
| Vớ bừa, nào có ai xem:
| Kẻ mang mũ chật, người đem thùng thình.
| Mỗi ông trúng được mũ mình,
| Mười phần có một; trung bình mười ông,
| Gộp mười phần nhỏ vào chung,
| Vừa tròn một mũ về cùng chủ xưa.
:::

## Mười chiếc mũ, và một triệu chiếc

Giờ thì mười ông ủy viên chỉ tốn một dòng. Hãy nhìn riêng một ông. Ông cầm một trong mười chiếc mũ sờ như nhau, nên xác suất được mũ của mình là $\frac1{10}$. Mà ông ấy thì có mười người:

$$10\cdot\frac1{10}=1$$

Vậy buổi tối ấy không may cũng không rủi, nó đúng là một buổi tối trung bình. Còn một triệu người với một triệu chiếc mũ? Mỗi người có xác suất một phần triệu, và có một triệu người. Đáp số lại là $1$. Cả một thành phố tung mũ lên trời, và trung bình chỉ một chiếc về đúng đầu.

![Hình 3. Với 3, 10 hay một triệu chiếc mũ: xác suất cho mỗi đầu nhỏ đi, số đầu nhiều lên. Các phần ghép lại vẫn là 1.](figs/03-vi.svg)

Đừng suy diễn quá con số ấy. Nó là giá trị trung bình, còn từng buổi tối thì có thể lệch xa. Với mười chiếc mũ, xác suất không chiếc nào đúng đầu là $\frac{1334961}{3628800}$, khoảng $0{,}368$. (Cách đếm $1334961$ trường hợp ấy được kể ở Chương 5.) Cứ ba buổi tối thì có hơn một buổi cả mười ông xuống đồi dưới những chiếc mũ sai.

![Hình 4. Mười chiếc mũ: xác suất có 0, 1, 2 chiếc đúng hoặc nhiều hơn, đã làm tròn. Không chiếc nào và đúng một chiếc gần như ngang nhau, còn trung bình là 1.](figs/04-vi.svg)

## Khi người dưng lại quan trọng

Oliver đã đặt bút chì xuống. Phép cộng dễ tính như thế thì phép nhân có dễ tính không?

Hãy nhân dấu của Ash với dấu của Birch. Tích chỉ bằng $1$ khi cả hai cùng đúng. Trong sáu dòng chỉ có dòng đầu là như vậy, nên kỳ vọng của tích là $\frac16$. Nhưng tích của hai kỳ vọng lại là $\frac13\cdot\frac13=\frac19$. Hai số ấy khác nhau. Khi Ash đã có mũ của mình thì chỉ còn hai chiếc cho Birch, và xác suất của ông tăng từ $\frac13$ lên $\frac12$. Phép nhân để ý những chuyện như thế.

Với các biến ngẫu nhiên độc lập thì nhân được. Hãy lấy một con xúc xắc đỏ và một con xanh. Nếu con đỏ ra $1$ thì trung bình của tích là $1\cdot3{,}5$, nếu ra $2$ thì là $2\cdot3{,}5$, rồi cứ thế, vì con xanh chẳng cần biết con đỏ ra mấy. Lấy trung bình theo sáu số của con đỏ, ta được $3{,}5\cdot3{,}5=12{,}25$.

![Hình 5. Trung bình của tổng bằng tổng các trung bình. Trung bình của tích thì không bằng tích các trung bình.](figs/05-vi.svg)

Bác giữ trạm thích phép cộng nhất. Hễ sáng nào mưa, bác lại cho mượn bốn mươi chiếc khăn khô, mỗi người chạy vào trú mưa một chiếc. Từ thứ Hai đến thứ Sáu, bác nên trông đợi bao nhiêu buổi sáng mưa? Những ngày cạnh nhau không phải là người dưng, như ngọn gió đã cho thấy, nhưng với phép cộng thì điều ấy không quan trọng. Mỗi ngày có xác suất $0{,}1$, vậy bác trông đợi $5\cdot0{,}1=0{,}5$ buổi mưa, tức là $40\cdot0{,}5=20$ chiếc khăn. Hai mươi chiếc mỗi tuần là con số có thể đem ra hiệu giặt. Nó cũng chỉ đáng tin ngang với con số một phần mười của bác, không hơn.

## Con đường đã đi

![Hình 6. Từ một bảng mũ đến quy tắc cho mọi phép cộng.](figs/06-vi.svg)

Dưới đầu cầu, mũ đã đổi lại xong từ lâu, và ông ủy viên cao nhất lại có thể cúi chào mà không phải giữ cái gì. Alice gấp tờ giấy đầy mũi tên của Oliver thành chiếc mũ nhỏ cho con mèo, là kẻ chẳng trông đợi gì. Bên trong mũ, cô bé viết:

::: {.verse}
**Ngang và dọc**

| Bảng có sáu dấu nhỏ,
| Cộng ngang rồi cộng dọc,
| Vẫn đủ sáu, chẳng thừa,
| Chẳng dấu nào trốn góc.
|
| Mỗi cột nhìn một người,
| Không hỏi ai quen ai.
| Tìm trung bình từng cột,
| Cộng hết, chẳng hề sai.
|
| Còn nhân thì phải hỏi
| Hai bên có quen nhau.
| Người dưng, nhân thoải mái,
| Người quen, tính lại mau!
:::

"Trung bình là một," giáo sư Abel nói và giơ cao ngọn đèn, vì đến lúc này mọi người đã tìm được que diêm khô. "Giả sử ở một thành phố nọ, tối nào cũng có đúng một chiếc mũ về đúng đầu. Còn ở thành phố kia, một tối cả mười chiếc đều đúng, rồi suốt chín tối sau không chiếc nào. Trung bình của họ cũng bằng trung bình của ta." Alice thử hình dung ba thành phố ấy. Một con số trung bình giấu đi những gì?

## Bí mật toán học

> **Biến ngẫu nhiên** trên một không gian xác suất hữu hạn là một hàm $X$ cho mỗi kết quả $\omega$ một số $X(\omega)$. **Kỳ vọng** của nó là
>
> $$E(X)=\sum_{\omega\in\Omega}p(\omega)\,X(\omega)=\sum_{x}x\cdot P(X=x)$$
>
> **Tính tuyến tính:** với mọi biến ngẫu nhiên $X,Y$ trên cùng một không gian và mọi số $a,b$,
>
> $$E(aX+bY)=a\,E(X)+b\,E(Y)$$
>
> Không cần độc lập, và với tổng của nhiều hơn hai biến cũng thế.
>
> **Các dấu:** nếu $X$ bằng $1$ khi $A$ xảy ra và bằng $0$ khi không xảy ra, thì $E(X)=P(A)$.
>
> **Tích:** nếu $X$ và $Y$ độc lập thì $E(XY)=E(X)\,E(Y)$. Thiếu điều kiện ấy thì có thể sai.

Cách đọc các ký hiệu: $\Omega$ là tập mọi kết quả, $p(\omega)$ là trọng lượng của một kết quả, và ký hiệu lớn nghĩa là "cộng hết lại". $P(X=x)$ là xác suất để $X$ nhận giá trị $x$. $X$ và $Y$ độc lập nếu mỗi giá trị của $X$ độc lập với mỗi giá trị của $Y$. Vì sao có tính tuyến tính: trong $\sum p(\omega)\,(aX(\omega)+bY(\omega))$, ta có thể cộng phần có $X$ trước, phần có $Y$ sau.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Biến ngẫu nhiên | Con số ở cuối dòng | Đếm một thứ gì đó trong mỗi kết quả |
| Kỳ vọng | Thanh đòn nằm ngang khi đỡ ở 1 | Một con số thay cho cả bảng |
| Không nhất thiết xảy ra | Chẳng ai gieo được 3,5 | Để khỏi ngồi chờ nó |
| Quy tắc cộng | Cùng những dấu ấy, ngang và dọc | Tìm trung bình mà khỏi cần biết ai quen ai |
| Dấu 0 và 1 | Đúng mũ của mình hay không | Tách một phép đếm khó thành những xác suất nhỏ |
| Quy tắc nhân | Ash và Birch, 1/6 và 1/9 | Lời nhắc: chỉ dùng khi độc lập |

## Thử nghĩ xem

1. Có hai mươi ba khách được mời. Mỗi người đến với xác suất $0{,}9$, nhưng các cặp vợ chồng thì cùng đến hoặc cùng không. Người nấu bếp nên trông đợi bao nhiêu khách?
2. Gieo hai con xúc xắc. Hãy tìm kỳ vọng của tổng bằng quy tắc cộng, rồi bằng $36$ ô của câu chuyện đầu tiên. Cách nào đỡ mất công hơn?
3. Oliver nói: "Kỳ vọng của con xúc xắc là $3{,}5$, vậy kỳ vọng của bình phương là $3{,}5^2=12{,}25$." Giá trị đúng là $\frac{91}6$, khoảng $15{,}17$. Sao quy tắc nhân không giúp được cậu?

::: {.answers}
**Lời giải.** 1. $23\cdot0{,}9=20{,}7$ khách. Việc các cặp đi cùng nhau làm cho từng buổi khác đi, nhưng không làm trung bình thay đổi. 2. $3{,}5+3{,}5=7$. Theo các ô: $2\cdot1+3\cdot2+4\cdot3+\dots+12\cdot1=252$, và $252/36=7$. Quy tắc cộng chỉ cần một dòng. 3. Bình phương là con xúc xắc nhân với chính nó, mà chẳng có gì quen với con xúc xắc hơn chính nó. Thừa số thứ nhất là $6$ thì thừa số thứ hai cũng là $6$. $(1+4+9+16+25+36)/6=\frac{91}6$.
:::

## Ghi chú lịch sử

**Ba shilling và bảy shilling.** Năm 1657, nhà khoa học Hà Lan Christiaan Huygens cho in một cuốn sách nhỏ về các trò may rủi. Ông mở đầu bằng hai bàn tay. Một tay có $3$ shilling, tay kia có $7$, bạn không biết tay nào, và bạn được chọn. Ông bảo với bạn điều đó đáng giá đúng $5$ shilling. Bản tiếng Anh năm 1714 phát biểu quy tắc rằng nếu tôi trông đợi $a$ hoặc $b$, và khả năng được mỗi thứ ngang nhau, thì kỳ vọng của tôi đáng giá một nửa của $a+b$. Chẳng có bàn tay nào cầm năm shilling cả.

*Nguồn: Christiaan Huygens, "The Value of all Chances in Games of Fortune", London 1714, bản in lại trên trang của Đại học Dartmouth.*
