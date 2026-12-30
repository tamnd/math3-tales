---
title: Hai căn phòng bí mật của ma trận
form: 2
quote: "Cứ thong thả, tôi chờ được. Họ mới bảo không làm được có ba lần thôi mà."
by: "Vị khách ngồi ghế xếp bên cỗ máy cũ"
---

Cỗ máy trong nhà kho của ông Edmund có ba khe ở mặt trước và hai cửa ra ở mặt sau, và cậu bé Oliver muốn biết con số thứ ba đã đi đâu mất.

Cậu bỏ vào $3$, $2$ và $0$, máy trả ra $3$ và $2$. Cậu cúi nhìn gầm máy. Cậu xin phép rồi nhìn cả vào túi áo ông Edmund. Sau đó cậu bỏ vào $2$, $1$ và $1$, và máy lại trả ra $3$ và $2$. Lần này không chỉ mất một con số nữa. Hai thứ khác nhau đã đi vào, mà ai đứng ở mặt sau thì không tài nào biết là thứ nào.

Ông Edmund lấy tay áo chùi tấm biển đồng cho đến khi đọc được quy tắc. Cửa ra thứ nhất cho số thứ nhất cộng số thứ ba, cửa ra thứ hai cho số thứ hai cộng số thứ ba.

$$A=\begin{pmatrix}1&0&1\\0&1&1\end{pmatrix},\qquad A\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}x+z\\y+z\end{pmatrix}$$

Vậy là không ai lấy trộm con số thứ ba. Nó được cộng vào hai số kia, và ở trong đó thì khó nhận ra. Nhưng cô bé Alice vẫn còn hai câu hỏi từ hôm gặp bác thợ xây. Cỗ máy này xây được những gì? Và máy đánh mất những gì?

![Hình 1. Đầu vào khác nhau, đầu ra như nhau.](figs/01-vi.svg)

## Máy xây được gì

Hãy bỏ $1$ vào khe thứ nhất và để trống hai khe kia. Máy trả ra $(1;0)$, đúng bằng cột thứ nhất của $A$. Cũng vậy, khe thứ hai cho cột thứ hai $(0;1)$, khe thứ ba cho cột $(1;1)$. Để đỡ tốn giấy, ta viết các cột nằm ngang. Nếu dùng cả ba khe thì các kết quả được cộng lại. Ta viết chữ đậm $\mathbf x$ cho cả đầu vào $(x;y;z)$, và thế là

$$A\mathbf x=x\,(1;0)+y\,(0;1)+z\,(1;1)$$

Thế thì các cột chính là gạch, còn mỗi khe cho biết đặt bao nhiêu viên loại ấy. Tất cả những gì cỗ máy có thể xây là không gian sinh bởi các cột. Tập hợp này là căn phòng thứ nhất của máy, gọi là **không gian cột** của $A$, viết là $C(A)$. Đó là một không gian con, vì không gian sinh nào cũng vậy. Với cỗ máy trong nhà kho, đó là cả mặt phẳng, vì muốn có $(p;q)$ thì chỉ việc bỏ vào $(p;q;0)$.

Bên cạnh là một cỗ máy cũ hơn. Ông nội của ông Edmund mua máy này vì nửa sau được giảm giá. Giảm là phải, vì nửa sau chỉ lặp lại nửa trước.

$$B=\begin{pmatrix}1&2\\2&4\end{pmatrix}$$

Cột thứ hai gấp đôi cột thứ nhất. Hai viên gạch nằm dọc theo cùng một con đường thì chỉ xây được chính con đường ấy, nên $C(B)$ là đường thẳng đi qua $(0;0)$ và $(1;2)$. Số ở cửa ra thứ hai lúc nào cũng gấp đôi số ở cửa ra thứ nhất. Ông Edmund có một quyển sổ đặt hàng cho cả hai máy.

| Đơn hàng | Bỏ vào máy $A$ | Bỏ vào máy cũ $B$ |
|---|---|---|
| $(3;6)$ | $(3;6;0)$ | $(3;0)$ |
| $(3;5)$ | $(3;5;0)$ | không làm được |
| $(0;0)$ | $(0;0;0)$ | $(0;0)$ |

