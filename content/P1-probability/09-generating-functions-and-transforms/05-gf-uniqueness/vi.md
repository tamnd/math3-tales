---
title: Hai con xúc xắc lạ, những tổng quen
form: 2
quote: "Bao năm nay tôi quát cái tủ ấy, nó thích mở lúc nào thì mở. Giờ mới biết nó công bằng."
by: "Chị cả trong ba chị em nhà Drizzle"
---

Hôm thứ Năm, cánh cửa tủ rơi ra. Cửa nằm ngửa trên sàn, tấm sắt bật tung, hai con xúc xắc lăn một vòng rồi nằm im dưới ngọn đèn. Lần đầu tiên trong lịch sử kho lưu trữ, người ta được nhìn thấy chúng.

Oliver nhặt lên. Cậu xoay con thứ nhất, xoay con kia, rồi xoay lại cả hai lần nữa. Con thứ nhất có các mặt $1,2,2,3,3,4$. Con thứ hai có $1,3,4,5,6,8$.

Ông giữ kho lấy cuốn sổ trên giá xuống. Dưới $3600$ tổng đã ghi là dòng chữ của chính ông: "Hai con xúc xắc thường. Đã chứng minh." Các con số từng khớp đến thế kia mà. Chẳng lẽ bao nhiêu năm nay cuốn sổ sai?

![Hình 1. Cánh cửa nằm trên sàn, và hai con xúc xắc chưa ai từng thấy.](figs/01-vi.svg)

## Ba mươi sáu cặp

Bạn thử đoán trước nhé. Một con có mặt $8$, con kia có hai mặt $2$, và chẳng con nào có mặt $7$. Với hai con như thế, các tổng từ $2$ đến $12$ có ra đều như với hai con thường không? Oliver tin chắc là không. Cậu đã cầm sẵn bút để gạch dòng chữ của ông giữ kho.

Alice thì lập bảng. Mỗi con có sáu mặt, và ta coi các mặt có khả năng như nhau. Hai con độc lập với nhau. Vậy mỗi cặp trong $36$ cặp có xác suất $\frac1{36}$:

| | 1 | 3 | 4 | 5 | 6 | 8 |
|---|---:|---:|---:|---:|---:|---:|
| **1** | 2 | 4 | 5 | 6 | 7 | 9 |
| **2** | 3 | 5 | 6 | 7 | 8 | 10 |
| **2** | 3 | 5 | 6 | 7 | 8 | 10 |
| **3** | 4 | 6 | 7 | 8 | 9 | 11 |
| **3** | 4 | 6 | 7 | 8 | 9 | 11 |
| **4** | 5 | 7 | 8 | 9 | 10 | 12 |

Giờ ta đếm. Số $2$ có mặt một lần, số $3$ hai lần, số $4$ ba lần. Số $7$ có mặt sáu lần. Sau đó số lần giảm dần, đến số $12$ thì còn một. Đó chính là số cách $1,2,3,4,5,6,5,4,3,2,1$ của hai con xúc xắc thường, không sai tổng nào.

![Hình 2. Với hai con xúc xắc lạ, mỗi tổng có số cặp đúng bằng hai con thường. Chỉ có các cặp là khác.](figs/02-vi.svg)

Oliver đặt bút xuống. Cuốn sổ đúng, đúng từng tổng một. Nhưng đếm thì chỉ biết là đúng, chứ không biết vì sao, cũng không biết còn những con xúc xắc nào khác có thể nấp sau một mặt đồng hồ như thế.

## Máy tính gợi ý trước

Móc áo biết nhiều hơn cái bảng. Ở truyện 9.2 ta đã nhân móc áo của một con xúc xắc thường với chính nó, và tại $s=10$ thì máy tính làm giúp ta: $111\,111^2=12\,345\,654\,321$. Các chữ số chính là số cách.

Hai con xúc xắc lạ thì cho gì? Con nhỏ có một mặt $1$, hai mặt $2$, hai mặt $3$ và một mặt $4$. Viết thành chữ số, từ mặt $4$ xuống mặt $1$, ta được $1221$. Con lớn có mỗi thứ một mặt $8$, $6$, $5$, $4$, $3$, $1$, và không có mặt $7$ hay $2$, nên ta được $10\,111\,101$. Đem nhân:

