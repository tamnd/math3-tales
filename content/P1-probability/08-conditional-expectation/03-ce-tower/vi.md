---
title: Phỏng đoán cũng là may rủi
form: 2
quote: "Bị gấp làm tư, bị soi lên mặt trời, bị mèo ngửi, tất cả chỉ vì có hai chữ."
by: "Mảnh giấy trong tay bà đan giỏ"
---

Nan tre cho giỏ của Alice phải ngâm nước ngay tối nay, nên bà đan giỏ cần một con số. Câu trả lời nằm trong tay bà. Trên mảnh giấy gấp tư, bác làm vườn đã ghi cây của Alice mọc trên đất nào, đất cát, đất sét hay đất thịt. Giấy đề gửi Alice, mà cô bé thì còn đang lùng con mèo khắp vườn. Oliver nảy ra ý đọc từ bên ngoài. Cậu giơ mảnh giấy lên mặt trời, xoay ngang xoay dọc, rồi đánh vần được hai chữ "dưa cải". Chữ của bác làm vườn đã làm khó cả những đôi mắt tinh hơn thế.

Không có mảnh giấy thì phỏng đoán tốt nhất là $4$, trung bình của cả hai mươi cây. Có mảnh giấy rồi thì sẽ là một số khác. Bà đan giỏ muốn ghi luôn số khác ấy bây giờ, khi giấy còn chưa mở. Bà ghi được gì?

![Hình 1. Trong giấy ghi một loại đất. Mười cây trong vườn đứng trên đất cát, năm cây trên đất sét, năm cây trên đất thịt. Con mèo trèo lên thùng ngửi giấy, mà chẳng ai báo cho Alice.](figs/01-vi.svg)

## Một tấm thẻ thay cho một con số

Một số thì không ghi được, nhưng ba số thì được. Bà lấy một tấm thẻ và viết: đất cát $2$, đất sét $5$, đất thịt $7$. Đó là trung bình của ba loại đất ở câu chuyện thứ nhất. Ai mở giấy ra chỉ việc dò loại đất ấy trên thẻ là có ngay phỏng đoán tốt nhất. Phần phải nghĩ đã nghĩ xong từ trước.

Chừng nào giấy còn gấp, số nào trên thẻ sẽ được dùng vẫn là chuyện may rủi. Bàn tay trong mũ rơm đã định đoạt rồi, nhưng những người đứng ở cổng chưa ai biết kết quả.

| Chữ trong giấy | Xác suất | Số trên thẻ |
|---|---:|---:|
| đất cát | 1/2 | 2 |
| đất sét | 1/4 | 5 |
| đất thịt | 1/4 | 7 |

Một số phụ thuộc vào may rủi là một biến ngẫu nhiên, như ở Chương 3. Thế là chính phỏng đoán tốt nhất cũng thành biến ngẫu nhiên. Gọi $X$ là loại đất, $Y$ là số giỏ. Với một loại đất $x$ đã đọc được, $g(x)=E[Y\mid X=x]$ là một số, chẳng hạn $g(\text{đất sét})=5$. Với loại đất $X$ còn nằm trong giấy, ta viết

$$E[Y\mid X]=g(X)$$

và đọc là "kỳ vọng của $Y$ khi biết $X$". Chữ $x$ nhỏ là mảnh giấy đã mở, chữ $X$ lớn là mảnh giấy còn gấp.

![Hình 2. Ở trên là số giỏ của một cây. Ở dưới là phỏng đoán tốt nhất sau khi đọc giấy. Hình dưới chỉ có ba chỗ, và ba chỗ ấy nằm gần giữa hơn.](figs/02-vi.svg)

Hai hình có họ với nhau, nhưng không nói cùng một điều. Cây có thể cho $9$ giỏ. Phỏng đoán tốt nhất thì không khi nào quá $7$, vì chẳng loại đất nào hứa nhiều hơn thế.

## Trông đợi gì ở một tin mới

Oliver mê tấm thẻ. Cậu bảo đọc giấy xong thì bao giờ cũng biết nhiều hơn, thế thì xét trung bình phỏng đoán phải tăng lên. Có thật không?

