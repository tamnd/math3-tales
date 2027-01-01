---
title: Xuống cầu thang
form: 2
quote: "Đã nhận hàng. Bốn bậc, đúng như đơn. Chúng tôi đã đứng ngay trước bộ cầu thang mà chờ. Xin gửi cho thứ gì biết rơi."
by: "Ông Edmund ở cửa hiệu ven biển, viết trên bưu thiếp"
---

Trong cuốn danh mục của ông Edmund có năm bộ cầu thang, và dưới hình bộ nào cũng ghi đúng một câu: "Bốn bậc, gỗ sồi, nặng bốn cân, đã cân hai lần." Lời giới thiệu ấy rất thật thà. Chỉ có một chỗ dở, và đến đơn hàng đầu tiên thì lộ ra. Cửa hiệu ven biển viết: "Xin gửi bộ cầu thang bốn bậc nặng bốn cân." Ông Edmund gửi đi một bộ. Một tuần sau, bộ ấy quay về, kèm một tấm bưu thiếp khá lạnh nhạt.

Các ông Edmund khác không nhìn thấy hình, vì thợ in lúc nào cũng bỏ hình đi cho đỡ tốn mực. Họ đặt hàng theo lời. Vậy phải ghi gì vào danh mục để người ta đặt được một bộ theo đúng việc mà bộ ấy làm?

## Cầu thang làm việc gì

Mỗi chiếc cầu thang ở đây là một cỗ máy. Trên mỗi bậc đặt một con số, và mỗi nhịp, mọi con số rơi xuống một bậc. Số ở bậc thấp nhất rơi ra khỏi cầu thang và mất. Bậc trên cùng để trống, vì không còn gì rơi xuống đó. Đọc các bậc từ dưới lên, cầu thang bốn bậc làm với cú đẩy như thế này:

$$(a;\ b;\ c;\ d)\ \mapsto\ (b;\ c;\ d;\ 0)$$

![Hình 1. Cầu thang bốn bậc và cú đẩy (2; 5; 1; 3). Mỗi nhịp, mọi con số rơi xuống một bậc.](figs/01-vi.svg)

Sau nhịp thứ tư thì chẳng còn gì, dù lúc đầu trên cầu thang có những số nào. Cỗ máy $N$ có tính chất ấy gọi là **lũy linh**: có một số nguyên $k$ sao cho $N^k=0$. Nghĩa là sau $k$ nhịp, *mọi* cú đẩy đều thành vector 0. Chữ "linh" ở đây nghĩa là số 0: một lũy thừa của máy bằng 0.

Loại máy này ta gặp rồi. Trong truyện 6.1, bớt phần kéo giãn đi thì phần còn lại thả mũi tên rơi xuống giá, rồi rơi mất. Vì vậy cả truyện này chỉ nói về chuyện rơi. Hiểu hết chuyện rơi rồi, đến truyện 6.4 ta mới trả phần kéo giãn về chỗ cũ.

## Cũng bốn bậc mà mỗi bộ một khác

Oliver thấy tấm bưu thiếp thật bất công. Bốn bậc là bốn bậc, cậu nghĩ, bác thợ mộc ghép chúng thế nào thì có gì quan trọng. Cậu bèn mở cả năm bộ ra.

![Hình 2. Năm bộ trong danh mục. Bộ nào cũng có tất cả bốn bậc.](figs/02-vi.svg)

Có một cầu thang dài. Có bộ gồm một cầu thang ba bậc và một bậc rời. Có hai cầu thang hai bậc. Có một cầu thang hai bậc đứng cạnh hai bậc rời, và có bốn bậc rời. Bộ cuối cùng chính là bộ đã đi ra biển. Trên một bậc rời, con số chỉ có nước rơi ra ngoài. Sau một nhịp là xong hết, thế mà người ta đã đứng trước bộ ấy cả tuần.

Đã đủ chưa? Ai cắt bốn bậc thành các cầu thang thì bắt đầu từ chiếc dài nhất. Chiếc ấy có $4$ bậc thì hết gỗ. Có $3$ bậc thì còn thừa một bậc rời. Có $2$ bậc thì còn thừa hai bậc, ghép thành một chiếc hoặc để rời cả hai. Có $1$ bậc thì tất cả đều là bậc rời. Vậy có năm bộ. Với năm bậc thì có bảy bộ. Các cầu thang đứng cạnh nhau theo thứ tự nào cũng được.

