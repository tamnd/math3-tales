---
title: Chia lâu đài thành những mảnh nhỏ
form: 2
quote: "Thưa ông, mười giờ ông đặt bốn mươi hai bao lông vũ, đến trưa chỉ còn ba mươi. Tòa tháp có được khỏe không ạ?"
by: "Người bán lông vũ, trong thư hồi âm"
---

Lâu đài đã qua chín đời chủ, và đời nào cũng thấy còn thiếu một căn phòng. Vì thế phòng nọ chồng lên phòng kia, có cầu thang dẫn thẳng vào tủ áo, và có một cái tháp nghiêng hẳn ra mặt hồ vì người xây tháp thích ngắm nước. Ông chủ thứ mười không cần thêm phòng. Ông chỉ ghét tiếng vang, và ông quyết định nhồi lông vũ cho đầy tháp.

Lông vũ bán theo bao, mỗi bao một mét khối. Bác đo đất đã đo ba cạnh bắt đầu từ chân tháp và ghi thành ba hàng:

$$A=\begin{pmatrix}2&0&1\\3&4&0\\1&2&5\end{pmatrix}$$

Với một mảnh ruộng thì bác thuộc lòng cách tính, chỉ cần $ad-bc$. Liệu có tìm được một định thức lớn khi ta chỉ biết tính những định thức nhỏ?

![Hình 1. Cái tháp nghiêng và ba cạnh của tháp.](figs/01-vi.svg)

## Ai ngồi ghế đầu tiên

Với ma trận này, công thức dài ở truyện 7.4 có sáu tích. Mỗi tích lấy một số ở mỗi hàng và mỗi cột, như khách chia nhau ghế ngồi. Cô bé Alice xếp sáu tích ấy thành nhóm, tùy theo hàng thứ nhất chọn số nào.

Giả sử hàng 1 lấy số ở cột 1, tức là số $2$. Thế là cột 1 đã có chủ. Hàng 2 và hàng 3 chỉ còn cột 2 và cột 3 để chọn. Có hai cách chọn, cho hai tích $2\times4\times5$ và $-2\times0\times2$. Đưa số $2$ chung ra ngoài thì còn $4\times5-0\times2$. Đó lại là một định thức, nhưng nhỏ hơn, chỉ có bốn số. Muốn thấy bốn số ấy, ta gạch bỏ hàng 1 và cột 1.

![Hình 2. Hàng thứ nhất có ba cách chọn. Gạch bỏ hàng và cột của số được chọn thì còn lại bốn số.](figs/02-vi.svg)

Bỏ hàng $i$ và cột $j$, rồi lấy định thức của phần còn lại, ta được **định thức con** $M_{ij}$. Với hàng thứ nhất ta cần ba định thức con:

$$M_{11}=4\times5-0\times2=20,\quad M_{12}=3\times5-0\times1=15,\quad M_{13}=3\times2-4\times1=2$$

Sau đó nhân mỗi định thức con với con số đã chọn ở hàng 1 rồi gộp ba kết quả lại. Ở giữa có một dấu trừ, lát nữa ta sẽ biết vì sao.

$$\det A=2\times20-0\times15+1\times2=42$$

Tháp cần $42$ bao lông vũ. Số $0$ thật được việc. Số ấy xóa luôn cả định thức con đi kèm, nên chẳng cần tính số $15$ làm gì.

Có thể nhìn tận mắt các phần này. Cạnh thứ nhất $(2,0,1)$ đi $2$ về phía đông và $1$ lên cao. Vậy ta tách tháp thành hai cái tháp có chung cạnh thứ hai và cạnh thứ ba. Một tháp có cạnh thứ nhất là $(2,0,0)$, tháp kia có $(0,0,1)$. Ở tháp đầu, ta đẩy hai cạnh còn lại theo hướng đông tây cho đến khi chúng không lệch về phía đông chút nào nữa. Khi đó mặt đáy là một mảnh nằm trong mặt phẳng bắc và cao, có hai cạnh $(4,0)$ và $(2,5)$, diện tích đúng bằng định thức con $20$. Nhân với $2$ mét theo hướng đông, ta được thể tích $40$. Tháp kia có thể tích $2$. Trong hình trông cũng to chẳng kém, nhưng tháp này mỏng như một cánh cửa.

