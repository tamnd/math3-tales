---
title: Hàng giậu chung
form: 2
quote: "Sáng nay có hai người đi dọc theo tôi, một người đi lên, một người đi xuống. Nghe nói cộng lại thì coi như chưa ai đi."
by: "Một hàng giậu táo gai, vẫn cứ nở hoa"
---

Từ hôm thứ Năm, nông trại có hai chiếc bánh xe đo đường, và cãi nhau cũng bắt đầu từ đó. Cô bé Alice đẩy chiếc cũ quanh thửa ruộng vuông nhỏ bên trái, cậu Oliver đẩy chiếc mới quanh thửa ruộng dài bên phải, mà giữa hai thửa chỉ có một hàng giậu. Hai bạn gặp nhau ở đó. Alice đi lên dọc theo giậu, Oliver đi xuống dọc theo giậu, ở phía bên kia của cùng một lớp lá. Cả hai đều theo đúng quy ước của nông trại, giữ ruộng của mình bên tay trái. Và cả hai đều lịch sự bảo bạn kia đang đi ngược.

Bác trồng cỏ đứng ngoài ao nghe thấy hết. Bác chỉ cần một con số: số của vòng quanh cả hai thửa gộp lại. Có được cộng hai quyển sổ không, và hàng giậu có mặt trong cả hai sổ thì tính làm sao?

## Một hàng giậu trong hai quyển sổ

Hôm ấy có ngọn gió xoay $(-y;\ x)$, thổi vòng quanh góc $(0;\ 0)$ như một cái đĩa. Ruộng của Alice chạy từ $x=0$ đến $x=1$, ruộng của Oliver từ $x=1$ đến $x=3$, và cả hai từ $y=0$ đến $y=1$. Ta đã biết rot của ngọn gió này: $1-(-1)=2$ tại mọi điểm. Vậy theo định lý Green, số của mỗi vòng phải bằng hai lần diện tích. Hai quyển sổ ghi như sau:

| Cạnh | Alice | Oliver |
|---|---:|---:|
| Nam, đi sang đông, gió $-y=0$ | $0$ | $0$ |
| Đông, đi lên bắc, gió $x$ | $1\cdot1=+1$ (hàng giậu) | $3\cdot1=+3$ |
| Bắc, đi sang tây, gió $-1$ | $(-1)(-1)=+1$ | $(-1)(-2)=+2$ |
| Tây, đi xuống nam, gió $x$ | $0$ | $1\cdot(-1)=-1$ (hàng giậu) |
| Số của vòng | $2$ | $4$ |

![Hình 1. Hai người đi ở một hàng giậu. Ai cũng giữ ruộng của mình bên tay trái, nên hai người đi ngược hướng nhau.](figs/01-vi.svg)

Oliver nghĩ rằng hàng giậu đã bị tính hai lần, nên cậu định trừ bớt đi hai lần. Alice chỉ vào hai con số. Ở hàng giậu, cả hai bạn gặp cùng một ngọn gió, mạnh $1$, thổi lên phía bắc. Cô đi xuôi gió, cậu đi ngược gió. Cho nên trong sổ của cô, hàng giậu là $+1$, trong sổ của cậu là $-1$. Chẳng ai phải trừ bớt. Cộng hai quyển sổ lại thì hàng giậu tự mất.

Vậy còn lại gì? Các cạnh khác của Alice và các cạnh khác của Oliver, $0+1+0$ và $0+3+2$, cộng lại được $6$. Đó chính là các cạnh của một thửa ruộng dài chạy từ $x=0$ đến $x=3$. Thử đi quanh thửa dài ấy mà không để ý đến hàng giậu: $0$, $3\cdot1=3$, $(-1)(-3)=3$, $0$. Lại được $6$, và hai lần diện tích $3$ cũng là $6$.

![Hình 2. Con số ở các cạnh. Cộng 1 và trừ 1 ở hàng giậu triệt tiêu nhau, còn lại một vòng quanh thửa ruộng dài.](figs/02-vi.svg)

::: {.verse}
**Cãi nhau qua hàng giậu**

| Tớ đi lên, cậu đi về,
| Một hàng giậu mỏng, hai bề cãi nhau.
| Gặp nhau chỉ nói một câu:
| Cậu đi ngược hướng, tớ đâu có lầm!
| Sổ này cộng một, bút cầm,
| Sổ kia trừ một, thì thầm: huề thôi!
:::

## Thật nhiều hàng giậu

