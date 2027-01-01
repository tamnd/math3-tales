---
title: Để đồng hồ ở nhà
form: 2
quote: "Quãng đường lúc nào cũng vậy. Chỉ có tôi là mỗi hôm một khác."
by: "Bác Barsev, khi bị hỏi sao đến muộn thế"
---

"Một tiếng," bác Barsev nói. "Bốn phút," cậu bé đi xe thư nói. Alice chỉ vừa hỏi đường đến mạch nước xa bao nhiêu.

Hai người có thể cãi nhau đến tối, mà cả hai đều đúng. Bác Barsev đi với con la Perhaps thì mất một tiếng. Xe thư có một con la non chưa biết nghĩ ngợi là gì, và nó chạy nước kiệu hết con đường ấy trong bốn phút. Thế thì xa bao nhiêu?

Oliver định giải quyết chuyện này bằng khoa học. Cậu buộc chiếc đồng hồ báo thức của nhà ga vào yên của Perhaps rồi cho đi. Đồng hồ đã cũ, thích lúc nào thì reo lúc ấy. Đi được mười phút thì nó reo. Perhaps nghe tiếng chuông, tưởng đã ba giờ, liền ngồi xuống đợi yến mạch. Mười phút sau Perhaps hết hy vọng, lại đi tiếp. Đến phút thứ bốn mươi thì chuông reo lần nữa. Perhaps đến mạch nước sau đúng một tiếng. "Tôi đã bảo mà," bác Barsev nói. "Lần nào chẳng ngồi xuống hai bận. Cần gì đến đồng hồ."

## Hai bảng giờ

Alice đã trải một sợi dây dọc theo con đường, hết dây lại trải tiếp, qua đủ mọi khúc quanh, và đếm được $600$ mét. Với mỗi con la, cô ghi lại sau bao nhiêu phút thì đã đi được bao nhiêu mét.

| Phút | 0 | 4 | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Perhaps mang đồng hồ, mét | 0 | 60 | 150 | 150 | 300 | 450 | 450 | 600 |
| Con la của xe thư, mét | 0 | 600 | | | | | | |

Sau bốn phút, con la này đã đến nơi, còn con la kia mới bắt đầu. Rồi Alice hỏi theo chiều ngược lại: mỗi con la đến mét này vào phút thứ mấy?

| Ở mét thứ | 0 | 150 | 300 | 450 | 600 |
|---|---:|---:|---:|---:|---:|
| Perhaps, phút thứ | 0 | 10 đến 20 | 30 | 40 đến 50 | 60 |
| Con la của xe thư, phút thứ | 0 | 1 | 2 | 3 | 4 |
| Ở đó nhìn thấy | nhà ga | cây thông cong | tảng đá trắng | cánh cổng | mạch nước |

![Hình 1. Một con đường dài 600 mét, cứ 150 mét có một cái cọc. Bên trên là số phút của Perhaps, bên dưới là số phút của xe thư.](figs/01-vi.svg)

Hãy nhìn hàng cuối. Hàng này giống nhau cho cả hai con la. Ở mét thứ $300$ có một tảng đá trắng, và nó vẫn ở đó với con la chậm, với con la nhanh, với con la đang ngồi, và cả trong đêm khi chẳng có ai đi qua. Số phút thuộc về một chuyến đi. Số mét thuộc về con đường.

"Vậy thì ta bỏ đồng hồ ra," Alice nói. Bác Barsev tháo nó xuống. Bác đã muốn làm việc ấy từ lâu.

## Mốc thay cho giờ

Ở bài 3.1 ta nói rằng đường cong là một quy tắc cho biết vị trí ứng với mỗi con số, và con số ta dùng là thời gian. Nhưng không ai bắt phải dùng thời gian. Hãy lấy số $s$ là số mét đã nằm lại phía sau ta trên đường. Với mỗi $s$ từ $0$ đến $600$ có đúng một chỗ. Số $s$ này được gọi là **tham số độ dài cung**. "Cung" chỉ là tên gọi của một mẩu đường cong.

