---
title: Năm trăm bốn mươi lít
form: 2
quote: "Chúng tôi xác nhận đơn hàng và mong quý khách kiên nhẫn chờ cái chai thứ hai."
by: "Edmund & Sons, thư trả lời ngay hôm sau"
---

Khi Alice hỏi để làm gì thì đơn đặt mua bốn mươi sáu triệu sáu trăm năm mươi sáu nghìn cái chai đã nằm trong thùng thư.

Chai để đựng nước của một mạch ngầm. Oliver định bán nước ấy, mỗi chai một lít, và cậu đã tính mỗi ngày cần bao nhiêu chai. Chưa ai trông thấy mạch nước ấy. Nó phải nằm đâu đó trong vùng đất phía sau nhà. Đất ấy là của sếu, từ mùa xuân tới mùa thu không ai được vào, kể cả người coi suối. Nhưng quanh rìa có tám hòn đá, và ở mỗi hòn có một dòng nước cắt qua rìa. Người coi suối đã ghi lại mỗi dòng đưa qua bao nhiêu nước.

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

Oliver đi tìm tờ biên lai của bưu điện.

## Từ cả vùng đất tới một điểm

Ta đã lập cân bằng cho cả vùng đất. Nó cũng đúng cho từng bãi cỏ trong đó và cho từng hộp nước, miễn là đo ở lớp vỏ của chính cái hộp ấy. Và như thế là biết nhiều hơn hẳn, vì có vô số cái hộp. Khi các hộp nhỏ dần thì nó nói gì?

Ta theo dõi một thứ gì đó, chẳng hạn nước. Ở mỗi điểm cần biết ba điều. Gọi $c$ là lượng của thứ ấy có trong một mét khối. Mũi tên $\mathbf J$ cho biết nó đi về đâu, và mỗi giây có bao nhiêu đi qua một mét vuông. Gọi $s$ là lượng sinh ra trong một mét khối trong một giây. Một mét khối nước là $1000$ lít. Nếu nước chảy về đông với tốc độ nửa mét mỗi giây thì mỗi giây có $500$ lít đi qua một mét vuông, và $\mathbf J=(500;0;0)$. Trong cái hộp, lượng ấy thay đổi với tốc độ $\iiint\frac{\partial c}{\partial t}\,dV$, với $t$ là thời gian. Qua lớp vỏ có thông lượng của $\mathbf J$, và theo định lý Gauss, nó bằng $\iiint\operatorname{div}\mathbf J\,dV$. Vậy với mỗi cái hộp, phương trình cân bằng cho

$$\iiint\Bigl(\frac{\partial c}{\partial t}+\operatorname{div}\mathbf J-s\Bigr)\,dV=0.$$

Một tổng bằng $0$ có thể giấu nhiều thứ. Trong một vùng đất có một mạch nước và một cái hố mạnh ngang nhau, tổng cũng bằng $0$. Nhưng ở đây nó bằng $0$ với mọi cái hộp. Giả sử ở một điểm nào đó, biểu thức trong ngoặc có giá trị $0{,}2$. Nếu nó liên tục thì trong cả một cái hộp nhỏ quanh điểm ấy, nó lớn hơn $0{,}1$. Khi đó tích phân trên hộp này phải lớn hơn $0{,}1$ nhân với thể tích hộp, mà như vậy thì khác $0$. Tương tự, nó cũng không thể âm ở đâu cả. Vậy nó bằng $0$ tại mọi điểm:

$$\frac{\partial c}{\partial t}+\operatorname{div}\mathbf J=s.$$

![Hình 3. Nếu biểu thức trong ngoặc bằng 0,2 ở một điểm thì nó lớn hơn 0,1 trong một cái hộp nhỏ quanh điểm ấy. Khi đó tổng trên hộp không thể bằng 0.](figs/03-vi.svg)

Đây là **phương trình liên tục**, và ở nơi không có gì sinh ra, tức là $s=0$, nó là một định luật bảo toàn. Với nước ta còn đi thêm được một bước. Nước hầu như không nén được, nên $c$ gần như không đổi. Gọi $\mathbf u$ là vận tốc thì mũi tên là $\mathbf J=c\,\mathbf u$, và ở nơi không có mạch nước nào, còn lại $\operatorname{div}\mathbf u=0$.

::: {.verse}
**Điều cái rìa kể được**

