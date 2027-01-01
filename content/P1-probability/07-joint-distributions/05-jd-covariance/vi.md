---
title: Cùng lên cùng xuống
form: 2
quote: "Thứ sáu tôi bay lên, và nước chanh bán hết. Người ta hỏi tôi chuyện ấy hai lần rồi."
by: "Một con diều đuôi dài"
---

Alice đã xin một con số, và giáo sư Abel mang đến một cái kéo với hai tờ giấy màu. Ông đặt chúng lên bàn tròn trong gác diều, tờ xanh bên trái, tờ cam bên phải, rồi hỏi xin số liệu của năm ngày.

Bác thợ diều có đúng năm ngày. Từ thứ hai đến thứ sáu, bác thả cùng một con diều với cùng một sợi dây. Lần nào bác cũng ghi sức gió $X$ bằng mét trên giây và độ cao $Y$ bằng chục mét. Thứ hai gió 1, diều cao 3, tức là ba mươi mét. Thứ ba là 2 và 6, thứ tư là 3 và 2 (hôm ấy con diều bị ướt), thứ năm là 4 và 5, thứ sáu là 5 và 9.

Gió càng mạnh thì diều càng cao. Nhìn chung là thế, nhưng từ thứ ba sang thứ tư gió mạnh lên mà diều lại thấp xuống. Hai hàng số này cùng lên cùng xuống đến mức nào? Và phải cắt cái gì để nhìn thấy điều đó?

![Hình 1. Năm ngày, hai tờ giấy và một cái kéo.](figs/01-vi.svg)

## Mỗi ngày một hình chữ nhật

Cậu Oliver nhân sức gió với độ cao của từng ngày. Các tích là 3, 12, 6, 20 và 45, trung bình là $\frac{86}5=17{,}2$. Số ấy lớn. Nhưng sức gió và độ cao đều dương, nên các tích cũng dương, kể cả khi độ cao của con diều chẳng dính dáng gì đến gió.

Phải hỏi mỗi ngày nằm trên hay dưới mức thường. Gió trung bình là 3, độ cao trung bình là 5. Thứ sáu gió hơn mức thường 2, diều cao hơn mức thường 4. Thứ hai gió kém 2, diều thấp hơn 2. Cả hai ngày đều nói rằng gió và diều đi cùng nhau, và cả hai lần tích của hai độ lệch đều dương, vì âm nhân âm ra dương. Thứ ba gió kém mức trung bình 1, còn diều lại cao hơn mức trung bình 1. Tích ở đó là $-1$.

| Ngày | Gió $X$ | Độ cao $Y$ | Hai độ lệch | Tích |
|---|---:|---:|---:|---:|
| Thứ hai | 1 | 3 | −2 và −2 | 4 |
| Thứ ba | 2 | 6 | −1 và 1 | −1 |
| Thứ tư | 3 | 2 | 0 và −3 | 0 |
| Thứ năm | 4 | 5 | 1 và 0 | 0 |
| Thứ sáu | 5 | 9 | 2 và 4 | 8 |

Giáo sư Abel mang giấy đến là vì thế. Vẽ một dấu thập đi qua điểm có hai số trung bình. Mỗi ngày cho một hình chữ nhật nằm giữa dấu thập và điểm của ngày ấy. Tích dương thì cắt từ tờ xanh, tích âm thì cắt từ tờ cam.

![Hình 2. Các hình chữ nhật của năm ngày. Xanh tính là cộng, cam tính là trừ. Có hai ngày không có diện tích.](figs/02-vi.svg)

Giấy xanh là $4+8=12$, giấy cam là 1. Còn lại $12-1=11$, và trung bình của năm ngày là $\frac{11}5=2{,}2$. Đó là **hiệp phương sai** của $X$ và $Y$. Lấy bừa một trong năm ngày, mỗi ngày với xác suất $\frac15$, thì viết bằng kỳ vọng là

$$\operatorname{Cov}(X;\,Y)=E\bigl[(X-E[X])(Y-E[Y])\bigr].$$

