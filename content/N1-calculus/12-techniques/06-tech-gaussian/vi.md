---
title: Quả chuông trên cát
form: 2
quote: "Có ai bỏ quên một vị giáo sư ở chỗ tôi. Sẽ có người đến nhận, hay tôi được giữ luôn?"
by: "Bãi cát, gửi phòng đồ thất lạc"
---

Trong ngăn cuối cùng của hộp đồ không có dụng cụ nào, nhưng có một tờ phiếu, trên đó bác đào giếng viết: "Xin lỗi." Ngăn ấy dành cho $e^{-x^2}$. Hàm số này trông như một ngọn đồi. Tại $0$ đồi cao $1$, tại $1$ còn $0{,}368$, tại $2$ chỉ còn $0{,}018$, và hai bên dốc xuống như nhau. Người ta gọi đồ thị ấy là **đường cong hình chuông**. Ra ngoài $1$, đường này nằm dưới $e^{-x}$, ra ngoài $-1$ thì nằm dưới $e^x$, vì vậy diện tích của quả chuông là hữu hạn. Tạm thời ta gọi diện tích ấy bằng một chữ cái:

$$I=\int_{-\infty}^{\infty}e^{-x^2}\,dx .$$

Nhưng $I$ là số nào? Dụng cụ nào trong hộp cũng cần một nguyên hàm, mà ở đây sẽ không ai tìm được nguyên hàm ghép từ các hàm trong ngăn trên cùng. Người ta đã chứng minh là không có. Điều này ta xin tin. Bác đào giếng thì biết từ ba mươi năm nay rồi. "Vẫn đếm được mà," bác nói, và Oliver ngồi cộng $6000$ dải mỏng từ $-3$ đến $3$. Cậu được $1{,}77241$. Ra ngoài $3$, mỗi bên còn chưa tới $0{,}00003$, nên $I$ vào khoảng $1{,}7724$. Có điều đó là một con số chưa có tên.

![Hình 1. Đường cong hình chuông. Diện tích thì đếm ra được, nhưng không dụng cụ nào trong hộp mở nổi.](figs/01-vi.svg)

Giáo sư Abel lấy một cái cưa, một cây gậy và đôi dép đi biển.

## Tấm ván quay một vòng

Ông cưa một nửa quả chuông từ một tấm ván, từ đỉnh xuống đến chỗ mỏng tới mức không còn thấy gì. Một đơn vị là một mét. Ra bãi cát, ông cắm gậy xuống lớp cát ướt và giữ chặt, còn Oliver với Alice đẩy tấm ván quanh cây gậy, đúng một vòng, giữa đống cát tơi. Tấm ván đi qua, để lại một ngọn đồi. Cách cây gậy một khoảng $r$, đồi cao $e^{-r^2}$ mét, dù nhìn về hướng nào.

Đến lúc ấy mọi người mới thấy giáo sư đang đứng ngay giữa đồi, cát ngập tới hông. Trèo ra thì hỏng mất ngọn đồi, nên ông đành ở lại. Euclid nằm lên mũ của ông.

![Hình 2. Ngọn đồi sau khi tấm ván quay một vòng. Cách gậy một khoảng r, phía nào đồi cũng cao e^(−r²).](figs/02-vi.svg)

"Chỗ này là bao nhiêu cát ạ?" Alice hỏi. Với bác đào giếng, mãi mới có một câu hỏi bình thường. Bác có hai cách dọn một đống cát, và chưa lần nào bác chọn dứt khoát được một cách.

::: {.verse}
**Giáo sư trong đồi cát**

| Khoan đào tôi đã, bác ơi
| Đếm xem đống cát quanh tôi cỡ nào
| Vòng quanh từng lớp mà đào
| Vòng nào vòng ấy cộng vào là xong.
| Đắp đồi lại, chớ nề công
| Cắt ra từng lát xem không hụt gì?
:::

## Cách thứ nhất: từng vòng

Bác đào giếng đi quanh đồi, dỡ hết vòng cát mỏng này đến vòng cát mỏng khác. Lấy vòng từ $1$ đến $1{,}1$ mét. Ở giữa vòng, chu vi là $2\pi\cdot1{,}05\approx6{,}60$ mét. Vòng ấy dày $0{,}1$ mét và cao khoảng $0{,}332$ mét. Duỗi thẳng ra, ta được một bức tường dài và thấp, có thể tích $6{,}60\cdot0{,}1\cdot0{,}332\approx0{,}219$ mét khối.

