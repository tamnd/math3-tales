---
title: Dọn dẹp bằng công thức
form: 2
quote: "Bàn gọn là cái bàn có mấy ngăn kéo cấm mở."
by: "Một ông trưởng phòng, đang đứng chắn trước ngăn kéo"
---

"Cái gì không trả lại như cũ được thì đừng làm." Bà thợ khuôn dặn thế rồi đưa cho Oliver miếng bọt biển. Trên bảng đen sau bàn thợ có một bảng bốn con số, hàng trên là $2$ và $4$, hàng dưới là $6$ và $8$. Bà muốn cậu dọn cho gọn. Bảng gọn là bảng chỉ còn các con số trên đường chéo chính, những chỗ khác đều là $0$. Oliver nhìn miếng bọt biển, nhìn cái bảng, rồi lau một lượt sạch trơn. Không còn gì tức là toàn số $0$, cậu khoe, lại nhanh nữa. Bà thợ khuôn bảo cậu viết lại mấy con số cũ. Cậu chịu, nhớ sao nổi.

Bà đành viết lại từ đầu và cất luôn miếng bọt biển. Dọn hết mức mà không đánh mất gì thì trên bảng còn lại những gì?

## Ba phép có đường về

Bà cho phép làm ba việc. Đổi chỗ hai hàng. Đổi dấu cả một hàng. Cộng một bội nguyên của hàng này vào hàng khác. Với cột cũng vậy. Phép nào cũng có đường về, và đường về lại là một phép cùng loại.

| Phép | Đường về |
|---|---|
| Đổi chỗ hai hàng | Đổi chỗ lần nữa |
| Đổi dấu một hàng | Đổi dấu lần nữa |
| Cộng $5$ lần hàng 1 vào hàng 2 | Trừ $5$ lần hàng 1 khỏi hàng 2 |

Thế chia đôi một hàng thì sao? Đã là phép thì bảng nào cũng phải làm được, mà hàng $3,5$ chia đôi thì không còn là số nguyên nữa. Vậy chia đôi bị loại. Nhân đôi cần chia đôi làm đường về, nên nhân đôi cũng bị loại luôn.

Oliver bắt tay vào việc. Số $6$ gấp ba số $2$ ở trên, nên cậu trừ ba lần hàng 1 khỏi hàng 2. Số $4$ gấp đôi số $2$ bên cạnh, nên cậu trừ hai lần cột 1 khỏi cột 2:

$$\begin{pmatrix}2&4\\6&8\end{pmatrix}\to\begin{pmatrix}2&4\\0&-4\end{pmatrix}\to\begin{pmatrix}2&0\\0&-4\end{pmatrix}$$

Đổi dấu nữa thì còn $2$ và $4$. Không mất mát gì cả: cộng trả hai lần cột 1 vào cột 2, rồi ba lần hàng 1 vào hàng 2, cái bảng ban đầu lại hiện ra.

![Hình 1. Hai phép dọn sạch cái bảng, làm ngược hai phép ấy thì mọi thứ trở về.](figs/01-vi.svg)

## Thế đã gọn chưa?

Bảng tiếp theo có $2$ và $3$ trên đường chéo, hai chỗ kia là $0$. Oliver đặt viên phấn xuống. Cái này có người dọn trước rồi, cậu bảo.

Bà thợ khuôn nhặt viên phấn, trả lại vào tay cậu. Bảng gọn thật sự thì trên đường chéo số trước phải là ước của số sau, mà $2$ đâu phải ước của $3$. Thành ra cậu phải bày bừa ra đã, cộng hàng 2 vào hàng 1:

$$\begin{gathered}\begin{pmatrix}2&0\\0&3\end{pmatrix}\to\begin{pmatrix}2&3\\0&3\end{pmatrix}\to\begin{pmatrix}2&1\\0&3\end{pmatrix}\\[4pt]\to\begin{pmatrix}1&2\\3&0\end{pmatrix}\to\begin{pmatrix}1&2\\0&-6\end{pmatrix}\to\begin{pmatrix}1&0\\0&-6\end{pmatrix}\end{gathered}$$

Bày ra rồi, cậu trừ cột 1 khỏi cột 2, và một số $1$ ló ra. Cậu đổi chỗ hai cột để đưa số $1$ vào góc. Có số $1$ ở góc thì dọn phần còn lại rất dễ. Cuối cùng còn $1$ và $6$.

