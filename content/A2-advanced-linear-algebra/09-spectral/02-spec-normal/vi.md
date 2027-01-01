---
title: Xuôi rồi ngược, ngược rồi xuôi
form: 2
quote: "Ai cho mượn gì tôi cũng đem trả đủ. Còn món đồ về đến nhà có nguyên hình dạng hay không thì xin hỏi luật sư."
by: "Cỗ máy bạn, trích đơn xin việc"
---

Trong xưởng tiện chỉ có khúc bánh mì của bác thợ là từng được đi dạo. Nó nằm trên mặt bàn, nơi ai đó đã kẻ phấn thành từng ô vuông rộng một gang tay, bên cạnh có hai cái phôi bắt vít xuống gỗ. Thứ gì nằm ở ô $(x,y)$ đều bị cỗ máy thứ nhất chuyển đến $(x+y,\,y)$. Nó làm việc ấy bằng một cánh tay thép nhỏ, chẳng cần ai nhờ.

$$A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$$

"Còn cái thứ hai là bạn của nó," bác thợ tiện nói. "Phôi giống hệt, chỉ có tấm biển là đặt nằm nghiêng."

## Máy bạn không phải máy hoàn tác

Chương 8 cho mỗi cỗ máy một **máy bạn**. Trên tấm biển, hàng đổi thành cột, và nếu có số phức thì $i$ đổi thành $-i$. Máy bạn của $A$ viết là $A^{*}$, trong sách gọi là toán tử liên hợp. Nó chỉ có một nhiệm vụ: $\langle A^{*}\mathbf u,\mathbf v\rangle=\langle\mathbf u,A\mathbf v\rangle$ với mọi cú đẩy. Nghĩa là muốn đo câu trả lời của máy, ta có thể đo ngay cú đẩy, miễn là trước đó đã cho đồng hồ đo đi qua máy bạn. Với mặt bàn này thì

$$A^{*}=\begin{pmatrix}1&0\\1&1\end{pmatrix}$$

và $(x,y)$ đi đến $(x,\,x+y)$.

Oliver biết ngay máy bạn dùng để làm gì. Một cái mang bánh đi, cái kia mang bánh về. Bác thợ tiện đặt bánh ở ô $(1,0)$ và đạp bàn đạp. Cỗ máy thứ nhất vươn tay ra, ngẫm nghĩ một lát, rồi đặt bánh xuống đúng ô $(1,0)$, vì $1+0$ bằng $1$ còn số kia bằng $0$. Đến lượt máy bạn. Chẳng có gì để mang về, nhưng nó vẫn cứ mang, mang đến ô $(1,1)$. Ở đó con mèo Euclid đang ngồi, và chuyến đi dạo của khúc bánh kết thúc.

![Hình 1. Bánh nằm ở ô (1, 0). Cỗ máy để nguyên nó tại chỗ, còn máy bạn chuyển nó đến ô (1, 1).](figs/01-vi.svg)

Thứ đưa được mọi cú đẩy trở về chỗ cũ là máy nghịch đảo, và đó là chuyện khác. Với mặt bàn này, máy nghịch đảo phải đưa $(x,y)$ đến $(x-y,\,y)$. Cỗ máy nào có máy bạn đồng thời là máy nghịch đảo thì gọi là toán tử unita, và Chương 8 đã cho thấy đó là những máy giữ nguyên mọi độ dài. Còn cái máy trên bàn đây thì không cẩn thận với bánh mì đến thế.

![Hình 2. Cỗ máy xô một hình vuông sang phải. Máy bạn đẩy chính hình vuông ấy lên trên.](figs/02-vi.svg)

## Hai thứ tự

Bác thợ tiện có khúc bánh mới, và lần này bác đạp ngược. Máy bạn đi trước, cỗ máy đi sau. Từ $(1,0)$ khúc bánh sang $(1,1)$, rồi từ đó sang $(2,1)$. Vậy là thứ tự có ảnh hưởng.

![Hình 3. Cùng một chỗ xuất phát, hai thứ tự dẫn đến hai nơi.](figs/03-vi.svg)