Vị khách đặt $(3;5)$ ở máy cũ nói rằng mình chờ được. Ông mang theo ghế xếp, ngồi chờ rất lịch sự. Nhưng phương trình $B\mathbf x=(3;5)$ không phải là chưa ai tìm ra nghiệm. Phương trình ấy vô nghiệm, vì $5$ không gấp đôi $3$. Phương trình $A\mathbf x=\mathbf b$ có nghiệm nếu $\mathbf b$ nằm trong $C(A)$, còn không thì vô nghiệm. Không gian cột, căn phòng thứ nhất, dùng vào việc ấy. Nhìn vào đó, chưa cần ngồi xuống đã biết chờ có ích gì không.

![Hình 2. Bên trái: ba cột của máy A đi được khắp mặt phẳng. Bên phải: máy cũ B chỉ xây được một đường thẳng, và đơn hàng (3; 5) nằm ngoài đường ấy.](figs/02-vi.svg)

## Máy đánh mất gì

Trong lúc đó Oliver bỏ vào $-1$, $-1$ và $1$, và máy trả ra $0$ với $0$. Cậu bảo rằng cậu có làm gì đâu, và cỗ máy cũng xác nhận như thế.

Còn đầu vào nào bỏ vào cũng mất tăm như thế? Cần có $x+z=0$ và $y+z=0$, nghĩa là $x=-z$ và $y=-z$. Đó là các vector $t(-1;-1;1)$, với $t$ là số bất kỳ. Tất cả những đầu vào cho ra $\mathbf 0$ hợp thành căn phòng thứ hai, gọi là **không gian nghiệm** của $A$, viết là $N(A)$, theo tên tiếng Anh *null space*. Gọi thế vì đó là mọi nghiệm của phương trình $A\mathbf x=\mathbf 0$. Vế phải phải là $\mathbf 0$, chứ nghiệm của các đơn hàng khác thì không ở phòng này.

