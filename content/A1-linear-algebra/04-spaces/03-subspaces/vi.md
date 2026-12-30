---
title: Vương quốc nằm trong vương quốc
form: 2
quote: "Toàn dân đã đến nghe trẫm nói chuyện. Nghe nửa chừng thì ông ấy bỏ về."
by: "Đức vua ở trang bốn mươi"
---

Trang bốn mươi trong tập bản đồ của giáo sư Abel vẽ một vương quốc có đúng một người dân. Người ấy vừa làm vua, vừa nấu bếp, vừa đứng xếp hàng ở cửa khẩu.

Trang này Oliver thích nhất. Vương quốc tí hon nằm gọn trong lòng một vương quốc lớn. Nó có cờ riêng, tem thư riêng, còn quốc huy là một chữ số $0$ tròn trĩnh trên nền trống. Thật ra cậu lật đến trang bốn mươi trong lúc tìm chuyện khác. Ba người đang bàn về cặp đèn của bác thợ làm bánh, một đỏ một lục, hai núm vặn buộc chung vào một cái que.

Nếu bỏ các chốt chặn đi thì cặp đèn sống trong thế giới $\mathbb R^2$. Điểm $(x;y)$ nghĩa là đèn đỏ sáng mức $x$, đèn lục sáng mức $y$. Cái que chỉ cho phép những điểm có $x=y$, và những điểm ấy nằm trên một đường thẳng. Đường thẳng này có đáng được một trang riêng trong tập bản đồ không?

![Hình 1. Một vương quốc nằm trong một vương quốc. Ai sống trong U thì cũng sống trong V.](figs/01-vi.svg)

## Qua biên giới thì mang theo được gì

Một phần $U$ của thế giới $V$ được gọi là **không gian con** của $V$ nếu tự nó cũng là một thế giới, *với đúng phép cộng và phép nhân* của $V$. Mấy chữ cuối không thừa đâu. Những chiếc kính lúp ở truyện đầu là các số dương, mà số dương là một phần của các số thực. Nhưng ở đó $2$ với $3$ thành $6$, còn ở đây thành $5$. Ngăn kéo kính lúp là một thế giới, nhưng không phải là không gian con của $\mathbb R$.

Với mỗi phần của mỗi thế giới lại phải kiểm tra đủ mười điều luật sao? Oliver nhẩm tính số việc rồi đứng dậy mặc áo khoác. Nhưng giáo sư bảo cậu đọc kỹ xem các điều luật nói gì. Điều 2 nói $\mathbf u+\mathbf v=\mathbf v+\mathbf u$ với *mọi* vector của $V$. Vector của $U$ cũng nằm trong số ấy, và chẳng ai hóa thành người khác chỉ vì có một đường biên vẽ quanh mình. Vậy điều 2 khỏi phải kiểm tra lại. Điều nào chỉ so sánh hai kết quả với nhau thì cũng thế. Đường biên chỉ gây hại được một kiểu: bỏ sót ở ngoài một người mà ta cần.

| Điều | Nội dung | Trong phần $U$ |
|---:|---|---|
| 1 | Tổng có mặt | phải kiểm tra |
| 2, 3, 7, 8, 9, 10 | Hai cách tính cho cùng kết quả | có sẵn từ $V$ |
| 4 | Vector $\mathbf 0$ có mặt | phải kiểm tra |
| 5 | Vector đối có mặt | suy ra từ điều 6 |
| 6 | Các bội có mặt | phải kiểm tra |

Điều 5 được miễn, vì vector đối của $\mathbf v$ là $(-1)\mathbf v$ như ta đã chứng minh ở truyện đầu, và đó là một bội của $\mathbf v$. Thế là biên giới chỉ cần ba cổng. *Vector-không đã ở trong chưa? Tổng nào cũng ở trong chứ? Bội nào cũng ở trong chứ?*

![Hình 2. Ba cổng. Phần nào qua được cả ba thì là không gian con.](figs/02-vi.svg)

Cặp đèn của bác thợ bánh vào trước. Vector $\mathbf 0=(0;0)$ có hai số bằng nhau. Tổng của $(r;r)$ và $(s;s)$ là $(r+s;r+s)$, còn $a$ lần $(r;r)$ là $(ar;ar)$. Lần nào hai số cũng bằng nhau. Đường thẳng ấy là một không gian con, và cái que được một trang riêng.

## Oliver giữ con dấu

