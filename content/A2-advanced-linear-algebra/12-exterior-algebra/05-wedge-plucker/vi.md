---
title: Nhãn cho một mặt phẳng
form: 2
quote: "Nhặt được một cái nhãn còn nguyên vẹn. Ai đánh rơi xin đến tả lại kiện hàng."
by: "Tờ thông báo trong thang máy"
---

Đến mười giờ thì bác gác kho đã ngó ra sau mọi tấm trên kệ, và Euclid cũng ngó cùng bác, từ trên nóc kệ xuống. Rồi bác chuyển sang lục các hộp, phòng khi cái tấm kia trốn trong đó. Trên nhãn ghi $1,0,0,0,0,1$. Trong không gian bốn chiều, mỗi tấm ứng với sáu con số, xếp theo thứ tự hôm thứ Ba: $12,13,14,23,24,34$.

"Làm lại được mà," Alice bảo. Cô bắt đầu thấy thích mấy cái nhãn. Hôm thứ Ba, hai bạn đã làm ra nhãn cho từng tấm, vậy sao không làm ra tấm cho từng nhãn? Nếu tấm cũ thất lạc thì cứ cắt một tấm mới, chẳng ai biết đâu. Oliver thì ngần ngại, nhưng chỉ vì người phải cắt sẽ là cậu.

Giáo sư Abel khuyên cô tập trước với một cái nhãn đã biết là của tấm nào. Cái nhãn còn nhớ được những gì về tấm? Và có phải nhãn nào cũng có tấm không?

![Hình 1. Thang máy, cái nhãn, và hai kẻ đi tìm tấm.](figs/01-vi.svg)

## Một mặt phẳng, nhiều tấm

Alice lấy cái nhãn $1,3,6$ hôm thứ Ba. Tấm của nó có hai cạnh $u=(1,2,0)$ và $v=(0,1,3)$. Nhưng trong mặt phẳng ấy đâu chỉ có hai cạnh này. Cô cắt thêm ba tấm nữa, vẫn trong mặt phẳng đó, rồi viết nhãn cho từng tấm.

| Cạnh thứ nhất | Cạnh thứ hai | Nhãn |
|---|---|---|
| $u=(1,2,0)$ | $v=(0,1,3)$ | $1,3,6$ |
| $u+v=(1,3,3)$ | $v=(0,1,3)$ | $1,3,6$ |
| $2u=(2,4,0)$ | $v=(0,1,3)$ | $2,6,12$ |
| $u+v=(1,3,3)$ | $u-v=(1,1,-3)$ | $-2,-6,-12$ |

Tấm thứ hai có hình dáng khác mà nhãn vẫn y nguyên. Vậy cái nhãn không nhớ các cạnh của mình. Nó nhớ mặt phẳng, nhớ chiều xoay, và nhớ tấm của nó to gấp mấy lần những tấm khác trong cùng mặt phẳng. Chỉ có thế thôi. Tấm thứ ba và tấm thứ tư có nhãn khác, nhưng chỉ khác một số nhân. Có thể tìm số ấy như hôm thứ Tư. Trong mặt phẳng này, cho $u$ và $v$ đóng vai $e_1$ và $e_2$. Khi đó $u+v$ có hai số $1,1$, còn $u-v$ có hai số $1,-1$. Cứ như thể một máy ép với hai hàng số ấy đã làm ra tấm mới từ tấm cũ, và định thức của nó là $-2$.

$$(u+v)\wedge(u-v)=\det\begin{pmatrix}1&1\\1&-1\end{pmatrix}u\wedge v=-2\,u\wedge v$$

![Hình 2. Ba trong bốn tấm, nhìn thẳng từ trên xuống mặt phẳng của chúng. Tấm có hai cạnh $2u$ và $v$ không vẽ ở đây. Nhãn của chúng bằng 1, 1 và −2 lần nhãn 1, 3, 6.](figs/02-vi.svg)

Chiều ngược lại cũng đúng. Nếu hai nhãn chỉ khác nhau một số nhân khác $0$ thì hai tấm nằm trong cùng một mặt phẳng. Hôm thứ Năm, chính cái nhãn đã cho biết thanh nào nằm trong mặt phẳng: đó là những $w$ mà khi ghép với nhãn thì được $0$. Nhân cả nhãn với một số thì câu trả lời vẫn thế.

