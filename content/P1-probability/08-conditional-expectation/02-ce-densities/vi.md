---
title: Một lát cắt qua đám mây
form: 2
quote: "Tôi chỉ ba phẩy hai, vậy mà chẳng ai hỏi trong đó có bao nhiêu là khách ghé qua một đêm."
by: "Cây kim của chiếc cân nhỏ"
---

Quán trà trong phố mua hoa táo để ướp trà xuân, và quán trả tiền hoa chứ không trả tiền nước. Hoa khô thì cứ đặt lên cân. Nhưng chùm hoa này còn đẫm sương đêm, năm phút nữa xe chạy, mà bà đan giỏ thì phải ghi một con số lên nhãn. Kim chỉ $3{,}2$ gam. Oliver muốn giúp nên chúm môi thổi vào cánh hoa, thổi mãi. Kim không nhúc nhích, còn cậu phải ngồi xuống vì hoa cả mắt.

Bác làm vườn đưa cuốn sổ bốn trăm chùm hoa ra. Chùm nào bác cũng cân hai lần, buổi sáng còn sương và buổi chiều đã khô. Alice, cô bé có ngón tay dò sổ nhanh nhất khách sạn, dò hết cột thứ nhất. Có $3{,}196$ gam, có $3{,}209$ gam, nhưng $3{,}2$ thì không. Biết ghi gì lên nhãn bây giờ?

![Hình 1. Cân chỉ biết tổng của hai số. Cái nhãn thì hỏi ranh giới giữa hoa và sương.](figs/01-vi.svg)

## Dòng không ai có

Ở chuyện trước, ta tìm đúng dòng, gạch hết các dòng khác rồi lấy trung bình. Gọi $X$ là cân nặng lúc ướt, $Y$ là cân nặng lúc khô, đều tính bằng gam. Dòng $X=3{,}2$ để trống, và sổ có dày hơn cũng không khá hơn mấy. Cân nặng có thể là bất cứ số nào trên một đoạn thẳng, mà ở Chương 6 ta đã thấy một điểm riêng lẻ trên đó có xác suất $0$. Đem quy tắc của chuyện trước ra dùng thì phải lấy $0$ chia cho $0$.

Oliver còn hơi chóng mặt nhưng đã có hai đề nghị. Lúc khô, chùm hoa nặng từ $0$ đến $3{,}2$ gam, thế thì lấy số chính giữa, $1{,}6$, là công bằng. Hoặc cứ chọn chùm gần nhất trong sổ. Chùm gần nhất nặng $3{,}196$ gam lúc ướt và $2{,}668$ gam lúc khô. Nhưng chùm gần thứ nhì, $3{,}192$ gam lúc ướt, khô rồi chỉ còn $2{,}021$. Hai chùm sát nhau trong sổ mà hai câu trả lời chênh nhau hơn nửa gam!

Alice chấm mỗi chùm hoa một chấm, sang phải là nặng lúc ướt, lên cao là nặng lúc khô.

![Hình 2. Bốn trăm chùm hoa. Không chấm nào nằm trên đường gạch đứt, vì hoa khô không thể nặng hơn lúc còn ướt.](figs/02-vi.svg)

Các chấm làm thành một đám mây nép trong góc, bên dưới đường gạch đứt. (Chẳng có bác làm vườn nào cho chúng tôi mượn sổ. Bốn trăm cặp số này do máy tính bốc từ mô hình ở phần sau, với số khởi đầu $8$, để ai muốn cũng tạo lại được đúng những chấm ấy.)

Một đường mảnh ở $3{,}2$ không chạm chấm nào. Một dải thì có. Alice lấy mọi chùm từ $2{,}7$ đến $3{,}7$ gam, được $207$ chùm, trung bình lúc khô là $2{,}22$. Nhưng chùm $3{,}7$ gam đâu có giống chùm trên cân, nên cô thu hẹp dải lại.

![Hình 3. Dải càng hẹp thì các chùm trong đó càng giống chùm của ta, và càng ít đi.](figs/03-vi.svg)

