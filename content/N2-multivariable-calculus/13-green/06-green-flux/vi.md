---
title: Dọc theo và băng qua
form: 2
quote: "Hôm thứ Ba tôi bay qua hàng rào, thế mà chẳng ai thèm đếm tôi."
by: "Một nhúm cỏ khô, giờ đang ở trên cây mận"
---

Thứ Hai, thửa đầu tiên đã cắt xong, cỏ nằm rạp trên mặt đất. Bây giờ phải trở cỏ cho mặt kia cũng khô. Vì thế bác trồng cỏ có một câu hỏi về ngọn gió thổi trên ruộng: gió có trở cỏ giúp không, để bác khỏi phải lấy cào ra? Câu hỏi thứ hai đến theo đường thư. Dây phơi của ông hàng xóm căng ngay sau hàng rào phía đông, mà áo ông phơi mãi không khô. Ông viết rằng ruộng của bác giữ gió lại, và cứ mỗi cơn gió đã vào mà không ra thì ông đòi một đồng.

Như mọi khi, bác muốn chỉ đi quanh bờ ruộng mà có cả hai câu trả lời. Cô bé Alice và cậu Oliver bắt đầu ở cùng một góc, cùng một ngọn gió, cùng một thửa ruộng. Đến lúc gặp lại nhau, sổ của Alice ghi $-1$, sổ của Oliver ghi $0$. Ai cũng tưởng bạn kia tính sai.

## Ngọn gió không có khúc quanh

Gió chiều hôm ấy từ phía tây thổi thẳng về đông, ở đâu cũng vậy. Ở hàng rào phía nam thì lặng gió, càng lên bắc gió càng mạnh. Ở cách hàng rào phía nam một khoảng $y$, gió mạnh $y$. Vậy đó là gió $(y;\ 0)$.

"Gió này thì xoay được cái gì," bác trồng cỏ nói. "Có đi vòng quanh đâu, chỉ thổi thẳng một mạch." Phần lớn mọi người sẽ nói như vậy. Alice đặt hai cọng rơm bắt chéo nhau thành chữ thập, xuyên một cái kim qua giữa rồi cắm xuống đất. Chữ thập bắt đầu quay, theo chiều kim đồng hồ.

![Hình 1. Gió thổi thẳng về đông, phía nam yếu hơn, phía bắc mạnh hơn. Chữ thập rơm quay theo chiều kim đồng hồ.](figs/01-vi.svg)

Đầu phía bắc của chữ thập bị đẩy mạnh hơn đầu phía nam. Đầu phía bắc đi trước về hướng đông và kéo cả chữ thập quay theo. Muốn thế gió không cần phải đi vòng tròn. Với gió thổi thẳng ở khắp nơi thì chỉ cần hai bên mạnh yếu khác nhau là đủ.

::: {.verse}
**Chữ thập bằng rơm**

| Gió thổi thẳng một đường
| Như kẻ vào trang giấy.
| Thế mà chữ thập rơm
| Cứ quay cho mà thấy!
|
| "Phía trên gió thổi mạnh,
| Phía dưới gió đứng yên.
| Tôi ở giữa, phải chịu
| Quay theo ngọn gió trên."
:::

## Một hàng rào, hai quyển sổ

Giờ thì xem hai quyển sổ. Lấy một hình vuông cạnh $1$, góc tây nam ở $(0;\ 0)$. Alice đếm phần gió thổi *dọc theo* hàng rào, như trong cả chương này: gió xuôi theo người đi là cộng, gió ngược là trừ. Con số ấy gọi là **lưu số**. Oliver đếm phần gió thổi *băng qua* hàng rào: ra khỏi ruộng là cộng, vào trong ruộng là trừ. Con số ấy gọi là **thông lượng**.

| Cạnh | Alice, dọc theo | Oliver, băng qua |
|---|---:|---:|
| Nam, gió bằng $0$ | $0$ | $0$ |
| Đông, gió thổi ra | $0$ | $+\frac12$ |
| Bắc, gió ngược người đi | $-1$ | $0$ |
| Tây, gió thổi vào | $0$ | $-\frac12$ |
| Số của vòng | $-1$ | $0$ |

