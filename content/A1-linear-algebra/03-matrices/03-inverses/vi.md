---
title: Hươu cao cổ và nhím
form: 2
quote: "Nhận ép hươu cao cổ lấy ngay. Muốn lấy lại hươu thì xin đừng mang đến."
by: "Biển treo trên máy ép"
---

Cậu bé Oliver tìm ra cái cần gạt là nhờ đi tìm miếng bánh mì kẹp. Cần gạt nằm ở lưng cỗ máy, chỗ trước nay không ai ngó tới, bên dưới gắn mấy chữ nhỏ bằng đồng: TRỞ LẠI. Miếng bánh cũng ở đó.

Cậu kéo cần. Cỗ máy ho khục một tiếng, rồi băng chuyền chạy ngược. Bây giờ hình đi vào từ khay và chui ra ở khe. Cô bé Alice lấy ngôi nhà cỗ máy vừa làm ra, một ngôi nhà bề thế, cao ngất, đặt lên khay. Từ trong khe hiện ra ngôi nhà nhỏ ban sáng, góc nào về đúng chỗ góc ấy.

![Hình 1. Một cỗ máy có cần gạt. Chạy tới thì ngôi nhà lớn lên, gạt TRỞ LẠI thì ngôi nhà lấy lại hình cũ.](figs/01-vi.svg)

Thế là Oliver đi dọc cả dãy, gạt thử từng cái cần, vui được đúng mười lăm phút. Rồi cậu tới chỗ máy ép. Máy ép là cỗ máy có các số 1, 0, 0, 0. Máy nhớ mỗi điểm lệch sang phải bao nhiêu, còn điểm ấy cao bao nhiêu thì quên sạch. Sáng nay hai bạn đã cho một con hươu cao cổ vào đó. Hươu đi ra thành một cái vạch nằm trên mặt đất, và Oliver thương nó lắm. Cậu đặt cái vạch lên khay rồi lần tay ra sau tìm cần gạt.

Không có cần gạt nào. Đến cái lỗ để lắp cần cũng không.

Vì sao có cỗ máy quay lại được, có cỗ thì không? Và nếu quay lại được thì bốn ô cửa sổ của cỗ máy đi về ghi những số nào?

## Đường về cũng là một cỗ máy

Cái cần gạt làm đúng việc của một ma trận. Cỗ máy xóa đi việc $A$ đã làm gọi là **ma trận nghịch đảo** của $A$, viết là $A^{-1}$. Với những cỗ máy đã quen mặt, Alice và Oliver tìm được nghịch đảo mà chẳng cần đến bút chì.

| Cỗ máy | Việc máy làm | Muốn trở lại thì | Nghịch đảo |
|---|---|---|---|
| $\begin{pmatrix}2&0\\0&3\end{pmatrix}$ | Rộng gấp đôi, cao gấp ba | Thu còn nửa chiều rộng, một phần ba chiều cao | $\begin{pmatrix}\frac12&0\\0&\frac13\end{pmatrix}$ |
| $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | Quay một phần tư vòng ngược chiều kim đồng hồ | Quay một phần tư vòng theo chiều kim đồng hồ | $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ |
| $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ | Xiêu sang phải | Kéo ngược về bên trái | $\begin{pmatrix}1&-1\\0&1\end{pmatrix}$ |
| $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ | Lật qua đường chéo của ô vuông | Lật thêm lần nữa | $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ |

Đi tới rồi đi về thì coi như chưa đi đâu cả. Cỗ máy không làm gì là ma trận đơn vị $I$, có số 1 trên đường chéo chính và số 0 ở mọi chỗ khác. Vậy nghịch đảo phải thỏa mãn

$$A^{-1}A=I\qquad\text{và}\qquad AA^{-1}=I$$

Đẳng thức thứ nhất nói rằng việc đã làm thì xóa được. Đẳng thức thứ hai nói rằng lùi về trước rồi mới đi tới cũng được. Số $-1$ nhỏ xíu kia chỉ là ký hiệu của "đường về". Với ma trận thì chẳng có phép "một chia cho" như với số thường.

