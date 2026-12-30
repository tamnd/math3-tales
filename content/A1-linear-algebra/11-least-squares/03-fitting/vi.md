---
title: Đường thẳng đi qua những sai lầm
form: 2
quote: "Cứ theo cây thước thì 526 triệu năm nữa tôi lên đến mặt trăng. Chẳng ai hỏi hôm ấy tôi có rảnh không."
by: "Cây táo, hai chiếc lá"
---

Cái cây là do chính tay bác Henry trồng, nên bác muốn giận nó cũng khó. Đài thiên văn nằm lún sâu trong đồi, đến nỗi cỏ ghé được vào cửa sổ, và chiếc kính thiên văn lớn nhìn ra ngoài chỉ cao hơn mặt đất $12$ xen-ti-mét, vừa qua khỏi bậu cửa. Mùa xuân này bác ngắm sao Thổ. Sao Thổ đang ở rất thấp, gần sát dãy đồi phía nam, nên kính phải nằm gần như ngang. Chắn giữa kính và sao bây giờ là một cây táo non, thân mảnh, mới có hai chiếc lá, và cứ mỗi chủ nhật lại đứng cao hơn một chút.

Bác Henry đã đo cây năm chủ nhật liền, quỳ gối trên cỏ ướt mà đo, tính tuần từ lần đầu tiên.

| Tuần | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Chiều cao (cm) | 2 | 3 | 5 | 5 | 8 |

![Hình 1. Cây táo trong năm chủ nhật, và bậu cửa sổ nơi kính thiên văn nhìn ra.](figs/01-vi.svg)

Đến tuần nào thì lá sẽ che mất sao Thổ? Muốn trả lời, phải có một quy tắc cho biết tuần nào cây cao bao nhiêu. Ngặt một nỗi năm con số không lên đều. Có tuần cây cao thêm hai xen-ti-mét, tuần sau chẳng cao thêm chút nào, rồi tuần sau nữa vọt lên ba.

## Ẩn số không phải là chữ ta tưởng

Quy tắc đơn giản nhất là một đường thẳng: ban đầu cao chừng này, rồi mỗi tuần thêm chừng ấy.

$$y=a+bt$$

Ở trường, chữ nào trông giống $x$ và $y$ thì là ẩn. Ở đây thì ngược lại. Tuần $t$ và chiều cao $y$ nằm sẵn trong bảng của bác Henry, chẳng ai phải tìm. Thứ phải tìm là $a$, chiều cao lúc đầu, và $b$, mỗi tuần cao thêm bao nhiêu, tức là hệ số góc, hay độ dốc, của đường thẳng. (Sách phổ thông hay viết $y=ax+b$, ở đó $a$ mới là hệ số góc.) Mỗi chủ nhật cho một phương trình:

$$a=2,\quad a+b=3,\quad a+2b=5,\quad a+3b=5,\quad a+4b=8$$

Hai ẩn mà năm phương trình, nên không đường thẳng nào thỏa mãn hết, vì không đường thẳng nào đi qua cả năm chấm. Chọn đường thẳng có tổng bình phương các chỗ lệch nhỏ nhất gọi là **khớp một đường thẳng** với số liệu. Đường tốt nhất tên là **đường hồi quy**.

Oliver đặt thước lên giấy và tìm được đường $y=2+t$ đi qua đúng ba chấm. Không đường thẳng nào qua được nhiều hơn ba. Cậu cất bút chì, vì không hiểu ai còn có thể hơn được số ba.

![Hình 2. Đường của Oliver và đường hồi quy. Chỗ lệch nào cũng đo theo chiều thẳng đứng, và chỗ nào cũng có một tờ giấy vuông.](figs/02-vi.svg)

| Tuần | Chiều cao | Đường của Oliver | Lệch | Đường hồi quy | Lệch |
|---:|---:|---:|---:|---:|---:|
| 0 | 2 | 2 | 0 | 1,8 | 0,2 |
| 1 | 3 | 3 | 0 | 3,2 | −0,2 |
| 2 | 5 | 4 | 1 | 4,6 | 0,4 |
| 3 | 5 | 5 | 0 | 6,0 | −1,0 |
| 4 | 8 | 6 | 2 | 7,4 | 0,6 |
| **Tổng bình phương** | | | **5** | | **1,6** |

