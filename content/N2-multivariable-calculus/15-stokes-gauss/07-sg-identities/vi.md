---
title: Chong chóng bên sườn đồi
form: 2
quote: "Chong chóng của chúng tôi quay với mọi cơn gió có lý do. Gió của quý khách không có lý do nào."
by: "Edmund & Sons, trả lời một lá thư khiếu nại"
---

Oliver nằm bò trên cỏ mà thổi, và chừng nào cậu còn thổi thì chiếc chong chóng còn quay.

Nó không phải loại cánh cong, cứ có gió thổi tới từ phía trước là quay. Bốn cánh giấy của nó phẳng, đứng quanh một chiếc que cắm thẳng, giống cái guồng nhỏ của người coi suối. Cậu thổi lướt qua một bên que thì nó chạy. Cậu đứng dậy, để mặc nó với gió trời, thì nó dừng, mà gió trên này mạnh tới mức giật cả vạt áo khoác. Những chiếc chong chóng khác trên sườn đồi cũng vậy. Từ trước bữa sáng cậu đã viết thư cho nơi làm ra chúng.

Gió ở đây thuộc một loại đặc biệt. Khi nắng sớm sưởi ấm sườn đồi, không khí trườn lên theo dốc. Ở mỗi chỗ nó đi thẳng lên theo hướng dốc nhất, và dốc càng đứng thì gió càng mạnh. Ta cứ coi như gió giữ đúng luật ấy. Gió thật thì chỉ gần đúng như vậy.

![Hình 1. Hai loại gió. Oliver thổi lướt qua một bên que, và chong chóng quay. Trong gió của sườn đồi, chiếc kia đứng yên. Trong khung là chong chóng của Oliver, nhìn từ trên xuống.](figs/01-vi.svg)

## Đi một vòng trên sườn dốc

Alice vẽ một tấm bản đồ. Trên đó $x$ là số trăm mét về phía đông, $y$ là số trăm mét về phía bắc, và độ cao $f(x;y)=x^2y$ tính bằng chục mét. Mũi tên chỉ hướng lên dốc nhất, tức là gradient ở Chương 4, là $\nabla f=(2xy;x^2)$. Mũi tên ấy chính là gió.

Muốn biết cái guồng sẽ làm gì, ta đi một vòng và đếm phần gió dọc theo lối đi, như ở truyện đầu tiên. Ở đây việc ấy rất dễ, vì Chương 12 đã chỉ ra rằng trên mỗi con đường, gió của một ngọn đồi cho đúng bằng độ cao mà ta leo được. Với hình vuông có các đỉnh $(1;1)$, $(2;1)$, $(2;2)$ và $(1;2)$, ta chỉ cần độ cao ở các đỉnh.

| Cạnh của hình vuông | Độ cao lúc đầu | Độ cao lúc cuối | Gió dọc lối đi |
|---|---:|---:|---:|
| đi về đông | $1$ | $4$ | $+3$ |
| đi về bắc | $4$ | $8$ | $+4$ |
| đi về tây | $8$ | $2$ | $-6$ |
| đi về nam | $2$ | $1$ | $-1$ |
| cả vòng | $1$ | $1$ | $0$ |

![Hình 2. Sườn đồi nhìn từ trên xuống. Trên mỗi đường mảnh, độ cao không đổi, còn mũi tên xanh là gió. Các số đậm ở đỉnh là độ cao, các số trên mũi tên cam là phần leo được.](figs/02-vi.svg)

Ai trở về đúng chỗ cũ thì lại đứng ở đúng độ cao cũ. Vậy mọi lối đi khép kín đều cho $0$, trên ngọn đồi này cũng như trên mọi ngọn đồi khác, và một vòng nhỏ chia cho diện tích cũng cho $0$. Cầm que theo hướng nào thì guồng cũng đứng yên.

Gió của một ngọn đồi vẫn có thể ở bên này mạnh hơn bên kia. Trong hình vuông của ta, dọc cạnh bắc nó cho $6$, dọc cạnh nam chỉ $3$, nhưng hai cạnh còn lại bù đủ phần chênh. Với hơi thở của Oliver thì không có gì bù lại. Hãy đi một vòng quanh chiếc que của cậu. Ở một bên, hơi thở thổi xuôi theo lối đi, ở bên kia không khí lặng, còn trên hai đoạn đi ngang thì nó thổi vào sườn ta. Vậy tổng khác $0$, và hơi thở ấy không phải là gió của ngọn đồi nào.

