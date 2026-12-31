---
title: Tổng ở mép bảng
form: 2
quote: "Trong nhà này có chữ gì tôi cũng đọc rồi, chỉ có điều lần nào cũng đọc từ mặt sau."
by: "Tờ giấy thấm"
---

Euclid ngủ một giấc rất ngon. Con mèo đen tuyền, nên nhìn lông không ai biết mèo ta vừa nằm lên cái gì. Nhìn tờ giấy thì biết. Ở giữa cái bảng của bác thợ diều, chỗ hôm qua có chín con số, bây giờ là một đám mây xám có hai cái tai.

Các tổng ở mép bảng vẫn còn. Bác chép chúng từ buổi sáng nên mực đã khô. Chỉ chín ô ở giữa là còn ướt. Giá còn bảng "nhiều nhất" thì quy tắc bốn góc sẽ trả lại đủ chín số. Nhưng bảng ấy đã vào lò cùng tờ giấy cũ.

"Ba ngày thả diều đấy," bác thợ diều nói, rồi nhìn ra cửa sổ xem gió. Cậu Oliver cầm lấy bút chì. Cậu bảo số ở mép là do các số bên trong cộng lại, vậy chỉ cần đi ngược đường cũ là xong. Nhưng có đường ngược không?

![Hình 1. Phần con mèo để lại. Các tổng ở mép đã khô, chín ô ở giữa không đọc được nữa.](figs/01-vi.svg)

## Phép cộng chỉ đi một chiều

Trước hết hãy xem đường đi xuôi. Hàng trên cùng từng là 1, 8 và 21, tức là tất cả những con diều kéo 3 kilôgam. Một con diều không thể có hai độ cao cùng lúc, nên không con nào bị đếm hai lần, và ở mép là $1+8+21=30$. Mỗi cột cũng vậy, cộng lại thành số con diều có cùng một độ cao.

Bây giờ nhắm mắt lấy một trong một trăm con diều, như ở câu chuyện trước, khi mười lăm con cho cầu tàu còn ở trong lưới. Độ cao của nó là $X$, sức kéo là $Y$. Khi ấy mỗi ô là xác suất của một cặp, chẳng hạn $P(X=3,\,Y=2)=0{,}13$. Bảng các xác suất này là phân phối đồng thời, và ta cũng cộng được trong đó:

$$P(X=3)=0{,}21+0{,}13+0{,}02=0{,}36.$$

Đó là quy tắc chung cho mọi cặp số có bảng. Muốn có phân phối của riêng độ cao, ta giữ một độ cao và cộng theo mọi sức kéo. Muốn có phân phối của riêng sức kéo, ta giữ một sức kéo và cộng theo mọi độ cao. Vì các tổng ấy viết ở mép, tức là ở biên của bảng, mỗi phân phối này gọi là một **phân phối biên** (có sách gọi là phân phối lề).

Nửa giờ sau, Oliver có một bảng đầy đủ. Cậu chọn cho ô đầu một số vừa vặn, rồi cứ thế điền tiếp.

| Bảng của Oliver | Cao 1 | Cao 2 | Cao 3 | Tổng |
|---|---:|---:|---:|---:|
| **Kéo 3** | 8 | 11 | 11 | 30 |
| **Kéo 2** | 12 | 17 | 16 | 45 |
| **Kéo 1** | 7 | 9 | 9 | 25 |
| **Tổng** | 27 | 37 | 36 | 100 |

Tổng nào cũng đúng. Nhưng bác thợ diều còn giữ hóa đơn của ông trưởng bến cảng. Bác đã tìm được 15 con cao 3 và kéo nhiều nhất 2, còn bảng của Oliver lại có $16+9=25$ con.

## Đổi chỗ ở bốn góc

Oliver không cộng sai chỗ nào. Cái khó nằm sâu hơn, và cô bé Alice chỉ ra bằng một phép đổi ở bốn ô.

Lấy một bảng vừa với mép. Chọn hai hàng và hai cột. Chúng gặp nhau ở bốn ô, như bốn góc của một hình chữ nhật. Ở góc thứ nhất thêm 2, góc kế bên bớt 2, góc tiếp theo thêm 2, góc cuối bớt 2. Trong mỗi hàng đã chọn, một ô tăng 2 và một ô giảm 2. Trong mỗi cột đã chọn cũng thế. Vậy không tổng nào ở mép thay đổi.

![Hình 2. Một lần đổi ở bốn góc của bảng thật. Bốn ô thay đổi, còn mép thì không.](figs/02-vi.svg)

Miễn là không ô nào xuống dưới 0, cứ nhìn mép thì không phân biệt được bảng mới với bảng cũ. Có nhiều cách đổi như thế, và có thể đổi hết lần này đến lần khác. Một chương trình nhỏ thử mọi số nguyên và tìm được 129 440 bảng có cùng mép này. Trong đó có một bảng thật.

