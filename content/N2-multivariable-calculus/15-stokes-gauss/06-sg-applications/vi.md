---
title: Năm trăm bốn mươi lít
form: 2
quote: "Chúng tôi xác nhận đơn hàng và mong quý khách kiên nhẫn chờ cái chai thứ hai."
by: "Edmund & Sons, thư trả lời ngay hôm sau"
---

Khi Alice hỏi để làm gì thì đơn đặt mua bốn mươi sáu triệu sáu trăm năm mươi sáu nghìn cái chai đã nằm trong thùng thư.

Để cho một con suối ngầm. Oliver định bán nước của nó, mỗi chai một lít, và cậu đã tính mỗi ngày cần bao nhiêu chai. Chưa ai trông thấy con suối ngầm ấy. Nó phải nằm đâu đó trong vùng đất phía sau nhà. Đất ấy là của sếu, từ mùa xuân tới mùa thu không ai được vào, kể cả người coi suối. Nhưng quanh rìa có tám hòn đá, và ở mỗi hòn có một dòng nước cắt qua rìa. Người coi suối đã ghi lại mỗi dòng đưa qua bao nhiêu nước.

| Hòn đá | Lít mỗi giây, ra là cộng | Hòn đá | Lít mỗi giây, ra là cộng |
|---:|---:|---:|---:|
| 1 | $+100$ | 5 | $+150$ |
| 2 | $+80$ | 6 | $+70$ |
| 3 | $-60$ | 7 | $+60$ |
| 4 | $+90$ | 8 | $+50$ |

![Hình 1. Vùng đất của sếu, nhìn từ trên xuống. Các con số là lít mỗi giây. Chỉ ở hòn đá 3 nước mới chảy vào.](figs/01-vi.svg)

Tất cả cộng lại là $540$ lít mỗi giây chảy ra. Một ngày có $86\,400$ giây, và $540\cdot86\,400=46\,656\,000$. Tới đây chưa có gì sai.

## Cái rìa biết được gì?

Có $540$ lít chảy ra thì bên trong có những mạch nước cho $540$ lít chăng? Cái hộp dưới bể đã cho đúng bằng lượng nước sinh ra trong nó. Nhưng lúc ấy ta có nói qua một điều: lượng nước trong hộp không đổi. Ở đây đã ai xem điều đó có đúng không?

Nước chảy ra cũng có thể là nước đã nằm sẵn ở trong. Giả sử đâu đó trong vùng đất có một cái hồ rộng một ki-lô-mét vuông, và chẳng có mạch nước nào cả. Khi ấy hồ phải cho đi $540$ lít mỗi giây. Một ngày là $46\,656$ mét khối, và mặt hồ hạ xuống khoảng $4{,}7$ xăng-ti-mét. Đứng ở rìa thì không ai nhận ra. Ở đây ta bỏ qua mưa và hơi nước bay lên. Tính thật thì phải kể cả hai thứ đó.

| Mạch nước, lít mỗi giây | Hố nuốt nước | Lượng nước bên trong thay đổi | Chảy ra ở rìa |
|---:|---:|---:|---:|
| $540$ | $0$ | $0$ | $540$ |
| $0$ | $0$ | $-540$ | $540$ |
| $900$ | $360$ | $0$ | $540$ |
| $340$ | $0$ | $-200$ | $540$ |

![Hình 2. Ba vùng đất có cùng một cái rìa. Chấm xanh là mạch nước, chấm cam là hố nuốt nước, còn mặt hồ trong vùng đất ở giữa thì đang hạ xuống.](figs/02-vi.svg)

Cả bốn câu chuyện đều hợp với tám con số, và còn nhiều câu chuyện khác nữa cũng hợp. Điều đúng trong mọi trường hợp là một sự cân bằng:

$$\text{mạch nước}-\text{thay đổi bên trong}=\text{chảy ra ở rìa},$$

trong đó hố nuốt nước được tính như mạch nước mang dấu trừ. Nếu bên trong không đổi thì cả $540$ lít là từ các mạch nước, nói đúng hơn là từ mạch nước trừ hố. Có thể là một mạch, có thể là một nghìn, và cái rìa không cho biết chúng ở đâu.

Oliver im lặng một lúc, trong chừng mực người ta có thể im lặng khi một đơn hàng như thế đang trên đường đi.

## Từ cả vùng đất tới một điểm