Ai đi sao cho chính $s$ là đồng hồ thì cứ mỗi đơn vị thời gian đi được một mét. Tốc độ lúc nào cũng là $1$: một mét đường cho mỗi mét đường. Nghe như nói đùa, nhưng được lợi chính là ở chỗ ấy. Chuyện đi nhanh hay chậm không còn nữa, chỉ còn lại con đường.

![Hình 2. Số mét đã đi theo số phút. Với Perhaps, đường vẽ có hai bậc nằm ngang, với xe thư thì dốc và thẳng. Cả hai cùng lên đến 600.](figs/02-vi.svg)

Làm sao đi từ giờ sang mét? Cộng lại. Theo bài 3.2, số mét đã đi đến lúc $t$ là tích phân của tốc độ từ đầu đến $t$. Gọi số ấy là $s(t)$. Theo định lý cơ bản ở N1 Chương 11, hàm số $s(t)$ tăng nhanh đúng như tốc độ bảo: $s'(t)$ là tốc độ lúc $t$. Trên hình vẽ, tốc độ là độ dốc, còn lúc nghỉ là một bậc nằm ngang.

::: {.verse}
**Bao xa?**

| "Bao xa thì đến mạch nguồn?"
|     Bác rằng một tiếng, la luôn đòi ngồi.
| Cậu kia: "Bốn phút đến rồi!"
|     Hai người hai số, không lời nào sai.
|
| Cô đem dây trải đường dài,
|     Sáu trăm mét đúng, chẳng ai bớt gì.
| Đồng hồ thì cứ chạy đi,
|     Mét trên đường vẫn nằm lì chẳng trôi.
:::

## Cầu thang quanh tháp

Dễ nhất là một con đường có tốc độ không bao giờ đổi. Nửa đường đến mạch nước có một tháp canh tròn, cầu thang chạy vòng bên ngoài. Tường tháp cách tâm $4$ mét. Cứ đi vòng được một góc bằng $1$, tức là 1 radian, thì bậc thang lên cao $3$ mét. Vậy sau góc $t$ ta ở vị trí $(4\cos t;\ 4\sin t;\ 3t)$. Đường cong này được gọi là **đường xoắn ốc trụ**.

Một vòng dài bao nhiêu? Góc của một vòng là $2\pi$. Trên mặt đất, một vòng là $2\pi\cdot4=8\pi\approx25{,}1$ mét, và nó lên cao $2\pi\cdot3=6\pi\approx18{,}8$ mét. Alice nghĩ đến cái nhãn trên lọ mứt. Nhãn cong theo lọ, nhưng bóc ra thì trải phẳng được. Cô cũng bóc bức tường tháp như thế trong tưởng tượng rồi trải phẳng. Cầu thang thành một đường thẳng, cạnh huyền của một tam giác vuông:

$$\sqrt{(8\pi)^2+(6\pi)^2}=10\pi\approx31{,}4.$$

![Hình 3. Bên trái là cầu thang quanh tháp, nét đứt ở chỗ bị tháp che. Bên phải là một vòng với bức tường đã trải phẳng. Nó là cạnh huyền của một tam giác vuông.](figs/03-vi.svg)

Tốc độ cũng nói như thế. Vận tốc là $(-4\sin t;\ 4\cos t;\ 3)$, và độ dài của nó lúc nào cũng là $\sqrt{16\sin^2t+16\cos^2t+9}=\sqrt{25}=5$. Năm mét cho mỗi đơn vị góc, vậy một vòng là $5\cdot2\pi=10\pi$. Cho nên sau $s$ mét, góc là $\frac s5$. Ta đặt số ấy vào chỗ của $t$ và được cầu thang có mốc theo mét:

$$\Bigl(4\cos\frac s5;\ 4\sin\frac s5;\ \frac{3s}5\Bigr).$$

Thử xem. Sau $5$ mét cầu thang, ta lên cao thêm $3$ mét và đi vòng quanh tháp được $4$ mét. Trên bức tường trải phẳng, đó là một tam giác nhỏ với các cạnh $4$, $3$ và $5$. Mốc của mét thứ $1$ nằm ở khoảng $(3{,}92;\ 0{,}79;\ 0{,}6)$.