Alice đặt lên mỗi bậc một đồng xu rồi cho cả năm bộ chạy cùng lúc. Sau mỗi nhịp, hai bạn đếm số xu còn lại.

| Bộ | Lúc đầu | 1 nhịp | 2 nhịp | 3 nhịp | 4 nhịp |
|---|---:|---:|---:|---:|---:|
| 4 | 4 | 3 | 2 | 1 | 0 |
| 3 và 1 | 4 | 2 | 1 | 0 | 0 |
| 2 và 2 | 4 | 2 | 0 | 0 | 0 |
| 2; 1 và 1 | 4 | 1 | 0 | 0 | 0 |
| 1; 1; 1 và 1 | 4 | 0 | 0 | 0 | 0 |

Không có hai hàng nào giống nhau. Đây chính là thứ phải ghi vào danh mục! Sau nhịp thứ nhất vẫn còn dễ lầm bộ thứ hai với bộ thứ ba, vì bộ nào cũng còn $2$ đồng xu. Đến nhịp thứ hai mới phân biệt được.

Mỗi đồng xu thay cho một con số muốn chọn thế nào cũng được. Còn $2$ đồng xu nghĩa là trong thứ đi ra vẫn còn hai con số tự do. Quyển A1 gọi đó là hạng của tấm biển: số chiều của tất cả những gì có thể đi ra. Vậy mỗi hàng của bảng là các hạng của $I,N,N^2,N^3,N^4$, và có thể đếm các hạng ấy ngay trên tấm biển, không cần thấy cầu thang. Lát nữa ta sẽ thử với một tấm biển hai hàng, còn với những tấm lớn hơn thì ở truyện 6.5.

::: {.verse}
**Trích danh mục**

| Bộ đầu bốn bậc nối liền,
| Rơi xong bốn nhịp mới yên cả nhà.
| Bộ hai, bậc lẻ kèm ba,
| Nhịp ba vừa dứt, thế là hết rơi.
| Bộ ba hai chiếc một đôi,
| Hai lần là lặng, nghỉ ngơi cả làng.
| Bộ tư hai bậc một thang,
| Thêm hai bậc lẻ xếp hàng kế bên.
| Bộ năm nằm bẹt như nền,
| Mới nghe một nhịp, đã yên cả rồi.
| Cân lên thì giống nhau thôi,
| Muốn phân biệt được, phải ngồi xem rơi.
:::

## Đếm theo hàng

Thợ in không chịu in cầu thang, nhưng trong hộp chữ có đầy những dấu chấm. Alice vẽ cho mỗi cầu thang một cột chấm rồi lật ngược lại, bậc thấp nhất nằm trên cùng, thành ra các cột rủ xuống như những nhũ băng. Làm thế thì những bậc rơi ra trước nằm ở hàng thứ nhất, và ta đếm hàng từ trên xuống, đúng như khi đọc sách. Đó là **sơ đồ chấm**. Mỗi nhịp, hàng trên cùng biến mất.

![Hình 3. Năm bộ vẽ bằng chấm. Mỗi cột là một cầu thang, bậc thấp nhất nằm trên cùng. Các vòng tròn rỗng là hàng sẽ mất ở nhịp thứ nhất.](figs/03-vi.svg)

Bây giờ đừng nhìn cột mà nhìn hàng. Hàng thứ nhất có một chấm cho mỗi cầu thang. Hàng thứ hai có một chấm cho mỗi cầu thang từ hai bậc trở lên, hàng thứ ba có một chấm cho mỗi cầu thang từ ba bậc trở lên.

| Bộ | Hàng 1 | Hàng 2 | Hàng 3 | Hàng 4 |
|---|---:|---:|---:|---:|
| 4 | 1 | 1 | 1 | 1 |
| 3 và 1 | 2 | 1 | 1 | 0 |
| 2 và 2 | 2 | 2 | 0 | 0 |
| 2; 1 và 1 | 3 | 1 | 0 | 0 |
| 1; 1; 1 và 1 | 4 | 0 | 0 | 0 |