Đây cũng là một vương quốc, và ba cổng đều qua được nhanh chóng. Bỏ vào $\mathbf 0$ thì ra $\mathbf 0$. Về tổng thì nhìn lại tấm biển đồng. Khi bỏ vào tổng của $(x;y;z)$ và $(x';y';z')$, cửa ra thứ nhất cho $(x+x')+(z+z')$, cũng chính là $(x+z)+(x'+z')$, và cửa ra thứ hai cũng vậy. Thế nên $A(\mathbf u+\mathbf v)=A\mathbf u+A\mathbf v$, và hai phần cùng cho ra $\mathbf 0$ thì tổng cũng cho ra $\mathbf 0$. Tương tự, $A(c\mathbf u)=c\,A\mathbf u$, mà $c$ lần $\mathbf 0$ vẫn là $\mathbf 0$.

Thoạt trông thì đây là phòng chứa đồ bỏ đi. Nhưng hãy nhìn lại hai đầu vào ban sáng. Hiệu của chúng là $(3;2;0)-(2;1;1)=(1;1;-1)$, một vector của không gian nghiệm. Đó không phải là chuyện tình cờ. Vì $A(\mathbf u-\mathbf v)=A\mathbf u-A\mathbf v$, hai đầu ra giống nhau khi và chỉ khi hiệu này bằng $\mathbf 0$. Vậy cỗ máy lẫn hai đầu vào với nhau khi hiệu của chúng nằm trong $N(A)$, và chỉ khi ấy.

| $t$ | $(3;2;0)+t(-1;-1;1)$ | Máy trả ra |
|---:|---|---|
| $-1$ | $(4;3;-1)$ | $(3;2)$ |
| $0$ | $(3;2;0)$ | $(3;2)$ |
| $1$ | $(2;1;1)$ | $(3;2)$ |
| $2$ | $(1;0;2)$ | $(3;2)$ |

Oliver hỏi một mà được trả lời mười. Nếu biết *một* đầu vào cho đơn hàng và biết không gian nghiệm thì ta biết *mọi* đầu vào cho đơn hàng ấy. Chỉ việc lấy đầu vào đang có, cộng lần lượt với từng vector của không gian nghiệm. Không cái nào sai, vì phần cộng thêm chỉ cho ra $\mathbf 0$. Cũng chẳng sót cái nào, vì đầu vào nào khác cũng chỉ hơn kém đầu vào của ta một phần như thế.

![Hình 3. Bốn đầu vào trong bảng và một đầu ra. Từ đầu vào này sang đầu vào kế tiếp là một bước (−1; −1; 1).](figs/03-vi.svg)

::: {.verse}
**Kệ đồ thất lạc**

| Gửi vào ba, hai, không,
| Máy trả ba với hai.
| Gửi thêm hai, một, một,
| Vẫn ba, hai, chẳng sai.
|
| Máy như một người quen
| Gặp ta giữa phố đông:
| Mặt thì còn nhớ rõ,
| Hỏi tên, đành bảo không.
:::

Với cỗ máy cũ thì vẽ được chuyện này trên mặt giấy phẳng. Máy cho ra $\mathbf 0$ khi $x+2y=0$, tức là trên đường thẳng gồm mọi $t(2;-1)$. Còn đơn hàng $(3;6)$ thì làm được bằng $(3;0)$, bằng $(1;1)$, bằng $(-1;2)$, và bằng mọi điểm của đường thẳng $x+2y=3$. Đường thứ hai này chính là đường thứ nhất bị vector $(1;1)$ đẩy sang bên. Đường đã đẩy đi không qua gốc nên không phải là không gian con, mà là một không gian con đã dời chỗ.

![Hình 4. Các đầu vào của máy cũ B. Trên đường thẳng qua 0, điểm nào cũng cho (0; 0). Trên đường đã dời chỗ, điểm nào cũng cho (3; 6).](figs/04-vi.svg)

Còn cỗ máy không đánh mất gì thì sao? Không gian nghiệm nào cũng có $\mathbf 0$, vì bỏ $\mathbf 0$ vào thì ra $\mathbf 0$. Nếu trong đó chỉ có mỗi $\mathbf 0$ thì máy chẳng lẫn đầu vào nào với đầu vào nào, và mỗi đơn hàng làm được chỉ có đúng một cách làm.

## Hai căn phòng ở hai ngôi nhà

Có lẽ bạn nghĩ hai căn phòng ấy nằm cạnh nhau. Nhưng $N(A)$ gồm các đầu vào, ở đây mỗi đầu vào có ba số, còn $C(A)$ gồm các đầu ra, mỗi đầu ra có hai số. Với cỗ máy này, hai phòng ở hai thế giới khác nhau. Chỉ máy vuông như $B$, có bao nhiêu khe vào thì bấy nhiêu cửa ra, mới có hai phòng trong cùng một thế giới, mà ngay ở đó hai phòng cũng chưa chắc trùng nhau. Cháu của ông Edmund đóng một cỗ máy cao, hai khe vào, ba cửa ra. Máy cho ra $x$, $x+y$ và $y$. Máy này không đánh mất gì, vì nếu ở cửa ra $x$ và $y$ đều bằng $0$ thì ở khe vào cũng đã bằng $0$. Nhưng máy không xây được mọi thứ, vì số ở giữa lúc nào cũng là tổng hai số kia. Đơn hàng $(1;0;1)$ thì chờ mãi cũng không có, vì $0$ không bằng $1+1$.

| Cỗ máy | Xây được | Đánh mất |
|---|---|---|
| $A$, ba khe vào và hai cửa ra | cả mặt phẳng | đường thẳng gồm mọi $t(-1;-1;1)$ |
| $B$, máy cũ | đường thẳng gồm mọi $t(1;2)$ | đường thẳng gồm mọi $t(2;-1)$ |
| gạch của bác William, $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ | cả mặt phẳng | chỉ $(0;0)$ |
| máy cao, $\begin{pmatrix}1&0\\1&1\\0&1\end{pmatrix}$ | một mặt phẳng trong không gian | chỉ $(0;0)$ |

![Hình 5. Máy cao chỉ xây được những điểm của mặt phẳng này. Đơn hàng (1; 0; 1) lơ lửng cách mặt phẳng hai bước về phía trên, còn điểm của mặt phẳng ở ngay bên dưới là (1; 0; −1).](figs/05-vi.svg)

## Con mèo ngồi trên con gà chỉ gió

Máy ảnh cũng là một cỗ máy như thế, miễn là đặt thật xa, để vật ở gần không to hơn vật ở xa. Đặt một chiếc nhìn thẳng từ trên cao xuống sân. Một điểm cách gốc $x$ bước về phía đông, $y$ bước về phía bắc và $z$ bước lên cao thì trong ảnh nằm ở $(x;y)$. Không gian nghiệm của máy này là đường thẳng gồm mọi $(0;0;z)$. Trong tấm ảnh ông Edmund chụp từ trên cao, con mèo và con gà chỉ gió ở cùng một chỗ, nên Oliver tin là mèo cưỡi gà. Thật ra lúc ấy con mèo ngồi dưới chân cột, thấp hơn chín bước. Hai điểm chênh nhau $(0;0;9)$ cho cùng một hình.

Ống kính tốt hơn cũng không giúp được gì, vì độ cao có vào ảnh bao giờ đâu. Muốn tìm lại, phải nhờ một máy ảnh thứ hai có không gian nghiệm khác. Chiếc đặt ở phía trước sân cho $(x;z)$ và chỉ đánh mất các vector $(0;y;0)$. Thứ gì *cả hai* máy cùng đánh mất thì phải nằm trong cả hai không gian nghiệm, mà ở đó chỉ còn $(0;0;0)$. Dùng cả hai thì không mất gì nữa, và tìm ra chỗ con mèo ngồi. Bệnh viện thì gặp bài khó hơn, vì phải biết bên trong cả một cơ thể chứ không phải chỗ ngồi của một con mèo. Thế nên người ta chụp từ rất nhiều phía. Nhưng ý thì vẫn vậy: tấm này đánh mất gì, đã có tấm khác tìm lại.

![Hình 6. Cùng một cái sân, nhìn từ trên xuống và nhìn từ phía trước. Máy này đánh mất gì thì máy kia thấy. (Ở cả hai hình, mèo và gà đều được vẽ nghiêng, kẻo chẳng ai nhận ra.)](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ một con số thất lạc đến hai căn phòng.](figs/07-vi.svg)

Vậy con số thứ ba chẳng đi đâu cả. Con số ấy đã vào trong cả hai số kia, và thứ bị mất chỉ là chuyện trong đó có bao nhiêu phần của nó. Oliver viết một tấm nhãn dán lên kệ đồ thất lạc: *một đường thẳng, hướng $(-1;-1;1)$, ai nói được $t$ bằng mấy thì đến nhận.*

Alice vẫn nghĩ về hai chiếc máy ảnh. Đây là lần đầu tiên họ đặt hai không gian con cạnh nhau, và hai không gian ấy chỉ chung nhau mỗi vector-không. Nếu hai vương quốc muốn nhập làm một thì sao?

## Bí mật toán học

> **Định nghĩa.** Cho $A$ là ma trận số thực có $m$ hàng và $n$ cột. **Không gian cột** $C(A)$ là không gian sinh bởi các cột của $A$, cũng là tập hợp mọi $A\mathbf x$ với $\mathbf x\in\mathbb R^n$. **Không gian nghiệm** $N(A)$ là tập hợp mọi $\mathbf x\in\mathbb R^n$ thỏa mãn $A\mathbf x=\mathbf 0$.
>
> **Định lý.** $C(A)$ là không gian con của $\mathbb R^m$, và $N(A)$ là không gian con của $\mathbb R^n$.
>
> **Định lý.** Phương trình $A\mathbf x=\mathbf b$ có nghiệm khi và chỉ khi $\mathbf b\in C(A)$. Nếu $\mathbf p$ là một nghiệm thì tất cả các nghiệm là các vector $\mathbf p+\mathbf n$ với $\mathbf n\in N(A)$. Nghiệm $\mathbf p$ là duy nhất khi và chỉ khi $N(A)=\{\mathbf 0\}$.

Cách đọc ký hiệu: $\in$ nghĩa là "thuộc". Số $n$ đếm số khe vào, số $m$ đếm số cửa ra, còn chữ $\mathbf n$ in đậm là một vector của không gian nghiệm.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Không gian cột | Mọi thứ có thể ra ở mặt sau | Biết đơn hàng nào làm được |
| $A\mathbf x$ trộn các cột | Mỗi khe là một loại gạch | Nhìn ma trận mà thấy đầu ra |
| Không gian nghiệm | Bỏ vào ba số, chỉ ra toàn số $0$ | Biết cỗ máy lẫn những gì với nhau |
| Mọi nghiệm | Một đầu vào, rồi từng bước $(-1;-1;1)$ | Biết một đáp số thì tìm ra tất cả |
| Chỉ mất vector $\mathbf 0$ | Hai viên gạch của bác William | Chắc chắn chỉ có một đáp số |
| Hai máy ảnh | Con mèo, cái cột và con gà chỉ gió | Tìm lại phần đã mất bằng cách nhìn từ phía khác |

## Thử nghĩ xem

1. Khe thứ ba của máy $A$ bị kẹt ở số $4$. Phải bỏ gì vào hai khe kia để máy trả ra $(5;1)$?
2. Có ma trận nào mà không gian nghiệm là tập rỗng không?
3. Ông Edmund sửa máy cũ $B$. Ông lấy hàng thứ hai trừ đi hai lần hàng thứ nhất, và ma trận trở thành $\begin{pmatrix}1&2\\0&0\end{pmatrix}$. Căn phòng nào đã thay đổi?

::: {.answers}
**Lời giải.** 1. $x+4=5$ và $y+4=1$, nên $x=1$ và $y=-3$. Đó là nghiệm $(5;1;0)$ cộng với $4$ lần $(-1;-1;1)$. 2. Không. Với ma trận nào cũng có $A\mathbf 0=\mathbf 0$, nên $\mathbf 0$ luôn nằm trong đó. "Không đánh mất gì" nghĩa là ngoài $\mathbf 0$ ra không còn gì khác. 3. Không gian cột đã thay đổi. Trước đây là đường thẳng gồm mọi $t(1;2)$, bây giờ là đường thẳng gồm mọi $t(1;0)$. Không gian nghiệm vẫn thế, vì cả hai ma trận cùng đòi $x+2y=0$. Vậy có thể dùng phép biến đổi hàng để tìm $N(A)$, nhưng không thể nhìn kết quả ấy mà đọc ra $C(A)$.
:::

## Ghi chú lịch sử

**Hồi âm từ vùng tuyết.** Năm 1955, nhà vật lý của bệnh viện Groote Schuur ở Cape Town thôi việc, và Allan Cormack, giảng viên ở trường đại học, được mời trông coi các chất đồng vị ở đó mỗi tuần một ngày rưỡi. Ông làm việc ấy trong nửa đầu năm 1956. Khi xem người ta lập kế hoạch chiếu tia cho người bệnh, ông tự hỏi có thể biết bên trong cơ thể có gì chỉ nhờ đo từ bên ngoài hay không, nếu với mỗi đường thẳng ta biết tia bị yếu đi bao nhiêu khi đi dọc đường ấy. Mỗi đường thẳng như vậy là một cỗ máy quên mất tia đã yếu đi ở chỗ nào. Có tất cả các đường thẳng thì đủ, và ông công bố một phương pháp vào các năm 1963 và 1964. Trong bài diễn văn Nobel, ông kể rằng hầu như không có hồi âm. Lời xin bản sao thú vị nhất đến từ một trung tâm nghiên cứu tuyết lở ở Thụy Sĩ. Ông nói thêm rằng phương pháp này cũng dùng được cho tuyết trên núi, miễn là đưa được nguồn phát hoặc máy đo vào trong núi, bên dưới lớp tuyết.

*Nguồn: Allan M. Cormack, "Early two-dimensional reconstruction and recent topics stemming from it", diễn văn Nobel, 8 tháng 12 năm 1979.*