Hàng đầu của bảng khiến Oliver nảy ra một ý. Ở đó số 2 thành $\frac12$, số 3 thành $\frac13$. Thế là cậu sang cỗ máy bên cạnh, hàng trên có 2 và 1, hàng dưới có 1 và 1, lấy 1 chia cho từng số rồi đặt vào các ô $\frac12$, 1, 1 và 1. Ngôi nhà không trở về hình cũ mà thành một mảnh dài ngoẵng, thò một góc ra ngoài khay.

Chia từng số như thế chỉ đúng khi mỗi hướng có con số riêng, con số ấy khác 0, và không hướng nào lẫn vào hướng nào. Trong cỗ máy của Oliver, hai hướng đã trộn vào nhau. Cách đúng là hỏi xem các cột của ma trận nghịch đảo là gì. Cột thứ nhất là nơi $A^{-1}$ đưa $(1,0)$ tới. Vậy đó chính là mũi tên mà $A$ đưa *về* $(1,0)$.

Tính một chút là tìm ra mũi tên ấy. Cỗ máy $A$ lấy $x$ phần cột thứ nhất $(2,1)$ và $y$ phần cột thứ hai $(1,1)$. Các số ở hàng dưới cộng lại phải được 0, tức là $x+y=0$, nên $y$ bằng $-x$. Các số ở hàng trên cộng lại phải được 1, tức là $2x+y=1$. Thay $y=-x$ vào, ta có $2x-x=1$, vậy $x$ bằng 1. Mũi tên cần tìm là $(1,-1)$. Với cột thứ hai, ta cần mũi tên đi về $(0,1)$. Lúc này $2x+y=0$, nên $y=-2x$, và $x+y=1$ trở thành $-x=1$. Mũi tên là $(-1,2)$. Thử lại:

$$\begin{pmatrix}2&1\\1&1\end{pmatrix}\begin{pmatrix}1\\-1\end{pmatrix}=\begin{pmatrix}1\\0\end{pmatrix}\qquad\begin{pmatrix}2&1\\1&1\end{pmatrix}\begin{pmatrix}-1\\2\end{pmatrix}=\begin{pmatrix}0\\1\end{pmatrix}$$

Vậy cỗ máy đi về ghi 1 và $-1$ ở hàng trên, $-1$ và 2 ở hàng dưới.

![Hình 2. Hai mũi tên được cỗ máy đưa về hai mũi tên ngắn. Đó là hai cột của ma trận nghịch đảo.](figs/02-vi.svg)

## Nỗi khổ của hươu cao cổ

Giờ đến chuyện máy ép. Oliver đã có kế hoạch: máy chưa có cần gạt thì phải có người lắp vào, chỉ cần ốc tốt và kiên nhẫn. Alice không nói gì. Cô vẽ một con nhím, rộng đúng bằng con hươu, rồi cho nhím qua máy ép.

![Hình 3. Hươu cao cổ và nhím qua máy ép. Hai cái vạch giống hệt nhau.](figs/03-vi.svg)

::: {.verse}
**Cái vạch trên khay**

| Hươu cúi đầu vào máy,
| Nhím lon ton theo sau.
| Ra khay hai cái vạch
| Dài ngắn y như nhau.
|
| Vạch nằm trên khay gọi:
| "Cho tôi về lại đi!"
| Máy ép buồn thiu đáp:
| "Nhưng về làm con gì?"
:::

Trên khay có hai cái vạch, mà thật ra chỉ là một. Cỗ máy đi ngược sẽ nhận cái vạch này và phải trả ra con hươu, vì hươu đã đi vào. Rồi cũng cái vạch ấy, máy lại phải trả ra con nhím. Nhưng đưa vào một thứ thì máy chỉ trả ra một thứ. Vậy không thể có cỗ máy như thế, ốc tốt đến mấy cũng đành chịu.

Chuyện thiếu cần gạt chỉ có vậy: **nếu hai thứ khác nhau đi vào mà cùng một thứ đi ra, thì không có đường về.** Ma trận có nghịch đảo gọi là **khả nghịch**. Ma trận vuông không có nghịch đảo gọi là **suy biến**.

