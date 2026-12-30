---
title: Bức tranh nhiều lớp mỏng
form: 2
quote: "Chỗ tôi vẽ sai, xin ông đừng sửa. Để tôi sơn đè lên đó một chỗ sai nhỏ hơn."
by: "Victor, nhắn ông quản lý khách sạn"
---

Khách sạn cạnh nhà ga trả tiền bức tranh từ ba năm trước, và đã mua sẵn cả cái đinh. Bác Victor vẽ xong thung lũng, vì thung lũng thì bác thuộc. Bác cũng vẽ xong tuyết, vì tuyết dễ vẽ. Ở giữa là một mảng trắng rộng bằng cái khay trà. Bao nhiêu buổi sáng bác đã đứng trước mảng trắng ấy với cây cọ đẫm màu. Nghĩ ra màu nào cũng thấy lệch ở một chỗ nào đó trên mép, thế là bác lại quay tranh vào tường.

"Phần nào vẽ xong rồi thì để nguyên," ông quản lý khách sạn dặn qua điện thoại. Mảng trắng phải biến mất, và ở mép không được có chỗ gợn nào.

Một bức tranh đã vẽ dở thì có phải lúc nào cũng vẽ tiếp cho trọn được không?

## Chia thang màu làm ba

Với bức tranh này, giáo sư Abel đếm từ giữa ra. Màu xám vừa mang số $0$, màu đen mang số $-1$, màu trắng mang số $1$. Chỗ sâu nhất của thung lũng là $-1$, chỗ tuyết cao nhất là $1$. Ta gọi phần đã vẽ xong là $A$, và $u(x)$ là sắc độ sẵn có ở chỗ $x$. Tập $A$ là tập **đóng**: chỗ nào mà các điểm của $A$ đến gần bao nhiêu cũng được thì chỗ ấy cũng thuộc $A$. Vì thế mép của $A$ cũng đã có màu. Trên $A$, màu $u$ **liên tục**: quanh mỗi chỗ đều có một vùng nhỏ mà trong đó $u$ đổi ít hơn mức ta đòi hỏi, dù đòi hỏi khắt khe đến đâu.

Để bớt thứ phải nhìn, Alice đặt một dải giấy ngang qua bức tranh, dài mười đềximét. Từ $0$ đến $3$, dải giấy cho thấy thung lũng, từ $7$ đến $10$ là tuyết, còn ở giữa chẳng có gì.

![Hình 1. Bức tranh vẽ dở và sắc độ dọc theo dải giấy.](figs/01-vi.svg)

Oliver chỉ cần liếc qua. Ở mép trái của mảng trắng, sắc độ là $0{,}1$, ở mép phải là $0{,}4$. Kẻ một đường thẳng nối hai số ấy, tới chỗ $5$ thì được $0{,}25$. Chẳng gợn chỗ nào!

Cậu nói đúng. Trên một dải giấy, thế là xong việc. Nhưng bức tranh không phải là dải giấy. Mép của mảng trắng chạy vòng quanh, và chỗ nào trên mép cũng muốn có đường thẳng nối sang mọi chỗ khác. Ngoài bức tranh còn có những thế giới chỉ là một danh sách tập mở, như con phố của Ann, Ben và Cora. Ở đó không ai nói được đường thẳng là gì.

Thế giới như vậy chỉ còn trông được vào lời hứa đứng sau những đường viền hôm qua. Con phố không giữ lời hứa ấy, nhưng nhiều thế giới khác thì có. Một không gian là **chuẩn tắc** nếu mỗi điểm là một tập đóng, và nếu hai tập đóng bất kỳ không có điểm chung luôn nằm trong hai tập mở không có điểm chung. Khi ấy **bổ đề Urysohn** cho, với mỗi cặp tập đóng như vậy, một bức tranh liên tục mang số $0$ trên tập thứ nhất, số $1$ trên tập thứ hai, còn ở mọi chỗ khác là những số từ $0$ đến $1$. Thế là có hai màu cho hai tập, mà riêng thung lũng đã có hàng trăm màu.