Đường tốt hơn, $y=1{,}8+1{,}4t$, chẳng chạm chấm nào cả. Đường của Oliver chiều được ba chủ nhật thì bỏ rơi chủ nhật cuối, và riêng lần ấy đã tốn bốn phần năm số giấy. Ta cần một đường ở gần tất cả các chấm. Chạm được vài chấm thì không được thưởng gì thêm.

Vì sao đo chỗ lệch theo chiều thẳng đứng mà không đo theo lối ngắn nhất tới đường thẳng? Vì hôm ấy chắc chắn là chủ nhật, còn chiều cao thì không chắc như vậy. Mặt cỏ gồ ghề, và một cái cây có hai lá, hôm nào mệt thì rũ xuống. Sai số nằm ở chiều cao, nên chỗ lệch cũng là một chiều cao.

## Đường thẳng ấy từ đâu ra

Alice không ngồi thử từng đường. Cô viết năm phương trình thành một bảng, mỗi chủ nhật một hàng. Các số đứng cạnh $a$ làm thành một **cột toàn số 1**, các số đứng cạnh $b$ làm thành cột ghi các tuần.

![Hình 3. Năm chủ nhật viết thành ma trận. Giá trị khớp chỉ pha từ hai cột.](figs/03-vi.svg)

Thế là gặp lại bài toán cũ. Có một điểm với năm tọa độ, là các chiều cao $(2;3;5;5;8)$. Có một mặt phẳng, gồm mọi cách pha hai cột với nhau. Ta tìm điểm của mặt phẳng nằm gần các chiều cao nhất. Muốn vậy, phần dư phải vuông góc với cả hai cột, và đó chính là phương trình chuẩn $A^{\mathsf T}A\hat{\mathbf x}=A^{\mathsf T}\mathbf y$:

$$\begin{aligned}5a+10b&=23\\10a+30b&=60\end{aligned}$$

Số $5$ đếm các chủ nhật, $10$ là tổng các tuần, $30$ là tổng bình phương các tuần, $23$ là tổng các chiều cao. Trong số $60$, mỗi chiều cao được nhân với tuần của nó. Lấy phương trình thứ hai trừ hai lần phương trình thứ nhất, còn lại $10b=14$. Vậy $b=1{,}4$ và $a=1{,}8$.

Theo lời một đường thẳng thì mỗi tuần cây cao thêm $1{,}4$ xen-ti-mét. Còn $1{,}8$ là chiều cao mà đường thẳng đoán cho tuần $0$. Bác Henry đo được $2$, và đường thẳng có quyền nói khác bác.

## Chiếc đinh ghim ở giữa

Cộng các chỗ lệch của đường hồi quy: $0{,}2-0{,}2+0{,}4-1{,}0+0{,}6=0$. Không phải tình cờ. Trong hai cột có một cột toàn số $1$, mà phần dư vuông góc với cột ấy. Tích vô hướng của phần dư với cột toàn số $1$ chính là tổng các chỗ lệch.

Tổng các chỗ lệch bằng $0$ nghĩa là năm chiều cao cộng lại vừa đúng bằng năm giá trị của đường thẳng cộng lại. Đó chính là phương trình chuẩn thứ nhất, $23=5a+10b$. Chia cả hai vế cho $5$, được $4{,}6=a+2b$. Vế trái là chiều cao trung bình, vế phải là chiều cao mà đường thẳng đoán cho tuần $2$, tuần trung bình. Vậy có thể ghim một chiếc đinh qua tờ giấy tại điểm $(2;\ 4{,}6)$. Đường tốt nhất thế nào cũng đi qua chiếc đinh ấy, chỉ còn phải xoay cho đúng độ dốc.

![Hình 4. Đường hồi quy luôn đi qua điểm trung bình. Chỉ còn phải tìm độ dốc.](figs/04-vi.svg)

Đếm tuần và chiều cao bắt đầu từ chiếc đinh thì chỉ còn một ẩn là độ dốc. Một ẩn thì một phép thử, và phép thử ấy nói $b\cdot10=14$:

| Tuần, tính từ trung bình | −2 | −1 | 0 | 1 | 2 | Tổng |
|---|---:|---:|---:|---:|---:|---:|
| Chiều cao, tính từ trung bình | −2,6 | −1,6 | 0,4 | 0,4 | 3,4 | 0 |
| Tích của hai hàng trên | 5,2 | 1,6 | 0 | 0,4 | 6,8 | 14 |
| Bình phương số tuần | 4 | 1 | 0 | 1 | 4 | 10 |

Lại được $b=14/10=1{,}4$. Những lần đo ở xa điểm giữa có tiếng nói nặng hơn về độ dốc, cũng như muốn xoay cánh cổng thì đẩy ở mép ngoài chứ không đẩy sát bản lề.

Oliver vốn không thích chờ chủ nhật. Có lần cậu đo cái cây năm lượt trong cùng một buổi chiều, được $4{,}9$; $5{,}1$; $5$; $5{,}2$ và $4{,}8$. Năm chấm của cậu đứng thẳng một cột, chấm nọ trên đầu chấm kia. Khi ấy mọi đường thẳng qua điểm trung bình đều tốt như nhau, kể cả những đường rất dốc, vì cậu chưa hề nhìn thấy cái cây ở tuần nào khác. Cột ghi tuần là $(2;2;2;2;2)$, gấp đôi cột toàn số $1$, nên hai cột không độc lập tuyến tính. Muốn có một đường thẳng, phải đo ở ít nhất hai thời điểm khác nhau.

![Hình 5. Năm lần đo ở cùng một thời điểm. Chiều cao thì biết rõ, độ dốc thì hoàn toàn không.](figs/05-vi.svg)

## Đường cong không tha lỗi nào

Nhưng có cái cây nào lớn theo thước kẻ đâu. Có thể khớp một đường cong không? Được, và cách làm chẳng thay đổi gì. Với $y=a+bt+ct^2$, ta cho ma trận thêm một cột ghi các bình phương $0;1;4;9;16$. "Tuyến tính" không có nghĩa là hình vẽ phải thẳng. Chữ ấy có nghĩa là các ẩn $a$, $b$, $c$ đứng riêng từng chữ, nhân với những số đã biết rồi cộng lại. Một quy tắc như $y=a\cdot b^t$, dành cho thứ cứ tăng gấp đôi rồi lại gấp đôi, thì không tuyến tính: ở đó ẩn này nhân với ẩn kia, và hai phép thử của ta không đủ dùng.

Oliver mừng lắm. Uốn một lần mà lệch ít đi thì uốn thêm sẽ lệch ít hơn nữa. Cậu thêm $t^3$ và $t^4$. Thế là có năm cột cho năm chủ nhật, và đường cong đi qua mọi chấm. Tổng bình phương bằng $0$. Cậu tuyên bố từ nay toán học không còn gì để làm cho tốt hơn.

![Hình 6. Đường thẳng không chạm chấm nào. Đường cong có t⁴ gặp đủ mọi chấm, rồi phóng vọt ra khỏi vườn.](figs/06-vi.svg)

| Lũy thừa cao nhất | Tổng bình phương | Đoán cho tuần 5 | Đoán cho tuần 6 |
|---|---:|---:|---:|
| $t$ | 1,6 | 8,8 cm | 10,2 cm |
| $t^2$ | 1,31 | 9,8 cm | 12,2 cm |
| $t^3$ | 0,91 | 12,6 cm | 20,6 cm |
| $t^4$ | 0 | 27 cm | 83 cm |

Chủ nhật sau, cả nhà kéo ra xem, và bác Henry quỳ xuống cỏ. Cây cao $9$ xen-ti-mét.

Thêm một lũy thừa thì tổng bình phương không bao giờ tăng, vì những đường cũ vẫn được phép dùng. Nhưng đường mới không vì thế mà khôn hơn. Trong các chiều cao có cái cây, và có cả cỏ ướt với những chiếc lá mệt. Khi số ẩn bằng số chủ nhật, đường cong học thuộc lòng tất cả, thuộc luôn cả sai số. Hiện tượng ấy gọi là **quá khớp**. Tổng bình phương bằng $0$ chưa chứng tỏ đường cong ấy tốt, vì tổng ấy chỉ biết những lần đo đã dùng để tính. Phải đợi một chủ nhật mới thì mới rõ. Bởi vậy nên cất riêng vài số đo, để chúng làm người chấm bài.