Ta lấy trung bình của tấm thẻ, mỗi số nhân với xác suất của nó:

$$E\bigl[E[Y\mid X]\bigr]=\tfrac12\cdot2+\tfrac14\cdot5+\tfrac14\cdot7=4$$

Lại đúng là phỏng đoán cũ. Ở câu chuyện thứ nhất, phép tính này dùng để gộp ba trung bình. Bây giờ nó nói một điều về tin tức. Mảnh giấy có thể nâng phỏng đoán lên $7$, có thể dìm nó xuống $2$, nhưng xét trung bình thì chẳng nâng cũng chẳng dìm. Giả sử chưa mở giấy mà ta đã biết phỏng đoán mới, xét trung bình, sẽ cao hơn $4$. Thế thì ngay từ đầu số $4$ đã quá thấp.

Nhìn vào các cây thì thấy rõ. Bác làm vườn cứ chia đều số giỏ giữa những cây cùng một loại đất, cho đến khi cây nào trên đất ấy cũng có bằng nhau. Khi đó mỗi cây mang đúng con số trên thẻ.

![Hình 3. San đều trong từng loại đất làm đổi từng cây, còn tổng thì giữ nguyên.](figs/03-vi.svg)

Không thêm giỏ nào, cũng chẳng bớt giỏ nào. Trước là $80$, sau vẫn là $80$, cả hai lần đều hai mươi cây, nên hai lần trung bình đều bằng $4$. Đó là **quy tắc tháp**: kỳ vọng của kỳ vọng có điều kiện chính là kỳ vọng ban đầu. Tên trong nhiều giáo trình là công thức kỳ vọng toàn phần, cùng họ với công thức xác suất toàn phần của Chương 2.

Có hai mảnh giấy thì quy tắc vẫn đúng. Giả sử mảnh đầu chỉ ghi sơ, "cát" hay "không phải cát". Mười cây không mọc trên đất cát cho $25+35=60$ giỏ, nên phỏng đoán là $2$ hoặc $6$. Sau đó mảnh thứ hai ghi rõ loại đất. Từ $6$, phỏng đoán đi tiếp đến $5$ hoặc $7$, mỗi bên với xác suất $1/2$, và $\tfrac12\cdot5+\tfrac12\cdot7$ lại bằng $6$.

![Hình 4. Số trong mỗi vòng tròn là trung bình của những số mà các mũi tên của nó dẫn tới.](figs/04-vi.svg)

San đều số giỏ thì thấy như sau. Sau mảnh giấy thứ hai, trong mười cây ngoài đất cát có năm cây mang số $5$ và năm cây mang số $7$. San đều mười cây ấy, cây nào cũng $6$. Mười cây đất cát mỗi cây $2$. San đều cả hai mươi, cây nào cũng $4$. Ai san thẳng cả hai mươi cây một lần thì cũng được $4$. Các mảnh giấy xếp thành tầng, tầng dưới ghi rõ, tầng trên ghi sơ, nên quy tắc mới có tên là tháp.

## Cả cây được bao nhiêu xu?

Người mua trả tiền theo giỏ, và giá tùy loại đất. Táo đất cát nhỏ mà ngọt, $6$ xu một giỏ, táo đất sét $4$ xu, táo đất thịt $2$ xu. Một cây trông đợi được bao nhiêu xu?

Oliver nhân hai trung bình với nhau. Giá trung bình của một cây là $\tfrac12\cdot6+\tfrac14\cdot4+\tfrac14\cdot2=4{,}5$ xu, số giỏ trung bình là $4$, vị chi $18$. Nhưng những cây có giá cao lại chính là những cây ít giỏ. Phải ở lại trong từng loại đất càng lâu càng tốt. Trong đó giá đã biết, và giỏ nào cũng cùng một giá.

| Đất | Giá một giỏ | Số giỏ trung bình | Số xu trung bình |
|---|---:|---:|---:|
| đất cát | 6 | 2 | 12 |
| đất sét | 4 | 5 | 20 |
| đất thịt | 2 | 7 | 14 |

