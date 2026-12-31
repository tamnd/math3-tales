---
title: Cuộc đua trên tường
form: 2
quote: "Tớ chỉ nghỉ một lát thôi. Dẫn xa thế này thì thua làm sao được."
by: "Oliver, lúc mười hai giờ mười lăm đêm"
---

Tám giờ tối, Oliver cược đĩa bánh pudding của mình với vòi thứ nhất. Đến tám giờ mười, cậu đã dẫn trước chín mươi sáu chữ số.

Cuộc đua diễn ra trên tường gạch, vì cả thế giới không đủ nước cho cuộc đua này. Một bên là $e^x$, số lít của vòi thứ nhất sau $x$ phút. Bên kia là $x^{100}$, tức là số $x$ nhân với chính số ấy một trăm lần, và đó là tay đua của Oliver. Bác thợ ống nước treo cho mỗi bên một bảng đếm. Biết trước là các con số sẽ rất dài, bác chỉ cho bảng ghi xem mỗi số có bao nhiêu chữ số.

## Dẫn trước rất lâu

Phút đầu tiên trông không ổn cho cậu. $1^{100}$ nhân bao nhiêu lần cũng chỉ là 1, trong khi vòi đã được 2,7. Rồi chừng nửa giây sau, tay đua của cậu vượt lên. Đến phút thứ 2, cậu có một số dài 31 chữ số. Vòi thì có 7,39 lít, tức là một chữ số.

| Phút | Số chữ số của $x^{100}$ | Số chữ số của $e^x$ |
|---:|---:|---:|
| 2 | 31 | 1 |
| 10 | 101 | 5 |
| 100 | 201 | 44 |
| 500 | 270 | 218 |
| 720 | 286 | 313 |
| 1000 | 301 | 435 |

Ở phút thứ 10, số của cậu là số 1 kèm một trăm số 0. Đến nửa đêm, cậu có 239 chữ số, vòi có 105. Oliver đi ngủ, trong túi giắt sẵn cái thìa. Bạn hãy lấy tay che hai dòng cuối của bảng. Nhìn như thế, hầu như ai cũng sẽ đi ngủ.

![Hình 1. Số chữ số của hai bên. Tay đua vọt lên ngay từ đầu rồi hầu như dậm chân tại chỗ. Vòi thì cứ một nhịp mà đi.](figs/01-vi.svg)

::: {.verse}
**Cuộc đua đêm**

| Tám giờ mười đã bỏ xa,
| Nửa đêm vẫn nhất, thế là ngủ thôi.
| Trong mơ có bánh đầy nồi,
| Sáu giờ bốn bảy, cái vòi vượt lên.
:::

## Bảng đếm nói gì

Tám giờ sáng là phút thứ 720, vòi đã hơn 27 chữ số. Chuyện ấy xảy ra lúc nào, và từ tối hôm trước có biết được không?

So hai số dài 280 chữ số thì khó. So logarit của hai số thì không. Logarit luôn tăng, như ta đã thấy hai truyện trước, nên bên nào có số lớn hơn thì cũng có logarit lớn hơn. Với vòi, đó là $\ln(e^x)=x$. Với tay đua, đó là $\ln(x^{100})=100\ln x$. Cuộc đua của hai số khổng lồ hóa ra là cuộc đua giữa $x$ và $100\ln x$.

Suốt đêm, mỗi phút vòi tiến thêm 1. Tay đua thì mỗi phút tiến thêm $\frac{100}x$, vì đó là đạo hàm của $100\ln x$. Ở phút 10 là 10, ở phút 100 là 1, ở phút 500 chỉ còn một phần năm. Vậy đến phút 100 khoảng cách còn tăng, từ đó trở đi thì giảm. Khoảng cách hết sạch ở phút 647,28, tức là 6 giờ 47 sáng.

![Hình 2. Logarit của hai bên. Khoảng cách lớn nhất ở phút 100. Hai đường gặp nhau ở phút 647,28.](figs/02-vi.svg)

