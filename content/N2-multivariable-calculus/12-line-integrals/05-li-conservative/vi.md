---
title: Ngọn gió chẳng có đồi nào
form: 2
quote: "Người ta hẹn tôi đến hôm thứ Ba. Chỉ không ai nói được tôi phải cao bao nhiêu."
by: "Một quả đồi chưa bao giờ được giao"
---

Giáo sư Abel vừa đặt làm một quả đồi.

Từ sau chuyện hai người khuân vác, ông cho rằng nhà ai cũng nên có một quả. Ông bảo có độ cao rồi thì khỏi phải tính tích phân, mà bác đọc chong chóng lại có cả xấp giấy ghi gió không kèm độ cao nào. Thế là Alice và Oliver được phát hai cái xẻng và khoảng ruộng sau bếp. Một bước chân trên ruộng thay cho một trăm mét trên sườn núi, còn chiếc cọc ở giữa thay cho cây cột.

Hai bạn làm theo một quy tắc đơn giản. Ở chân cọc độ cao là 0. Muốn biết độ cao ở một chỗ khác thì đi từ cọc đến đó, cộng gió dọc đường, rồi đắp đất cao đúng chừng ấy gang tay. Hai bạn cùng làm một chỗ, nhưng mỗi người đi một đường riêng, để còn kiểm tra lẫn nhau.

Đến trưa, Alice đã ba lần đắp cùng một đống đất, và cả ba lần Oliver đều xúc đi.

Có phải ngọn gió nào cũng đắp được thành đồi không?

## Một chỗ mà hai độ cao

Buổi sáng bắt đầu rất suôn sẻ. Trang đầu ghi ngọn gió $(y;\ x)$, và chỗ cần đắp là $(2;\ 1)$, cách cọc hai bước về đông, một bước về bắc.

Oliver đi thẳng tới đó, $\mathbf r(t)=(2t;\ t)$ với $t$ từ 0 đến 1. Vận tốc của cậu là $(2;\ 1)$, gió là $(t;\ 2t)$, tích vô hướng là $2t+2t=4t$, và tổng bằng 2. Alice đi đường gấp khúc. Lúc đi về đông, gió thổi ngang nên cô được 0. Lúc đi về bắc thì $x=2$, gió đẩy về bắc luôn là 2, và một bước cho cô 2. Cả hai cùng nói: cao hai gang.

Trang thứ hai ghi ngọn gió tròn $(-y;\ x)$. Oliver lại đi thẳng. Gió trên đường của cậu là $(-t;\ 2t)$, tích vô hướng là $-2t+2t=0$. Suốt dọc đường gió chỉ thổi ngang, nên cậu muốn chỗ ấy bằng phẳng. Còn Alice đi về đông được 0, đi về bắc được 2, y như lần trước. Cô muốn đắp cao hai gang.

| Gió | Oliver, đi thẳng | Alice, về đông rồi về bắc | Đống đất ở $(2;\ 1)$ |
|---|---:|---:|---|
| $(y;\ x)$ | 2 | 2 | hai gang |
| $(-y;\ x)$ | 0 | 2 | đắp lên rồi lại xúc đi |

![Hình 1. Hai đường đến chỗ (2; 1), gió vẽ bằng một phần ba độ dài thật. Mỗi mũi tên gió bắt đầu ở dấu chấm của nó, riêng trên chặng thứ hai của Alice thì gió được vẽ sang bên cạnh. Bên trái, hai đường đòi cùng một độ cao. Bên phải thì không.](figs/01-vi.svg)

Oliver ngờ sổ của Alice có chỗ sai, Alice thì ngờ sổ của Oliver. Hai bạn soát lại từng dòng, và cả hai đều đúng. Vậy lỗi ở quả đồi. Một chỗ chỉ có thể có một độ cao, mà ngọn gió này đòi hai. Gió tròn không có quả đồi nào cả.

Ở trang đầu, hai đường cho cùng một số, nhưng chỉ vậy thì chưa chứng tỏ được mấy, vì còn bao nhiêu đường khác nữa. May là quả đồi này viết ra được ngay: $xy$. Độ dốc về đông là $y$, độ dốc về bắc là $x$, đúng bằng ngọn gió. Theo mục 12.4 thì đường nào cũng cho cùng một số.

::: {.verse}
**Hai cái xẻng**