Nếu số này dương thì nhìn chung hai thứ cùng lên cùng xuống. Nếu âm thì thứ này lên khi thứ kia xuống. Còn nếu đặt chính $X$ vào chỗ của $Y$ thì mọi hình chữ nhật đều thành hình vuông xanh, và ta được phương sai ở Chương 4.

Số 17,2 của Oliver cũng dùng được. Hãy nhân ngoặc ra. Có bốn phần: $XY$, rồi $-X\cdot E[Y]$ và $-E[X]\cdot Y$, rồi $+E[X]E[Y]$. Lấy kỳ vọng của từng phần. Hai phần ở giữa, mỗi phần cho $-E[X]E[Y]$, phần cuối cho $+E[X]E[Y]$. Ba phần ấy gộp lại còn đúng $-E[X]E[Y]$:

$$\operatorname{Cov}(X;\,Y)=E[XY]-E[X]\,E[Y].$$

Ở đây là $17{,}2-3\cdot5=2{,}2$, không cần đến cái kéo.

Còn nếu hai con số độc lập? Khi ấy mỗi xác suất trong bảng là một tích, và kỳ vọng của $XY$, tức là tổng của mọi $x\,y\,p(x)\,q(y)$, tách ra thành tổng các $x\,p(x)$ nhân với tổng các $y\,q(y)$. Vậy $E[XY]=E[X]E[Y]$, và hiệp phương sai bằng 0.

## Vẫn những ngày ấy, tính bằng mét

Số 2,2 là nhiều hay ít? Hãy viết độ cao bằng mét: 30, 60, 20, 50, 90. Trên trời không có gì thay đổi, nhưng mỗi độ lệch của độ cao lớn gấp mười, và hiệp phương sai thành 22.

Vì vậy ta đo mỗi độ lệch bằng mức lệch thường gặp của chính nó, tức là bằng độ lệch chuẩn. Bình phương các độ lệch của gió là 4, 1, 0, 1, 4, trung bình là 2. Của độ cao là 4, 1, 9, 0, 16, trung bình là 6. Chia cho căn của cả hai:

$$\rho(X;\,Y)=\frac{\operatorname{Cov}(X;\,Y)}{\sqrt{\operatorname{Var}(X)\operatorname{Var}(Y)}}=\frac{2{,}2}{\sqrt{12}}\approx0{,}64.$$

Chữ này là chữ Hy Lạp "rô", và con số là **hệ số tương quan**. Tính bằng mét thì trên có thêm 10, dưới cũng có thêm 10, nên kết quả vẫn là 0,64.

Số này không bao giờ lớn hơn 1 hay nhỏ hơn $-1$. Để thấy điều đó, ta đoán độ cao từ sức gió bằng một đường thẳng. Đoán thì có sai số, mà trung bình của bình phương sai số không bao giờ âm. Cả chứng minh chỉ cần có thế. Đường thẳng đi qua dấu thập, có hệ số góc, hay độ dốc, là $t$. Viết $U$ cho độ lệch của $X$ và $V$ cho độ lệch của $Y$. Trung bình của bình phương sai số là

$$\begin{aligned}E[(tU-V)^2]&=t^2\operatorname{Var}(X)\\&\quad{}-2t\operatorname{Cov}(X;\,Y)+\operatorname{Var}(Y).\end{aligned}$$

Đẳng thức này đúng với mọi độ dốc. Lấy $t=\frac{\operatorname{Cov}(X;\,Y)}{\operatorname{Var}(X)}$. Khi ấy vế phải là $\operatorname{Var}(Y)-\frac{\operatorname{Cov}(X;\,Y)^2}{\operatorname{Var}(X)}$. Số này cũng là trung bình của các bình phương, nên không âm. Vậy $\operatorname{Cov}(X;\,Y)^2$ nhiều nhất bằng $\operatorname{Var}(X)\operatorname{Var}(Y)$, nghĩa là $\rho^2\le1$. Muốn được đúng 1 thì sai số phải luôn bằng 0, tức là mọi điểm nằm trên một đường thẳng.

![Hình 3. Ba đám mây, mỗi đám 120 điểm. Hệ số tương quan cho biết các điểm nằm sát một đường thẳng đến đâu, và đường ấy đi lên hay đi xuống.](figs/03-vi.svg)