Ta đã lập cân bằng cho cả vùng đất. Nó cũng đúng cho từng bãi cỏ trong đó và cho từng hộp nước, miễn là đo ở lớp vỏ của chính cái hộp ấy. Và như thế là biết nhiều hơn hẳn, vì có vô số cái hộp. Khi các hộp nhỏ dần thì nó nói gì?

Ở mỗi điểm cần biết ba thứ. Gọi $c$ là lượng có trong một mét khối. Mũi tên $\mathbf J$ cho biết nó đi về đâu, và có bao nhiêu đi qua một mét vuông trong một giây. Gọi $s$ là lượng sinh ra trong một mét khối trong một giây. Trong cái hộp, lượng ấy thay đổi với tốc độ $\iiint\frac{\partial c}{\partial t}\,dV$, với $t$ là thời gian. Qua lớp vỏ có thông lượng của $\mathbf J$, và theo định lý Gauss, nó bằng $\iiint\operatorname{div}\mathbf J\,dV$. Vậy với mỗi cái hộp, sự cân bằng nói rằng

$$\iiint\Bigl(\frac{\partial c}{\partial t}+\operatorname{div}\mathbf J-s\Bigr)\,dV=0.$$

Một tổng bằng $0$ có thể giấu nhiều thứ. Trong một vùng đất có một mạch nước và một cái hố mạnh ngang nhau, tổng cũng bằng $0$. Nhưng ở đây nó bằng $0$ với mọi cái hộp. Giả sử ở một điểm nào đó, biểu thức trong ngoặc có giá trị $0{,}2$. Nếu nó liên tục thì trong cả một cái hộp nhỏ quanh điểm ấy, nó lớn hơn $0{,}1$. Khi đó tích phân trên hộp này phải lớn hơn $0{,}1$ nhân với thể tích hộp, mà như vậy thì khác $0$. Tương tự, nó cũng không thể âm ở đâu cả. Vậy nó bằng $0$ tại mọi điểm:

$$\frac{\partial c}{\partial t}+\operatorname{div}\mathbf J=s.$$

![Hình 3. Nếu biểu thức trong ngoặc bằng 0,2 ở một điểm thì nó lớn hơn 0,1 trong một cái hộp nhỏ quanh điểm ấy. Khi đó tổng trên hộp không thể bằng 0.](figs/03-vi.svg)

Đây là **phương trình liên tục**, và ở nơi không có gì sinh ra, tức là $s=0$, nó là một định luật bảo toàn. Với nước ta còn đi thêm được một bước. Nước hầu như không nén được, nên $c$ gần như không đổi. Gọi $\mathbf u$ là vận tốc thì mũi tên là $\mathbf J=c\,\mathbf u$, và ở nơi không có mạch nước nào, còn lại $\operatorname{div}\mathbf u=0$. Vì thế cái lồng của người coi suối chỉ số $0$ khi đặt giữa suối.

::: {.verse}
**Điều cái rìa kể được**

| Tám dòng nước chảy qua rìa,
| Đếm xong nào biết trong kia có gì.
| Hồ vơi, mạch trẻ, hay khi
| Cả hai cùng có, nước đi một đường?
| Sếu nằm nghe nước trong sương,
| Biết nơi nước mọc, chẳng nhường tin ai.
:::

## Hơi nóng trong bức tường

Bếp lò của người coi suối kê sát một bức tường dày. Ở cạnh lò, tường nóng $80$ độ, ở giữa $30$ độ, ở mặt ngoài $10$ độ. Một phút nữa, chỗ ở giữa sẽ ra sao?

Nhiệt đi từ chỗ nóng sang chỗ lạnh, chênh lệch càng lớn thì đi càng nhiều. Cứ cho là mỗi độ chênh được một đơn vị. Khi đó chỗ ở giữa nhận $50$ đơn vị từ phía bếp lò và đưa $20$ đơn vị sang phía kia. Nó giữ lại $30$, nên nóng lên. Có thể viết phép tính ấy là $10-2\cdot30+80=30$: hai chỗ bên cạnh trừ hai lần chỗ ở giữa. Nếu ở giữa là $45$ độ thì được $0$, và nhiệt độ ở đó giữ nguyên.

![Hình 4. Ba chỗ trong bức tường. Chỗ ở giữa nhận nhiều hơn cho.](figs/04-vi.svg)