| Cô thì đắp đất cho cao,
| Cậu thì xúc sạch, chỗ nào cũng ngang.
| Sổ hai bên đúng rõ ràng,
| Mà đồi một chỗ lại mang hai tầng.
:::

## Ba cách nói cùng một điều

Ngọn gió $F$ có một quả đồi $f$, tức là $\nabla f=F$, gọi là **trường bảo toàn**, còn gọi là trường thế. Tên gọi ấy muốn nói rằng có thứ được giữ nguyên: ai trở về chỗ cũ thì chẳng được thêm cũng chẳng mất đi. Có ba cách nhận ra một ngọn gió như thế, và từ cách này suy ra được cách kia. Ta chỉ cần hai điều kiện: gió liên tục, và đất liền một mảnh, để từ chỗ nào cũng đi được đến chỗ nào.

*Nếu có đồi thì tổng chỉ tùy vào hai đầu đường.* Đó là mục 12.4.

*Nếu tổng chỉ tùy vào hai đầu đường thì chuyến đi vòng nào cũng cho 0.* Người đi một vòng về chỗ cũ có cùng điểm đầu và điểm cuối với người ngồi yên ở nhà, mà người ngồi nhà thì được 0. Nói ngược lại cũng đúng. Ta đi bằng một đường, về bằng đường khác. Nếu cả vòng cho 0 thì đường thứ nhất được đúng bằng đường thứ hai, vì lúc về thì dấu đổi.

*Nếu tổng chỉ tùy vào hai đầu đường thì có đồi.* Ta cứ đắp theo quy tắc của hai cái xẻng: độ cao là tổng dọc theo một đường nào đó đi từ cọc, và bây giờ thì chẳng ai cãi được ai. Nhưng độ dốc của quả đồi ấy có đúng bằng gió không? Từ chỗ $(x;\ y)$, bước một bước ngắn $s$ về đông. Hai độ cao đều là tổng, và chúng chỉ khác nhau đúng bước ấy. Vậy độ cao tăng khoảng $P\cdot s$, với $P$ là phần gió đẩy về đông. Chia cho $s$ thì được $P$. Bước càng ngắn thì càng đúng, và tới giới hạn là đúng hẳn, vì gió liên tục. Làm như thế với một bước về bắc thì được $Q$.

![Hình 2. Đi một đường, về một đường. Trong gió tròn, vòng này cho 2 chứ không phải 0, nên hai đường chênh nhau 2.](figs/02-vi.svg)

Muốn chứng tỏ không có đồi, chỉ cần một vòng đi khác 0. Còn muốn chứng tỏ có đồi thì chẳng ai đi thử hết mọi vòng được. Vậy ta cần một cách hay hơn là đi bộ.

## Phép thử bằng hai độ dốc

Alice chọn một vòng đi thật nhỏ: hình vuông cạnh $0{,}1$, có một đỉnh ở $(2;\ 1)$. Cô đi quanh hình ấy ngược chiều kim đồng hồ trong cả hai ngọn gió.

| Cạnh hình vuông | Trong gió $(-y;\ x)$ | Trong gió $(y;\ x)$ |
|---|---:|---:|
| về đông, $y=1$ | $-0{,}10$ | $+0{,}10$ |
| về bắc, $x=2{,}1$ | $+0{,}21$ | $+0{,}21$ |
| về tây, $y=1{,}1$ | $+0{,}11$ | $-0{,}11$ |
| về nam, $x=2$ | $-0{,}20$ | $-0{,}20$ |
| cộng lại | $+0{,}02$ | $0$ |

Hai cạnh đối diện được đi theo hai chiều ngược nhau. Ở cạnh bên phải Alice đi về bắc, nên phần gió đẩy về bắc $Q$ được cộng vào. Ở cạnh bên trái cô đi về nam, nên $Q$ bị trừ đi. Vậy hai cạnh này chỉ cho phần thay đổi của $Q$: trong cả hai ngọn gió đều là $0{,}21-0{,}20=0{,}01$. Với phần gió đẩy về đông $P$ thì ngược lại. Ở $y=1$ cô đi về đông, $P$ được cộng vào. Sau đó ở $y=1{,}1$ cô đi về tây, $P$ bị trừ đi. Thế nên $P$ mà tăng khi đi về bắc thì lại cho dấu trừ. Vậy kết quả của một vòng nhỏ tùy vào hiệu này: phần $Q$ tăng khi đi về đông, trừ đi phần $P$ tăng khi đi về bắc. Trong gió $(y;\ x)$, hai phần tăng bằng nhau và hiệu là 0. Trong gió tròn, $P=-y$ giảm dần, mà trừ đi một số âm thì thành cộng.

