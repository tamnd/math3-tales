---
title: Ngăn trên cùng
form: 2
quote: "Bác ấy có bao giờ nhìn đâu. Thể nào cũng có ngày bác nắm nhầm đằng lưỡi, lúc ấy cả hai mới sáng mắt ra."
by: "Cái cưa trong ngăn trên cùng"
---

Hộp đồ nghề của bác đào giếng nặng hơn chính bác đào giếng. Bác vác hộp từ bến sông lên, và ở đoạn dốc cuối thì khó mà nói bác vác hộp hay hộp vác bác. Bác là một ông già nhỏ thó, trên mũ cắm một ngọn nến thắp sẵn, giữa trưa cũng thắp, phòng khi gặp hố. Bác đặt hộp xuống cạnh cái bơm nước đầu làng rồi hỏi ba điều: đất cứng cỡ nào, giếng sâu bao nhiêu, và trưa nay ăn gì.

Giáo sư Abel, người vẫn đi cùng cô bé Alice và cậu Oliver, đã đo đất và ghi vào một tờ phiếu. Càng sâu đất càng cứng: ở độ sâu $x$ mét, mức công là $x^2$ giờ cho một mét. Tại $1$ mét, mức ấy là $1$, tại $2$ mét là $4$, tại $3$ mét là $9$. Giếng phải sâu $3$ mét. Không chỗ nào tốn công giống chỗ nào, vậy đào cả giếng hết mấy giờ?

Bác đào giếng đọc tờ phiếu. Bác thò tay vào ngăn trên cùng, mắt chẳng buồn nhìn, lấy ra một món, xoay một vòng. "Chín," bác nói, rồi lại hỏi chuyện cơm trưa.

## Hai cuốn sách, một phép thử

Bác nói đúng, và Alice muốn biết vì sao. Số giờ công là diện tích dưới đường cong $x^2$ từ $0$ đến $3$, tức tích phân $\int_0^3x^2\,dx$. Cắt thành từng lớp mỏng rồi cộng lại thì mất cả ngày. Nhưng có một lối tắt, đã chứng minh ở Chương 11. Đạo hàm của một hàm cho biết hàm ấy thay đổi nhanh chậm ra sao tại mỗi điểm, tức là đồ thị dốc bao nhiêu ở đó. Nếu ta biết một hàm $F$ có đạo hàm bằng $f$ tại mọi điểm từ $a$ đến $b$ thì

$$\int_a^bf(x)\,dx=F(b)-F(a).$$

Hàm $F$ như thế gọi là một **nguyên hàm** của $f$. Với $x^2$ thì đó là $\frac{x^3}3$, và $\frac{27}3-\frac03=9$.

![Hình 1. Tờ phiếu của cái giếng đầu tiên. Diện tích dưới đường cong là số giờ công. Dụng cụ trong ngăn tìm ra ngay, khỏi phải cắt lớp.](figs/01-vi.svg)

Vậy mỗi dụng cụ là một cặp: hàm mà dụng cụ mở được, và hàm lấy ra được. Trong ngăn có những món sau.

| Mở được | Cho ra | Dùng ở đâu |
|---|---|---|
| $x^n$, với $n=0,1,2,\ldots$ | $\frac{x^{n+1}}{n+1}$ | với mọi $x$ |
| $x^r$, với mọi $r$ khác $-1$ | $\frac{x^{r+1}}{r+1}$ | với $x>0$ |
| $\frac1x$ | $\ln x$ | với $x>0$ |
| $e^x$ | $e^x$ | với mọi $x$ |
| $\sin x$ | $-\cos x$ | với mọi $x$ |
| $\cos x$ | $\sin x$ | với mọi $x$ |
| $\frac1{\cos^2x}$ | $\tan x$ | giữa $-\frac\pi2$ và $\frac\pi2$ |
| $\frac1{1+x^2}$ | $\arctan x$ | với mọi $x$ |
| $\frac1{\sqrt{1-x^2}}$ | $\arcsin x$ | giữa $-1$ và $1$ |
| $\ln x$ | $x\ln x-x$ | với $x>0$ |

Ở đây $\ln x$ là logarit tự nhiên, hàm ngược của $e^x$. Tương tự, $\arctan$ là hàm ngược của tang, còn $\arcsin$ là hàm ngược của sin.