Cũng nhờ thế ta biết tay đua không bao giờ đuổi kịp lại. Từ phút 200 trở đi, mỗi phút cậu ta tiến chưa được một nửa, còn vòi tiến 1. Phút nào cũng mất hơn một nửa, cứ thế mãi, thì dẫn trước bao nhiêu cũng không đủ.

## Cái ống quyết định

Bác thợ muốn nhìn tận sau bức tường. Bác lấy trước một tay đua nhỏ hơn, $x^3$. Tay này dẫn trước từ phút 1,86 đến phút 4,54, rồi vòi vượt qua. Trong hàng ống có một ống tự mình quyết định được cuộc đua, đó là ống có số kế tiếp, ống số 4. Ống này góp $\frac{x^4}{24}$ lít. Cả cái vòi thì nhiều hơn riêng ống ấy, nên

$$
\frac{x^3}{e^x}<\frac{x^3}{x^4/24}=\frac{24}{x}.
$$

Ở phút 2400, tay đua có chưa đến một phần trăm số lít của vòi, ở phút 24 000 thì chưa đến một phần nghìn. Thương dần về 0.

![Hình 3. Một cuộc đua nhỏ: mũ ba dẫn trước chưa đầy ba phút.](figs/03-vi.svg)

Với mũ một trăm thì đó là ống số 101. Ống này mảnh đến mức mắt thường không thấy, vì phải chia cho $101!$, một số dài 160 chữ số. Nhưng $101!$ đứng yên, còn $x$ thì không:

$$
\frac{x^{100}}{e^x}<\frac{101!}{x}.
$$

Rồi cuối cùng thương này nhỏ bao nhiêu tùy ý. *Bạn đưa lũy thừa nào vào cuộc đua thì sau bức tường cũng có một ống với số mũ hơn một bậc.* Vậy vòi thắng cả $x^{1000}$, thắng cả mũ một triệu. Ta viết

$$
\lim_{x\to\infty}\frac{x^n}{e^x}=0\qquad\text{với } n=0,1,2,\ldots
$$

Ước lượng bằng một ống là ước lượng thô. Ước lượng ấy chỉ nói rằng vòi thắng, còn nếu hỏi giờ thì sẽ báo một giờ trễ hơn nhiều. Các ống khác cũng góp sức, nên đến phút 647 mọi chuyện đã xong.

Người viết chương trình máy tính sống nhờ điều này. So sánh 100 thị trấn từng đôi một cần chừng $100^2$ bước, tức mười nghìn bước, máy làm xong khi ta chưa kịp nhấc ngón tay khỏi phím. Còn muốn thử mọi cách chọn ra một nhóm trong 100 thị trấn thì cần $2^{100}$ bước. Mỗi giây một tỉ bước thì cũng mất hơn 40 nghìn tỉ năm. Lũy thừa của cỡ bài toán thì còn chờ được. Lũy thừa *có số mũ là cỡ bài toán* thì không.

## Cũng cuộc đua ấy, nhìn trong gương

Trong vụ cược thứ nhất còn giấu vụ cược thứ hai. Những tay chậm chạp so với nhau thì sao: logarit và một cái căn? Ta lấy cái căn chậm nhất có sẵn đây, $x^{0{,}01}$, tức là căn bậc một trăm của $x$. Trông như chẳng hề nhúc nhích.

| $x$ | $\ln x$ | $x^{0{,}01}$ |
|:---|---:|---:|
| 10 | 2,3 | 1,02 |
| $10^{100}$ | 230,3 | 10 |
| $10^{281}$ | 647,0 | 645,7 |
| $10^{300}$ | 690,8 | 1000 |

Lại có một bên dẫn trước lâu đến vô lí rồi thua. Mà con số 647 cũng lại xuất hiện. Không phải tình cờ đâu. Viết $x=e^t$. Khi đó $\ln x$ là $t$, còn căn bậc một trăm của $x$ là $e^{t/100}$. Vậy ta đang so $t$ với $e^{t/100}$, hay nếu nâng cả hai lên mũ một trăm thì là so $t^{100}$ với $e^t$. Đó là cuộc đua của Oliver, nhìn trong gương. Vì thế ta biết ai thắng. *Logarit thua mọi lũy thừa có số mũ dương, dù số mũ nhỏ đến đâu:*