## Hỏi xa đến đâu thì được?

::: {.verse}
**Cây táo lên cung trăng**

| Cây mỗi tuần một nhích,
| Cậu kẻ thẳng một đường,
| Xuyên qua mây, qua gió,
| Qua cả mấy tầng sương.
|
| Năm trăm triệu năm nữa
| Ngọn cây chạm cung trăng.
| Cậu ghi ngày vào sổ,
| Chữ nắn nót, thẳng băng.
|
| Cây cao chừng mười mét
| Là dừng lại đấy thôi,
| Xòe tán ra hóng mát,
| Mặc đường kẻ lên trời.
|
| Đường thẳng quen năm chấm,
| Hỏi gần, đáp được ngay.
| Hỏi xa, nó vẫn đáp,
| Nhưng đúng sai, ai hay.
:::

Cậu tính không sai. Mỗi tuần $1{,}4$ xen-ti-mét thì cây cần chừng $526$ triệu năm. Có điều năm chủ nhật không kể gì về những cái cây đã già. Chúng không thể biết rằng đến một lúc nào đó cây táo thôi không cao nữa. Càng đi xa khỏi những chỗ đã đo, lời đoán càng ít đáng tin, dù tổng bình phương có nhỏ đến mấy.

Câu hỏi của bác Henry thì gần hơn. Đường thẳng lên tới bậu cửa, $12$ xen-ti-mét, khi $1{,}8+1{,}4t=12$, tức là quá tuần $7$ một chút. Còn hai ba chủ nhật nữa. Bác ghi "sao Thổ" vào lịch cho mọi đêm trong hai tuần tới, vẫn đo cây đều đặn, và hứa sẽ tìm cho cây một chỗ đẹp hơn trước mùa đông. Bác sĩ cũng kẻ một đường qua những lần đo chiều cao của một đứa trẻ, kỹ sư kẻ một đường qua những độ dài của chiếc lò xo treo vật nặng dần. Họ tin độ dốc, nhưng ra ngoài khoảng đã đo thì dè dặt.

## Con đường đã đi

![Hình 7. Từ năm chủ nhật đến một lời dự đoán.](figs/07-vi.svg)

::: {.verse}
**Đường thẳng và năm chấm**

| Kẻ đường giữa chấm thấp cao,
| Lệch đâu cắt giấy, ô nào cũng ghi.
| Tổng ô nhỏ nhất, chọn đi,
| Dẫu không chạm chấm, có gì mà lo.
| Đường cong chạm hết, hay ho,
| Đoán sai hay đúng, hãy dò tuần sau.
:::

Bác Henry chép tất cả vào cuốn sổ lớn của đài thiên văn. Trong sổ ấy, tuần không tính từ cái cây mà tính từ đêm đầu tiên, cách nay ba mươi năm, nên năm chủ nhật của bác là các tuần từ $1560$ đến $1564$. Rồi bác đưa các con số vào chiếc máy tính bằng đồng, loại có bốn ô cửa nhỏ, để máy xác nhận độ dốc. Máy kêu ù ù, lách cách một hồi, rồi thè ra cái lưỡi giấy. Nó đã nuốt phải thứ gì vậy? Đó là câu chuyện tiếp theo.

## Bí mật toán học

> **Đường hồi quy.** Cho các điểm $(t_1;y_1),\dots,(t_m;y_m)$ mà các $t_i$ không bằng nhau tất cả. Đường $y=\hat a+\hat bt$ có tổng $\sum(y_i-a-bt_i)^2$ nhỏ nhất là đường duy nhất thỏa mãn $A^{\mathsf T}A\binom{\hat a}{\hat b}=A^{\mathsf T}\mathbf y$, trong đó hàng thứ $i$ của $A$ là $(1;\ t_i)$.
>
> **Công thức.** Với các trung bình $\bar t$ và $\bar y$:
> $$\hat b=\frac{\sum(t_i-\bar t)(y_i-\bar y)}{\sum(t_i-\bar t)^2},\qquad \hat a=\bar y-\hat b\,\bar t$$
> Đường này đi qua điểm $(\bar t;\bar y)$, và các phần dư có tổng bằng $0$.
>
> **Đường cong.** Với $y=c_0+c_1t+\cdots+c_dt^d$, hàng thứ $i$ của $A$ là $(1;\ t_i;\ t_i^2;\ \dots;\ t_i^d)$. Nếu trong các $t_i$ có ít nhất $d+1$ số khác nhau thì có đúng một đường cong tốt nhất. Nếu chỉ có đúng $d+1$ điểm và các $t_i$ khác nhau cả, đường cong ấy đi qua mọi điểm.