Đó đúng là số xu rơi mất sau mỗi nhịp. Bộ 3 và 1 lần lượt có $4;\ 2;\ 1;\ 0$ đồng xu, tức là mất $2;\ 1;\ 1$, và các hàng của bộ ấy cũng có $2;\ 1;\ 1$ chấm.

Từ đây đọc ra ngay được hai điều. Bộ này có mấy cầu thang? Nhịp đầu rơi mất bao nhiêu đồng xu thì có bấy nhiêu cầu thang, tức là bằng số chiều bị $N$ đưa về vector 0. Đó là số chiều của hạt nhân. Còn cầu thang dài nhất có mấy bậc? Phải chờ bao lâu mới lặng hẳn thì có bấy nhiêu bậc: đó là số $k$ nhỏ nhất để $N^k=0$.

## Một cầu thang chẳng giống cầu thang

"Tấm biển nào biết rơi thì nhìn là biết ngay," Oliver bảo. "Trên đó phải gần như toàn số 0."

Nếu chính các mặt số là các bậc thang thì cậu nói đúng. Bộ hai bậc có tấm biển $\begin{pmatrix}0&1\\0&0\end{pmatrix}$, các số 1 nằm ngay phía trên đường chéo chính. Nhưng giáo sư Abel, thầy của Alice và Oliver, nãy giờ vẫn lục tìm cặp kính giữa đám cầu thang, bèn viết một tấm biển khác lên tờ giấy gói hàng rồi tìm kính tiếp.

$$N=\begin{pmatrix}1&-1\\1&-1\end{pmatrix},\qquad N\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}x-y\\x-y\end{pmatrix}$$

Trên đó chẳng có số $0$ nào. Nhưng thứ đi ra bao giờ cũng có hai số bằng nhau. Cho chúng vào máy lần nữa thì hiệu bằng $0$, và mất hết. Vậy $N^2=0$. Thế các bậc ở đâu? Alice đẩy $(1;\ 0)$. Máy cho ra $(1;\ 1)$, rồi $(0;\ 0)$. Vậy bậc trên là mũi tên $(1;\ 0)$, bậc dưới là mũi tên $(1;\ 1)$. Đếm hạng cũng thấy như thế. Lúc đầu có $2$ con số tự do. Sau một nhịp, chỉ các bội của $(1;\ 1)$ mới đi ra được, tức là còn $1$ con số tự do. Sau hai nhịp thì không còn số nào. Dãy $2;\ 1;\ 0$ là dãy của một cầu thang hai bậc.

![Hình 4. Bên trái: hai mũi tên trên giấy. Bên phải: vẫn hai mũi tên ấy, xếp thành bậc thang. Bậc trên là bậc rơi trước, trên giấy thì không nhất thiết phải nằm cao hơn.](figs/04-vi.svg)

Vậy mỗi bậc thang là một vector, không nhất thiết là một mặt số. Bắt đầu từ một vector $u$ rồi thả rơi cho đến ngay trước khi mất, những vector gặp trên đường,

$$N^{k-1}u,\ \ldots,\ N^2u,\ Nu,\ u\qquad\text{với }N^{k-1}u\neq0\text{ và }N^ku=0,$$

họp thành một **chuỗi**, sách gọi là chuỗi Jordan. Đây chính là cầu thang $k$ bậc của ta, viết từ bậc thấp nhất đến bậc trên cùng. Bậc thấp nhất $N^{k-1}u$ là vector riêng ứng với số $0$.

## Có bớt được bậc nào không?

Bác thợ mộc đề nghị một cách tiết kiệm gỗ. Biết đâu có một bậc chỉ là hỗn hợp của các bậc khác (sách gọi là tổ hợp tuyến tính), vậy thì bỏ được? Lấy cầu thang có ba bậc $N^2u$, $Nu$, $u$, và giả sử có một hỗn hợp của chúng bằng vector 0:

$$a\,N^2u+b\,Nu+c\,u=0.$$