Đường thẳng dốc bao nhiêu thì hệ số tương quan không nói. Nếu một con diều thứ hai lúc nào cũng bay ở một phần mười độ cao của con thứ nhất, hệ số tương quan của chúng vẫn là 1, giống như hai con diều cao bằng nhau.

## Điều cái móc đã thấy

Bây giờ trở lại câu hỏi mà Alice mang đến. Hai con diều bé treo chung một cái móc, sức kéo của mỗi con có phân phối đều từ 0 đến 1. Vẫn dùng các độ lệch $U$ và $V$, phương sai của tổng là kỳ vọng của bình phương của $U+V$, mà bình phương ấy là $U^2+V^2+2UV$. Vậy

$$\begin{aligned}\operatorname{Var}(X+Y)&=\operatorname{Var}(X)+\operatorname{Var}(Y)\\&\quad{}+2\operatorname{Cov}(X;\,Y).\end{aligned}$$

Sức kéo ấy có $E[X^2]=\int_0^1x^2\,dx=\frac13$ và kỳ vọng $\frac12$, nên phương sai là $\frac13-\frac14=\frac1{12}$.

| Hai ngọn gió | Cặp số | Hiệp phương sai | Phương sai của tổng |
|---|---|---:|---:|
| cùng một ngọn | $Y=X$ | $\frac1{12}$ | $\frac4{12}$ |
| hai ngọn riêng | độc lập | 0 | $\frac2{12}$ |
| ngược nhau | $Y=1-X$ | $-\frac1{12}$ | 0 |

Vậy ngày cái móc rung bần bật và ngày buồn tẻ chỉ khác nhau ở hiệp phương sai.

Bác thợ diều tìm được ngay chỗ dùng. Mỗi thanh nan bác đo bốn lần rồi lấy trung bình. Nếu bốn sai số độc lập, mỗi sai số có phương sai $v$, thì tổng của chúng có phương sai $4v$. Trung bình là một phần tư của tổng. Một phần tư của một số thì có độ lệch bằng một phần tư, mà bình phương lên là một phần mười sáu, nên phương sai của trung bình là $\frac{4v}{16}=\frac v4$. Độ lệch chuẩn giảm còn một nửa.

Nhưng giả sử bác lấy bừa một cái thước dây trong ngăn kéo có mấy cái hơi dài và mấy cái hơi ngắn, và sai số chỉ do cái thước mà ra. Dùng cái thước ấy bốn lần thì cả bốn lần sai y như nhau. Trung bình cũng sai đúng như thế, với phương sai $v$, và có đo một trăm lần bằng cái thước ấy cũng không ích gì.

![Hình 4. Vẫn hai con diều ấy. Các thanh cho thấy phương sai của tổng, tính bằng phần mười hai.](figs/04-vi.svg)

## Con diều dạt sang bên

Trên cầu tàu, bác thợ diều thả con diều cuối cùng. Trong ngọn gió này, nó đứng lệch một bước về bên trái cầu tàu, hoặc ngay trên cầu tàu, hoặc lệch một bước về bên phải, ba khả năng như nhau. Gọi độ dạt ấy là $X$, có các giá trị $-1$, 0 và 1. Ông trưởng bến cảng chỉ cần biết cầu tàu có trống không, nên ông ghi khoảng cách đến chính giữa: $Y=1$ nếu con diều ở một bên, $Y=0$ nếu không.

"Ở đây con số chắc phải lớn," Oliver nói. "Cháu tính được $Y$ của ông ấy từ $X$ của cháu, lần nào cũng đúng." Quả thật $Y=X^2$.

Kỳ vọng của $X$ là 0. Tích $XY$ bằng $-1$, 0 hoặc 1, mỗi giá trị có xác suất $\frac13$, nên kỳ vọng cũng là 0. Vậy

$$\operatorname{Cov}(X;\,Y)=0-0\cdot\tfrac23=0.$$

