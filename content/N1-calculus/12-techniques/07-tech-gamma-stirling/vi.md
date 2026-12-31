---
title: Giai thừa của một phần hai
form: 2
quote: "Viết gì đi chứ. Tôi chỉ là một cái ô thôi, nhưng để trống từ thứ Ba tới giờ rồi."
by: "Ô số mười bốn, nói với cây bút"
---

Ô số $14$ của tờ khai rộng bốn xentimét, nằm giữa ô "Tên cái thang" và ô "Màu cái xô". Trong ô ghi: "Các giếng năm nay có thể đào theo bao nhiêu thứ tự?" Bên cạnh có in sẵn ví dụ. Ba cái giếng thì có $1\cdot2\cdot3=6$ thứ tự, bốn cái thì có $24$. Đó là **giai thừa**, viết là $3!=6$ và $4!=24$. Bác đào giếng đã thử quay ngược tờ khai, chẳng ích gì. Năm nay bác mới đào được nửa cái giếng.

Bác hỏi văn phòng làng Hạ xem có được bỏ trống ô ấy không. Thư trả lời đóng ba con dấu. Không được để trống, ghi số không là sai sự thật, còn $\frac12$ là số giếng chứ đâu phải số cách xếp thứ tự.

::: {.verse}
**Ô số mười bốn**

| Tờ khai kẻ sẵn từng hàng,
| Ô nào bỏ trống là làng trả ngay.
| Bác ngồi gãi trán cả ngày:
| Giếng thì có nửa, biết xoay thế nào?
| Ba thì sáu cách mà đào,
| Còn như một nửa, viết vào số chi?
:::

Nửa cái giếng thì làm gì có thứ tự nào, giáo sư Abel nói thẳng như thế. Không ai đếm được. Nhưng có thể hỏi một câu khác. Hãy đi ngược dãy giai thừa: $4!=24$, chia cho $4$ được $3!=6$, chia cho $3$ được $2!=2$, chia cho $2$ được $1!=1$. Thêm một bước nữa, chia cho $1$, ta được $0!=1$. Vì thế người ta cho $0!$ giá trị ấy. Vậy ứng với $\frac12$, ở giữa $0!$ và $1!$, có số nào cũng theo luật ấy không? Muốn biết, ta cần một cách tính $n!$ mà không phải đếm.

![Hình 1. Các giai thừa là những điểm rời. Câu hỏi là phía trên một phần hai phải có gì.](figs/01-vi.svg)

## Cỗ máy làm ra giai thừa

Luật vừa dùng là $n!=n\cdot(n-1)!$. Một thừa số được đưa xuống, và con số giảm đi một. Lũy thừa cũng như vậy khi ta lấy đạo hàm: $t^3$ thành $3t^2$. Vậy hãy tìm giai thừa trong một diện tích có lũy thừa:

$$\int_0^\infty t^n\,e^{-t}\,dt .$$

Với $n=0$, diện tích là $1$. Với $n=3$, ta tính từng phần, tức là dùng quy tắc đạo hàm của tích theo chiều ngược. Ta lấy đạo hàm của $t^3$, còn với thừa số $e^{-t}$ thì lấy dụng cụ $-e^{-t}$:

$$\int_0^\infty t^3e^{-t}\,dt=\Bigl[-t^3e^{-t}\Bigr]_0^\infty+3\int_0^\infty t^2e^{-t}\,dt .$$

Dấu ngoặc nghĩa là giá trị ở đầu trên trừ giá trị ở đầu dưới. Ở đầu dưới, giá trị là $0$. Ở đầu xa, $e^{-t}$ thắng mọi lũy thừa. Tại $t=5$, tích $t^3e^{-t}$ còn là $0{,}84$, tại $t=10$ là $0{,}045$, tại $t=20$ chỉ còn $0{,}00002$. Dấu ngoặc vì thế mất đi, và diện tích ứng với $3$ gấp ba diện tích ứng với $2$. Tương tự, diện tích ấy gấp hai diện tích ứng với $1$, và diện tích ứng với $1$ thì bằng một lần diện tích ứng với $0$. Gộp lại ta được $3\cdot2\cdot1\cdot1=6$, và với $n$ thay cho $3$