![Hình 3. Hình vuông nhỏ ở (2; 1) trong hai ngọn gió. Số in đậm cạnh mỗi cạnh là phần gió cho trên cạnh ấy, số màu xanh là phần gió đẩy về đông P hoặc về bắc Q.](figs/03-vi.svg)

Còn một cách ngắn hơn để thấy điều này. Nếu có đồi $f$ thì $P$ là độ dốc về đông, $Q$ là độ dốc về bắc. Khi ấy $\frac{\partial P}{\partial y}$ là độ dốc của $f$ lấy theo hướng đông trước, hướng bắc sau, còn $\frac{\partial Q}{\partial x}$ cũng là nó nhưng lấy theo thứ tự ngược lại. Định lý Schwarz ở Chương 6 nói rằng thứ tự ấy không quan trọng, nếu các độ dốc cấp hai này liên tục. Vậy quả đồi nào cũng qua được **phép thử**:

$$\frac{\partial P}{\partial y}=\frac{\partial Q}{\partial x}.$$

| Gió $(P;\ Q)$ | $\partial P/\partial y$ | $\partial Q/\partial x$ | Đồi |
|---|---:|---:|---|
| $(-y;\ x)$ | $-1$ | $1$ | không có |
| $(y^2;\ x)$ | $2y$ | $1$ | không có |
| $(y;\ x)$ | $1$ | $1$ | $xy$ |
| $(2xy;\ x^2+3y^2)$ | $2x$ | $2x$ | $x^2y+y^3$ |

Với ngọn gió $(y^2;\ x)$ hôm giáo sư Abel vác cửa, chỉ cần tính hai độ dốc là biết không có đồi. Ở những chỗ có $y=\frac12$ thì hai độ dốc tình cờ bằng nhau, nhưng phép thử phải đúng ở mọi chỗ.

## Ngọn đèn giữa khu đất

Phép thử loại được những ngọn gió xấu. Nhưng khi phép thử gật đầu thì đã tin được chưa? Ở đây phải xem hình dạng khu đất. Giả sử có một chỗ mà từ đó nhìn thấy mọi chỗ khác, theo những đường thẳng không ra khỏi khu đất. Đặt ở đó một ngọn đèn thì cả khu đất sáng. Khu đất như vậy gọi là **hình sao**.

Khi ấy ta đắp đồi theo các tia sáng. Từ ngọn đèn có một tia thẳng đến mỗi chỗ, và độ cao ở đó là tổng dọc theo tia ấy. Quả đồi ấy có độ dốc đúng không? Hai tia sát nhau và bước ngắn nối hai đầu tia làm thành một hình tam giác rất hẹp. Trong tam giác ấy xếp kín những vòng đi tí xíu, mà theo phép thử thì các vòng ấy gần như chẳng cho gì. Vậy hai tia chỉ chênh nhau đúng phần gió trên bước ngắn, và đó chính là độ dốc cần có. Khung ở cuối truyện tính lại điều này cho thật chính xác. Vậy trên khu đất hình sao: **nếu gió có các đạo hàm riêng liên tục thì gió có đồi khi và chỉ khi qua được phép thử.**

![Hình 4. Ba khu đất. Ở hai khu đầu, đèn chiếu tới mọi chỗ. Ở khu hình vành khăn, đặt đèn đâu thì sau lỗ hổng cũng có một mảng tối.](figs/04-vi.svg)

Cả mặt phẳng là hình sao, hình chữ nhật và thửa ruộng tròn cũng vậy. Trong căn phòng hình chữ L thì treo đèn ở chỗ góc. Nhưng thửa ruộng có cái ao ở giữa thì chẳng có chỗ nào để đặt đèn. Gặp khu đất ấy, lập luận của ta không nói được gì.

## Gió luôn ở sau lưng

Bác đọc chong chóng còn một trang nữa, không có công thức. Qua khỏi ngọn núi có nhà gỗ, có một con đường khép kín chạy theo sống núi, đi thẳng từ cột đá này sang cột đá kia, cả thảy tám cột. Đó là vành núi. Sếu làm tổ ở bên trong nên chưa ai vào đó đo gió. Ở tám cột đá, kể từ cột thứ nhất theo ngược chiều kim đồng hồ, gió lần lượt thổi về đông, đông bắc, bắc, tây bắc, tây, tây nam, nam và đông nam.