$$1221\cdot10\,111\,101=12\,345\,654\,321$$

Vẫn là số ấy. Vậy một số có thể là tích theo hai cách. Chuyện này ngày nào chẳng gặp: $12$ là $2\cdot6$, mà cũng là $3\cdot4$, vì $12$ gồm các thừa số nhỏ hơn là $2$, $2$ và $3$, và người ta chia chúng thành hai nhóm theo nhiều cách. Ta thử tìm các thừa số nhỏ hơn ở đây:

$$111\,111=11\cdot111\cdot91$$

Và hai con xúc xắc lạ hiện ra: $11\cdot111=1221$, còn $11\cdot111\cdot91\cdot91=10\,111\,101$. Hai số $91$ đều về tay con lớn.

## Tám tấm bìa

Liệu có làm thế được với cả chiếc móc áo, cho mọi $s$ chứ không riêng số $10$? Ta bỏ thừa số $\frac16$ đi, để mỗi tấm thẻ đếm số mặt. Xúc xắc thường là $s+s^2+\dots+s^6$. Số hạng nào cũng có thừa số $s$. Phần còn lại ta ghép từng đôi một:

$$1+s+s^2+s^3+s^4+s^5=(1+s)(1+s^2+s^4)$$

Ngoặc cuối cùng cũng tách được. Đó là $(1+s^2)^2-s^2$, hiệu của hai bình phương. Theo quy tắc $a^2-b^2=(a+b)(a-b)$, ngoặc ấy bằng $(1+s+s^2)(1-s+s^2)$. Tất cả gộp lại, xúc xắc thường gồm bốn thừa số:

$$s\cdot(1+s)\cdot(1+s+s^2)\cdot(1-s+s^2)$$

Tại $s=10$, ba thừa số cuối là $11$, $111$ và $91$ như lúc nãy. Alice viết mỗi thừa số lên một tấm bìa. Hai con xúc xắc thường cần mỗi thứ hai tấm, nên trên bàn có tám tấm bìa. Muốn làm hai con xúc xắc có cùng những tổng ấy thì phải chia tám tấm bìa này thành hai nhóm, sao cho tích của mỗi nhóm là móc áo của một con xúc xắc.

Nhóm nào thì thành xúc xắc? Ta thay $s=1$. Khi ấy số hạng nào cũng chỉ còn là số trên thẻ, và móc áo đếm số mặt. Phải có sáu mặt.

| Tấm bìa | Giá trị tại $s=1$ | Mỗi con xúc xắc cần |
|---|---:|---|
| $s$ | 1 | một tấm, vì không mặt nào mang số $0$ |
| $1+s$ | 2 | một tấm, để có thừa số $2$ trong $6$ |
| $1+s+s^2$ | 3 | một tấm, để có thừa số $3$ trong $6$ |
| $1-s+s^2$ | 1 | tùy ý |

Hàng đầu cần nói thêm một câu. Không có tấm $s$ thì mấu $0$ có thẻ, nghĩa là con xúc xắc có một mặt mang số $0$. Có hai tấm như thế và hai con xúc xắc, vậy mỗi con một tấm. Còn ở hai hàng tiếp theo, các giá trị trong một nhóm phải nhân với nhau thành $6$, mà với các số $1,1,2,2,3,3$ thì chỉ có cách là mỗi con một số $2$ và một số $3$.

Vậy sáu trong tám tấm bìa không có gì để chọn. Chỉ còn hai tấm $1-s+s^2$. Giá trị của chúng tại $1$ là $1$, nên chúng không làm thay đổi số mặt. Hoặc mỗi con nhận một tấm, và ta có hai con xúc xắc thường. Hoặc một con nhận cả hai. Con không có tấm nào là

$$s(1+s)(1+s+s^2)=s+2s^2+2s^3+s^4$$

Đó là các mặt $1,2,2,3,3,4$. Con nhận cả hai thì phải nhân thêm với $1-s+s^2$ hai lần. Sau lần thứ nhất ta có xúc xắc thường, sau lần thứ hai ta có

$$s+s^3+s^4+s^5+s^6+s^8$$

