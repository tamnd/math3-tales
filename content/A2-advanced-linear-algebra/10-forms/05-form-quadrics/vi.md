---
title: Cái bát hay cái yên
form: 2
quote: "Tôi có lạc đâu. Tôi nằm nghỉ đấy chứ."
by: "Một viên bi, nói vọng ra từ gầm tủ áo"
---

Giáo sư Abel uống trà xong, quay về và khép cửa lại sau lưng. Thế là hỏng cả một thí nghiệm bốn mươi phút.

Thí nghiệm ấy nằm trên nền nhà. Nói cho đúng thì nó nằm đó đến lúc cửa khép. Đó là viên bi mà người thợ ca đêm để lại, cùng với một cái nền liền khối có độ cao tại $(x;\ y)$ là

$$f(x,y)=x^4-2x^2+y^2.$$

"Có ba chỗ viên bi đứng yên được. Nhưng nó có chịu đứng không?" mẩu giấy viết như vậy. Alice và Oliver đã tìm ra ba chỗ: $(-1;\ 0)$, $(0;\ 0)$ và $(1;\ 0)$. Ở chỗ nào viên bi cũng nằm im phăng phắc. Rồi ở tận đằng xa có tiếng cửa khép, viên bi nằm giữa liền lăn đi, mỗi lúc một nhanh, rồi nằm lại ở $(1;\ 0)$ cứ như đó là nhà nó từ xưa đến nay. Hai người đặt nó về giữa ba lần. Cả ba lần, chỉ cần có người ho hay ngồi xuống ghế là nó đi mất. Còn ở $(1;\ 0)$ thì giậm chân bình bịch nó cũng chỉ lắc lư một chút.

![Hình 1. Cái nền x⁴ − 2x² + y² và ba chỗ đứng yên. Viên bi được vẽ ở cả ba chỗ. Nằm ở hai bên thì nó ở lại, nằm ở giữa thì nó chỉ chờ một tiếng ho.](figs/01-vi.svg)

"Chắc chỗ giữa bị nghiêng," Oliver nói. Nhưng đặt thước thủy vào thì chẳng thấy nghiêng về phía nào, y như hai chỗ kia. Vậy chỗ giữa thiếu cái gì?

## Đi đúng một bước nhỏ

Công thức có lũy thừa bậc bốn, mà bà thợ lát nền chỉ quen với bình phương. Alice bèn xin ít hơn. Cô không cần biết cả cái nền, chỉ cần biết những gì nằm trong vòng một bước nhỏ quanh $(1;\ 0)$. Đặt $x=1+h$ rồi mở ngoặc:

$$f(1+h,y)=-1+4h^2+4h^3+h^4+y^2.$$

Hãy để ý xem thiếu cái gì. Có một con số, có bình phương, có lũy thừa cao hơn, nhưng không có số hạng nào chỉ chứa một mình $h$. Số hạng ấy chính là độ dốc, và chỗ nào có dốc thì viên bi không ở lại. Chẳng hạn tại $x=\frac12$, cũng tính như thế sẽ được $-\frac7{16}-\frac32h$ và các số hạng tiếp theo: nền dốc xuống về bên phải, viên bi đi ngay. Tại một $x$ bất kỳ, lũy thừa $(x+h)^4$ góp số hạng $4x^3h$, còn $-2(x+h)^2$ góp $-4xh$. Vậy độ dốc là $4x^3-4x$, tức là $4x(x-1)(x+1)$, nó chỉ bằng $0$ tại $0$, $1$ và $-1$. Theo hướng $y$ thì độ dốc là $2y$. Vì vậy có đúng ba chỗ đứng yên. Sách gọi những chỗ như thế là **điểm dừng**.

Bây giờ bỏ hết các lũy thừa cao hơn bình phương. Còn lại $-1+4h^2+y^2$, tức là một độ cao và một dạng toàn phương. Bỏ như vậy thì sai bao nhiêu?