| Tám dòng nước chảy qua rìa,
| Đếm xong nào biết trong kia có gì.
| Hồ vơi hay mạch thầm thì,
| Đứng ngoài chỉ thấy nước đi tám đường.
| Sếu nằm nghe nước trong sương,
| Biết nơi đầu mạch, chẳng thường mách ai.
:::

## Nhiệt trong bức tường

Trong lúc chờ chai thì trời mưa. Bếp lò của người coi suối kê sát một bức tường dày. Ở bên ngoài, dưới mái hiên, Euclid nằm áp vào chính bức tường ấy, chờ cho nó ấm lên. Ở cạnh lò, tường nóng $80$ độ, ở giữa $30$ độ, ở chỗ con mèo $10$ độ. Một phút nữa, chỗ ở giữa sẽ ra sao?

Nhiệt đi từ chỗ nóng sang chỗ lạnh, chênh lệch càng lớn thì đi càng nhiều. Cứ cho là mỗi độ chênh được một đơn vị. Khi đó chỗ ở giữa nhận $50$ đơn vị từ phía bếp lò và đưa $20$ đơn vị sang phía kia. Nó giữ lại $30$, nên nóng lên. Có thể viết phép tính ấy là $10-2\cdot30+80=30$: hai chỗ bên cạnh trừ hai lần chỗ ở giữa. Nếu ở giữa là $45$ độ thì được $0$, và nhiệt độ ở đó giữ nguyên.

![Hình 4. Ba chỗ trong bức tường. Chỗ ở giữa nhận nhiều hơn cho.](figs/04-vi.svg)

Trong không gian, đây vẫn là sự cân bằng như trên. Nhiệt trong một mét khối là $c=\kappa T$, với $T$ là nhiệt độ. Số $\kappa$ cho biết một mét khối đá loại này cần bao nhiêu nhiệt để nóng thêm một độ. Mũi tên của nhiệt là $\mathbf J=-k\nabla T$. Nó chỉ xuống dốc trên ngọn đồi nhiệt độ, vì thế mới có dấu trừ, còn số $k$ cho biết đá dẫn nhiệt tốt đến đâu. Với $s=0$, phương trình trở thành

$$\kappa\,\frac{\partial T}{\partial t}=k\,\operatorname{div}\nabla T=k\,\Bigl(\frac{\partial^2T}{\partial x^2}+\frac{\partial^2T}{\partial y^2}+\frac{\partial^2T}{\partial z^2}\Bigr).$$

Đây là **phương trình nhiệt**. Biểu thức trong ngoặc viết là $\Delta T$, và $\Delta$ gọi là toán tử Laplace.

Nó chính là phép tính với ba chỗ, làm với những bước nhỏ. Nếu các chỗ cách nhau $h$ mét thì trên mỗi mét, nhiệt độ giảm một lượng bằng độ chênh chia cho $h$. Phần nhiệt giữ lại ở giữa thì chia đều cho một lớp dày $h$. Vậy phải chia cho $h$ hai lần. Hãy thử với $T=x^3$ tại $x=2$ và $h=0{,}1$. Hai chỗ bên cạnh có $1{,}9^3=6{,}859$ và $2{,}1^3=9{,}261$, chỗ ở giữa có $8$, và

$$\frac{6{,}859-2\cdot8+9{,}261}{0{,}1^2}=\frac{0{,}12}{0{,}01}=12.$$

Đạo hàm cấp hai của $x^3$ là $6x$, tại $x=2$ cũng bằng $12$. Còn việc nhiệt đi theo mũi tên ấy thì không phải là định lý. Người ta biết được là nhờ đo.

## Một quả cầu nặng hút thế nào?

Trời vẫn mưa, và Oliver đang đào hầm, tạm thời mới trên giấy. Không ai được vào đất của sếu, nhưng có ai nói gì về lối đi bên dưới đâu. Cái giếng của cậu xuống tới giữa đường vào tâm Trái Đất. Ở dưới đó cậu nặng bao nhiêu?

Ta bắt đầu từ một điểm. Một điểm có khối lượng $M$ hút thẳng về phía nó, với độ mạnh $M/r^2$ nếu chọn đơn vị thích hợp. Giống hệt ánh sáng ngọn nến, chỉ đổi chiều. Vậy thông lượng của nó đi ra qua mọi vỏ kín quanh điểm ấy là $-4\pi M$, và là $0$ nếu điểm nằm bên ngoài.