Ở cạnh phía đông, độ mạnh tăng từ $0$ đến $1$, nên trung bình là $\frac12$. Ở cạnh phía tây cũng vậy, chỉ khác là gió thổi vào. Thế là cả hai quyển sổ đều đúng, mỗi quyển trả lời một câu hỏi. Số $-1$ của Alice nói rằng cỏ bị xoay, theo chiều kim đồng hồ. Số $0$ của Oliver nói rằng không khí vào bao nhiêu thì ra bấy nhiêu, ruộng chẳng giữ lại chút nào.

![Hình 2. Cùng một ngọn gió, cùng một hàng rào. Bên trái là phần thổi dọc theo, bên phải là phần thổi băng qua.](figs/02-vi.svg)

Phía nào là "ra"? Người đi ngược chiều kim đồng hồ có ruộng ở bên tay trái, vậy phía ngoài ở bên tay phải. Mũi tên dài $1$ chỉ theo hướng đi gọi là $\mathbf T$. Mũi tên dài $1$, từ hàng rào chỉ thẳng sang phải, gọi là **vector pháp tuyến đơn vị** $\mathbf n$. Pháp tuyến nghĩa là vuông góc với hàng rào, đơn vị nghĩa là dài $1$. Một bước nhỏ $(dx;\ dy)$ có độ dài $ds$ chính là $\mathbf T\,ds$. Cũng bước ấy quay sang phải là $(dy;\ -dx)$, tức là $\mathbf n\,ds$. Vậy phần gió thổi băng qua bước ấy là

$$(P;\ Q)\cdot(dy;\ -dx)=P\,dy-Q\,dx.$$

![Hình 3. Người đi có ruộng ở bên tay trái. T chỉ tới trước, vector pháp tuyến đơn vị n chỉ sang phải, ra khỏi ruộng.](figs/03-vi.svg)

Lấy một ngọn gió khác, gió $(x;\ y)$, từ góc $(0;\ 0)$ thổi ra mọi phía. Dọc theo bốn cạnh, gió cho $\frac12$, $\frac12$, $-\frac12$ và $-\frac12$, cộng lại là $0$. Băng qua bốn cạnh, gió cho $0$, $1$, $1$ và $0$, cộng lại là $2$. Ngọn gió này chẳng xoay cái gì, nhưng không khí ra nhiều hơn vào. Phần dôi ra phải từ trên cao xuống, và với ngọn gió như thế thì ông hàng xóm lại nợ bác trồng cỏ một đồng.

![Hình 4. Ngọn gió thổi ra từ một góc. Dọc theo hàng rào thì mọi thứ triệt tiêu. Băng qua hàng rào thì 2 đi ra.](figs/04-vi.svg)

## Vẫn là định lý ấy

Số của Alice là một tổng trên phía trong. Đó chính là định lý Green: lưu số bằng tổng của rot. Số của Oliver có phải cũng là một tổng như thế không? Cậu đã sẵn sàng làm lại từ đầu, từ luống bắp cải, bốn cạnh, rồi các dải.

Không cần đến thế. Ở mỗi chỗ, ta quay ngọn gió sang trái một góc vuông, giữ nguyên độ mạnh. Khi đó $(P;\ Q)$ trở thành $(-Q;\ P)$. Phần gió trước đây băng qua hàng rào để ra ngoài, tức là sang bên phải người đi, thì bây giờ thổi tới trước, dọc theo hàng rào. Vậy tổng băng qua của Oliver trong gió cũ chính là tổng dọc theo của Alice trong gió mới. Mà với gió mới thì ta đã có định lý. Rot của gió mới là

$$\frac{\partial P}{\partial x}-\frac{\partial(-Q)}{\partial y}=\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}.$$

![Hình 5. Ngọn gió ban đầu và ngọn gió quay sang trái một góc vuông. Phần trước đây băng qua hàng rào thì nay đi dọc theo.](figs/05-vi.svg)

Con số này gọi là **độ phân kỳ** của ngọn gió, viết là $\operatorname{div}$. Vậy thông lượng ra khỏi ruộng bằng tổng của độ phân kỳ trên phía trong. Với gió $(y;\ 0)$, độ phân kỳ là $0+0=0$, đúng số $0$ của Oliver. Với gió $(x;\ y)$, độ phân kỳ là $1+1=2$ ở mọi chỗ, trên diện tích $1$ thì được $2$.