Trung bình của ba số cuối, với các xác suất $\tfrac12$, $\tfrac14$ và $\tfrac14$, là $6+5+3{,}5=14{,}5$ xu. Cuốn sổ cũng nói thế. Cả vườn thu được $120+100+70=290$ xu, và $290/20=14{,}5$. Đằng sau là một quy tắc: điều gì mảnh giấy đã cho biết thì được đưa ra ngoài dấu kỳ vọng, như một số cố định. Nếu $h(X)$ là giá thì

$$E[h(X)\,Y\mid X]=h(X)\,E[Y\mid X]$$

## Ba cái cổng trong sương

Buổi tối, Oliver đem mấy chiếc giỏ rỗng vào nhà kho sau vườn. Lúc trở ra, cậu nhìn thấy đôi giày của mình, xa hơn nữa toàn là sương. Nhà kho có ba cổng. Một lối về khách sạn mất $2$ phút. Lối thứ hai vòng quanh ao vịt, $3$ phút sau lại về nhà kho. Lối thứ ba vòng quanh ruộng đậu, $5$ phút sau cũng về nhà kho. Trong sương cổng nào cũng như cổng nào. Ai quay lại thì đã nghe tiếng vịt hay ngửi thấy mùi đậu, nhưng đứng ở nhà kho lại không biết cổng nào trong ba cổng đã dẫn đến đó. Biết thế cũng chẳng giúp được gì, nên lần nào Oliver cũng chọn lại từ đầu, mỗi cổng có xác suất $1/3$. Trung bình cậu đi mất bao lâu?

![Hình 5. Một lối về nhà, hai lối quay lại nhà kho. Trước khi đọc tiếp, bạn hãy đoán thời gian trung bình.](figs/05-vi.svg)

Trung bình của ba thời gian là $(2+3+5)/3$, khoảng $3{,}3$ phút. Oliver nghe thế đã mừng. Nhưng đi hết vòng ao hay vòng ruộng đậu thì đã xong đâu.

Có thể kê ra mọi chuyến đi: $2$, rồi $3+2$, rồi $5+2$, rồi $3+3+2$, và danh sách ấy không có chỗ dừng. Quy tắc tháp nhanh hơn. Chỉ hỏi về cổng đầu tiên, như thể có mảnh giấy ghi đó là cổng nào. Gọi $m$ là thời gian trung bình, tính bằng phút. Nếu cổng đầu là cổng đúng thì trung bình là $2$. Nếu là lối ao vịt thì $3$ phút đã trôi qua, Oliver lại đứng ở nhà kho y như lúc đầu, và trung bình là $3+m$. Với lối ruộng đậu thì là $5+m$. Đó là ba dòng của tấm thẻ, và trung bình của chúng phải bằng $m$:

$$m=\tfrac13\cdot2+\tfrac13(3+m)+\tfrac13(5+m)$$

Vế phải là $\tfrac{10}3+\tfrac23m$. Suy ra $\tfrac13m=\tfrac{10}3$, và $m=10$ phút, lâu gấp ba lần Oliver tưởng.

Trước khi viết dòng đầu tiên, có một điều phải đúng sẵn: trung bình $m$ phải hữu hạn. Ở đây thì được. Mỗi lần thử có xác suất đúng cổng là $1/3$, nên trung bình Oliver cần ba lần thử (đó là thời gian chờ ở Chương 6). Lần thử nào cũng không quá $5$ phút. Vậy tối nào cậu cũng đi không quá $5$ lần số lần thử, và trung bình không vượt quá $5\cdot3=15$. Lần này được phép nhân, vì $5$ là một số cố định. Muốn biết không có điều ấy thì ra sao, cứ để bác làm vườn khóa cái cổng về khách sạn lại. Cũng quy tắc ấy cho $m=\tfrac12(3+m)+\tfrac12(5+m)$, tức là $m=4+m$. Không số nào thỏa được phương trình ấy. Oliver sẽ đi mãi cho đến khi sương tan.