![Hình 2. Con số ở góc nhỏ dần, từ 2 xuống 1. Lúc ấy nó là ước của mọi số còn lại.](figs/02-vi.svg)

Cách này dùng được cho mọi bảng. Đưa số nhỏ nhất khác $0$ vào góc. Chia các số cùng hàng, cùng cột cho nó rồi trừ đi các bội. Nếu có phép chia còn dư, số dư nhỏ hơn số ở góc và được vào thay. Nếu số ở góc chưa phải là ước của một số nằm bên trong, ta cộng hàng của số ấy vào hàng đầu rồi làm tiếp. Mỗi lần như vậy số ở góc lại nhỏ đi, mà số nguyên dương thì không thể nhỏ đi mãi. Khi nó là ước của tất cả, ta chuyển sang phần bảng nhỏ hơn còn lại.

Đường chéo mà số trước là ước của số sau được gọi là **dạng chuẩn Smith** của bảng.

## Ngồi quay lưng

Oliver chắc mẩm hai người cùng dọn một bảng thì sẽ ra hai bảng khác nhau. Bà thợ khuôn bèn chép cho cậu và Alice cùng một bảng, bắt hai bạn ngồi quay lưng vào nhau, cấm nhìn trộm.

| Alice | | Oliver | |
|---|---|---|---|
| ban đầu | $2,6 \,/\, 4,2$ | ban đầu | $2,6 \,/\, 4,2$ |
| hàng 2 trừ 2 lần hàng 1 | $2,6 \,/\, 0,-10$ | đổi chỗ hai cột | $6,2 \,/\, 2,4$ |
| cột 2 trừ 3 lần cột 1 | $2,0 \,/\, 0,-10$ | hàng 1 trừ 3 lần hàng 2 | $0,-10 \,/\, 2,4$ |
| | | đổi chỗ hai hàng | $2,4 \,/\, 0,-10$ |
| | | cột 2 trừ 2 lần cột 1 | $2,0 \,/\, 0,-10$ |

Alice làm hai phép, Oliver làm bốn, và cả hai cùng còn $2$ và $10$. Không thể khác được. Lúc đầu số nào cũng chia hết cho $2$. Cộng hay đổi chỗ thế nào thì vẫn vậy, và vì phép nào cũng có đường về nên chẳng có ước chung mới nào lẻn vào. Thành thử ước chung lớn nhất của cả bảng trước sau vẫn là $2$, và cuối cùng nó đứng ở góc. Định thức qua các phép này cũng chỉ có thể đổi dấu. Lúc đầu nó là $2\cdot2-6\cdot4=-20$, vậy số thứ hai phải là $20:2=10$.

![Hình 3. Hai đường đi qua cùng một mớ lộn xộn. Ước chung 2 và cỡ 20 của định thức theo ta suốt dọc đường.](figs/03-vi.svg)

Với bảng lớn hơn, ta xét thêm định thức của những bảng nhỏ nằm trong nó, gọi là định thức con. Lấy $2$, $3$ và $6$ trên đường chéo. Ước chung lớn nhất của các con số là $1$. Các định thức gồm hai hàng, hai cột chỉ có thể là $0$ hoặc $6$, $12$, $18$, không kể dấu, và ước chung lớn nhất của chúng là $6$. Định thức của cả bảng là $36$. Ba số $1$, $6$, $36$ này qua phép nào cũng giữ nguyên. Vậy bảng gọn chỉ có thể là $1$, $6:1=6$ và $36:6=6$. Ai dọn cũng ra thế.

::: {.verse}
**Quay lưng mà dọn**

| Quay lưng chẳng ngó sang nhau
| Người hai bước gọn, người sau bốn lần
| Quay ra đối chiếu phân vân
| Vẫn hai số ấy, chẳng cần hỏi ai
|
| Ước chung theo suốt đường dài
| Đổi hàng đổi cột, chẳng sai chẳng dời
:::

## Đơn hàng chẳng giao gì

Giờ tới các cỗ máy. Với máy có tấm biển $A$, bà thợ khuôn lấy phấn kẻ một bảng khác, $xI-A$. Ở Chương 5 ta tính định thức của bảng này. Ở đây, bảng là một danh sách đơn hàng.

