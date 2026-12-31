---
title: Cái xô cạn từ lúc nào?
form: 2
quote: "Tôi không buộc tội ai cả. Tôi chỉ muốn biết lúc sáu giờ kém mười lăm thì nước ở đâu."
by: "Giáo sư Abel, chủ tọa cuộc điều tra"
---

Chiếc xô được mang từ bờ hồ về, đặt lên một cái ghế giữa nhà giặt, vì chỉ có chiếc xô là chứng kiến từ đầu đến cuối. Buổi sáng nước trong xô cao 36 xentimét. Sáu giờ chiều họ thấy xô rỗng. Cái nút bịt lỗ dưới đáy nằm lăn bên cạnh, và những hòn đá xung quanh vẫn còn ướt. Xô cạn từ lúc nào? Giáo sư Abel mở cuộc điều tra, và ông có trong tay một chỉ dẫn mà ông mong sẽ giúp khép lại vụ này thật nhanh.

Nước ở chỗ lỗ thủng bị phần nước phía trên ép ra. Nước càng cao thì chảy càng nhanh, và tốc độ tỉ lệ với căn bậc hai của độ cao. Đó là phát hiện của Torricelli, ta tạm tin mà không chứng minh. Với chiếc xô thành thẳng đứng này, độ cao $h$ tính bằng xentimét và thời gian $t$ tính bằng phút, chỉ dẫn là

$$h'=-2\sqrt h.$$

Nếu nút bật ra lúc xô đầy thì nghiệm là $h=(6-t)^2$. Vì độ dốc của hàm này là $-2(6-t)$, mà $6-t$ là căn của $h$. Độ cao sau từng phút là 36, 25, 16, 9, 4, 1, 0. Sau sáu phút thì không còn gì, và từ đó độ cao mãi bằng 0.

![Hình 1. Chiếc xô sau khi nút bật ra. Nước càng thấp thì hạ càng chậm, và sau sáu phút là hết sạch.](figs/01-vi.svg)

Đó là tính xuôi. Muốn điều tra thì phải tính ngược. Ta biết đoạn cuối, một chiếc xô rỗng lúc sáu giờ, và biết đúng chỉ dẫn. Vậy hẳn phải cho phim chạy ngược được để xem nước quay về. Biết chỉ dẫn và một điểm là biết cả đường cong. Ở truyện 17.2 và 17.4 đã như thế.

## Ba bản tường trình

Trong phim chạy ngược thì nước dâng lên, nên chỉ dẫn mang dấu kia. Bây giờ $t$ là số phút trước sáu giờ, còn $y$ là độ cao:

$$y'=2\sqrt y,\qquad y(0)=0.$$

Alice, Oliver và giáo sư mỗi người tự tính xem phim chiếu những gì, rồi mỗi người nộp một bản tường trình.

| Số phút trước sáu giờ | Alice: độ cao (cm) | Oliver | Abel |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 2 | 4 | 0 | 0 |
| 4 | 16 | 4 | 0 |
| 6 | 36 | 16 | 4 |

Theo bản của Alice, xô cạn đúng lúc sáu giờ. Theo bản của Oliver thì sớm hơn hai phút, theo bản của giáo sư thì sớm hơn bốn phút. Ngài chủ tọa hỏi bản nào sai, rồi thử từng bản một. Đường của Alice là $t^2$. Độ dốc của đường này là $2t$, đúng bằng hai lần căn của $t^2$. Đường của Oliver là 0 cho đến phút 2, sau đó là $(t-2)^2$. Đến phút 2 thì độ dốc là 0, và hai lần căn của 0 cũng là 0. Sau đó độ dốc là $2(t-2)$, đúng như chỉ dẫn muốn. Ở chỗ hai mảnh gặp nhau, cả hai cùng có độ cao 0 và độ dốc 0, nên không có góc gãy. Bản của chính giáo sư cũng qua được y như vậy. Cả ba đều bắt đầu với chiếc xô rỗng lúc sáu giờ, và lúc nào cũng nghe lời chỉ dẫn.

![Hình 2. Ba cuốn phim bắt đầu với cùng một chiếc xô rỗng lúc sáu giờ. Trong phim của Oliver, độ cao còn bằng 0 thêm hai phút, trong phim của giáo sư là bốn phút. Chấm to là lúc nước bắt đầu dâng.](figs/02-vi.svg)