## Đổi đồng hồ

Nếu đi cũng con đường ấy theo một đồng hồ khác thì mũi tên ra sao? Lấy con đường thẳng $(3t;4t)$ với mũi tên $(3;4)$ rồi thay $t$.

| Đồng hồ mới $u$ | Quy tắc của con đường | Vận tốc | Tốc độ |
|---|---|---|---:|
| $t=u$, đồng hồ cũ | $(3u;\ 4u)$ | $(3;4)$ | 5 |
| $t=2u$, chạy nhanh gấp đôi | $(6u;\ 8u)$ | $(6;8)$ | 10 |
| $t=-u$, chạy lùi | $(-3u;\ -4u)$ | $(-3;-4)$ | 5 |

Mũi tên cũ được nhân với một số, và số ấy là nhịp của đồng hồ: $t$ thay đổi bao nhiêu khi $u$ tăng một đơn vị. Đó là quy tắc đạo hàm của hàm hợp ở N1, làm cho từng tọa độ. Cho nên tại mỗi mốc trên đường, ai đi qua thì mũi tên cũng nằm trên cùng một đường thẳng. Đồng hồ có thể làm mũi tên dài ra, ngắn lại hay quay ngược, nhưng không bao giờ làm nó lệch sang bên. Ở chỗ con đường tự cắt mình, như chỗ tảng đá cao ở bài 3.1, một vị trí có hai mốc. Mỗi mốc có đường thẳng riêng.

![Hình 4. Ba đồng hồ tại một mốc trên đường. Các mũi tên dài ngắn khác nhau, một cái còn chỉ ngược lại, nhưng tất cả nằm trên cùng một tiếp tuyến.](figs/04-vi.svg)

Còn độ dài con đường? Tốc độ gấp đôi trong một nửa thời gian thì vẫn thế. Nói chung, đó là quy tắc đổi biến của tích phân ở N1 Chương 11. Đồng hồ chỉ cần một điều kiện: nhịp không bao giờ bằng $0$. Nhịp bằng $0$ thì mũi tên biến mất, người đi đứng yên, mà bài 3.1 đã cho biết chuyện gì có thể xảy ra khi đứng yên.

Như vậy mọi đường cong chính quy đều đánh mốc được theo mét. Tốc độ của nó không bao giờ bằng $0$, nên $s(t)$ tăng mãi, và mỗi mét ứng với đúng một thời điểm. Có bao nhiêu cách đặt mốc? Cậu bé xe thư tất nhiên đếm từ mạch nước, vì nhà cậu ở đó. Mốc của cậu và mốc của ta chỉ khác nhau ở hai điều: số $0$ nằm đâu, và hướng nào là hướng tới. Không có cách thứ ba. Nếu cả hai đều có tốc độ $1$ thì nhịp đổi từ đồng hồ này sang đồng hồ kia ở đâu cũng có độ lớn $1$, và vì nhịp không có bước nhảy nên nó luôn là $1$ hoặc luôn là $-1$.

## Mốc nằm ở đâu?

"Thế thì làm với một con đường cong đi," Oliver nói. Ý cậu là đường $y=x^2$, đường mà cậu tự vẽ được. Alice viết nó thành $(t;\ t^2)$. Tốc độ là $\sqrt{1+4t^2}$, nên ở $x=0$ tốc độ là $1$, còn ở $x=2$ thì hơn $4$. Số mét đã đi từ $0$ đến $t$ là

$$s(t)=\tfrac12t\sqrt{1+4t^2}+\tfrac14\ln\bigl(2t+\sqrt{1+4t^2}\bigr).$$

Công thức này tra được trong bảng tích phân. Lấy đạo hàm thì lại được tốc độ, và đó là một bài tập tốt để làm trên tàu. Đến $x=1$, công thức cho $1{,}479$ mét, đến $x=2$ cho $4{,}647$ mét. Thế là bước thứ hai về phía đông chứa hơn $3$ mét đường.