Alice để cho hai nhịp trôi qua. Khi ấy hai số hạng đầu đã rơi ra ngoài, vì $N^3u=0$, và chỉ còn $c\,N^2u=0$. Bậc thấp nhất $N^2u$ khác vector 0, vậy $c=0$. Thế là bậc trên cùng không có mặt trong hỗn hợp. Bây giờ chỉ cần một nhịp, và cũng lý lẽ ấy cho $b=0$. Rồi $a=0$.

![Hình 5. Một hỗn hợp trên ba bậc. Sau hai nhịp, trên cầu thang chỉ còn số c của bậc trên cùng, và ta đọc được số ấy.](figs/05-vi.svg)

Vậy không tiết kiệm được bậc nào. Các bậc của một chuỗi độc lập tuyến tính, dù chuỗi dài đến đâu: cứ chờ đến lúc chỉ còn dấu vết của bậc trên cùng, bậc ấy sẽ phải khai ra con số của mình. Suy ra cầu thang $k$ bậc cần một không gian có ít nhất $k$ chiều. Trong không gian $n$ chiều, máy lũy linh nào cũng lặng hẳn, muộn nhất là sau $n$ nhịp.

Điều đó đúng với không gian hữu hạn chiều. Có một cầu thang không có bậc trên cùng, và ta gặp ngay ở trường. Lấy đạo hàm của một công thức (một đa thức) thì mỗi nhịp số mũ cao nhất giảm một đơn vị (số mũ ấy cũng gọi là bậc của đa thức, đừng lẫn với bậc thang):

$$t^3\ \to\ 3t^2\ \to\ 6t\ \to\ 6\ \to\ 0$$

![Hình 6. Phép lấy đạo hàm trên các đa thức có bậc không quá 3. Đó là một cầu thang bốn bậc. Các hệ số 3; 6; 6 chỉ đổi độ lớn của từng bậc thang.](figs/06-vi.svg)

Trên các đa thức có bậc không quá $3$, phép lấy đạo hàm $D$ là lũy linh, với $D^4=0$. Với các đa thức có bậc tùy ý thì khác. Ở đó, đa thức nào rồi cũng có ngày rơi về $0$, nhưng đa thức bậc $100$ cần tới $101$ nhịp, và không số nhịp nào đủ cho tất cả. Vậy trên không gian ấy $D$ không lũy linh.

Đến tối thì danh mục mới xong. Trong đó có năm hàng con số, không có hình nào, và thợ in khen đây là thứ hay nhất ông Edmund từng viết. Cửa hiệu ven biển đặt bộ "4; 2; 1; 0". Bộ hàng đến nơi lần này rất đúng, dù bưu điện giao mất ba tuần.

## Con đường đã đi

![Hình 7. Con đường đã đi.](figs/07-vi.svg)

Sau quầy của ông Edmund dựng một chiếc hộp dẹt vừa mới về. Trong hộp có một tấm biển, một túi đinh vít và tờ hướng dẫn in bằng mười một thứ tiếng: "Tự lắp cầu thang tại nhà". Oliver đã bắt tay vào lắp, từ dưới đất lên, như người ta vẫn xây mọi thứ. Có phải cỗ máy lũy linh nào cũng tháo được thành những cầu thang như thế, và nên bắt đầu từ bậc nào?

## Bí mật toán học

> **Lũy linh.** Ánh xạ tuyến tính $N:V\to V$ là lũy linh nếu $N^k=0$ với một số $k\geq1$. Nếu $\dim V=n$ thì $N^n=0$.
>
> **Chuỗi.** Nếu $N^{k-1}u\neq0$ và $N^ku=0$ thì các vector $N^{k-1}u,\ldots,Nu,u$ là một chuỗi có độ dài $k$. Chúng độc lập tuyến tính.
>
> **Sơ đồ chấm.** Nếu $V$ có một cơ sở gồm toàn các chuỗi, hãy vẽ cho mỗi chuỗi một cột chấm. Hàng thứ $k$ có bao nhiêu chấm thì có bấy nhiêu chuỗi dài ít nhất $k$, và con số ấy là $\operatorname{rank}N^{k-1}-\operatorname{rank}N^k$.
>
> **Hai con số có ngay.** Số chuỗi là $\dim\ker N$. Độ dài của chuỗi dài nhất là số $k$ nhỏ nhất để $N^k=0$.