Một quả cầu gồm rất nhiều điểm, và các lực hút của chúng cộng lại. Thông lượng qua một vỏ kín khi đó bằng $-4\pi$ nhân với toàn bộ khối lượng bên trong. Mà quả cầu thì nhìn từ phía nào cũng như nhau. Vậy lực hút hướng về tâm, và ở cùng khoảng cách $r$ thì chỗ nào cũng mạnh như nhau, gọi là $g$. Tính theo chiều ra thì đó là $-g$. Mặt cầu bán kính $r$ có diện tích $4\pi r^2$. Vậy với một mặt cầu bao quanh cả quả cầu,

$$-g\cdot4\pi r^2=-4\pi M,\qquad g=\frac M{r^2}.$$

Ở bên ngoài, quả cầu hút như thể toàn bộ khối lượng của nó nằm ở tâm, và ta không phải cộng lực hút của từng điểm một.

Giờ tới cái giếng của Oliver. Gọi $a$ là bán kính quả cầu, và cho cậu ngồi ở giữa đường vào tâm. Mặt cầu đi qua chỗ ấy có bán kính $\frac a2$, và nó chạy xuyên qua khối lượng. Với một điểm nằm ngay trên vỏ thì truyện trước không nói gì. Ta hãy tưởng tượng lấy đi một lớp mỏng của quả cầu, đúng ở chỗ mặt cầu ấy đi qua. Khi đó không còn khối lượng nào nằm trên mặt cầu, và phần ở ngoài nó cho $0$. Lớp ấy càng mỏng thì nó góp vào lực hút càng ít. Được phép cho nó mỏng dần tới hết, điều này ta chấp nhận mà không chứng minh.

Vậy chỉ tính phần khối lượng ở gần tâm hơn. Ở một quả cầu đều (đồng chất), tức là chỗ nào cũng nặng như nhau, phần ấy bằng $\frac18$ khối lượng. Khoảng cách còn một nửa, riêng điều đó làm lực hút mạnh gấp bốn. Vậy trong một quả cầu đều, Oliver sẽ chịu $\frac18\cdot4=\frac12$ lực hút ở trên mặt. Trái Đất thì không đều. Càng gần tâm nó càng nặng, nên phải dùng những con số khác.

| Khoảng cách tới tâm | Khối lượng ở gần tâm hơn | Lực hút |
|---:|---:|---:|
| $\frac a2$ | $\frac18M$ | $\frac12$ |
| $a$ | $M$ | $1$ |
| $2a$ | $M$ | $\frac14$ |
| $3a$ | $M$ | $\frac19$ |

![Hình 5. Lực hút của một quả cầu đều. Ở bên trong nó tăng đều theo khoảng cách, ở bên ngoài nó giảm như một chia cho bình phương. Lấy lực hút ở trên mặt làm 1.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ tám hòn đá tới một phương trình cho từng điểm.](figs/06-vi.svg)

Ngày thứ ba trời tạnh, và có một gói hàng của Edmund & Sons. Trong gói có một cái chai. Oliver hứng đầy chai ở hòn đá 5, và người coi suối uống mừng đàn sếu. Trong vùng đất của chúng có gì, chúng ta không biết. Trên sườn đồi cạnh lối đi, ai đó đã cắm mấy cái chong chóng xuống cỏ, một cái ở đúng chỗ gió khá mạnh. Nó không quay. Nhìn một trường, ta có thấy được nó từ đâu mà ra không?

## Bí mật toán học

> **Cân bằng trong không gian:** cho $c$ là lượng trong một đơn vị thể tích, $\mathbf J$ là dòng của nó qua một đơn vị diện tích trong một đơn vị thời gian, và $s$ là lượng sinh ra trong một đơn vị thể tích và thời gian. Cho $c$ và $\mathbf J$ có các đạo hàm riêng cấp một liên tục, và $s$ liên tục. Sự cân bằng đúng với mọi cái hộp khi và chỉ khi tại mọi điểm $$\frac{\partial c}{\partial t}+\operatorname{div}\mathbf J=s.$$
>
> **Vì sao được đi tới từng điểm:** nếu $g$ liên tục và $\iiint_Qg\,dV=0$ với mọi cái hộp $Q$, thì $g=0$ ở mọi nơi.
>
> **Nhiệt:** với $c=\kappa T$, $\mathbf J=-k\nabla T$, $s=0$ và $T$ có các đạo hàm riêng cấp hai liên tục, phương trình trở thành $\kappa\,\dfrac{\partial T}{\partial t}=k\,\Delta T$.
>
> **Lực hút (định luật Gauss):** thông lượng của lực hút đi ra qua một vỏ kín bằng $-4\pi$ nhân với khối lượng bên trong. Với một quả cầu mà trên mỗi lớp mỏng chỗ nào cũng nặng như nhau, chỉ phần khối lượng ở gần tâm hơn mới hút.