## Một lớp cố ý tô sai

Gặp việc này, bác Victor có một ngón nghề. Bác không pha đúng màu cần có. Bác dùng màu pha thật loãng, trong veo, một loại làm đậm thêm, một loại làm nhạt đi, rồi quét nhiều lớp chồng lên nhau. Bác không quét lên chính bức tranh, vì ở đó phần đã xong phải để nguyên. Bác lấy một tấm vải vẽ thứ hai cùng cỡ, phủ kín màu xám vừa, tức là số $0$, và dựng bức tranh cũ ngay bên cạnh.

Lớp đầu tiên được dày nhiều nhất $\frac13$, nghĩa là chỉ làm sắc độ đổi nhiều nhất $\frac13$, tăng lên nếu là màu nhạt, giảm xuống nếu là màu đậm. Lớp màu đậm thì ghi bằng số âm. Giáo sư Abel chia thang màu từ $-1$ đến $1$ thành ba phần bằng nhau, và mọi chỗ của $A$ rơi vào ba loại.

| Sắc độ cần có | Lớp đầu cho | Còn thiếu |
|---|---|---|
| từ $\frac13$ đến $1$ | $\frac13$ | từ $0$ đến $\frac23$ |
| giữa $-\frac13$ và $\frac13$ | một số nào đó từ $-\frac13$ đến $\frac13$ | chưa tới $\frac23$, về phía này hoặc phía kia |
| từ $-1$ đến $-\frac13$ | $-\frac13$ | từ $0$ đến $-\frac23$ |

![Hình 2. Thang màu chia làm ba. Hai phần ngoài được trọn bề dày của lớp đầu, còn ở phần giữa, lớp ấy làm gì cũng được.](figs/02-vi.svg)

Những chỗ đậm, nơi $u(x)\le-\frac13$, làm thành một tập đóng. Thật vậy, nếu chúng đến gần tùy ý một chỗ nào đó thì chỗ ấy cũng thuộc $A$, vì $A$ đóng, và sắc độ ở đó không thể vượt quá $-\frac13$, vì $u$ không có chỗ gợn. Những chỗ nhạt, nơi $u(x)\ge\frac13$, cũng làm thành một tập đóng với cùng lý do, và không chỗ nào thuộc cả hai. Vậy bổ đề cho một bức tranh phủ kín tấm vải, kể cả mảng trắng, mang số $0$ ở những chỗ đậm và số $1$ ở những chỗ nhạt. Lấy hai phần ba của mỗi số rồi trừ đi $\frac13$. Giờ thì thành một lớp màu, bằng $-\frac13$ ở những chỗ đậm, bằng $\frac13$ ở những chỗ nhạt, và không chỗ nào dày hơn $\frac13$. Trong phần giữa của thang màu, lớp ấy muốn sao thì tùy. Chẳng hạn lớp màu là $0{,}33$ mà chỗ ấy cần $-0{,}3$. Ngay cả lúc đó sai số cũng chỉ là $0{,}63$, vẫn dưới $\frac23$.

![Hình 3. Lớp đầu tiên trên dải giấy. Chỗ đậm và chỗ nhạt nhận trọn một phần ba, và lớp màu băng qua mảng trắng mà không gợn. Có vệt nhạt hẹp ở mép phải của mảng trắng vì tại đó sắc độ bắt đầu từ 0,4.](figs/03-vi.svg)

Sai số $\frac23$ nghe như chuyện đùa. Tuyết đáng lẽ là $1$ thì giờ mới ở mức $\frac13$, xám xịt. Tệ hơn nữa, có một đồng cỏ nhỏ ở chỗ $8$ cần sắc độ $0{,}1$. Lúc chưa quét lớp nào, màu xám vừa ở đó chỉ lệch $0{,}1$. Sau lớp thứ nhất lệch $0{,}2$, sau lớp thứ hai lệch $0{,}38$. Ông quản lý khách sạn chọn đúng lúc ấy để leo cầu thang lên thăm. Ông tưởng tấm vải thứ hai là bức tranh của mình, nhìn thấy đồng cỏ, và phải ngồi xuống ghế.

