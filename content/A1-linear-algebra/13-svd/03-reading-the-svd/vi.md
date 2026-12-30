---
title: Chiếc ô trong cỗ máy
form: 2
quote: "Tôi cho ô vào máy, chẳng thấy gì chui ra. Thế mà người ta bảo máy chạy tốt lắm."
by: "Bác nông dân, đứng dưới mưa"
---

Bác nông dân cho chiếc ô vào máy, và giờ bác đến đòi lại.

Bác mua mấy cỗ máy cũ chỉ để chặn đống rơm, và lẽ ra chuyện chỉ có thế. Nhưng một cỗ có tấm biển $\begin{pmatrix}3&0\\4&0\end{pmatrix}$, nhìn mãi cũng tò mò. Bác đút thử cây chổi, đặt nằm ngang, máy trả ra một cây sào hái lê dài gấp năm. Bác đút cái cào, cũng được như vậy. Đến lúc trời đổ mưa, bác nghĩ: giá có chiếc ô to gấp năm thì che được cả đống rơm. Ô đang ướt nên bác dựng đứng ô mà cho vào, cán chúc xuống dưới. Chẳng có gì chui ra. Bác đợi đến bữa tối, rồi khiêng cỗ máy lên xe bò, chở thẳng đến nhà giáo sư.

Oliver ghé mắt vào khe trước, rồi vòng ra ghé mắt vào khe sau. Nhìn xuyên qua máy thấy rõ đôi ủng của bác nông dân. Vậy chiếc ô ở đâu?

::: {.verse}
**Lời bác nông dân**

| Tôi đưa chổi, máy trả sào,
| Cho cào tay ngắn, ra cào dài ghê.
| Dựng ô cho đứng chỉnh tề,
| Đợi qua bữa tối, chưa về tới nơi.
| Nhìn qua khe máy, trời ơi,
| Thấy luôn bờ giậu, ô tôi chẳng còn.
:::

## Đọc các mặt số

Lắc máy cũng vô ích. Cô bé Alice tính xem phải chỉnh ba cỗ máy trên bánh xe thế nào để chúng làm đúng việc của cỗ máy này. Cột thứ nhất trên biển là $(3;4)$, dài $5$. Cột thứ hai là $(0;0)$. Vậy mũi tên nằm ngang được kéo thành $5$, mũi tên đứng bị ép về $0$, và máy đầu không cần xoay gì cả. Máy cuối xoay mũi tên nằm ngang về hướng $(3;4)$, tức là $53{,}1$ độ sang trái.

Trong hai giá trị kỳ dị có một số bằng $0$, và chiếc ô đã đứng đúng theo hướng ấy. Số lượng giá trị kỳ dị khác $0$ gọi là **hạng** của cỗ máy. Hạng đếm những hướng đôi một vuông góc mà máy còn giữ lại được. Cỗ máy làm hỏng bữa trưa có hạng $2$, cỗ máy này có hạng $1$.

Đếm số $0$ trên biển thì không biết được hạng. Tấm biển $\begin{pmatrix}1&1\\1&1\end{pmatrix}$ chẳng có số $0$ nào, thế mà hai giá trị kỳ dị lại là $2$ và $0$: máy đưa $(1;1)$ đến $(2;2)$, còn $(1;-1)$ thì đến $(0;0)$.

![Hình 1. Cỗ máy làm gì với mũi tên nằm ngang và với mũi tên đứng.](figs/01-vi.svg)

## Oliver ngồi đợi với cái rổ

Oliver chưa chịu. Cậu nghĩ chiếc ô chỉ mắc kẹt, trước sau gì cũng ra. Mấy cây sào đều bay ra theo hướng $(3;4)$. Thế là cậu ôm một cái rổ to, đứng ở phía vuông góc với hướng ấy, chỗ rộng rãi đủ cho một chiếc ô. Cậu đứng suốt một tiếng. Bác nông dân cho vào một cái chĩa, hai cọc đậu và một cái thìa gỗ, thứ thì đặt ngang, thứ thì đặt chéo. Tất cả đều bay vụt qua trước mặt Oliver theo hướng $(3;4)$, hoặc theo hướng ngược hẳn lại.

Trong cả khu vườn, cậu đã chọn đúng cái chỗ mà không món đồ nào từ máy này đến được. Cho gì vào cũng thế, máy giữa làm mọi thứ nằm ngang, rồi máy cuối xoay những thứ nằm ngang vào cùng một đường thẳng. Phía trước khe có hai gian: một gian cho những gì được kéo, một gian cho những gì bị mất. Phía sau khe cũng có hai gian: một gian đồ vật đến được, một gian không bao giờ có gì đến. Mũi tên dài $0$ thì gian nào cũng có. Trong bảng, "chỉ có 0" nghĩa là gian ấy không có gì khác ngoài mũi tên này, coi như bỏ trống.