Bây giờ lấy nhiều thửa hơn. Một thửa ruộng lớn hình vuông được các hàng giậu chia thành $n$ hàng, mỗi hàng $n$ thửa vuông nhỏ. Quanh mỗi thửa có một người đi, giữ thửa ấy bên tay trái. Trong các quyển sổ còn lại bao nhiêu cạnh?

Giậu bên trong thì phía nào cũng là ruộng. Vậy hàng giậu ấy được đi hai lượt ngược nhau trong cùng một ngọn gió, và hai lượt triệt tiêu nhau. Chỉ những cạnh không có láng giềng mới còn lại.

| Số thửa | Số cạnh đã đi | Triệt tiêu | Còn lại |
|---|---:|---:|---:|
| $1\times1$ | 4 | 0 | 4 |
| $2\times2$ | 16 | 8 | 8 |
| $3\times3$ | 36 | 24 | 12 |
| $10\times10$ | 400 | 360 | 40 |
| $n\times n$ | $4n^2$ | $4n^2-4n$ | $4n$ |

Lần nào phần còn lại cũng là bờ ngoài của thửa lớn, mỗi phía trong bốn phía có $n$ cạnh nhỏ. Một trăm người ghi bốn trăm con số, vậy mà cộng hết sổ lại, hóa ra chỉ bằng một người đi một vòng bên ngoài.

![Hình 3. Mười sáu thửa và mười sáu vòng nhỏ. Ở hàng giậu nào bên trong cũng có hai mũi tên ngược hướng. Chỉ còn lại đường viền xanh.](figs/03-vi.svg)

Cả chương này xoay quanh chỗ ấy. Vòng nhỏ quanh một thửa nhỏ chỉ nói về riêng thửa đó. Ghép các thửa lại thì các vòng nhỏ thành một vòng lớn, và những gì các vòng nhỏ đã nói cộng thành tổng của tất cả những gì ở bên trong.

## Giúp người dì một tay

Ở Chương 13.2, định lý đúng cho những thửa ruộng cắt được thành dải lên bắc và cũng cắt được thành dải sang đông, dải nào cũng liền một mảnh. Thửa hình móng ngựa không thuộc loại ấy, vì các dải của người dì bị đứt làm hai. Giờ thì dễ rồi. Ta tưởng tượng thêm hai hàng giậu trong móng ngựa, thế là móng ngựa thành ba hình chữ nhật: nhánh trái, phần đáy và nhánh phải. Định lý đúng cho từng hình. Cộng ba đẳng thức lại. Ở một vế, hai hàng giậu triệt tiêu, còn lại bờ của móng ngựa. Ở vế kia là ba tổng ở bên trong, gộp lại thành tổng trên cả móng ngựa. Bản thân hàng giậu chỉ là đường kẻ, không có diện tích, nên không ảnh hưởng gì đến vế này.

Cho mỗi nhánh rộng một đơn vị, cao một đơn vị, phần đáy $3$ nhân $1$, thì gió xoay cho $2+6+2=10$, còn diện tích là $1+3+1=5$.

![Hình 4. Thửa ruộng móng ngựa chia làm ba mảnh. Hai hàng giậu nét đứt chỉ có trong trí tưởng tượng.](figs/04-vi.svg)

Thửa ruộng nào cắt được thành hữu hạn miền đơn giản thì cũng làm được như thế, và cắt kiểu nào cũng được. Chỉ cần một điều: ở hàng giậu chung, hai người phải gặp cùng một ngọn gió. Định lý đòi hỏi trên cả thửa ruộng chỉ có một ngọn gió $(P;\ Q)$, với các độ dốc không có chỗ nhảy. Một hàng giậu thật, dày đến mức cản gió, sẽ làm hỏng phép tính. Khi đó gió phía Alice có thể mạnh $1$ mà phía Oliver thì lặng, và chẳng có gì triệt tiêu.

## Thửa ruộng có cái ao

Bác trồng cỏ vẫn đứng bên ao. Ao tròn, bán kính $1$. Quanh ao là bãi cỏ tốt nhất của bác, ra đến hàng giậu tròn bán kính $2$. Bác muốn biết số của vòng khi đi hết bờ của bãi cỏ này. Còn ao thì có ai cắt cỏ bao giờ.