Máy móc gửi tin cho nhau cũng tính như thế. Giả sử một tin đến nơi sau $1$ giây với xác suất $4/5$. Nếu tin bị lạc, máy chờ $5$ giây rồi làm lại từ đầu. Khi ấy $m=\tfrac45\cdot1+\tfrac15(5+m)$, và giải ra được $m=2{,}25$ giây.

## Tấm thẻ không bao giờ đổi

Sau vườn táo có hai dãy lê. Bên trái, cây nào cũng cho $3$ giỏ. Bên phải, mỗi cây cho $0$ hoặc $6$ giỏ, mỗi khả năng có xác suất $1/2$. Hỏi "dãy nào?" thì tấm thẻ ghi số $3$ cả hai lần, nên mảnh giấy chẳng làm phỏng đoán tốt nhất nhúc nhích. Vậy dãy cây và số giỏ có độc lập với nhau không?

![Hình 6. Hai dãy cây chung một tấm thẻ. Các số trên cây thì khác nhau xa.](figs/06-vi.svg)

Không. Nghe thấy "dãy phải" là biết chắc sẽ không có ba giỏ. Với mỗi câu trả lời, tấm thẻ chỉ giữ một số và quên mất các cây nằm cách số ấy bao xa. Hai điều độc lập thì tấm thẻ không đổi, như với hai cái túi ở câu chuyện thứ nhất. Chiều ngược lại thì sai.

## Con đường đã đi

![Hình 7. Từ mảnh giấy còn gấp đến một phương trình.](figs/07-vi.svg)

::: {.verse}
**Mảnh giấy gấp tư**

| Giấy còn gấp lại làm tư,
| Một con số cũng chần chừ chưa ghi.
| Ba con số viết sẵn đi,
| Mở ra thấy chữ, dò thì biết ngay.
|
| Nâng lên, hạ xuống ai hay,
| Lấy trung bình, số bốn quay trở về.
|
| Trong sương ba cổng bốn bề,
| Hỏi riêng bước một, chẳng hề tính xa.
| Vòng về đúng chỗ bước ra,
| Đường dài phía trước vẫn là như xưa.
:::

Alice về đến cổng, con mèo cắp dưới nách, và mở giấy ra. Trong giấy ghi "đất cát". Bà đan giỏ nhìn tấm thẻ rồi thả nan của hai chiếc giỏ xuống nước. Bác làm vườn thì không vui với ba con số của mình. Cây của bác cho từ $1$ đến $9$ giỏ, mà bác chỉ mong chúng đều nhau. "Tại đất mà chúng khác nhau thế này", bác hỏi, "hay có đứng chung một thứ đất thì chúng vẫn cứ so bì?"

## Bí mật toán học

> **Kỳ vọng có điều kiện là một biến ngẫu nhiên.** Giả sử $E|Y|<\infty$ và $g(x)=E[Y\mid X=x]$. Khi đó $E[Y\mid X]$ là biến ngẫu nhiên $g(X)$.
>
> **Quy tắc tháp.**
> $$E\bigl[E[Y\mid X]\bigr]=E[Y]$$
> Nếu $Z=k(X)$ là một mảnh giấy ghi sơ hơn, đọc $X$ là suy ra được, thì
> $$E\bigl[E[Y\mid X]\mid Z\bigr]=E[Y\mid Z]$$
>
> **Đưa điều đã biết ra ngoài.** Nếu thêm $E|h(X)\,Y|<\infty$ thì
> $$E[h(X)\,Y\mid X]=h(X)\,E[Y\mid X]$$
>
> **Độc lập.** Nếu $X$ và $Y$ độc lập thì $E[Y\mid X]=E[Y]$. Chiều ngược lại sai.