Nhãn có ích ở chỗ này. Một người tả mặt phẳng bằng $u$ và $v$, người kia tả bằng $u+v$ và $u-v$, thì nhìn vào các cạnh chẳng ai biết họ đang nói về cùng một mặt phẳng. Nhìn vào nhãn là thấy ngay. Vậy tên của một mặt phẳng là một cái nhãn mà ta chỉ quan tâm đến tỉ lệ giữa các số. Công thức làm bánh cũng vậy: một quả trứng với ba thìa đường là một cái bánh, hai quả trứng với sáu thìa đường vẫn là cái bánh ấy, chỉ to hơn. Các con số của một cái nhãn như thế gọi là **tọa độ Plücker** của mặt phẳng. Người ta viết $p_{12}$ cho số ở chỗ $12$, và tương tự với các chỗ khác.

## Đường về

Bây giờ Alice muốn đi từ nhãn $1,3,6$ trở về một tấm mà không nhìn đến $u$ và $v$. Vì có nhiều cặp cạnh dùng được nên cô chọn cặp gọn gàng nhất. Số đầu tiên là $1$, nên cô tìm hai cạnh có phần đầu giống $e_1$ và $e_2$:

$$(1,0,a)\quad\text{và}\quad(0,1,c).$$

Theo quy tắc trong bìa sổ, nhãn của chúng là $1,\ c,\ -a$. Nhãn ấy phải là $1,3,6$, vậy $c=3$ và $a=-6$. Tấm của $(1,0,-6)$ và $(0,1,3)$ có đúng cái nhãn cần tìm. Nó vừa dài vừa hẹp, bán chẳng ai mua, nhưng vẫn là một tấm.

Với nhãn ba số nào không toàn số $0$ cũng làm được như vậy. Nếu số đầu tiên khác $1$ thì chia cả nhãn cho số ấy, tìm hai cạnh, rồi nhân một cạnh với chính số ấy. Nếu số đầu tiên là $0$ thì bắt đầu từ chỗ khác. Trong không gian ba chiều, nhãn nào cũng có tấm. Alice viết câu ấy lên tường, rồi viết thêm bên dưới: *Vậy mọi cái nhãn đều có tấm.*

Giữa hai dòng chữ có một kẽ hở mà cô không để ý, và nó rộng đúng bằng một cạnh.

## Con số thứ sáu

Trong không gian bốn chiều, mỗi cạnh gọn gàng còn hai chỗ tự do:

$$(1,0,a,b)\quad\text{và}\quad(0,1,c,d).$$

Nhãn của chúng có các số $p_{12}=1$, $p_{13}=c$, $p_{14}=d$, $p_{23}=-a$, $p_{24}=-b$, và cuối cùng là $p_{34}=ad-bc$.

Cô thử với tấm có hai cạnh $(1,0,1,2)$ và $(0,1,3,1)$, mang nhãn $1,3,1,-1,-2,-5$. Từ bốn số ở giữa nhãn, cô đọc ra $c=3$, $d=1$, $a=1$, $b=2$. Thế là đã biết cả hai cạnh, mà con số cuối cùng vẫn chưa ai hỏi đến. Số ấy hết đường chọn rồi. Nó phải là $ad-bc=1\cdot1-2\cdot3=-5$, và quả đúng như vậy.

Rồi cô cầm cái nhãn trong thang máy lên. Số đầu tiên là $1$, bốn số tiếp theo là $0$. Vậy $a,b,c,d$ đều bằng $0$, hai cạnh là $e_1$ và $e_2$, và số cuối cùng phải là $0$. Trên nhãn lại ghi $1$.

Alice tính lại lần nữa, lần này tính từ cuối lên. Rồi cô đến bên tường gạch bỏ dòng thứ hai. Không hề có tấm nào như thế. Bác gác kho đang lục dở đống hộp thì được báo là thôi không phải tìm nữa. Bác đáp rằng bác muốn lục cho xong cả ngăn.

![Hình 3. Năm số của nhãn cho biết cả hai cạnh. Số thứ sáu chỉ còn biết khớp hoặc không khớp.](figs/03-vi.svg)