Đó là $1,3,4,5,6,8$. Chỗ này rất dễ hỏng: tấm bìa có dấu trừ, mà xúc xắc thì làm gì có mặt nào xuất hiện $-1$ lần. Nhưng các thẻ còn lại đều là $0$ hoặc $1$.

![Hình 3. Tám tấm bìa, chia theo hai cách. Chỉ hai tấm màu cam là được chọn chỗ.](figs/03-vi.svg)

Vậy hai con xúc xắc lạ không phải là chuyện tình cờ, và nếu các mặt bắt đầu từ số $1$ thì không có cặp thứ ba. Có hai điều ta tạm tin. Bốn tấm bìa ấy không tách tiếp được thành các thừa số nhỏ hơn có hệ số nguyên. Và cả cái tích lớn chỉ tách được thành những tấm bìa nhỏ nhất theo một cách, giống như $12$ lúc nào cũng cho $2$, $2$ và $3$. Nhờ vậy, mọi con xúc xắc loại này đều là một nhóm của những tấm bìa kia. Chứng minh có trong bài báo ở phần ghi chú cuối truyện.

::: {.verse}
**Hai con xúc xắc sau tấm sắt**

| Nghe lăn lộp cộp, bên ngoài
| Ông ghi vào sổ: "Cả hai thường mà."
| Nào ai hỏi đến bọn ta:
| Đây thì mặt tám, đó là đôi hai.
| Cửa rơi mới rõ hình hài,
| Nhưng bao tổng cũ chẳng sai tổng nào.
:::

## Điều mặt đồng hồ không thể nói

Ông giữ kho nhìn chữ "chứng minh" như người ta nhìn một vết mực trên áo. Cuốn sổ đã cho thấy điều gì? Rằng mỗi tổng ra nhiều ít y như với hai con xúc xắc thường, và điều đó đến giờ vẫn đúng. Nhưng hàm sinh của tổng không xác định được hai số hạng. Có đến hai cặp xúc xắc khác nhau cùng khớp với hàm này. Một cuốn sổ ghi cả triệu lần kéo cũng không cho biết gì hơn.

Muốn phân biệt, ta phải hỏi một câu không dính đến tổng. Hai con ra cùng một số thì nhiều hay ít? Với xúc xắc thường có sáu cặp như thế, từ $1$ và $1$ đến $6$ và $6$. Với hai con lạ, $1$ và $1$ là một cặp, hai mặt $3$ của con nhỏ gặp mặt $3$ của con lớn thành hai cặp, $4$ và $4$ thêm một cặp nữa.

| | Hai con thường | Hai con lạ |
|---|---:|---:|
| Xác suất được tổng $7$ | $\frac6{36}$ | $\frac6{36}$ |
| Xác suất ra hai số giống nhau | $\frac6{36}$ | $\frac4{36}$ |
| Kỳ vọng của từng con | $3{,}5$ và $3{,}5$ | $2{,}5$ và $4{,}5$ |

Vậy trong một trò chơi chỉ tính tổng, cứ dùng hai con lạ, chẳng ai thiệt gì. Còn trò chơi nào có thưởng khi ra hai số giống nhau thì đừng.

![Hình 4. Các cặp số giống nhau: sáu cặp với xúc xắc thường, bốn cặp với xúc xắc lạ.](figs/04-vi.svg)

## Một đường cong, một phân phối

Từ nãy đến giờ ta vẫn dùng một điều: cùng một hàm thì cùng một bảng. Với các biến đếm, ta biết điều này từ truyện 9.1, nơi người ta gỡ từng tấm thẻ khỏi móc áo ở gần $s=0$. Với những đường cong của truyện 9.4 thì không có thẻ nào để gỡ. Thế nhưng điều ấy vẫn đúng. **Nếu hai biến ngẫu nhiên có cùng hàm sinh mômen trên một khoảng quanh $0$, và hàm này hữu hạn ở đó, thì chúng có cùng phân phối.** Chứng minh cần những công cụ khác, sẽ có trong tập P3, chương 6. Ở đây ta tạm tin.