Alice cầm phấn nhân hai tấm biển, mỗi thứ tự một lần. (Máy nào làm trước thì đứng bên phải.)

$$A^{*}A=\begin{pmatrix}1&1\\1&2\end{pmatrix},\qquad AA^{*}=\begin{pmatrix}2&1\\1&1\end{pmatrix}.$$

Với phép quay góc vuông $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ thì cô viết ít hơn. Máy bạn quay ngược lại một góc vuông, nên theo thứ tự nào ta cũng về đúng chỗ ban đầu.

"Thế là có hai loại phôi," Alice nói. "Loại không cần biết ai đi trước, và loại có để ý."

Giáo sư Abel nãy giờ vẫn ngắm cây ê ke trên đinh. Ông bảo loại thứ nhất gọi là **toán tử chuẩn tắc**, tiếng Anh là *normal*. Oliver thấy thế thì xúc phạm loại kia quá. Nhưng ở đây từ ấy không có nghĩa là "bình thường". Nó bắt nguồn từ *norma*, tiếng Latin gọi chính cái đồ nghề đang treo trên đinh, và góc vuông liên quan gì ở đây thì truyện sau sẽ kể.

## Ba cú gõ

Bác thợ tiện không thích nhân các tấm biển. Bác gõ cùng một cú vào cỗ máy và vào máy bạn, rồi so xem hai câu trả lời dài ngắn ra sao. Định lý Pythagoras cho ta bình phương độ dài, và chừng ấy là đủ.

| Cú đẩy | Máy $A$, bình phương độ dài | Máy bạn $A^{*}$, bình phương độ dài |
|---|---|---|
| (1, 0) | (1, 0), được 1 | (1, 1), được 2 |
| (0, 1) | (1, 1), được 2 | (0, 1), được 1 |
| (1, 1) | (2, 1), được 5 | (1, 2), được 5 |

Trong ba cú gõ ấy có một cú suýt lừa được bác, là cú cuối. Nhưng chỉ riêng cú đầu cũng đủ biết máy này không chuẩn tắc. Độ dài thì dính dáng gì đến thứ tự? Bình phương độ dài của câu trả lời là $\langle A\mathbf v,A\mathbf v\rangle$. Chuyển chữ $A$ bên trái sang bên kia, nó thành máy bạn, và ta được $\langle\mathbf v,A^{*}A\mathbf v\rangle$. Cũng như thế, câu trả lời của máy bạn có bình phương độ dài là $\langle\mathbf v,AA^{*}\mathbf v\rangle$. Vậy nếu hai thứ tự cho cùng một tấm biển thì hai độ dài bằng nhau ở mọi cú đẩy.

![Hình 4. Cho cỗ máy và máy bạn mọi cú đẩy dài 1. Khoảng cách từ tâm là độ dài của câu trả lời. Hai đường cong chỉ gặp nhau ở bốn hướng.](figs/04-vi.svg)

Chiều ngược lại có đúng không? Giả sử mọi độ dài đều khớp. Hãy nhìn hiệu của hai tấm biển. Với mặt bàn, hiệu ấy là

$$S=A^{*}A-AA^{*}=\begin{pmatrix}-1&0\\0&1\end{pmatrix}.$$

Nói chung, với số thực, nó là một tấm biển có $a$ và $d$ trên đường chéo chính và cùng một số $b$ ở hai góc còn lại, vì mỗi tích kia đều là bạn của chính mình. Gõ $(1,0)$ thì hiệu của hai bình phương độ dài là $a$. Gõ $(0,1)$ thì được $d$. Gõ $(1,1)$ thì được $a+d+2b$. Nếu cả ba hiệu đều bằng $0$ thì $a$ bằng $0$, $d$ bằng $0$, và $b$ cũng thế. Tấm biển hiệu chẳng còn gì, nghĩa là hai thứ tự cho cùng kết quả.