Bây giờ ta lấy tâm ao làm điểm $(0;\ 0)$, và gió xoay thổi quanh điểm ấy. Ở cách tâm một khoảng $r$ thì gió mạnh $r$ và thổi dọc theo đường tròn. Đường tròn bán kính $r$ dài $2\pi r$, nên đi một vòng được $r\cdot2\pi r=2\pi r^2$. Ở hàng giậu ngoài là $8\pi$, ở bờ ao là $2\pi$. Oliver đi cả hai đường tròn đều ngược chiều kim đồng hồ, và cậu được $8\pi+2\pi=10\pi$. Nhưng bãi cỏ rộng $4\pi-\pi=3\pi$, hai lần diện tích là $6\pi$.

Alice chia bãi cỏ ra. Cô căng bốn sợi dây từ bờ ao đến hàng giậu ngoài, về phía đông, bắc, tây và nam. Bốn sợi dây chia bãi cỏ thành bốn phần tư, phần nào cũng cắt được theo cả hai hướng. Chẳng hạn ở phần đông bắc, dải lên bắc nào cũng bắt đầu từ mép nước hoặc từ một sợi dây, rồi kết thúc ở hàng giậu ngoài. Rồi cô đưa ngón tay lần theo đường đi quanh một phần: ra dọc sợi dây, đi theo hàng giậu ngoài, về dọc sợi dây kế tiếp, rồi men theo mép nước về chỗ đầu. Lúc men theo mép nước, bãi cỏ ở bên trái, ao ở bên phải. Thế là ta đi quanh ao **theo chiều kim đồng hồ**.

![Hình 5. Bãi cỏ quanh ao, tách nhẹ thành bốn phần tư. Mỗi sợi dây được đi hai lượt ngược nhau. Hàng giậu ngoài đi ngược chiều kim đồng hồ, bờ ao đi theo chiều kim đồng hồ.](figs/05-vi.svg)

Bốn sợi dây triệt tiêu. Còn lại đường tròn ngoài, ngược chiều kim đồng hồ, và bờ ao, theo chiều kim đồng hồ: $8\pi-2\pi=6\pi$. Quy ước của nông trại không phải sửa chữ nào. Ruộng vẫn ở bên tay trái, chỉ có điều ở mép nước thì ruộng nằm phía ngoài đường tròn.

Còn trên mặt ao thì sao? Ta chưa hề hỏi đến. Tổng chỉ tính trên bãi cỏ, nên chỉ cần biết gió ở bãi cỏ và ở bờ của nó. Trên mặt ao, gió có bị thủng một lỗ cũng được.

Từ đây rút ra một điều dùng được. Giả sử rot bằng $0$ tại mọi điểm nằm giữa hai hàng rào khép kín, hàng này bao quanh hàng kia. Khi đó số của vòng ngoài trừ số của vòng trong bằng $0$, nếu cả hai đều đi ngược chiều kim đồng hồ. Vậy hai vòng cho cùng một số, dù hàng rào ngoài dài đến đâu. Ta có thể đổi một hàng rào khó đi lấy một hàng rào dễ đi, miễn là ở khoảng giữa rot bằng $0$.

## Con đường đã đi

![Hình 6. Từ hai người đi ở một hàng giậu đến cái ao.](figs/06-vi.svg)

Tối hôm đó bác trồng cỏ cất chiếc bánh xe mới vào kho, khóa lại. Alice và Oliver mỗi người còn giữ một chiếc lá táo gai, hái từ cùng một cành.

::: {.verse}
**Những hàng giậu bên trong**

| Chia ruộng ra trăm mảnh,
| Mảnh nào cũng đi quanh.
| Hàng giậu nằm ở giữa
| Cộng, trừ, sạch sành sanh.
|
| Trong sổ còn ghi lại
| Một vòng ở ngoài xa,
| Và một vòng quanh nước,
| Nước bên tay phải ta.
:::

Hàng rào tiếp theo trong nông trại do cụ cố của bác trồng cỏ dựng. Cụ không có dây mà cũng chẳng có kiên nhẫn, gặp vũng nước nào là đi vòng vũng ấy. Gặp một hàng rào ngoằn ngoèo đến nỗi nhìn qua chẳng ai biết đâu là trong, đâu là ngoài, thì làm thế nào?

## Bí mật toán học

