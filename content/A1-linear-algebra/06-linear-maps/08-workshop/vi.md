---
title: Xưởng làm cổng
form: 2
quote: "Bột với đường, cộng lại 200 gam. Mỗi thứ bao nhiêu là chuyện riêng trong nhà."
by: "Nhãn dán trên cái túi đang cân"
---

Tối cuối cùng, ông Edmund đóng cửa hàng rồi mà vẫn cho mọi người ở lại trong sảnh. Các cánh cổng để ngỏ, kêu ro ro. Trên chiếc bàn dài có một cái cân nhà bếp, một cỗ bài, và một cánh cổng bằng đồng còn làm dở. Trên cổng có bốn lỗ trống, chờ người ta lắp vào bốn con số.

Muốn thử những trò dưới đây thì không cần cả một gian sảnh. Có căn bếp là đủ.

## Phòng thí nghiệm

### Túi bột trên cân

Trò này chơi hai người. Một người đổ ít bột và ít đường vào cùng một túi, nhớ xem mỗi thứ bao nhiêu và không nói cho ai biết. Người kia đem cân cái túi. Cân chỉ $200$ gam. Trong túi có bao nhiêu bột?

Không thể trả lời được. Cái cân là một cánh cổng tuyến tính theo quy tắc $T(x,y)=x+y$, trong đó $x$ là số gam bột, $y$ là số gam đường. Cổng này quên mất một hướng. Bớt mười gam bột, thêm mười gam đường là đi theo mũi tên $(-10,10)$, mà kim cân không nhúc nhích.

Bây giờ hỏi thêm một câu nữa, hỏi giá tiền. Ở cửa hàng ông Edmund, mười gam bột giá một xu, mười gam đường giá hai xu. Trong mọi túi nặng $200$ gam, chỉ có một túi giá $28$ xu, là túi ở dòng thứ ba trong bảng.

| Bột (gam) | Đường (gam) | Cân chỉ | Giá (xu) |
|---|---|---|---|
| $200$ | $0$ | $200$ | $20$ |
| $150$ | $50$ | $200$ | $25$ |
| $120$ | $80$ | $200$ | $28$ |
| $0$ | $200$ | $200$ | $40$ |

Giá tiền cũng quên một hướng, nhưng là một hướng khác. Bớt hai mươi gam bột là bớt hai xu, thêm mười gam đường là thêm đúng hai xu. Thế là đi theo mũi tên $(-20,10)$ mà giá vẫn y nguyên. Nhưng lần này cái cân lại biết, vì túi nhẹ đi mười gam. Hai mũi tên $(-10,10)$ và $(-20,10)$ nằm trên hai đường thẳng khác nhau, nên chỉ có vector $\mathbf 0$ là bị cả hai câu hỏi cùng quên. Đổi bột lấy đường kiểu gì thì cân hoặc giá cũng phải đổi theo. Vì vậy ở đây hai con số là đủ để tìm ra hai con số.

![Hình 1. Mọi túi nặng 200 gam nằm trên một đường thẳng, mọi túi giá 28 xu nằm trên một đường thẳng khác. Hai đường gặp nhau ở đúng một túi.](figs/01-vi.svg)

Có những câu hỏi thứ hai chẳng giúp được gì. Chẳng hạn, cái túi nặng bao nhiêu lạng? Cánh cổng này quên đúng cái hướng mà cái cân đã quên, nên hỏi xong ta cũng không biết thêm điều gì.

### Cỗ bài bị xô nghiêng

Đặt một cỗ bài dày lên bàn, quay cạnh dài về phía mình, rồi lấy bút chì kẻ một đường thẳng đứng ở chính giữa cạnh ấy. Áp cái thước vào đầu bên trái mà đẩy cho cỗ bài nghiêng đi. Lá nào càng cao thì xê sang phải càng nhiều, cao gấp đôi thì xê gấp đôi, lá dưới cùng thì nằm yên. Nhìn từ phía trước, đó chính là cổng xô nghiêng, và vạch bút chì vẫn thẳng.