Mọi người đồng ý để Oliver gác cổng, vì con dấu là do cậu tìm thấy. Hồ sơ đầu tiên là của hai con phố: trục $x$ và trục $y$ gộp lại. Vector-không đã ở trong, ngay chỗ ngã tư. Các bội cũng đều ở trong, vì một mũi tên nằm dọc theo phố thì kéo giãn bao nhiêu vẫn nằm dọc theo phố. Đến phần tổng, Oliver thử vài ví dụ. $(2;0)+(1;0)=(3;0)$, tốt. Cậu thử năm mươi cặp, cặp nào cũng lấy từ một con phố, và cặp nào cũng tốt. Cậu đóng dấu cái cộp. Khi ấy cô bé Alice mới bảo: "Bây giờ lấy mỗi phố một người xem nào."

$$(1;0)+(0;1)=(1;1)$$

Ở $(1;1)$ chẳng có phố nào, chỉ có đồng cỏ.

::: {.verse}
**Người gác cổng**

| Cậu ngồi đóng dấu tự hào,
| Cộng năm mươi cặp, cặp nào cũng xong.
| Bỗng đâu hai vị thong dong,
| Người từ phố dọc, người trong phố ngang.
| Cộng vào, ra giữa cỏ hoang.
| Cậu buông con dấu, khóc vang một hồi.
:::

Ướt một chiếc khăn tay, nhưng học được một điều. Muốn từ chối một hồ sơ, chỉ cần một ví dụ hỏng. Còn ví dụ tốt thì dù có một triệu cái cũng chưa đủ để nhận, vì cặp tiếp theo vẫn có thể hỏng. Muốn nhận, ta phải lập luận bằng chữ, như với $(r;r)$ và $(s;s)$, bởi một chữ thay được cho mọi con số cùng một lúc.

Từ đó Oliver gác cổng rất nghiêm. Đây là sổ của cậu trong ngày.

| Hồ sơ trong mặt phẳng | Cổng 1: vector $\mathbf 0$ | Cổng 2: tổng | Cổng 3: bội |
|---|:---:|:---:|:---:|
| Hai con phố | qua | trượt: $(1;0)+(0;1)$ | qua |
| Góc phần tư $x\geq0$, $y\geq0$ | qua | qua | trượt: $(-1)\cdot(1;1)$ |
| Hình tròn bán kính $2$, kể cả vành | qua | trượt: $(2;0)+(2;0)$ | trượt: $5\cdot(1;0)$ |
| Đường thẳng $x+y=1$ | trượt | trượt: $(1;0)+(0;1)$ | trượt: $0\cdot(1;0)$ |
| Tập hợp rỗng, không một ai | trượt | qua | qua |

![Hình 3. Bốn hồ sơ đầu, mỗi hồ sơ một lý do bị trả lại. Mũi tên đen thì ở trong, còn cái gì màu cam là ở ngoài.](figs/03-vi.svg)

Bảng này cho thấy không bỏ được cổng nào. Hai con phố chỉ bị cổng thứ hai chặn, góc phần tư chỉ bị cổng thứ ba chặn. Hồ sơ cuối cùng là một mảnh đất trống, tức là tập hợp rỗng. Ở cổng hai và cổng ba không tìm ra ai phạm luật, đơn giản vì chẳng có ai. Chỉ cổng thứ nhất nhận ra rằng vương quốc này không có vua. Còn nếu trong $U$ đã có người ở thì cổng thứ nhất rất dễ qua, vì $0\mathbf v=\mathbf 0$ cũng là một bội.

## Hai câu lạc bộ và một cái bánh

Trong thế giới các đa thức $\mathcal P_2$, Alice và Oliver mỗi người mở một câu lạc bộ. Hãy coi hệ số đứng trước $1$ là số bánh ngọt. Trong câu lạc bộ của Alice không ai có bánh, nên hội viên là các đa thức $bx+cx^2$. Trong câu lạc bộ của Oliver mỗi người có đúng một cái, nên hội viên là $1+bx+cx^2$.

Câu lạc bộ của Alice qua cả ba cổng, vì không bánh cộng không bánh vẫn là không bánh. Câu lạc bộ của Oliver họp buổi đầu ngay hôm ấy. Hai hội viên $1+x$ và $1+2x$ được giới thiệu với nhau, rồi đem cộng, ra $2+3x$. Đó là một người có hai cái bánh, mà câu lạc bộ chỉ nhận người có đúng một cái. Lấy hai hội viên nào cũng thế, vì một cái với một cái là hai. Ở câu lạc bộ này, chẳng tổng nào được vào.

![Hình 4. Ở câu lạc bộ không bánh, tổng nào cũng là hội viên. Ở câu lạc bộ một bánh, tổng nào cũng có hai cái.](figs/04-vi.svg)

