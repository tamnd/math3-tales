---
title: Hai chìa khóa, ba quả trứng và một viên bi
form: 2
---

Đất sét đã bám vào tay thợ gốm thì không dễ gì chịu buông. Ông Frederick rửa tay rất lâu, đủ lâu để làm xong ba thí nghiệm. Thí nghiệm đầu cần hai chiếc chìa khóa và một sợi dây, thí nghiệm thứ hai cần cây bút chì, thí nghiệm thứ ba cần một hộp trứng và một viên bi. Trước mỗi lần thử, hãy nói to xem mình đoán gì. Không ai nghe thấy thì không tính.

## Phòng thí nghiệm

### Hai chìa khóa treo chung một dây

Lấy hai chiếc ghế, buộc một sợi dây ngang từ lưng ghế này sang lưng ghế kia, hơi chùng một chút. Treo lên dây hai chiếc chìa khóa nặng bằng nhau, bằng hai đoạn chỉ dài bằng nhau, cách nhau chừng một gang tay. Chìa khóa bây giờ có thể đung đưa ra trước rồi ra sau, vuông góc với sợi dây. Có ba cách bắt đầu.

| Thả thế nào | Viết thành mũi tên | Sẽ thấy gì |
|---|---|---|
| Kéo cả hai ra trước | $(1;1)$ | Hai chiếc đung đưa đều nhau, và cứ đều nhau mãi |
| Một chiếc ra trước, một chiếc ra sau | $(1;-1)$ | Hai chiếc luôn ngược nhau, và cứ ngược nhau mãi |
| Chỉ kéo chiếc thứ nhất | $(1;0)$ | Chiếc thứ nhất nhường dần đà của mình. Một lúc sau thì nó treo im, còn chiếc thứ hai đung đưa |

![Hình 1. Bên trái: sợi dây và hai chiếc chìa khóa, nhìn từ phía trước. Bên phải: ba cách bắt đầu, nhìn từ trên xuống. Mũi tên cho biết mỗi chiếc được kéo lệch đi bao xa.](figs/01-vi.svg)

Lạ nhất là dòng thứ ba, nhưng hãy xem hai dòng đầu trước. Sợi dây truyền cú đẩy từ chiếc này sang chiếc kia, chiều đi và chiều về như nhau. Vì thế ma trận của hai chiếc chìa khóa là ma trận đối xứng. Hai chiếc lại giống hệt nhau, nên hai số trên đường chéo chính bằng nhau: $\begin{pmatrix}a&b\\b&a\end{pmatrix}$. Ma trận kiểu này luôn có hai trục $(1;1)$ và $(1;-1)$, dù $a$ và $b$ là số nào. Đã bắt đầu trên một trục thì cứ ở mãi trên trục ấy.

Kéo riêng chiếc thứ nhất thì không rơi vào trục nào. Nhưng nó là tổng của hai mũi tên nằm trên trục:

$$(1;0)=\tfrac12(1;1)+\tfrac12(1;-1)$$

Hai kiểu đung đưa ấy diễn ra cùng một lúc, và một kiểu nhanh hơn kiểu kia chút ít. Dần dần chúng lệch nhịp. Đến khi kiểu nhanh vượt trước đúng nửa nhịp, nó chỉ về phía ngược lại. Dấu cộng thành ra dấu trừ, và $\tfrac12(1;1)-\tfrac12(1;-1)=(0;1)$. Lúc này chiếc thứ hai giữ trọn cái đà, chiếc thứ nhất chẳng còn gì. Lâu hơn nữa thì hai kiểu lại khớp nhịp, và cái đà quay về chỗ cũ.

![Hình 2. Chỉ có chiếc thứ nhất được kéo ra. Trong khoảng thời gian của hình, một kiểu đung đưa đi 10 nhịp, kiểu kia đi 11 nhịp. Ở giữa hình, chiếc thứ nhất treo im.](figs/02-vi.svg)

::: {.verse}
**Hai chiếc chìa khóa**

| Tôi kéo riêng một chiếc,
| Chiếc kia treo lặng im.
| Lát sau, đà biến mất,
| Sang chiếc kia mà tìm.
|
| Kéo hai chiếc cùng lúc,
| Đà hai bên như nhau.
| Chẳng bên nào thừa cả,
| Biết đem cho ai đâu.
:::

Bây giờ hãy thay một đoạn chỉ bằng đoạn dài hơn rồi lại kéo riêng chiếc thứ nhất. Hai số trên đường chéo chính không còn bằng nhau, hai trục chuyển sang phương khác, và chiếc thứ nhất giữ lại một phần đà cho mình. (Lần nào không khí cũng lấy đi một ít, nên rốt cuộc cả hai chiếc đều treo im.)