Giờ đẩy thêm một lần nữa, mạnh đúng như lần đầu. Nếu lần đầu có ma trận $\begin{pmatrix}1&\frac12\\0&1\end{pmatrix}$ thì cả hai lần gộp lại là

$$\begin{pmatrix}1&\frac12\\0&1\end{pmatrix}\begin{pmatrix}1&\frac12\\0&1\end{pmatrix}=\begin{pmatrix}1&1\\0&1\end{pmatrix}$$

Lá bài ở độ cao $4$ xê đi $2$, rồi lại xê thêm $2$. Đẩy ngược về bên trái thì cỗ bài trở lại như cũ, vậy là không mất gì.

Lần thứ ba, hãy đặt một cái cốc nằm nghiêng, rồi lấy cốc mà đẩy thay cho thước. Các lá bài nằm theo thành cốc tròn, và vạch bút chì cong đi. Vẫn có thể đẩy cỗ bài về như cũ, nên lần này cũng không mất gì. Nhưng không có cánh cổng tuyến tính nào biến đường thẳng thành đường cong. Vậy có cổng không làm mất gì mà vẫn không tuyến tính.

![Hình 2. Cạnh của cỗ bài: lúc để yên, sau một lần đẩy, sau hai lần đẩy, và khi đẩy bằng cái cốc tròn.](figs/02-vi.svg)

### Cánh cổng có bốn lỗ trống

Cánh cổng làm dở cần bốn con số. Cột thứ nhất cho biết $(1,0)$ tới đâu, cột thứ hai cho biết $(0,1)$ tới đâu. Có bốn người khách đến đặt cổng, và thợ khóa là bạn.

