---
title: Cú đẩy tệ nhất
form: 2
quote: "Tôi đã đo tiếng ồn ba lần, và lần nào tôi cũng đúng."
by: "Tờ thông báo thứ ba trên cửa"
---

Trên cửa căn phòng dội tiếng có ba tờ thông báo dán chồng từ trên xuống, và chẳng tờ nào đồng ý với tờ nào. Tờ thứ nhất viết rằng trong phòng không có tiếng gì to quá $7$. Tờ thứ hai viết là $9$. Tờ thứ ba, chữ nhỏ và nắn nót, ghi $6{,}71$, lại còn gạch chân hai chữ số sau dấu phẩy.

Căn phòng ấy thuộc Xưởng Tối, nằm sâu dưới Thung lũng Cỗ Máy, nơi người ta chỉ thấy mặt trời trên bưu thiếp. Hôm nay có khách. Cô bé Alice, gặp gì cũng hỏi tại sao, và Oliver, việc gì cũng muốn mình là người đầu tiên, theo giáo sư Abel đi thang máy xuống thăm phòng. Đốc công của xưởng là bà Dunmirra đã đứng chờ ở cửa. Nghe máy chạy, bà luôn nhắm mắt, thành ra chỉ hôm nào buồn chán lắm bà mới nhìn đến mấy tờ giấy trên cửa.

Bà kể rằng có ba người cùng đo một cỗ máy, người nào cũng đo rất cẩn thận. Bà chưa gỡ tờ nào xuống, vì chưa bắt được ai đo sai. Một cỗ máy thì làm sao có tới ba tiếng to nhất?

## Tấm biển trên tường

Cỗ máy là một tấm biển đồng khắc bốn con số. Bên cạnh là hai mặt tròn có kim quay, giống mặt đồng hồ, gọi là hai mặt số. Ở Xưởng Tối, một **cú đẩy** là một cặp số, mỗi mặt số chỉ một số, nên cú đẩy chính là một vector. Tấm biển nhận một cú đẩy và trả lại một cú đẩy khác. Tấm biển là một ma trận, và mỗi lần dùng tấm biển gọi là một nhịp.

$$A=\begin{pmatrix}3&0\\4&5\end{pmatrix},\qquad A\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}3x\\4x+5y\end{pmatrix}$$

Đẩy $(1;0)$ thì nhận về cột thứ nhất là $(3;4)$. Đẩy $(0;1)$ thì nhận về cột thứ hai là $(0;5)$. Mọi cú đẩy khác đều pha từ hai cú này, và câu trả lời cũng được pha theo đúng như thế.

![Hình 1. Hai cú đẩy và hai câu trả lời. Câu trả lời thứ nhất là cột thứ nhất của tấm biển, câu trả lời thứ hai là cột thứ hai.](figs/01-vi.svg)

Đẩy càng mạnh thì tấm biển trả lời càng to, muốn to bao nhiêu cũng được. Vì vậy, trước khi bất hòa, ba người đã thống nhất với nhau một điều: chỉ dùng những cú đẩy cỡ $1$, rồi ghi lại cỡ của câu trả lời lớn nhất. Họ không để ý rằng trong câu ấy có một chữ mà mỗi người hiểu một cách. Đó là chữ "cỡ".

## Ba cây thước

Câu trả lời $(3;4)$ lớn cỡ nào? Người thứ nhất cộng hai số lại, được $7$. Người thứ hai nhìn số lớn nhất và nói $4$. Người thứ ba vẽ mũi tên ra, nhờ Pythagoras tính hộ, được $\sqrt{3^2+4^2}=5$. Trong các tập khác, nói đến cỡ của một vector thường là nói độ dài này. Ở đây độ dài chỉ là một trong ba cây thước.

| Cây thước | Đo $(x;y)$ thế nào | Ký hiệu | Cỡ của $(3;4)$ | Của tờ nào |
|---|---|---|---:|---|
| Tổng | $\lvert x\rvert+\lvert y\rvert$ | $\lVert\mathbf x\rVert_1$ | 7 | tờ thứ nhất |
| Độ dài | $\sqrt{x^2+y^2}$ | $\lVert\mathbf x\rVert_2$ | 5 | tờ thứ ba |
| Số lớn nhất | số lớn hơn trong $\lvert x\rvert$, $\lvert y\rvert$ | $\lVert\mathbf x\rVert_\infty$ | 4 | tờ thứ hai |