::: {.verse}
**Một phần ba thôi**

| Tìm hoài chẳng thấy màu đâu,
| Quét phần ba đã, còn lâu mới xong.
| "Sai rồi!" Ai cũng bực lòng.
| Còn sai bao nữa, lại chồng phần ba.
| Lớp sau phủ lớp hôm qua,
| Chỗ sai cứ thế dần dà nhỏ đi.
:::

## Sai số là một bức tranh mới

Sau lớp đầu tiên, phần còn thiếu ở mỗi chỗ của $A$ lại là một sắc độ. Phần ấy thay đổi mà không gợn, vì màu cần có và lớp màu vừa quét đều không gợn. Và không chỗ nào phần ấy vượt quá $\frac23$. Vậy đó lại là một bức tranh trên $A$, vẫn bài toán lúc nãy, chỉ mờ hơn.

Thế thì dùng lại đúng bước ấy. Lớp thứ hai được dày một phần ba của $\frac23$, tức $\frac29$. Ta chia phần còn thiếu làm ba, bổ đề cho một lớp màu, và sai số còn lại nhiều nhất bằng hai phần ba của $\frac23$, tức $\frac49$. Lớp nào cũng chỉ để lại nhiều nhất hai phần ba sai số có trước đó.

| Lớp | Dày nhiều nhất | Sai số trên $A$ nhiều nhất |
|---:|---:|---:|
| 1 | $\frac13\approx0{,}333$ | $\frac23\approx0{,}667$ |
| 2 | $\frac29\approx0{,}222$ | $\frac49\approx0{,}444$ |
| 3 | $\frac4{27}\approx0{,}148$ | $\frac8{27}\approx0{,}296$ |
| 4 | $\frac8{81}\approx0{,}099$ | $\frac{16}{81}\approx0{,}198$ |
| 10 | $\frac13\cdot(\frac23)^9\approx0{,}009$ | $(\frac23)^{10}\approx0{,}017$ |

Sau mười lớp, không chỗ nào của thung lũng hay của tuyết còn lệch quá $\frac1{50}$. Đây không chỉ là lời hứa trên giấy. Alice tính các lớp màu cho dải giấy. Với hai tập đóng của mỗi lớp, cô dùng khoảng cách, thứ mà dải giấy thì có:

| Chỗ trên dải giấy | Cần có | Sau 1 lớp | Sau 2 | Sau 3 | Sau 6 | Sau 10 |
|---|---:|---:|---:|---:|---:|---:|
| 0, thung lũng | -1 | -0,33 | -0,56 | -0,70 | -0,91 | -0,98 |
| 5, trong mảng trắng | | 0,08 | 0,14 | 0,10 | 0,12 | 0,13 |
| 8, đồng cỏ | 0,1 | 0,30 | 0,48 | 0,33 | 0,12 | 0,11 |

Chỗ sâu nhất của thung lũng nhận ở mỗi lớp đúng bằng mức bảng đầu cho phép, và chỗ tuyết cao nhất ở phía bên kia cũng vậy. Đồng cỏ hai lần đi sai hướng rồi mới tìm được đường về. Trong mảng trắng chẳng ai đòi hỏi gì, vậy mà ở đó cũng dần hiện ra một màu, quanh mức $0{,}13$. Đường thẳng của Oliver thì cho $0{,}25$ ở chỗ này. Cả hai bức tranh đều trọn vẹn và không gợn, vậy lời giải không phải chỉ có một.

![Hình 4. Sắc độ dọc theo dải giấy sau 1, 3 và 10 lớp. Nét xám dày là phần đã vẽ sẵn.](figs/04-vi.svg)