| Gian | Tên gọi | Máy của bác nông dân | Máy $\begin{pmatrix}3&0\\4&5\end{pmatrix}$ | Máy của cô nặn tượng |
|---|---|---|---|---|
| Phía trước, được kéo | Không gian hàng | đường thẳng qua (1; 0) | cả mặt phẳng | cả mặt phẳng |
| Phía trước, bị mất | Không gian nghiệm | đường thẳng qua (0; 1) | chỉ có 0 | chỉ có 0 |
| Phía sau, đến được | Không gian cột | đường thẳng qua (3; 4) | cả mặt phẳng | một mặt phẳng nghiêng |
| Phía sau, không đến được | Không gian nghiệm trái | đường thẳng qua (−4; 3) | chỉ có 0 | đường thẳng qua (1; −1; −1) |

![Hình 2. Bốn gian của cỗ máy. Oliver đứng ở gian thứ tư.](figs/02-vi.svg)

Đây là bốn không gian con của chương 5. Hồi đó phải khử hết một trang giấy mới tìm ra. Với ba cỗ máy, chúng bày sẵn trước mắt. Nhắc lại chương 4: một số mũi tên sinh ra một gian nếu mọi mũi tên trong gian ấy đều là tổng các bội của chúng, và chúng là cơ sở nếu không mũi tên nào thừa. Trong chữ thập đi vào, những cánh ứng với giá trị kỳ dị khác $0$ sinh ra không gian hàng, các cánh còn lại sinh ra không gian nghiệm. Các cánh của chữ thập đi ra cũng chia như thế thành không gian cột và không gian nghiệm trái. Những cánh này đều dài $1$ và đôi một vuông góc, nên gian nào cũng có một cơ sở rất tiện để đo. Hạng bằng $r$ thì mỗi phía có $r$ cánh dùng được. Các cánh còn lại, ở phía trước thuộc gian bị mất, ở phía sau thuộc gian không đến được.

Gian thứ tư cũng có ích. Mọi thứ đi ra từ máy của cô nặn tượng đều vuông góc với $(1;-1;-1)$, nên số thứ nhất luôn bằng tổng hai số kia. Ai đưa cho bạn $(5;1;1)$ thì bạn biết ngay mũi tên ấy không từ máy này mà ra, vì $1+1$ không bằng $5$.

## Số nào nhân với 0 cũng bằng 0

Nếu cầm chiếc ô nghiêng thì sao? Alice thử mũi tên $(1;1)$, tức là một bước theo chiều ngang và một bước lên trên. Máy giữ phần thứ nhất, bỏ phần thứ hai, và trả ra $(3;4)$. Mũi tên $(1;3)$ cũng thành $(3;4)$. Mũi tên $(1;0)$ cũng vậy.

![Hình 3. Ba chiếc ô khác nhau đi vào, lần nào cũng ra cùng một cây sào.](figs/03-vi.svg)

Vì thế, người đứng sau máy không cách nào biết được chiếc nào đã đi vào. Phần đứng của chiếc ô không kẹt ở đâu cả. Phần ấy đã bị nhân với $0$, mà số nào nhân với $0$ cũng bằng $0$. Nhìn số $0$ thì không biết trước đó là $1$ hay $3$. Oliver đặt cái rổ xuống. Alice giảng lại cho bác nông dân, bác lịch sự nghe đến hết rồi hỏi bao giờ thì lấy được ô. Giáo sư đưa cho bác chiếc ô của mình.

## Ban nhạc hai người

Trời còn mưa nên bác nông dân ở lại uống trà. Bác thổi kèn tuba trong ban nhạc của làng, và bác thấy lạ là ba cỗ máy lại làm việc lần lượt. Trong ban nhạc thì mọi người chơi cùng lúc, người nghe nghe được tổng của tất cả. Alice thử xem có tháo cỗ máy theo kiểu ấy được không. Cô theo riêng cánh thứ nhất đi qua cả ba máy, rồi theo riêng cánh thứ hai. Thế là có hai nhạc công làm việc bên cạnh nhau.