Lấy $A=\begin{pmatrix}2&0\\0&3\end{pmatrix}$ và nhớ rằng mỗi chữ $x$ là một nhịp, như trên các tờ phiếu ở mục 7.1. Cú gõ 1 là mũi tên $(1,0)$ của mặt số 1, cú gõ 2 là mũi tên $(0,1)$ của mặt số 2. Một nhịp nhân đôi cú gõ 1, nên đặt đơn $x-2$ cho cú gõ 1 thì chẳng được giao gì cả. Với cú gõ 2, đơn ấy là $x-3$. Mỗi cột của $xI-A$ là một đơn như thế, còn mỗi hàng là của một cú gõ. Sang máy có tấm biển $\begin{pmatrix}2&1\\0&2\end{pmatrix}$, một nhịp biến cú gõ 2 thành $(1,2)$. Cột thứ hai của bảng đọc là: một nhịp của cú gõ 2, trừ $2$ bản cú gõ 2, trừ $1$ bản cú gõ 1.

![Hình 4. Bảng xI − A của tấm biển có hai hàng 2, 1 và 0, 2. Hàng là cú gõ, mỗi cột là một đơn có gói hàng rỗng.](figs/04-vi.svg)

Còn đơn nào khác cũng chẳng giao gì không? Có, nhưng đơn nào cũng ghép được từ các cột. Các cột cho biết mỗi nhịp đáng giá bao nhiêu: một nhịp của cú gõ 1 bằng $2$ bản của nó, một nhịp của cú gõ 2 bằng $3$ bản. Vậy chỉ cần cộng thêm các bội của cột là xóa được hết các nhịp trong một đơn. Khi ấy còn $c_1$ bản cú gõ 1 và $c_2$ bản cú gõ 2, không còn nhịp nào. Chúng giao $(c_1,c_2)$, và gói ấy chỉ rỗng khi cả hai số đều là $0$. Tấm biển nào cũng làm được như vậy. Các cột cho ta **mọi** đơn rỗng.

## Cú gõ cũng đổi theo

Phép trên cột ghép các đơn rỗng cũ thành đơn rỗng mới, và nhờ có đường về nên không đơn nào thất lạc. Các cú gõ vẫn y nguyên.

Phép trên hàng thì khác. Lấy một đơn gồm $5$ bản cú gõ 1 và $4$ bản cú gõ 2. Đơn ấy giao $(5,4)$. Giờ cộng hàng 2 vào hàng 1. Đơn đọc thành $9$ và $4$, mà gói hàng vẫn phải là $(5,4)$. Thế thì cú gõ 2 phải đổi, từ $(0,1)$ thành $(-1,1)$:

$$9\cdot(1,0)+4\cdot(-1,1)=(5,4)$$

Hàng 1 thừa bao nhiêu thì cú gõ 2 bớt lại bấy nhiêu. Quy tắc là: cộng hàng 2 vào hàng 1 thì trừ cú gõ 1 khỏi cú gõ 2.

Các phép vẫn là ba phép ấy, chỉ thay số nguyên bằng công thức, và số dư "nhỏ hơn" bây giờ là đa thức dư có bậc thấp hơn. Được nhân một hàng với con số khác $0$, vì còn chia trả lại được. Nhân với $x$ thì không. Bảng của $2$ và $3$ đi đúng con đường mà hai số $2$ và $3$ đã đi:

$$\begin{gathered}\begin{pmatrix}x-2&0\\0&x-3\end{pmatrix}\to\begin{pmatrix}x-2&x-3\\0&x-3\end{pmatrix}\to\begin{pmatrix}x-2&-1\\0&x-3\end{pmatrix}\\[4pt]\to\begin{pmatrix}-1&x-2\\x-3&0\end{pmatrix}\to\begin{pmatrix}-1&0\\0&(x-2)(x-3)\end{pmatrix}\end{gathered}$$

Bước cuối làm hai phép một lúc. Đổi dấu xong, còn lại $1$ và $(x-2)(x-3)$.

Giờ hãy theo dõi các cú gõ. Phép đầu tiên cộng hàng 2 vào hàng 1, nên từ đó cú gõ 2 là $(-1,1)$. Bước cuối cộng $x-3$ lần hàng 1 vào hàng 2, nên phải trừ $x-3$ lần cú gõ 2 khỏi cú gõ 1. Một nhịp biến $(-1,1)$ thành $(-2,3)$, trừ đi $3$ bản của $(-1,1)$ thì còn $(1,0)$. Cú gõ 1 vốn là $(1,0)$, mà $(1,0)-(1,0)$ thì chẳng còn gì.