Với các phương trình, chuyện cũng y như thế, và vì vậy hai câu lạc bộ này mới đáng nhớ. Hãy xét những điểm trong không gian có $x+y+z=0$. Cộng hai điểm như thế, vế trái thành $0+0=0$. Nhân một điểm với $a$, vế trái thành $a\cdot0=0$. Vậy mặt phẳng ấy là một không gian con. Những điểm có $x+y+z=1$ cũng tạo thành một mặt phẳng, song song với mặt phẳng kia. Nhưng với tổng của hai điểm thì vế trái là $1+1=2$, và tổng nằm ở một tầng khác.

![Hình 5. Các điểm có x + y + z bằng 0, 1 và 2 là ba tầng song song, nhìn từ bên cạnh và hơi chếch từ trên xuống. Hai mũi tên lên tầng 1 có tổng lên đến tầng 2.](figs/05-vi.svg)

Nếu có nhiều phương trình mà vế phải nào cũng bằng $0$ thì lập luận trên dùng được cho từng phương trình. Vì vậy tập nghiệm của một hệ có toàn số $0$ ở vế phải luôn là không gian con. Chỉ cần một vế phải khác $0$ thì hỏng ngay, vì $\mathbf 0$ không phải là nghiệm của phương trình ấy.

## Mọi vương quốc của mặt phẳng

Mặt phẳng có bao nhiêu không gian con? Oliver chờ đợi một chương thật dày. Lấy một không gian con $U$ của $\mathbb R^2$. Trong $U$ chắc chắn có $\mathbf 0$. Có thể chẳng còn ai khác, và khi ấy ta có trang bốn mươi: $\mathbf 0+\mathbf 0=\mathbf 0$, $a\mathbf 0=\mathbf 0$, cả ba cổng qua gọn trong một buổi sáng.

::: {.verse}
**Trang bốn mươi**

| Nước nọ có một người
| Là vua, là lính gác.
| Đếm dân suốt cả đời
| Chẳng đếm ra ai khác.
|
| Nhân đôi cả nước lên,
| Cộng đi rồi cộng lại,
| Sổ vẫn ghi một tên,
| Ngai vẫn kê một cái.
:::

Nếu còn một người nữa trong $U$, gọi là $\mathbf v$, thì mọi bội của $\mathbf v$ cũng ở đó, và chúng lấp đầy cả đường thẳng đi qua $\mathbf 0$ và $\mathbf v$. Nếu lại thêm $\mathbf w$ nằm ngoài đường thẳng ấy thì mọi tổng $a\mathbf v+b\mathbf w$ cũng ở đó. Cứ đi dọc theo mũi tên thứ nhất bao xa tùy ý, rồi đi dọc theo mũi tên thứ hai, ta đến được bất cứ điểm nào của mặt phẳng. (Truyện sau sẽ tính ra phải đi bao xa theo mỗi mũi tên.) Vậy $U$ là cả mặt phẳng. Không gian con của mặt phẳng là điểm $\mathbf 0$, hoặc một đường thẳng đi qua $\mathbf 0$, hoặc cả mặt phẳng. Đường cong thì không, nửa đường thẳng cũng không.

![Hình 6. Ba loại không gian con của mặt phẳng: điểm 0, một đường thẳng đi qua điểm 0, và cả mặt phẳng.](figs/06-vi.svg)

Ở những thế giới khác, vương quốc con khó nhìn thấy hơn, nhưng vẫn là ba cái cổng ấy.

| Thế giới | Một không gian con | Vì sao qua được cổng |
|---|---|---|
| $\mathbb R^3$ | đường thẳng hoặc mặt phẳng đi qua $\mathbf 0$ | các phương trình có vế phải bằng $0$, mà $0+0=0$ |
| Mọi bài hát $\mathcal F(\mathbb R)$ | những bài cứ sau một phút lại lặp lại | tổng hai bài như thế cũng lặp lại |
| Các bảng $\mathbb R^{4\times4}$ | những bảng có mọi hàng, mọi cột và hai đường chéo cùng một tổng | tổng của các hàng, cột cũng cộng theo |
| $\mathcal P_2$ | các đa thức không có bánh | không bánh cộng không bánh vẫn là không bánh |

Tìm ra một vương quốc như vậy thì được lợi gì? Nó là một thế giới, nên điều gì đã chứng minh cho mọi thế giới đều đúng ở đó. Và trong lúc cộng với nhân, ta không phải canh chừng biên giới nữa, vì làm gì cũng không ra khỏi nó.

## Con đường đã đi

![Hình 7. Từ mười điều luật đến ba cái cổng, rồi đến danh sách đầy đủ của mặt phẳng.](figs/07-vi.svg)

Bác thợ bánh nhận được giấy chứng nhận cho cặp đèn, có đóng dấu hẳn hoi. Oliver vẫn còn mực, và cậu bắt đầu nghĩ ngược lại. Từ đầu đến giờ, đường biên đều được vẽ trước, rồi người gác mới xem ai ở bên trong. Giả sử chưa có đường biên nào, mà chỉ có một mũi tên $(2;1)$ xách va li đến gõ cửa. Cho mũi tên ấy vào thì phải cho những ai vào theo?