| Bước h | Độ cao thật tại (1 + h; 0) | Độ cao −1 + 4h² | Sai số |
|---|---:|---:|---:|
| 1 | 8 | 3 | 5 |
| 1/2 | 0,5625 | 0 | 0,5625 |
| 1/10 | −0,9559 | −0,96 | 0,0041 |
| 1/100 | −0,99959599 | −0,9996 | 0,00000401 |

Bước một bước dài bằng 1 thì công thức ngắn chẳng dùng được vào việc gì. Nhưng từ $\frac1{10}$ xuống $\frac1{100}$, dạng $4h^2$ nhỏ đi một trăm lần, còn sai số nhỏ đi khoảng một nghìn lần. Càng nhìn gần càng khó thấy sai số.

![Hình 2. Mặt cắt của cái nền dọc theo trục x. Nét đứt là hai công thức ngắn, −1 + 4h² ở gần 1 và −2h² ở gần 0. Gần viên bi, chúng nằm sát mặt nền.](figs/02-vi.svg)

Vậy ở gần một chỗ đứng yên, cái nền trơn nào cũng gồm một độ cao, một dạng toàn phương và chút vụn thừa. Mà các dạng toàn phương trong mặt phẳng thì đã có sẵn ngăn tủ sáu loại.

## Chỉ cần hai cái dấu

Tại $(1;\ 0)$ dạng ấy là $4h^2+y^2$, có hai dấu cộng. Ký số của nó, tức là số dấu cộng, số dấu trừ và số các số $0$ đã đếm ở chuyện trước, là $(2;\ 0;\ 0)$. Đi phía nào cũng lên dốc. Chút vụn thừa kia có làm hỏng việc được không? Khi $|h|\le\frac1{10}$ thì $4h^3$ nhiều nhất chỉ bằng một phần mười của $4h^2$, nên $4h^2$ luôn thắng. Chỗ này là **cái bát**, sách gọi là điểm **cực tiểu địa phương chặt**: mọi chỗ khác ở gần đều cao hơn. Chỗ $(-1;\ 0)$ cũng thế.

Còn ở giữa thì công thức vốn đã ngắn sẵn: $-2x^2+y^2+x^4$. Dạng $-2x^2+y^2$ có một dấu trừ và một dấu cộng. Đẩy viên bi theo hướng $y$ thì nó quay về. Đẩy theo hướng $x$ thì nó đi luôn. Kể cả khi đẩy theo hướng $y$, chỉ cần lệch một chút xíu về phía $x$ là nó cũng đi. Đây là **điểm yên ngựa**. Đi về phía đầu ngựa hay đuôi ngựa thì lên, đi theo hai chân người cưỡi thì xuống. Nếu có hai dấu trừ thì đó là **ngọn đồi**, tức điểm cực đại địa phương chặt, đẩy phía nào viên bi cũng bỏ đi.

Ai biết đạo hàm thì khỏi phải mở ngoặc. Lấy đạo hàm hai lần theo $x$ thì được $12x^2-4$, hai lần theo $y$ thì được $2$. Lấy theo $x$ rồi theo $y$ thì được $0$, vì không số hạng nào có cả hai chữ. Các số ấy xếp thành một tấm biển đối xứng $H$, gọi là **ma trận Hesse**:

$$H=\begin{pmatrix}12x^2-4&0\\0&2\end{pmatrix}.$$

Tại $(\pm1;\ 0)$ đường chéo là $8$ và $2$, còn ở giữa là $-4$ và $2$. Mỗi số gấp đôi số ta vừa có, nên với một bước $\mathbf h$ thì dạng toàn phương là $\frac12\mathbf h^{\mathsf T}H\mathbf h$. Muốn biết một chỗ đứng yên thuộc loại nào, cứ đếm dấu của $H$ bằng một trong ba cách ở chuyện trước.

::: {.verse}
**Lời khai của viên bi**

| Nằm trong lòng bát ngủ say,
| Ai xô, tôi cũng lăn ngay về nhà.
| Trên yên nằm nghỉ hôm qua,
| Cửa ai vừa khép, thế là tôi đi.
|
| Nằm yên đâu đã chắc gì,
| Thử xô một cái tức thì biết ngay.
| Bốn bề dốc ngược: nằm đây.
| Một bề dốc xuống: chia tay lên đường.
:::