## Quét mãi có sinh ra chỗ gợn không?

Mỗi lớp không gợn, và chồng bao nhiêu lớp cũng không gợn, miễn là hữu hạn lớp. Nhưng bức tranh trọn vẹn cần vô hạn lớp, mà đã vô hạn thì nên cẩn thận. Làm sao biết chúng không dồn vào nhau để cuối cùng thành một chỗ gợn?

Điều quyết định là các lớp rất mỏng. Tất cả cộng lại chỉ dày

$$\frac13+\frac29+\frac4{27}+\frac8{81}+\dots=1,$$

và sau chín lớp, tất cả các lớp còn lại gộp vào nhau chỉ dày nhiều nhất $(\frac23)^9$, chưa tới $0{,}027$. Điều này đúng ở mọi chỗ, trong mảng trắng cũng như trên tuyết. Bây giờ có người đặt ngón tay lên tranh và cho phép sắc độ đổi $\frac1{10}$. Chín lớp đầu là một chồng hữu hạn, nên quanh ngón tay có một vùng nhỏ mà trong đó cả chín lớp gộp lại đổi chưa tới $0{,}04$. Phần còn lại, dù vô hạn lớp, dày chưa tới $0{,}027$ ngay dưới ngón tay và chưa tới $0{,}027$ ở mọi chỗ khác trong vùng ấy. Vậy trong vùng đó, bức tranh trọn vẹn đổi chưa tới

$$0{,}04+0{,}027+0{,}027=0{,}094.$$

Thế là đạt yêu cầu. Đòi hỏi nhỏ hơn thì ta gom thêm lớp vào chồng hữu hạn. Vậy bức tranh trọn vẹn liên tục ở khắp nơi, còn trên $A$ thì sai số bằng $0$, vì nhỏ hơn mọi số $(\frac23)^n$. Đó là **định lý mở rộng Tietze**, có sách gọi là định lý thác triển Tietze: trong một không gian chuẩn tắc, bức tranh liên tục nào trên một tập đóng, với sắc độ từ $-1$ đến $1$, cũng vẽ tiếp được cho trọn.

![Hình 5. Bề dày của các lớp. Cộng lại đúng bằng 1, và phần đến sau một lớp luôn dày gấp đôi chính lớp ấy.](figs/05-vi.svg)

## Khi nào thì không được

Bác Victor đang vui, bèn xin những mảng trắng khó hơn. Giáo sư Abel đưa cho bác một mảng dễ. Một dải giấy đen ở bên trái chỗ $1$, trắng ở bên phải chỗ $1$, chỉ còn đúng chỗ $1$ để trống. Phần vẽ xong gần như là tất cả! Nhưng đặt màu nào vào chỗ cuối cùng ấy thì một bên vẫn là đen, gần bao nhiêu cũng được, còn bên kia là trắng. Phần vẽ xong đến gần chỗ $1$ bao nhiêu cũng được mà không chứa chỗ $1$, nên không phải là tập đóng. Một mảng trống lớn có mép đã tô thì lấp được. Một mảng trống chỉ một điểm mà không có mép thì có khi chịu thua.

![Hình 6. Bên trái, chỉ thiếu một điểm, mà không màu nào vừa. Bên phải, mép của hình tròn mang trọn một vòng màu.](figs/06-vi.svg)

Bài thứ hai do khách sạn đặt. Họ muốn mép một chiếc bàn tròn có đủ các màu thuần của vòng màu, đỏ, vàng, lục, lam rồi trở về đỏ, còn bên trong cũng chỉ dùng màu thuần, không xám, không trắng. Mép bàn là tập đóng, mặt bàn là không gian chuẩn tắc. Vậy mà vẫn không làm được. Màu thuần không phải là một số nằm giữa hai đầu mà là một chỗ trên đường tròn, và trên đường tròn thì không có "phần ba ở giữa". Nhìn hình cũng đoán ra vì sao. Một vòng nhỏ hơn một chút cũng phải mang trọn vòng màu, vòng tiếp theo cũng thế, cho đến những vòng tí xíu quanh tâm, mà tâm thì chỉ có một màu. Vì sao càng thu nhỏ vào tâm, vòng tròn vẫn phải mang đủ các màu? Điều ấy cần một chứng minh hẳn hoi, và chứng minh đó thuộc về một phần khác của tô pô.