Mỗi nhạc công có một cánh $\mathbf v$, một số $\sigma$ và một cánh $\mathbf u$. Họ dùng tích vô hướng của chương 1 để đo xem mũi tên đi được bao xa dọc theo $\mathbf v$, nhân số đo ấy với $\sigma$, rồi gửi kết quả ra theo $\mathbf u$. Trong máy $\begin{pmatrix}3&0\\4&5\end{pmatrix}$, người thứ nhất có $\mathbf v_1=(0{,}707;0{,}707)$, $\sigma_1=6{,}708$ và $\mathbf u_1=(0{,}316;0{,}949)$. Người thứ hai có $\mathbf v_2=(-0{,}707;0{,}707)$, $\sigma_2=2{,}236$ và $\mathbf u_2=(-0{,}949;0{,}316)$. Khi mũi tên $(1;0)$ đi vào, cả hai đo được cùng một độ dài, nhưng số đo của người thứ hai mang dấu trừ, vì hình chiếu của mũi tên rơi vào nửa phía sau của cánh (Hình 4).

| Nhạc công | Đo được | Nhân với σ của mình | Gửi ra |
|---|---|---|---|
| Người thứ nhất | 0,707 | 0,707 · 6,708 = 4,743 | (1,5; 4,5) |
| Người thứ hai | −0,707 | −0,707 · 2,236 = −1,581 | (1,5; −0,5) |
| Cả hai cộng lại | | | (3; 4) |

![Hình 4. Mũi tên (1; 0) đến với cả hai nhạc công, và hai câu trả lời của họ cộng lại thành (3; 4).](figs/04-vi.svg)

Cột cuối của bảng được tính như sau: $4{,}743\cdot0{,}316\approx1{,}5$ và $4{,}743\cdot0{,}949\approx4{,}5$. Mỗi nhạc công cũng là một cỗ máy nhỏ, nên cũng có tấm biển của mình. Ta vừa tìm được cột thứ nhất của tấm biển, vì đó là nơi $(1;0)$ đi đến. Muốn có cột thứ hai thì cho mũi tên $(0;1)$ vào. Người thứ nhất lại đo được $0{,}707$ và lại gửi ra $(1{,}5;4{,}5)$. Người thứ hai lần này đo được $+0{,}707$, nên câu trả lời đổi dấu thành $(-1{,}5;0{,}5)$. Hai tấm biển đây:

$$\begin{pmatrix}3&0\\4&5\end{pmatrix}=\begin{pmatrix}1{,}5&1{,}5\\4{,}5&4{,}5\end{pmatrix}+\begin{pmatrix}1{,}5&-1{,}5\\-0{,}5&0{,}5\end{pmatrix}$$

![Hình 5. Cộng hai tấm biển của hai nhạc công thì được tấm biển của cả cỗ máy.](figs/05-vi.svg)

Tấm biển của một nhạc công là tích của một cột với một hàng, $\sigma\,\mathbf u\mathbf v^{\mathsf T}$. Chẳng hạn, số ở góc trên bên phải bằng $\sigma$ nhân số thứ nhất của $\mathbf u$ nhân số thứ hai của $\mathbf v$. Vì vậy hàng nào cũng là một bội của cùng một hàng $\mathbf v^{\mathsf T}$, và tấm biển có hạng $1$. Còn cỗ máy nào cũng là tổng của các nhạc công như thế, hạng bằng bao nhiêu thì có bấy nhiêu người:

$$A=\sigma_1\mathbf u_1\mathbf v_1^{\mathsf T}+\sigma_2\mathbf u_2\mathbf v_2^{\mathsf T}+\dots+\sigma_r\mathbf u_r\mathbf v_r^{\mathsf T}$$

Máy của bác nông dân chỉ có một nhạc công, và hễ cái gì đứng thẳng là ông này không nghe thấy. Giá trị kỳ dị cho biết ai chơi to, ai chơi nhỏ. Nếu người thứ hai chơi rất nhỏ thì có thể cho ông về nghỉ. Khi ấy thiếu mất bao nhiêu, đến truyện 13.6 ta sẽ tính.

## Diện tích

Cho một hình vuông cạnh $1$ vào máy $\begin{pmatrix}3&0\\4&5\end{pmatrix}$. Phép xoay không làm thay đổi diện tích. Phép kéo thì nhân diện tích với $\sqrt{45}\approx6{,}71$ rồi với $\sqrt5\approx2{,}24$, nhân lại là $\sqrt{225}=15$ lần. Vậy với bảng số vuông, tích các giá trị kỳ dị là hệ số nhân của diện tích, và đó cũng là định thức bỏ dấu đi. Bác nông dân cứ nghĩ số trên biển càng lớn thì đồ vật chui ra càng to. Nhưng tấm biển $\begin{pmatrix}1000&1000\\1000&1000\end{pmatrix}$ có giá trị kỳ dị $2000$ và $0$, nên cánh đồng nào vào máy cũng thành một đường thẳng, diện tích bằng $0$.