Ta cũng thấy điều này trong ba con số của rot. Trong không gian, một ngọn đồi là một số $f$ ở mỗi điểm $(x;y;z)$, như nhiệt độ trong bức tường, và gió của nó là mũi tên $\nabla f$. Con số đầu tiên của $\operatorname{rot}\nabla f$ là

$$\frac{\partial}{\partial y}\,\frac{\partial f}{\partial z}-\frac{\partial}{\partial z}\,\frac{\partial f}{\partial y}=0.$$

Cả hai đều lấy đạo hàm hai lần, theo $y$ và theo $z$, chỉ khác thứ tự. Theo định lý Schwarz ở Chương 6, nếu các đạo hàm riêng cấp hai này liên tục thì thứ tự không quan trọng. Hai con số kia bằng $0$ cũng vì lý do ấy. Trên sườn đồi của chúng ta, con số thứ ba là $2x-2x$. Vậy $\operatorname{rot}\nabla f=\mathbf 0$.

## Cái lồng trong trường rot

Người coi suối mang theo cái lồng, và bà hỏi một chuyện khác. Trong nước đang chảy, ở mỗi chỗ có một mũi tên rot. Tất cả những mũi tên ấy hợp lại cũng thành một trường. Đặt cái lồng vào trường này thì có gặp mạch nước nào không?

Lấy dòng nước chỉ chảy thẳng về bắc với tốc độ $xyz$, tức là $\mathbf F=(0;xyz;0)$. Rot của nó là $\mathbf G=(-xy;0;yz)$. Và cho cái lồng thật to, một hình lập phương có cả ba tọa độ đi từ $0$ tới $1$. Trên mặt đông $x=1$, ở đó lượng chảy ra là $-y$, trung bình là $-\frac12$. Ở nắp $z=1$, ở đó lượng chảy ra là $y$, trung bình là $\frac12$.

| Mặt của hình lập phương | $\mathbf G$ theo chiều ra | Tất cả |
|---|---:|---:|
| đông | $-y$ | $-\frac12$ |
| nắp | $y$ | $+\frac12$ |
| tây, bắc, nam và đáy | $0$ | $0$ |
| cả sáu mặt | | $0$ |

Số $0$ này có lý do. Theo định lý Stokes, con số của mỗi mặt là tổng của $\mathbf F$ dọc theo bốn cạnh của nó, đi ngược chiều kim đồng hồ khi nhìn từ bên ngoài. Đếm theo từng mặt thì sáu mặt có $24$ cạnh, nhưng cả hình lập phương chỉ có $12$ cạnh. Vậy mỗi cạnh được đi hai lần, cho mặt ở bên này và cho mặt ở bên kia, một lần đi và một lần về. Lại là cái túi của Oliver, lần này có góc.

![Hình 3. Hình lập phương và ba mặt của nó. Mỗi lối đi màu cam đi ngược chiều kim đồng hồ khi nhìn từ bên ngoài. Dọc theo cạnh màu xanh, lối đi trên mặt nam đi lên, còn lối đi trên mặt đông đi xuống.](figs/03-vi.svg)

Lập luận này không dùng tới trường cụ thể nào, cũng không dùng tới cỡ của hình lập phương. Vậy từ mỗi cái lồng nhỏ chảy ra $0$, và $0$ chia cho thể tích vẫn là $0$. Với mọi trường $\mathbf F$ có các đạo hàm riêng cấp hai liên tục, ta có

$$\operatorname{div}\operatorname{rot}\mathbf F=0.$$

Nếu khai triển ra thì được sáu đạo hàm riêng cấp hai, và theo định lý Schwarz chúng triệt tiêu từng cặp. Như vậy gradient, rot và độ phân kỳ làm thành một chuỗi, trong đó hai bước liền nhau luôn cho $0$. Bỏ bước ở giữa thì không còn như thế. Khi ấy $\operatorname{div}\nabla f$ là toán tử Laplace đã gặp ở nhiệt trong bức tường, và với $x^2y$ thì nó là $2y$.