Ký hiệu $\sum$ nghĩa là "cộng qua mọi lần đo", $\bar t$ là trung bình của các $t_i$, chiếc mũ nghĩa là "tốt nhất". Số $d$ là lũy thừa cao nhất. Số $d$ lớn thì đường cong uốn được nhiều hơn, còn cách giải vẫn như cũ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hai ẩn $a$ và $b$ | Bảng số đã có, đường thẳng phải tìm | Biến các chấm thành phương trình |
| Chỗ lệch thẳng đứng | Những tờ giấy vuông trên các chấm | So sánh công bằng hai đường thẳng |
| Điểm trung bình | Chiếc đinh ghim qua tờ giấy | Bớt được một ẩn |
| Các thời điểm khác nhau | Năm chủ nhật, không phải một buổi chiều | Chắc chắn tìm được độ dốc |
| Thêm cột | Mỗi lũy thừa một cột | Khớp đường cong bằng cùng một cách |
| Quá khớp | Đường cong học thuộc cả cỏ ướt | Dùng một chủ nhật mới để chấm một quy tắc |
| Tầm của một quy tắc | Đường thẳng ở gần năm chấm | Biết được dự đoán xa tới đâu |

## Thử nghĩ xem

1. Một cái cây khác cao $1$, $2$ và $4$ xen-ti-mét ở các tuần $0$, $1$, $2$. Hãy tìm chiếc đinh và độ dốc.
2. Đầu thước của bác Henry bị mòn, nên số đo nào cũng thiếu $2$ xen-ti-mét. Khi bác sửa lại tất cả, $\hat a$ và $\hat b$ thay đổi thế nào?
3. Có một đường cong đi qua đủ mười hai điểm của một bảng số, và chủ nhân của nó rất tự hào. Bạn sẽ hỏi xin người ấy thứ gì?

::: {.answers}
**Lời giải.** 1. Tuần trung bình là $1$, chiều cao trung bình là $7/3$. Tính từ trung bình, các tuần là $-1;0;1$, nên $\hat b=(-1\cdot1+0\cdot2+1\cdot4)/2=3/2$ và $\hat a=7/3-3/2=5/6$. (Ở đây có thể dùng luôn các chiều cao ban đầu, vì các tuần tính từ trung bình có tổng bằng $0$.) 2. Chiều cao nào cũng tăng $2$, nên $\hat a$ tăng $2$. Độ dốc giữ nguyên, vì hiệu giữa các chiều cao không đổi. 3. Xin điểm thứ mười ba mà người ấy chưa dùng. Và hỏi thêm: đường cong ấy có bao nhiêu ẩn? Nếu là mười hai thì các điểm nằm ở đâu nó cũng đi qua được.
:::

## Ghi chú lịch sử

**Tìm lại một hành tinh.** Ngày 1 tháng 1 năm 1801, Giuseppe Piazzi phát hiện tiểu hành tinh Ceres. Ông chỉ theo dõi được nó trên chín độ của quỹ đạo thì nó khuất sau Mặt Trời. Nhiều nhà thiên văn đoán xem nó sẽ hiện ra lại ở đâu. Lời đoán của Carl Friedrich Gauss khác hẳn những người kia, và ngày 7 tháng 12, người ta tìm thấy Ceres gần như đúng chỗ ông đã nói. Ông đã dùng bình phương tối thiểu, tuy lúc ấy không kể ra. Cây táo của ta giải thích được một phần chuyện này. Đường đi quanh Mặt Trời không phải muốn uốn thế nào cũng được. Chỉ vài con số là tả được cả đường, nên một đoạn ngắn, nếu đo cẩn thận, cũng đã nói lên nhiều điều.

*Nguồn: MacTutor History of Mathematics, "Johann Carl Friedrich Gauss".*