Ai làm ra những món này, và lấy gì mà tin? Giáo sư có mang theo cuốn sách kia, cuốn ghi các quy tắc đạo hàm. Ta lấy hàm ở cột giữa, tính đạo hàm, rồi xem có ra lại cột đầu không. Dòng cuối trông lạ nhất. Theo quy tắc đạo hàm của tích, $x\ln x$ có đạo hàm $1\cdot\ln x+x\cdot\frac1x$, tức là $\ln x+1$. Bớt đi đạo hàm của $x$, bằng $1$, thì còn lại $\ln x$, đúng như phải có.

Chỉ cần có thế. Nguyên hàm có thể do tính toán, do đoán mò, hay do nằm mơ mà ra, phép thử không hỏi đến gốc gác. Nhưng tìm thì khó hơn thử. Sách đạo hàm có quy tắc cho mọi tích, cho mọi hàm nằm trong một hàm khác, và các quy tắc ấy lúc nào cũng dùng được. Vài quy tắc có thể đọc ngược, lát nữa ta sẽ làm, nhưng khi đọc ngược thì không quy tắc nào dùng được cho mọi tờ phiếu. Ta phải tự nhìn ra dòng nào trong sách đã sinh ra hàm trên phiếu.

![Hình 2. Dụng cụ nào cũng có hai chiều. Sang phải là đi tìm nguyên hàm. Sang trái là tính đạo hàm, và đó là phép thử.](figs/02-vi.svg)

::: {.verse}
**Bài hát của ngăn trên cùng**

| Chẳng cần hỏi bạn từ đâu,
| Ai đưa bạn đến, trước sau thế nào.
| Tôi xoay ngược lại xem sao,
| Nếu ra đúng phiếu, xin chào bạn ngay.
| Mời nằm một góc ngăn này,
| Cùng bao bạn cũ từ nay chung nhà.
| Ví bằng thử mãi chẳng ra,
| Thì xin tạm biệt, đường xa bạn về.
:::

## Bữa trưa lúc hai rưỡi

Giếng tiếp theo chỉ sâu một mét, trong đất sét, với mức công $e^{2x}$ giờ cho một mét. Lần này Oliver được chọn dụng cụ. Cậu lấy món dành cho $e^x$, đặt $2x$ vào, và được $e^2-e^0\approx6{,}39$ giờ. Tám giờ sáng bắt đầu đào, nên cậu dặn nhà bếp dọn cơm lúc hai rưỡi.

Mười một giờ mười hai phút, bác đào giếng trèo lên khỏi cái giếng đã xong, ngồi vào chiếc bàn còn trống trơn, tay cầm sẵn cái thìa. Bác cầm như thế đến tận hai rưỡi.

Hỏng ở đâu? Cứ xoay ngược kết quả lại. Theo quy tắc đạo hàm của hàm hợp, đạo hàm của $e^{2x}$ là $2e^{2x}$, vì $2x$ ở bên trong chạy nhanh gấp đôi $x$ nên kéo thêm hệ số $2$. Kết quả gấp đôi hàm trên phiếu. Vậy chỉ được lấy một nửa:

$$\int_0^1e^{2x}\,dx=\frac{e^2-e^0}2\approx3{,}19 .$$

Nhìn hình cũng thấy. Đường $e^{2x}$ từ $0$ đến $1$ chính là đường $e^x$ từ $0$ đến $2$ bị ép lại còn một nửa bề ngang. Chiều cao vẫn vậy, còn dải nào cũng hẹp đi một nửa.

![Hình 3. Cao như nhau, ngang chỉ một nửa. Diện tích còn một nửa, số giờ cũng thế.](figs/03-vi.svg)

Quy tắc chung cho mọi hàm có bên trong là $ax+b$, với $a$ khác $0$: nếu $f$ có nguyên hàm $F$ thì $f(ax+b)$ có nguyên hàm $\frac1aF(ax+b)$. Chẳng hạn $\cos(3x+1)$ cho ra $\frac13\sin(3x+1)$.

## Hàm có bạn đi kèm

Tờ phiếu thứ ba ghi $\frac x{1+x^2}$, sâu một mét. Bên trong bây giờ là $1+x^2$. Đồ thị của hàm này không thẳng, và đạo hàm là $2x$ chứ không phải một con số cố định. Nhưng thử nhìn lên trên vạch phân số: có một chữ $x$ đứng đó. Hàm này đã dắt theo đạo hàm của phần bên trong, hay ít ra là một nửa.