Vậy với hai mặt số và một tấm biển thực, ba cú gõ là quyết định xong. Có nhiều mặt số hơn thì gõ riêng từng mặt số, rồi gõ cùng lúc từng cặp mặt số, vì mỗi số ở ngoài đường chéo của $S$ thuộc về một cặp. (Nếu tấm biển có số phức thì mỗi cặp cần thêm một cú nữa, chẳng hạn $(1,i)$.) Ba mươi năm nay bác thợ tiện vẫn gõ đúng như thế. Bác mừng khi biết làm vậy là được phép.

::: {.verse}
**Mỗi bên một gõ**

| Máy này, máy bạn kề bên,
| Cùng trao một cú, đặt lên thước dài.
| So xem đôi số có sai,
| Lệch nhau một cú thì ai cũng ngừng.
| Mặt này, mặt nọ gõ từng,
| Rồi hai mặt một, xin đừng bỏ qua.
| Cú nào cũng khớp cả ba
| Thì ai đi trước cũng là như nhau.
:::

## Ai được đánh dấu?

Bác thợ tiện muốn đánh dấu những phôi nào qua được. Đó là những phôi nào? Alice gom ba loại đã biết từ Chương 8, và Oliver hài lòng với danh sách.

| Loại | Quy tắc | Ví dụ | Vì sao thứ tự không ảnh hưởng |
|---|---|---|---|
| tự liên hợp | $A^{*}=A$ | $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ | thứ tự nào cũng là $A$ nhân $A$ |
| phản liên hợp | $A^{*}=-A$ | $\begin{pmatrix}0&-2\\2&0\end{pmatrix}$ | thứ tự nào cũng là $-A$ nhân $A$ |
| unita | $A^{*}A=I$ | $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | thứ tự nào cũng về chỗ cũ |

Bác thợ tiện liền lấy trên giá xuống một phôi có tấm biển $B=\begin{pmatrix}1&-1\\1&1\end{pmatrix}$. Nó chẳng thuộc loại nào trong ba loại. Máy bạn của nó khác nó, cũng khác máy đối của nó, còn cú đẩy $(1,0)$ thì bị nó kéo dài thành $(1,1)$. Thế mà ba cú gõ cho bình phương độ dài $2$ và $2$, $2$ và $2$, $4$ và $4$. Cỗ máy này kéo mọi mũi tên dài gấp $\sqrt2$ lần và quay đi nửa góc vuông, còn máy bạn kéo dài cũng bằng ấy và quay ngược lại. Vậy nó chuẩn tắc, và danh sách ba loại chưa phải là đủ.

![Hình 5. Máy chuẩn tắc B và máy bạn. Hai câu trả lời cho (1, 0) dài bằng nhau và lệch hai góc bằng nhau về hai phía.](figs/05-vi.svg)

Alice muốn biết: đường thẳng nào được cỗ máy như thế giữ lại thì máy bạn có giữ không? Trong các cú đẩy thực, $B$ chẳng giữ phương nào, nên cô thử $(1,-i)$ như với phép quay góc vuông:

$$\begin{gathered}B\,(1,-i)=(1+i,\ 1-i)=(1+i)\cdot(1,-i),\\ B^{*}(1,-i)=(1-i,\ -1-i)=(1-i)\cdot(1,-i).\end{gathered}$$

Đường thẳng vẫn là đường ấy, còn con số là số phức liên hợp. Không phải may mắn. Nếu $B$ chuẩn tắc thì $B-\lambda$ cũng chuẩn tắc với mọi số $\lambda$, vì phần do $\lambda$ thêm vào giống nhau ở cả hai thứ tự, và máy bạn của nó là $B^{*}-\overline\lambda$. Khi $B$ nhân một cú đẩy với $\lambda$ thì $B-\lambda$ cho câu trả lời dài $0$. Vậy câu trả lời của máy bạn cũng dài $0$, nghĩa là $B^{*}$ nhân cú đẩy ấy với $\overline\lambda$. Mặt bàn thì không làm được thế: nó giữ lại đường của $(1,0)$, nhưng máy bạn đã mang khúc bánh khỏi đó mất rồi.