Nhờ vậy, việc tính tổng trở nên ngắn gọn. Có hai sai số nhỏ, độc lập, mỗi sai số theo ngọn đồi có kỳ vọng $0$ và phương sai $1$. Tổng của chúng có phân phối nào? Ở truyện 9.4, ngọn đồi này có hàm sinh mômen $e^{t^2/2}$. Tích của hai hàm như thế là $e^{t^2}$. Hàm này ta cũng gặp rồi: đó là hàm sinh mômen của ngọn đồi có kỳ vọng $0$ và phương sai $2$. Vậy tổng có đúng phân phối ấy. Hai ngọn đồi cộng lại thành một ngọn đồi, rộng gấp $\sqrt2$ lần.

![Hình 5. Xanh: ngọn đồi của một sai số. Cam: ngọn đồi của tổng hai sai số độc lập, có phương sai 2.](figs/05-vi.svg)

Điều kiện "hữu hạn quanh số $0$" không phải để cho đủ lệ bộ. Cho $Z$ theo ngọn đồi, và lấy $X=e^Z$. Kỳ vọng của $X^j$ là kỳ vọng của $e^{jZ}$, tức là hàm sinh mômen của ngọn đồi tại $t=j$, nên bằng $e^{j^2/2}$. Có một phân phối khác, với độ dày gợn sóng, mà kỳ vọng của $X$, của $X^2$, của $X^3$ và của mọi lũy thừa sau đó đều y hệt. Vậy tất cả những kỳ vọng ấy gộp lại vẫn chưa xác định được phân phối. Ở đây điều kiện bị vi phạm: $e^{tX}$ là hàm mũ của một hàm mũ, tăng nhanh đến nỗi kỳ vọng là vô hạn với mọi $t>0$. Phép tính có trong sách tra cứu, mục 9.5.

![Hình 6. Phân phối của X, tức là e mũ Z, và một phân phối khác. Kỳ vọng của X, của X bình phương và của mọi lũy thừa sau đó đều bằng nhau.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ bảng các cặp đến tám tấm bìa, rồi đến quy tắc nằm phía sau.](figs/07-vi.svg)

Oliver vặn ốc lắp lại cánh cửa, bên trong vẫn là hai con xúc xắc lạ. Ông giữ kho tự tay gạch mấy chữ cuối của mình. Bây giờ dòng ấy là: "Hai con xúc xắc. Các tổng khớp với hai con thường." Ông còn gắn lên cửa một tấm biển mới, ghi đủ các mặt của cả hai con cho ai cũng đọc được.

Đến chiều thì cả thị trấn đều hay chuyện, và một trăm lá thư nằm trên tấm thảm trước cửa. Ai cũng hỏi lần kéo của mình có công bằng không. Ông giữ kho không thể viết một trăm lá thư trả lời trong một buổi tối. Nhưng ông có hai con dấu, "có lẽ có" và "có lẽ không", và một đồng xu. Riêng con dấu "có lẽ có" chỉ có một hộp mực nhỏ, đủ đóng $74$ lần. Chừng ấy mực có đủ không? Và một buổi tối không đủ mực thì hiếm đến mức nào?

## Bí mật toán học

> **Biến đếm:** nếu $G_X(s)=G_Y(s)$ với mọi $s$ trong một khoảng quanh $0$ thì $X$ và $Y$ có cùng một bảng xác suất.
>
> **Tính duy nhất:** nếu $M_X(t)=M_Y(t)<\infty$ với mọi $t$ thỏa $-h<t<h$, với một số $h>0$ nào đó, thì $X$ và $Y$ có cùng phân phối. (Ở đây không chứng minh.)
>
> **Không bỏ được điều kiện:** có hai phân phối khác nhau mà các mômen $\mathbb E[X^j]$ hữu hạn và bằng nhau với mọi $j=0,1,2,\dots$
>
> **Cách dùng:** tính hàm sinh của một tổng các số hạng độc lập dưới dạng tích, rồi xem phân phối nào có hàm ấy. Tổng của các biến chuẩn độc lập là biến chuẩn. Các kỳ vọng cộng lại, các phương sai cũng cộng lại.
>
> **Xúc xắc lạ:** cho hai con xúc xắc, mỗi con có sáu mặt đồng khả năng, trên mặt là các số nguyên từ $1$ trở lên. Nếu tổng của chúng có phân phối như hai con thường thì hoặc cả hai là xúc xắc thường, hoặc chúng là $1,2,2,3,3,4$ và $1,3,4,5,6,8$.