![Hình 4. Cái chuỗi. Hai bước liền nhau cho 0.](figs/04-vi.svg)

::: {.verse}
**Không có lý do để quay**

| Gió đi theo dốc mà lên,
| Lên bao nhiêu nữa, về bên chỗ này
| Cũng bằng không cả, thì quay
| Làm chi cho mỏi cả ngày uổng công?
| Cánh đồi gió thổi mênh mông,
| Que gầy vẫn đứng mà không xoay mình.
:::

## Lúc nào cũng có một ngọn đồi chăng?

Thư trả lời của Edmund & Sons tới vào buổi trưa, và Oliver đọc hai lượt. Nếu chong chóng chỉ quay khi có lý do, cậu nghĩ, thì một chiếc chong chóng đứng yên phải là bằng chứng rằng có một ngọn đồi. Cậu bèn đi tìm ngọn đồi ấy trong bể thứ hai, cái bể có lỗ. Ở đó, tại mọi chỗ ngoài cái lỗ, guồng nhỏ cũng đứng yên.

Ở nhiều vùng đất thì cậu nghĩ đúng. Giả sử có một chỗ $A$ mà từ đó đi thẳng được tới mọi chỗ khác, không phải ra khỏi vùng đất, tức là một chỗ nhìn thấy mọi chỗ khác. Một vùng như thế gọi là có **hình sao**. Cho rot bằng $0$ ở khắp vùng. Từ $A$ ta đi thẳng tới $p$, đếm phần gió dọc đường, và gọi tổng ấy là độ cao của $p$. Gió của ngọn đồi này có phải là gió của ta không? Lấy một chỗ $q$ ở rất gần $p$. Tam giác có ba đỉnh $A$, $p$, $q$ nằm trong vùng đất, và không có chút rot nào đi qua nó. Theo định lý Stokes, tổng quanh mép của nó bằng $0$. Vậy độ cao của $q$ trừ độ cao của $p$ đúng bằng phần gió dọc theo bước nhỏ từ $p$ tới $q$. Ở mỗi chỗ, ngọn đồi dốc lên đúng như gió bảo.

![Hình 5. Bên trái là một vùng đất trong đó từ A nhìn thấy mọi chỗ. Đi từ A tới p, sang q rồi về A thì được 0. Bên phải là độ cao gom được khi đi quanh lỗ. Sau một vòng, ở cùng một chỗ nó lớn thêm 2π.](figs/05-vi.svg)

Quanh cái lỗ của bể thì không có chỗ $A$ nào như thế, vì phía sau lỗ luôn có phần không nhìn thấy. Và đi một vòng quanh lỗ thì được $2\pi$. Cứ sau mỗi vòng, ta lại cao thêm $2\pi$ ở cùng một chỗ, như trên cầu thang xoắn. Nhưng ở mỗi chỗ, ngọn đồi chỉ có một độ cao.

Trong không gian, cái lỗ của bể phải coi là cả một cây cột thẳng đứng. Nếu chỉ thiếu một điểm thì vẫn có ngọn đồi. Lý do là với mọi vành quanh điểm ấy, ta kéo được tấm lưới tránh sang một bên, nên tổng quanh vành nào cũng bằng $0$. Ánh sáng của ngọn nến, $\frac1{r^3}(x;y;z)$, chỉ hỏng ở ngọn lửa, rot của nó bằng $0$, và nó có một ngọn đồi: độ cao $-\frac1r$.

## Lúc nào cũng là rot của một trường chăng?

Từ chiếc guồng đứng yên, ta đã đi ngược lại tới một ngọn đồi. Từ cái lồng trống không có đi ngược lại được không? Nếu cái lồng không tìm thấy gì ở bất cứ đâu, trường ấy có phải là rot của một trường khác không? Trong một cái hộp không thiếu điểm nào thì lúc nào cũng đúng như vậy. Với $(0;0;1)$, ta tìm được ngay không chỉ một câu trả lời.

| Trường | Nó làm gì | Rot |
|---|---|---|
| $\bigl(-\frac12y;\frac12x;0\bigr)$ | xoay như cái đĩa | $(0;0;1)$ |
| $(-y;0;0)$ | chảy về tây, càng lên bắc càng nhanh | $(0;0;1)$ |
| $(0;x;0)$ | chảy về bắc, càng sang đông càng nhanh | $(0;0;1)$ |