![Hình 5. Vành núi với tám cột đá, đơn vị là cây số. Đường đi màu cam. Mũi tên gió màu xanh ở mỗi cột chỉ cho biết hướng.](figs/05-vi.svg)

Oliver hỏi không có số thì cộng bằng gì. Alice lấy ngón tay đi một vòng trên bản đồ. Từ cột này sang cột kế tiếp, gió ở cột trước và gió ở cột sau đều thổi về phía trước, như thấy ở Hình 5. Nếu ở quãng giữa gió chuyển đều đặn từ hướng này sang hướng kia thì ở đó gió cũng thổi về phía trước. Vậy khúc nào cũng cho một số cộng. Lớn bao nhiêu thì không ai biết. Nhưng tám số dương cộng lại không thể bằng 0, nên ngọn gió trên vùng đất có con đường này không có đồi.

Bánh xe nào cũng cọ vào trục, và nếu không có gì đẩy thì ma sát ấy sớm làm nó dừng lại. Muốn quay tiếp thì mỗi vòng nó phải được thêm chút gì. Trọng lượng của chính nó có cho được không? Trọng lượng cũng có đồi, chỉ là dấu ngược lại: gió của ta thổi lên dốc, còn trọng lượng kéo xuống dốc. Vậy trong mỗi vòng, lúc xuống trọng lượng cho bao nhiêu thì lúc lên lấy lại đúng bấy nhiêu, cộng lại bằng 0. Chỉ lực đẩy không có đồi mới giữ được cho bánh xe quay mãi, bất chấp ma sát.

## Con đường đã đi

![Hình 6. Từ hai đống đất đến một phép thử.](figs/06-vi.svg)

Rốt cuộc đến thứ Ba, quả đồi $xy$ cũng xong. Về phía đông bắc và tây nam thì đất cao lên, còn phía tây bắc và đông nam thì phải đào xuống, vì ở đó $xy$ nhỏ hơn 0. Đất đào từ hai cái hố vừa đủ cho hai đống đất. Giáo sư Abel vốn mong có một quả đồi để ngắm cảnh. Ông đứng dưới một cái hố và ngắm bức tường nhà bếp.

::: {.verse}
**Vành núi**

| Gió theo lưng đẩy mãi,
| Đi trọn một vòng xa.
| Về bên cột đá cũ,
| Đất vẫn đất hôm qua.
|
| Nếu vòng kia là dốc,
| Mỗi bước một lên cao,
| Thì chân cột đá ấy
| Hai độ cao, lẽ nào?
:::

Có một điều cứ làm Alice bận tâm. Khu đất có lỗ hổng thì không đặt được đèn. Như vậy chỉ hỏng lập luận của ta, hay hỏng luôn cả quả đồi? Và lỗ hổng phải to cỡ nào? Trên sườn núi có một chỗ không ai đứng vào được, và chỗ ấy chỉ nhỏ bằng một cây cột.

## Bí mật toán học

> **Định lý.** Cho $U\subset\mathbb R^n$ là tập mở, liên thông đường, và $F$ là trường vector liên tục trên $U$. Ba điều sau tương đương. (1) $F$ là trường bảo toàn, tức là $F=\nabla f$ với một hàm số $f$ trên $U$. (2) $\int F\cdot d\mathbf r$ chỉ phụ thuộc hai đầu của đường đi trong $U$. (3) $\oint F\cdot d\mathbf r=0$ với mọi đường khép kín trong $U$. Các đường đi đều trơn từng khúc.
>
> **Phép thử.** Cho $F=(F_1;\dots;F_n)$ có các đạo hàm riêng liên tục. Nếu $F$ bảo toàn thì $\frac{\partial F_i}{\partial x_j}=\frac{\partial F_j}{\partial x_i}$ với mọi $i$, $j$. Trường như thế gọi là trường đóng.
>
> **Định lý (bổ đề Poincaré cho trường vector).** Nếu $U$ là hình sao và $F$ là trường đóng thì $F$ bảo toàn.
>
> **Lý do.** Đặt đèn ở $0$ và lấy $f(x)=\int_0^1F(tx)\cdot x\,dt$. Lấy đạo hàm dưới dấu tích phân. Đạo hàm riêng của $F(tx)\cdot x$ theo hướng thứ $i$ là $F_i(tx)+t\sum_j\frac{\partial F_j}{\partial x_i}(tx)\,x_j$. Theo phép thử, số này bằng $F_i(tx)+t\sum_j\frac{\partial F_i}{\partial x_j}(tx)\,x_j=\frac{d}{dt}\left(t\,F_i(tx)\right)$. Tích phân từ 0 đến 1 của nó là $F_i(x)$.