Cách đọc các ký hiệu: $<\infty$ nghĩa là "hữu hạn". Khi hai tổng có cùng hàm sinh, chúng có cùng phân phối. Từng số hạng thì vẫn có thể khác nhau. Thời gian chờ đến khi chuông reo đủ $n$ lần có hàm sinh mômen $\frac1{(1-3t)^n}$. Phân phối của một tổng các lần chờ như thế gọi là phân phối gamma (chương 6), và đây chính là hàm sinh mômen của phân phối ấy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cùng hàm, cùng phân phối | Một móc áo cho hai cặp xúc xắc | So các phân phối mà không cần bảng |
| Tấm bìa thừa số | Tám tấm bìa chia hai nhóm | Tìm mọi con xúc xắc cho cùng các tổng |
| Giá trị tại $1$ | Số mặt là $6$ | Biết tấm bìa nào không được chọn chỗ |
| Tổng che khuất số hạng | Mặt đồng hồ trước tấm sắt | Biết một cuốn sổ cho thấy được gì |
| Nhận ra cái tích | Hai ngọn đồi thành một ngọn đồi | Tìm phân phối của tổng trong một dòng |
| Bằng nhau mọi mômen vẫn chưa đủ | Độ dày gợn sóng | Nhớ điều kiện "hữu hạn quanh số $0$" |

## Thử nghĩ xem

1. Một con xúc xắc nhỏ có bốn mặt mang các số từ $1$ đến $4$. Bỏ thừa số $\frac14$ đi, móc áo của con này là $s(1+s)(1+s^2)$. Hãy tìm một cặp gồm hai con khác, mỗi con bốn mặt, có cùng các tổng như hai con nhỏ này. (Giá trị của các tấm bìa tại $1$ là bao nhiêu?)
2. Nếu mặt xúc xắc được phép mang số $0$ thì có thêm cặp nào cho cùng các tổng như hai con xúc xắc thường không? Hãy tìm một cặp.
3. Oliver bày một trò chơi với hai con xúc xắc lạ. Mỗi người cầm một con, ai ra số lớn hơn thì thắng. "Công bằng lắm," cậu nói, "vì các tổng cũng như với xúc xắc thường." Cậu nói có đúng không?

::: {.answers}
**Lời giải.** 1. Các tấm bìa có giá trị $1$, $2$ và $2$, mỗi thứ hai tấm. Mỗi con xúc xắc cần một tấm $s$ và hai tấm có giá trị $2$. Vậy một con có thể lấy cả hai tấm $1+s$, con kia lấy cả hai tấm $1+s^2$. Ta được $s(1+s)^2=s+2s^2+s^3$, tức là các mặt $1,2,2,3$, và $s(1+s^2)^2=s+2s^3+s^5$, tức là các mặt $1,3,3,5$. 2. Có. Bớt $1$ ở mỗi mặt của con này và thêm $1$ vào mỗi mặt của con kia. Các mặt $0,1,1,2,2,3$ và $2,4,5,6,7,9$ cho cùng các tổng. Lúc này cả hai tấm $s$ nằm trong một nhóm. 3. Không. Con lớn thắng ở $26$ trong $36$ cặp, con nhỏ thắng ở $6$ cặp. Bốn cặp còn lại hòa nhau. Cái tổng không biết ai đã thắng.
:::

## Ghi chú lịch sử

**Xúc xắc của ông Sicherman.** Người đầu tiên tìm ra cặp có các mặt $1,2,2,3,3,4$ và $1,3,4,5,6,8$ là George Sicherman. Martin Gardner kể lại cho độc giả chuyên mục của mình trên tạp chí "Scientific American". Năm 1979, hai nhà toán học Joseph Gallian và David Rusin viết một bài báo về câu hỏi này, cho xúc xắc có số mặt tùy ý. Họ cắt hàm của một con xúc xắc thành những thừa số nhỏ nhất, như ta đã làm với các tấm bìa, rồi chia lại các thừa số. Với hai con xúc xắc sáu mặt, họ cũng tìm thấy đúng một cặp mới mang các số nguyên dương.

*Nguồn: J. A. Gallian và D. J. Rusin, "Cyclotomic polynomials and nonstandard dice", Discrete Mathematics 27 (1979), trang 245 đến 259.*