![Hình 3. Một vòng cát nhìn từ trên xuống, và cũng vòng ấy khi duỗi thẳng. Chu vi cho ta thừa số 2πr.](figs/03-vi.svg)

Một vòng ở khoảng cách $r$ với bề dày rất nhỏ $dr$ có thể tích $2\pi r\,e^{-r^2}\,dr$. Và $r$ đây rồi! Đó chính là người bạn đi kèm mà lâu nay vẫn thiếu. Đạo hàm của $e^{-r^2}$ là $-2r\,e^{-r^2}$, nên $-\pi e^{-r^2}$ là dụng cụ hợp với các vòng. Tính đến khoảng cách $R$, ngọn đồi có

$$\int_0^R2\pi r\,e^{-r^2}\,dr=\pi\bigl(1-e^{-R^2}\bigr)$$

mét khối cát.

| Tính đến khoảng cách $R$ | $1$ | $2$ | $3$ | ra vô cực |
|---|---:|---:|---:|---:|
| Số mét khối cát | 1,986 | 3,084 | 3,141 | $\pi$ |

Cả ngọn đồi có đúng $\pi$ mét khối. (Chưa trừ giáo sư. Ông chiếm chỗ của khá nhiều cát.)

## Cách thứ hai: từng lát

Giờ mọi người vun đồi lại như cũ rồi cắt như cắt bánh, thành những lát thẳng, lát sau xa giữa đồi hơn lát trước. Vị trí một điểm được ghi bằng hai số: $y$ là khoảng cách từ lát của điểm ấy đến giữa đồi, còn $x$ là chỗ của điểm trong lát. Theo định lý Pythagoras, khoảng cách $r$ từ điểm ấy đến cây gậy thỏa mãn $r^2=x^2+y^2$. Vậy tại đó đồi cao

$$e^{-r^2}=e^{-(x^2+y^2)}=e^{-y^2}\cdot e^{-x^2}.$$

Trong một lát, $y$ không đổi. Thế thì $e^{-y^2}$ ở đó chỉ là một số cố định, và mép của lát cắt lại là quả chuông $e^{-x^2}$, chỉ thấp hơn. Lát nào của ngọn đồi cũng giấu một quả chuông!

| Lát tại $y$ | $0$ | $0{,}5$ | $1$ | $1{,}5$ |
|---|---:|---:|---:|---:|
| Thấp đi theo thừa số $e^{-y^2}$ | 1 | 0,779 | 0,368 | 0,105 |
| Diện tích lát cắt | $I$ | $0{,}779\,I$ | $0{,}368\,I$ | $0{,}105\,I$ |

![Hình 4. Bốn lát của ngọn đồi. Lát nào cũng là quả chuông ấy, chỉ thấp dần.](figs/04-vi.svg)

Lát tại $y$ có diện tích $I\cdot e^{-y^2}$. Bây giờ cộng mọi lát từ đầu này đến đầu kia ngọn đồi. Thừa số $I$ đưa được ra trước dấu tích phân, và phần còn lại vẫn là quả chuông:

$$\int_{-\infty}^{\infty}I\cdot e^{-y^2}\,dy=I\cdot I=I^2 .$$

Một ngọn đồi, hai cách đào. Đổi cách cắt thì cát không nhiều lên cũng không ít đi. Với cát thì dễ tin. Còn việc điều đó đúng cả với hai tích phân này là một định lý của tập N2, ở đây ta xin tin. Vậy

$$I^2=\pi,\qquad I=\sqrt\pi\approx1{,}77245 .$$

Con số của cái ngăn trống đã có tên. Số $1{,}77241$ của Oliver chỉ thiếu phần nằm ngoài $3$.

## Hình vuông giữa hai hình tròn

Có một chỗ Alice chưa ưng. Các vòng dừng ở một đường tròn, các lát dừng ở một hình vuông, mà hai chữ "vô cực" lại là nơi dễ giấu lỗi. Cô bèn cho cả hai cách dừng ở một chỗ hữu hạn. Hình vuông từ $-R$ đến $R$ theo cả hai chiều chứa trọn hình tròn bán kính $R$. Đến lượt mình, hình vuông lại nằm trong hình tròn đi qua bốn đỉnh, có bán kính $R\sqrt2$. Cho nên lượng cát trên hình vuông nằm giữa lượng cát trên hai hình tròn.