![Hình 3. Tháp lớn bằng hai cái tháp đơn giản hơn gộp lại.](figs/03-vi.svg)

## Phía bên kia của tháp

Ông chủ ưng con số ấy, nhưng ông là người cẩn thận nên đòi tính lại một lần nữa từ phía khác. Oliver nhận việc này. Điều gì đúng với hàng thì cũng đúng với cột, vậy cậu đi dọc cột thứ nhất, qua các số $2$, $3$ và $1$. Số $2$ vẫn có định thức con $20$ như lúc nãy. Với số $3$, cậu gạch bỏ hàng 2 và cột 1. Với số $1$, cậu gạch bỏ hàng 3 và cột 1:

$$M_{21}=0\times5-1\times2=-2,\quad M_{31}=0\times0-1\times4=-4$$

Cậu nhân, cậu cộng tất cả lại, và được

$$2\times20+3\times(-2)+1\times(-4)=30$$

Từ bữa sáng đến giờ cái tháp đã mất mười hai mét khối. Ông chủ chạy ra hồ tìm.

::: {.verse}
**Tòa tháp bị co**

| Mười giờ, tháp chứa đủ
| Bốn mươi hai bao lông.
| Đúng trưa, đo lần nữa,
| Ba mươi bao là xong!
|
| "Hay là tháp gặp lạnh?"
| "Hay tại trời nắng to?"
| "Hay là già nên lún?"
| Ông chủ đi vòng đo.
|
| Alice nhìn tờ giấy,
| Chỉ ô đen hàng hai:
| "Tháp có co đâu ạ,
| Dấu trừ bị bỏ ngoài!"
:::

Cái tháp vẫn to như cũ. Chỗ sai nằm ở số $3$ của hàng 2. Lẽ ra số ấy phải mang dấu trừ:

$$2\times20-3\times(-2)+1\times(-4)=40+6-4=42$$

## Vì sao có một bàn cờ

Đổi chỗ hai hàng cạnh nhau, hoặc hai cột cạnh nhau, thì định thức đổi dấu. Chỗ đầu tiên của ma trận, ở hàng 1 cột 1, giữ nguyên dấu cộng. Nếu số được chọn nằm ở hàng $i$, cột $j$ thì ta đưa số ấy về chỗ đầu tiên. Hàng chứa số ấy đi lên, vượt qua $i-1$ hàng. Cột chứa số ấy đi sang trái, vượt qua $j-1$ cột. Các hàng, các cột còn lại vẫn theo thứ tự cũ, nên định thức con không hề hấn gì. Cả thảy đổi dấu $i+j-2$ lần, và dấu cuối cùng là $(-1)^{i+j}$.

Chẳng cần lần nào cũng đếm. Bước sang ô bên cạnh, sang phải hay xuống dưới, là thêm một lần đổi chỗ, nên dấu lại đổi. Vì vậy các dấu nằm trên ma trận như màu ô trên bàn cờ, ô góc đầu tiên mang dấu cộng. Ô trắng là cộng, ô đen là trừ.

![Hình 4. Dấu của từng chỗ. Cứ bước sang ô bên cạnh là dấu đổi.](figs/04-vi.svg)

Định thức con kèm theo dấu của chỗ đã chọn gọi là **phần bù đại số**:

$$C_{ij}=(-1)^{i+j}M_{ij}$$

Dấu này đi theo chỗ đứng, không đi theo con số đang nằm ở đó. Ở ô đen, một tích âm trở thành dương. Số hạng thứ hai của Oliver đúng vào trường hợp ấy, và vì thế cậu làm mất mười hai chứ không phải sáu.