$$\int_0^\infty t^n\,e^{-t}\,dt=n! .$$

![Hình 2. Diện tích dưới t, t² và t³, mỗi hàm nhân với e^(−t), là 1, 2 và 6.](figs/02-vi.svg)

Giờ hãy nhìn lại vế trái lần nữa. Không có chỗ nào ở đó bắt $n$ phải là số nguyên. Cỗ máy như có một cái núm để chỉnh $n$, và ta có thể vặn núm tới $\frac12$. Diện tích vẫn hữu hạn, vì $\sqrt t$ không bao giờ lớn hơn $1+t$, mà với $1$ và với $t$ thì diện tích đều hữu hạn.

## Vặn núm tới một phần hai

Từ nay, $x!$ là diện tích ứng với $t^x$, cho mọi $x$ mà diện tích ấy hữu hạn. Đây là một quy ước, không ai phải chứng minh. Quy ước này tốt vì giữ được luật cũ: tính từng phần, ta lại có $x!=x\cdot(x-1)!$, kể cả ở giữa các số nguyên. Vẫn có thể vẽ những đường khác cũng qua các điểm ấy và cũng theo luật, nhưng uốn lượn ở giữa. Nếu đòi thêm rằng đồ thị của $\ln(x!)$ không chỗ nào cong xuống, thì chỉ còn đúng đường của ta. Đó là một định lý, và ta tạm công nhận.

Vậy ô số $14$ cần diện tích dưới $\sqrt t\,e^{-t}$. Giáo sư đổi biến, đặt $t=x^2$ và $dt=2x\,dx$. Khi đó $\sqrt t=x$, và

$$\bigl(\tfrac12\bigr)!=\int_0^\infty\sqrt t\,e^{-t}\,dt=\int_0^\infty x\cdot2x\,e^{-x^2}\,dx .$$

Ta lại tính từng phần. Thừa số $2x\,e^{-x^2}$ có dụng cụ là $-e^{-x^2}$, còn thừa số $x$ có đạo hàm là $1$:

$$\int_0^\infty x\cdot2x\,e^{-x^2}\,dx=\Bigl[-x\,e^{-x^2}\Bigr]_0^\infty+\int_0^\infty e^{-x^2}\,dx .$$

Dấu ngoặc bằng $0$ ở cả hai đầu. Phần còn lại là một nửa quả chuông. Cả quả chuông có diện tích $\sqrt\pi$, chuyện trước đã tìm ra nhờ một ngọn đồi cát. Vậy

$$\bigl(\tfrac12\bigr)!=\tfrac12\sqrt\pi\approx0{,}8862 .$$

![Hình 3. Diện tích dưới √t nhân e^(−t) đúng bằng một nửa quả chuông.](figs/03-vi.svg)

Bác đào giếng viết "$\frac12\sqrt\pi$" vào ô số $14$, vừa khít. Từ một giá trị này, luật cho ta những giá trị tiếp theo.

| $x$ | $0$ | $\frac12$ | $1$ | $\frac32$ | $2$ | $\frac52$ | $3$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $x!$ | 1 | 0,8862 | 1 | 1,3293 | 2 | 3,3234 | 6 |

Chẳng hạn $\bigl(\frac32\bigr)!=\frac32\cdot0{,}8862\approx1{,}3293$. Giữa $0$ và $1$, đường cong võng xuống một chút. Chỗ thấp nhất ở gần $0{,}46$, cao $0{,}8856$. Về phía trái, đường cong dừng lại trước một bức tường. Tại $-1$, diện tích phải là phần dưới $\frac{e^{-t}}t$, mà gần $0$ phần này vô hạn như phần dưới $\frac1t$. Vì vậy $(-1)!$ không có giá trị.

![Hình 4. Đường cong x!. Đường này đi qua mọi điểm, võng giữa 0 và 1, và dựng đứng lên cạnh bức tường ở −1.](figs/04-vi.svg)

## Cái bướu ở mười

Đến thứ Sáu tờ khai quay lại. Văn phòng không phản đối gì số $\pi$. Nhưng giờ họ muốn tính trước cho xa, và hỏi $100$ cái giếng thì có bao nhiêu cách xếp thứ tự. Số ấy có $158$ chữ số, mà ô thì chỉ đủ chỗ cho tám chữ số.