Hai vạch đứng quanh một số có nghĩa là bỏ dấu trừ đi, nên $-3$ và $3$ lớn bằng nhau. Hai cặp vạch kép đọc là "cỡ của", còn ký hiệu nhỏ bên cạnh cho biết đang dùng cây thước nào.

Không phải cách đo nào cũng được gọi là thước. Giáo sư Abel đòi ba nết tốt. Chỉ riêng cú đẩy chẳng đẩy gì mới có cỡ $0$, mọi cú khác đều có cỡ lớn hơn $0$. Cú đẩy mạnh gấp ba, dù cùng chiều hay ngược chiều, thì cỡ cũng gấp ba. Và hai cú đẩy gộp lại có cỡ không vượt quá tổng hai cỡ. Cách đo nào có đủ ba nết ấy thì gọi là một **chuẩn**. Cả ba cây thước đều đủ.

Rồi mỗi người lấy phấn vẽ xuống sàn tất cả những cú đẩy mà thước của mình cho là cỡ $1$. Theo độ dài, đó là một đường tròn. Theo tổng, đó là một hình thoi: có $(1;0)$, có $(\frac12;\frac12)$, có $(0;1)$, nối với nhau bằng những đoạn thẳng. Theo số lớn nhất, đó là một hình vuông, và ngay cả góc $(1;1)$ cũng chỉ có cỡ $1$.

![Hình 2. Mọi cú đẩy cỡ 1 theo từng cây thước. Hình thoi nằm trong đường tròn, đường tròn nằm trong hình vuông.](figs/02-vi.svg)

## Oliver đặt cược vào số năm

Oliver nhìn bốn con số và thấy ngay đoạn kết. Số lớn nhất trên tấm biển là $5$, vậy một cú đẩy cỡ $1$ quay về với cỡ $5$ là cùng, đo bằng thước nào cũng thế. Cậu sẵn sàng cược cả cái mũ.

Alice thử một cú đẩy dùng cả hai mặt số, mỗi bên một ít, và đo bằng độ dài, cây thước mà Oliver tin nhất. Cú đẩy $(0{,}6;\ 0{,}8)$ dài $1$, vì $0{,}36+0{,}64=1$. Câu trả lời là $(1{,}8;\ 6{,}4)$, dài $\sqrt{44{,}2}$, khoảng $6{,}65$. Cái mũ đổi chủ.

Số lớn nhất trên tấm biển chỉ cho biết một mặt số tác động đến một mặt số mạnh nhất là bao nhiêu. Nhưng câu trả lời gom từ mọi mặt số cùng một lúc, và ở đây số $4$ với số $5$ tiếp sức cho nhau. Vì thế phải đi tìm **cú đẩy tệ nhất**: trong tất cả các cú đẩy cỡ $1$, đó là cú có câu trả lời lớn nhất. Cỡ của câu trả lời ấy gọi là **chuẩn toán tử** của tấm biển:

$$\lVert A\rVert=\text{giá trị lớn nhất của }\lVert A\mathbf x\rVert\text{ khi }\lVert\mathbf x\rVert=1$$

Mỗi cây thước có cú đẩy tệ nhất riêng.

## Cú đẩy tệ nhất của từng cây thước

**Tổng.** Một cú đẩy trên hình thoi được pha từ $(1;0)$ và $(0;1)$, có thể kèm dấu trừ, và hai phần pha cộng lại bằng $1$. Vậy câu trả lời cũng pha từ hai cột theo đúng hai phần ấy. Hai cột có tổng là $7$ và $5$, mà pha số bảy với số năm thì không bao giờ được quá bảy. Cú đẩy tệ nhất là $(1;0)$, dồn hết sức vào cột thứ nhất. Đó là số $7$ của tờ thứ nhất: tổng cột lớn nhất.