## Tại một điểm

Hai quyển sổ đều nói về cả thửa ruộng. Thế còn tại một điểm thì sao? Ta cho thửa ruộng co nhỏ lại. Quanh một ô vuông nhỏ, lưu số là tổng của rot trên ô ấy. Rot không có chỗ nhảy, nên trên một ô nhỏ thì ở đâu cũng gần bằng nhau. Đem lưu số chia cho diện tích, ta được gần đúng giá trị của rot tại điểm ấy. Với thông lượng và độ phân kỳ cũng vậy. Đây là gió $(x^2-y;\ xy)$ trên những ô vuông có góc tây nam ở $(1;\ 1)$:

| Cạnh ô vuông | Lưu số chia diện tích | Thông lượng chia diện tích |
|---:|---:|---:|
| $1$ | $2{,}5$ | $4{,}5$ |
| $0{,}5$ | $2{,}25$ | $3{,}75$ |
| $0{,}1$ | $2{,}05$ | $3{,}15$ |
| $0{,}01$ | $2{,}005$ | $3{,}015$ |

Rot là $y-(-1)=y+1$, tại $(1;\ 1)$ bằng $2$. Độ phân kỳ là $2x+x=3x$, tại đó bằng $3$. Thế là cả hai con số đều có một ý nghĩa rất cụ thể. Độ phân kỳ tại một điểm là thông lượng ra khỏi điểm ấy, tính trên mỗi đơn vị diện tích. Chỗ nào độ phân kỳ dương thì như có mạch nước phun lên, chỗ nào âm thì như có lỗ thoát. Rot tại một điểm là lưu số quanh điểm ấy, tính trên mỗi đơn vị diện tích.

Chữ thập rơm cho ta thấy rot, hết thanh này đến thanh kia. Thanh nằm theo hướng tây đông bị quay với tốc độ $\frac{\partial Q}{\partial x}$, vì số này cho biết đầu phía đông bị đẩy lên bắc mạnh hơn điểm giữa bao nhiêu. Thanh nằm theo hướng nam bắc bị quay với tốc độ $-\frac{\partial P}{\partial y}$. Hai thanh buộc chặt vào nhau, nên một chữ thập nhỏ quay với tốc độ trung bình của hai thanh, tức là một nửa rot. Trong gió $(y;\ 0)$, thanh thứ nhất muốn nằm yên, tốc độ $0$, thanh thứ hai muốn quay với tốc độ $-1$. Vậy chữ thập quay với tốc độ $-\frac12$.

Trong tất cả chuyện này chỉ có phần chênh lệch giữa hai đầu thanh và điểm giữa là đáng kể. Thế nên cái kim giữ điểm giữa đứng yên, hay chữ thập trôi theo gió, thì cũng vậy: chữ thập quay nhanh như nhau.

Hai con số không phụ thuộc vào nhau. Cả bốn trường hợp đều có:

| Ngọn gió | Rot | Độ phân kỳ | Điều nhìn thấy |
|---|---:|---:|---|
| $(y;\ 0)$ | $-1$ | $0$ | chữ thập quay, không khí vào bao nhiêu ra bấy nhiêu |
| $(x;\ y)$ | $0$ | $2$ | chữ thập không quay, không khí ra nhiều hơn vào |
| $(x-y;\ x+y)$ | $2$ | $2$ | chữ thập quay, không khí ra nhiều hơn vào |
| quanh cột, ở bên cạnh cột | $0$ | $0$ | chữ thập không quay, không khí vào bao nhiêu ra bấy nhiêu |

![Hình 6. Bốn ngọn gió, mỗi hình có một chữ thập cắm kim. Hai ngọn làm chữ thập quay, hai ngọn đưa ra khỏi ô vuông nhỏ nhiều hơn đưa vào. Chấm nâu ở ô cuối là cái cột.](figs/06-vi.svg)