## Đẩy hai lần chưa đủ

Oliver bắt đầu tự mình đi thử các nền khác. "Tớ đẩy một cái theo $x$, một cái theo $y$. Hai lần đều lên dốc, vậy là cái bát," cậu gọi sang từ gian bên cạnh. Cậu còn ghi cả độ cao: $x^2+3xy+y^2$. Lúc ấy viên bi đã nằm dưới gầm tủ áo.

Dọc theo hai trục thì độ cao tăng như $x^2$ và như $y^2$, điều đó đúng. Nhưng tại $(1;\ -1)$ nó bằng $1-3+1=-1$. Số hạng chéo nằm ngủ trên hai trục, và ở giữa hai trục nó mở ra một lối đi xuống. Ghép thành bình phương thì cái nền này là $(x+\frac32y)^2-\frac54y^2$, một cộng, một trừ. Yên ngựa.

Ma trận Hesse cho thấy điều đó ngay. Đạo hàm theo $x$ là $2x+3y$. Lấy tiếp theo $x$ thì được $2$, còn lấy tiếp theo $y$ thì được $3$:

$$H=\begin{pmatrix}2&3\\3&2\end{pmatrix},\qquad\det H=4-9=-5.$$

Định thức âm, nên có một dấu cộng và một dấu trừ. Hai cú đẩy của Oliver mới chỉ thử hai số $2$ trên đường chéo.

![Hình 3. Cái nền x² + 3xy + y² nhìn từ trên xuống. Dọc hai trục thì lên dốc. Ở phần trắng, nền thấp hơn chỗ giữa.](figs/03-vi.svg)

Còn nếu có một số $0$ thì sao? Khi ấy theo một hướng nào đó dạng toàn phương không nói gì cả, và chút vụn thừa sẽ quyết định. Hai cái nền $x^4+y^2$ và $-x^4+y^2$ ở giữa có cùng một dạng $y^2$, một dấu cộng và một số $0$. Trên cái thứ nhất viên bi ở lại. Trên cái thứ hai nó bỏ đi dọc theo $x$, lúc đầu rất chậm, nhưng vẫn đi. Vậy khi có số $0$ mà không có đủ hai dấu khác nhau thì phải nhìn kỹ hơn.

![Hình 4. Bên trái là x⁴ + y², bên phải là −x⁴ + y². Ở giữa cả hai đều có dạng y², nhưng chỉ một cái giữ được viên bi. Đường đậm chạy dọc theo x.](figs/04-vi.svg)

| Dạng ở gần chỗ đứng yên | Chỗ ấy là |
|---|---|
| chỉ có dấu cộng | cái bát, cực tiểu địa phương chặt |
| chỉ có dấu trừ | ngọn đồi, cực đại địa phương chặt |
| có cả cộng lẫn trừ, có thể thêm số 0 | yên ngựa |
| có số 0 và không có đủ hai dấu khác nhau | chưa kết luận được |

Bảng này đúng với bao nhiêu hướng cũng được, và các nhà hóa học dùng nó cho hàng chục hướng một lúc. Mỗi cách sắp đặt các nguyên tử cho phân tử một năng lượng. Những hình dạng bền của phân tử là các đáy bát của năng lượng ấy. Muốn đổi từ hình này sang hình kia, phân tử phải leo ra khỏi bát, và thường thì lối đi đỡ tốn nhất vượt qua một cái yên ngựa có đúng một dấu trừ. Thường thì ở cùng một nhiệt độ, yên ngựa càng cao hơn đáy bát thì phản ứng càng chậm. Cái nền của ta là một ví dụ nhỏ: hai cái bát ở độ cao $-1$, giữa chúng là một con đèo ở độ cao $0$.

## Mép nước

Bà thợ lát nền thì có cách riêng. Bà cho nước dâng từ từ trên nền rồi ngắm mép nước. Mọi điểm trên mép nước đều cao bằng nhau, và ở gần một chỗ đứng yên, mép nước để lộ các dấu. Trong bát có một vũng nước, mép của nó gần như là elip. Ở chỗ yên ngựa, nước lấn vào từ hai phía, và mép nước gần như là hai nhánh của một đường hypebol.