Dải rộng $0{,}2$ gam có $40$ chùm, trung bình $2{,}27$. Dải rộng $0{,}02$ gam còn $3$ chùm, trung bình $2{,}37$. Dải rộng thì hỏi nhầm chùm, dải hẹp thì hỏi quá ít chùm. Chỉ có cuốn sổ trong tay, Alice không gỡ được thế kẹt này.

## Từ đám mây đến mái nhà

Cô cần đến chính thứ mà các chấm mới chỉ cho thấy lờ mờ: ở mỗi chỗ, đám mây dày bao nhiêu. Đó là mật độ đồng thời của Chương 7. Hãy hình dung một mái nhà lợp trên hình tam giác gồm mọi cặp có thể có, mái cao bao nhiêu thì đám mây ở đó dày bấy nhiêu. Thể tích dưới một phần mái là xác suất để một chùm hoa rơi vào phần ấy. Bác làm vườn ngắm các chấm một hồi rồi đề nghị cái mái này:

$$f(x;y)=\frac{3y}{32}\quad\text{khi }0<y<x<4$$

Ngoài tam giác, độ cao bằng $0$. Mái bắt đầu từ mặt đất, chỗ cân nặng lúc khô bằng $0$, rồi cao dần đều. Như thế hợp với một đám mây thưa ở dưới, dày ở trên, và toàn bộ thể tích là $1$. Dù vậy đó vẫn là mô hình. Bác làm vườn khác có thể lợp mái khác.

Bây giờ thì cắt được, đúng ở $3{,}2$, bằng một con dao không có bề dày.

![Hình 4. Mái nhà trên các cặp, bị cắt ở 3,2 gam. Mặt cắt màu xanh là một tam giác, chỗ cao nhất là 0,3.](figs/04-vi.svg)

Mặt cắt là một tam giác. Đáy đi từ $0$ đến $3{,}2$. Ở đầu xa, mái cao $3\cdot3{,}2/32=0{,}3$, nên diện tích là $\tfrac12\cdot3{,}2\cdot0{,}3=0{,}48$. Mặt cắt cho biết giữa những chùm $3{,}2$ gam, cân nặng lúc khô dày ở đâu và thưa ở đâu. Chỉ có một điều chưa ổn. Diện tích dưới một hàm mật độ phải bằng $1$.

Chuyện trước chia cả dòng cho tổng của dòng. Ở đây ta chia lát cắt cho diện tích của nó. Độ cao ở đầu xa thành $0{,}3/0{,}48=0{,}625$, mọi độ cao khác tăng theo cùng một tỉ lệ, và diện tích thành $1$. Đó là **mật độ có điều kiện** của $Y$ khi đã biết $X=3{,}2$.

![Hình 5. Lát cắt trước và sau khi chia. Hình dáng giữ nguyên, tam giác lớn thăng bằng ở 2,13.](figs/05-vi.svg)

Trung bình của một mật độ là điểm thăng bằng của nó. Trọng tâm của tam giác nằm ở trung bình của ba đỉnh, mà ba đỉnh ở đây nằm tại $0$, $3{,}2$ và $3{,}2$ gam:

$$E[Y\mid X=3{,}2]=\frac{0+3{,}2+3{,}2}{3}\approx2{,}13$$

Số này vẫn gọi là kỳ vọng có điều kiện như ở chuyện trước. Dùng tích phân cũng ra như vậy: cắt tam giác thành thật nhiều tấm ván mỏng, nhân mỗi tấm với vị trí của nó rồi cộng lại. Số $1{,}6$ của Oliver sẽ đúng nếu mọi cân nặng cho đến $3{,}2$ đều dày như nhau. Nhưng lát cắt nặng về bên phải, vì chùm hoa phần nhiều là hoa. Bà đan giỏ ghi $2{,}13$ lên nhãn, và xe chạy.

## Sao lại được chia cho diện tích?

