---
title: Vẫn cỗ máy ấy, ba lần
form: 2
quote: "Tôi mua thêm cái thứ hai để phòng hờ. Từ đó tôi chịu, không biết cái nào là cái để phòng."
by: "Chủ nhân của hai chiếc ô giống hệt nhau"
---

Danh sách ghi: *ba cối xay, lau sạch*. Trong tủ chỉ có một cái.

Alice tìm sau mấy bao bột, Oliver tìm dưới gầm ghế, nhưng vẫn chỉ một cái. Đó là chiếc cối xay tay cũ bằng gỗ, trên có phễu, dưới có ngăn kéo, bên hông có tay quay, và ai đó đã khắc lên tay cầm một chữ $d$ nhỏ. Trên bụng nó dán ba mảnh nhãn, mỗi mảnh một nét chữ khác nhau: *Độ dốc. Độ xoáy. Nguồn.*

"Một cái cho độ cao, một cái cho gió, một cái cho nước," bà Sevlumma nói. "Ngày xưa bác học như vậy, và ba mươi năm nay bác vẫn đếm như vậy."

Cỗ máy mang chữ $d$ chính là cỗ máy trên mảnh nhãn của Alice. Nó làm ra thứ chờ thêm một bước nữa. Nhưng cùng một cái tay quay, liệu có làm được cả việc của gradient, của rot và của độ phân kỳ trong Chương 4 và Chương 15? Và nếu đổ bột vào xay lại lần nữa thì được gì?

![Hình 1. Chiếc cối với ba mảnh nhãn. Đổ vào phía trên là thứ chờ một số bước, rơi ra phía dưới là thứ chờ thêm một bước nữa.](figs/01-vi.svg)

## Tay quay làm gì

Hãy lấy ngọn gió trên luống rau của Truyện 16.1, bây giờ viết thành dạng: $y^2\,dx+3xy\,dy$. Các chữ phía trước thay đổi theo điểm, còn $dx$ và $dy$ chờ bước đi. Quy tắc của cỗ máy vừa một dòng: *lấy vi phân của mỗi con số đứng trước, rồi đặt nó lên đầu những gì đã có sẵn ở đó, nối bằng dấu $\wedge$.*

Trước $dx$ là $y^2$, vi phân của nó là $2y\,dy$. Trước $dy$ là $3xy$, vi phân của nó là $3y\,dx+3x\,dy$. Vậy

$$d(y^2\,dx+3xy\,dy)=2y\,dy\wedge dx+(3y\,dx+3x\,dy)\wedge dy.$$

Phần còn lại thì Truyện 16.3 đã làm. Mảnh $dy\wedge dy$ bằng 0, còn $dy\wedge dx$ là $-dx\wedge dy$. Ta còn $(3y-2y)\,dx\wedge dy=y\,dx\wedge dy$. Mà $y$ chính là độ xoáy Alice đã cộng ở phía trong luống rau trong Truyện 16.1.

Vì sao đó là độ xoáy? Cỗ máy chỉ hỏi các con số đứng trước thay đổi ra sao. Muốn thấy tận mắt thì đi một vòng. Tại điểm $(1;1)$, Alice đặt một hình vuông nhỏ cạnh $0{,}1$, rồi cô đi quanh nó một vòng trong ngọn gió này.

![Hình 2. Một vòng quanh hình vuông nhỏ. Bốn con số là những gì gió cho ta dọc theo từng cạnh.](figs/02-vi.svg)

Tổng là $0{,}1+0{,}3465-0{,}121-0{,}315=0{,}0105$. Chia cho diện tích $0{,}01$ ta được $1{,}05$, đúng bằng giá trị trung bình của $y$ trên hình vuông nhỏ. Với cạnh $0{,}01$ thì được $1{,}005$. Vậy tại mỗi điểm, cỗ máy cho biết đi một vòng quanh một mảnh tí hon ở đó thì được bao nhiêu, tính cho mỗi đơn vị diện tích.

Với ngọn gió $P\,dx+Q\,dy$ nào và hình vuông cạnh $h$ tí hon nào cũng vậy. Ta viết $P_y$ cho độ dốc của $P$ về bắc, $Q_x$ cho độ dốc của $Q$ về đông. Cạnh dưới đi về đông, cạnh trên đi về tây, nên với $P$ chỉ còn lại phần chênh lệch. Ở cạnh trên, $P$ lớn hơn chừng $P_y\,h$, cạnh dài $h$ và mang dấu trừ: được $-P_y\,h^2$. Cạnh phải đi lên, cạnh trái đi xuống. Ở cạnh phải, $Q$ lớn hơn chừng $Q_x\,h$: được $+Q_x\,h^2$. Vậy cả vòng cho chừng $(Q_x-P_y)\,h^2$. Cỗ máy cũng cho đúng hai độ dốc ấy: $Q_x\,dx\wedge dy$ từ mảnh thứ hai và $P_y\,dy\wedge dx=-P_y\,dx\wedge dy$ từ mảnh thứ nhất. Dấu trừ của cạnh đi về tây chính là dấu trừ của tích ngoài.