Mọi người nhìn số 0 ấy một lúc lâu. Ở bên trái, con diều bảo rằng $X$ lớn lên thì $Y$ nhỏ đi. Ở bên phải, hễ $X$ lớn lên thì $Y$ cũng lớn lên. Dấu thập nằm ở $(0;\ \frac23)$, nên cả hai hình chữ nhật đều rộng 1 và cao $\frac13$. Một hình cam, một hình xanh, và chúng triệt tiêu nhau.

![Hình 5. Độ dạt và khoảng cách. Đường thẳng tốt nhất qua ba điểm nằm ngang, vậy mà độ dạt cho biết hết về khoảng cách.](figs/05-vi.svg)

Hai con số ấy không độc lập. Con diều đứng ở giữa với xác suất $\frac13$, và đó là cùng một biến cố, gọi là $X=0$ hay $Y=0$ cũng được. Vậy $P(X=0,\,Y=0)=\frac13$, trong khi tích của hai mép là $\frac13\cdot\frac13=\frac19$. Một số biết tất cả về số kia, mà hiệp phương sai của chúng bằng 0. Hiệp phương sai chỉ trả lời một câu hỏi: trong chuyện này có bao nhiêu phần là đường thẳng.

::: {.verse}
**Trái và phải**

| Sang bên trái, một, ghi xong,
| Sang bên phải, một, cũng trong sổ này.
| Đứng ngay giữa, số không đây,
| Nhìn diều là biết sổ ngày ghi chi.
| Mảnh cam trừ, mảnh xanh thì
| Cộng vào, hai mảnh còn gì nữa đâu.
:::

## Diều và nước chanh

Trên cầu tàu có một quầy nước chanh. Ngày nào nhiều diều thì quầy bán được nhiều, ngày nào ít diều thì bán được ít. Hệ số tương quan gần bằng 1. Oliver muốn thả thêm diều để giúp quầy. Nhưng con diều không làm ai khát, và nước chanh cũng không nâng được con diều nào. Vào những ngày hè đẹp trời, người ta đổ ra cầu tàu, mang theo diều và cơn khát.

Hệ số tương quan nói rằng hai hàng số đi cùng nhau. Còn vì sao thì phải tìm ở chỗ khác. Có thể cái này đẩy cái kia, có thể ngược lại, có thể một nguyên nhân khác đẩy cả hai, và nếu chỉ có vài ngày thì cũng có thể chỉ là tình cờ.

## Con đường đã đi

![Hình 6. Từ năm ngày đến một số 0 có giấu một bình phương.](figs/06-vi.svg)

Buổi tối, bàn tròn đầy vụn giấy, nên bác thợ diều lấy chổi quét. Một cọng rơm tuột ra, rơi ngang mặt bàn, từ mép này sang mép kia và còn thò ra một chút ở hai đầu. Oliver đặt thước dọc theo phần nằm trên mặt bàn. Phần ấy là một dây cung của mặt bàn tròn, và nó dài gần bằng bề ngang cái bàn. "Thường có dài thế không ạ?" cậu hỏi. Phải thả cọng rơm thế nào để không ai chê được cách thả?

## Bí mật toán học

> Cho $X$ và $Y$ mà $X^2$ và $Y^2$ có kỳ vọng hữu hạn:
>
> **Hiệp phương sai:**
>
> $$\begin{aligned}\operatorname{Cov}(X;\,Y)&=E\bigl[(X-E[X])(Y-E[Y])\bigr]\\&=E[XY]-E[X]\,E[Y].\end{aligned}$$
>
> $$\begin{aligned}\operatorname{Var}(X+Y)&=\operatorname{Var}(X)+\operatorname{Var}(Y)\\&\quad{}+2\operatorname{Cov}(X;\,Y).\end{aligned}$$
>
> **Hệ số tương quan**, nếu không phương sai nào bằng 0:
>
> $$\rho(X;\,Y)=\frac{\operatorname{Cov}(X;\,Y)}{\sqrt{\operatorname{Var}(X)\operatorname{Var}(Y)}},\qquad-1\le\rho\le1.$$
>
> Số này bằng 1 hoặc $-1$ khi và chỉ khi hầu chắc chắn (tức là với xác suất 1) điểm $(X;\ Y)$ nằm trên một đường thẳng đi lên hoặc đi xuống.
>
> **Chỉ một chiều:** nếu $X$ và $Y$ độc lập thì $\operatorname{Cov}(X;\,Y)=0$. Từ $\operatorname{Cov}(X;\,Y)=0$ không suy ra được là chúng độc lập.