Dòng cuối trái ngược với dòng đầu. Trong gió quanh cột ở Chương 13.4, mọi thứ đều đi vòng tròn. Cắm kim ở $(1;\ 0)$, cách cột một bước về phía đông. Ở đó gió thổi lên bắc, mạnh $1$. Xa cột hơn thì gió yếu hơn, và điều này làm thanh tây đông quay theo chiều kim đồng hồ, tốc độ $-1$. Nhưng gió còn uốn cong sang trái. Vì thế đầu phía bắc của thanh kia bị đẩy lệch một chút về tây, và thanh ấy quay ngược chiều kim đồng hồ, tốc độ $+1$. Hai bên triệt tiêu, chữ thập đứng yên. Bỏ kim ra thì chữ thập trôi một vòng quanh cột, mà lúc nào cũng chỉ về những hướng như cũ. Còn ngọn gió thổi thẳng lại làm chữ thập quay. Vậy chỉ nhìn đường đi của gió thì không ai biết được gió có làm quay thứ gì không.

Người vẽ bản đồ thời tiết dùng cả hai con số. Chỗ nào gió gần mặt đất có độ phân kỳ âm thì không khí dồn đến nhiều hơn đi, và phần dồn lại phải bốc lên cao. Người ta tìm mây ở những chỗ ấy.

## Con đường đã đi

![Hình 7. Từ hai câu hỏi về ngọn gió đến hai con số tại mỗi điểm.](figs/07-vi.svg)

Thế là bác trồng cỏ có hai câu trả lời. Ruộng của bác chẳng giữ lại chút gió nào: phía tây vào bao nhiêu thì phía đông ra bấy nhiêu, và ông hàng xóm nhận được một bản chép trang sổ của Oliver. Còn cỏ thì bác cần gió trở giúp, mà gió chỉ biết xoay. Cỏ xoay như kim đồng hồ, nằm bẹt trên mặt đất, mặt dưới vẫn ở dưới. Rốt cuộc bác vẫn phải đi lấy cào. Ruộng đã cắt rồi, nên lần đầu tiên trong cả tuần ai cũng được bước lên, và trong một lúc chẳng ai biết nên bắt đầu bước thế nào.

Hôm thứ Ba có một nhúm cỏ khô mắc trên cây mận sau hàng rào. Oliver giở sổ ra xem lại. Số $0$ vẫn đúng, nhưng đó là tổng tính cho không khí. Không khí đi ra bao nhiêu thì từ phía tây lại có không khí khác vào bấy nhiêu. Còn cỏ khô thì chẳng có nhúm nào từ phía tây bay vào. Vậy thông lượng bằng $0$ không giữ được một nhúm cỏ ở nhà, mà về cỏ thì chưa ai hỏi cậu cả.

::: {.verse}
**Hai người ở một hàng rào**

| Một người đếm gió dọc rào,
| Người kia đếm gió ra vào hai bên.
| Cỏ xoay hay cỏ nằm yên,
| Hỏi người thứ nhất, nói liền là xong.
| Gió vào, gió ở lại không,
| Hỏi người kia, vẫn đứng trông bờ rào.
:::

Trong bếp của nông trại có hai quyển sách nấu ăn thật nặng và một cái nắp lọ mứt. Liệu từ ba món ấy có làm ra được một ngọn gió thổi thẳng mà vẫn làm quay được cái gì không?

## Bí mật toán học

> **Lưu số và thông lượng:** đi theo biên của $D$ sao cho $D$ ở bên trái. Gọi $\mathbf T$ là vector đơn vị theo hướng đi và $\mathbf n$ là vector pháp tuyến đơn vị, chỉ ra khỏi $D$. Lưu số là $\oint\mathbf F\cdot\mathbf T\,ds=\oint P\,dx+Q\,dy$, thông lượng là $\oint\mathbf F\cdot\mathbf n\,ds=\oint P\,dy-Q\,dx$. Ở đây $ds$ là một mẩu nhỏ của độ dài biên.
>
> **Định lý Green, hai lần:** lưu số $=\iint_D\Bigl(\dfrac{\partial Q}{\partial x}-\dfrac{\partial P}{\partial y}\Bigr)\,dA$ và thông lượng $=\iint_D\Bigl(\dfrac{\partial P}{\partial x}+\dfrac{\partial Q}{\partial y}\Bigr)\,dA$.
>
> **Tại một điểm:** cho các ô vuông nhỏ cạnh $h$ co lại về một điểm. Khi đó lưu số chia cho $h^2$ tiến đến rot tại điểm ấy, thông lượng chia cho $h^2$ tiến đến độ phân kỳ tại điểm ấy.