Bây giờ Oliver muốn có các mốc, tức là $t$ ứng với một $s$ cho trước. Cậu thử giải dòng trên để tìm $t$. Sau nửa tiếng cậu có hai tờ giấy kín chữ, và tờ nào cũng có $t$ ở cả hai vế. Không phải lỗi của cậu: trong công thức ấy $t$ có mặt cả bên ngoài lẫn bên trong logarit. Không thể rút $t$ ra bằng các hàm quen thuộc, điều này ở đây bạn hãy tạm tin. Nhưng các mốc vẫn có thật. Ta có thể nhờ máy đi tìm, cứ nhích tới một chút, nhích lui một chút.

| Mốc, số mét tính từ điểm thấp nhất | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| $x$ của mốc, khoảng | 0,76 | 1,21 | 1,55 | 1,84 |

![Hình 5. Đường y = x². Bên trái, các mốc cách đều theo x. Trên đường, chúng ngày càng xa nhau. Bên phải, cứ mỗi mét đường có một mốc.](figs/05-vi.svg)

Chuyện thường vẫn như vậy. Ta biết là có các mốc theo mét, ta dùng chúng để suy nghĩ, còn khi tính toán thì dùng chiếc đồng hồ nào sẵn trong tay.

## Con đường đã đi

![Hình 6. Từ giờ sang mét, và những gì còn lại khi nhịp đi đã biến mất.](figs/06-vi.svg)

Chiều tối, Alice đi lại con đường đến mạch nước một lần nữa, từ mốc này sang mốc kia, mỗi nhịp của bài hát đúng một mét. Lúc này mũi tên của cô ở chỗ nào cũng dài đúng $1$. Nó không dài ra được, cũng không ngắn lại được. Nhưng trên đồng cỏ, nó giữ nguyên hướng suốt một trăm mét, còn ở chỗ cánh cổng thì nó quay ngoắt trong vòng hai mét. Nếu một mũi tên không còn việc gì khác ngoài việc xoay, liệu có thể nhìn nó mà biết khúc cua gắt đến đâu không?

## Bí mật toán học

> Cho $\boldsymbol\gamma:[a;b]\to\mathbb R^n$ là một đường cong chính quy.
>
> **Tham số độ dài cung.** Số mét đã đi đến lúc $t$ là
>
> $$s(t)=\int_a^t\lVert\boldsymbol\gamma'(u)\rVert\,du,\qquad s'(t)=\lVert\boldsymbol\gamma'(t)\rVert>0.$$
>
> Vì vậy với mỗi $s$ từ $0$ đến độ dài $L$ của cả đường cong có đúng một thời điểm $t(s)$, và đường cong $\boldsymbol\beta(s)=\boldsymbol\gamma(t(s))$ có cùng vết ấy, với tốc độ $1$ ở mọi nơi.
>
> **Đổi đồng hồ.** Nếu $t=\varphi(u)$, trong đó $\varphi'$ liên tục và không bao giờ bằng $0$, thì
>
> $$\frac{d}{du}\boldsymbol\gamma(\varphi(u))=\varphi'(u)\,\boldsymbol\gamma'(\varphi(u)).$$
>
> Vết và độ dài giữ nguyên. Vector tiếp tuyến đơn vị giữ nguyên nếu $\varphi'>0$, và quay ngược nếu $\varphi'<0$.
>
> **Chỉ có hai lựa chọn.** Hai đường cong tốc độ $1$ suy ra nhau bằng một phép đổi đồng hồ như vậy chỉ khác nhau ở điểm bắt đầu và ở hướng đi.