![Hình 5. Tính theo cột thứ nhất: khi quên dấu của bàn cờ và khi nhớ đủ dấu.](figs/05-vi.svg)

Có phần bù đại số rồi thì đi theo hàng nào, cột nào cũng ra cùng một số. Hàng nào cũng có thể đưa lên đầu, còn cột thì làm được mọi điều hàng làm được. Ông chủ cho viết cả sáu cách lên tường.

| Đi theo | Ba số hạng | Tổng |
|---|---:|---:|
| hàng 1 | 40 + 0 + 2 | 42 |
| hàng 2 | 6 + 36 + 0 | 42 |
| hàng 3 | −4 + 6 + 40 | 42 |
| cột 1 | 40 + 6 − 4 | 42 |
| cột 2 | 0 + 36 + 6 | 42 |
| cột 3 | 2 + 0 + 40 | 42 |

Cách tháo một định thức ra như vậy gọi là **khai triển Laplace**.

## Tìm hàng nhiều số 0 nhất

Hàng nào, cột nào cũng cho một đáp số thì cứ chọn chỗ đỡ phải làm nhất. Hãy xem một ma trận cỡ 4, mỗi hàng bốn số. Không ai xây nổi cái tháp bốn chiều, nhưng cách tính thì vẫn thế:

$$\begin{pmatrix}2&0&1&0\\3&4&0&0\\1&2&5&0\\7&8&9&3\end{pmatrix}$$

Cột cuối chỉ có một số khác $0$. Số ấy nằm ở hàng 4, cột 4, trên một ô trắng. Vậy định thức bằng $3$ nhân với một định thức con, mà định thức con ấy chính là cái tháp lúc nãy: $3\times42=126$. Các số $7$, $8$, $9$ chẳng góp vào chút gì.

![Hình 6. Ba trong bốn định thức con bị nhân với 0. Cái còn lại là tòa tháp lúc nãy.](figs/06-vi.svg)

Hàng nào cũng ít số $0$ thì ta tự tạo thêm. Đẩy không làm đổi định thức, mà cột cũng đẩy được như hàng. Trong ma trận của cái tháp, lấy cột đầu trừ đi hai lần cột cuối. Cột đầu trở thành $2-2\times1=0$, $3-2\times0=3$ và $1-2\times5=-9$. Vậy hàng đầu bây giờ là $(0,0,1)$, và chỉ còn phải tính một định thức nhỏ có hai hàng $(3,4)$ và $(-9,2)$. Định thức nhỏ ấy bằng $3\times2-4\times(-9)=42$. Người tính giỏi làm cả hai việc: đẩy trước, gạch sau.

## Quá nhiều phòng

Oliver đã định vẽ một bản kế hoạch cho cỡ 20. Cậu nghĩ cứ mỗi bước bài toán lại nhỏ đi, thế thì việc phải ít dần. Nhưng mỗi bước cũng sinh thêm nhiều bài toán. Một định thức cỡ 4 có bốn định thức con cỡ 3. Mỗi cái lại có ba định thức con cỡ 2, thành mười hai cái, và dưới cùng là $24$ con số đứng riêng.

![Hình 7. Một định thức cỡ 4 tách thành 4 định thức cỡ 3, 12 định thức cỡ 2 và 24 con số.](figs/07-vi.svg)

Ở cỡ 20, bản kế hoạch ấy cần chừng $6\,600\,000\,000\,000\,000\,000$ phép tính, kể cả nhân lẫn cộng. Máy tính làm một tỷ phép tính mỗi giây cũng phải chạy hơn hai trăm năm. Ở truyện 7.3, nếu viết công thức dài ra từng tích một, máy ấy phải chạy hơn 1500 năm. Bản kế hoạch nhanh hơn vì các tích trong cùng một định thức con được tính chung. Phép khử chỉ cần khoảng năm nghìn phép tính để ra cùng con số ấy. Vậy chọn cách nào là tùy ma trận.