::: {.verse}
**Bác gác kho đi tìm**

| Bác tìm sau tấm, sau ngăn,
| Nhấc mèo, xem cả chỗ nằm, vẫn không.
| Mở thêm chín hộp long đong,
| Ghi vào quyển sổ một dòng: chẳng chi.
| Bác giơ nhãn, đọc rầm rì:
| "Nhãn còn đẹp thế, tấm thì ở đâu?"
:::

## Ba phép nhân

Không ai muốn lần nào cũng phải dựng lại hai cạnh. Hãy đưa cả bốn số vào số cuối cùng. Với $a=-p_{23}$, $b=-p_{24}$, $c=p_{13}$ và $d=p_{14}$, điều kiện $p_{34}=ad-bc$ trở thành $p_{34}=-p_{23}\,p_{14}+p_{24}\,p_{13}$. Chuyển hết sang một vế, rồi viết trả lại số đầu tiên $p_{12}$, vốn bằng $1$:

$$p_{12}\,p_{34}-p_{13}\,p_{24}+p_{14}\,p_{23}=0$$

Đó là **hệ thức Plücker**. Mỗi tích là tích của hai số trong nhãn, nên khi nhân cả nhãn với một số thì cả ba tích cùng được nhân với bình phương của số ấy, và số $0$ vẫn là số $0$. Vì thế phép thử này dùng được cho mọi nhãn có $p_{12}\neq0$. Còn nếu $p_{12}$ bằng $0$ thì sao? Khi đó hai cạnh gọn gàng bắt đầu từ một chỗ khác, chỗ có số khác $0$. Nếu $p_{13}=1$ thì lấy $(1,a,0,b)$ và $(0,c,1,d)$. Nhãn của chúng có $p_{12}=c$, $p_{14}=d$, $p_{23}=a$, $p_{34}=-b$, và lần này số cuối cùng cần tính là $p_{24}=ad-bc$. Tức là $p_{24}=p_{23}\,p_{14}+p_{34}\,p_{12}$, vẫn hệ thức ấy. Ví dụ, nhãn $0,1,2,3,6,0$ cho $a=3$, $b=0$, $c=0$, $d=2$. Hai cạnh là $(1,3,0,0)$ và $(0,0,1,2)$, và $ad-bc=6$ thì khớp. Các chỗ khác cũng làm như vậy.

Vậy một nhãn sáu số, không phải toàn số $0$, có tấm khi và chỉ khi nó qua được phép thử này.

Hệ thức này dễ nhớ. Có ba cách chia bốn cạnh thành hai cặp, mỗi cách cho một tích. Tích ở giữa mang dấu trừ.

![Hình 4. Ba cách chia bốn cạnh thành hai cặp. Đó chính là ba tích của phép thử.](figs/04-vi.svg)

| Nhãn | $p_{12}p_{34}$ | $-p_{13}p_{24}$ | $p_{14}p_{23}$ | Tổng |
|---|---:|---:|---:|---:|
| $1,3,1,-1,-2,-5$ | $-5$ | $6$ | $-1$ | $0$ |
| $1,0,0,0,0,1$ | $1$ | $0$ | $0$ | $1$ |

Oliver thấy hàng thứ hai quen quen. Hôm qua có tổng $\omega=e_{12}+e_{34}$ ghép với chính nó thì khác $0$, và nhãn của nó chính là cái nhãn trong thang máy. Đây không phải chuyện tình cờ. Lấy một nhãn sáu số bất kỳ và đem tổng $\omega$ của nó ghép với chính nó. Hai loại có cạnh chung thì cho $0$. Chỉ còn $12$ với $34$, $13$ với $24$ và $14$ với $23$, mỗi cặp theo cả hai thứ tự. Tấm đi qua tấm không đổi dấu, nên mỗi cặp có mặt hai lần. Theo các sợi chỉ thì $e_{13}\wedge e_{24}$ cho dấu trừ, $e_{14}\wedge e_{23}$ cho dấu cộng:

$$\omega\wedge\omega=2\,(p_{12}\,p_{34}-p_{13}\,p_{24}+p_{14}\,p_{23})\;e_{1234}$$

Trong ngoặc chính là phép thử. Trong không gian ba chiều thì không có phép thử nào, vì phải có bốn cạnh khác nhau mới viết ra được nó. Kẽ hở trên tường là ở đó.