| $R$ | Hình tròn nhỏ | Hình vuông | Hình tròn lớn |
|---|---:|---:|---:|
| $1$ | 1,986 | 2,231 | 2,716 |
| $2$ | 3,084 | 3,112 | 3,141 |
| $3$ | 3,1412 | 3,1415 | 3,1416 |

Hai hình tròn kẹp hình vuông từ hai phía, và cả ba cùng tiến tới $\pi$. Số ở cột giữa là bình phương của diện tích từ $-R$ đến $R$, vì thế diện tích ấy tiến tới $\sqrt\pi$.

![Hình 5. Hình vuông nằm giữa hai đường tròn. Hai hình tròn đều dẫn tới π, nên hình vuông cũng vậy.](figs/05-vi.svg)

Cách làm này có giới hạn của nó. Ta được diện tích trên cả đường thẳng, còn một đoạn ở giữa thì không. Từ $0$ đến $1$ diện tích là $0{,}7468\ldots$, và ở đó mấy góc của hình vuông làm hỏng hết. Muốn có số ấy vẫn phải đếm. Ngoài ra số mũ phải là bình phương. Thay $e^{-x^2}$ bằng $e^{-x^4}$ thì ngọn đồi ghép từ các lát không còn tròn nữa, và không có vòng nào để dỡ.

## Chuông rộng và chuông hẹp

Kéo một quả chuông sang hai bên cho rộng gấp đôi thì mỗi dải mỏng rộng gấp đôi, và diện tích cũng gấp đôi. Với hệ số $s$, quả chuông là $e^{-(x/s)^2}$ và có diện tích $s\sqrt\pi$. Trong số đó có một quả chuông được dùng nhiều hơn cả, ứng với $s=\sqrt2$:

$$\int_{-\infty}^{\infty}e^{-x^2/2}\,dx=\sqrt2\cdot\sqrt\pi=\sqrt{2\pi}\approx2{,}5066 .$$

Quả chuông này xuất hiện ở những nơi có nhiều sai lệch nhỏ cộng lại với nhau. Có lần bác đào giếng thả dây xuống cùng một cái giếng một nghìn lần, và lần nào cũng đọc được một độ sâu hơi khác. Các sai số xếp thành một quả chuông như thế. (Vì sao như vậy thì các tập về xác suất sẽ kể. Ở đây ta xin tin.) Chia cho $\sqrt{2\pi}$ thì cả quả chuông có diện tích $1$, và phần từ $-1$ đến $1$ chiếm $0{,}683$. Nghĩa là khoảng $683$ trong số $1000$ sai số nằm ở đó, nếu đo bằng đơn vị thích hợp. Con số trong dấu căn vốn là của hình tròn, và đã đi qua ngọn đồi mà tới đây.

![Hình 6. Quả chuông e^(−x²), và cũng quả chuông ấy kéo rộng √2 lần. Khoảng 68 phần trăm quả rộng nằm giữa −1 và 1.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Hai ngả đi ra từ một ngọn đồi rồi gặp lại nhau.](figs/07-vi.svg)

::: {.verse}
**Một đồi cát, hai cách đào**

| Đào vòng, ra số pi
| Cắt lát, chuông nhân chuông
| Cát có thêm bớt gì
| Hai ngả chung một đường.
|
| Căn của pi, viết vào
| Tờ phiếu còn trắng chữ
| Ngăn trống từ thuở nào
| Nay đã có thứ giữ.
:::

Bác đào giếng viết $\sqrt\pi$ lên một tờ phiếu mới cho ngăn cuối cùng, rồi đào giáo sư ra, theo từng vòng. Trên đường về, bác rút từ trong ủng ra một tờ khai. Làng Hạ gửi tới, và có một ô bác không biết điền thế nào. Ô ấy hỏi giai thừa, $1\cdot2\cdot3\cdots$ cho đến số giếng, mà bác thì có nửa cái giếng. Một phần hai liệu có giai thừa không?

## Bí mật toán học