## Một tay quay, ba mảnh nhãn

Bây giờ hai bạn đổ vào cối tất cả những gì ba mảnh nhãn đã hứa, chọn từ những thứ nằm trên bàn tối nay: một độ cao, ngọn gió $(z;x;y)$ thổi qua lưới, và dòng nước $(x;y;z)$ chảy qua hộp.

| Đổ vào | Rơi ra | Nhãn |
|---|---|---|
| $x^2y$ | $2xy\,dx+x^2\,dy$ | độ dốc |
| $z\,dx+x\,dy+y\,dz$ | $dz\wedge dx+dx\wedge dy+dy\wedge dz$ | độ xoáy |
| $x\,dy\wedge dz+y\,dz\wedge dx+z\,dx\wedge dy$ | $3\,dx\wedge dy\wedge dz$ | nguồn |

Ở dòng thứ hai, trước mỗi cái bóng có số 1, và đó là độ xoáy $(1;1;1)$ của tấm lưới. Ở dòng thứ ba, vi phân của $x$ được đặt trước $dy\wedge dz$ thành $dx\wedge dy\wedge dz$. Hai mảnh kia cũng cho đúng thứ ấy, vì $dy$ phải vượt qua hai chữ khác mới về tới chỗ của mình, mà hai lần dấu trừ là dấu cộng. Vậy $1+1+1=3$, và đó là nguồn ở mỗi điểm trong hộp.

![Hình 3. Cỗ máy trong không gian. Hàng trên là các dạng, hàng dưới là tên gọi khi ta vẽ chúng thành mũi tên.](figs/03-vi.svg)

::: {.verse}
**Kiểm kê nhà bếp**

| Danh sách ghi ba cối,
| Tìm mãi trong tủ cao.
| Một cối, một tay nắm,
| Hai cối kia, đâu nào?
|
| Bỏ độ cao, được dốc,
| Bỏ gió, được vòng xoay,
| Bỏ nước, được nguồn nước,
| Vẫn một chiếc tay quay.
:::

Vậy gradient, rot và độ phân kỳ đều từ một quy tắc mà ra, áp dụng cho dạng chờ 0, 1 hoặc 2 bước. Ở xứ có bốn hướng, quy tắc ấy vẫn dùng được, và ở đó sẽ phải dán thêm mảnh nhãn thứ tư.

## Bột lại đổ vào cối

"Đổ bột vào xay lần nữa thì sao?" Oliver hỏi, rồi trút ngăn kéo đựng các độ dốc trở lại phễu.

Cậu quay tay quay. Ngăn kéo trống. Cậu quay nữa, còn Alice thò tay vào tận trong cùng. Chẳng có gì.

Hai bạn viết ra giấy. Từ độ cao $x^2y$ đã có $2xy\,dx+x^2dy$. Đổ vào lần nữa, mảnh thứ nhất cho $2x\,dy\wedge dx$, mảnh thứ hai cho $2x\,dx\wedge dy$. Những mảnh có cùng một hướng hai lần thì bằng 0. Còn $2x$ một lần mang dấu trừ, một lần mang dấu cộng, nên cũng thành 0.

![Hình 4. Độ cao đi hai lần qua cối. Lối nào cũng ra 2x, nhưng thứ tự các bước thì khác nhau.](figs/04-vi.svg)

Với độ cao $f$ nào cũng vậy. Mảnh thứ nhất là $f_x\,dx$. Cỗ máy lấy độ dốc về bắc của độ dốc ấy, $f_{xy}$, và đặt nó trước $dy\wedge dx$. Mảnh thứ hai là $f_y\,dy$. Ở đây độ dốc về đông của độ dốc, $f_{yx}$, đứng trước $dx\wedge dy$. Theo định lý Schwarz ở Chương 6, hai số ấy bằng nhau, $f_{xy}=f_{yx}$, nếu các đạo hàm riêng cấp hai liên tục. Nhưng thứ tự của hai bước thì làm đổi dấu. Vì thế cặp này triệt tiêu nhau. Với những dạng nhiều chữ hơn, ta làm y như vậy cho từng cặp hướng, nên

$$d(d\omega)=0$$

với mọi dạng $\omega$ có các đạo hàm riêng cấp hai liên tục. Câu này nghe giống một câu ở Truyện 16.1: biên của biên thì rỗng. Hai câu ấy liên quan với nhau thế nào, Truyện 16.6 sẽ cho thấy. Chương 15 đã gặp chuyện này dưới dạng hai điều riêng rẽ: rot của gradient bằng 0, và độ phân kỳ của rot bằng 0.