$$
\lim_{x\to\infty}\frac{\ln x}{x^a}=0\qquad\text{với mỗi } a>0 .
$$

![Hình 4. Cuộc đua trong gương. Trục ngang ghi số chữ số 0 của x. Căn vượt logarit ở khoảng 281.](figs/04-vi.svg)

Ở đầu bên kia, gần 0, hai bên cũng giằng co. Trong tích $x\ln x$, thừa số $x$ kéo về 0, còn logarit kéo xuống sâu không đáy. Ai thắng? Tại 0,1 tích là −0,230, tại 0,01 là −0,046, tại 0,001 là −0,007. Bên $x$ thắng, vì khi viết $x=\frac1y$ thì tích là $-\frac{\ln y}{y}$, lại đúng là cuộc đua trong gương.

Điều đó cho ta biết thêm về $x^x$, tức là $\exp(x\ln x)$. Khi $x$ dần về 0 thì số mũ $x\ln x$ dần về 0, nên $x^x$ dần về $\exp0=1$: 0,794, rồi 0,955, rồi 0,993. Nhưng hãy cẩn thận. Chớ vội kết luận rằng "0 mũ 0" lúc nào cũng là 1. Trong $x^{1/\ln x}$, cơ số cũng dần về 0, số mũ cũng dần về 0 vì $\ln x$ xuống sâu không đáy. Thế mà lũy thừa này luôn bằng $\exp\left(\frac{1}{\ln x}\cdot\ln x\right)=e$. Kết quả tùy ở chỗ bên nào chạy nhanh hơn.

![Hình 5. Đường cong x mũ x ở giữa 0 và 1. Khi x dần về 0, đường cong lại leo lên tới 1.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Một cuộc đua, nhìn theo ba cách.](figs/06-vi.svg)

::: {.verse}
**Hơn một bậc**

| Bạn cử mũ một trăm,
| Hay mũ nghìn cũng mặc.
| Sau tường luôn có ống
| Số mũ hơn một bậc.
|
| Ống ấy mảnh như tơ,
| Cả đêm cười cũng được.
| Nhưng khi trời hửng sáng,
| Ống đã ở phía trước.
:::

Tám giờ sáng, Oliver cầm thìa đi xuống. Bác thợ đã ăn đĩa bánh từ lúc 6 giờ 48 và lại đang đứng trước bức tường, bên vòi thứ ba. Bác vặn tay vòi ấy sang phải, tay vặn của vòi thứ tư cũng xoay theo. Bác vặn vòi thứ tư trở lại, vòi thứ ba cũng đi cùng. Sau lớp gạch có một sợi xích nối hai vòi với nhau. Vòi kiểu gì mà không ai mở riêng được một cái thế này?

## Bí mật toán học

> **Vòi thắng mọi lũy thừa.** Với mỗi số nguyên $n\ge0$: $\displaystyle\lim_{x\to\infty}\frac{x^n}{e^x}=0$.
>
> **Logarit thua mọi lũy thừa.** Với mỗi số thực $a>0$: $\displaystyle\lim_{x\to\infty}\frac{\ln x}{x^a}=0$ và $\displaystyle\lim_{x\to0^+}x^a\ln x=0$.
>
> **Lũy thừa là một giới hạn.** Với mỗi số thực $x$: $\displaystyle\lim_{n\to\infty}\left(1+\frac xn\right)^n=e^x$.

Cách đọc các ký hiệu: $\lim_{x\to\infty}$ đọc là "giới hạn khi $x$ tiến ra vô cực", còn $x\to0^+$ nghĩa là $x$ tiến về 0 từ bên phải, qua các số dương.

Chứng minh cho mỗi $n$ vẫn dùng cái ống ấy: với $x>0$ mọi số hạng của $e^x$ đều dương, nên $e^x>\frac{x^{n+1}}{(n+1)!}$ và $\frac{x^n}{e^x}<\frac{(n+1)!}{x}$. Với logarit, ta đặt $x=e^{t/a}$. Khi đó $\frac{\ln x}{x^a}=\frac{t}{a\,e^t}$, và thương này dần về 0 theo trường hợp $n=1$.