Trong không gian, đây vẫn là sự cân bằng như trên. Nhiệt trong một mét khối là $c=\kappa T$, với $T$ là nhiệt độ, còn số $\kappa$ tùy vào loại đá. Mũi tên của nhiệt là $\mathbf J=-k\nabla T$. Nó chỉ xuống dốc trên ngọn đồi nhiệt độ, vì thế mới có dấu trừ, còn số $k$ cho biết đá để nhiệt đi qua dễ tới đâu. Với $s=0$, phương trình trở thành

$$\kappa\,\frac{\partial T}{\partial t}=k\,\operatorname{div}\nabla T=k\,\Bigl(\frac{\partial^2T}{\partial x^2}+\frac{\partial^2T}{\partial y^2}+\frac{\partial^2T}{\partial z^2}\Bigr).$$

Đây là **phương trình nhiệt**. Biểu thức trong ngoặc viết là $\Delta T$, và $\Delta$ gọi là toán tử Laplace. Với những bước nhỏ, nó làm đúng việc mà phép tính với ba chỗ đã làm. Còn việc nhiệt đi theo mũi tên ấy thì không phải là định lý. Người ta biết được là nhờ đo.

## Một quả cầu nặng kéo như thế nào?

Một quả cầu nặng kéo một vật nhỏ. Một điểm có khối lượng $M$ kéo thẳng về phía nó, với độ mạnh $M/r^2$ nếu chọn đơn vị thích hợp. Đó là ánh sáng của ngọn nến quay ngược lại. Vậy thông lượng của nó đi ra qua mọi vỏ kín quanh điểm ấy là $-4\pi M$, và là $0$ nếu điểm nằm bên ngoài.

Một quả cầu gồm rất nhiều điểm, và các lực kéo của chúng cộng lại. Thông lượng qua một vỏ kín khi đó bằng $-4\pi$ nhân với toàn bộ khối lượng bên trong. Mà quả cầu thì nhìn từ phía nào cũng như nhau. Vậy lực kéo hướng về tâm, và ở cùng khoảng cách $r$ thì chỗ nào cũng mạnh như nhau, gọi là $g$. Mặt cầu bán kính $r$ có diện tích $4\pi r^2$, nên

$$g\cdot4\pi r^2=4\pi M,\qquad g=\frac M{r^2}.$$

Ở bên ngoài, quả cầu kéo như thể toàn bộ khối lượng của nó nằm ở tâm. Và không ai phải cộng lực kéo của từng điểm một.

Thế nếu ta ở trong quả cầu, giữa đường từ mặt ngoài tới tâm? Phần ở xa tâm hơn ta không có vai trò gì, vì mặt cầu bán kính $\frac a2$ chỉ chứa phần bên trong. Ở một quả cầu đều, tức là chỗ nào cũng nặng như nhau, phần ấy bằng $\frac18$ khối lượng. Khoảng cách còn một nửa, riêng điều đó làm lực kéo mạnh gấp bốn. Vậy ta cảm thấy $\frac18\cdot4=\frac12$ lực kéo ở trên mặt.

| Khoảng cách tới tâm | Khối lượng ở gần tâm hơn | Lực kéo |
|---:|---:|---:|
| $\frac a2$ | $\frac18M$ | $\frac12$ |
| $a$ | $M$ | $1$ |
| $2a$ | $M$ | $\frac14$ |
| $3a$ | $M$ | $\frac19$ |

![Hình 5. Lực kéo của một quả cầu đều. Ở bên trong nó tăng đều theo khoảng cách, ở bên ngoài nó giảm như một chia cho bình phương. Lấy lực kéo ở trên mặt làm 1.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ tám hòn đá tới một quy luật cho từng điểm.](figs/06-vi.svg)

Ngày thứ ba có một gói hàng của Edmund & Sons. Trong gói có một cái chai. Oliver hứng đầy chai ở hòn đá 5, và người coi suối uống mừng đàn sếu. Trong vùng đất của chúng có gì, chúng ta không biết. Trên sườn đồi cạnh lối đi, ai đó đã cắm mấy cái chong chóng xuống cỏ, một cái ở đúng chỗ gió khá mạnh. Nó không quay. Nhìn một trường, ta có thấy được nó từ đâu mà ra không?

## Bí mật toán học