Máy ép có tới ba số 0, thoạt nhìn đã thấy đáng ngờ. Nhưng có những cỗ máy ép trông rất hiền lành. Hãy xem cỗ này:

$$\begin{pmatrix}1&2\\2&4\end{pmatrix}\begin{pmatrix}2\\-1\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}$$

Không ô cửa nào ghi số 0. Vậy mà mũi tên $(2,-1)$ rơi đúng vào gốc tọa độ, còn mũi tên $(0,0)$ thì xưa nay vẫn ở đó. Hai thứ đi vào, một thứ đi ra. Lý do nằm ở các cột: $(2,4)$ gấp đôi $(1,2)$, nên hai mũi tên ngắn cùng rơi lên một đường thẳng, và cả tờ giấy bị ép lên đường thẳng ấy.

## Chỉ cần xem một con số

Giá mà biết trước được, khỏi phải nhờ đến cả sở thú. Hãy lấy một cỗ máy có hàng trên là $a$, $b$, hàng dưới là $c$, $d$, rồi xem một ô vuông nhỏ qua máy sẽ ra sao. Ô vuông trở thành khung cửa nghiêng, và diện tích khung cửa ấy là $ad-bc$. (Nếu cỗ máy lật mặt tờ giấy thì con số này mang dấu trừ.) Với cỗ máy của Oliver, hàng trên 2 và 1, hàng dưới 1 và 1, ta được $2\cdot1-1\cdot1=1$. Với cỗ máy ép trông hiền lành, ta được $1\cdot4-2\cdot2=0$. Vì sao hai tích ấy lại cho ra diện tích thì đến buổi thực hành cuối chương, bạn lấy giấy và kéo cắt thử sẽ thấy.

![Hình 4. Một ô vuông, vẽ bằng nét đứt, và hình nhận được sau khi qua mỗi cỗ máy. Khung cửa thứ nhất có diện tích 1. Khung thứ hai bị ép thành một đoạn thẳng, diện tích 0.](figs/04-vi.svg)

Diện tích bằng 0 nghĩa là khung cửa đã bẹp thành một đoạn thẳng hoặc một điểm. Khi ấy nhiều điểm của ô vuông dồn về cùng một chỗ, và không còn đường về. Diện tích khác 0 thì có công thức:

$$\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac1{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$$

Nói bằng lời: hai số trên đường chéo chính đổi chỗ cho nhau, hai số còn lại đổi dấu, rồi chia tất cả cho diện tích. Bạn không cần tin ngay. Cứ nhân $\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$ với $\begin{pmatrix}a&b\\c&d\end{pmatrix}$, bạn sẽ được $ad-bc$ hai lần trên đường chéo chính và số 0 ở hai chỗ kia. Chia xong thì đường chéo chính thành toàn số 1. Với cỗ máy của Oliver, diện tích là 1, nên chỉ việc đổi chỗ 2 với 1 và đổi dấu hai số 1 còn lại: hàng trên 1 và $-1$, hàng dưới $-1$ và 2, đúng những con số mà hai mũi tên đã cho. Đến đây cũng rõ vì sao diện tích phải khác 0: không ai chia được cho 0.

## Hai hóa đơn của ông Edmund

Đường về còn giúp được việc ở cửa hàng. Ông Edmund bước vào, tay cầm hai tờ hóa đơn, mặt rầu rĩ. Nhãn giá trên các hộp hàng đã rơi mất cả. Ông chỉ còn biết hai người khách đã trả bao nhiêu.

| | Hộp trà | Hộp bánh quy | Đồng xu |
|---|---:|---:|---:|
| Hóa đơn thứ nhất | 2 | 1 | 11 |
| Hóa đơn thứ hai | 1 | 1 | 7 |

Hai tờ hóa đơn là một cỗ máy biến giá thành số tiền phải trả. Bảng giá $\mathbf x$ đi vào, $\mathbf b=(11,7)$ đi ra: $A\mathbf x=\mathbf b$. Muốn biết cái gì đã đi vào, ta kéo cần gạt:

$$\mathbf x=A^{-1}\mathbf b=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}\begin{pmatrix}11\\7\end{pmatrix}=\begin{pmatrix}4\\3\end{pmatrix}$$