Có thể nộp bản thứ tư với 10 phút, hay với 200 phút. Thậm chí có cả bản trong đó xô chưa bao giờ đầy. Chỉ dẫn thì chính xác, chỗ xuất phát cũng chính xác, vậy mà vẫn không định được đường cong. Người ta nói nghiệm không **duy nhất**.

::: {.verse}
**Cuốn phim chạy ngược**

| Chiếc xô khô cạn đứng im,
| Ta cho từ cuối cuốn phim quay về.
| Nước đâu trở lại tràn trề,
| Men theo thành xô, bốn bề dâng cao.
| Hỏi rằng dâng tự khi nao?
| Năm giờ, bốn rưỡi, lúc nào cũng xong.
| Đem soi chỉ dẫn từng dòng,
| Soi đi soi lại, vẫn không lỗi gì.
:::

## Sợi dây không có ở đó

Đống tuyết khác chiếc xô ở điểm nào? Nếu hai đống tuyết chênh nhau 1 tấn thì hai tốc độ chênh nhau một phần mười tấn mỗi ngày. Nếu hai đống chênh nhau 0,01 tấn thì hai tốc độ chênh nhau 0,001. Hai tốc độ như bị buộc vào nhau bằng một sợi dây, và hai đống càng gần bằng nhau thì dây càng ngắn. Ở đây dây luôn dài bằng một phần mười độ chênh giữa hai đống.

Với chiếc xô, ta so độ cao 0 với một độ cao nhỏ $y$.

| Độ cao $y$ (cm) | Chỉ dẫn cho 0 | Chỉ dẫn cho $y$ | Hiệu của chỉ dẫn chia cho hiệu độ cao |
|---:|---:|---:|---:|
| 1 | 0 | 2 | 2 |
| 0,01 | 0 | 0,2 | 20 |
| 0,0001 | 0 | 0,02 | 200 |

Cột cuối tăng mãi không dừng. Không số cố định nào đủ lớn cho mọi dòng, tức là không có sợi dây như thế, và cuốn phim có thể rời số 0 mà không cần ai đẩy. Nếu có một số cố định $L$ sao cho chỉ dẫn cho hai độ cao không bao giờ chênh nhau quá $L$ lần hiệu độ cao, thì ta nói chỉ dẫn có một sợi dây với hệ số $L$. Tên thường gọi là **điều kiện Lipschitz**, và $L$ gọi là **hằng số Lipschitz**. Với tuyết, $L=\frac1{10}$.

![Hình 3. Bên trái là chỉ dẫn có dây: không đường nào nối hai điểm của đường cong dốc hơn L, và ở đây L bằng 1. Bên phải, càng gần 0 thì các đường nối càng dốc.](figs/03-vi.svg)

Có dây thì có nhiều nhất một nghiệm, và cách chứng minh giống như với cốc nước ở truyện 17.2. Gọi $d$ là hiệu của hai nghiệm và $D=d^2$. Độ dốc của $D$ là $2dd'$, và nhờ sợi dây, độ dốc ấy nhiều nhất là $2LD$. Cốc nước ở truyện 17.2 phải đầy lên, vì tuyết vơi đi. Còn ở đây $D$ có thể lớn lên, nên ta nhân với một cốc nước vơi dần, $e^{-2Lt}$. Theo quy tắc đạo hàm của tích, $De^{-2Lt}$ có độ dốc nhiều nhất là 0. Vậy tích này không bao giờ tăng. Lúc đầu tích bằng 0, và vì là một bình phương nhân với một số dương nên không thể xuống dưới 0. Vậy tích mãi bằng 0, và hai nghiệm chỉ là một.

Vẫn cách tính ấy cho biết thêm một điều. Nếu lúc đầu hai nghiệm không trùng nhau thì sau thời gian $t$ khoảng cách giữa chúng nhiều nhất bằng $e^{Lt}$ lần lúc đầu. Hai nút bấc ở truyện 17.1 có dây với $L=1$ và xuất phát cách nhau 20 xentimét. Sau 3 mét, giới hạn là $0{,}2\cdot e^3$, khoảng 4 mét, và quả thật chúng đã cách nhau đúng chừng ấy.