::: {.verse}
**Mép bảng biết gì**

| Chín con số dính vào lông,
| Mép khô giữ được tổng trong từng hàng.
| Bốn con diều đổi chỗ ngang,
| Tổng hàng, tổng cột vẫn mang số này.
| Mép nhìn chẳng thấy đổi thay,
| Bên trong bốn số từ nay sai rồi.
:::

Dù vậy, mép bảng vẫn có giá trị. Trên tấm bảng đen cạnh cửa còn ghi đơn hàng cho ban công hôm thứ ba, cao nhiều nhất 2 và kéo nhiều nhất 2: $17+6+9+23=55$. Đó là một khối gồm hai hàng và hai cột. Có bốn số ấy và có mép bảng, bác thợ diều tìm các số khác bằng phép trừ. Ở cột đầu, ô trên cùng là $27-17-9=1$, ở cột thứ hai là $37-6-23=8$. Hàng dưới cùng thiếu $25-17-6=2$, hàng giữa thiếu $45-9-23=13$. Ô cuối cùng là $30-1-8=21$. Thế là bác không phải thả lại một trăm con diều. Không có tấm bảng đen thì đành phải thả.

## Hai bảng giá

Bác ghim tờ giấy mới lên xà nhà, cao hơn chỗ một con mèo nhảy tới. Rồi bác nghĩ đến giá bán. Cách thứ nhất: mỗi trăm mét độ cao tính một xu, mỗi kilôgam sức kéo tính một xu. Con diều có hai số $x$ và $y$ giá $x+y$ xu. Cách thứ hai là nhân, vậy giá $x\cdot y$ xu.

Một con diều lấy bừa có giá trung bình bao nhiêu? Ở Chương 4, trung bình, còn gọi là kỳ vọng $E$, là một tổng: mỗi giá trị nhân với xác suất của nó. Ở đây mỗi ô của bảng có một giá và một xác suất, và quy tắc vẫn như cũ. Với cách thứ hai, tính lần lượt từng hàng, ta được

$$\begin{gathered}\tfrac1{100}\bigl(3\cdot1+6\cdot8+9\cdot21\\{}+2\cdot9+4\cdot23+6\cdot13\\{}+1\cdot17+2\cdot6+3\cdot2\bigr)=4{,}63.\end{gathered}$$

| Giá trung bình | Bảng thật | Bảng của Oliver |
|---|---:|---:|
| Cách thứ nhất, $x+y$ | 4,14 | 4,14 |
| Cách thứ hai, $x\cdot y$ | 4,63 | 4,29 |

Với cách thứ nhất, bảng của Oliver dùng được. Hãy tưởng tượng cả một trăm con diều bày trên quầy. Ta có thể trả hết tiền độ cao trước, rồi mới trả tiền sức kéo. Độ cao cộng lại là $27+2\cdot37+3\cdot36=209$ xu, sức kéo cộng lại là $25+2\cdot45+3\cdot30=205$ xu. Vậy trung bình là $2{,}09+2{,}05=4{,}14$, và chỉ cần đến mép bảng. Vì thế kỳ vọng của một tổng luôn bằng tổng các kỳ vọng, dù hai con số có dính dáng đến nhau hay không.

Cách thứ hai không trả làm hai đợt được. Nó hỏi độ cao nào gặp sức kéo nào, mà điều ấy viết ở bên trong. Trong bảng thật, diều bay cao thì kéo khỏe, số lớn gặp số lớn, nên giá trung bình cao hơn.

![Hình 3. Cùng một mép, hai phần ruột khác nhau. Tổng không nhận ra, tích thì có.](figs/03-vi.svg)

## Hai dải ruy băng trên một sợi dây

Diều thì phải có đuôi. Bác thợ diều lấy một sợi dây dài một mét, buộc hai dải ruy băng vào đó, mỗi dải ở một chỗ tùy may rủi, phân phối đều trên cả sợi dây, và hai chỗ độc lập với nhau. Gọi chỗ của dải bên trái là $X$, chỗ của dải bên phải là $Y$, đo bằng mét từ đầu trái. Nói được gì về cặp này?

Ở đây không có ô nào, vì mỗi điểm riêng lẻ có xác suất 0. Vậy hãy vẽ mặt phẳng. Dải buộc trước ở chỗ $u$, dải buộc sau ở chỗ $v$, cho một điểm trong hình vuông cạnh 1, và ở đó xác suất là diện tích. Nhưng nhìn sợi dây thì không biết dải nào buộc trước. Nếu dải đầu ở $0{,}3$ và dải sau ở $0{,}8$ thì sợi dây trông y như khi dải đầu ở $0{,}8$ và dải sau ở $0{,}3$. Cả hai lần đều có $X=0{,}3$ và $Y=0{,}8$. Vậy hai điểm $(0{,}3;\ 0{,}8)$ và $(0{,}8;\ 0{,}3)$ của hình vuông nhập làm một, đúng như khi gấp hình vuông theo đường chéo. Khi ấy tất cả nằm trên hình tam giác có $x<y$, thành hai lớp.