![Hình 6. Qua máy $\begin{pmatrix}3&0\\4&5\end{pmatrix}$, hình vuông diện tích 1 thành hình bình hành diện tích 15. Qua máy của bác nông dân, hình vuông chỉ còn là một đoạn thẳng.](figs/06-vi.svg)

## Đường quay về

Muốn làm ngược ba việc thì phải bắt đầu từ việc cuối cùng, như cởi giày rồi mới cởi tất. Máy cuối xoay trở lại, máy giữa đã nhân ở đâu thì chia ở đó, rồi máy đầu xoay trở lại:

$$A^{-1}=V\,\Sigma^{-1}\,U^{\mathsf T}$$

Ở máy $\begin{pmatrix}3&0\\4&5\end{pmatrix}$, khi quay về, cánh dài được nhân với $1/6{,}71\approx0{,}15$ và cánh ngắn được nhân với $1/2{,}24\approx0{,}45$. Lúc đi cánh nào được kéo ít nhất thì lúc về phải kéo mạnh nhất. Còn với máy của bác nông dân thì phải chia cho $0$, nên không có đường về.

![Hình 7. Đường quay về. Các máy đứng theo thứ tự ngược lại, và hai độ dài chuyển thành phép chia.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Năm điều đọc được từ ba cỗ máy. Đọc điều nào trước cũng được.](figs/08-vi.svg)

Tạnh mưa, bác nông dân đánh xe về, che chiếc ô của giáo sư, cỗ máy lắc lư phía sau. Từ nay bác chỉ dùng máy để làm cọc đậu. Alice viết lời cho buổi hòa nhạc sắp tới của ban nhạc làng, và bác hứa sẽ tự mình thổi phần của người thứ nhất:

::: {.verse}
**Ban nhạc hai người**

| Ông thứ nhất nghe nốt,
| Thổi vang khắp cả nhà.
| Ông thứ hai thổi nhỏ,
| Chỉ bằng một phần ba.
|
| Chẳng ai chờ ai cả,
| Hai ông cùng cất lên.
| Cộng hai phần nhạc lại,
| Ra bảng số còn nguyên.
:::

Ra đến cổng, bác nông dân còn ngoái lại. Bác hàng xóm cũng mua một cỗ máy cũ, và từ hôm đó hai người không nhìn mặt nhau, vì ai cũng bảo máy của mình mạnh hơn. Bây giờ các mặt số đã bày ra cả rồi, chắc phải có người phân xử được. Trong hai cỗ máy, cỗ nào mạnh hơn?

## Bí mật toán học

> Cho $A=U\Sigma V^{\mathsf T}$ có $m$ hàng, $n$ cột và có đúng $r$ giá trị kỳ dị dương.
>
> **Hạng:** $r$ là hạng của $A$.
>
> **Bốn cơ sở:** $\mathbf v_1,\dots,\mathbf v_r$ của không gian hàng và $\mathbf v_{r+1},\dots,\mathbf v_n$ của không gian nghiệm. $\mathbf u_1,\dots,\mathbf u_r$ của không gian cột và $\mathbf u_{r+1},\dots,\mathbf u_m$ của không gian nghiệm trái.
>
> **Tổng các phần hạng một:** $A\mathbf x=\sigma_1(\mathbf v_1\cdot\mathbf x)\,\mathbf u_1+\dots+\sigma_r(\mathbf v_r\cdot\mathbf x)\,\mathbf u_r$.
>
> **Diện tích, thể tích:** nếu $A$ là ma trận vuông thì $|\det A|=\sigma_1\sigma_2\cdots\sigma_n$.
>
> **Nghịch đảo:** nếu $A$ là ma trận vuông và không giá trị kỳ dị nào bằng $0$ thì $A^{-1}=V\Sigma^{-1}U^{\mathsf T}$, với các giá trị kỳ dị là $1/\sigma_n\ge\dots\ge1/\sigma_1$.

Không gian nghiệm gồm các $\mathbf x$ có $A\mathbf x=\mathbf 0$. Không gian nghiệm trái gồm các $\mathbf y$ có $A^{\mathsf T}\mathbf y=\mathbf 0$, tức là những mũi tên vuông góc với mọi thứ đi ra. Dấu chấm trong $\mathbf v_1\cdot\mathbf x$ là tích vô hướng, cho biết $\mathbf x$ đi được bao xa dọc theo $\mathbf v_1$.