Điều định lý hứa được cũng đã đáng giá lắm. Trên một tấm bản đồ độ cao, có thể mây đã che mất một thung lũng lúc chụp ảnh. Độ cao xung quanh đã biết, mép đã biết, và lúc nào cũng có cách vẽ tiếp không gợn. Chỉ có điều định lý không cho biết ngọn đồi nào thật sự nằm ở đó.

## Con đường đã đi

![Hình 7. Con đường từ một mảng trắng đến bức tranh trọn vẹn.](figs/07-vi.svg)

::: {.verse}
**Khoảng giữa bức tranh**

| Đừng mong một nét là xong,
| Phần ba chỗ lệch, lại chồng phần ba.
| Tuyết còn trắng đỉnh non xa,
| Thung sâu còn thẫm, giữa là rừng thông.
| Người xem đứng ngắm thong dong,
| Nào hay chỗ ấy từng không có gì.
:::

Bác Victor dừng tay sau hai mươi lớp, khi sai số đã nhỏ hơn $\frac1{3000}$ và chẳng mắt nào thấy nổi. Rồi bác chép mảng trắng, chỉ mảng trắng thôi, sang bức tranh cũ. Bức tranh về khách sạn vào thứ Sáu, trên vai Oliver và vai bác, và trước bữa tối đã treo lên đúng cái đinh đã mua sẵn. Ông quản lý tìm mảng trắng mà không thấy. Mừng quá, ông đặt luôn cả bức tường phòng khiêu vũ. Bức tường dài ba mươi sáu mét, và Chủ nhật phải xong. Một họa sĩ thì không kịp. Nếu sáu người cùng vẽ một lúc thì sao?

## Bí mật toán học

> **Định lý mở rộng Tietze.** Cho $A$ là một tập đóng trong một không gian chuẩn tắc $X$, và cho $u:A\to[-1,1]$ là một hàm liên tục. Khi đó có một hàm liên tục $g:X\to[-1,1]$ với $g(x)=u(x)$ với mọi $x$ thuộc $A$.
>
> Chứng minh cho các hàm liên tục $h_1,h_2,h_3,\dots$ trên $X$ với
>
> $$|h_n|\le\frac13\Bigl(\frac23\Bigr)^{n-1}\qquad\text{và}\qquad|u-(h_1+\dots+h_n)|\le\Bigl(\frac23\Bigr)^n\ \text{ trên }A,$$
>
> và $g=h_1+h_2+h_3+\dots$

Cách đọc các ký hiệu. $u:A\to[-1,1]$ nói rằng $u$ gán cho mỗi điểm của $A$ một số từ $-1$ đến $1$. Hàm $h_n$ là lớp màu thứ $n$. Hai gạch đứng chỉ độ lớn của một số khi bỏ dấu đi, nên $|-0{,}2|=0{,}2$. Công thức thứ nhất nói rằng lớp màu mỏng ở mọi điểm của $X$. Công thức thứ hai nói rằng sau $n$ lớp, sai số trên $A$ nhiều nhất là $(\frac23)^n$. Nếu một trong hai tập của một lớp là rỗng, chẳng hạn không có chỗ nào đậm, thì lớp ấy là một màu duy nhất, và các mức chặn vẫn đúng. Định lý cũng đúng với những hàm liên tục $u:A\to\mathbb R$ có giá trị không bị chặn, trong đó $\mathbb R$ là đường thẳng gồm tất cả các số. Khi ấy người ta ép cả đường thẳng vào khoảng số từ $-1$ đến $1$, không kể hai đầu. Phần chứng minh này ta bỏ qua.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chia thang màu làm ba | Chỗ đậm, chỗ nhạt và phần còn lại | Có hai tập đóng cho bổ đề Urysohn |
| Sai số là một bức tranh mới | Đồng cỏ đi lạc rồi tìm về | Được phép lặp lại bước ấy |
| Sai số nhiều nhất $(\frac23)^n$ | Tuyết: 1/3, 5/9, 19/27 | Trên $A$, bức tranh tới đúng đích |
| Bề dày $\frac13(\frac23)^{n-1}$ | Chồng màu dày tổng cộng bằng 1 | Quét vô hạn lớp vẫn không gợn |
| $A$ phải đóng, giá trị phải là số | Một điểm bị thiếu, và vòng màu | Biết lúc nào thì không nên hy vọng |