## Đoán, rồi thay vào

Sợi dây cho biết không có hai nghiệm. Thế có nghiệm nào không? Với tuyết, ta đã có công thức. Với một chỉ dẫn không có công thức thì phải tự dựng nghiệm lên, và việc dựng bắt đầu bằng một lần đoán sai.

Lấy $y'=y$ với $y=1$ lúc đầu. Đoán kiểu lười nhất là chẳng có gì xảy ra, $y$ cứ là 1. Ta thay vào chỉ dẫn. Khi đó độ dốc luôn là 1, và cộng dồn lại được $1+t$. Vẫn sai, nhưng đã khá hơn. Ta thay vào lần nữa: độ dốc là $1+t$, cộng dồn lại được $1+t+\frac{t^2}2$. Mỗi lần đoán là giá trị lúc đầu cộng với tổng dồn của chỉ dẫn dọc theo lần đoán trước. Đó là **phép lặp Picard**.

| Lần đoán | Công thức | Giá trị tại $t=1$ |
|---:|---|---:|
| 0 | $1$ | 1 |
| 1 | $1+t$ | 2 |
| 2 | $1+t+\frac{t^2}{2}$ | 2,5 |
| 3 | $1+t+\frac{t^2}{2}+\frac{t^3}{6}$ | 2,6667 |
| 5 | thêm hai số hạng | 2,7167 |

Ở đó nghiệm $e^t$ có giá trị 2,7183. Chuỗi ở bức tường vòi nước của Chương 16 đã hiện ra, dù không ai gọi.