Thế là dùng được một món rút ra từ quy tắc hàm hợp. Nếu $g(x)$ là một hàm dương thì $\ln g(x)$ có đạo hàm $\frac{g'(x)}{g(x)}$. Với $g(x)=1+x^2$, đó là $\frac{2x}{1+x^2}$, gấp đôi hàm trên phiếu. Vậy lấy một nửa:

$$\int_0^1\frac x{1+x^2}\,dx=\frac{\ln2-\ln1}2\approx0{,}347 .$$

Lũy thừa cũng có thể có bạn đi kèm. Trong $x^2\sqrt{1+x^3}$, phần bên trong $1+x^3$ có đạo hàm $3x^2$, mà $x^2$ đang đứng ngay cạnh căn. Căn cũng là lũy thừa, $\sqrt u=u^{1/2}$, và theo dòng thứ hai của bảng thì cho ra $\frac23u^{3/2}$. Ta thử $\frac23(1+x^3)^{3/2}$. Xoay ngược lại, ta được $3x^2\sqrt{1+x^3}$, gấp ba hàm trên phiếu. Vậy chỉ lấy một phần ba, mà $\frac13\cdot\frac23=\frac29$. Nguyên hàm là $\frac29(1+x^3)^{3/2}$. Từ $0$ đến $2$ ta được $\frac29(27-1)=\frac{52}9\approx5{,}78$.

| Trên phiếu | Bên trong $g$ | Đạo hàm của $g$ | Bạn đi kèm | Cho ra |
|---|---|---|---|---|
| $\frac x{1+x^2}$ | $1+x^2$ | $2x$ | có $x$, được một nửa | $\frac12\ln(1+x^2)$ |
| $x^2\sqrt{1+x^3}$ | $1+x^3$ | $3x^2$ | có $x^2$, được một phần ba | $\frac29(1+x^3)^{3/2}$ |
| $\sqrt{1+x^3}$ | $1+x^3$ | $3x^2$ | không có | món này không mở được |

Thiếu một con số thì không sao, vì hệ số cố định được phép đưa ra trước dấu tích phân. Nhưng dòng cuối thiếu hẳn $x^2$. Không thể tự nhân thêm $x^2$ rồi chia lại ở ngoài dấu tích phân, vì ở mỗi độ sâu, $x^2$ lại là một số khác.

## Một giếng, hai hóa đơn

Giếng thứ tư sâu $1{,}5$ mét, mức công $2\sin x\cos x$. Alice coi $\sin x$ là phần bên trong, có $\cos x$ đi kèm, và được $\sin^2x$. Oliver coi $\cos x$ là phần bên trong, đạo hàm của nó là $-\sin x$, và được $-\cos^2x$. Người này đem đáp số của người kia ra thử bằng sách của giáo sư, lòng thầm mong có lỗi. Cả hai đáp số đều đạt.

| | Tại $0$ | Tại $1{,}5$ | Hiệu |
|---|---:|---:|---:|
| Alice, $\sin^2x$ | 0,000 | 0,995 | 0,995 |
| Oliver, $-\cos^2x$ | −1,000 | −0,005 | 0,995 |

Vì $\sin^2x+\cos^2x=1$ nên ở độ sâu nào hàm của Alice cũng cao hơn hàm của Oliver đúng $1$. Hóa đơn lấy hiệu của hai giá trị, và số $1$ ấy bị trừ mất. Hai nguyên hàm bất kỳ của cùng một hàm trên cùng một khoảng đều như vậy. Hiệu của chúng có đạo hàm bằng $0$ ở khắp nơi, mà vật lúc nào cũng có vận tốc $0$ thì đứng yên một chỗ. Vậy chúng chênh nhau một số cố định. Người ta viết thêm $+C$ sau nguyên hàm để nhớ đến số ấy.

![Hình 4. Hai đáp số, đường này cao hơn đường kia đúng 1. Từ miệng giếng xuống đáy, cả hai tăng như nhau.](figs/04-vi.svg)

## Chỗ ngăn kéo chịu thua

Dưới chỗ đào thứ năm có một vỉa đá mỏng, và giáo sư lấy vỉa đá làm mốc: phía trên vỉa thì $x$ âm, phía dưới thì $x$ dương. Càng gần vỉa đá đất càng cứng, và tờ phiếu ghi $\frac1{x^2}$ giờ cho một mét. Dụng cụ là $-\frac1x$, vì ở cả hai bên đạo hàm của nó đều là $\frac1{x^2}$. Từ $-2$ đến $-1$, ta được $1-\frac12=\frac12$ giờ, và từ $1$ đến $2$, ta được $-\frac12+1=\frac12$ giờ.

Giếng phải đào từ $-1$ đến $1$. Oliver đặt hai số ấy vào, được $-1-1=-2$, vậy là bác đào giếng còn phải trả lại hai giờ. Mét nào cũng tốn công, tổng không thể âm được. Nhưng tại $0$ dụng cụ không có giá trị, và $\frac1{x^2}$ cũng vậy: gần vỉa đá, đường cong vọt lên không có điểm dừng. Quy tắc đòi $F'=f$ tại mọi điểm từ $a$ đến $b$, mà tại $0$ thì điều ấy không đúng. Dụng cụ dùng được cho từng bên, còn vắt ngang qua thì không.

Với $\frac1x$ cũng thế. Khi $x$ âm, dụng cụ là $\ln(-x)$, vì đạo hàm của hàm này là $\frac{-1}{-x}=\frac1x$. Gộp cả hai bên, người ta viết $\ln|x|$, trong đó **giá trị tuyệt đối** $|x|$ là số $x$ bỏ dấu đi: $|-3|=3$ và $|3|=3$.

![Hình 5. Bên trái và bên phải đều có dụng cụ. Không được tính một hóa đơn vắt qua chỗ đứt ở số 0.](figs/05-vi.svg)

Rồi đến tờ phiếu ghi $e^{-x^2}$. Bàn tay thò vào ngăn, sờ soạng một hồi lâu, rồi trở ra tay không. Diện tích thì có thật: đường cong không đứt chỗ nào, và cắt lớp mỏng từ $0$ đến $1$ thì được khoảng $0{,}747$. Diện tích từ $0$ đến $x$ còn là một nguyên hàm hẳn hoi, như Chương 11 đã chỉ ra. Nhưng không có công thức nào cho nguyên hàm ấy, nếu chỉ được ghép từ những hàm ta quen: lũy thừa, căn, $e^x$, $\ln x$, sin, cosin và các hàm ngược của chúng. Với $\frac{\sin x}x$ và $\frac1{\ln x}$ cũng thế. Điều này đã được chứng minh từ thế kỷ mười chín, ở đây ta tạm công nhận. Ai tìm lâu hơn cũng không ra.

## Con đường đã đi

![Hình 6. Các câu hỏi dành cho một tờ phiếu. Mỗi câu là một ngã rẽ.](figs/06-vi.svg)

::: {.verse}
**Mặt trong nắp hộp**

| Bên trong đường thẳng, ai ơi,
| Đem chia hệ số, kẻo thời gấp đôi.
| Đạo hàm đứng sẵn kia rồi,
| Dùng ngay công thức, khỏi ngồi nghĩ lâu.
| Hai hàm chênh một, chớ rầu,
| Đem trừ hai mức, giá đâu khác gì.
| Gặp nơi đứt đoạn, nhớ ghi:
| Làm riêng từng phía, đừng đi băng bừa.
:::

Tờ phiếu cuối ngày ghi $\frac{5x+1}{(x-1)(x+2)}$, từ $2$ đến $4$ mét. Lần này bác đào giếng không với tay vào ngăn. Bác soi tờ phiếu trước ngọn nến, lật qua lật lại, rồi miết ngón cái dọc vạch phân số. Bác bảo cái này vốn không phải một mảnh liền. Làm sao nhìn ra một phân số đã được dán ở chỗ nào?

## Bí mật toán học

> **Nguyên hàm.** Nếu $F'=f$ trên một khoảng chứa $a$ và $b$, và $f$ liên tục trên khoảng đó, thì $\int_a^bf(x)\,dx=F(b)-F(a)$. Hai nguyên hàm bất kỳ của $f$ trên cùng một khoảng chênh nhau một hằng số.
>
> **Ba quy tắc**, mỗi quy tắc dùng trên một khoảng mà mọi hàm đều có nghĩa và $F'=f$:
>
> - Bên trong là đường thẳng: $f(ax+b)$ có nguyên hàm $\frac1aF(ax+b)$, nếu $a\ne0$.
> - Logarit: $\frac{g'}g$ có nguyên hàm $\ln|g|$, nếu $g$ không bằng $0$ ở đâu cả.
> - Lũy thừa: $g^r\,g'$ có nguyên hàm $\frac{g^{r+1}}{r+1}$, nếu $r\ne-1$ và $g>0$. Với $r=1,2,3,\ldots$ thì $g$ mang dấu gì cũng được.
>
> **Tạm công nhận (Liouville).** $e^{-x^2}$, $\frac{\sin x}x$ và $\frac1{\ln x}$ đều có nguyên hàm, nhưng không nguyên hàm nào viết được thành công thức theo các hàm sơ cấp.

Dấu phẩy trong $F'$ chỉ đạo hàm, còn $|g|$ là giá trị tuyệt đối của $g$. Mỗi quy tắc là một dòng của sách đạo hàm đọc từ phải sang trái, và cả ba đều từ quy tắc đạo hàm của hàm hợp mà ra. Cụm từ "trên một khoảng" chính là điều kiện mà Oliver bỏ quên ở vỉa đá.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nguyên hàm | Dụng cụ xoay ngược lại để thử | Có diện tích từ hai giá trị |
| Bên trong là đường thẳng | Cùng một đường cong, ép còn nửa bề ngang | Chia cho hệ số $a$ |
| Bạn đi kèm | Chữ $x$ đứng trên $1+x^2$ | Nhìn quy tắc hàm hợp từ phía sau |
| $+C$ | Hai đường cong cách nhau đúng $1$ | Hai đáp số đúng, một hóa đơn |
| Không có công thức | Bàn tay trở ra tay không | Biết lúc nào nên thôi tìm |

## Thử nghĩ xem

1. Món nào mở được $\frac1{1+4x^2}$, và diện tích từ $0$ đến $\frac12$ là bao nhiêu?
2. Oliver bảo trong ngăn không có $\tan x$. Bạn có mở được không? Hãy viết nó thành $\frac{\sin x}{\cos x}$.
3. Alice muốn dùng quy tắc bạn đi kèm cho $\sqrt{1+x^3}$. Cô viết $\frac1{3x^2}\cdot3x^2\sqrt{1+x^3}$ rồi đưa $\frac1{3x^2}$ ra ngoài. Phép thử cho biết kết quả sai. Cô đã phạm quy tắc đạo hàm nào?

::: {.answers}
**Lời giải.** 1. Đây là $\frac1{1+u^2}$ với bên trong $u=2x$. Vậy nguyên hàm là $\frac12\arctan(2x)$, và diện tích là $\frac12\arctan1=\frac\pi8\approx0{,}393$. 2. Dưới mẫu là $\cos x$, có đạo hàm $-\sin x$. Vậy $-\ln|\cos x|$ là một nguyên hàm, trên từng khoảng mà $\cos x$ khác $0$. 3. Quy tắc đạo hàm của tích. Khi xoay ngược $\frac1{3x^2}\cdot\frac23(1+x^3)^{3/2}$, thừa số đầu cũng thay đổi và sinh thêm một số hạng. Chỉ hệ số cố định mới được đưa ra ngoài.
:::

## Ghi chú lịch sử

**Chứng minh rằng tìm mãi cũng không thấy.** Trong hai năm 1832 và 1833, Joseph Liouville đặt câu hỏi: khi nào tích phân của một hàm đại số lại là hàm đại số? Sau bốn bài báo về chuyện này, ông chuyển sang câu hỏi rộng hơn: tích phân nào viết được "dưới dạng hữu hạn", tức là bằng một công thức từ các hàm quen thuộc? Lúc đầu ông chưa biết các công trình của Abel, nhà toán học người Na Uy, chỉ trùng họ với giáo sư của chúng ta. Về sau ông dùng lại nhiều ý của Abel. Ví dụ nổi tiếng nhất ngày nay là $e^{-x^2}$, hàm không có công thức như thế. Người biết giải tích và một ít đại số đã có thể đọc một chứng minh. Vậy bàn tay trong ngăn kéo trở ra tay không là có lý do.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Joseph Liouville", MacTutor; B. Conrad, "Impossibility theorems for elementary integration", Đại học Stanford.*