![Hình 5. Chạy tới, cỗ máy đổi giá thành số tiền phải trả. Chạy ngược, cỗ máy tìm lại giá.](figs/05-vi.svg)

Trà giá 4 đồng xu, bánh quy giá 3. Không còn đáp số nào khác, vì cỗ máy đã có đường về thì chẳng bao giờ đưa hai thứ khác nhau tới cùng một chỗ. Tuần sau khách trả những số tiền khác thì cần gạt vẫn thế, chỉ có $\mathbf b$ là mới. Nhưng nếu hóa đơn thứ hai ghi 4 hộp trà và 2 hộp bánh quy, ông Edmund sẽ chẳng biết thêm được gì so với tờ thứ nhất. Ma trận khi ấy suy biến.

## Giấy gói và cái nơ

Oliver còn giữ cây nến béo ở truyện trước, cây nến mà ai cũng tưởng là phô mai. Người ta đã quay cây nến trước rồi mới kéo giãn. Cậu muốn xóa cả hai việc, và bắt đầu từ phép quay, vì phép quay làm trước.

Chẳng ai mở quà kiểu ấy. Lúc gói, giấy trước nơ sau, nên lúc mở phải tháo nơ trước. Ở đây cũng vậy, ta phải xóa phép kéo giãn trước rồi mới xóa phép quay:

$$(SR)^{-1}=R^{-1}S^{-1}$$

![Hình 6. Việc làm sau cùng được xóa trước tiên. Miếng phô mai trở lại thành cây nến.](figs/06-vi.svg)

Có thể kiểm tra ngay trên băng chuyền. Trong $R^{-1}S^{-1}SR$, hai cỗ máy đứng giữa là $S^{-1}$ và $S$ hợp lại thành ra không làm gì. Lúc đó $R^{-1}$ và $R$ đứng cạnh nhau, và cũng thành ra không làm gì. Cây nến trở về, nằm ngang trên tấm bìa vuông, trông không có vẻ gì là vừa trải qua gian khổ.

Phép cộng không có quy tắc như thế. Muốn cộng hai cỗ máy, ta cộng từng cặp số ở cùng một ô cửa. Cỗ máy $I$ có nghịch đảo. Cỗ máy $-I$, có $-1$ ở hai ô mà $I$ ghi số 1, quay hình đi nửa vòng và cũng có nghịch đảo. Nhưng $1+(-1)=0$, nên tổng của hai cỗ máy có toàn số 0, mà cỗ máy toàn số 0 thì quên hết mọi thứ.

## Một công đôi việc

Bảng lớn hơn cũng có công thức, nhưng công thức dài đến mức ít ai dùng để tính. Có một cách ngắn hơn, dựa vào những phép biến đổi hàng ở Chương 2, tức là những bước làm hệ phương trình đổi khác mà nghiệm vẫn giữ nguyên: đổi chỗ hai hàng, nhân một hàng với một số khác 0, hoặc lấy một hàng trừ đi bội của hàng khác. Viết $I$ bên cạnh ma trận. Biến đổi các hàng cho đến khi nửa bên trái thành $I$, bước nào cũng làm trên cả hàng dài. Khi đó nửa bên phải là ma trận nghịch đảo.

![Hình 7. Hai bước trên một bảng đôi. Nửa trái thành I, nửa phải thành ma trận nghịch đảo.](figs/07-vi.svg)

Đây không phải mẹo. Hai cột bên phải là $(1,0)$ và $(0,1)$. Ta đang tìm hai mũi tên mà cỗ máy đưa về đó, nghĩa là có hai hệ phương trình với vế trái giống nhau, và ta giải cả hai cùng lúc. Nếu nửa trái hiện ra một hàng toàn số 0 thì dừng lại: đó là máy ép, không có nghịch đảo.

## Những cỗ máy không vuông