> **Tích phân Gauss.** $\int_{-\infty}^{\infty}e^{-x^2}\,dx=\sqrt\pi$.
>
> **Hai cách đi qua một ngọn đồi.** Gọi $I$ là tích phân ấy. Cho quả chuông quay quanh trục của mình. Tính theo vòng, ngọn đồi có thể tích
>
> $$\int_0^\infty2\pi r\,e^{-r^2}\,dr=\pi,$$
>
> còn tính theo lát, thể tích là $I\cdot I$. Do đó $I^2=\pi$. Việc hai thể tích bằng nhau là một định lý về tích phân hai biến.
>
> **Kéo giãn.** Với $s>0$ ta có
>
> $$\int_{-\infty}^{\infty}e^{-(x/s)^2}\,dx=s\sqrt\pi,\qquad\int_{-\infty}^{\infty}e^{-x^2/2}\,dx=\sqrt{2\pi}.$$

Ký hiệu $\int_{-\infty}^{\infty}$ chỉ một tích phân suy rộng ở cả hai đầu, mỗi đầu có giới hạn riêng. $e^{-x^2}$ nghĩa là $e^{-(x^2)}$: bình phương trước, lấy dấu trừ sau. Cũng có một cách chứng minh chỉ dùng hàm một biến. Ở đó người ta dựng hai tích phân có tổng không đổi, luôn bằng $\frac\pi4$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tích phân không có dụng cụ | Cái ngăn với tờ phiếu "Xin lỗi" | Vẫn biết được giá trị dù không nguyên hàm nào có tên |
| Các vòng | Bức tường duỗi ra từ ngọn đồi | Đem đến bạn đi kèm $r$ còn thiếu |
| Các lát | Cái bánh mà lát nào cũng là quả chuông ấy | $e^{-(x^2+y^2)}$ là một tích |
| $I^2=\pi$ | Một đống cát, hai cách đào | Chỗ hình tròn đi vào quả chuông |
| $\sqrt{2\pi}$ | Các sai số của sợi dây | Diện tích quả chuông trong xác suất |

## Thử nghĩ xem

1. $\int_{-\infty}^{\infty}e^{-9x^2}\,dx$ bằng bao nhiêu?
2. Tính $\int_{-\infty}^{\infty}x^2e^{-x^2}\,dx$ bằng tích phân từng phần. Một phần là $x$, phần kia là $x\,e^{-x^2}$.
3. Vì sao phần diện tích của quả chuông nằm ngoài $R$ nhỏ hơn $\frac{e^{-R^2}}{2R}$? Ở đó ta có $\frac xR\ge1$.

::: {.answers}
**Lời giải.** 1. Đây là $e^{-(x/s)^2}$ với $s=\frac13$, nên diện tích là $\frac{\sqrt\pi}3\approx0{,}591$. 2. Một nguyên hàm của $x\,e^{-x^2}$ là $-\frac12e^{-x^2}$. Tích $-\frac12x\,e^{-x^2}$ bằng $0$ ở hai đầu, và còn lại $\frac12\int_{-\infty}^{\infty}e^{-x^2}\,dx=\frac{\sqrt\pi}2\approx0{,}886$. 3. Ngoài $R$ ta có $e^{-x^2}\le\frac xR\,e^{-x^2}$, và hàm bên phải đã có bạn đi kèm. Diện tích dưới hàm lớn hơn ấy là $\frac1R\cdot\frac12e^{-R^2}$. Với $R=3$, số này vào khoảng $0{,}00002$.
:::

## Ghi chú lịch sử

**Một phần của những đồng xu.** Abraham de Moivre sống ở London và rất rành các trò may rủi. Trong một bài viết ngắn bằng tiếng Latin đề ngày 13 tháng 11 năm 1733, ông hỏi rằng khi gieo đồng xu nhiều lần, kết quả lệch khỏi mức trung bình bao xa. Ông dùng diện tích của một quả chuông và tính ra rằng $0{,}341344$ nằm ở một phía, từ giữa cho đến một đơn vị bề rộng. Hai phía cộng lại được khoảng $0{,}683$. Đó đúng là phần của một nghìn lần thả dây.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Abraham de Moivre", MacTutor, và K. Conrad, "The Gaussian integral", University of Connecticut.*

**Ai đã quay tấm ván?** Người đầu tiên chứng minh được giá trị $\sqrt\pi$ là Laplace, năm 1774, bằng một con đường dài hơn. Con đường ngắn qua ngọn đồi tròn là của Poisson, và ngày nay được biết đến nhiều nhất, dù người ta còn tìm ra nhiều cách chứng minh khác. Cách nào cũng phải vượt qua cái ngăn trống ấy, và cách nào cũng làm được việc mà không cần nguyên hàm của $e^{-x^2}$.

*Nguồn: K. Conrad, "The Gaussian integral", University of Connecticut.*