## Thử nghĩ xem

1. Sau bao nhiêu lớp thì sai số trên $A$ chắc chắn nhỏ hơn $\frac1{10}$?
2. Trên một đường thẳng, sắc độ là $0{,}2$ ở mọi chỗ đến $1$, và là $0{,}8$ ở mọi chỗ từ $4$ trở đi. Đường thẳng của Oliver cho sắc độ nào ở chỗ $3$? Nếu bức tranh chỉ vẽ xong đến chỗ $1$, còn bên phải không biết gì cả, thì cậu làm thế nào?
3. Trên đoạn từ $0$ đến $1$, mọi chỗ đã tô xong, trừ chỗ $0$. Sắc độ là $1$ ở các chỗ $1,\frac13,\frac15,\dots$, là $-1$ ở các chỗ $\frac12,\frac14,\frac16,\dots$, và ở giữa thì chạy theo những đoạn thẳng. Có tô được chỗ $0$ mà không gợn không?

::: {.answers}
**Lời giải.**

1. Sau sáu lớp, vì $(\frac23)^6$ khoảng $0{,}088$. Sau năm lớp thì sai số vẫn có thể là $0{,}132$.
2. Từ $1$ đến $4$, sắc độ tăng $0{,}6$ trên quãng dài $3$, nên ở chỗ $3$ được $0{,}2+0{,}4=0{,}6$. Nếu bên phải không biết gì, cậu cứ giữ mãi $0{,}2$. Đó cũng là một bức tranh trọn vẹn.
3. Không. Trong vùng nào quanh $0$, dù nhỏ đến đâu, cũng có chỗ mang sắc độ $1$ và có chỗ mang sắc độ $-1$. Không màu nào ở $0$ gần được với cả hai. Phần đã tô không phải là tập đóng, vì đến gần $0$ bao nhiêu cũng được mà không chứa $0$, nên định lý không hề sai.
:::

## Ghi chú lịch sử

**Một bài báo giữa thời chiến.** Heinrich Tietze là giáo sư ở Brünn, ngày nay là Brno. Khi Thế chiến thứ nhất nổ ra năm 1914, ông bị gọi vào quân đội Áo và phục vụ cho đến khi chiến tranh kết thúc. Bài báo của ông về những hàm liên tục trên một tập đóng được in năm 1915, và chứng minh điều đó cho các không gian có khoảng cách. Với mọi không gian chuẩn tắc thì định lý nằm trong một bài của Pavel Urysohn, in năm 1925, một năm sau khi ông mất. Vì thế định lý thường mang cả hai tên. Bài báo năm 1915 dài sáu trang, và chừng ấy là đủ cho mọi thế giới có khoảng cách để đo.

*Nguồn: J J O'Connor và E F Robertson, Heinrich Franz Friedrich Tietze, MacTutor History of Mathematics Archive, Đại học St Andrews. H. Tietze, Über Funktionen, die auf einer abgeschlossenen Menge stetig sind, Journal für die reine und angewandte Mathematik 145 (1915), trang 9 đến 14. Encyclopedia of Mathematics, Urysohn-Brouwer lemma, encyclopediaofmath.org.*