$N^k$ nghĩa là $k$ nhịp, và $N^0=I$ nghĩa là chưa có nhịp nào. $\operatorname{rank}$ là hạng, tức số chiều của tất cả những gì có thể đi ra. $\ker N$ là hạt nhân, gồm tất cả những gì về vector 0 ngay ở nhịp đầu. Những điều nói về $N^n=0$ và về các chuỗi đúng trên mọi trường.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Lũy linh | Cỗ máy rồi sẽ lặng, dù cho vào thứ gì | Đó là phần còn lại trong một căn phòng khi đã bớt phần kéo giãn |
| Chuỗi | Cầu thang: mỗi nhịp đưa vector xuống một bậc | Cho ta một cơ sở để nhìn thấy máy đang làm gì |
| Các bậc độc lập | Chờ đến khi chỉ còn dấu vết của bậc trên cùng | Cầu thang $k$ bậc cần $k$ chiều |
| Sơ đồ chấm | Nhũ băng mất hàng trên cùng sau mỗi nhịp | Đổi độ dài thành số bị mất, mà số bị mất thì đếm được |

## Thử nghĩ xem

1. Một bộ có năm bậc, và số còn lại sau mỗi nhịp là $5;\ 3;\ 1;\ 0$. Bộ ấy gồm những cầu thang nào?
2. Tấm biển có các hàng $0\ 2\ 1$, $0\ 0\ 3$ và $0\ 0\ 0$. Hãy chỉ ra rằng máy lũy linh. Đây là một cầu thang hay nhiều cầu thang?
3. Một máy lũy linh có tấm biển không toàn số 0 thì có thể có vector riêng ứng với một số khác $0$ không?

::: {.answers}
**Lời giải.**

1. Số bị mất là $2;\ 2;\ 1$. Vậy có hai cầu thang, cả hai có ít nhất hai bậc, và một chiếc có ít nhất ba bậc. Đó là bộ 3 và 2.
2. $(x;\ y;\ z)$ thành $(2y+z;\ 3z;\ 0)$, rồi $(6z;\ 0;\ 0)$, rồi $(0;\ 0;\ 0)$. Vậy $N^3=0$ còn $N^2\neq0$. Cầu thang dài nhất có ba bậc, mà không gian cũng chỉ có ba chiều. Đây là một cầu thang.
3. Không thể. Nếu $Nv=\lambda v$ với $v\neq0$ thì sau $k$ nhịp ta có $\lambda^kv$. Với một số $k$ nào đó, vector ấy phải là vector 0, mà $v\neq0$, nên $\lambda=0$.
:::

## Ghi chú lịch sử

**Một từ ra đời trong bản chép tay.** Năm 1870, nhà toán học Mỹ Benjamin Peirce đọc trước Viện Hàn lâm Khoa học Quốc gia ở Washington một công trình có tên "Linear Associative Algebra". Viện không đủ tiền in, nên một người phụ nữ có nét chữ đẹp đã chép lại toàn bộ lên đá in thạch bản, mỗi lượt mười hai trang, để in một trăm bản. Trong đó có câu: "When an expression raised to the square or any higher power vanishes, it may be called nilpotent", nghĩa là biểu thức nào nâng lên bình phương hay lũy thừa cao hơn mà biến mất thì có thể gọi là lũy linh. Cũng trong câu ấy, biểu thức nào có một lũy thừa như thế bằng chính mình thì được ông gọi là "idempotent", tiếng Việt là lũy đẳng. Năm 1881, sau khi ông mất, con trai ông là Charles cho in lại công trình trên tạp chí American Journal of Mathematics. Bốn bộ đầu trong danh mục của ông Edmund lũy linh mà không lũy đẳng. Bộ thứ năm có tấm biển toàn số 0, nên vừa lũy linh vừa lũy đẳng.

*Nguồn: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (I)", và tiểu sử "Benjamin Peirce", MacTutor, Đại học St Andrews.*