![Hình 5. Mép nước trên cái nền x⁴ − 2x² + y² ở bảy độ cao. Quanh hai chỗ ngoài cùng, nó gần như là elip, gần chỗ giữa thì gần như là hypebol. Ở độ cao 0, mép nước tự cắt mình.](figs/05-vi.svg)

Với một dạng toàn phương $Q$ thì mép nước đúng là những đường ấy, và ký số phân loại chúng. Chẳng hạn có hai dấu cộng thì với những cây thước thích hợp, mép nước ở độ cao $1$ là đường tròn $a^2+b^2=1$. Đổi sang thước khác chỉ làm nó giãn ra hay xiên đi, mà đường tròn bị kéo giãn là elip. Trong không gian có mười ký số, bảng dưới đây chỉ nêu hai.

| Số dấu cộng và dấu trừ | Q = 1 | Q = 0 | Q = -1 |
|---|---|---|---|
| 2 và 0 | elip | một điểm | không có gì |
| 1 và 1 | hypebol | hai đường thẳng cắt nhau | hypebol |
| 1 và 0 | hai đường thẳng song song | một đường thẳng | không có gì |
| 3 và 0, trong không gian | mặt elipxoit | một điểm | không có gì |
| 2 và 1, trong không gian | hypeboloit một tầng | mặt nón | hypeboloit hai tầng |

![Hình 6. Các mặt x² + y² − z² = 1, 0 và −1. Một dạng, ba độ cao.](figs/06-vi.svg)

Cái nền $x^2+4xy+y^2-2x-4y$ có chỗ đứng yên ở $(1;\ 0)$. Đặt $x=1+h$ thì nó là $h^2+4hy+y^2-1$: vẫn cái yên ngựa cũ, chỉ dời đi một bước. Chỗ này là **tâm** của mọi mép nước. Cái nền $x^2-y$ thì ở đâu cũng dốc, nên mép nước của nó không có tâm: đó là những đường parabol.

## Con đường đã đi

![Hình 7. Từ viên bi không chịu nằm yên đến các dấu, từ các dấu đến mép nước.](figs/07-vi.svg)

Giáo sư hứa từ nay khép cửa nhẹ tay hơn. Viên bi được tặng một tấm thảm nhỏ đặt ở $(1;\ 0)$ và từ đó chưa nhúc nhích lần nào.

Trong gian nhà sau cánh cửa ấy có một máy đo bị ai đó dán giấy báo hỏng. Đứng lên bằng cả hai chân rồi đẩy hai chân như nhau, đẩy phía nào kim cũng chỉ $0$. Không bát, không yên ngựa, không cộng, không trừ: một cái máy như thế còn đo được gì nữa đây?

## Bí mật toán học

> **Dấu hiệu đạo hàm cấp hai:** cho $f:\mathbb R^n\to\mathbb R$ có các đạo hàm cấp hai liên tục, và giả sử mọi đạo hàm cấp một tại $\mathbf a$ đều bằng $0$. Gọi $H$ là ma trận đối xứng gồm các đạo hàm cấp hai tại $\mathbf a$. Khi đó
>
> $$f(\mathbf a+\mathbf h)=f(\mathbf a)+\tfrac12\mathbf h^{\mathsf T}H\mathbf h+r(\mathbf h),$$
>
> trong đó $r(\mathbf h)/\lVert\mathbf h\rVert^2\to0$ khi $\mathbf h\to\mathbf 0$. Nếu ký số của $H$ chỉ có dấu cộng thì $\mathbf a$ là điểm cực tiểu địa phương chặt. Nếu chỉ có dấu trừ thì $\mathbf a$ là điểm cực đại địa phương chặt. Nếu có ít nhất một dấu cộng và một dấu trừ thì $\mathbf a$ là điểm yên ngựa. Trong các trường hợp còn lại, dấu hiệu này không cho kết luận.
>
> **Đường và mặt bậc hai:** nếu $\mathbf x^{\mathsf T}A\mathbf x+2\mathbf b^{\mathsf T}\mathbf x+c=0$ có tâm, tức là có $\mathbf x_0$ thỏa mãn $A\mathbf x_0=-\mathbf b$, thì dời gốc về $\mathbf x_0$ sẽ làm mất các số hạng bậc nhất. Với những cây thước thích hợp, hình dạng chỉ còn phụ thuộc vào ký số của $A$ và dấu của con số còn lại.