| Ma trận | Nên dùng | Vì sao |
|---|---|---|
| Cỡ 2 hoặc 3 | Khai triển | Chỉ có vài tích |
| Nhiều số 0 | Khai triển theo hàng hoặc cột nhiều số 0 nhất | Cả định thức con biến mất |
| Có chữ | Khai triển | Khử thì phải chia cho một chữ có thể bằng 0 |
| Lớn và đầy số | Phép khử | Số định thức con tăng nhanh như $n!$ |

Dòng nói về chữ sẽ quan trọng nhất ở phần sau cuốn sách. Một chữ cho phép ta hỏi về rất nhiều ma trận cùng một lúc. Với $t$ nào thì cái tháp này bẹp?

$$\det\begin{pmatrix}t&1&0\\1&t&1\\0&1&t\end{pmatrix}=t\,(t^2-1)-1\,(t-0)=t^3-2t$$

Tháp bẹp khi $t^3-2t=t\,(t^2-2)=0$. Một tích bằng $0$ thì phải có một thừa số bằng $0$. Vậy $t=0$ hoặc $t^2=2$, tức là $t=0$, $t=\sqrt2$ hoặc $t=-\sqrt2$. Ta không phải thử một con số nào.

## Con đường đã đi

![Hình 8. Từ một định thức lớn đến những định thức nhỏ.](figs/08-vi.svg)

Chiều tối, lông vũ được chở đến, đúng bốn mươi hai bao, và tiếng vang dọn xuống hầm rượu. Alice đã ghim một bàn cờ lên cửa tháp, kèm lời nhắn cho ông chủ thứ mười một:

::: {.verse}
**Cách chia một tòa lâu đài**

| Tìm nơi nhiều nhất số 0,
| Gặp con số khác, gạch chồng hai đường.
| Phần còn lại, cứ đo lường,
| Nhân vào số ấy, dấu nhường bàn cờ.
| Đen trừ, trắng cộng, đừng ngờ,
| Phần nào còn lớn, lại nhờ gạch thêm.
| Lâu đài tháo đến nửa đêm,
| Cất vào túi áo, nhẹ êm ra về.
:::

Đường về nhà đi qua hai cái cổng, cái nọ đứng sát sau cái kia. Mảnh đất nào qua cổng thứ nhất thì lúc ra rộng gấp sáu. Cổng thứ hai làm mọi mảnh đất rộng gấp đôi. Oliver đi qua cả hai, miệng đã lẩm nhẩm cộng. Cộng như thế có đúng không?

## Bí mật toán học

> **Định nghĩa.** Cho $A$ là ma trận $n\times n$ với $n\ge2$. Định thức con $M_{ij}$ là định thức của ma trận còn lại khi bỏ hàng $i$ và cột $j$ của $A$. Phần bù đại số là $C_{ij}=(-1)^{i+j}M_{ij}$.
>
> **Khai triển Laplace.** Với mỗi hàng $i$, $\det A=a_{i1}C_{i1}+a_{i2}C_{i2}+\dots+a_{in}C_{in}$. Với mỗi cột $j$, $\det A=a_{1j}C_{1j}+a_{2j}C_{2j}+\dots+a_{nj}C_{nj}$.
>
> **Số phép tính.** Với một ma trận đầy số và $n\ge3$, nếu khai triển mọi định thức con đến tận những con số cuối cùng thì cần hơn $n!$ phép nhân.