Chỉ biết các giá trị kỳ dị thì chưa biết điều gì xảy ra khi máy chạy hai lần. Với máy $\begin{pmatrix}3&0\\4&5\end{pmatrix}$, tích $AA$ có tấm biển $\begin{pmatrix}9&0\\32&25\end{pmatrix}$, và lực kéo mạnh nhất là $41{,}2$ chứ không phải $6{,}71\cdot6{,}71\approx45$. Mũi tên dài nhất lúc đi ra không trùng với cánh mà máy kéo mạnh nhất, nên lần thứ hai mũi tên ấy không được kéo hết sức nữa. Với cỗ máy phải chạy cả trăm lần, hãy dùng các vector riêng của chương 8.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hạng | Số hướng còn sống sót | Xem cỗ máy giữ được bao nhiêu |
| Không gian nghiệm | Chiếc ô đứng thành số 0 | Biết cái gì bị mất |
| Không gian cột | Mọi cây sào bay ra theo một đường | Biết những kết quả nào có thể có |
| Không gian nghiệm trái | Chỗ Oliver đứng đợi hoài | Nhận ra kết quả không thể có |
| Các phần hạng một | Nhạc công đo, nhân, rồi gửi đi | Tách bảng số thành phần to và phần nhỏ |
| Tích các $\sigma$ | Hình vuông nhỏ thành hình có diện tích 15 | Tìm hệ số nhân của diện tích |
| Nghịch đảo | Ba máy theo thứ tự ngược, dùng 1/σ | Quay về, khi không σ nào bằng 0 |

## Thử nghĩ xem

1. Một cỗ máy nhận ba số và trả ra năm số. Các giá trị kỳ dị là $4$, $2$ và $0$. Mỗi gian trong bốn gian của máy cần bao nhiêu mũi tên dài $1$, đôi một vuông góc, để sinh ra?
2. Cho chiếc ô vào máy $\begin{pmatrix}0&3\\0&0\end{pmatrix}$. Cầm ô thế nào thì mất ô, cầm thế nào thì ô được kéo mạnh nhất? Ô đi ra theo hướng nào?
3. Một cỗ máy vuông có chín con số, với các giá trị kỳ dị $4$, $2$ và $0{,}5$. Máy làm thể tích của một khối lập phương thay đổi thế nào? Trên đường về, lực kéo mạnh nhất là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Hạng bằng $2$, nên không gian hàng và không gian cột cần hai mũi tên mỗi bên. Phía trước có ba hướng, vậy không gian nghiệm cần một. Phía sau có năm hướng, vậy không gian nghiệm trái cần ba. 2. Cầm ngang thì mất, vì $(1;0)$ đi đến $(0;0)$. Cầm đứng thì được kéo mạnh nhất, vì $(0;1)$ đi đến $(3;0)$. Ô đi ra nằm ngang. 3. Thể tích được nhân với $4\cdot2\cdot0{,}5=4$. Trên đường về, lực kéo mạnh nhất là $1/0{,}5=2$, ứng với cánh đã bị ép ngắn lại.
:::

## Ghi chú lịch sử

**Tổng của những tích.** James Joseph Sylvester tìm ra phân tích này năm 1889, và ông nhìn nó từ phía ban nhạc. Tên một bài báo của ông, rất dài, nói đến việc đưa một dạng (tức là một bảng số viết thành tổng của các tích) về "tổng của n tích bằng một phép thế trực giao kép". Phép thế kép chính là hai chữ thập, còn $n$ tích là các nhạc công. Ông gửi một ghi chú về việc này đến tạp chí Comptes Rendus. Mười lăm năm trước, cũng trên tạp chí ấy, Camille Jordan đã thông báo kết quả của mình, và trước đó nữa Eugenio Beltrami đã công bố ở Ý (xem ghi chú của truyện 13.2). Sylvester không biết đến cả hai.

*Nguồn: G. W. Stewart, "On the Early History of the Singular Value Decomposition", SIAM Review 35, 1993, trang 557.*

**Bốn gian trong một hình vẽ.** Nhiều sinh viên biết đến bốn gian này qua bài giảng của Gilbert Strang ở Viện Công nghệ Massachusetts. Trong bài viết "The Four Fundamental Subspaces: 4 Lines" (Bốn không gian con cơ bản: 4 đường thẳng), ông chọn một bảng có hai hàng, hai cột và hạng một, vì khi ấy cả bốn không gian con đều là đường thẳng trong mặt phẳng, vẽ ra được hết. Ông cũng nói cơ sở tốt nhất lấy từ đâu: từ các vector riêng của $A^{\mathsf T}A$. Cỗ máy nuốt mất chiếc ô chính là một bảng số như thế.

*Nguồn: G. Strang, "The Four Fundamental Subspaces: 4 Lines", bài viết trên trang của khóa học 18.06, Viện Công nghệ Massachusetts.*