Bảng cân và giá của ông Edmund nhận vào ba số là trà, đường, bột, và trả ra hai số là khối lượng và giá tiền. Mười một hộp trà với năm bao bột nặng 36 ki-lô-gam và giá 54 đồng xu. Mười tám túi đường cũng y như vậy. Chỉ có khối lượng và giá tiền thì không ai lần ra được đơn hàng. Hai thứ khác nhau đi vào, một thứ đi ra, giống như chuyện con hươu.

![Hình 8. Hai đơn hàng khác nhau, cùng khối lượng, cùng giá tiền. Cỗ máy này không có cần gạt.](figs/08-vi.svg)

Ma trận nào có số cột nhiều hơn số hàng cũng gặp cảnh này. Thử hỏi những $\mathbf x$ nào được đưa về $\mathbf 0$. Ta có một hệ với số ẩn nhiều hơn số phương trình, mà ở Chương 2 ta đã thấy hệ như vậy luôn có ẩn tự do. Vậy ngoài $\mathbf x=\mathbf 0$ còn có một mũi tên khác cũng về $\mathbf 0$, tức là hai thứ đi vào mà kết quả như nhau.

Khi số hàng nhiều hơn số cột thì có thể không mất gì. Hãy lấy cỗ máy có ba hàng $(1,0)$, $(0,1)$ và $(0,0)$. Máy đưa $(3,2)$ tới $(3,2,0)$, nghĩa là trải hình vẽ xuống sàn một căn phòng. Cỗ máy thứ hai bỏ số thứ ba đi, và hình vẽ nào cũng trở về như cũ. Nhưng thử làm ngược lại với ngọn đèn treo ở $(3,2,5)$. Cỗ máy thứ hai cho ra $(3,2)$, rồi cỗ máy thứ nhất cho ra $(3,2,0)$. Ngọn đèn nằm dưới sàn. Vậy việc của cỗ máy này chỉ xóa được từ một phía. Muốn có nghịch đảo đúng cả hai phía, ma trận phải vuông.

## Con đường đã đi

![Hình 9. Từ cái cần gạt đến đường về cho bảng cỡ nào cũng được.](figs/09-vi.svg)

Cỗ máy có cần gạt là cỗ máy không quên điều gì. Oliver dán cái vạch từ máy ép vào vở, rồi ghi bên cạnh cho công bằng: "Hươu cao cổ, hoặc nhím."

::: {.verse}
**Giấy gói và cái nơ**

| Gói quà: giấy trước, nơ sau.
| Mở quà, cậu bóc giấy đầu tiên ra.
| Nơ ghì chặt lấy không tha,
| Cậu giằng một cái, chén trà vỡ tan.
| Cậu ngồi cậu nghĩ miên man:
| Buộc sau thì gỡ, rõ ràng, trước tiên.
| Nơ ra rồi giấy mới yên,
| Lần sau cái chén còn nguyên mà dùng.
:::

Hôm ấy Oliver gạt nhiều cần quá, đến nỗi một cái rời ra nằm gọn trong tay cậu. Alice ghé mắt nhìn vào lỗ. Bên trong là bánh răng, sau bánh răng lại là bánh răng. Phải chăng cỗ máy lớn được ghép từ những cỗ máy nhỏ, và nhỏ nhất thì nhỏ đến đâu? Chuyện này đành phải hỏi một người thợ khóa.

## Bí mật toán học