**Số lớn nhất.** Trên hình vuông, cả hai mặt số đều được đẩy hết sức là $1$. Số thứ nhất của câu trả lời, $3x$, lớn nhất là $3$. Số thứ hai, $4x+5y$, lớn nhất là $4+5=9$, và cú đẩy $(1;1)$ đạt được số ấy. Đó là số $9$ của tờ thứ hai: tổng hàng lớn nhất. Nếu hàng có dấu trừ, chẳng hạn $2$, $-3$, ta đẩy mặt số thứ hai theo chiều ngược lại thì hai phần lại tiếp sức cho nhau: $(1;-1)$ cho $2+3=5$.

**Độ dài.** Ở đây không có góc nào để tìm tới, vì đường tròn chỗ nào cũng tròn như chỗ nào. Hãy lấy bình phương độ dài của câu trả lời:

$$(3x)^2+(4x+5y)^2=25x^2+40xy+25y^2$$

Trên đường tròn thì $x^2+y^2=1$, nên biểu thức này bằng $25+40xy$, chỉ còn phải làm cho $xy$ thật lớn. Mà $(x-y)^2$ không bao giờ âm, tức là $2xy\le x^2+y^2=1$. Vậy bình phương lớn nhất là $25+20=45$, đạt được khi $x=y$, với cú đẩy có cả hai số bằng $\frac1{\sqrt2}\approx0{,}71$. Câu trả lời to nhất dài

$$\sqrt{45}=3\sqrt5\approx6{,}71$$

và tờ thông báo thứ ba cũng đúng, đúng đến hàng phần trăm.

![Hình 3. Độ dài của câu trả lời khi cú đẩy đi một vòng quanh đường tròn. Hướng 45° và hướng ngược lại 225° chạm trần 6,71.](figs/03-vi.svg)

![Hình 4. Hình nhỏ ở giữa gồm các cú đẩy cỡ 1, hình xanh lớn gồm các câu trả lời. Mũi tên màu cam là câu trả lời lớn nhất theo mỗi cây thước.](figs/04-vi.svg)

| Cây thước | Cú đẩy tệ nhất | Câu trả lời | Cỡ của câu trả lời |
|---|---|---|---:|
| Tổng | $(1;0)$ | $(3;4)$ | 7 |
| Độ dài | khoảng $(0{,}71;\ 0{,}71)$ | khoảng $(2{,}12;\ 6{,}36)$ | khoảng 6,71 |
| Số lớn nhất | $(1;1)$ | $(3;9)$ | 9 |

Hóa ra ba người chưa hề cãi nhau về cỗ máy. Họ đẩy những cú khác nhau rồi đặt những cây thước khác nhau lên câu trả lời. Bà Dunmirra mở một mắt, lấy bút chì, viết dưới mỗi tờ thông báo tên cây thước đã dùng.

Hai công thức đầu đúng cho mọi tấm biển, bao nhiêu mặt số cũng được, với cùng lý do như trên. Công thức thứ ba có cái tên dài hơn. Bình phương độ dài của $A\mathbf x$ là $\mathbf x^{\mathsf T}A^{\mathsf T}A\,\mathbf x$, và giá trị lớn nhất của số này trên đường tròn là trị riêng lớn nhất của ma trận đối xứng $A^{\mathsf T}A$. Truyện 13.5 sẽ chỉ ra vì sao. Ở đây ma trận ấy có hai hàng $25$, $20$ và $20$, $25$, và có hai trị riêng $45$ và $5$. Căn bậc hai của trị riêng lớn nhất là giá trị kỳ dị lớn nhất $\sigma_1$ của tấm biển. Ở phần giữa của Hình 4, các câu trả lời lấp đầy một hình elip, và $\sigma_1$ là bán trục dài nhất của nó.

![Hình 5. Đọc hai cỡ đầu tiên ngay trên tấm biển: cộng dọc theo cột, hoặc cộng ngang theo hàng, bỏ hết dấu trừ, rồi lấy tổng lớn nhất.](figs/05-vi.svg)

## Biết cú đẩy tệ nhất để làm gì

Biết điều tệ nhất thì được gì? Được một lời hứa cho mọi điều còn lại. Trừ cú đẩy chẳng đẩy gì, có câu trả lời cỡ $0$, cú đẩy nào cũng là một cú đẩy cỡ $1$ được kéo dài ra hay thu ngắn lại. Mà đẩy mạnh gấp ba thì tấm biển trả lời to gấp ba. Vậy khi đã chọn thước, với mọi cú đẩy ta có