Cũng cỗ máy ấy giúp được, nếu ta để ý hình dáng của diện tích. Bắt đầu với $10!$, tức là diện tích dưới $t^{10}e^{-t}$. Đạo hàm là $t^9e^{-t}(10-t)$. Đường cong đi lên cho tới $t=10$, sau đó đi xuống. Đó là một cái bướu, và đỉnh cao $10^{10}e^{-10}=\bigl(\frac{10}e\bigr)^{10}\approx453\,999$. Với $n$ bất kỳ, đỉnh nằm ở $t=n$ và cao $\bigl(\frac ne\bigr)^n$.

Cái bướu rộng bao nhiêu? Vẫn với $10!$, ta đi từ đỉnh sang phải $2$ đơn vị, đến $t=12$. Chiều cao ở đó chia cho chiều cao của đỉnh là

$$\frac{12^{10}\,e^{-12}}{10^{10}\,e^{-10}}=\Bigl(1+\frac2{10}\Bigr)^{10}e^{-2}\approx0{,}838 .$$

Tương tự, với $n!$ và vị trí $t=n+u$, ta được $\bigl(1+\frac un\bigr)^ne^{-u}$. Muốn biết đây là hàm gì, hãy lấy logarit. Kết quả là $n\ln\bigl(1+\frac un\bigr)-u$.

Với $h$ nhỏ, $\ln(1+h)$ gần bằng $h-\frac{h^2}2$. Khi $h=0{,}1$, hai số ấy là $0{,}0953$ và $0{,}0950$. (Hai đạo hàm $\frac1{1+h}$ và $1-h$ cũng gần bằng nhau.) Ta thay $h=\frac un$:

$$n\Bigl(\frac un-\frac{u^2}{2n^2}\Bigr)-u=-\frac{u^2}{2n} .$$

Đó mới là logarit. Như vậy ở gần đỉnh, cái bướu trông giống

$$e^{-u^2/(2n)} .$$

Lại là quả chuông! Hãy so hai bên với $n=10$.

| Độ lệch $u$ so với đỉnh | $-4$ | $-2$ | $0$ | $2$ | $4$ |
|---|---:|---:|---:|---:|---:|
| Cái bướu chia cho chiều cao | 0,330 | 0,793 | 1 | 0,838 | 0,530 |
| Quả chuông $e^{-u^2/20}$ | 0,449 | 0,819 | 1 | 0,819 | 0,449 |

Ở gần đỉnh hai bên khá sát nhau, và $n$ càng lớn càng sát hơn. Với $n=10$, cái bướu còn cao chừng nửa đỉnh tại $u=4$, ở đó là $0{,}530$ so với $0{,}449$. Với $n=100$, chỗ ấy là $u=12$, và ở đó là $0{,}513$ so với $0{,}487$.

![Hình 5. Cái bướu ứng với 10, đã chia cho chiều cao, và quả chuông bên cạnh. Cái bướu hơi ngả về bên phải.](figs/05-vi.svg)

Quả chuông $e^{-u^2/(2n)}$ chính là $e^{-x^2}$ kéo rộng $\sqrt{2n}$ lần, nên có diện tích $\sqrt{2n}\cdot\sqrt\pi=\sqrt{2\pi n}$. Nhân với chiều cao của đỉnh, ta được

$$n!\sim\sqrt{2\pi n}\,\Bigl(\frac ne\Bigr)^n .$$

Đây là **công thức Stirling**. Dấu $\sim$ có nghĩa: lấy vế trái chia cho vế phải thì thương tiến tới $1$ khi $n$ lớn dần. Ở hai sườn xa đỉnh, cái bướu không còn giống quả chuông. Muốn chắc rằng điều đó không gây hại thì phải chứng minh bằng các chặn. Ở đây ta bỏ qua phần ấy và tạm công nhận. Nhưng ta tính được công thức tốt đến đâu.