![Hình 6. Ba trường, nhìn từ trên xuống. Ở mỗi chỗ, guồng nhỏ quay nhanh như nhau trong cả ba trường.](figs/06-vi.svg)

Hai trường bất kỳ trong số này chỉ khác nhau một thứ gió của ngọn đồi, mà thứ ấy thì guồng không nhận ra. Trường thứ hai trừ trường thứ nhất là $\bigl(-\frac12y;-\frac12x;0\bigr)$, tức là gradient của $-\frac12xy$. Với các trường khác không có mạch nước, có một công thức làm sẵn. Nó nằm trong khung ở phía dưới.

Còn ở đây, chỉ thiếu một điểm là đủ hỏng việc. Trong ánh sáng của ngọn nến, cái lồng không tìm thấy gì ở mọi chỗ ngoài ngọn lửa. Nếu ánh sáng ấy là rot của một trường thì qua một cái túi kín bọc quanh ngọn lửa, tất cả phải là $0$. Nhưng có $4\pi$ đi qua túi. Vậy quanh ngọn lửa, nó không phải là rot của trường nào.

| Trường tốt ở | Guồng nào cũng đứng yên: có ngọn đồi không? | Lồng nào cũng không gặp mạch nước: có phải là rot không? |
|---|---|---|
| một cái hộp không thiếu điểm nào | có | phải |
| không gian thiếu một cây cột | không phải lúc nào cũng có, $2\pi$ | phải |
| không gian thiếu một điểm | có | không phải lúc nào cũng thế, $4\pi$ |

Chữ "phải" ở hàng thứ hai và chữ "có" ở hàng thứ ba thì ở đây ta chấp nhận mà không chứng minh. Loại lỗ nào làm hỏng câu hỏi nào là cả một đề tài riêng, và quyển G4 sẽ bắt đầu với nó.

## Con đường đã đi

![Hình 7. Từ một chiếc chong chóng đứng yên tới câu hỏi trường nào sinh ra từ trường khác.](figs/07-vi.svg)

Kèm với thư trả lời là một chiếc chong chóng thứ hai, loại cánh cong, "dùng cho những cơn gió không có lý do". Nó quay suốt buổi chiều. Tối đến, người coi suối đặt lên bàn bếp một cái bát to, một dải giấy và một chiếc đèn pin. Với ba thứ này, ta thử được bao nhiêu điều của con suối?

## Bí mật toán học

> **Ngọn đồi không làm guồng nào quay:** nếu $f$ có các đạo hàm riêng cấp hai liên tục thì $\operatorname{rot}\nabla f=\mathbf 0$.
>
> **Trường rot không có mạch nước:** nếu $\mathbf F$ có các đạo hàm riêng cấp hai liên tục thì $\operatorname{div}\operatorname{rot}\mathbf F=0$.
>
> **Chiều ngược lại, tìm ngọn đồi:** nếu $\mathbf F$ có các đạo hàm riêng cấp một liên tục và $\operatorname{rot}\mathbf F=\mathbf 0$ trên một miền mở hình sao, thì $\mathbf F=\nabla f$ với một hàm $f$ nào đó.
>
> **Chiều ngược lại, tìm thế vector:** cho $\mathbf G=(G_1;G_2;G_3)$ có các đạo hàm riêng cấp hai liên tục và $\operatorname{div}\mathbf G=0$ trong một hộp mở, và $(x_0;y_0;z_0)$ là một điểm của hộp. Khi đó $\operatorname{rot}\mathbf A=\mathbf G$ với $\mathbf A=(A_1;A_2;0)$, trong đó
> $$\begin{gathered}A_1=\int_{z_0}^zG_2(x;y;t)\,dt-\int_{y_0}^yG_3(x;s;z_0)\,ds,\\A_2=-\int_{z_0}^zG_1(x;y;t)\,dt.\end{gathered}$$