## Vì sao hai tấm không nhập làm một

Cái nhãn kia là tổng của hai tấm, $e_{12}$ và $e_{34}$. Trong không gian ba chiều, tổng của hai tấm bao giờ cũng lại là một tấm, hoặc bằng $0$. Ở đó, hai mặt phẳng đi qua $0$ luôn có chung một đường thẳng. Hãy cắt lại cả hai tấm, giữ nguyên nhãn, sao cho chúng có chung một cạnh $s$ nằm trên đường thẳng ấy, như hai bìa của một cuốn sách. Phần còn lại là nhờ tính tuyến tính:

$$s\wedge x+s\wedge y=s\wedge(x+y).$$

![Hình 5. Hai tấm có chung cạnh s. Cộng lại, chúng có nhãn của một tấm duy nhất, tấm dựng trên s và x + y.](figs/05-vi.svg)

Bốn chiều thì rộng rãi hơn. Mặt phẳng của $e_1,e_2$ và mặt phẳng của $e_3,e_4$ chỉ có chung điểm $0$, nhìn tọa độ là thấy: trên mặt phẳng thứ nhất hai số cuối bằng $0$, trên mặt phẳng thứ hai hai số đầu bằng $0$. Vậy chúng không thể có chung một cạnh, và cuốn sách không có gáy. Tổng vẫn là hai tấm, đúng như phép thử đã cho biết.

Trong không gian này có bao nhiêu mặt phẳng đi qua $0$? Hầu hết đều có hai cạnh gọn gàng $(1,0,a,b)$ và $(0,1,c,d)$, vậy bốn con số là đủ tả một mặt phẳng. Đếm trên nhãn cũng ra như thế. Nhãn có sáu số, mất một vì chỉ tỉ lệ mới đáng kể, mất một nữa vì phép thử. Còn lại bốn.

## Con đường đã đi

![Hình 6. Từ một cái nhãn lẻ loi đến phép thử cho mặt phẳng.](figs/06-vi.svg)

Năm giờ chiều, thang máy lại xuống, mang theo hai tấm, một tấm dựng trên $e_1,e_2$, một tấm dựng trên $e_3,e_4$. Có mẩu giấy kèm theo nói rằng người gửi viết chung một nhãn cho cả hai để đỡ tốn giấy. Bác gác kho đọc đi đọc lại hai lần. Rồi bác lấy kéo cắt cái nhãn làm đôi.

::: {.verse}
**Cách đọc một cái nhãn**

| Số đầu đã là một,
| Bốn số sau đọc dần.
| Hai cạnh đều đã rõ,
| Còn một số phân vân.
|
| Số ấy không tự quyết,
| Năm số kia quyết rồi.
| Khớp nhau thì có tấm,
| Lệch thì nhãn suông thôi.
:::

Sang thứ Bảy thì hết nhãn khổ lớn, vì viết sáu con số tốn giấy lắm. Nhãn nhỏ chỉ đủ chỗ cho một chữ. Thế là bác gác kho bắt đầu ghi lên mỗi kiện những cạnh mà nó *không* có. Biết cái còn thiếu thì có biết được tấm không?

## Bí mật toán học

> **Không gian con và nhãn:** cho $U$ có cơ sở $u_1,\ldots,u_k$. Một cơ sở khác của $U$, làm ra bằng bảng số $C$, có tích ngoài là $\det C\;u_1\wedge\cdots\wedge u_k$, và $\det C\neq0$. Nếu hai tích ngoài như thế chỉ khác nhau một số nhân khác $0$ thì chúng thuộc về cùng một không gian con.
>
> **Tọa độ Plücker:** các định thức con cấp $k$ của một cơ sở của $U$. Chúng không cùng bằng $0$, và được $U$ xác định sai khác một số nhân chung. Vậy mọi nhãn của cùng một không gian con nằm trên một đường thẳng đi qua $0$ trong $\Lambda^kV$.
>
> **Hệ thức Plücker:** nhãn $\omega=\sum_{i<j}p_{ij}\,e_i\wedge e_j$ là một tấm đơn $u\wedge v$ khi và chỉ khi $p_{ab}\,p_{cd}-p_{ac}\,p_{bd}+p_{ad}\,p_{bc}=0$ với mọi $a<b<c<d$.
>
> **Dạng ngắn:** nếu $1+1\neq0$ thì điều đó nói rằng $\omega\wedge\omega=0$.