![Hình 4. Hình vuông được gấp lại. Trên hình tam giác, xác suất dày 2.](figs/04-vi.svg)

Ở Chương 3, mật độ là độ dày trên một đường thẳng, và xác suất là diện tích. Bây giờ độ dày nằm trên một mặt phẳng. Đó là **hàm mật độ đồng thời** $f(x;\ y)$, và xác suất là thể tích: cộng độ dày trên cả vùng. Ở đây độ dày là 2 trên tam giác và là 0 ở mọi chỗ khác. Tam giác có diện tích $\frac12$, nên tổng cộng là $2\cdot\frac12=1$, đúng như phải thế.

Hãy hỏi thử một câu. Xác suất để hai dải ruy băng cách nhau hơn nửa mét là bao nhiêu? Đó là vùng $y>x+\frac12$, một tam giác nhỏ hơn có hai cạnh $\frac12$, diện tích $\frac18$. Vậy xác suất là $2\cdot\frac18=\frac14$.

Nếu độ dày không đều thì ta cắt khối ấy thành lát, cộng dọc từng lát, rồi cộng các lát lại. Tích phân chính là phép cộng rất nhiều phần mỏng như thế, đã gặp trong tập giải tích (N1). Đổi thứ tự hai lần cộng mà kết quả vẫn thế, điều này ta tạm tin, lý do nằm ở tập giải tích nhiều biến (N2).

Còn mép bảng ở đâu? Giữ $x$ đứng yên. Lát ở đó đi từ $y=x$ lên đến $y=1$. Lát dài $1-x$, dày 2, nên có diện tích

$$f_X(x)=\int_x^{1}2\;dy=2\cdot(1-x).$$

Tích phân này đọc là: cộng độ dày 2 lại, từ $y=x$ đến $y=1$.

Đây là **hàm mật độ biên** của riêng dải bên trái, chữ $X$ nhỏ cho biết của ai. Nó chính là tổng ở mép bảng, chỉ khác là một lát thay cho một cột. Dải bên trái hay nằm gần đầu trái nhất, chỗ các lát dài. Xác suất để nó nằm ở nửa đầu của sợi dây là diện tích dưới đường này từ 0 đến $\frac12$, một hình thang có hai đáy 2 và 1, nên bằng $\frac{2+1}2\cdot\frac12=\frac34$.

![Hình 5. Lát ở x được cộng lại, thành một độ cao ở mép.](figs/05-vi.svg)

## Một cặp không có độ dày

Một tối nọ bác thợ diều mệt, buộc cả hai dải bằng một nút. Cái nút ấy ở đâu trên dây vẫn là chuyện may rủi. Bây giờ $Y=X$, và mọi điểm $(X;\ Y)$ đều nằm trên đường chéo. Mỗi dải xét riêng vẫn có mật độ, bằng 1 trên cả sợi dây. Cặp thì không có. Đường thẳng có diện tích 0, độ dày nào nhân với 0 cũng là 0, mà xác suất của tất cả phải là 1.

![Hình 6. Một nút cho cả hai dải. Tất cả xác suất nằm trên một đường thẳng, không độ dày nào chứa nổi.](figs/06-vi.svg)

Cặp này vẫn có phân phối đồng thời, vì với mỗi vùng ta vẫn nói được bao nhiêu phần đường chéo nằm trong đó. Chỉ là nó không có hàm mật độ.

## Con đường đã đi

![Hình 7. Từ các ô đến mép, và vì sao không có đường về.](figs/07-vi.svg)

Mép bảng do bên trong cộng lại mà thành. Muốn đi ngược thì chỉ có mép là chưa đủ. Oliver hỏi thế có phải không bao giờ được điền bảng từ mép không. Bác thợ diều không nghĩ vậy. Bác biết hai ngọn gió, một từ biển, một từ đồi, mà theo bác thấy thì chẳng dính dáng gì đến nhau. Với một cặp như thế, chỉ cần mép bảng là đủ.

Vậy phải viết số nào vào các ô?

## Bí mật toán học