Ta không thể ngồi đợi $X=3{,}2$ xảy ra như một biến cố có xác suất lớn hơn $0$. Với một dải mỏng thì đợi được. Lấy dải từ $3{,}19$ đến $3{,}21$ gam, rộng $0{,}02$. Phần dưới mái gần như một tấm ván có mặt $0{,}48$ và bề dày $0{,}02$, nên thể tích xấp xỉ $0{,}48\cdot0{,}02$. Vậy khả năng chùm hoa khô nặng hơn $2{,}4$ gam là bao nhiêu? Phần mặt cắt cho đến $2{,}4$ là tam giác cao $0{,}225$, diện tích $0{,}27$, phía trên nó còn $0{,}48-0{,}27=0{,}21$. Xác suất là thương của hai thể tích:

$$\frac{0{,}21\cdot0{,}02}{0{,}48\cdot0{,}02}=\frac{0{,}21}{0{,}48}=\frac7{16}$$

Bề dày có ở cả tử lẫn mẫu nên mất đi. Dải hẹp bằng một nửa cũng cho thương ấy, chỉ có sai số nhỏ hơn, vì trong dải hẹp mái ít thay đổi hơn. Thế nên lát cắt là chỗ các dải tiến tới. Trung bình dưới mái cũng tính được cho từng dải (chúng tôi đã tính riêng bằng tích phân), và có thể nhìn nó đứng yên dần.

| Dải (gam) | Số chùm trong sổ | Trung bình trong sổ | Trung bình dưới mái |
|---|---:|---:|---:|
| 2,7 đến 3,7 | 207 | 2,22 | 2,168 |
| 3,0 đến 3,4 | 77 | 2,19 | 2,139 |
| 3,1 đến 3,3 | 40 | 2,27 | 2,135 |
| 3,19 đến 3,21 | 3 | 2,37 | 2,133 |

Cột cuối tiến về $2{,}133$, điểm thăng bằng của lát cắt. Cột của cuốn sổ thì chẳng về đâu, vì ba chùm hoa là quá ít.

## Mỗi cân nặng một phỏng đoán

Tuần sau trên cân sẽ là những chùm hoa khác. Dao cắt được ở bất cứ chỗ nào giữa $0$ và $4$, và lần nào mặt cắt cũng là tam giác. Ở cân nặng $x$ lúc ướt, đầu xa cao $3x/32$, diện tích là $3x^2/64$, và thương của hai số ấy là $2/x$.

| Nặng lúc ướt | Độ cao ở đầu xa | Diện tích lát cắt | Độ cao sau khi chia | Phỏng đoán tốt nhất |
|---:|---:|---:|---:|---:|
| 0,5 | 0,047 | 0,012 | 4 | 0,33 |
| 1 | 0,094 | 0,047 | 2 | 0,67 |
| 2 | 0,188 | 0,188 | 1 | 1,33 |
| 3,2 | 0,3 | 0,48 | 0,625 | 2,13 |

Oliver chỉ vào số $4$ và bảo làm gì có xác suất $400$ phần trăm. Cậu nói phải, và số $4$ ấy không phải xác suất. Đó là độ dày, còn xác suất là diện tích. Lát cắt của chùm hoa nhẹ chỉ rộng nửa gam, nên phải đứng cao mới đủ diện tích $1$.

![Hình 6. Chùm nhẹ có lát cắt hẹp mà cao, chùm nặng có lát cắt rộng mà thấp. Diện tích hai bên bằng nhau.](figs/06-vi.svg)

Lần nào phỏng đoán tốt nhất cũng bằng hai phần ba cân nặng lúc ướt. Bà đan giỏ chỉ cần nhớ một quy tắc ngắn, $g(x)=\tfrac23x$. Vẽ vào hình đám mây, nó là một đường thẳng có hệ số góc $\tfrac23$. Thẳng là do cái mái này. Mái khác có thể cho một đường cong.

Đến tối, quán trà hỏi ngược lại. Có chùm hoa khô nặng $2{,}13$ gam, thế buổi sáng nó nặng bao nhiêu? Oliver đáp $3{,}2$, và lấy làm lạ rằng chuyện ấy mà cũng phải hỏi. Nhưng lần này dao cắt theo hướng kia, dọc theo một cân nặng lúc khô cố định. Ở hướng ấy mái bằng phẳng, chạy từ $2{,}13$, tức là chùm hoa không có sương, cho đến $4$. Lát cắt bằng phẳng thì thăng bằng ở chính giữa, tại $(2{,}13+4)/2\approx3{,}07$.