Cách đọc các ký hiệu: $s$ là độ dài trên đường, còn $t$ và $u$ là đồng hồ. Trong tích phân, chữ $u$ chỉ chạy từ lúc đầu $a$ đến lúc $t$. $\boldsymbol\beta$ là chữ cái Hy Lạp beta, vẫn là con đường $\boldsymbol\gamma$ nhưng được kể theo mét. $\varphi$ là quy tắc cho biết đồng hồ cũ chỉ bao nhiêu khi đồng hồ mới chỉ $u$, và $\varphi'(u)$ là nhịp của nó.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tham số độ dài cung | Cột cây số thay cho giờ | Gọi tên các chỗ trên đường mà không cần người đi |
| Tốc độ 1 | Một mét cho mỗi mét | Quên nhịp đi, giữ lại hình dạng |
| $s'(t)$ là tốc độ | Độ dốc của số mét theo số phút | Đi từ giờ sang mét |
| Đường xoắn ốc trụ | Cầu thang trải ra thành đường thẳng | Đo một vòng bằng định lý Pythagoras |
| Đổi đồng hồ | Một đường thẳng, mũi tên dài ngắn khác nhau | Biết điều mà ai đi cũng đồng ý |
| Mốc không có công thức | Nhích tới, nhích lui để tìm mốc | Dùng được số mét dù không ai giải nổi $t$ |

## Thử nghĩ xem

1. Một con đường đi theo $(12t;\ 5t)$ với $t$ từ $0$ đến $3$. Hãy viết nó theo tham số độ dài cung. Nó dài bao nhiêu?
2. Con la Perhaps ngồi mười phút bên cây thông cong. Lúc ấy vận tốc của nó là bao nhiêu? Theo đồng hồ của nó, có một mét đường ứng với nhiều thời điểm. Đó là mét thứ mấy?
3. Một đường xoắn ốc trụ quấn quanh cái cột theo $(\cos t;\ \sin t;\ t)$. Một vòng dài bao nhiêu? Nếu không lên cao thì dài bao nhiêu?

::: {.answers}
**Lời giải.** 1. Tốc độ là $\sqrt{144+25}=13$, nên $s=13t$ và $t=\frac s{13}$. Con đường là $\bigl(\frac{12s}{13};\ \frac{5s}{13}\bigr)$ với $s$ từ $0$ đến $39$, và nó dài $39$. 2. Lúc ấy vận tốc bằng $0$. Từ phút thứ mười đến phút thứ hai mươi, con la đều ở mét thứ $150$, nên mét này ứng với rất nhiều thời điểm. Ở mét thứ $450$ cũng vậy. 3. Tốc độ là $\sqrt{\sin^2t+\cos^2t+1}=\sqrt2$, nên một vòng dài $2\pi\sqrt2\approx8{,}89$. Nếu không lên cao thì dài $2\pi\approx6{,}28$.
:::

## Ghi chú lịch sử

**Bánh xe biết đếm dặm.** Kiến trúc sư La Mã Vitruvius mô tả một cỗ xe tự đo đường mình đi. Bánh xe cao bốn bộ, và sau 400 vòng, qua mấy bánh răng ở giữa, một viên bi nhỏ rơi vào chiếc bình đồng. Theo cách tính của ông, đó là một dặm, tức 5000 bộ. Buổi tối chỉ cần đếm bi là biết đã đi được bao xa, ngựa chậm đến đâu cũng thế. Ông muốn làm cả trên tàu thủy, với những bánh xe do nước quay.

*Nguồn: Vitruvius, "On Architecture", quyển X, chương 9, bản dịch tiếng Anh của Joseph Gwilt.*

**Chiếc đồng hồ đếm bước.** Máy đếm bước trông như một chiếc đồng hồ bỏ túi. Bên trong có một quả nặng nhỏ, cứ mỗi bước thì rơi xuống và đẩy bánh răng đi một nấc. Muốn chỉnh máy, người ta đi bộ đúng một dặm đã đo sẵn. Một cuốn bách khoa toàn thư năm 1911 không đánh giá cao nó: một món đồ chơi khéo léo, chỉ đúng khi bước nào cũng đều như nhau. Máy đếm những bước của người đi, không đếm số mét của con đường.

*Nguồn: Encyclopaedia Britannica, bản in lần thứ 11, tập 21, 1911, mục "Pedometer".*