> **Cặp rời rạc (có các ô):** nếu $X$ và $Y$ nhận những giá trị riêng lẻ với xác suất $p(x;\ y)=P(X=x,\,Y=y)$ thì các phân phối biên là
>
> $$P(X=x)=\sum_yp(x;\,y),\qquad P(Y=y)=\sum_xp(x;\,y).$$
>
> **Cặp liên tục (có độ dày):** $(X;\ Y)$ có hàm mật độ đồng thời $f\ge0$ nếu xác suất của mỗi vùng $B$ là thể tích trên $B$,
>
> $$P((X;\,Y)\in B)=\iint_Bf(x;\,y)\,dx\,dy.$$
>
> Thể tích của tất cả là 1. Các hàm mật độ biên là
>
> $$f_X(x)=\int f(x;\,y)\,dy,\qquad f_Y(y)=\int f(x;\,y)\,dx.$$
>
> **Kỳ vọng:** $E[g(X;\ Y)]$ là tổng của $g(x;\ y)\,p(x;\ y)$, hoặc tích phân của $g(x;\ y)\,f(x;\ y)$, nếu tổng hay tích phân ấy vẫn hội tụ khi thay $g$ bằng $\lvert g\rvert$.
>
> **Không có đường về:** các phân phối biên không xác định được phân phối đồng thời.

Dấu $\sum_y$ nghĩa là cộng theo mọi giá trị của $y$. Hai dấu $\iint$ nghĩa là cộng những tấm ván mỏng theo hai chiều, trên vùng $B$. Tích phân không ghi cận ở đây chạy trên cả đường thẳng, và ở ngoài tam giác thì chỉ cộng thêm những số 0. Điều kiện với $\lvert g\rvert$ nghĩa là: bỏ hết dấu trừ đi thì tổng vẫn hữu hạn. Với một bảng chín ô thì lúc nào cũng vậy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phân phối biên | Mép giấy đã khô | Từ bảng của cả hai tìm phân phối của một số |
| Đổi ở bốn góc | Hai góc thêm, hai góc bớt | Thấy rằng mép không quyết định bên trong |
| Kỳ vọng của tổng | Trả tiền độ cao trước, sức kéo sau | Chỉ cần dùng mép |
| Kỳ vọng của tích | Diều bay cao thì kéo khỏe | Biết khi nào phải nhìn vào bên trong |
| Hàm mật độ đồng thời | Hình vuông gấp lại, dày 2 | Biến xác suất thành thể tích |
| Hàm mật độ biên | Một lát cộng lại | Từ độ dày tìm ra một số riêng |
| Không có mật độ | Một nút cho hai dải ruy băng | Nhớ rằng đường thẳng không có diện tích |

## Thử nghĩ xem

1. Hãy lập một bảng hai hàng hai cột có cả bốn tổng ở mép là 50 và có một ô bằng 0. Rồi lập một bảng khác cùng mép mà không ô nào bằng 0.
2. Với hai dải ruy băng, xác suất để dải bên phải cách đầu trái xa hơn hai lần dải bên trái là bao nhiêu?
3. Hàm mật độ biên của dải bên phải là gì? Vì sao nó giống hàm của dải bên trái soi trong gương?

::: {.answers}
**Lời giải.** 1. Chẳng hạn hàng đầu là 50, 0 và hàng sau là 0, 50. Đổi 25 ở bốn góc thì ô nào cũng thành 25. 2. Trong vùng $y>2x$, lát ở $x$ đi từ $2x$ đến 1, và chỉ có khi $x$ không quá $\frac12$. Vùng ấy là tam giác có diện tích $\frac12\cdot1\cdot\frac12=\frac14$, nên xác suất là $\frac12$. 3. Lát ở độ cao $y$ đi từ $x=0$ đến $x=y$, nên $f_Y(y)=2y$. Quay ngược sợi dây lại thì dải bên phải trở thành dải bên trái.
:::

## Ghi chú lịch sử

**Cái cào của cục điều tra dân số.** Năm 1940, cuộc điều tra dân số Hoa Kỳ chỉ hỏi một số câu với một phần người dân. Phần dân được hỏi ấy gọi là mẫu, và từ mẫu người ta lập được những bảng đủ mọi ô. Với toàn dân, có những thứ chỉ biết tổng ở mép. Hai bên không hoàn toàn khớp nhau. Trong một bài báo năm 1940, W. Edwards Deming và Frederick Stephan chỉ ra cách sửa nhẹ bảng lập từ mẫu để các mép đúng như của toàn dân. Một dạng làm nhanh của cách này chỉnh cho đúng các hàng, rồi đúng các cột, rồi lại các hàng, và tiếp tục như thế. Ở cục điều tra, người ta gọi việc ấy là "cào" (raking). Lúc bắt đầu phải có các ô bên trong của bảng lập từ mẫu, vì chỉ từ các mép thì không tìm ra chúng.

*Nguồn: S. E. Fienberg, "W. Edwards Deming", trong Statisticians of the Centuries, Springer, in lại trong Encyclopedia of Mathematics.*