> Ma trận vuông $A$ gọi là **khả nghịch** nếu có ma trận $A^{-1}$ sao cho $A^{-1}A=I$ và $AA^{-1}=I$. Có nhiều nhất một ma trận như thế. Nếu không có, $A$ gọi là **suy biến**.
>
> **Khi nào không có đường về:** nếu $A\mathbf x=A\mathbf y$ với hai vector khác nhau $\mathbf x$ và $\mathbf y$ thì $A$ suy biến.
>
> **Hai hàng, hai cột:** $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ khả nghịch khi và chỉ khi $ad-bc\ne0$, và khi đó $A^{-1}=\dfrac1{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$.
>
> **Phương trình:** nếu $A$ khả nghịch thì $A\mathbf x=\mathbf b$ có đúng một nghiệm, $\mathbf x=A^{-1}\mathbf b$.
>
> **Tích:** nếu $A$ và $B$ khả nghịch thì $(AB)^{-1}=B^{-1}A^{-1}$.
>
> **Hai bảng:** nếu các phép biến đổi hàng đưa $[A\mid I]$ về $[I\mid B]$ thì $B=A^{-1}$.

Dấu $\ne$ nghĩa là "khác". Trong $[A\mid I]$, vạch đứng chỉ để ngăn hai nửa của một bảng dài. "Khi và chỉ khi" nói hai điều cùng lúc: $ad-bc\ne0$ thì có nghịch đảo, $ad-bc=0$ thì không. Có nhiều nhất một nghịch đảo, vì nếu $B$ và $C$ đều xóa được việc của $A$ thì $B=B(AC)=(BA)C=C$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $A^{-1}$ | Cần gạt mang chữ TRỞ LẠI | Xóa một phép biến đổi |
| Khả nghịch | Mỗi hình vẽ cho một kết quả riêng | Biết rằng không mất gì |
| Suy biến | Hươu và nhím hóa thành một cái vạch | Thôi không tìm đường về nữa |
| $ad-bc$ | Diện tích khung cửa nghiêng | Kiểm tra ma trận $2\times2$ trong một dòng |
| $\mathbf x=A^{-1}\mathbf b$ | Từ hai hóa đơn về hai giá | Giải phương trình với nhiều vế phải |
| $(AB)^{-1}=B^{-1}A^{-1}$ | Tháo nơ trước, bóc giấy sau | Xóa nhiều bước liên tiếp |
| $[A\mid I]$ | Một bảng có hai nửa | Tìm nghịch đảo của bảng cỡ nào cũng được |

## Thử nghĩ xem

1. Tìm nghịch đảo của $\begin{pmatrix}3&1\\5&2\end{pmatrix}$ và thử lại bằng một phép nhân.
2. Trong hai ma trận $\begin{pmatrix}1&3\\2&6\end{pmatrix}$ và $\begin{pmatrix}1&3\\2&7\end{pmatrix}$, ma trận nào là máy ép trông hiền lành?
3. Một người bạn gửi cho bạn thư mật. Bạn ấy đổi chữ cái thành từng cặp số, rồi nhân mỗi cặp với một ma trận mà cả hai cùng biết. Ma trận ấy phải thỏa mãn điều gì, và nhận được thư thì bạn làm thế nào?

::: {.answers}
**Đáp án.** 1. Ở đây $ad-bc=3\cdot2-1\cdot5=1$, nên nghịch đảo là $\begin{pmatrix}2&-1\\-5&3\end{pmatrix}$. Lấy hàng nhân cột thì được $I$. 2. Ma trận thứ nhất, vì $1\cdot6-3\cdot2=0$. Ở đó cột thứ hai gấp ba cột thứ nhất. Ma trận thứ hai có $1\cdot7-3\cdot2=1$ nên khả nghịch. 3. Ma trận phải khả nghịch. Nếu ma trận suy biến thì hai cặp số khác nhau có thể biến thành cùng một cặp, và bạn không biết người viết muốn nói cặp nào. Nhận được thư, bạn nhân từng cặp với ma trận nghịch đảo.
:::

## Ghi chú lịch sử

**Điều mà tấm phim X quang bỏ quên.** Tấm phim X quang thông thường là một cỗ máy ép. Cả cơ thể đi vào, một tấm hình phẳng đi ra, chiều sâu mất hẳn. Năm 1979, Allan Cormack và Godfrey Hounsfield nhận giải Nobel y học nhờ phương pháp chụp cắt lớp có máy tính trợ giúp. Theo phương pháp này, tia X đi xuyên cơ thể theo nhiều hướng. Mỗi lần đo cho một phương trình, và máy tính giải một hệ rất nhiều phương trình với chừng ấy ẩn số. Đáp số là hình ảnh của lát cắt, ghép từ những ô vuông nhỏ. Một tấm phim chụp từ một phía thì không thể cho ra hình ấy.

*Nguồn: Hội đồng Nobel tại Học viện Karolinska, thông cáo báo chí về giải Nobel Sinh lý học và Y học năm 1979, ngày 11 tháng 10 năm 1979.*