### Quả trứng qua thư

Bảo tàng còn ba quả trứng đá nữa. Lần này rơm bị ướt nên mực nhòe hết, trên mỗi tấm thiếp chỉ đọc được con số của vành trứng. Được cái bảo tàng rất chịu khó trả lời thư. Bạn nêu một điểm, họ gửi lại giá trị của biểu thức tại điểm ấy. Mỗi lá thư tốn một con tem, nên hãy nghĩ kỹ rồi mới viết.

::: {.play #egg-post}
![](figs/03-vi.svg)

**Quả trứng qua thư.** Quả trứng nằm theo hướng nào? Chọn một điểm, bảo tàng sẽ gửi giá trị tại điểm ấy. Giá trị nhỏ hơn số của vành thì điểm ở trong quả trứng, lớn hơn thì điểm ở ngoài. Xoay đường nét đứt cho đến khi bạn tin rằng nó chạy dọc quả trứng, rồi đặt hộp vào đó. Có cả thảy ba quả. *Chơi trên giấy, hai người:* một người viết kín biểu thức $5x^2+6xy+5y^2$, hoặc một biểu thức khác với ba con số tự chọn, rồi nói ra số của vành. Muốn thành quả trứng thì số đầu và số cuối phải dương, còn bình phương của số giữa phải nhỏ hơn bốn lần tích của hai số kia. Người còn lại hỏi từng điểm, nghe giá trị, rồi vẽ đường thẳng chạy dọc quả trứng. Ai hỏi ít hơn thì thắng.
:::

Gặp giá trị nhỏ là gặp tin mừng. Hướng nào giá trị tăng chậm thì vành ở xa, và quả trứng dài theo hướng ấy. Nhưng cũng chẳng cần đi dò. Quả nào cũng chỉ cần ba lá thư, miễn là chọn đúng ba điểm. Đó là câu đố số 5.

### Đồi núi trong hộp trứng

Lấy một viên bi và một hộp trứng rỗng bằng giấy bồi, loại có những chóp nhọn nhô lên giữa các hốc. Tìm ba chỗ mà viên bi có thể nằm yên nếu đặt thật khéo: đáy một cái hốc, đỉnh một cái chóp, và bờ thấp ngăn giữa hai hốc cạnh nhau. Rồi khẽ đẩy viên bi về nhiều phía.

| Chỗ đặt | Đẩy thì sao | Hai giá trị riêng | Tên gọi |
|---|---|---|---|
| Đáy hốc | Đẩy về phía nào viên bi cũng quay lại | đều dương | bát |
| Đỉnh chóp | Đẩy về phía nào viên bi cũng lăn mất | đều âm | đỉnh đồi |
| Giữa hai hốc | Về phía chóp thì dốc lên, về phía hốc thì dốc xuống | một dương, một âm | yên ngựa |

![Hình 3. Hộp trứng nhìn từ trên xuống. Giữa hai hốc cạnh nhau có một chỗ hình yên ngựa.](figs/04-vi.svg)

Ở cả ba chỗ, mặt giấy đều nằm ngang. Vậy chỉ biết mặt nằm ngang thì chưa biết gì cả. Phải xem hình dáng chung quanh, mà hình dáng ấy do dấu của hai giá trị riêng quyết định.

Với hộp trứng thì mắt nhìn ra ngay. Còn ở một chiếc bát đất, chỗ dốc thường quá nhẹ, mắt không thấy được. Đây là bốn chiếc bát trên kệ, và một viên bi.

::: {.play #marble-test}
![](figs/05-vi.svg)

**Để viên bi quyết định.** Có phải thả ở đường nào viên bi cũng lăn về giữa bát không? Xoay đường nét đứt rồi thả viên bi. Nếu tin rằng đường nào bi cũng về, hãy giữ chiếc bát lại. Nếu có một đường mà bi không về, cho bát vào bể ngâm để nó lại thành đất sét. Có cả thảy bốn chiếc. *Trên giấy:* vẽ một hình tròn và mười hai đường thẳng qua tâm, đường nọ cách đường kia $15$ độ. Trên mỗi đường lấy điểm cách tâm một đơn vị, thay tọa độ vào $x^2+4xy+y^2$. Ra số dương thì tô đường ấy màu xanh, ra số âm thì tô màu cam.
:::

Nếu bạn lỡ giữ lại chiếc bát thứ tư thì cũng đừng buồn. Cả bốn số trong ma trận của nó đều dương, và trong mười hai đường thì mười đường đưa viên bi về đáy. Một đường để viên bi nằm yên tại chỗ, và chỉ một đường cho viên bi lăn đi, rất chậm. Ai chỉ thử vài đường thì lúc nào cũng có thể bỏ sót đúng đường hỏng. Phép tính thì không bỏ sót: $4\cdot8-6^2=-4$ là số âm, vậy thế nào cũng có lối đi xuống.

## Câu đố

1. Ma trận của hai chiếc chìa khóa là $\begin{pmatrix}4&2\\2&4\end{pmatrix}$. Hai trục của nó là gì, với những giá trị riêng nào?
2. Một ma trận có vector riêng $(1;0)$ ứng với giá trị riêng $2$ và vector riêng $(1;1)$ ứng với giá trị riêng $3$. Nó có thể đối xứng không?
3. Bát, máng hay yên ngựa? $3x^2+2xy+3y^2$, rồi $x^2+2xy+y^2$, rồi $x^2+6xy+2y^2$.
4. Một quả trứng có phương trình $2x^2+2xy+2y^2=3$. Nó nằm theo hướng nào, và hộp phải dài rộng bao nhiêu?
5. Bảo tàng đã trả lời ba lá thư. Giá trị là $4$ tại $(1;0)$, cũng là $4$ tại $(0;1)$, và là $6$ tại $(1;1)$. Hãy tìm lại cả biểu thức. Quả trứng này nằm theo hướng nào?
6. Cho $A=\begin{pmatrix}3&1\\1&3\end{pmatrix}$. Dùng các trục để tìm xem $A^5$ đưa mũi tên $(2;0)$ đến đâu, mà không phải nhân ma trận với chính nó.
7. Hãy tách $\begin{pmatrix}4&2\\2&5\end{pmatrix}$ thành hai nửa $LL^{\mathsf T}$. Có thể giảm số $5$ xuống đến đâu mà vẫn còn tách được?
8. Một ma trận đối xứng hai hàng có các giá trị riêng $8$ và $3$. Một mũi tên được $7{,}9$ điểm. Tính theo bình phương, bao nhiêu phần của mũi tên thuộc về người thắng, và nó lệch khỏi người thắng chừng mấy độ?
9. Lấy $M=\begin{pmatrix}1&4\\0&1\end{pmatrix}$, một ma trận không đối xứng. Ma trận $M^{\mathsf T}M$ có đối xứng không? Nó có phải là bát không?

::: {.answers}
**Lời giải.**

1. $(1;1)$ được đưa đến $(6;6)$, còn $(1;-1)$ được đưa đến $(2;-2)$. Vậy đó là hai trục, với giá trị riêng $6$ và $2$.
2. Không. Với ma trận đối xứng, hai vector riêng ứng với hai giá trị riêng khác nhau phải vuông góc, mà tích vô hướng của hai vector này lại bằng $1$.
3. Biểu thức đầu là bát, vì $3\cdot3-1^2=8$ và $3$ đều dương. Biểu thức thứ hai là máng, vì nó bằng $(x+y)^2$ và bằng $0$ dọc theo $(1;-1)$. Biểu thức thứ ba là yên ngựa, vì $1\cdot2-3^2=-7$. Tại $(1;-1)$ nó có giá trị $-3$.
4. Ma trận $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ có giá trị riêng $3$ trên $(1;1)$ và $1$ trên $(1;-1)$. Hai bán trục là $\sqrt{3/3}=1$ và $\sqrt{3/1}\approx1{,}73$. Hộp dài khoảng $3{,}46$ theo phương $(1;-1)$ và rộng $2$.
5. Tại $(1;0)$ chỉ còn số đứng trước $x^2$, tại $(0;1)$ chỉ còn số đứng trước $y^2$. Tại $(1;1)$ cả ba số cộng lại, nên số đứng trước $xy$ là $6-4-4=-2$. Biểu thức là $4x^2-2xy+4y^2$. Giá trị riêng là $3$ trên $(1;1)$ và $5$ trên $(1;-1)$, vậy quả trứng dài theo phương $(1;1)$.
6. $(2;0)=(1;1)+(1;-1)$. Trên trục thứ nhất, nhân năm lần với $4$ được $4^5=1024$. Trên trục thứ hai, nhân năm lần với $2$ được $2^5=32$. Kết quả là $1024\,(1;1)+32\,(1;-1)=(1056;992)$.
7. $L=\begin{pmatrix}2&0\\1&2\end{pmatrix}$. Nếu thay số $5$ bằng $s$, số cuối cùng của $L$ là $\sqrt{s-1}$. Khi $s=1$, số ấy bằng $0$ và chiếc bát đã thành máng. Vậy $s$ phải lớn hơn $1$.
8. Gọi $s$ là phần thuộc về người thắng. Ta có $8s+3(1-s)=7{,}9$, nên $s=0{,}98$. Bóng trên người thắng dài $\sqrt{0{,}98}\approx0{,}99$ lần mũi tên, ứng với góc khoảng $8$ độ.
9. Có: $M^{\mathsf T}M=\begin{pmatrix}1&4\\4&17\end{pmatrix}$. Nó là bát, vì $1$ và $1\cdot17-4^2=1$ đều dương. Hãy giữ lại ma trận này. Chương sau sẽ cần đến.
:::

## Sổ tay của cả chương

| Truyện | Ý chính | Hình ảnh để nhớ | Chỗ cần cẩn thận |
|---|---|---|---|
| 1 | Ma trận đối xứng có các giá trị riêng thực và các trục vuông góc | Hai ấm trà đẩy nhau mạnh như nhau | Giá trị riêng thực chưa đủ để ma trận đối xứng |
| 2 | $A=Q\Lambda Q^{\mathsf T}$: đo theo các trục, kéo giãn, rồi ghép lại | Hai ấm trà và hai khúc nhạc của chúng | Giá trị riêng bị lặp thì phải tự chọn các trục vuông góc |
| 3 | Ma trận đối xứng vẽ ra quả trứng có các bán trục $\sqrt{c/\lambda}$ | Tờ giấy xoay, quả trứng nằm yên | Giá trị riêng lớn ứng với trục ngắn |
| 4 | Mọi giá trị riêng đều dương đúng khi mặt cong là chiếc bát | Viên bi lăn về đáy | Các số dương trong ma trận chưa nói lên điều gì, và một định thức con chính bằng $0$ che mất những gì đứng sau |
| 5 | Chiếc bát tách được thành hai nửa, $A=LL^{\mathsf T}$ | Chiếc khuôn và ảnh trong gương | Gặp số không dương dưới dấu căn thì ma trận không phải là bát |
| 6 | Thương Rayleigh tìm ra các trục bằng một cuộc thi | Mũi tên không bị lệch sang bên nào | Cuộc thi chỉ công bằng với ma trận đối xứng |

::: {.verse}
**Điều ông thợ gốm không nói**

| Gấp đôi bảng số mà xem:
| Mỗi con số gặp anh em bên này.
| Trục vuông góc, kẻ ra đây,
| Mũi tên trên ấy chẳng xoay khỏi đường.
| Trị riêng nếu thảy đều dương,
| Thì bi lăn mấy dặm trường cũng về.
| Dấu trừ lọt xuống một bề,
| Xúp tìm ra lối, tràn trề chảy qua.
| Bát kia xẻ dọc, hóa ra
| Nửa này với nửa kia là bóng gương.
| Phương nào mạnh nhất? Ước lường,
| Lệch đi một chút, điểm dường như nguyên.
:::

## Cánh cửa tiếp theo

Ông Frederick quay lại, tay đã sạch. Ông cắp theo cỗ máy mang bốn số $1$, $4$, $0$ và $1$, đúng cỗ máy đã làm hỏng cuộc thi hôm trước. Nó không đối xứng. Chỉ có một đường thẳng mà mũi tên nằm trên đó giữ nguyên phương, mà một đường thì không thể vuông góc với ai. Theo mọi điều Alice học được trong chương này, cỗ máy ấy không có các trục vuông góc, và câu chuyện đáng lẽ kết thúc ở đây.

Vì tò mò, cô đặt vào máy một tấm đất tròn. Tấm đất chui ra thành hình bầu dục, vừa dài vừa mảnh. Cô xoay nó trên bàn và lấy thước đo. Nó cũng như mọi hình bầu dục khác, có một đường dài nhất và một đường ngắn nhất, và hai đường ấy vuông góc với nhau.

![Hình 4. Cỗ máy không đối xứng, thế mà hình tròn đi qua vẫn thành đường elip có hai trục vuông góc.](figs/06-vi.svg)

Vậy là vẫn có trục, nhưng trục của ai? Không mũi tên nào trên hai trục ấy còn giữ phương cũ. Trước đó, trong hình tròn, chúng hẳn là hai mũi tên khác. Ông Frederick viết lên mẩu giấy một địa chỉ: phòng hòa nhạc, hỏi cô Eleanor. Khi cỗ máy không đối xứng, các trục của nó là gì?