| $n$ | $1$ | $2$ | $5$ | $10$ |
|---|---:|---:|---:|---:|
| $n!$ | 1 | 2 | 120 | 3 628 800 |
| Công thức | 0,922 | 1,919 | 118,02 | 3 598 696 |
| $n!$ chia cho công thức | 1,0844 | 1,0422 | 1,0168 | 1,0084 |

Tại $10$, công thức cho kết quả thiếu mất $30\,104$. Hiệu này thậm chí còn lớn lên theo $n$. Nhưng so với $n!$ thì hiệu ấy ngày càng nhỏ, và thương ở dòng cuối tiến tới $1$. Với $100$ cái giếng, công thức cho $9{,}32\cdot10^{157}$, còn số đúng bắt đầu bằng $9{,}33\cdot10^{157}$. Sai số chưa tới một phần nghìn, và con số viết vừa trong ô.

## Con đường đã đi

![Hình 6. Một diện tích, và ba cách vặn núm.](figs/06-vi.svg)

::: {.verse}
**Cỗ máy**

| Vặn tới ba, ra sáu,
| Đúng như đếm lúc đầu.
| Vặn tới một phần hai,
| Căn của pi từ đâu?
|
| Vặn tới mười, tới trăm,
| Bướu cao dần, cao mãi.
| Nhìn gần đỉnh mà xem:
| Quả chuông kia trở lại.
:::

Văn phòng cảm ơn bác và gửi nốt trang cuối. Trang ấy hỏi tổng tiền của một cái giếng mà giá không theo công thức nào. Chỉ có một danh sách giá đo được, mỗi mét một số, kèm dòng chữ đỏ: "Cần kết quả hôm nay, trước buổi trưa." Bác đào giếng nhìn hộp đồ, rồi nhìn đồng hồ. Khi chẳng có công thức nào thì làm thế nào?

## Bí mật toán học

> **Giai thừa là một diện tích.** Với $x>-1$, ta đặt
>
> $$x!=\int_0^\infty t^x\,e^{-t}\,dt .$$
>
> Khi đó $x!=x\cdot(x-1)!$ với $x>0$, và với số nguyên thì đây là giai thừa quen thuộc. Ngoài ra $\bigl(\frac12\bigr)!=\frac12\sqrt\pi$.
>
> **Ký hiệu thường dùng.** Phần lớn sách viết $\Gamma(x)=\int_0^\infty t^{x-1}e^{-t}\,dt$ với $x>0$. Đó là hàm gamma. Như vậy $\Gamma(n+1)=n!$ và $\Gamma\bigl(\frac12\bigr)=\sqrt\pi$.
>
> **Công thức Stirling.** Khi $n$ lớn,
>
> $$n!\sim\sqrt{2\pi n}\,\Bigl(\frac ne\Bigr)^n .$$

$\Gamma$ là chữ hoa gamma của tiếng Hy Lạp. Hàm gamma lệch đi $1$ so với giai thừa. Dấu $\sim$ chỉ nói về thương. Hiệu của hai vế vẫn có thể lớn dần. Chữ $t$ là biến lấy tích phân, còn $x$ đứng yên trong lúc ta cộng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $n!=\int_0^\infty t^ne^{-t}\,dt$ | Cỗ máy có núm chỉnh $n$ | Tính giai thừa mà không phải đếm |
| $\bigl(\frac12\bigr)!=\frac12\sqrt\pi$ | Ô số mười bốn | Một nửa quả chuông trở lại |
| Luật $x!=x\cdot(x-1)!$ | Tích phân từng phần | Biết một giá trị thì tính được mọi giá trị cách nó một số nguyên |
| Cái bướu ở $t=n$ | Ngọn đồi giống quả chuông | Biết $n!$ lớn cỡ nào |
| Công thức Stirling | $158$ chữ số trong một ô nhỏ | Giai thừa lớn với sai số tương đối nhỏ |

## Thử nghĩ xem

