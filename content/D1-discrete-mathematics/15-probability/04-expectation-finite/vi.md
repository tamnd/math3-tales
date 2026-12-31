---
title: Có thể trông đợi bao nhiêu
form: 2
quote: "Trung bình mỗi ngày tôi nằm đúng đầu một lần. Hôm nay tôi chẳng nằm trên đầu ai."
by: "Một trong mười chiếc mũ đen"
---

Cái giá mũ của trạm thời tiết đứng ngay cạnh cửa sổ, và đó là một sai lầm đã kéo dài sáu mươi năm. Tối thứ Tư, sai lầm ấy bỗng thành ra mười cái một lúc. Cơn gió đã thổi tắt đèn và hất mười chiếc mũ đen xuống sàn, còn bao diêm thì nằm trong vũng nước trà.

Thế là mười ông ủy viên, mỗi ông nhặt một chiếc mũ trong bóng tối, đội lên, rồi xuống đồi với vẻ trang nghiêm mà chiếc mũ cho phép. Mười chiếc cùng một kiểu, tên chủ ghi ở mặt trong. Đến ngọn đèn đường đầu cầu, các ông mới giở ra xem. Trước đó, chín ông đã nhận thấy cái đầu mình đổi cỡ. Ông cao nhất đội mũ như đậy vung, còn một ông khác phải có người dắt khuỷu tay, vì mũ sụp xuống tận cằm.

Oliver, người đi theo để dắt cái khuỷu tay ấy, trở về với kết quả: mười chiếc thì một chiếc đúng đầu. Thế là may hay rủi? Alice muốn biết một buổi tối như vậy thì có thể trông đợi bao nhiêu chiếc mũ đúng.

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

Cột cuối cho mỗi kết quả một con số. Một quy tắc như thế gọi là **biến ngẫu nhiên**. Cái tên hứa hẹn nhiều quá: khi bạn nhìn vào thì chẳng có gì trong đó biến đổi, sự ngẫu nhiên chỉ nằm ở chỗ bạn rơi vào dòng nào. Bây giờ hãy nhân mỗi giá trị với trọng lượng của nó rồi cộng lại:

$$3\cdot\frac16+1\cdot\frac36+0\cdot\frac26=1$$

Đó là **kỳ vọng** của biến ngẫu nhiên, cũng gọi là giá trị trung bình: giá trị nhân trọng lượng, rồi lấy tổng. Nếu các ông ủy viên đánh rơi mũ trong rất nhiều buổi tối thì tính ra mỗi tối khoảng một chiếc về đúng đầu.

![Hình 1. Các giá trị 0, 1 và 3 đặt trên một thanh đòn cùng với trọng lượng của chúng. Đỡ thanh ở kỳ vọng 1 thì nó nằm ngang.](figs/01-vi.svg)

Đừng ngồi chờ kỳ vọng xảy ra. Với ba chiếc mũ, không bao giờ có đúng $2$ chiếc đúng, vì hai ông đã có mũ của mình thì chiếc thứ ba cũng đúng chủ. Còn con xúc xắc có kỳ vọng $(1+2+3+4+5+6)/6=3{,}5$, dù chưa ai gieo được ba rưỡi. Con số ấy chỉ cho biết điểm giữa của mọi trọng lượng nằm ở đâu, thế thôi.

## Cộng dọc thay cho cộng ngang

Với mười chiếc mũ thì bảng phải có $3\,628\,800$ dòng. Tờ giấy của Oliver thì đã kín rồi. Nhưng hãy nhìn lại các dấu trong bảng nhỏ. Có sáu dấu. Alice đã cộng ngang, hết dòng này đến dòng khác. Nếu cộng dọc thì sao?

![Hình 2. Vẫn sáu dấu ấy, cộng ngang rồi cộng dọc. Không dấu nào mất đi, cũng không có thêm dấu nào.](figs/02-vi.svg)

Trong cột của Ash có hai dấu. Hai dòng trên sáu: đó là xác suất $\frac13$ để Ash được mũ của mình. Birch cũng $\frac13$, Cole cũng vậy. Cộng lại:

$$\frac13+\frac13+\frac13=1$$

Vẫn là số $1$ ấy, và nó phải thế, vì vẫn là sáu dấu ấy. Một đống dấu chẳng bận tâm bạn đếm nó theo chiều nào.

Giờ hãy để ý những điều bạn *không* cần đến. Trong cột của Ash, bạn chưa lần nào hỏi Birch đội gì. Ai lấy mũ của ai, ai xô ai, ai vướng đường ai: tất cả đều có trong bảng, ở cách các dấu nằm rải ra trên các dòng. Cột của Ash không nhìn thấy chuyện đó. Nó chỉ đếm xem Ash đúng bao nhiêu lần. Vậy nên với phép cộng, các ông có dính dáng gì đến nhau hay không thì kết quả vẫn thế.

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

Ở đây $E$ là kỳ vọng. Nói bằng lời: **kỳ vọng của một tổng bằng tổng các kỳ vọng**, và không kèm điều kiện nào.

::: {.verse}
**Mười chiếc mũ đen**

| Mười ông, mười mũ, một cơn
| Gió lùa, đèn tắt, chập chờn bóng đêm.
| Vớ bừa, chụp vội mà đem
| Về nhà, chiếc chật, chiếc mềm, chiếc to.
| Đầu ông nào cũng tự lo:
| Một phần mười trúng mũ cho chính mình.
| Mười phần cộng lại thình lình
| Vừa tròn là một: trung bình một ông.
:::

## Mười chiếc mũ, và một triệu chiếc

Giờ thì mười ông ủy viên chỉ tốn một dòng. Hãy nhìn riêng một ông. Ông cầm một trong mười chiếc mũ sờ như nhau, nên xác suất được mũ của mình là $\frac1{10}$. Mà ông ấy thì có mười người:

$$10\cdot\frac1{10}=1$$

Vậy buổi tối ấy không may cũng không rủi, nó ở mức trung bình. Còn một triệu người với một triệu chiếc mũ? Mỗi người có xác suất một phần triệu, và có một triệu người. Một. Cả một thành phố tung mũ lên trời, và trung bình chỉ một chiếc về đúng đầu.

![Hình 3. Với 3, 10 hay một triệu chiếc mũ: xác suất cho mỗi đầu nhỏ đi, số đầu nhiều lên. Các phần ghép lại vẫn là 1.](figs/03-vi.svg)

Đừng đọc ra nhiều hơn những gì có trong đó. Số một ấy là giá trị trung bình, còn từng buổi tối thì muốn sao cũng được. Với mười chiếc mũ, xác suất không chiếc nào đúng đầu là $\frac{1334961}{3628800}$, khoảng $0{,}368$. (Cách đếm $1334961$ trường hợp ấy được kể ở Chương 5.) Cứ ba buổi tối thì có hơn một buổi cả mười ông xuống đồi dưới những chiếc mũ sai, mà định lý vẫn chẳng sao cả.

![Hình 4. Mười chiếc mũ: xác suất có 0, 1, 2 chiếc đúng hoặc nhiều hơn, đã làm tròn. Không chiếc nào và đúng một chiếc gần như ngang nhau, còn trung bình là 1.](figs/04-vi.svg)

## Khi người dưng lại quan trọng

Oliver đã đặt bút chì xuống. Phép cộng dễ tính như thế thì phép nhân có dễ tính không?

Hãy nhân dấu của Ash với dấu của Birch. Tích chỉ bằng $1$ khi cả hai cùng đúng. Trong sáu dòng chỉ có dòng đầu là như vậy, nên kỳ vọng của tích là $\frac16$. Nhưng tích của hai kỳ vọng lại là $\frac13\cdot\frac13=\frac19$. Hai số ấy khác nhau. Khi Ash đã có mũ của mình, Birch bớt được một người tranh, và phép nhân để ý những chuyện như thế.

Với các biến ngẫu nhiên độc lập thì nhân được, và đó chính là quy tắc nhân hồi sáng, mặc thêm chiếc áo mới. Với hai con xúc xắc, kỳ vọng của số đỏ nhân số xanh là $3{,}5\cdot3{,}5=12{,}25$. Vậy cộng thì lúc nào cũng được, còn nhân thì chỉ với người dưng.

![Hình 5. Trung bình của tổng bằng tổng các trung bình. Trung bình của tích thì không bằng tích các trung bình.](figs/05-vi.svg)

Bác giữ trạm thích phép cộng nhất. Hễ sáng nào mưa, bác lại cho anh đưa sữa và bác đưa thư mượn bốn mươi chiếc khăn khô. Từ thứ Hai đến thứ Sáu, bác nên trông đợi bao nhiêu buổi sáng mưa? Những ngày cạnh nhau không phải là người dưng, như ngọn gió đã cho thấy. Nhưng bác chẳng cần bận tâm. Mỗi ngày có xác suất $0{,}1$, vậy bác trông đợi $5\cdot0{,}1=0{,}5$ buổi mưa, tức là $40\cdot0{,}5=20$ chiếc khăn. Chưa ai từng thấy nửa buổi sáng mưa. Còn trung bình hai mươi chiếc khăn mỗi tuần, tính cả năm, thì là con số có thể đem ra hiệu giặt. Nó cũng chỉ đáng tin ngang với con số một phần mười của bác, không hơn.

## Con đường đã đi

![Hình 6. Từ một bảng mũ đến quy tắc cho mọi phép cộng.](figs/06-vi.svg)

Dưới đầu cầu, mũ đã đổi lại xong từ lâu, và ông ủy viên cao nhất lại có thể cúi chào mà không phải giữ cái gì. Alice gấp tờ giấy đầy mũi tên của Oliver thành chiếc mũ nhỏ cho con mèo, là kẻ chẳng trông đợi gì. Bên trong mũ, cô viết:

::: {.verse}
**Ngang và dọc**

| Bảng có bao nhiêu dấu,
| Cộng ngang hay dọc thì
| Vẫn chừng ấy dấu đó,
| Chẳng mất dấu nào đi.
|
| Mỗi cột nhìn một người,
| Không hỏi ai quen ai.
| Tìm trung bình từng cột,
| Cộng hết, chẳng hề sai.
|
| Còn nhân thì phải hỏi
| Hai bên có quen nhau.
| Người dưng, nhân thoải mái;
| Quen rồi, coi chừng đau.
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
| Kỳ vọng | Thanh đòn nằm ngang khi đỡ ở 1 | Một con số cho điểm giữa |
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

**Ba shilling và bảy shilling.** Năm 1657, nhà khoa học Hà Lan Christiaan Huygens cho in một cuốn sách nhỏ về các trò may rủi, tác phẩm in đầu tiên về đề tài này. Ông mở đầu bằng hai bàn tay. Một tay có $3$ shilling, tay kia có $7$, bạn không biết tay nào, và bạn được chọn. Ông bảo với bạn điều đó đáng giá đúng $5$ shilling. Bản tiếng Anh năm 1714 phát biểu quy tắc rằng nếu tôi trông đợi $a$ hoặc $b$, và khả năng được mỗi thứ ngang nhau, thì kỳ vọng của tôi đáng giá một nửa của $a+b$. Chẳng có bàn tay nào cầm năm shilling cả.

*Nguồn: Christiaan Huygens, "The Value of all Chances in Games of Fortune", London 1714, bản in lại trên trang của Đại học Dartmouth.*