![Hình 4. Các lần đoán cho y' = y. Lần nào cũng tốt hơn lần trước và bám theo nghiệm được lâu hơn.](figs/04-vi.svg)

Tại sao các lần đoán ổn định dần? Tại $t=1$, chúng thay đổi lần lượt 1; 0,5; 0,1667; 0,0417. Mỗi thay đổi bằng thay đổi trước đó chia cho 2, cho 3, cho 4. Đó là do việc cộng dồn, vì cộng dồn $t$ thì được $\frac{t^2}2$, cộng dồn $\frac{t^2}2$ thì được $\frac{t^3}6$. Với một chỉ dẫn khác có dây, mỗi vòng có thể còn nhân thay đổi lên $L$ lần, nhưng $L$ giữ nguyên mà số chia thì tăng, nên số chia thắng. Các thay đổi có tổng hữu hạn, và tổng ấy lớn nhất ở cuối khoảng thời gian. Vậy một cận dùng chung được cho mọi lúc, và đó chính là hội tụ đều ở Chương 14. Nhờ vậy ta được phép thay chính giới hạn vào chỉ dẫn. Đoán tiếp từ giới hạn thì lại được giới hạn, mà đường cong nào đưa vào rồi lấy ra vẫn y nguyên thì đó là nghiệm.

## Chỉ trong chiếc hộp

Có một điều phải để ý. Sợi dây thường chỉ có trong một chiếc hộp quanh chỗ xuất phát. Chỉ dẫn của quả cầu tuyết $y'=y^2$ ở truyện 17.3 không có dây chung cho mọi độ cao. Ta lấy chỗ xuất phát $y=1$ và chiếc hộp cao thêm 1 về phía trên, 1 về phía dưới, và rộng 1 sang mỗi bên. Trong hộp, $y$ nhiều nhất là 2 nên độ dốc nhiều nhất là 4. Muốn ra khỏi hộp từ phía trên, đường cong phải leo thêm 1, và việc đó cần ít nhất một phần tư đơn vị thời gian. Suốt chừng ấy mọi lần đoán đều ở trong hộp, và suốt chừng ấy chắc chắn có nghiệm. Thật ra nghiệm sống đến tận $t=1$. Ở đây định lý hứa dè dặt hơn sự thật, nhưng ta có thể đặt một chiếc hộp mới quanh điểm cuối rồi đi tiếp.

![Hình 5. Chiếc hộp quanh chỗ xuất phát. Khi độ dốc nhiều nhất là 4, không đường cong nào ra được phía trên hay phía dưới trước một phần tư đơn vị thời gian.](figs/05-vi.svg)

Còn nếu không có dây? Chỉ cần chỉ dẫn liên tục thì gần chỗ xuất phát vẫn có ít nhất một nghiệm. Đó là một định lý của Peano, ta tạm tin mà không chứng minh. Chiếc xô cho thấy có thể có nhiều hơn một.

## Con đường đã đi

![Hình 6. Chỉ dẫn liên tục thì có nghiệm. Phải có dây thì nghiệm mới là duy nhất. Không có dây thì chuyện như chiếc xô có thể xảy ra.](figs/06-vi.svg)

Thế là cuộc điều tra đành khép lại mà không có kết luận. Chỉ dẫn không trả lời được là mấy giờ. Chỉ những hòn đá ướt nói được đôi chút: bác Lummane bảo ở chỗ gió thế này đá khô trong khoảng nửa giờ, vậy xô cạn chưa quá chừng ấy. Giáo sư gấp hồ sơ lại rồi mở một hồ sơ khác. Trong đó là chỉ dẫn cho cái hồ mà mọi dòng tuyết tan đều đổ vào. Chỉ dẫn này thì hộp nào cũng có dây, nên có đúng một ngày mai. Nước hồ có dâng đến bậc cửa không, ai cũng muốn biết. Nhưng giáo sư đã thử mọi cách trong cuốn sách này mà không ra công thức nào. Làm sao lấy được một con số từ một ngày mai chắc chắn có, mà không ai viết ra được?

## Bí mật toán học

> **Điều kiện Lipschitz.** Hàm số $f(x,y)$ thỏa mãn điều kiện này theo $y$ trên tập hợp $R$ nếu có một số $L\ge0$ với $|f(x,y)-f(x,z)|\le L\,|y-z|$ với mọi $(x,y)$ và $(x,z)$ thuộc $R$.
>
> **Định lý (Picard và Lindelöf).** Cho $R$ là hình chữ nhật $|x-x_0|\le a$, $|y-y_0|\le b$. Cho $f$ liên tục trên $R$ với $|f|\le M$, $M>0$, và thỏa mãn điều kiện Lipschitz theo $y$. Đặt $c=\min\left(a,\frac bM\right)$. Khi đó
> $$y'=f(x,y),\qquad y(x_0)=y_0$$
> có đúng một nghiệm với $|x-x_0|\le c$.
>
> **Phép lặp Picard.** Các hàm số $\varphi_0=y_0$ và $\varphi_{n+1}(x)=y_0+\int_{x_0}^xf(t,\varphi_n(t))\,dt$ hội tụ đều đến nghiệm ấy.
>
> **Hai chỗ xuất phát.** Với hai nghiệm $y$ và $z$ trong $R$ ta có $|y(x)-z(x)|\le|y(x_0)-z(x_0)|\,e^{L|x-x_0|}$.

Cách đọc các ký hiệu: $\varphi_n$ là lần đoán thứ $n$. $M$ là độ dốc lớn nhất trong hộp, $L$ là hệ số của sợi dây, còn $c$ cho biết lời hứa có hiệu lực đến đâu. Nếu độ dốc của $f$ khi chỉ thay đổi $y$ (đạo hàm riêng của $f$ theo $y$) không bao giờ có độ lớn vượt quá $L$, thì theo định lý giá trị trung bình ở Chương 8, có một sợi dây với hệ số $L$ ấy.

*Chứng minh.* Ta xét $x\ge x_0$. Phía bên kia suy ra bằng cách lấy đối xứng. Theo định lý cơ bản ở Chương 11, một hàm liên tục $y$ là nghiệm khi và chỉ khi $y(x)=y_0+\int_{x_0}^xf(t,y(t))\,dt$.

Các lần đoán không ra khỏi $R$, vì $|\varphi_{n+1}(x)-y_0|\le M(x-x_0)\le Mc\le b$. Các thay đổi thỏa mãn

$$|\varphi_{n+1}(x)-\varphi_n(x)|\le\frac{ML^n(x-x_0)^{n+1}}{(n+1)!}.$$

Với $n=0$ ta vừa thấy điều này. Từ $n$ sang $n+1$, ta thay vào tích phân, có $L$ đứng trước. Tổng của các cận này hội tụ, giống chuỗi của $e^{Lc}$. Vậy $\varphi_n$ hội tụ đều đến một hàm liên tục $y$. Nhờ sợi dây, $f(t,\varphi_n(t))$ hội tụ đều đến $f(t,y(t))$, nên được phép đưa giới hạn vào trong tích phân, và $y$ là nghiệm.

Với hai nghiệm, đặt $D=(y-z)^2$. Khi đó $D'=2(y-z)(f(x,y)-f(x,z))\le2LD$, nên $\bigl(De^{-2L(x-x_0)}\bigr)'\le0$ và $D(x)\le D(x_0)e^{2L(x-x_0)}$. Lấy căn ta được khẳng định cuối cùng, và khi xuất phát như nhau thì $y=z$. Đây là một trường hợp đơn giản của bất đẳng thức Grönwall.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nghiệm không duy nhất | Ba cuốn phim bắt đầu với cùng một chiếc xô rỗng | Nhắc phải cẩn thận trước khi nói đến nghiệm duy nhất |
| Điều kiện Lipschitz | Sợi dây buộc hai tốc độ vào nhau | Đúng một ngày mai |
| Lại là cốc nước | Một bình phương bắt đầu từ 0 và không tăng được | Chứng minh chỉ có một nghiệm |
| Phép lặp Picard | Lần đoán lười biếng được thay vào chỉ dẫn | Dựng nghiệm mà không cần công thức |
| Chiếc hộp | Đường cong không ra được trước một phần tư đơn vị thời gian | Lời hứa có hiệu lực bao lâu |

## Thử nghĩ xem

1. Lấy $y'=2xy$ với $y(0)=1$ và bắt đầu từ lần đoán 1. Tìm ba lần đoán tiếp theo. Chúng tiến đến hàm nào?
2. Hàm $f(y)=|y|$ có dây trên cả trục số không? Còn $\sqrt{|y|}$?
3. Với $y'=1+y^2$, $y(0)=0$, lấy chiếc hộp có $a=b=1$. Định lý hứa đến đâu? Nghiệm là $\tan x$. Thật ra nghiệm đi được đến đâu?

::: {.answers}
**Lời giải.** 1. Đó là $1+x^2$, rồi $1+x^2+\frac{x^4}2$, rồi $1+x^2+\frac{x^4}2+\frac{x^6}6$. Chúng tiến đến $e^{x^2}$. 2. Có, với $L=1$, vì $\bigl||y|-|z|\bigr|\le|y-z|$. Hàm căn thì không, vì giữa 0 và $y$ tỉ số là $\frac1{\sqrt{|y|}}$, và gần 0 tỉ số này lớn hơn mọi số cho trước. 3. Trong hộp $1+y^2\le2$, nên $M=2$ và $c=\frac12$. Hàm tang đi được đến $\frac\pi2\approx1{,}57$.
:::

## Ghi chú lịch sử

**Cậu bé đi bộ đến trường.** Giuseppe Peano lớn lên ở một trang trại nước Ý, và hằng ngày đi bộ năm kilômét đến trường ở Cuneo rồi lại đi bộ về. Năm 1886 ông chứng minh rằng $y'=f(x,y)$ có nghiệm chỉ cần $f$ liên tục. Trước đó Cauchy và Lipschitz phải cần đến những điều kiện mạnh hơn. Bốn năm sau ông chỉ ra rằng nghiệm không nhất thiết duy nhất. Ví dụ của ông là $y'=3y^{2/3}$ với $y(0)=0$.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Giuseppe Peano", MacTutor History of Mathematics, Đại học St Andrews.*

**Bữa tiệc và bất đẳng thức.** Tháng 5 năm 1899, Thomas Hakon Grönwall cùng một người bạn uống say trong một bữa tiệc ở Stockholm và làm hỏng vài thứ của trường đại học. Ông bị cấm vào trường nửa năm, thấy như thế là quá nặng nên bỏ sang Berlin. Ông trở thành kỹ sư, năm 1904 sang Hoa Kỳ và làm việc cho các nhà máy thép. Năm 1912 ông quay lại với toán học, và năm 1919 ông chứng minh bất đẳng thức mang tên mình.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Thomas Hakon Gronwall", MacTutor History of Mathematics, Đại học St Andrews.*