| Bắt đầu từ | Xay một lần | Xay hai lần |
|---|---|---:|
| một độ cao $f$ | các độ dốc của nó | không xoáy, $0$ |
| một ngọn gió | độ xoáy của nó | không có nguồn, $0$ |

## Hai từ cho cái ngăn kéo

Nếu ngăn kéo trống, nghĩa là $d\omega=0$, thì $\omega$ gọi là **dạng đóng**. Nếu chính $\omega$ đã rơi ra từ cối, nghĩa là $\omega=d\eta$ với một dạng $\eta$ nào đó, thì nó gọi là **dạng khớp**. Giáo sư Abel vừa lau khô ngăn kéo vừa nói hai từ ấy, và dặn thêm rằng ngày thường chúng mang nghĩa khác. "Đóng" ở đây chẳng liên quan gì tới các tập đóng của Chương 2, cũng chẳng giống cánh cửa đóng. Còn "khớp" nghĩa là có một $\eta$ vừa khít với nó.

Theo phép tính vừa rồi, dạng khớp $d\eta$ nào cũng đóng, miễn là các đạo hàm riêng cấp hai của $\eta$ liên tục. Nhờ vậy ta có một phép thử nhanh. Dạng $y^2dx+x\,dy$, thứ đã tính hóa đơn cho con mèo, cho ra $(1-2y)\,dx\wedge dy$. Đó không phải là 0, nên dạng này không đến từ độ cao nào cả. Ở Truyện 16.2 phải đi hai con đường mới thấy điều ấy, còn bây giờ chỉ cần một vòng quay.

![Hình 5. Dạng nào rơi ra từ cối cũng đóng. Còn phần đóng mà không khớp có gì không thì chưa biết.](figs/05-vi.svg)

Còn với một tích $\alpha\wedge\beta$ thì cỗ máy làm gì? Như trong quy tắc tích ở tập N1, nó làm việc một lần với thừa số thứ nhất, một lần với thừa số thứ hai. Nhưng nếu $\alpha$ chờ một bước thì mảnh thứ hai mang dấu trừ:

$$d(\alpha\wedge\beta)=d\alpha\wedge\beta-\alpha\wedge d\beta.$$

Lý do nằm ở chỗ đứng của bước mới. Cỗ máy đặt nó vào đầu hàng. Muốn tới thừa số thứ hai, nó phải vượt qua cái bước mà $\alpha$ đang chờ, tức là một lần đổi chỗ. Nếu $\alpha$ chờ $k$ bước thì dấu đổi $k$ lần. Còn đứng trước là một độ cao thì chẳng phải vượt gì, và dấu cộng giữ nguyên.

Alice thử với $\alpha=x\,dy$ và $\beta=z\,dx$. Tích là $xz\,dy\wedge dx=-xz\,dx\wedge dy$, và cỗ máy biến nó thành $-x\,dx\wedge dy\wedge dz$. Ở vế kia, $d\alpha\wedge\beta$ là $dx\wedge dy\wedge z\,dx=0$, còn $\alpha\wedge d\beta$ là $x\,dy\wedge dz\wedge dx=x\,dx\wedge dy\wedge dz$. Thêm dấu trừ vào trước thì hai vế bằng nhau.

## Con đường đã đi

![Hình 6. Từ ba mảnh nhãn tới một cỗ máy.](figs/06-vi.svg)

Trên danh sách, bà Sevlumma sửa số 3 thành số 1. Oliver bóc đi hai mảnh nhãn, rồi không biết mình vừa bóc hai mảnh nào, nên lại dán vào. Alice viết lên túi giấy:

::: {.verse}
**Xay hai lần**

| Bột kia đổ lại mà xay,
| Xay xong thò thử bàn tay: chẳng còn.
| Hai lần lấy dốc trên non,
| Đông hay bắc trước vẫn tròn một thôi.
|
| Bước đi hễ đổi chỗ rồi
| Là thêm dấu ngược, cộng đôi hết liền.
| Mép khăn, mép lưới, mép viền:
| Đi quanh một lượt lại nguyên chỗ đầu.
:::

Chiếc cối sạch sẽ đã nằm lại trong tủ. Nhưng mọi thứ đi qua nó đêm nay đều viết theo những hướng thẳng: đông, bắc, lên trên. Tấm lưới thì phồng, sông băng thì tròn, còn ngọn núi ngoài kia chẳng theo hướng nào. Làm sao cộng một dạng trên một thứ bị uốn cong?

## Bí mật toán học