$$\lVert A\mathbf x\rVert\le\lVert A\rVert\,\lVert\mathbf x\rVert$$

Đo bằng số lớn nhất, cú đẩy $(2;-1)$ có cỡ $2$, nên chẳng cần thử cũng biết câu trả lời có cỡ không quá $9\cdot2=18$. Thật ra câu trả lời là $(6;3)$, cỡ $6$. Vậy cái trần có thể cách xa sự thật, nhưng không bao giờ thấp hơn sự thật.

Hai tấm biển nối nhau cũng có trần. Trong tích $AB$, tấm $B$ tác động trước và làm cú đẩy lớn lên nhiều nhất $\lVert B\rVert$ lần. Sau đó tấm $A$ làm phần vừa ra lớn lên nhiều nhất $\lVert A\rVert$ lần. Vậy

$$\lVert AB\rVert\le\lVert A\rVert\,\lVert B\rVert$$

Cho cú đẩy đi qua tấm biển của ta hai lượt, đo bằng tổng, thì trần là $7\cdot7=49$. Tấm biển của cả hai nhịp có hai hàng $9$, $0$ và $32$, $25$, tổng cột lớn nhất là $41$. Cú đẩy tệ nhất của nhịp đầu cho câu trả lời $(3;4)$, mà $(3;4)$ không phải là cú đẩy tệ nhất cho nhịp sau. Vì thế dưới trần vẫn còn khoảng trống.

Người kỹ sư đọc con số này như sau: một cái rung nhẹ ở lối vào thì đến lối ra, trong trường hợp xấu nhất, lớn bằng chừng nào. Nếu mỗi mặt số có thể sai $0{,}01$ thì sau tấm biển này sai nhiều nhất $0{,}09$.

## Một cỡ không thuộc cây thước nào

Cũng có thể đo tấm biển mà không cần đẩy. Bình phương mọi con số, cộng lại rồi lấy căn, coi cả tấm biển như một mũi tên dài. Ta được $\sqrt{9+0+16+25}=\sqrt{50}\approx7{,}07$. Số này gọi là **chuẩn Frobenius**, tính rất nhanh và có đủ ba nết tốt.

Nhưng sau lưng con số ấy chẳng có cây thước nào cho cú đẩy, và có một cách để nhận ra. Tấm biển chẳng làm gì cả, với hai hàng $1$, $0$ và $0$, $1$, trả lại nguyên vẹn mọi cú đẩy. Vậy câu trả lời lớn nhất cho một cú đẩy cỡ $1$ phải là $1$, dù đo bằng thước nào. Chuẩn Frobenius lại nói $\sqrt2$.

Với độ dài thì đây là một cái trần an toàn. Mỗi số của câu trả lời là tích vô hướng của một hàng với cú đẩy. Khi cú đẩy dài $1$, tích ấy không vượt quá độ dài của hàng. Vậy bình phương độ dài của câu trả lời nhiều nhất là $9+41=50$, tức là tổng bình phương của mọi số trên tấm biển. Dùng lý lẽ ấy cho từng cột của một tấm biển thứ hai, ta thấy chuẩn Frobenius cũng giữ đúng quy tắc cho hai tấm biển nối nhau.

Còn số lớn nhất trên tấm biển, con số Oliver đã đem mũ ra cược? Cách đo ấy cũng đủ ba nết. Đến khi hai tấm biển nối nhau thì hỏng: tấm biển gồm bốn số $1$ có số lớn nhất là $1$, dùng hai lượt lại ra số $2$, lớn hơn $1\cdot1$.

## Ba cây thước có bao giờ trái nhau?

Chúng cho những con số khác nhau. Nhưng hãy nhìn lại Hình 2: hình thoi nằm trong đường tròn, đường tròn nằm trong hình vuông, và một hình thoi to gấp đôi thì chứa trọn hình vuông. Vậy khi bỏ hết dấu trừ, tổng của hai số ít nhất bằng số lớn nhất, và nhiều nhất bằng hai lần số lớn nhất. Có $n$ mặt số thì nhiều nhất là $n$ lần.