1. $\int_0^\infty t^4e^{-t}\,dt$ bằng bao nhiêu, và $\bigl(\frac72\bigr)!$ bằng bao nhiêu? Có thể dùng $\bigl(\frac52\bigr)!\approx3{,}3234$.
2. Vì sao $\bigl(-\frac12\bigr)!=\sqrt\pi$? Hãy dùng luật với $x=\frac12$. Diện tích có hữu hạn không, trong khi $\frac1{\sqrt t}$ cao vô hạn ở $0$?
3. Từ $n!$ đến $(n+1)!$, ta nhân với $n+1$. Hãy chia bước ấy làm hai nửa, ở giữa là $\bigl(n+\frac12\bigr)!$. Khi $n$ lớn, hai nửa bước nhân với hai số gần bằng nhau, nên mỗi số vào khoảng $\sqrt n$. (Với $n=100$, nửa bước đầu nhân với $10{,}037$.) Hãy viết $n!$ và $\bigl(n+\frac12\bigr)!$ thành tích và xem điều đó nói gì về $\frac21\cdot\frac23\cdot\frac43\cdot\frac45\cdot\frac65\cdot\frac67\cdots$

::: {.answers}
**Lời giải.** 1. $4!=24$. Và $\frac72\cdot3{,}3234\approx11{,}632$. 2. $\bigl(\frac12\bigr)!=\frac12\cdot\bigl(-\frac12\bigr)!$, nên giá trị cần tìm là $2\cdot\frac12\sqrt\pi=\sqrt\pi\approx1{,}772$. Có hữu hạn: gần $0$ diện tích dưới $\frac1{\sqrt t}$ là hữu hạn, còn ở xa đã có $e^{-t}$ lo. 3. Đi từng bước nguyên từ $\frac12$ lên, ta được $\bigl(n+\frac12\bigr)!=\bigl(\frac12\bigr)!\cdot\frac32\cdot\frac52\cdots\frac{2n+1}2$. Theo nửa bước, số này vào khoảng $\sqrt n\cdot n!$, mà $n!=\frac22\cdot\frac42\cdots\frac{2n}2$. Chia hai bên thì các mẫu số $2$ mất hết: $\bigl(\frac12\bigr)!\approx\sqrt n\cdot\frac23\cdot\frac45\cdots\frac{2n}{2n+1}$. Bây giờ bình phương hai vế. Vế trái là $\frac\pi4$. Vế phải là tích đã cho, tính đến $\frac{2n}{2n+1}$, nhân với $\frac n{2n+1}$. Thử với $n=2$ là thấy: $2\cdot\bigl(\frac23\cdot\frac45\bigr)^2=\bigl(\frac21\cdot\frac23\cdot\frac43\cdot\frac45\bigr)\cdot\frac25$. Thừa số cuối tiến tới $\frac12$. Vậy $\frac\pi4$ là một nửa của tích vô hạn, và tích tiến tới $\frac\pi2$. Rất chậm: sau $20$ thừa số mới được $1{,}534$, trong khi đích là $1{,}571$. Đây là **tích Wallis**.
:::

## Ghi chú lịch sử

**Stirling đã điền ô ấy.** Năm 1730 James Stirling in một cuốn sách về chuỗi và về các giá trị nằm giữa hai số hạng của một dãy. Một ví dụ của ông là dãy mà mỗi số hạng bằng số hạng trước nhân với số thứ tự của số hạng trước ấy, tức là dãy các giai thừa. Ông hỏi giá trị nằm chính giữa hai số hạng đầu, và tính được tới mười chữ số sau dấu phẩy. Đó chính là $\frac12\sqrt\pi$ của chúng ta. Cũng cuốn sách ấy có công thức cho giai thừa lớn, ngày nay mang tên ông.

*Nguồn: J. J. O'Connor và E. F. Robertson, "James Stirling", MacTutor.*

**Một người bạn giúp sức.** Cùng năm ấy, Abraham de Moivre biết rằng $n!$ lớn như $\sqrt n\,\bigl(\frac ne\bigr)^n$ nhân với một số cố định, nhưng chưa biết số ấy là gì. Stirling viết thư kể cho ông về kết quả của mình. Về sau de Moivre nói rằng ông đã dừng lại ở đó, cho tới khi "người bạn đáng kính và uyên bác" của ông tìm ra: số ấy là $\sqrt{2\pi}$, diện tích của một quả chuông.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Abraham de Moivre", MacTutor, và K. Conrad, "The Gaussian integral", University of Connecticut.*