Những điều này đúng trên mọi trường. Với $n$ cạnh thì cứ mỗi cách chọn bốn cạnh lại có một hệ thức. Với $k>2$ cũng có những hệ thức kiểu này, nhưng nhiều tích hơn. Ở đây ta tạm tin mà chưa chứng minh.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nhãn sai khác một số nhân | Công thức cho một cái bánh hay hai cái | Đặt tên cho mặt phẳng |
| $\det C$ đứng trước | Cạnh khác, cắt từ cùng mặt phẳng | So sánh hai tấm trong một mặt phẳng |
| Cạnh gọn gàng | $(1,0,a,b)$ và $(0,1,c,d)$ | Đọc lại tấm từ nhãn |
| Hệ thức Plücker | Bốn chấm chia hai cặp, ba cách | Xem một nhãn có tấm hay không |
| Cạnh chung | Hai bìa của cuốn sách | Gộp hai tấm làm một |

## Thử nghĩ xem

1. Trong không gian bốn chiều, một mặt phẳng sinh bởi $(1,1,0,0)$ và $(0,0,1,1)$. Nhãn của nó là gì, có qua được phép thử không?
2. Tổng nào là một tấm đơn: $e_{12}+e_{13}+e_{14}$ hay $e_{13}+e_{24}$? Hãy tìm hai cạnh của tấm ấy.
3. Trên cái nhãn $2,6,2,-2,-4,\ ?$, con số cuối cùng đã bị chuột gặm mất. Đó là số mấy, nếu nhãn này có tấm?

::: {.answers}
**Lời giải.** 1. Nhãn là $0,1,1,1,1,0$, và phép thử cho $0-1+1=0$. 2. Tổng thứ nhất. Cả ba tấm có chung cạnh $e_1$, nên nó bằng $e_1\wedge(e_2+e_3+e_4)$. Với tổng thứ hai, phép thử cho $0-1+0=-1$. 3. Phép thử nói $2\,p_{34}-6\cdot(-4)+2\cdot(-2)=0$, vậy $2\,p_{34}=-20$ và số bị gặm là $-10$. Nhãn này gấp đôi nhãn của tấm trong truyện, nên vẫn là mặt phẳng ấy.
:::

## Ghi chú lịch sử

**Một không gian làm từ đường thẳng.** Julius Plücker trở thành giáo sư vật lý ở Bonn năm 1847, và suốt nhiều năm ông nghiên cứu nam châm cùng những chất khí phát sáng trong ống thủy tinh. Từ năm 1865, ông quay lại với toán học. Cuốn sách cuối cùng của ông, năm 1868, có nhan đề dịch ra là "Hình học mới của không gian, lấy đường thẳng làm phần tử của không gian". Trong đó, đường thẳng thay chỗ cho điểm. Bốn con số xác định một đường thẳng trong không gian, và bốn con số cũng xác định một mặt phẳng trong câu chuyện của chúng ta. Không phải tình cờ đâu, vì cả hai cùng tuân theo một hệ thức. Vậy các đường thẳng của không gian ba chiều làm thành một không gian bốn chiều. Trước đó người ta đã biết đến những không gian nhiều chiều, nhưng dưới dạng một lý thuyết về tọa độ. Ludwig Schläfli đã viết cả một công trình lớn về chúng trong những năm 1850 đến 1852.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Julius Plücker" và "Ludwig Schläfli", MacTutor.*

**Tập thứ hai.** Plücker mất vào tháng Năm năm 1868, khi cuốn sách mới ra được phần đầu. Trợ lý của ông là Felix Klein, một sinh viên từng định trở thành nhà vật lý. Plücker đã kể cho anh nghe những điều ông muốn viết trong phần hai. Klein làm đúng theo dự định ấy, và năm 1869 thì tập thứ hai ra đời. Thế là một tên tuổi lớn của hình học đã bắt đầu từ cuốn sách viết dở của người khác.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Felix Klein" và "Julius Plücker", MacTutor.*