Số $a_{ij}$ nằm ở hàng $i$, cột $j$, và chỉ số đứng trước luôn là hàng. Dấu $(-1)^{i+j}$ là cộng nếu $i+j$ chẵn, là trừ nếu $i+j$ lẻ. Chẳng hạn $C_{23}$ mang dấu trừ vì $2+3=5$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Định thức con | Hai vạch gạch chéo nhau và phần còn lại | Đưa một định thức lớn về định thức nhỏ hơn |
| Phần bù đại số | Định thức con nằm trên đúng ô bàn cờ | Đưa mỗi định thức con vào với đúng dấu |
| Khai triển Laplace | Sáu cách viết trên tường, cách nào cũng ra 42 | Bắt đầu từ hàng nào, cột nào cũng được |
| Hàng nhiều số 0 | Cột có ba số 0 nằm trên số 3 | Đỡ phải tính cả định thức con |
| Tạo số 0 trước | Đẩy một cái rồi bút chì mới gạch | Kết hợp phép khử với khai triển |
| Số phép tính | Cái cây có 24 chiếc lá | Chỉ dùng cho ma trận nhỏ, nhiều số 0 hoặc có chữ |

## Thử nghĩ xem

1. Một ma trận có các hàng $(1,2,3)$, $(4,5,6)$ và $(7,8,10)$. Hãy tìm định thức con $M_{23}$ và phần bù đại số $C_{23}$.
2. Một ma trận có các hàng $(5,0,0)$, $(1,2,3)$ và $(4,0,1)$. Hãy chọn một hàng thuận tiện rồi tính định thức.
3. Hàng 1 của một ma trận là $(0,0,7)$. Oliver nói định thức bằng $7$ nhân với một định thức con. Alice đòi biết cỡ của ma trận rồi mới chọn dấu. Có cần hỏi thế không?

::: {.answers}
**Lời giải.** 1. Gạch bỏ hàng 2 và cột 3. Phần còn lại có các hàng $(1,2)$ và $(7,8)$, nên $M_{23}=1\times8-2\times7=-6$. Chỗ ấy là ô đen, nên $C_{23}=6$. 2. Hàng thứ nhất có hai số $0$. Định thức bằng $5\times(2\times1-3\times0)=10$. 3. Không cần hỏi. Hàng có ba số nên ma trận cỡ 3. Số $7$ nằm ở hàng 1, cột 3, trên ô trắng, nên mang dấu cộng: $\det A=7M_{13}$.
:::

## Ghi chú lịch sử

**Hai nơi cùng bắt đầu.** Nhà toán học Nhật Bản Seki Takakazu là người đầu tiên nghiên cứu định thức, vào năm 1683. Ông không đặt tên cho định thức, chỉ giảng bằng những ví dụ từ cỡ 2 đến cỡ 5. Mười năm sau, ở một nơi rất xa, Leibniz viết về định thức trong một bức thư gửi l'Hôpital. Ông tự tìm ra, không dựa vào Seki. Seki dùng định thức để khử một ẩn trong các phương trình. Ông không nghĩ đến thể tích hay lông vũ, nhưng ông cũng phải tìm xem tích nào mang dấu cộng, tích nào mang dấu trừ, và đó là câu hỏi của bàn cờ.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Takakazu Seki" và "Matrices and determinants", MacTutor.*

**Một Alice khác.** Charles Dodgson dạy toán ở Oxford. Với bút danh Lewis Carroll, ông viết một cuốn sách về cô bé tên là Alice. Cuốn sách ra mắt năm 1865. Một năm sau, ông công bố một cách mới để tính định thức, gọi là phép cô đặc. Cách này chỉ dùng những định thức cỡ 2 lấy từ các số đứng cạnh nhau, rồi chia cho các số ở giữa. Với cái tháp của chúng ta, bốn định thức nhỏ là $8$, $-4$, $2$ và $20$. Khi đó $8\times20-(-4)\times2=168$, chia cho số $4$ ở chính giữa thì được $42$. Nếu số ở giữa bằng $0$ thì cách này tắc.

*Nguồn: E. W. Weisstein, "Condensation", MathWorld. C. L. Dodgson, "An Elementary Treatise on Determinants", 1867.*