## Bí mật toán học

> **Định nghĩa.** Một tập hợp con $U$ của không gian vector $V$ là **không gian con** nếu $U$ là không gian vector với phép cộng và phép nhân với số của $V$.
>
> **Định lý.** Một tập hợp con $U$ của không gian vector thực $V$ là không gian con khi và chỉ khi
>
> 1. $\mathbf 0\in U$,
> 2. $\mathbf u+\mathbf v\in U$ với mọi $\mathbf u,\mathbf v\in U$,
> 3. $a\mathbf u\in U$ với mọi $a\in\mathbb R$ và $\mathbf u\in U$.
>
> **Định lý.** Tập nghiệm $\mathbf x\in\mathbb R^n$ của hệ $A\mathbf x=\mathbf b$ là không gian con của $\mathbb R^n$ khi và chỉ khi $\mathbf b=\mathbf 0$.

Cách đọc: **tập hợp con** là một phần, có thể rỗng mà cũng có thể là tất cả. "Khi và chỉ khi" nói hai điều: ba điều kiện ấy là đủ, và không được thiếu điều kiện nào. Khi điều kiện 2 và 3 đúng, ta nói $U$ **đóng** với phép cộng và phép nhân với số, như ở truyện đầu. $A\mathbf x=\mathbf b$ là cách viết gọn một hệ phương trình, các vế phải gom vào $\mathbf b$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Không gian con | Vương quốc nằm trong vương quốc | Làm việc ở thế giới nhỏ với luật cũ |
| Ba cái cổng | Con dấu sau vector $\mathbf 0$, tổng và bội | Kiểm tra ba lần thay vì mười |
| Luật có sẵn từ $V$ | Vẽ đường biên không làm ai thành người khác | Hiểu vì sao ba cổng là đủ |
| Một ví dụ hỏng | $(1;1)$ đứng giữa đồng cỏ | Từ chối một tập hợp chỉ bằng một dòng |
| Vế phải bằng $0$ | Câu lạc bộ không bánh | Nhìn là biết tập nghiệm có là không gian con hay không |
| $\{\mathbf 0\}$ | Ông vua ở trang bốn mươi | Không gian con nhỏ nhất của mọi thế giới |

## Thử nghĩ xem

1. Parabol gồm mọi điểm $(x;x^2)$ có phải là không gian con của mặt phẳng không?
2. Phần nào của $\mathbb R^3$ dưới đây là không gian con: các điểm có $x=2y$, các điểm có $x\cdot y=0$, các điểm có $x=2y$ và $z=0$?
3. Trong một bảng $4\times4$, mọi hàng, mọi cột và hai đường chéo đều có tổng $34$. Có người cộng hai bảng như thế. Kết quả có cùng loại không? Vì sao các bảng có tổng $34$ không phải là không gian con, trong khi các bảng có "mọi tổng bằng nhau" thì phải?

::: {.answers}
**Lời giải.** 1. Không. $(1;1)$ nằm trên parabol, còn $2\cdot(1;1)=(2;2)$ thì không, vì $2^2=4$. 2. Phần thứ nhất và phần thứ ba, vì đó là tập nghiệm của các phương trình có vế phải bằng $0$: $x-2y=0$ và $z=0$. Phần thứ hai bị từ chối: $(1;0;0)+(0;1;0)=(1;1;0)$. 3. Mỗi hàng, cột và đường chéo của kết quả có tổng $34+34=68$. Vậy các tổng trong bảng vẫn bằng nhau, nhưng không còn là $34$. Con số $34$ ở đây đóng vai cái bánh duy nhất.
:::

## Ghi chú lịch sử

**Ô vuông trong bức tranh khắc.** Ở một góc bức tranh khắc *Melencolia I*, Albrecht Dürer đặt một bảng bốn hàng bốn cột, chứa các số từ $1$ đến $16$. Mỗi hàng, mỗi cột và cả hai đường chéo đều có tổng $34$. Hai số ở giữa hàng cuối, $15$ và $14$, ghép lại thành năm khắc tranh, 1514. Hẳn Dürer chẳng nghĩ gì đến vương quốc. Nhưng nếu bỏ quy định rằng các số phải là từ $1$ đến $16$ thì các bảng có mọi tổng bằng nhau họp thành một không gian con, và ô vuông của ông sống trong đó.

*Nguồn: "Albrecht Dürer", MacTutor History of Mathematics Archive, và mục về hình vuông của Dürer trong Wolfram MathWorld.*