Công thức đầu mượn từ giải tích, ở đó nó mang tên định lý Taylor. Phần sau chính là câu chuyện của ta: nếu trị riêng nhỏ nhất của $H$ là số dương thì dạng toàn phương ít nhất cũng bằng số ấy nhân với $\frac12\lVert\mathbf h\rVert^2$, còn ở gần $\mathbf a$ chút vụn thừa $r$ nhỏ hơn thế.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chỗ đứng yên | Không có số hạng nào chỉ chứa $h$ | Tìm những chỗ đáng xét |
| Độ cao, dạng toàn phương, vụn thừa | Sai số nhỏ đi nhanh hơn dạng toàn phương | Thay cái nền khó bằng cái nền dễ |
| Đếm dấu của $H$ | Cái bát, ngọn đồi, yên ngựa | Phân biệt cực tiểu, cực đại và đèo |
| Có số $0$ | $x^4+y^2$ bên cạnh $-x^4+y^2$ | Biết lúc nào dấu hiệu không trả lời |
| Mép nước | Nước dâng | Nhìn ký số mà biết đường cong, mặt cong |

## Thử nghĩ xem

1. Tìm hai chỗ đứng yên của $x^3-3x+y^2$. Mỗi chỗ thuộc loại nào?
2. $3x^2+2xy+3y^2=1$ là đường gì? Hãy đếm dấu trước.
3. $x^2-y^2-z^2=1$ là mặt gì? Hãy đổi hết các dấu để đưa về một hàng trong bảng.

::: {.answers}
**Lời giải.** 1. Độ dốc theo $x$ là $3x^2-3$, bằng $0$ tại $1$ và $-1$, còn $y$ phải bằng $0$. Gần $(1;\ 0)$ cái nền là $-2+3h^2+y^2$ và chút vụn thừa $h^3$, vậy đó là cái bát. Gần $(-1;\ 0)$ nó là $2-3h^2+y^2$ và chút vụn thừa $h^3$, vậy đó là yên ngựa. 2. Tấm biển là $\begin{pmatrix}3&1\\1&3\end{pmatrix}$, các trị riêng là $4$ và $2$. Hai dấu cộng, độ cao $1$: đường elip. 3. Đổi hết các dấu thì được $y^2+z^2-x^2=-1$. Hai cộng, một trừ, độ cao $-1$: hypeboloit hai tầng, mỗi phía của trục $x$ có một mảnh.
:::

## Ghi chú lịch sử

**Cái tên mà chính người đặt không ưng.** Otto Hesse, người Königsberg, nghiên cứu các đường cong, và vào những năm 1840 ông đưa vào đó một định thức làm từ các đạo hàm cấp hai. Nhà toán học Anh Sylvester là người gọi nó là "Hessian". Nhưng ông vừa đặt tên vừa than: người ta gọi thế, ông viết, chứ đúng ra phải gọi là "định thức Boole thứ nhất", theo tên George Boole. Chẳng ai làm theo lời ông.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Ludwig Otto Hesse", MacTutor. J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", MacTutor.*

**Một đề tài cho cả đời.** Trong Thế chiến thứ nhất, Marston Morse phục vụ ở đội cứu thương của quân đội Mỹ và được tặng huân chương. Năm 1925 ông công bố một bài báo về mối liên hệ giữa các điểm dừng của một hàm $n$ biến. Bài báo hỏi rằng trên cùng một cái nền, số cái bát, số yên ngựa và số ngọn đồi có ràng buộc gì với nhau. Từ đó sinh ra lý thuyết ngày nay mang tên ông, lý thuyết Morse. Ông viết khoảng 180 bài báo và tám cuốn sách, và suốt đời theo đuổi một đề tài ấy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Harold Calvin Marston Morse", MacTutor.*