![Hình 7. Hai đường phỏng đoán trong cùng một đám mây. Đường này theo các lát cắt dựng đứng, đường kia theo các lát cắt nằm ngang.](figs/07-vi.svg)

Vì thế không được đi ngược trên đường thứ nhất. Từ ướt sang khô và từ khô về ướt là hai câu hỏi, giống như dòng và cột ở chuyện trước.

Có hai điều làm con dao phải dừng. Trong mô hình không có chùm nào nặng $5$ gam. Lát cắt ở đó có diện tích $0$, không chia được. Và nếu $Y$ lại chính là cân nặng lúc ướt nhưng tính bằng lạng thì mọi chấm nằm trên một đường thẳng. Đường thẳng không có bề rộng, nên chẳng có mái nào để cắt. Phỏng đoán tốt nhất khi ấy lại dễ, chỉ việc đổi đơn vị. Vậy cách cắt lát cần có mật độ đồng thời, nhưng không có mật độ thì vẫn có thể có phỏng đoán tốt nhất.

Bác sĩ nhi dùng những lát cắt như thế. Trên biểu đồ tăng trưởng, tuổi chạy sang phải, chiều cao chạy lên trên. Nhìn dọc lên từ chỗ "bảy tuổi hai tháng", ta thấy ở tuổi ấy chiều cao nào là thường gặp, dù có thể chưa em nào được đo đúng vào ngày tuổi ấy.

## Con đường đã đi

![Hình 8. Từ một dòng trống đến phỏng đoán cho mọi cân nặng.](figs/08-vi.svg)

::: {.verse}
**Lát cắt**

| Lật hoài cuốn sổ bốn trăm,
| Ba gam hai ấy biệt tăm nơi nào.
| Dải to thì lắm người vào,
| Dải con ba mống, hỏi sao bây giờ?
|
| Lợp lên mái chéo sương mờ,
| Đưa dao một nhát, lát chờ phóng to.
| Chia cho diện tích, khỏi lo,
| Hai phần ba đáy, kê cho cân bằng.
|
| Khô về ướt, hỏi được chăng?
| Xin xoay dao đã, đừng băng lối này.
:::

Bà đan giỏ ưng cái quy tắc lắm, rồi quay sang việc khác. Bà rút trong túi tạp dề ra một mảnh giấy gấp tư. Bác làm vườn đã ghi vào đó lời mách cho Alice, tức là loại đất của cây cô được, và chưa ai mở ra xem. "Thế phỏng đoán tốt nhất cho số giỏ của cô là bao nhiêu?", bà hỏi. Lời mách đã ghi sẵn, nằm ngay trong tay bà, vậy mà vẫn không ai nói ra được một con số. Hay là có thể nói phỏng đoán tốt nhất trước cả khi biết điều mình sẽ biết?

## Bí mật toán học

> **Mật độ có điều kiện.** Cho $X$ và $Y$ có hàm mật độ đồng thời $f(x;y)$, và diện tích của lát cắt tại $x$ là
> $$f_X(x)=\int f(x;y)\,dy$$
> Nếu $f_X(x)>0$ và hữu hạn thì mật độ có điều kiện của $Y$ khi đã biết $X=x$ là
> $$f(y\mid x)=\frac{f(x;y)}{f_X(x)}$$
> Diện tích dưới nó bằng $1$.
>
> **Kỳ vọng có điều kiện.** Nếu $E|Y|<\infty$ thì
> $$g(x)=E[Y\mid X=x]=\int y\,f(y\mid x)\,dy$$