> **Cân bằng trong không gian:** cho $c$ là lượng trong một đơn vị thể tích, $\mathbf J$ là dòng của nó qua một đơn vị diện tích trong một đơn vị thời gian, và $s$ là lượng sinh ra trong một đơn vị thể tích và thời gian. Cho $c$ và $\mathbf J$ có các đạo hàm riêng cấp một liên tục, và $s$ liên tục. Sự cân bằng đúng với mọi cái hộp khi và chỉ khi tại mọi điểm $$\frac{\partial c}{\partial t}+\operatorname{div}\mathbf J=s.$$
>
> **Vì sao được đi tới từng điểm:** nếu $g$ liên tục và $\iiint_Qg\,dV=0$ với mọi cái hộp $Q$, thì $g=0$ ở mọi nơi.
>
> **Nhiệt:** với $c=\kappa T$, $\mathbf J=-k\nabla T$ và $s=0$, phương trình trở thành $\kappa\,\dfrac{\partial T}{\partial t}=k\,\Delta T$.
>
> **Lực kéo (định luật Gauss):** thông lượng của lực kéo đi ra qua một vỏ kín bằng $-4\pi$ nhân với khối lượng bên trong.

Ký hiệu $\partial c/\partial t$ là tốc độ thay đổi ở một điểm cố định. Với điện tích, định luật vẫn thế nhưng có $+4\pi$ thay cho $-4\pi$, vì các điện tích cùng dấu đẩy nhau. Có một bước ta đã chấp nhận mà không chứng minh: được phép lấy tốc độ thay đổi ở bên trong dấu tích phân. Với $\partial c/\partial t$ liên tục trên một cái hộp đóng thì được phép.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Mạch nước trừ thay đổi thì bằng chảy ra | Mặt hồ hạ xuống | Khỏi coi mọi dòng chảy ra là có mạch nước |
| Cái rìa biết một tổng | Bốn câu chuyện cho tám con số | Biết phép đo ở biên không nói được điều gì |
| Mọi cái hộp nhỏ | Cái điểm có giá trị $0{,}2$ | Đi từ cả vùng đất tới một điểm |
| Hai bên trừ hai lần ở giữa | Bức tường sau bếp lò | Đọc được toán tử Laplace |
| Chỉ tính khối lượng bên trong | Mặt cầu quanh quả cầu | Tìm lực kéo mà không phải cộng |

## Thử nghĩ xem

1. Cuối mùa hè có người đo lại. Bây giờ $300$ lít mỗi giây chảy ra, còn lượng nước bên trong tăng $50$ lít mỗi giây. Mạch nước trừ hố cho bao nhiêu?
2. Bốn chỗ thẳng hàng trong một bức tường có nhiệt độ $20$, $40$, $60$ và $80$ độ. Hai chỗ ở giữa sẽ ra sao? Nhiệt có chảy không?
3. Một quả cầu rỗng có vỏ dày đều ở mọi chỗ. Nó kéo một con ruồi đậu lơ lửng trong khoang rỗng mạnh tới đâu?

::: {.answers}
**Lời giải.** 1. Mạch nước trừ thay đổi thì bằng chảy ra, nên mạch nước trừ hố là $300+50=350$ lít mỗi giây. 2. Với cả hai chỗ, hai bên trừ hai lần ở giữa đều cho $0$, chẳng hạn $20-80+60=0$. Vậy nhiệt độ giữ nguyên. Nhiệt vẫn chảy, $20$ đơn vị qua mỗi chỗ, đến bao nhiêu thì đi bấy nhiêu. 3. Không kéo chút nào. Mỗi mặt cầu nằm trong khoang rỗng không chứa khối lượng nào, nên $g\cdot4\pi r^2=0$. Lực kéo của mọi phần trên vỏ triệt tiêu lẫn nhau.
:::

## Ghi chú lịch sử

**Mười lăm năm cho một cuốn sách về nhiệt.** Joseph Fourier làm tỉnh trưởng ở Grenoble, nơi ông cho tháo nước các đầm lầy và làm đường. Cũng ở đó ông nghiên cứu xem nhiệt lan đi thế nào trong vật rắn. Bài của ông được đọc ở Paris ngày 21 tháng 12 năm 1807, nhưng Lagrange và Laplace không bị thuyết phục. Năm 1811, Viện đưa câu hỏi ấy ra làm đề thi có giải. Ngoài bài của ông chỉ có một bài dự thi nữa. Fourier được giải, nhưng bản nhận xét vẫn cho rằng lập luận còn thiếu chặt chẽ. Cuốn sách của ông, "Lý thuyết giải tích về nhiệt", ra đời năm 1822.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Jean Baptiste Joseph Fourier", MacTutor History of Mathematics.*