Các chữ $t$ và $s$ chỉ chạy dọc đường từ $z_0$ tới $z$ và từ $y_0$ tới $y$. Muốn tìm ra công thức, ta thử một trường có con số thứ ba bằng $0$. Khi đó con số thứ nhất trong rot của nó chỉ còn $-\partial A_2/\partial z$, con số thứ hai chỉ còn $\partial A_1/\partial z$. Chúng phải bằng $G_1$ và $G_2$, nên ta cộng hai số này dọc theo $z$. Tích phân có $G_3$ được thêm vào để con số thứ ba đúng ở độ cao $z_0$. Ở độ cao khác, con số thứ ba là $G_3(x;y;z_0)$ trừ tích phân của $\partial G_1/\partial x+\partial G_2/\partial y$ từ $z_0$ tới $z$. Vì $\operatorname{div}\mathbf G=0$ nên tổng này bằng $-\partial G_3/\partial z$, và con số thứ ba trở thành $G_3(x;y;z)$. Ở đây ta cũng lấy tốc độ thay đổi ở bên trong dấu tích phân, như ở truyện trước. Một trường $\mathbf A$ như thế gọi là **thế vector** của $\mathbf G$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Lên rồi xuống thì được $0$ | Bốn đỉnh có độ cao $1,4,8,2$ | Không cần tính cũng biết gradient có rot bằng $0$ |
| Mỗi cạnh đi hai lần | Hình lập phương, đếm theo mặt thì $24$ cạnh, đếm thật thì $12$ | Biết rằng một trường rot không có mạch nước |
| Đi bộ mà dựng đồi | Tam giác $A$, $p$, $q$ | Tìm độ cao từ gió |
| Cầu thang xoắn | Cao thêm $2\pi$ ở cùng một chỗ | Tìm xem có lỗ không trước khi nói "ngọn đồi" |
| Cùng một rot, nhiều trường | Cái đĩa và hai dòng chảy từng lớp | Biết rằng lúc nào cũng cộng thêm được một ngọn đồi |

## Thử nghĩ xem

1. $(yz;xz;xy)$ có phải là gió của một ngọn đồi không? Nếu phải thì đồi nào?
2. Oliver nói cậu biết một trường có rot là $(x;y;-z)$ và một trường khác có rot là $(x;y;-2z)$. Bạn không tin câu nào? Hãy tìm trường kia bằng công thức, bắt đầu từ $(0;0;0)$.
3. Hai ngọn đồi trên cùng một vùng đất liền một dải có gió như nhau ở mọi chỗ. Chúng có thể khác nhau ở điểm gì?

::: {.answers}
**Lời giải.** 1. Rot là $(x-x;\ y-y;\ z-z)=\mathbf 0$, và cả không gian thì có hình sao. Vậy có một ngọn đồi, chẳng hạn $xyz$. 2. Câu thứ nhất. Độ phân kỳ là $1+1-1=1$, mà một trường rot thì không có mạch nước. Với $(x;y;-2z)$ thì được $0$. Công thức cho $A_1=yz$, vì ở độ cao $z_0=0$ ta có $G_3=0$, và $A_2=-xz$. Thử lại: rot của $(yz;-xz;0)$ là $(x;\ y;\ -z-z)$. 3. Chỉ khác nhau một độ cao cố định. Hiệu của chúng có gió là $\mathbf 0$, nên đi đường nào cũng không leo được chút nào, và hiệu ấy ở đâu cũng như nhau.
:::

## Ghi chú lịch sử

**Những cái ống không đứt giữa dòng.** Năm 1858, Hermann von Helmholtz, khi ấy là giáo sư giải phẫu và sinh lý học, đăng trên tạp chí Crelle một bài về chuyển động của chất lỏng lý tưởng. Ông vẽ những đường mà ở mỗi điểm đều chạy dọc theo trục xoay của chất lỏng, và gọi một bó những đường như thế là ống xoáy. Ông chứng tỏ rằng mỗi ống như thế phải khép kín hoặc chạy tới tận mép chất lỏng. Ông còn tả hai vòng xoáy chung một trục, xoay cùng chiều. Vòng đi sau co lại, chạy nhanh hơn rồi chui qua vòng đi trước, và trò ấy lặp lại với vai trò đổi cho nhau. Lúc đầu bài báo ít được chú ý. Về sau nó để lại dấu ấn trong công trình của Tait và Thomson.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Hermann Ludwig Ferdinand von Helmholtz", MacTutor History of Mathematics.*