Chữ $k$ là quy tắc làm ra mảnh giấy ghi sơ từ mảnh giấy ghi rõ, ở đây là "cát hay không phải cát". Với "không phải cát", công thức thứ hai chính là phép tính ở trên: trung bình của $5$ và $7$ là phỏng đoán $6$. Với một bảng, quy tắc tháp chỉ cần một dòng. Trong $\sum_x g(x)\,p_X(x)$ ta thay $g(x)=\sum_y y\,p(x;y)/p_X(x)$. Tổng của các dòng $p_X(x)$ bị khử, còn lại $\sum_x\sum_y y\,p(x;y)=E[Y]$. Với hàm mật độ, tích phân đứng vào chỗ của tổng. Cách tính ở ba cái cổng là quy tắc tháp với $X$ là bước đầu tiên, và nó cần một trung bình hữu hạn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $E[Y\mid X=x]$ | Một dòng của tấm thẻ | Phỏng đoán khi giấy đã mở |
| $E[Y\mid X]$ | Cả tấm thẻ và mảnh giấy còn gấp | Một phỏng đoán phụ thuộc vào may rủi |
| Quy tắc tháp | Các cây được san đều, vẫn 80 giỏ | Trung bình của các phỏng đoán là phỏng đoán cũ |
| Hai mảnh giấy | "Cát hay không" trước, loại đất sau | Biết dần từng bước |
| Đưa ra ngoài | Một giá cho mọi giỏ cùng loại đất | Tính trong từng nhóm rồi mới gộp lại |
| Bước đầu tiên | Ba cái cổng trong sương | Một phương trình thay cho danh sách vô tận |

## Thử nghĩ xem

1. Con mèo ngủ trên ghế dài hoặc trên bếp, mỗi nơi với xác suất $1/2$. Trên ghế, trung bình nó ngủ $1$ giờ, trên bếp thì $4$ giờ. $E[Y\mid X]$ là gì, và trung bình của nó là bao nhiêu?
2. Bạn gieo xúc xắc cho đến khi ra mặt sáu lần đầu. Gọi $n$ là số lần gieo trung bình. Chỉ nhìn vào lần gieo đầu tiên, hãy viết một phương trình cho $n$.
3. Cổng về khách sạn vẫn mở, nhưng lối vòng ao vịt lầy lội đến mức mất $9$ phút. Phương trình cho $m$ nói gì?

::: {.answers}
**Lời giải.** 1. Đó là biến ngẫu nhiên nhận giá trị $1$ hoặc $4$, mỗi giá trị với xác suất $1/2$. Trung bình của nó là $2{,}5$ giờ, cũng là độ dài trung bình của một giấc ngủ. 2. Lần gieo đầu thì bao giờ cũng có. Với xác suất $5/6$ ta phải làm lại từ đầu, nên $n=1+\tfrac56n$, suy ra $n=6$. 3. $m=\tfrac13\bigl(2+(9+m)+(5+m)\bigr)=\tfrac{16}3+\tfrac23m$, nên $m=16$ phút. Lối ao vịt lâu thêm sáu phút thì trung bình cũng lâu thêm sáu phút, vì trung bình Oliver vòng quanh ao đúng một lần. Trong ba lần thử, lần cuối dẫn về khách sạn, hai lần kia chia đều cho ao vịt và ruộng đậu.
:::

## Ghi chú lịch sử

**Một số trở thành một hàm.** Năm 1933, Andrei Kolmogorov, khi ấy khoảng ba mươi tuổi, cho in bằng tiếng Đức một cuốn sách mỏng xây dựng xác suất từ vài tiên đề. Chương năm của sách bàn về xác suất có điều kiện và kỳ vọng có điều kiện. Ở đó, kỳ vọng khi biết $u$ không chỉ là những con số rời, mỗi giá trị của $u$ một số. Kolmogorov coi nó là một hàm của $u$, tức là một biến ngẫu nhiên, rồi chứng minh rằng trung bình của nó bằng trung bình của đại lượng ban đầu. Đó là mảnh giấy còn gấp trong chuyện của ta. Nhờ vậy ông xử lý được cả những trường hợp mà mỗi giá trị riêng lẻ của $u$ có xác suất $0$. Câu chuyện thứ sáu sẽ cần đúng điều ấy.

*Nguồn: A. N. Kolmogorov, Foundations of the Theory of Probability, bản tiếng Anh lần thứ hai, Chelsea 1956, chương V; MacTutor History of Mathematics Archive, "Andrei Nikolaevich Kolmogorov".*