"Liên thông đường" nghĩa là đất liền một mảnh: hai chỗ bất kỳ nối được với nhau bằng một đường đi trong $U$. Ở đây $x=(x_1;\dots;x_n)$ là một chỗ trong $U$, còn $tx$ chạy dọc theo tia sáng từ đèn đến $x$. Việc lấy đạo hàm dưới dấu tích phân ở đây ta tạm tin. Lý do nằm ở Chương 2: trên đoạn từ 0 đến 1, hàm liên tục thì liên tục đều. Trường đóng không liên quan gì đến đường đóng hay tập đóng, ba thứ chỉ tình cờ dùng chung một chữ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Trường bảo toàn | Quả đồi sau bếp | Biết ngọn gió nào có đồi |
| Có đồi, tổng tùy hai đầu đường, vòng nào cũng 0 | Đi một đường, về một đường | Chọn điều nào dễ kiểm tra nhất |
| Một vòng khác 0 | Một đống đất, hai độ cao | Chứng tỏ không có đồi |
| $\partial P/\partial y=\partial Q/\partial x$ | Hình vuông nhỏ ở $(2;\ 1)$ | Tìm ra ngọn gió xấu mà không cần đi |
| Hình sao | Ngọn đèn chiếu sáng cả khu đất | Biết khi nào phép thử là đủ |
| Gió luôn ở sau lưng | Tám cột đá | Thấy tổng dương dù không có số |

## Thử nghĩ xem

1. Ngọn gió $(e^y;\ xe^y+1)$ có đồi trên cả mặt phẳng không? Nếu có, hãy tìm quả đồi ấy.
2. Ngọn gió $(x^2y;\ xy^2)$ có đồi không?
3. Trong không gian, ngọn gió $(P;\ Q;\ R)$ phải qua ba phép thử, mỗi cặp hướng một phép. Hãy thử với $(yz;\ xz+2y;\ xy)$ rồi tìm quả đồi.

::: {.answers}
**Lời giải.** 1. Trong phép thử, cả hai độ dốc đều là $e^y$, mà mặt phẳng là hình sao, nên có đồi. Đi về đông theo trục $y=0$, gió cho $x$. Rồi đi về bắc, gió cho $xe^y-x+y$. Cộng lại $f=xe^y+y$. 2. Không. Hai độ dốc là $x^2$ và $y^2$, và chẳng hạn ở $(1;\ 0)$ chúng khác nhau. 3. $\partial P/\partial y=z=\partial Q/\partial x$, $\partial P/\partial z=y=\partial R/\partial x$ và $\partial Q/\partial z=x=\partial R/\partial y$. Cả ba đều đúng, không gian là hình sao, và một quả đồi là $f=xyz+y^2$.
:::

## Ghi chú lịch sử

**Không nhận những bánh xe kỳ diệu.** Suốt nhiều thế kỷ, người ta chế những bánh xe gắn quả nặng, mong chúng quay mãi không dừng. Quả nặng ở bên này rơi xuống trên cánh tay đòn dài, ở bên kia đi lên trên cánh tay đòn ngắn. Nhưng trọng lượng có đồi, nên trọn một vòng chỉ được 0. Năm 1775, Viện Hàn lâm Khoa học Paris tuyên bố không nhận các dự án động cơ vĩnh cửu nữa. Viện xếp chúng cùng loại với việc gấp đôi hình lập phương, chia ba một góc và cầu phương hình tròn. Từ trước đó rất lâu, Simon Stevin và Leibniz dường như đã coi việc không thể có chiếc máy như thế là điều hiển nhiên. Chuyến đi vòng có tổng bằng 0 cho ta lý do, và chẳng ai phải theo dõi từng quả nặng.

*Nguồn: mục "Perpetual Motion", Encyclopaedia Britannica, bản in lần thứ 11, 1911.*