Lúc này trong tay Oliver có hai phôi chuẩn tắc, phép đổi chỗ $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ và phép quay góc vuông sang phải $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$. Cậu bắt vít chúng cạnh nhau để hai câu trả lời cộng vào nhau. Tổng là $\begin{pmatrix}0&2\\0&0\end{pmatrix}$. Gõ $(1,0)$ thì nó im lặng hoàn toàn, còn máy bạn trả lời $(0,2)$. Hai máy đáng được đánh dấu ghép lại thành một máy không đáng.

## Góc trong cùng của cái giá

Ở góc trong cùng của giá là **Số Tám**. Đó là cỗ máy dưới đáy Xưởng Tối, có tám mặt số, và không ai vẽ nổi việc nó làm. Nhưng tấm biển của nó tách thành bốn khối, khối nào lo việc khối nấy, nên ta gõ được riêng từng khối.

![Hình 6. Tấm biển của Số Tám. Các ô trống là số 0. Bốn khối không dính dáng gì đến nhau.](figs/06-vi.svg)

| Mặt số | Khối làm gì | Gõ | Bình phương độ dài, máy và máy bạn | Chuẩn tắc? |
|---|---|---|---|---|
| 1, 2, 3 | cầu thang: 3 xuống 2, 2 xuống 1, 1 thì mất | mặt 1 | 0 và 1 | không |
| 4 | có gì mất nấy | mặt 4 | 0 và 0 | có |
| 5, 6 | quay góc vuông | 5; 6; cả hai | 1, 1; 1, 1; 1, 1 | có |
| 7, 8 | tấm biển 0 −1 trên 1 −1 | 7; 8; cả hai | 1, 1; 2, 2; **1, 5** | không |

Hãy nhìn dòng cuối. Gõ riêng mặt số 7 thì khớp, gõ riêng mặt số 8 cũng khớp, chỉ khi gõ cả hai mới lộ ra chỗ sai. Người lười đã đánh dấu rồi về nhà. Cú gõ $(1,1)$ cho $(-1,0)$ ở bên này và $(1,-2)$ ở bên kia.

Vậy cả cỗ Số Tám không chuẩn tắc, và chỉ một cú gõ không khớp là đủ biết. Muốn kết luận ngược lại thì phải gõ hết $8$ mặt số riêng lẻ và $28$ cặp, mà cú nào cũng phải khớp.

![Hình 7. Bình phương độ dài khi gõ mặt số 7, mặt số 8 và cả hai. Hai cú đầu không thấy khác nhau.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Ba cú gõ quyết định được gì.](figs/08-vi.svg)

Bác thợ tiện cầm phấn vẽ một góc vuông nhỏ lên mỗi phôi qua được. Chẳng có mấy cái. Rồi bác làm một việc đã nhiều năm không làm: kẹp một cái lên máy, đặt cốc trà của mình lên băng máy tiện và bật điện.

Ba cú gõ mới chỉ cho thấy hai độ dài luôn bằng nhau. Vì sao một cỗ máy như thế phải có bộ gá toàn góc vuông, và vì sao những cỗ máy khác lại không có?

## Bí mật toán học

> **Toán tử chuẩn tắc:** toán tử $T$ trên một không gian tích vô hướng hữu hạn chiều là chuẩn tắc nếu $T^{*}T=TT^{*}$.
>
> **Phép thử độ dài:** $T$ chuẩn tắc khi và chỉ khi $\|T\mathbf v\|=\|T^{*}\mathbf v\|$ với mọi vector $\mathbf v$.
>
> **Đường thẳng được giữ lại:** nếu $T$ chuẩn tắc và $T\mathbf v=\lambda\mathbf v$ thì $T^{*}\mathbf v=\overline\lambda\,\mathbf v$.
>
> **Các loại:** toán tử tự liên hợp, phản liên hợp ($T^{*}=-T$) và unita đều chuẩn tắc, và còn những toán tử chuẩn tắc khác nữa.
>
> **Hai phần:** $T=X+iY$ với các toán tử tự liên hợp $X=\tfrac12(T+T^{*})$ và $Y=\tfrac1{2i}(T-T^{*})$, và $T$ chuẩn tắc khi và chỉ khi $XY=YX$.
>
> **Coi chừng:** tổng và tích của hai toán tử chuẩn tắc chưa chắc đã chuẩn tắc.