Ký hiệu $\partial c/\partial t$ là tốc độ thay đổi ở một điểm cố định. Với điện tích, định luật vẫn thế nhưng có $+4\pi$ thay cho $-4\pi$, vì các điện tích cùng dấu đẩy nhau. Có hai bước ta đã chấp nhận mà không chứng minh. Một là được lấy tốc độ thay đổi ở bên trong dấu tích phân, và với $\partial c/\partial t$ liên tục trên một cái hộp đóng thì được phép. Hai là định luật về lực hút vẫn đúng cho khối lượng trải đều, kể cả khi lớp vỏ chạy xuyên qua nó.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Lượng mạch cho, trừ lượng tăng bên trong, bằng lượng chảy ra | Mặt hồ hạ xuống | Khỏi tưởng cứ có nước chảy ra là có mạch |
| Cái rìa biết một tổng | Bốn câu chuyện cho tám con số | Biết phép đo ở biên không nói được điều gì |
| Mọi cái hộp nhỏ | Cái điểm có giá trị $0{,}2$ | Đi từ cả vùng đất tới một điểm |
| Hai bên trừ hai lần ở giữa | Bức tường sau bếp lò | Đọc được toán tử Laplace |
| Chỉ tính khối lượng bên trong | Mặt cầu quanh quả cầu | Tìm lực hút mà không phải cộng |

## Thử nghĩ xem

1. Cuối mùa hè có người đo lại. Bây giờ $300$ lít mỗi giây chảy ra, còn lượng nước bên trong tăng $50$ lít mỗi giây. Mạch nước trừ hố cho bao nhiêu?
2. Bốn chỗ thẳng hàng trong một bức tường có nhiệt độ $20$, $40$, $60$ và $80$ độ. Hai chỗ ở hai đầu được giữ ở $20$ và $80$ độ. Hai chỗ ở giữa sẽ ra sao? Nhiệt có chảy không?
3. Một quả cầu rỗng có vỏ dày đều ở mọi chỗ. Nó hút một con ruồi bay lơ lửng trong khoang rỗng mạnh tới đâu?

::: {.answers}
**Lời giải.** 1. Lượng mạch cho, trừ lượng tăng bên trong, bằng lượng chảy ra, nên mạch nước trừ hố là $300+50=350$ lít mỗi giây. 2. Với cả hai chỗ, hai bên trừ hai lần ở giữa đều cho $0$, chẳng hạn $20-80+60=0$. Vậy nhiệt độ giữ nguyên. Nhiệt vẫn chảy, $20$ đơn vị qua mỗi chỗ, đến bao nhiêu thì đi bấy nhiêu. 3. Không hút chút nào. Mỗi mặt cầu nằm trong khoang rỗng không chứa khối lượng nào, nên $g\cdot4\pi r^2=0$. Lực hút của mọi phần trên vỏ triệt tiêu lẫn nhau.
:::

## Ghi chú lịch sử

**Cuốn sách về nhiệt phải đợi mười lăm năm.** Joseph Fourier làm tỉnh trưởng ở Grenoble, nơi ông cho tháo nước các đầm lầy và làm đường. Cũng ở đó ông nghiên cứu xem nhiệt lan đi thế nào trong vật rắn. Bài của ông được đọc ở Paris ngày 21 tháng 12 năm 1807, nhưng Lagrange và Laplace không bị thuyết phục. Năm 1811, Học viện Pháp ở Paris đưa câu hỏi ấy ra làm đề thi có giải. Ngoài bài của ông chỉ có một bài dự thi nữa. Fourier được giải, nhưng bản nhận xét vẫn cho rằng lập luận còn thiếu chặt chẽ. Cuốn sách của ông, "Lý thuyết giải tích về nhiệt", ra đời năm 1822.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Jean Baptiste Joseph Fourier", MacTutor History of Mathematics.*