Các điều kiện giống như ở Chương 13.4: $P$ và $Q$ có các đạo hàm riêng liên tục trên một tập mở chứa $D$ và biên của $D$. Định lý thứ hai là định lý thứ nhất cho ngọn gió $(-Q;\ P)$. Dòng thứ ba đúng vì trên một ô vuông nhỏ, hàm liên tục chỉ khác chút ít so với giá trị tại điểm ấy. Một chữ thập nhỏ, có kim hay không, quay với tốc độ bằng một nửa rot, nếu mỗi thanh muốn đi theo gió ở hai đầu và hai thanh buộc chặt vào nhau.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Lưu số | Alice đếm dọc theo hàng rào | Gió có làm quay thứ gì không? |
| Thông lượng | Oliver đếm băng qua hàng rào | Không khí ra có nhiều hơn vào không? |
| Rot tại một điểm | Chữ thập rơm trên cái kim | Tìm chỗ quay, cả trong gió thổi thẳng |
| Độ phân kỳ tại một điểm | Mạch nước phun hoặc lỗ thoát | Tìm chỗ có thứ sinh ra hoặc mất đi |
| Ngọn gió quay đi | Ra ngoài thành tới trước | Chứng minh một lần, được hai định lý |

## Thử nghĩ xem

1. Hãy tìm thông lượng của gió $(x^3;\ y^3)$ ra khỏi hình vuông có $x$ và $y$ từ $0$ đến $1$, một lần tính từ các cạnh, một lần tính từ bên trong.
2. Gió xoay $(-y;\ x)$ thổi quanh đường tròn bán kính $r$, tâm $(0;\ 0)$. Lưu số và thông lượng là bao nhiêu? Kiểm tra cả hai bằng một diện tích.
3. Trong một cái ao kín, nước chảy chỗ này chỗ kia, không có gì vào hay ra qua bờ. Điều đó cho bạn biết gì về độ phân kỳ ở bên trong? Độ phân kỳ có bắt buộc bằng $0$ ở mọi chỗ không?

::: {.answers}
**Lời giải.** 1. Băng qua cạnh đông và cạnh bắc, gió thổi ra với độ mạnh $1$, băng qua hai cạnh kia thì bằng $0$: tất cả là $2$. Tính từ bên trong: độ phân kỳ là $3x^2+3y^2$, tổng trên hình vuông là $1+1=2$. 2. Gió thổi dọc theo đường tròn với độ mạnh $r$. Vậy lưu số là $r\cdot2\pi r=2\pi r^2$, gấp đôi diện tích, khớp với rot bằng $2$. Không có gì băng qua, nên thông lượng bằng $0$, khớp với độ phân kỳ bằng $0$. 3. Tổng của độ phân kỳ trên cả ao bằng $0$. Ở từng chỗ thì có thể khác $0$: nước có thể trào từ dưới lên ở chỗ này, nếu ở chỗ khác nước chìm xuống cũng mạnh như thế. Bờ ao chỉ cho biết tổng.
:::

## Ghi chú lịch sử

**Twirl hay curl.** Tháng Mười một năm $1870$, nhà vật lý James Clerk Maxwell đang tìm tên gọi, và ông viết thư bàn với người bạn là Peter Guthrie Tait. Với con số mà ta gọi là độ phân kỳ, ông đề nghị chữ Convergence, nghĩa là sự tụ lại, vì ông đếm phần đi vào. Với sự quay thì ông có cả một danh sách. Twist cũng được, nhưng nghe như cái đinh vít. Turn hoặc Version thì hơn. Twirl không dính dáng gì đến đinh vít và khá bạo, nhưng có lẽ quá sôi nổi đối với các nhà toán học thuần túy. Vậy thì vì ông Cayley, có thể nói là Curl, nghĩa là lọn tóc xoăn. Chữ ấy còn lại trong sách tiếng Anh đến nay. Chữ rot của ta thì lấy từ tiếng Pháp rotationnel, nghĩa là thuộc về sự quay. Còn Convergence thì được William Kingdon Clifford đảo ngược vào năm $1878$: ông đếm phần đi ra, giống như Oliver, và gọi là divergence.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (C và D)", MacTutor.*