> **Ghép mảnh:** nếu miền $D$ được cắt thành hữu hạn miền đơn giản, chỉ gặp nhau dọc theo biên, thì định lý Green đúng cho $D$. Đoạn biên chung của hai mảnh được đi hai lượt ngược nhau, nên triệt tiêu.
>
> **Biên của miền có lỗ:** $\partial D$ gồm đường cong ngoài, đi ngược chiều kim đồng hồ, và bờ của mỗi lỗ, đi theo chiều kim đồng hồ. Cả hai trường hợp, $D$ đều ở bên trái.
>
> **Giữa hai đường cong:** cho $C_1$ nằm bên trong $C_0$, và $D$ là miền ở giữa. Nếu cả hai đều đi ngược chiều kim đồng hồ thì $\oint_{C_0}P\,dx+Q\,dy-\oint_{C_1}P\,dx+Q\,dy=\iint_D\Bigl(\dfrac{\partial Q}{\partial x}-\dfrac{\partial P}{\partial y}\Bigr)\,dA$. Nếu rot bằng $0$ trên $D$ thì hai vòng cho cùng một số.

Ở cả ba dòng, $P$ và $Q$ có các đạo hàm riêng liên tục trên một tập mở chứa $D$. Tập ấy không cần chứa các lỗ. Lý do của dòng đầu là tổng các đẳng thức của mọi mảnh. Dòng thứ ba chính là dòng thứ hai, trong đó dấu trừ của vòng quanh lỗ được viết hẳn ra.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Biên chung triệt tiêu | Hai người đi ở một hàng giậu | Cộng các vòng mà không tính trùng |
| Lưới các thửa ruộng | Bốn trăm con số, còn bốn mươi | Hiểu vì sao một vòng biết được bên trong |
| Cắt miền ra | Móng ngựa thành ba hình chữ nhật | Đưa định lý đến những thửa ruộng méo mó |
| Lỗ | Cái ao ở bên tay phải | Tìm đúng chiều đi: theo chiều kim đồng hồ |
| Khoảng giữa có rot bằng $0$ | Hai hàng rào chung một con số | Thay hàng rào khó bằng hàng rào dễ |

## Thử nghĩ xem

1. Một thửa ruộng vuông cạnh $4$, ở giữa có một cái ao vuông cạnh $2$. Trong gió xoay, đi hết cả bờ ngoài lẫn bờ ao, lúc nào cũng giữ ruộng bên trái, thì được bao nhiêu?
2. Ba thửa ruộng nằm liền nhau thành một dãy, số của các vòng là $5$, $-2$ và $4$. Số của vòng quanh cả ba thửa là bao nhiêu? Cần biết điều gì về gió ở hai hàng giậu?
3. Một lưới có $10$ hàng, mỗi hàng $10$ thửa. Có người quên đi quanh một thửa ở giữa. Cộng mọi quyển sổ còn lại thì còn những cạnh nào, và các cạnh ấy được đi theo chiều nào?

::: {.answers}
**Lời giải.** 1. Hai lần diện tích: $2\,(16-4)=24$. Tính từ bờ: bờ ngoài $2\cdot16=32$, bờ ao đi theo chiều kim đồng hồ được $-2\cdot4=-8$. 2. Bằng $7$. Gió ở hai phía của mỗi hàng giậu phải giống nhau thì hàng giậu mới triệt tiêu. 3. Còn $40$ cạnh ở ngoài và bốn cạnh của thửa bị quên. Bốn cạnh này chỉ có những người bên cạnh đi, mà ai cũng giữ ruộng của mình bên trái, nên quanh chỗ trống là chiều kim đồng hồ. Chỗ trống ấy là một cái lỗ, giống như cái ao.
:::

## Ghi chú lịch sử

**Ba cuốn sách trong tháng Giêng.** William Thomson, về sau là Huân tước Kelvin, còn là sinh viên ở Cambridge khi đọc được trong một bài báo rằng có một người tên George Green từng viết bài luận về điện. Ông đi tìm mà không thấy. Tháng Giêng năm $1845$, thi xong, ông nhắc chuyện ấy với thầy dạy mình là William Hopkins, và hóa ra thầy có đến ba cuốn. Thomson mang sang Paris, cho các nhà toán học ở đó xem, rồi về sau cho in lại bài luận. Chính ông cũng đặt ra cái tên "định lý Green". Ông kể rằng ông đã tự tìm ra định lý ấy và cho in, rồi mới biết định lý đã nằm sẵn trong bài luận của Green. Vậy là hai người từng đi dọc theo cùng một hàng giậu, cách nhau nhiều năm, và lần này hai lượt đi không triệt tiêu nhau.

*Nguồn: J. J. O'Connor và E. F. Robertson, "George Green", MacTutor; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (G)", MacTutor.*