$$\lVert\mathbf x\rVert_\infty\le\lVert\mathbf x\rVert_2\le\lVert\mathbf x\rVert_1\le n\,\lVert\mathbf x\rVert_\infty$$

Thế nên nếu một dãy cú đẩy tắt dần theo một cây thước thì cũng tắt dần theo cả ba, nghĩa là từng con số một đều tiến về $0$. Với hai chuẩn bất kỳ cũng vậy, miễn là chỉ có hữu hạn mặt số. Điều này ta tạm tin. Chứng minh cần một chút giải tích và nằm trong Math 3.0, bộ giáo trình làm nền cho các truyện này, ở mục 1.3 của tập về giải tích nhiều biến. Khi có vô hạn mặt số thì ba cây thước không còn đồng ý với nhau nữa. Cú đẩy đặt $n$ mặt số ở mức $\frac1n$ luôn có tổng bằng $1$, vậy mà số lớn nhất của nó cứ tụt dần về $0$.

Vậy cứ chọn cây thước nào làm cho việc tính dễ nhất, nhưng phải ghi tên cây thước bên cạnh con số. Cả ba tờ thông báo đều quên việc ấy.

## Con đường đã đi

![Hình 6. Từ cây thước đo cú đẩy đến cỡ của tấm biển.](figs/06-vi.svg)

::: {.verse}
**Ba tờ thông báo**

| Người đầu cộng hết, ghi ngay:
|     "Ồn không quá bảy, phòng này đã đo."
| Người hai tìm số thật to,
|     Dán ngay số chín, dặn dò người ta.
| Người ba đo độ dài ra
|     Được hơn sáu rưỡi, thế là cãi nhau.
|
| Ba con số ấy, trước sau,
|     Số nào cũng đúng, vì đâu cãi hoài?
| Chẳng ai hỏi thước của ai,
|     Giấu tên cây thước, cãi dài bao năm.
:::

Trước khi mọi người rời cửa, bà Dunmirra đẩy tấm biển thêm một cái rồi nhắm mắt lại. Căn phòng này dội tiếng. Câu trả lời bay đến bức tường cuối phòng, bật về, và lại đi vào tấm biển như một cú đẩy mới. Alice nhìn số $7$, số $9$ và số $6{,}71$. Con số nào cũng bảo rằng cú đẩy có thể lớn lên. Vậy nhịp nào cú đẩy cũng lớn lên sao?

## Bí mật toán học

> **Chuẩn.** Quy tắc $\lVert\cdot\rVert$ trên $\mathbb R^n$ hoặc $\mathbb C^n$ là một chuẩn nếu $\lVert\mathbf x\rVert>0$ khi $\mathbf x\ne\mathbf 0$, nếu $\lVert c\mathbf x\rVert=\lvert c\rvert\,\lVert\mathbf x\rVert$, và nếu $\lVert\mathbf x+\mathbf y\rVert\le\lVert\mathbf x\rVert+\lVert\mathbf y\rVert$.
>
> **Chuẩn toán tử.** $\lVert A\rVert=\max\limits_{\lVert\mathbf x\rVert=1}\lVert A\mathbf x\rVert$. Khi đó $\lVert A\mathbf x\rVert\le\lVert A\rVert\lVert\mathbf x\rVert$, $\ \lVert AB\rVert\le\lVert A\rVert\lVert B\rVert$ và $\lVert I\rVert=1$.
>
> **Ba công thức.**
> $$\begin{gathered}\lVert A\rVert_1=\max_j\sum_i\lvert a_{ij}\rvert,\qquad\lVert A\rVert_\infty=\max_i\sum_j\lvert a_{ij}\rvert\\ \lVert A\rVert_2=\sigma_1=\sqrt{\lambda_{\max}(A^{\mathsf H}A)}\end{gathered}$$
>
> **Frobenius.** $\lVert A\rVert_F=\sqrt{\sum_{i,j}\lvert a_{ij}\rvert^2}$, và $\lVert A\rVert_2\le\lVert A\rVert_F$.