Cách đọc các ký hiệu: $T^{*}$ là toán tử liên hợp, trong truyện là máy bạn. Theo một cơ sở trực chuẩn, ma trận của nó là ma trận của $T$ đổi hàng thành cột và thay mỗi số bằng số phức liên hợp. Hai cặp gạch $\|\ \|$ là độ dài của vector, còn $\overline\lambda$ là số phức liên hợp của $\lambda$. Ba khẳng định đầu đúng trên cả trường số thực lẫn trường số phức. Khẳng định thứ năm cần đến $i$ nên chỉ dành cho không gian phức.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Máy bạn | Khúc bánh dừng ở chỗ con mèo | Đo ở cú đẩy thay vì đo ở câu trả lời |
| Chuẩn tắc | Xuôi rồi ngược hay ngược rồi xuôi cũng về một chỗ | Nhận ra những phôi hợp với ê ke |
| Phép thử độ dài | Một cú gõ vào hai cỗ máy | Thử mà không phải nhân các tấm biển |
| Từng cặp mặt số | 7 khớp, 8 khớp, cả hai thì không | Đừng dừng lại quá sớm |
| Số phức liên hợp | Vẫn đường ấy, quay về phía kia | Biết luôn đường thẳng mà máy bạn giữ lại |

## Thử nghĩ xem

1. $\begin{pmatrix}1&i\\i&1\end{pmatrix}$ có chuẩn tắc không? Nó có thuộc một trong ba loại không?
2. Một tấm biển thực có hai hàng $1\ 2$ và $c\ 1$. Với những số $c$ nào thì nó chuẩn tắc?
3. Một cỗ máy chuẩn tắc đưa một cú đẩy nào đó về **vector 0**. Máy bạn làm gì với cú đẩy ấy? Cầu thang của Số Tám thì sao?

::: {.answers}
**Lời giải.** 1. Máy bạn là $\begin{pmatrix}1&-i\\-i&1\end{pmatrix}$, và cả hai thứ tự đều cho $\begin{pmatrix}2&0\\0&2\end{pmatrix}$. Vậy nó chuẩn tắc. Nó không tự liên hợp, không phản liên hợp, và cũng không unita vì nó kéo dài $(1,0)$. 2. Cú đẩy $(1,0)$ cho bình phương độ dài $1+c^2$ và $1+4$, nên $c$ phải là $2$ hoặc $-2$. Khi ấy cú đẩy $(0,1)$ cũng khớp. Cú đẩy $(1,1)$ cho $9+(1+c)^2$ và $(1+c)^2+9$, lúc nào cũng bằng nhau. Vậy cả hai số đều được. 3. Máy bạn cũng đưa cú đẩy ấy về **vector 0**, vì hai câu trả lời dài bằng nhau. Cầu thang thì đưa cú đẩy ở mặt số 1 về **vector 0**, còn máy bạn của nó đưa cú đẩy ấy đến mặt số 2. Vậy cầu thang không chuẩn tắc.
:::

## Ghi chú lịch sử

**Một từ lấy từ hòm đồ nghề.** Trong cuốn từ điển tiếng Anh ở Mỹ của Noah Webster, in năm 1828, tính từ *normal* có ghi chú về nguồn gốc: tiếng Latin, nghĩa là cây ê ke, cái quy tắc. Nghĩa thứ nhất trong mục từ là "theo ê ke; vuông góc; tạo thành góc vuông". Nghĩa thứ hai là "theo một quy tắc hay nguyên lý". Nghĩa thứ ba nói về việc dạy những điều vỡ lòng, như các trường sư phạm ở Pháp. Còn nghĩa "bình thường" mà Oliver nghĩ tới thì không có trong mục từ ấy. Trong toán học, nghĩa cổ nhất vẫn sống: đường thẳng vuông góc với một đường cong đến nay vẫn gọi là pháp tuyến, tiếng Anh là *normal*.

*Nguồn: Noah Webster, "An American Dictionary of the English Language", 1828, mục từ "normal", bản trực tuyến webstersdictionary1828.com.*