Dấu $\int$ cộng các tấm ván mỏng qua mọi $y$. Số $f_X(x)$ là mật độ của riêng $X$, như ở Chương 7. Với mái $f(x;y)=3y/32$ ta có $f_X(x)=3x^2/64$, rồi $f(y\mid x)=2y/x^2$ khi $0<y<x$, và $g(x)=2x/3$. Tại $x=3{,}2$ và $y=3{,}2$, đó là độ cao $0{,}625$ ở trên. Đổi một hàm mật độ đồng thời ở vài điểm lẻ thì không xác suất nào thay đổi, nên một lát cắt tại đúng một $x$, đứng một mình, chưa phải là thứ chắc chắn. Nếu mái không có chỗ nhảy bậc bên trong tam giác, như ở đây, các dải mỏng cho biết phải lấy lát nào. Câu chuyện thứ sáu sẽ trở lại chỗ này.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Dòng trống | Đường ở 3,2 không gặp chấm nào | Hiểu vì sao không chia được cho xác suất |
| Một dải mỏng | 207, 40 rồi 3 chùm hoa | Có xác suất lớn hơn 0, nhưng ít trường hợp |
| Mật độ có điều kiện | Lát cắt của mái, phóng to đến khi diện tích bằng 1 | Mọi xác suất khi đã biết cân nặng lúc ướt |
| Điểm thăng bằng | Hai phần ba quãng đường | Phỏng đoán tốt nhất cho một cân nặng |
| Độ cao lớn hơn 1 | Lát cắt hẹp của chùm hoa nhẹ | Phân biệt độ dày với xác suất |
| Hai hướng | Hai đường trong một đám mây | Đi từ khô về ướt bằng đường riêng của nó |

## Thử nghĩ xem

1. Một chùm hoa nặng $3$ gam lúc ướt. Phỏng đoán tốt nhất cho cân nặng lúc khô là bao nhiêu? Còn nếu lúc khô nặng $2$ gam thì phỏng đoán cho lúc ướt là bao nhiêu?
2. Một chùm hoa nặng $3$ gam lúc ướt. Khả năng hơn một nửa trong đó là hoa bằng bao nhiêu?
3. Trong mô hình này, khi chưa cân gì cả, trung bình của cân nặng lúc khô là $2$ gam. Với cân nặng lúc ướt nào thì chiếc cân không làm phỏng đoán ấy thay đổi?

::: {.answers}
**Lời giải.** 1. Lúc ướt $3$ gam thì phỏng đoán là $\tfrac23\cdot3=2$ gam. Lúc khô $2$ gam thì lát cắt bằng phẳng từ $2$ đến $4$, phỏng đoán là $3$ gam. Lần này đi ngược lại đúng về $3$, vì hai đường cắt nhau ở chính điểm ấy và chỉ ở đó. 2. Lát cắt là một tam giác. Phần cho đến $1{,}5$ là tam giác có đáy bằng một nửa và cao bằng một nửa, nên diện tích bằng một phần tư. Xác suất cần tìm là $3/4$. 3. Cần $\tfrac23x=2$, tức là $x=3$ gam. Chùm nặng hơn đẩy phỏng đoán lên, chùm nhẹ hơn kéo phỏng đoán xuống.
:::

## Ghi chú lịch sử

**Hai đường thẳng trong một đám mây gia đình.** Năm 1886, Francis Galton in một bảng ghi chiều cao của $928$ người con đã trưởng thành và của cha mẹ họ, $205$ cặp vợ chồng. Ông đếm số cặp trong từng ô vuông nhỏ, làm trơn các số, rồi nối những chỗ có số bằng nhau. Các đường cong trông như những hình elip cùng một tâm. Ông còn thấy hai đường thẳng khác nhau, một đường đi từ cha mẹ sang con, một đường đi từ con về cha mẹ. Nhà toán học J. Hamilton Dickson chỉ được cho ba số đo và quy tắc của sai số, vậy mà tính ra gần đúng những đường cong ấy. Galton viết rằng chưa bao giờ ông thấy lòng mình trung thành và kính phục giải tích toán học đến thế, như lúc nhận được lời giải.

*Nguồn: F. Galton, "Regression towards mediocrity in hereditary stature", Journal of the Anthropological Institute 15 (1886), galton.org.*