Cần kỳ vọng hữu hạn để mọi con số ở đây tồn tại. Điều $\rho^2\le1$ chính là bất đẳng thức Cauchy-Schwarz trong tập đại số tuyến tính (A1), với hiệp phương sai thay cho tích vô hướng. Với nhiều hơn hai con số, phương sai của tổng bằng tổng mọi phương sai cộng với hai lần hiệp phương sai của mỗi cặp.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hiệp phương sai | Hình chữ nhật xanh và cam quanh dấu thập | Nói xem hai thứ có cùng lên cùng xuống không |
| Kỳ vọng của tích trừ tích các kỳ vọng | Số 17,2 của Oliver bớt đi 15 | Tính cho nhanh |
| Hệ số tương quan | Độ lệch đo bằng mức lệch thường gặp | So sánh mà không phụ thuộc đơn vị |
| Phương sai của tổng | Cái móc trong gió cùng chiều và gió ngược nhau | Biết khi nào sai số nhỏ lại |
| Hiệp phương sai 0 | Con diều dạt sang trái hoặc sang phải | Đừng vội coi là độc lập |
| Không phải lý do | Diều và nước chanh | Tìm xem có nguyên nhân chung nào không |

## Thử nghĩ xem

1. Một sợi dây dài mười mét bị cắt làm hai ở một chỗ thay đổi. Hệ số tương quan của hai độ dài là bao nhiêu?
2. Hai con xúc xắc cân đối ra $A$ và $B$. Cho $X=A+B$ và $Y=A-B$. Hiệp phương sai của chúng là bao nhiêu, và chúng có độc lập không?
3. Trong bảng, ở dòng ngày thứ ba (gió 2), có người sửa độ cao từ 6 thành 11, các ngày khác giữ nguyên. Số trung bình nào thay đổi, và bây giờ hiệp phương sai là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Nếu một đoạn là $X$ thì đoạn kia là $10-X$. Mọi điểm nằm trên một đường thẳng đi xuống, nên hệ số là $-1$. 2. $E[XY]=E[A^2-B^2]=0$, vì hai con xúc xắc có cùng phân phối, và $E[Y]=0$. Vậy hiệp phương sai bằng 0. Chúng không độc lập: nếu $X=12$ thì $Y$ phải bằng 0. 3. Độ cao trung bình tăng từ 5 lên 6. Các tích là $(-2)(-3)=6$, $(-1)(5)=-5$, 0, $(1)(-1)=-1$ và $(2)(3)=6$, cộng lại được 6, nên hiệp phương sai là $1{,}2$.
:::

## Ghi chú lịch sử

**Cẳng tay và chiều cao.** Tháng 12 năm 1888, Francis Galton báo cáo về khoảng 350 người đàn ông mà ông đã đo ở phòng thí nghiệm của mình tại South Kensington. Nếu chiều cao của một người lệch khỏi trung vị, tức là giá trị đứng giữa, một đơn vị thì cẳng tay, tính từ khuỷu đến đầu ngón tay, trung bình lệch 0,26 đơn vị. Theo chiều ngược lại, cẳng tay lệch một đơn vị thì chiều cao lệch 2,5 đơn vị. Hai số khác nhau vì hai độ dài có độ phân tán khác nhau. Vì vậy ông đo mỗi độ dài bằng độ phân tán của chính nó, và khi ấy cả hai chiều đều được 0,8. Ông gọi đó là "co-relation". Tích $0{,}26\cdot2{,}5=0{,}65$ gần bằng bình phương của 0,8.

*Nguồn: F. Galton, "Co-relations and their Measurement, chiefly from Anthropometric Data", Proceedings of the Royal Society of London 45, 1888, trang 135 đến 145.*