> **Đạo hàm ngoài:** với $\omega=\sum_I a_I\,dx_I$ thì $d\omega=\sum_I da_I\wedge dx_I$. Từ một $k$-dạng ta được một $(k+1)$-dạng. Với hàm $f$, đó là vi phân $df$.
>
> **Trong không gian:** $df$ có các con số của $\nabla f$. $d(P\,dx+Q\,dy+R\,dz)$ có các con số của $\nabla\times(P;Q;R)$. $d(P\,dy\wedge dz+Q\,dz\wedge dx+R\,dx\wedge dy)=(P_x+Q_y+R_z)\,dx\wedge dy\wedge dz$.
>
> **Trong mặt phẳng:** $d(P\,dx+Q\,dy)=(Q_x-P_y)\,dx\wedge dy$.
>
> **Hai lần thì hết:** nếu các đạo hàm riêng cấp hai liên tục thì $d(d\omega)=0$.
>
> **Tích:** với $k$-dạng $\alpha$ thì $d(\alpha\wedge\beta)=d\alpha\wedge\beta+(-1)^k\,\alpha\wedge d\beta$.
>
> **Dạng đóng:** $d\omega=0$. **Dạng khớp:** $\omega=d\eta$ với một $\eta$ nào đó. Nếu các đạo hàm riêng cấp hai của $\eta$ liên tục thì dạng khớp $d\eta$ là dạng đóng.

Ở đây $P_x$ là cách viết gọn của độ dốc $\dfrac{\partial P}{\partial x}$, còn tổng theo $I$ chạy qua các danh sách hướng của Truyện 16.3. Các hàm $a_I$ phải có độ dốc liên tục thì cỗ máy mới chạy được. Trong dòng nói về không gian, các con số của 1-dạng đọc theo thứ tự $dx,dy,dz$, còn các con số của 2-dạng đọc theo thứ tự $dy\wedge dz$, $dz\wedge dx$, $dx\wedge dy$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cỗ máy $d$ | Một cái cối dán ba mảnh nhãn | Tính độ dốc, độ xoáy và nguồn bằng một quy tắc |
| Bước mới | Một vòng quanh hình vuông nhỏ | Hiểu thứ rơi ra là gì |
| $d(d\omega)=0$ | Bột lại đổ vào cối | Biết rằng gradient không xoáy |
| Dạng đóng | Ngăn kéo trống | Thử xem có thể có độ cao hay không |
| Dạng khớp | Nó rơi ra từ cối | Tổng dọc đường chỉ bằng độ cao cuối trừ độ cao đầu |
| Quy tắc tích | Bước mới phải vượt qua | Lấy đạo hàm của tích các dạng |

## Thử nghĩ xem

1. Hãy cho $xy\,dz+z\,dx$ vào cỗ máy. Viết kết quả theo $dy\wedge dz$ và $dz\wedge dx$.
2. Dạng $yz\,dx+xz\,dy+xy\,dz$ có đóng không? Có khớp không?
3. Ở Truyện 16.2, dạng $y^2dx+x\,dy$ cho $\frac{13}{15}$ trên đường cong $(t;t^2)$ và $\frac56$ trên đường thẳng. Hãy cộng $d(y^2dx+x\,dy)$ trên mảnh đất nằm giữa hai con đường. Bạn nhận ra điều gì?

::: {.answers}
**Lời giải.** 1. Từ $xy\,dz$ ta được $y\,dx\wedge dz+x\,dy\wedge dz$, từ $z\,dx$ ta được $dz\wedge dx$. Cộng lại là $x\,dy\wedge dz+(1-y)\,dz\wedge dx$. 2. Nó khớp, vì nó rơi ra từ $xyz$. Vậy nó cũng đóng, khỏi phải tính thêm. 3. Giữa hai con đường, $y$ chạy từ $x^2$ tới $x$, và $1-2y$ cho $\int_0^1(x-x^2-x^2+x^4)\,dx=\frac12-\frac23+\frac15=\frac1{30}$. Mà $\frac{13}{15}-\frac56$ cũng bằng $\frac1{30}$. Đi bằng đường cong rồi về bằng đường thẳng là đi một vòng quanh mảnh đất ấy ngược chiều kim đồng hồ, và đó là định lý Green của Chương 13.
:::

## Ghi chú lịch sử

**Bữa trưa ở Hamburg.** Mùa hè năm 1934, Trần Tỉnh Thân (Shiing-Shen Chern) tới Hamburg du học. Ông dự seminar của Erich Kähler về các hệ vi phân ngoài; Kähler khi ấy vừa in một tập sách mỏng về lý thuyết của Élie Cartan. Về sau ông viết rằng mình đã học phép tính vi phân ngoài từ Kähler. Ông còn ghi lại một chuyện nữa: "Chúng tôi thường ăn trưa với nhau ở nhà hàng Curio Haus gần viện." Trên đĩa có món gì thì không thấy chép.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Erich Kähler", MacTutor History of Mathematics.*