![Hình 5. Cạnh mỗi hàng là cú gõ của nó. Phép nào trên hàng cũng làm một cú gõ đổi theo, và cuối cùng cú gõ 1 chẳng còn gì. Các phép trên cột ở giữa không đụng tới cú gõ nào.](figs/05-vi.svg)

Danh sách đã dọn cũng nói y như vậy. Đơn thứ nhất là $1$ lần cú gõ 1, chẳng giao gì, nên bỏ cú gõ 1 đi được. Đơn thứ hai cho biết $(x-2)(x-3)$ làm rỗng cú gõ 2. Một cú gõ là đủ, đúng như Alice đã thấy ở mục 7.2 khi dùng cả hai tay, và ở đây cú gõ ấy là $(-1,1)$. Cùng với nhịp đầu $(-2,3)$, nó tới được khắp mặt phẳng.

## Đếm những gì khác 1

Với máy nhân đôi cả hai mặt số, trên đường chéo là $x-2$ và $x-2$. Số trước đã là ước của số sau, chẳng còn gì để dọn, mà cũng không có số $1$ nào. Vậy cần hai cú gõ.

Rồi tới tấm biển chín con số từng làm cậu mất ngủ. Nó có một cầu thang hai nấc cho số $2$, và bên cạnh là thêm một nấc lẻ. Để đỡ tốn phấn, ta viết $y$ thay cho $x-2$.

$$\begin{pmatrix}y&-1&0\\0&y&0\\0&0&y\end{pmatrix}\to\begin{pmatrix}-1&y&0\\y&0&0\\0&0&y\end{pmatrix}\to\begin{pmatrix}-1&0&0\\0&y^2&0\\0&0&y\end{pmatrix}$$

Cột 1 và cột 2 đổi chỗ, rồi số $-1$ ở góc dọn sạch hàng và cột của mình, để lại $y^2$. Xếp theo thứ tự, ta còn $1$, $x-2$ và $(x-2)^2$, cái trước là ước của cái sau. Có hai cái khác $1$, vậy cỗ máy này cần hai cú gõ.

![Hình 6. Ba cỗ máy và những gì còn lại trên bảng. Có bao nhiêu công thức khác 1 thì cần bấy nhiêu cú gõ.](figs/06-vi.svg)

| Cỗ máy | Còn lại | Số cú gõ |
|---|---|---|
| $2$ và $3$ | $1,\ (x-2)(x-3)$ | 1 |
| $2$ và $2$ | $x-2,\ x-2$ | 2 |
| cầu thang 2 nấc và 1 nấc cho $2$ | $1,\ x-2,\ (x-2)^2$ | 2 |

Chừng ấy cú gõ là đủ, điều này đọc ngay được từ danh sách. Còn vì sao ít hơn thì không đủ, bạn hãy tạm tin. Riêng với một cú gõ, lý do sẽ có ở mục 7.5.

Cách dọn này chỉ dùng cho số chính xác. Trên máy nhân đôi cả hai mặt số, giả sử một số $2$ thật ra là $2{,}001$. Hai công thức khi ấy không còn ước chung, một số $1$ xuất hiện, và một cú gõ lại đủ. Vậy với những con số đo được hay làm tròn, chỉ chữ số cuối cũng khiến kết quả đếm nhảy từ hai xuống một.

## Con đường đã đi

![Hình 7. Từ miếng bọt biển tới số cú gõ.](figs/07-vi.svg)

::: {.verse}
**Có đi có về**

| Đổi hàng, đổi dấu, cộng thêm
| Đi rồi còn lối về êm như thường
| Nhân đôi đi được nửa đường
| Chia đôi gặp lẻ, hết phương quay đầu
|
| Số trên là ước số sau
| Phấn đem cất được, còn lau gì nào
| Đếm xem khác một là bao
| Có bao nhiêu món, gõ vào bấy nhiêu
:::

Alice và Oliver giờ có ba cách kể về một cỗ máy: hai đa thức của Chương 5, tức đa thức tối tiểu và đa thức đặc trưng, cùng danh sách còn lại trên bảng. Bà thợ khuôn hất đầu về phía cuối căn hầm, nơi hai tấm biển treo trên một cánh cửa sắt. Hai tấm có chung cả hai đa thức. Vậy chúng có phải là một cỗ máy không?