::: {.play #gate-maker}
![](figs/play-vi.svg)

**Bạn có làm được cánh cổng muốn quên gì thì quên đúng thứ ấy không?** Hình bên trái là những gì đi vào, trong đó $(1,0)$ màu xanh, $(0,1)$ màu cam. Hình bên phải là những gì đi ra. Ở đó, mũi tên xanh là cột thứ nhất, mũi tên cam là cột thứ hai. Màu vàng đánh dấu những gì ra thành vector $\mathbf 0$. Chơi trên màn hình thì có bốn nhiệm vụ: hãy chỉnh bốn con số, đoán xem cổng quên mấy hướng, rồi bấm một trong ba nút. Chơi trên giấy: viết bốn số từ −5 đến 5 vào một ô vuông có hai hàng, hai cột, rồi vẽ hai cột thành hai mũi tên cùng xuất phát từ một điểm. Nếu hai mũi tên nằm trên hai đường thẳng khác nhau, cổng không quên gì. Nếu cùng nằm trên một đường thẳng, cổng quên một hướng. Nếu cả hai mũi tên đều có độ dài bằng 0, cổng quên tất cả.
:::

Ai chơi trên giấy thì đây là bốn cánh cổng mà khách đặt. Lời giải ghi ngay bên cạnh, nên hãy lấy tay che nửa bên phải của bảng đã.

| Cổng phải quên | Một lời giải | Vì sao |
|---|---|---|
| đúng một hướng, mà không số nào trong bốn số bằng $0$ | $\begin{pmatrix}2&1\\4&2\end{pmatrix}$ | Hai cột $(2,4)$ và $(1,2)$ nằm trên một đường thẳng |
| hướng $(2,1)$, ngoài ra không quên hướng nào khác | $\begin{pmatrix}1&-2\\3&-6\end{pmatrix}$ | Hai lần cột thứ nhất cộng một lần cột thứ hai thì ra vector $\mathbf 0$ |
| đúng cái hướng mà mọi thứ đi ra | $\begin{pmatrix}2&-4\\1&-2\end{pmatrix}$ | Mọi thứ đi ra trên đường thẳng của $(2,1)$, mà $(2,1)$ thì tới vector $\mathbf 0$ |
| tất cả | $\begin{pmatrix}0&0\\0&0\end{pmatrix}$ | Chỉ cần một số khác $0$ là đã có thứ lọt qua |

Cánh cổng thứ ba có một điều bất ngờ. Cho $(1,1)$ đi qua thì được $(-2,-1)$. Cho $(-2,-1)$ đi qua chính cổng ấy lần nữa thì được vector $\mathbf 0$. Mũi tên nào cũng thế cả. Qua cổng lần đầu, mũi tên nào cũng ra nằm trên đường thẳng của $(2,1)$, mà đó đúng là đường thẳng cổng này quên. Vậy cổng thì không phải là cổng quên tất cả, nhưng đi qua hai lần thì chẳng còn gì.

## Câu đố

1. Trong các cổng sau, cổng nào tuyến tính: $(x,y)\mapsto(3x,2y)$, $(x,y)\mapsto(x+5,y)$, $x\mapsto|x|$, $x\mapsto x^2$? Ký hiệu $|x|$ là con số đã bỏ dấu trừ, nên $|3|=3$ và $|-3|=3$.
2. Một cổng tuyến tính $T$ cho cùng một kết quả với $(3,4)$ và $(5,2)$. Cổng ấy đưa $(2,-2)$ tới đâu?
3. Có hai mươi hướng đi vào một cổng tuyến tính, và ảnh của cổng có $12$ chiều. Hạt nhân có bao nhiêu chiều?
4. Cổng tuyến tính từ không gian $5$ chiều sang không gian $3$ chiều có thể không làm mất gì không? Cổng từ $3$ chiều sang $5$ chiều có thể tới được mọi chỗ không?
5. Một cổng tuyến tính đưa $(1,0)$ tới $(2,1)$ và đưa $(1,1)$ tới $(3,3)$. Còn $(2,3)$ thì tới đâu?
6. Soi gương $(x,y)\mapsto(-x,y)$ trước rồi quay một phần tư vòng ngược chiều kim đồng hồ, hoặc làm theo thứ tự ngược lại: có như nhau không? Hãy đi theo mũi tên $(1,0)$.
7. Hai bản vẽ ghi $\begin{pmatrix}1&0\\0&2\end{pmatrix}$ và $\begin{pmatrix}2&0\\0&1\end{pmatrix}$. Chúng có thể cùng tả một cánh cổng không?
8. Một phòng giữ áo nhận các đường $a+bx$. Người thứ nhất phát vé $(b,a)$, người thứ hai phát vé $(a+b,a-b)$, người thứ ba phát vé $(a+b,2a+2b)$. Ai giữ áo giỏi?
9. Mỗi vị trí $(x,y)$ trong ngôi làng của Alice được viết là $(x,y,1)$, rồi đi qua cổng có ma trận $\begin{pmatrix}2&0&-3\\0&2&-1\\0&0&1\end{pmatrix}$. Vị trí nào đứng yên, và cánh cổng này làm gì với ngôi làng?

::: {.answers}
**Lời giải.** 1. Chỉ có cổng thứ nhất. Cổng thứ hai đưa $(0,0)$ tới $(5,0)$. Cổng thứ ba giữ nguyên số $0$, nhưng $|1+(-1)|=0$ trong khi $|1|+|-1|=2$. Cổng thứ tư cũng giữ nguyên số $0$, nhưng $(1+1)^2=4$ trong khi $1^2+1^2=2$. 2. $(2,-2)=(5,2)-(3,4)$, nên kết quả là $T(5,2)-T(3,4)=\mathbf 0$. Mũi tên $(2,-2)$ nằm trong hạt nhân. 3. $20-12=8$ chiều. 4. Cả hai đều không. Trường hợp đầu, hạng nhiều nhất là $3$, nên hạt nhân có ít nhất $5-3=2$ chiều. Trường hợp sau, hạng nhiều nhất là $3$, mà bên kia có $5$ chiều. 5. $(0,1)=(1,1)-(1,0)$ tới $(3,3)-(2,1)=(1,2)$. Vậy $(2,3)$ tới $2(2,1)+3(1,2)=(7,8)$. 6. Không như nhau. Soi gương trước rồi quay thì $(1,0)$ tới $(-1,0)$, rồi tới $(0,-1)$. Theo thứ tự ngược lại thì $(1,0)$ tới $(0,1)$, và tấm gương để nguyên mũi tên ở đó. 7. Có. Cánh cổng ấy kéo giãn gấp đôi một trong hai hướng. Đổi thứ tự hai hướng của cơ sở thì bản vẽ thứ nhất trở thành bản vẽ thứ hai. 8. Người thứ nhất và người thứ hai. Nhìn vé $(b,a)$ là đọc được cả hai số, còn với vé $(a+b,a-b)$ thì $a$ là nửa tổng, $b$ là nửa hiệu. Người thứ ba phát cho hai đường $1$ và $x$ cùng một vé $(1,2)$, còn vé $(1,0)$ thì không bao giờ có ai nhận. 9. Vị trí $(x,y)$ tới $(2x-3,2y-1)$. Muốn đứng yên thì $x=2x-3$ và $y=2y-1$, tức là chỉ có $(3,1)$. Mọi vị trí khác ra xa $(3,1)$ gấp đôi, theo đúng hướng cũ.
:::

## Sổ tay của cả chương

| Ý tưởng | Nội dung | Chỗ cần cẩn thận |
|---|---|---|
| Ánh xạ tuyến tính | $T(\mathbf u+\mathbf v)=T(\mathbf u)+T(\mathbf v)$ và $T(c\,\mathbf u)=c\,T(\mathbf u)$ | Chỉ có $T(\mathbf 0)=\mathbf 0$ thì chưa đủ |
| Hạt nhân | Tất cả những gì ra thành $\mathbf 0$ | Hạt nhân nằm ở phía đi vào |
| Ảnh | Tất cả những gì có thể đi ra | Ảnh có thể nhỏ hơn không gian đích |
| Hạng và số khuyết | $\dim V=\text{số khuyết}+\text{hạng}$ | $V$ là không gian nguồn, có số chiều hữu hạn |
| Ma trận của ánh xạ | Cột $j$ là chỗ vector cơ sở thứ $j$ tới | Phải nói rõ dùng cơ sở nào |
| Hai cổng nối nhau | $BA$: qua $A$ trước, $B$ sau | Không đổi thứ tự được |
| Đổi cơ sở | $P^{-1}AP$ | $P$ đổi số mới thành số cũ |
| Đẳng cấu | Tuyến tính, không mất gì, không sót gì | Không mang theo độ dài |
| Ánh xạ afin | $\mathbf v\mapsto A\mathbf v+\mathbf t$, thành ma trận khi thêm một tọa độ | Vị trí: số cuối là $1$. Hướng: số cuối là $0$ |

::: {.verse}
**Ông Edmund khép cổng**

| Đêm rồi, tạm biệt cổng quay,
| Mái nhà nằm ngửa, mai ngày dựng lên.
| Ngủ đi, cổng ép, cho yên,
| Cái ô bẹp dí dựa bên góc tường.
| Tay không ông bước như thường,
| Qua rồi, ông vẫn thẳng đường tay không.
:::

## Cánh cửa tiếp theo

Sáng hôm sau, trước cửa hàng có một ông đo đất, vai vắt cuộn thước dây, bùn lên tận đầu gối. Ông có một bãi cỏ vuông, trên bản đồ dài một bước, rộng một bước, và ai đó đã đẩy tấm bản đồ qua cánh cổng $\begin{pmatrix}2&1\\1&2\end{pmatrix}$. Bây giờ bãi cỏ xiên hẳn đi, bốn góc là $(0,0)$, $(2,1)$, $(3,3)$ và $(1,2)$.

![Hình 3. Bãi cỏ trước và sau khi qua cổng.](figs/03-vi.svg)

Ông đo đất phải tính xem bãi cỏ mới cần gieo bao nhiêu hạt giống. Oliver định đo hai cạnh rồi nhân với nhau, như với hình chữ nhật. Cô bé Alice ghép bốn que diêm thành khung bãi cỏ, rồi ấn cho cái khung xẹp hẳn xuống. Các cạnh vẫn dài như trước mà bên trong chẳng còn chỗ cho ngọn cỏ nào. Vậy chỉ biết độ dài các cạnh thì chưa đủ.

Nhưng bốn con số của cánh cổng thì phải đủ, vì chúng định sẵn cả bốn góc. Cánh cổng làm bãi cỏ rộng ra hay hẹp đi bao nhiêu lần?