Dòng thứ ba là chuyện món tiền ở Chương 3, được cộng lãi làm $n$ phần nhỏ. Với $x\ne0$, logarit của món tiền là $n\ln\left(1+\frac xn\right)=x\cdot\frac{\ln(1+h)-\ln1}{h}$ với $h=\frac xn$. Thương cuối cùng dần về đạo hàm của $\ln$ tại 1, tức là 1. Vậy logarit dần về $x$, còn món tiền dần về $e^x$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\frac{x^n}{e^x}\to0$ | Tay đua ngủ, vòi thì không | Biết về lâu dài số hạng nào quyết định |
| Lý do | Sau tường có ống hơn một bậc | Một số hạng cũng đủ để ước lượng |
| Lấy logarit | Bảng đếm thay cho số khổng lồ | So sánh những số dài 280 chữ số |
| $\frac{\ln x}{x^a}\to0$ | Cũng cuộc đua ấy, trong gương | Logarit chậm hơn mọi cái căn |
| $x\ln x\to0$ tại 0 | Hai bên kéo, $x$ khỏe hơn | Những giới hạn như $x^x\to1$ |
| "Rốt cuộc" | 6 giờ 47 sáng | Bảng số mở đầu đẹp chưa chứng minh được gì |

## Thử nghĩ xem

1. Oliver muốn gỡ. Cậu cho $x^{100}$ đấu với đám bọt chậm $1{,}01^x$, bánh răng chỉ là $\ln1{,}01$, khoảng 0,00995. Ai thắng, và có phải chứng minh lại từ đầu không?
2. Trong một thùng có 100 vé, một vé trúng, bốc xong lại bỏ vào. Oliver bốc 100 lần và bảo: "Thế thì tớ phải trúng." Xác suất cậu không trúng lần nào là $\left(1-\frac1{100}\right)^{100}$. Số này khoảng bao nhiêu, và dính dáng gì đến $e$?
3. Vì sao $x^{100}$ vẫn thua, dù *cho đến phút 100* phút nào tay đua cũng tiến nhiều hơn vòi?

::: {.answers}
**Lời giải.** 1. Bọt lại thắng. Đặt $t=0{,}00995x$ thì $1{,}01^x=e^t$, còn $x^{100}$ bằng một số cố định nhân với $t^{100}$. Một số cố định không cứu được tay đua. Có điều lâu hơn: sau khoảng 117 300 phút, tức là 81 ngày, bọt mới vượt lên. 2. Khoảng 0,366, còn $e^{-1}$ là 0,368. Đó là công thức $\left(1+\frac xn\right)^n\to e^x$ với $x=-1$. Cứ ba lần chơi thì có hơn một lần cậu ra về tay không. 3. Phần dẫn trước giành được trong 100 phút là một số cố định, 360,5 nếu tính bằng logarit. Sau đó phút nào cậu ta cũng mất bớt, từ phút 200 thì mất hơn một nửa mỗi phút. Dẫn trước một khoảng cố định thì rồi cũng hết, nếu cứ mất mãi như thế.
:::

## Ghi chú lịch sử

**Tên cho một trăm số 0.** Con số Oliver có ở phút thứ 10 được gọi là googol. Nhà toán học Mỹ Edward Kasner nhờ cháu trai chín tuổi đặt tên cho số ấy. Cậu bé tin chắc số này không phải vô hạn, vậy thì phải có tên. Cậu còn đề nghị một số lớn hơn nữa là "googolplex": viết số 1, rồi viết số 0 cho đến khi nào mệt thì thôi. Kasner không theo cách ấy, vì mỗi người mệt vào một lúc khác nhau. Trong cuốn sách năm 1940 của ông, googolplex có một googol số 0. Tên của trang tìm kiếm Google là do viết sai chữ googol.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Edward Kasner", MacTutor History of Mathematics, Đại học St Andrews.*