Cách đọc các ký hiệu: $a_{ij}$ là số ở hàng $i$, cột $j$. Ký hiệu $\max_j\sum_i$ nghĩa là "cộng từng cột rồi lấy tổng lớn nhất", còn $\max_i\sum_j$ nghĩa là làm như thế với các hàng. Ký hiệu $\lambda_{\max}$ là trị riêng lớn nhất. $A^{\mathsf H}$ là tấm biển lật nghiêng, hàng thành cột, và mỗi số phức được thay bằng số phức liên hợp. Với số thực thì đó là ma trận chuyển vị $A^{\mathsf T}$.

Giá trị lớn nhất trong định nghĩa luôn đạt được. Khi số chiều hữu hạn, các cú đẩy cỡ $1$ tạo thành một tập đóng và bị chặn, mà một hàm liên tục trên tập như thế thì có giá trị lớn nhất. Đó là một định lý của giải tích, và ta mượn nguyên từ đấy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chuẩn | Hình thoi, đường tròn, hình vuông | Cho biết cú đẩy lớn cỡ nào |
| Chuẩn toán tử | Cú đẩy tệ nhất và câu trả lời | Cái trần cho mọi cú đẩy |
| Tổng cột, tổng hàng | Mũi tên dọc, mũi tên ngang | Tìm cái trần chỉ bằng phép cộng |
| Hai tấm biển nối nhau | Hai cái trần nhân với nhau | Theo dõi một sai số qua nhiều nhịp |
| Chuẩn Frobenius | Tấm biển như một mũi tên dài | Đo nhanh, nhưng không phải câu trả lời lớn nhất |
| Các chuẩn chỉ hơn kém nhau một số lần | Hình vuông nằm trong hình thoi to | Được chọn cây thước dễ nhất |

## Thử nghĩ xem

1. Một tấm biển có hai hàng $1$, $-2$ và $0$, $4$. Đo bằng tổng thì tấm biển có cỡ bao nhiêu, đo bằng số lớn nhất thì bao nhiêu? Hãy nêu một cú đẩy tệ nhất khi đo bằng số lớn nhất.
2. Đo bằng độ dài, cú đẩy dài $1$ nào nhận được câu trả lời nhỏ nhất từ tấm biển trong truyện? Câu trả lời ấy dài bao nhiêu?
3. Oliver nghĩ ra một cách đo: cỡ của cú đẩy là cỡ của riêng số thứ nhất. Cách đo này thiếu nết nào?

::: {.answers}
**Lời giải.** 1. Hai cột có tổng $1$ và $2+4=6$, nên đo bằng tổng được $6$. Hai hàng có tổng $1+2=3$ và $4$, nên đo bằng số lớn nhất được $4$. Cú đẩy cỡ $1$ nào đẩy hết sức vào mặt số thứ hai cũng là cú tệ nhất, chẳng hạn $(0;1)$ cho $(-2;4)$. 2. Bình phương là $25+40xy$, nên $xy$ phải nhỏ nhất, tức là $-\frac12$, khi $y=-x$. Lúc ấy bình phương là $25-20=5$, và độ dài là $\sqrt5\approx2{,}24$. 3. Thiếu nết thứ nhất. Cú đẩy $(0;1)$ rõ là có đẩy, vậy mà cách đo này cho cỡ $0$.
:::

## Ghi chú lịch sử

**Một lý thuyết từ quán cà phê.** Không gian định chuẩn, tức là không gian vector có một chuẩn, là nhân vật chính của cuốn "Théorie des opérations linéaires" do Stefan Banach viết, in năm 1932. Một không gian như thế mà không có lỗ hổng, tức là đầy đủ, ngày nay mang tên ông. Banach thích làm việc trong các quán cà phê ở Lwów, vì tiếng ồn và âm nhạc không làm ông rối trí. Stanisław Ulam nhớ lại những buổi ngồi ở quán Scotland: họ bàn những bài toán vừa có người nêu ra, và nhiều khi mấy tiếng sau vẫn chưa thấy lời giải. Hôm sau Banach thường hiện ra với vài tờ giấy nhỏ, trên đó là dàn ý của một chứng minh.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Stefan Banach", MacTutor History of Mathematics, Đại học St Andrews.*