## Bí mật toán học

> Cho $M$ là một ma trận với các phần tử là số nguyên, hoặc là đa thức có hệ số trong trường $F$. Ta được dùng những phép trên hàng và cột có thể làm ngược lại: đổi chỗ, cộng một bội, và nhân với $\pm1$, còn với đa thức thì nhân với một số khác $0$ của $F$.
>
> **Định lý.** Bằng các phép ấy, mọi $M$ đều đưa được về ma trận chéo $\operatorname{diag}(d_1,d_2,\dots,d_r,0,\dots,0)$, trong đó $d_i$ là ước của $d_{i+1}$. Nếu các $d_i$ là số dương, hoặc có hệ số cao nhất bằng $1$, thì chúng do riêng $M$ quyết định. Đó là **dạng chuẩn Smith**.
>
> **Lý do của phần sau.** Gọi $D_j$ là ước chung lớn nhất của mọi định thức con cỡ $j\times j$ của $M$. Các phép trên không làm nó thay đổi. Với $D_0=1$, ta có $d_j=D_j/D_{j-1}$ khi $j\le r$.
>
> **Với cỗ máy.** Cho ma trận $A$ cỡ $n\times n$ trên $F$. Số các $d_i\neq1$ trong dạng Smith của $xI-A$ là số vector ít nhất mà từ đó các đa thức của $A$ tới được cả $F^n$.

Cách đọc các ký hiệu: $\operatorname{diag}$ liệt kê các phần tử trên đường chéo, ngoài ra đều là $0$. Định thức con là định thức của phần bảng nằm ở $j$ hàng và $j$ cột được chọn. $D_1$ chính là ước chung lớn nhất của các phần tử. Trong ví dụ với $2$ và $3$, ta có $D_1=1$ và $D_2=6$, nên $d_1=1$ và $d_2=6:1=6$. Với $xI-A$, số cuối cùng $D_n$ là đa thức đặc trưng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phép làm ngược được | Không dùng bọt biển | Chẳng đánh mất gì |
| Số trước là ước của số sau | $2$ và $3$ thành $1$ và $6$ | Tới đó mới gọi là gọn |
| Ước chung lớn nhất | Ngồi quay lưng | Kết quả không phụ thuộc đường đi |
| $xI-A$ | Danh sách mọi đơn rỗng | Đưa một cỗ máy lên bảng |
| Cộng hàng 2 vào hàng 1 | Cú gõ 2 bớt đi cú gõ 1 | Biết còn lại cú gõ nào |
| Những công thức khác $1$ | Các cú gõ còn lại | Biết trước giờ đi ngủ |

## Thử nghĩ xem

1. Trên đường chéo có $4$ và $6$. Dọn xong còn gì? Hãy dùng ước chung lớn nhất và định thức.
2. Vì sao không được nhân một hàng với $x$?
3. Một cỗ máy có $5$, $5$ và $7$ trên đường chéo, ngoài ra đều là $0$. Nó cần mấy cú gõ?

::: {.answers}
**Lời giải.** 1. Ước chung lớn nhất là $2$, định thức là $24$. Vậy còn $2$ và $24:2=12$. 2. Muốn quay về phải nhân với $\frac1x$, mà đó không phải đa thức. 3. Hai. Số $5$ và số $7$ nhập lại trong một cú gõ với $(x-5)(x-7)$, số $5$ thứ hai ở lại với $x-5$. Danh sách là $1,\ x-5,\ (x-5)(x-7)$.
:::

## Ghi chú lịch sử

**Giải thưởng cho một lời giải cũ.** Năm 1882, Viện Hàn lâm Khoa học Paris treo giải lớn cho một bài toán về tổng các bình phương. Henry Smith ở Oxford đã giải xong bài ấy trong một công trình năm 1867. Ông viết thư cho Charles Hermite. Hermite hiểu ra cơ sự và nhờ Smith cứ gửi bài giải, để Viện khỏi mất mặt. Smith gửi, nhưng ông qua đời trước ngày trao giải. Rốt cuộc có hai giải trọn vẹn, một cho ông và một cho Hermann Minkowski. Dạng bảng trong truyện này mang tên Smith.

*Nguồn: MacTutor History of Mathematics, "Henry Smith".*
